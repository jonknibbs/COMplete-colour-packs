#!/usr/bin/env python3
"""Visual review of colour packs: replays the emulator's colour scenarios and
writes an HTML report of every checked frame (and frames sampled between
them), with problems flagged.

    python tools/review.py [GAME ...] [--no-images] [--bless] [--every N] [--out review]

Judging first (see judge.py): stdout gives each scenario a verdict (look,
drift, pack, new, same) and lists only issues that are neither accepted
(tests/review-accept.toml) nor known from its baseline (tests/baselines/,
written by --bless), at most a few per scenario; OUT/summary.json has the
full detail. Exit status 1 when any scenario is `look`. --no-images skips the
PNGs and HTML, for a quick verdict; open images only for `look` scenarios.

GAME filters by pack or scenario name (e.g. `frogger`, `mkt`). Scenarios are
this repository's tests/scenarios, then the emulator's own few colour ones.
Needs the COMplete checkout beside this repository (or --emulator), its release gc-cli
built, the ROMs (--roms, default the checkout's `Roms` folder), numpy and
Pillow.

For each frame the report shows, at 3x:
  - the LCD frame without colour (pens as greys);
  - the frame with the pack;
  - a ramp map: each ramp in its own hue, shaded by pen, so a sprite painted
    with two ramps shows as two hues. Uncoloured pixels are magenta; stray
    pixels (a speck of one ramp inside a shape of another) are boxed yellow.

and per frame: coverage (pixels whose colour is the pen's colour in some ramp
of the pack), the number of stray specks, and whether the frame still matches
the scenario's blessed hash (`stale` means the scenario needs re-blessing or
the frame differs from what was checked).

To find where a flagged pixel comes from, rerun the scenario to that frame
with `gc-cli run ... --origin-at X,Y`; the report prints that command.
"""

from __future__ import annotations

import argparse
import colorsys
import concurrent.futures as cf
import html
import json
import shutil
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import judge
from emulator import ROOT, find_emulator, scenario_files

W, H = 200, 160
SCALE = 3
LCD_GREYS = np.array([[24, 24, 24], [80, 80, 80], [136, 136, 136], [192, 192, 192], [248, 248, 248]], np.uint8)
UNCOLOURED = (255, 0, 255)
STRAY_MAX = 4  # largest speck, in pixels, counted as stray
SEAM_RUN = 6  # shortest straight colour edge, in pixels, counted as a seam
SEAM_FLAG = 40  # seam pixels in a frame before it is flagged
MAX_LINES = 6  # new issues printed per scenario; the rest are in summary.json
SEAM_DIFF = 48  # smallest colour change (sum of |dR|+|dG||+|dB|) counted as a seam


# --- Scenario files ---------------------------------------------------------------------

def read_scenario(path: Path) -> dict:
    sc = judge.read_toml(path.read_text(encoding="utf8"))
    sc.setdefault("check", [])
    return sc


def run_args(sc: dict, pack: Path, roms: Path) -> list[str]:
    """gc-cli run options reproducing a scenario's machine and input."""
    args = ["--roms", str(roms), "--colour-pack", str(pack)]
    if "fixture" in sc:
        args += ["--fixture", sc["fixture"]]
    if "cart" in sc:
        cart = Path(sc["cart"])
        args += ["--cart", str(cart if cart.is_absolute() else roms / cart)]
    for key, flag in (("press", "--press"), ("tap", "--tap"), ("type", "--type"),
                      ("link_send", "--link-send"), ("patches", "--patch"),
                      ("no_patches", "--no-patch"), ("cheats", "--cheat")):
        for v in sc.get(key, []):
            args += [flag, str(v)]
    for key, flag in (("modem", "--modem"), ("dma_timing", "--dma-timing"),
                      ("mame_irq", "--mame-irq"), ("bios_colour", "--bios-colour"),
                      ("bios_color", "--bios-colour")):
        if sc.get(key):
            args.append(flag)
    if "overclock" in sc:
        args += ["--overclock", str(sc["overclock"])]
    return args


# --- Packs -----------------------------------------------------------------------------

def read_ramps(pack: Path) -> list[tuple[str, str, list[tuple[int, int, int]]]]:
    ramps = []
    for line in pack.read_text(encoding="utf8").splitlines():
        f = line.split()
        if f and f[0] == "ramp":
            colours = [tuple(int(c) for c in v.split(",")) for v in f[3:8]]
            ramps.append((f[1], f[2], colours))
    return ramps


def ramp_hues(n: int) -> np.ndarray:
    """A distinct display colour per ramp, as [ramp][pen] RGB, shaded by pen."""
    out = np.zeros((n + 1, 5, 3), np.uint8)
    for i in range(n):
        hue = (i * 0.618034) % 1.0
        sat = 0.85 if i % 2 == 0 else 0.55
        for pen in range(5):
            r, g, b = colorsys.hsv_to_rgb(hue, sat, 0.35 + 0.16 * pen)
            out[i, pen] = (int(r * 255), int(g * 255), int(b * 255))
    out[n, :] = UNCOLOURED
    return out


# --- Frame analysis --------------------------------------------------------------------

def classify(pens: np.ndarray, rgba: np.ndarray, ramps) -> np.ndarray:
    """Candidate ramps per pixel as a bitmask (0 = uncoloured)."""
    rgb = rgba[..., :3].astype(np.int32)
    key = (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]
    mask = np.zeros(pens.shape, np.int64)
    for i, (_, _, colours) in enumerate(ramps):
        want = np.array([(r << 16) | (g << 8) | b for r, g, b in colours], np.int32)
        p = np.clip(pens, 0, 4)
        mask |= np.where(key == want[p], np.int64(1) << i, 0)
    return mask


def resolve(mask: np.ndarray, n: int) -> np.ndarray:
    """One ramp per pixel: unique candidates as is, ambiguous ones by the
    commonest unique ramp around them. n marks uncoloured."""
    ramp = np.full(mask.shape, -1, np.int32)
    ramp[mask == 0] = n
    single = (mask != 0) & ((mask & (mask - 1)) == 0)
    ramp[single] = np.log2(mask[single]).astype(np.int32)
    for radius in (1, 2, 4, 8):
        todo = np.argwhere(ramp < 0)
        if len(todo) == 0:
            break
        known = ramp.copy()
        for y, x in todo:
            win = known[max(0, y - radius):y + radius + 1, max(0, x - radius):x + radius + 1].ravel()
            votes = [r for r in win if 0 <= r < n and mask[y, x] >> r & 1]
            if votes:
                ramp[y, x] = max(set(votes), key=votes.count)
    left = ramp < 0
    if left.any():
        m = mask[left]
        ramp[left] = np.array([(int(v) & -int(v)).bit_length() - 1 for v in m], np.int32)
    return ramp


def strays(ramp: np.ndarray, mask: np.ndarray, pens: np.ndarray, n: int) -> list[tuple[int, int, int, int]]:
    """Boxes of specks (<= STRAY_MAX pixels, 8-connected) of one ramp whose
    whole border is a single other ramp that those pixels could not be."""
    seen = np.zeros(ramp.shape, bool)
    boxes = []
    for y0 in range(H):
        for x0 in range(W):
            if seen[y0, x0] or ramp[y0, x0] == n:
                continue
            r = ramp[y0, x0]
            stack, comp = [(y0, x0)], []
            seen[y0, x0] = True
            while stack and len(comp) <= STRAY_MAX:
                y, x = stack.pop()
                comp.append((y, x))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if 0 <= yy < H and 0 <= xx < W and not seen[yy, xx] and ramp[yy, xx] == r:
                            seen[yy, xx] = True
                            stack.append((yy, xx))
            if stack or len(comp) > STRAY_MAX:
                # Big component: mark the rest seen without checking it.
                while stack:
                    y, x = stack.pop()
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            yy, xx = y + dy, x + dx
                            if 0 <= yy < H and 0 <= xx < W and not seen[yy, xx] and ramp[yy, xx] == r:
                                seen[yy, xx] = True
                                stack.append((yy, xx))
                continue
            border = set()
            touches_edge = False
            for y, x in comp:
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if not (0 <= yy < H and 0 <= xx < W):
                            touches_edge = True
                        elif ramp[yy, xx] != r:
                            border.add(int(ramp[yy, xx]))
            if touches_edge or len(border) != 1:
                continue
            other = border.pop()
            if other == n or any(mask[y, x] >> other & 1 for y, x in comp):
                continue
            # A hole in a shape (a letter's counter) shows a different pen
            # through it; a miscoloured speck has the same pen as a neighbour,
            # so the LCD shows one flat area where the colours split.
            if not any(0 <= y + dy < H and 0 <= x + dx < W and ramp[y + dy, x + dx] == other
                       and pens[y + dy, x + dx] == pens[y, x]
                       for y, x in comp for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0))):
                continue
            ys = [y for y, _ in comp]
            xs = [x for _, x in comp]
            boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return boxes


def runs_along(edge: np.ndarray, axis: int, length: int) -> np.ndarray:
    """Cells of `edge` in straight runs of at least `length` along `axis`."""
    e = edge if axis == 0 else edge.T
    out = np.zeros_like(e)
    for c in range(e.shape[1]):
        col, start = e[:, c], None
        for i in range(len(col) + 1):
            on = i < len(col) and col[i]
            if on and start is None:
                start = i
            elif not on and start is not None:
                if i - start >= length:
                    out[start:i, c] = True
                start = None
    return out if axis == 0 else out.T


def seams(pens: np.ndarray, rgba: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Pixels on straight colour edges the LCD frame does not have: two
    neighbours with the same pen but clearly different colours, in a line of
    at least SEAM_RUN pixels (a paint rectangle or tile cutting through art)."""
    rgb = rgba[..., :3].astype(np.int32)
    out = np.zeros(pens.shape, bool)
    # Left/right neighbours differ: the edge runs vertically.
    h = (pens[:, 1:] == pens[:, :-1]) & (np.abs(rgb[:, 1:] - rgb[:, :-1]).sum(-1) >= SEAM_DIFF) \
        & (mask[:, 1:] != 0) & (mask[:, :-1] != 0)
    h = runs_along(h, 0, SEAM_RUN)
    out[:, 1:] |= h
    out[:, :-1] |= h
    v = (pens[1:] == pens[:-1]) & (np.abs(rgb[1:] - rgb[:-1]).sum(-1) >= SEAM_DIFF) \
        & (mask[1:] != 0) & (mask[:-1] != 0)
    v = runs_along(v, 1, SEAM_RUN)
    out[1:] |= v
    out[:-1] |= v
    return out


def components(mask: np.ndarray) -> list[tuple[tuple[int, int, int, int], int]]:
    """8-connected pieces of `mask` as (box, pixel count)."""
    seen = np.zeros(mask.shape, bool)
    out = []
    for y0, x0 in np.argwhere(mask):
        if seen[y0, x0]:
            continue
        seen[y0, x0] = True
        stack, xs, ys = [(y0, x0)], [], []
        while stack:
            y, x = stack.pop()
            ys.append(y)
            xs.append(x)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < H and 0 <= xx < W and mask[yy, xx] and not seen[yy, xx]:
                        seen[yy, xx] = True
                        stack.append((yy, xx))
        if len(xs) >= SEAM_RUN:
            out.append(((int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))), len(xs)))
    return out


def box_of(mask: np.ndarray):
    ys, xs = np.nonzero(mask)
    return (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())) if len(xs) else None


def panel(pens, rgba, ramp, boxes, hues, seam) -> Image.Image:
    lcd = LCD_GREYS[np.clip(pens, 0, 4)]
    col = rgba[..., :3]
    rm = hues[ramp, np.clip(pens, 0, 4)]
    sm = (lcd // 3).copy()
    sm[seam] = (255, 40, 40)
    gap = np.full((H, 4, 3), 40, np.uint8)
    strip = np.concatenate([lcd, gap, col, gap, rm, gap, sm], axis=1)
    img = Image.fromarray(strip, "RGB").resize((strip.shape[1] * SCALE, H * SCALE), Image.NEAREST)
    draw = ImageDraw.Draw(img)
    off = (2 * W + 8) * SCALE
    for x0, y0, x1, y1 in boxes:
        draw.rectangle([off + x0 * SCALE - 3, y0 * SCALE - 3, off + (x1 + 1) * SCALE + 2,
                        (y1 + 1) * SCALE + 2], outline=(255, 230, 0), width=2)
    return img


# --- Running scenarios -----------------------------------------------------------------

def review_scenario(job: dict) -> dict:
    sc, name, pack, args, frames, every, gc_cli, workdir, outdir = (
        job[k] for k in ("sc", "name", "pack", "args", "frames", "every", "gc_cli", "workdir", "outdir"))
    checks = {int(c["frame"]): c for c in sc["check"]}
    first = min(checks) if checks else max(1, frames - every * 8)
    wanted = sorted(set(checks) | set(range(first, frames + 1, every)) | {frames})
    tmp = Path(tempfile.mkdtemp(prefix=f"review-{name}-"))
    try:
        rec, pens_file = tmp / "rec.rgba", tmp / "pens.bin"
        cmd = [str(gc_cli), "run", *args, "--frames", str(frames), "--dump-from", str(first - 1),
               "--record", str(rec), "--dump-frames", str(pens_file)]
        proc = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True)
        if proc.returncode != 0:
            return {"name": name, "error": (proc.stderr or proc.stdout).strip()[-2000:], "frames": []}
        ramps = read_ramps(pack)
        hues = ramp_hues(len(ramps))
        n_pens = pens_file.stat().st_size // (W * H)
        n_rgba = rec.stat().st_size // (W * H * 4)
        results, seen, unique = [], {}, []
        with open(rec, "rb") as fr, open(pens_file, "rb") as fp:
            for f in wanted:
                # Frame f's dump is the one after first - 1, so index f - first.
                i = f - first
                if i < 0 or i >= min(n_pens, n_rgba):
                    continue
                fp.seek(i * W * H)
                pens = np.frombuffer(fp.read(W * H), np.uint8).reshape(H, W)
                fr.seek(i * W * H * 4)
                rgba = np.frombuffer(fr.read(W * H * 4), np.uint8).reshape(H, W, 4)
                mask = classify(pens, rgba, ramps)
                ramp = resolve(mask, len(ramps))
                boxes = strays(ramp, mask, pens, len(ramps))
                seam = seams(pens, rgba, mask)
                digest = zlib.crc32(rgba.tobytes())
                check = checks.get(f)
                if check is None and digest in seen:
                    results.append({"frame": f, "same_as": seen[digest]})
                    continue
                seen.setdefault(digest, f)
                unique.append((f, rgba[..., :3].copy()))
                coverage = 100.0 * np.count_nonzero(mask) / (W * H)
                used = np.bincount(ramp.ravel(), minlength=len(ramps) + 1)
                png = None
                if job["images"]:
                    png = outdir / f"{name}-{f:05d}.png"
                    panel(pens, rgba, ramp, boxes, hues, seam).save(png)
                pens_hash = f"{zlib.crc32(pens.tobytes()):08X}"
                hash_ok = None
                if check and "hash" in check:
                    hash_ok = pens_hash == check["hash"].upper()
                results.append({
                    "frame": f, "png": png.name if png else None, "coverage": coverage, "strays": boxes,
                    "seam": int(seam.sum()), "seam_boxes": components(seam),
                    "check": check is not None, "hash_ok": hash_ok,
                    "uncoloured_at": first_uncoloured(mask), "hash_checked": hash_ok is not None,
                    "uncoloured_box": box_of(mask == 0),
                    "pens": pens_hash, "rgba": f"{digest:08X}",
                    "ramps": [(ramps[r][1], int(c)) for r, c in enumerate(used[:-1]) if c],
                })
        sheet = None
        if job["images"]:
            sheet = outdir / f"{name}-sheet.png"
            contact_sheet(unique, sheet)
        return {"name": name, "frames": results, "ramps": ramps, "hues": hues.tolist(),
                "sheet": sheet.name if sheet else None,
                "first": first, "cmd": " ".join(quote(a) for a in [str(gc_cli), "run", *args])}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def contact_sheet(frames, path: Path, cols: int = 4, scale: int = 2):
    """The distinct coloured frames, labelled with their frame numbers."""
    if not frames:
        return
    rows = (len(frames) + cols - 1) // cols
    cw, ch = W * scale + 6, H * scale + 22
    sheet = Image.new("RGB", (cols * cw, rows * ch), (21, 22, 28))
    draw = ImageDraw.Draw(sheet)
    for i, (f, rgb) in enumerate(frames):
        x, y = (i % cols) * cw + 3, (i // cols) * ch + 18
        sheet.paste(Image.fromarray(rgb, "RGB").resize((W * scale, H * scale), Image.NEAREST), (x, y))
        draw.text((x, y - 15), f"frame {f}", fill=(220, 220, 220))
    sheet.save(path)


def first_uncoloured(mask):
    ys, xs = np.nonzero(mask == 0)
    return (int(xs[0]), int(ys[0])) if len(xs) else None


def quote(a: str) -> str:
    return f'"{a}"' if (" " in a or "(" in a) else a


# --- Judging -----------------------------------------------------------------------------

def judge_result(res: dict, sc: dict, bar: float, accept: list[dict]) -> dict:
    """Adds `issues`, `checks` and `verdict` to a scenario's review (see judge.py)."""
    frs = [f for f in res["frames"] if "same_as" not in f]
    for f in frs:
        f["ramps_by_name"] = {n: c for n, c in f["ramps"]}
    base = judge.read_baseline(res["name"])
    issues = judge.label_issues(judge.group_issues(frs, bar, SEAM_FLAG), res["name"], accept, base)
    new_frames = {f for i in issues if i["status"] == "new" for f in i["frames"]}
    specs = {int(c["frame"]): c for c in sc["check"]}
    checks = []
    for f in frs:
        if f["check"]:
            view = dict(f, ramps=f["ramps_by_name"])
            checks.append(judge.check_verdict(view, specs[f["frame"]],
                                              (base or {}).get("checks", {}).get(str(f["frame"])), new_frames))
    missing = sorted(set(specs) - {c["frame"] for c in checks})
    res.update(issues=issues, checks=checks, has_base=base is not None, missing_checks=missing,
               verdict="look" if missing else judge.scenario_verdict(checks, issues, base is not None))
    return res


def summary_line(res: dict) -> list[str]:
    """One line per scenario, then one per thing worth a look."""
    name = res["name"]
    if "error" in res:
        return [f"{name:32} ERROR  {res['error'].splitlines()[-1] if res['error'] else ''}"]
    counts = {}
    for c in res["checks"]:
        counts[c["verdict"]] = counts.get(c["verdict"], 0) + 1
    checks = ", ".join(f"{counts[v]} {v}" for v in judge.ORDER if v in counts) or "none"
    by = {}
    for i in res["issues"]:
        by[i["status"]] = by.get(i["status"], 0) + 1
    issues = ", ".join(f"{by[k]} {k}" for k in ("new", "known", "moved", "accepted") if k in by) or "none"
    worst = min((c["coverage"] for c in res["checks"]), default=100.0)
    out = [f"{name:32} {res['verdict'].upper():5}  checks: {checks} | issues: {issues} | worst check {worst:.1f}%"]
    for c in res["checks"]:
        reasons = [r for r in c["reasons"] if r != "new issue"]
        if reasons:
            out.append(f"    frame {c['frame']}: {'; '.join(reasons)}")
        elif c.get("ramps_lost") and c["verdict"] == "pack":
            out.append(f"    frame {c['frame']}: ramps no longer used: {', '.join(c['ramps_lost'])}")
    new = sorted((i for i in res["issues"] if i["status"] == "new"),
                 key=lambda i: (i["kind"] != "coverage", -len(i["frames"]), -i["worst"]))
    for i in new[:MAX_LINES]:
        out.append(f"    new {judge.describe(i)}")
    if len(new) > MAX_LINES:
        out.append(f"    ... {len(new) - MAX_LINES} more new issues in the summary")
    for f in res["missing_checks"]:
        out.append(f"    frame {f}: checked frame not recorded (scenario too short?)")
    return out


def summary_json(res: dict) -> dict:
    if "error" in res:
        return {"name": res["name"], "verdict": "error", "error": res["error"]}
    return {"name": res["name"], "verdict": res["verdict"], "baseline": res["has_base"],
            "checks": res["checks"], "issues": res["issues"], "missing_checks": res["missing_checks"],
            "sampled_frames": sum(1 for f in res["frames"] if "same_as" not in f),
            "pngs": {f["frame"]: f["png"] for f in res["frames"] if f.get("png")},
            "cmd": res["cmd"]}


# --- Report ----------------------------------------------------------------------------

def frame_flags(fr, bar):
    flags = []
    if fr["coverage"] < bar:
        flags.append(f"coverage {fr['coverage']:.1f}%")
    if fr["strays"]:
        flags.append(f"{len(fr['strays'])} stray")
    if fr["seam"] >= SEAM_FLAG:
        flags.append(f"{fr['seam']} seam px")
    if fr["hash_ok"] is False:
        flags.append("stale hash")
    return flags


def write_report(results: list[dict], out: Path, bar: float):
    rows, body = [], []
    for res in sorted(results, key=lambda r: r["name"]):
        name = res["name"]
        if "error" in res:
            rows.append(f"<tr class=bad><td><a href='#{name}'>{name}</a></td><td colspan=6>error</td></tr>")
            body.append(f"<h2 id='{name}'>{name}</h2><pre class=bad>{html.escape(res['error'])}</pre>")
            continue
        dupes = [f for f in res["frames"] if "same_as" in f]
        frs = [f for f in res["frames"] if "same_as" not in f]
        worst = min((f["coverage"] for f in frs), default=0)
        nstray = sum(len(f["strays"]) for f in frs)
        stale = sum(1 for f in frs if f["hash_ok"] is False)
        flagged = sum(1 for f in frs if frame_flags(f, bar))
        cls = "bad" if worst < bar or stale else ("warn" if flagged else "")
        maxseam = max((f["seam"] for f in frs), default=0)
        rows.append(f"<tr class='{cls}'><td><a href='#{name}'>{name}</a></td><td>{res['verdict']}</td><td>{len(frs)}</td>"
                    f"<td>{worst:.1f}%</td><td>{nstray}</td><td>{maxseam}</td><td>{stale}</td></tr>")
        legend = "".join(
            f"<span class=sw style='background:rgb{tuple(res['hues'][i][3])}'></span>{html.escape(r[1])} "
            for i, r in enumerate(res["ramps"]))
        body.append(f"<h2 id='{name}'>{name}</h2><p class=legend>{legend}"
                    f"<span class=sw style='background:rgb{UNCOLOURED}'></span>uncoloured</p>"
                    f"<p class=cmd>{html.escape(res['cmd'])} --frames F --origin-at X,Y</p>"
                    + "".join(f"<p class='issue {i['status']}'>{i['status']}: {html.escape(judge.describe(i))}"
                              f"{' (' + html.escape(i['reason']) + ')' if i.get('reason') else ''}</p>"
                              for i in res["issues"])
                    + f"<details><summary>contact sheet ({len(frs)} distinct frames"
                    f"{f', {len(dupes)} repeats skipped' if dupes else ''})</summary>"
                    f"<img class=sheet src='{res['sheet']}' loading=lazy></details>")
        for fr in frs:
            flags = frame_flags(fr, bar)
            tag = "check" if fr["check"] else "sample"
            info = f"frame {fr['frame']} ({tag}) · {fr['coverage']:.1f}% coloured"
            if fr["uncoloured_at"]:
                info += f" · first uncoloured at {fr['uncoloured_at'][0]},{fr['uncoloured_at'][1]}"
            if fr["strays"]:
                info += " · strays at " + ", ".join(f"{b[0]},{b[1]}" for b in fr["strays"][:8])
            ramps = ", ".join(f"{n} {c}" for n, c in sorted(fr["ramps"], key=lambda t: -t[1]))
            body.append(f"<div class='fr {'flag' if flags else ''}' data-flag='{1 if flags else 0}'>"
                        f"<div class=info>{html.escape(info)} <b>{html.escape(' · '.join(flags))}</b>"
                        f"<br><small>{html.escape(ramps)}</small></div>"
                        f"<img src='{fr['png']}' loading=lazy></div>")
    page = f"""<!DOCTYPE html><html><head><meta charset=utf-8><title>Colour pack review</title><style>
body{{background:#15161c;color:#ddd;font:14px system-ui,sans-serif;margin:20px}}
a{{color:#8cf}} table{{border-collapse:collapse}} td,th{{padding:3px 10px;border-bottom:1px solid #333;text-align:left}}
tr.bad td{{color:#f77}} tr.warn td{{color:#fc6}} .bad{{color:#f77}}
.fr{{margin:10px 0 18px}} .fr img{{image-rendering:pixelated;display:block}} .fr.flag .info b{{color:#fc6}}
.info{{margin-bottom:4px}} .legend{{line-height:1.9}} .sw{{display:inline-block;width:14px;height:14px;vertical-align:middle;margin:0 4px 0 10px;border:1px solid #555}}
.sheet{{image-rendering:pixelated;max-width:100%}} .cmd{{font:12px monospace;color:#999;word-break:break-all}} small{{color:#999}}
body.only .fr:not(.flag){{display:none}} .issue{{margin:2px 0;color:#999}} .issue.new{{color:#fc6}}
</style></head><body>
<h1>Colour pack review</h1>
<p>Panels: LCD · with pack · ramp map (each ramp its own hue; magenta uncoloured; yellow boxes stray specks)
· seams (red: straight colour edges where the LCD frame has none, e.g. a paint rectangle cutting through art).
Bar: {bar}% coloured. <label><input type=checkbox onchange="document.body.classList.toggle('only',this.checked)"> flagged frames only</label></p>
<table><tr><th>scenario</th><th>verdict</th><th>frames</th><th>worst coverage</th><th>strays</th><th>most seam px</th><th>stale hashes</th></tr>
{''.join(rows)}</table>
{''.join(body)}
</body></html>"""
    (out / "index.html").write_text(page, encoding="utf8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("games", nargs="*", help="only scenarios or packs whose name contains one of these")
    ap.add_argument("--emulator", type=Path, help="COMplete's emulator folder (default: found beside this repository)")
    ap.add_argument("--roms", type=Path, help="ROM folder (default: the emulator checkout's Roms)")
    ap.add_argument("--out", type=Path, default=ROOT / "review", help="report folder (default: review/)")
    ap.add_argument("--every", type=int, default=100, help="also sample a frame every N frames (default 100)")
    ap.add_argument("--bar", type=float, default=95.0, help="coverage below this is flagged (default 95)")
    ap.add_argument("--bless", action="store_true",
                    help="record this run as the baseline (tests/baselines/): after looking at what it flags")
    ap.add_argument("--no-images", dest="images", action="store_false",
                    help="judge only: no PNGs or HTML report (faster)")
    ap.add_argument("--json", type=Path, help="summary file (default: OUT/summary.json)")
    ap.add_argument("--jobs", type=int, default=3,
                    help="scenarios run at once (default 3; each records up to ~1 GB of frames in TEMP)")
    a = ap.parse_args()

    emulator, gc_cli = find_emulator(a.emulator)
    roms = (a.roms or emulator.parent / "Roms").resolve()
    a.out.mkdir(parents=True, exist_ok=True)
    if not a.games and a.images:
        for old in a.out.glob("*.png"):
            old.unlink()

    jobs = []
    for path in scenario_files(emulator):
        sc = read_scenario(path)
        if "colour_pack" not in sc:
            continue
        pack = ROOT / "packs" / sc["colour_pack"]
        name = path.stem
        if a.games and not any(g.lower() in name.lower() or g.lower() in pack.stem.lower() for g in a.games):
            continue
        if not pack.exists():
            print(f"{name}: {pack.name} not in packs/, skipped")
            continue
        frames = int(sc.get("frames") or max(int(c["frame"]) for c in sc["check"]))
        jobs.append({"sc": sc, "name": name, "pack": pack, "args": run_args(sc, pack, roms),
                     "frames": frames, "every": a.every, "gc_cli": gc_cli.resolve(),
                     "workdir": emulator, "outdir": a.out.resolve(), "images": a.images})
    if not jobs:
        sys.exit("no colour scenarios matched")

    accept = judge.read_accept()
    scenarios = {j["name"]: j["sc"] for j in jobs}
    results, lines = [], []
    with cf.ThreadPoolExecutor(a.jobs) as pool:
        for res in pool.map(review_scenario, jobs):
            if "error" not in res:
                judge_result(res, scenarios[res["name"]], a.bar, accept)
            results.append(res)
            lines += summary_line(res)
            print("\n".join(summary_line(res)), flush=True)

    ok = [r for r in results if "error" not in r]
    if a.bless:
        for res in ok:
            path = judge.write_baseline(res["name"], judge.make_baseline(res["checks"], res["issues"]))
        print(f"blessed {len(ok)} baseline(s) in {judge.BASELINES.relative_to(ROOT).as_posix()}/")
    tally = {}
    for r in results:
        v = r.get("verdict", "error")
        tally[v] = tally.get(v, 0) + 1
    print("verdicts: " + ", ".join(f"{tally[v]} {v}" for v in [*judge.ORDER, "error"] if v in tally))
    summary = a.json or a.out / "summary.json"
    summary.parent.mkdir(parents=True, exist_ok=True)
    summary.write_text(json.dumps({"bar": a.bar, "scenarios": [summary_json(r) for r in results]}, indent=1),
                       encoding="utf8")
    print(f"summary: {summary.resolve()}")
    if a.images:
        write_report(results, a.out, a.bar)
        print(f"report: {(a.out / 'index.html').resolve()}")
    bad = any(r.get("verdict") in ("look", "error") for r in results)
    return 1 if bad and not a.bless else 0


if __name__ == "__main__":
    sys.exit(main())
