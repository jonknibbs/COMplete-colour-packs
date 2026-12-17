"""Judging a colour review without looking at it: groups the problems review.py
finds per frame into issues across frames, matches them against the accept
list (tests/review-accept.toml) and the scenario's baseline
(tests/baselines/<scenario>.json, written by `review.py --bless`), and gives
each checked frame and each scenario a verdict.

Verdicts, most serious first:
  look    something got worse, or an issue that is neither accepted nor in
          the baseline: open the images
  drift   the LCD frame changed (emulator or input), colour is no worse:
          safe to re-bless the scenario's hashes
  pack    same LCD frame, different colour (a pack edit), no worse
  new     no baseline yet, and nothing flagged beyond the accept list
  same    matches the baseline

Pure functions and small file readers only, so tools/test_judge.py can test
them without the emulator.
"""

from __future__ import annotations

import ast
import fnmatch
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINES = ROOT / "tests" / "baselines"
ACCEPT = ROOT / "tests" / "review-accept.toml"

NEAR = 6  # px: an issue this close to another of its kind is the same one
COVERAGE_DROP = 0.5  # percentage points below the baseline counted as worse
SEAM_GROWTH = 40  # seam pixels above the baseline counted as worse
SEAM_GAP = 8  # px between seam pieces in one frame that make them one seam
RAMP_MIN = 20  # px: a ramp used less than this does not count as used
ORDER = ["look", "drift", "pack", "new", "same"]


# --- TOML subset (scenarios, the accept list) --------------------------------------------

def strip_comment(line: str) -> str:
    out, quoted = [], False
    for ch in line:
        if ch == '"':
            quoted = not quoted
        elif ch == "#" and not quoted:
            break
        out.append(ch)
    return "".join(out).strip()


def parse_value(text: str):
    text = re.sub(r"\btrue\b", "True", re.sub(r"\bfalse\b", "False", text))
    return ast.literal_eval(text)


def read_toml(text: str) -> dict:
    """Top-level keys and arrays of tables ([[name]]) with simple values,
    lists possibly over several lines: all the scenarios and accept list use."""
    top: dict = {}
    table = top
    pending = ""
    for raw in text.splitlines():
        line = strip_comment(raw)
        if pending:
            pending += " " + line
            if pending.count("[") > pending.count("]"):
                continue
            line, pending = pending, ""
        if not line:
            continue
        m = re.fullmatch(r"\[\[\s*([\w-]+)\s*\]\]", line)
        if m:
            table = {}
            top.setdefault(m.group(1), []).append(table)
            continue
        key, _, value = line.partition("=")
        value = value.strip()
        if value.startswith("[") and value.count("[") > value.count("]"):
            pending = line
            continue
        table[key.strip()] = parse_value(value)
    return top


# --- Accept list and baselines -----------------------------------------------------------

def read_accept(path: Path = ACCEPT) -> list[dict]:
    if not path.exists():
        return []
    entries = read_toml(path.read_text(encoding="utf8")).get("accept", [])
    for e in entries:
        missing = [k for k in ("scenario", "kind", "reason") if k not in e]
        if missing:
            raise ValueError(f"{path.name}: accept entry {e} lacks {', '.join(missing)}")
        if e["kind"] not in ("stray", "seam", "coverage"):
            raise ValueError(f"{path.name}: unknown kind {e['kind']!r} (stray, seam or coverage)")
    return entries


def baseline_path(scenario: str) -> Path:
    return BASELINES / f"{scenario}.json"


def read_baseline(scenario: str) -> dict | None:
    p = baseline_path(scenario)
    return json.loads(p.read_text(encoding="utf8")) if p.exists() else None


def make_baseline(checks: list[dict], issues: list[dict]) -> dict:
    """What a blessed review remembers: each checked frame's hashes and
    metrics (from check_verdict), and every issue not on the accept list
    (now known)."""
    return {
        "checks": {str(c["frame"]): {
            "pens": c["pens"], "rgba": c["rgba"], "coverage": round(c["coverage"], 2),
            "strays": c["strays"], "seam": c["seam"], "ramps": c["ramps"],
        } for c in checks},
        "issues": [{"kind": i["kind"], "at": i["at"], "box": i["box"], "worst": i["worst"], "frames": i["frames"]}
                   for i in issues if i["status"] != "accepted"],
    }


def write_baseline(scenario: str, base: dict) -> Path:
    """One check or issue per line, so a re-bless diffs readably."""
    p = baseline_path(scenario)
    p.parent.mkdir(parents=True, exist_ok=True)
    lines = ["{", '  "checks": {']
    items = list(base["checks"].items())
    for n, (frame, c) in enumerate(items):
        lines.append(f"    {json.dumps(frame)}: {json.dumps(c, sort_keys=True)}{',' if n < len(items) - 1 else ''}")
    lines += ["  },", '  "issues": [']
    for n, i in enumerate(base["issues"]):
        lines.append(f"    {json.dumps(i)}{',' if n < len(base['issues']) - 1 else ''}")
    lines += ["  ]", "}", ""]
    with open(p, "w", encoding="utf8", newline="\n") as f:  # LF, as .gitattributes wants
        f.write("\n".join(lines))
    return p


# --- Issues across frames ----------------------------------------------------------------

def near(a: tuple[int, int], b: tuple[int, int], tol: int = NEAR) -> bool:
    return abs(a[0] - b[0]) <= tol and abs(a[1] - b[1]) <= tol


def touches(a, b, tol: int = NEAR) -> bool:
    """Boxes (x0, y0, x1, y1) overlap or lie within tol px of each other."""
    return a[0] <= b[2] + tol and b[0] <= a[2] + tol and a[1] <= b[3] + tol and b[1] <= a[3] + tol


def union(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


def parse_at(s: str) -> tuple[int, int]:
    x, y = s.split(",")
    return int(x), int(y)


def merge_seams(boxes: list) -> list:
    """One frame's seam pieces as lines: pieces within SEAM_GAP px join (a
    dashed edge is one seam). Items are (box, px)."""
    out = [[list(b), px] for b, px in boxes]
    merged = True
    while merged:
        merged = False
        for i in range(len(out)):
            for j in range(i + 1, len(out)):
                if touches(out[i][0], out[j][0], SEAM_GAP):
                    out[i] = [union(out[i][0], out[j][0]), out[i][1] + out[j][1]]
                    del out[j]
                    merged = True
                    break
            if merged:
                break
    return [(tuple(b), px) for b, px in out]


def same_place(issue: dict, kind: str, box) -> bool:
    """Whether a problem of `kind` at `box` is this issue: the same kind and,
    for strays, within NEAR px; for seams, overlapping boxes; coverage is one
    issue per scenario."""
    if issue["kind"] != kind:
        return False
    if kind == "coverage":
        return True
    if kind == "seam":
        return touches(issue["box"], box, NEAR)
    return near(parse_at(issue["at"]), (box[0], box[1]))


def frame_issues(fr: dict, bar: float, seam_flag: int) -> list[dict]:
    """One frame's problems: coverage under the bar, each stray speck, and each
    seam line when the frame has enough seam pixels to be flagged."""
    out = []
    if fr["coverage"] < bar:
        out.append({"kind": "coverage", "box": fr.get("uncoloured_box"), "value": fr["coverage"]})
    for box in fr["strays"]:
        out.append({"kind": "stray", "box": tuple(box), "value": 1})
    if fr["seam"] >= seam_flag:
        for box, px in merge_seams(fr.get("seam_boxes", [])):
            out.append({"kind": "seam", "box": tuple(box), "value": px})
    return out


def group_issues(frames: list[dict], bar: float, seam_flag: int) -> list[dict]:
    """The same problem in several frames as one issue (see same_place).
    `worst` is the lowest coverage, or the largest stray/seam size seen."""
    groups: list[dict] = []
    for fr in frames:
        for it in frame_issues(fr, bar, seam_flag):
            box = it["box"] or (0, 0, 0, 0)
            g = next((g for g in groups if same_place(g, it["kind"], box)), None)
            if g is None:
                g = {"kind": it["kind"], "at": f"{box[0]},{box[1]}", "box": list(box),
                     "frames": [], "worst": it["value"]}
                groups.append(g)
            elif it["kind"] == "seam":
                g["box"] = union(g["box"], box)
            if fr["frame"] not in g["frames"]:
                g["frames"].append(fr["frame"])
            g["worst"] = min(g["worst"], it["value"]) if it["kind"] == "coverage" else max(g["worst"], it["value"])
    return groups


def frames_in(spec: str, frames: list[int]) -> bool:
    lo, _, hi = str(spec).partition("-")
    lo_i, hi_i = int(lo), int(hi or lo)
    return all(lo_i <= f <= hi_i for f in frames)


def accepted_by(issue: dict, scenario: str, accept: list[dict]) -> dict | None:
    for e in accept:
        if not fnmatch.fnmatchcase(scenario, e["scenario"]) or e["kind"] != issue["kind"]:
            continue
        if "frames" in e and not frames_in(e["frames"], issue["frames"]):
            continue
        if issue["kind"] == "coverage":
            if issue["worst"] >= float(e.get("min_coverage", 0)):
                return e
            continue
        if "at" in e and not any(same_place(issue, issue["kind"], (*parse_at(p), *parse_at(p))) for p in e["at"]):
            continue
        if "max" in e and issue["worst"] > int(e["max"]):
            continue
        return e
    return None


def known_in(issue: dict, base: dict | None) -> bool:
    if not base:
        return False
    for b in base.get("issues", []):
        if b["kind"] != issue["kind"]:
            continue
        if issue["kind"] == "coverage":
            return issue["worst"] >= b["worst"] - COVERAGE_DROP
        x, y = parse_at(b["at"])
        if same_place(issue, b["kind"], b.get("box") or (x, y, x, y)):
            return True
    return False


def label_issues(issues: list[dict], scenario: str, accept: list[dict], base: dict | None) -> list[dict]:
    """Sets each issue's status: accepted (with the reason), known (in the
    baseline), moved or new. Strays on moving sprites land somewhere else after
    any change of input, so a stray the baseline has no spot for is `moved`
    while the scenario has no more stray spots than the baseline did."""
    for i in issues:
        e = accepted_by(i, scenario, accept)
        if e:
            i["status"], i["reason"] = "accepted", e["reason"]
        elif known_in(i, base):
            i["status"] = "known"
        else:
            i["status"] = "new"
    if base:
        budget = sum(1 for b in base.get("issues", []) if b["kind"] == "stray")             - sum(1 for i in issues if i["kind"] == "stray" and i["status"] == "known")
        for i in issues:
            if i["kind"] == "stray" and i["status"] == "new" and budget > 0:
                i["status"] = "moved"
                budget -= 1
    return issues


# --- Verdicts ----------------------------------------------------------------------------

def check_verdict(fr: dict, check: dict, base_check: dict | None, new_frames: set[int]) -> dict:
    """A checked frame's verdict and the reasons for it."""
    reasons = []
    expect_pens = (check.get("hash") or (base_check or {}).get("pens") or "").upper()
    pens_changed = bool(expect_pens) and fr["pens"] != expect_pens
    expect_rgba = (check.get("rgba_hash") or (base_check or {}).get("rgba") or "").upper()
    rgba_changed = bool(expect_rgba) and fr["rgba"] != expect_rgba
    if fr["frame"] in new_frames:
        reasons.append("new issue")
    lost, gained = [], []
    if base_check:
        if fr["coverage"] < base_check["coverage"] - COVERAGE_DROP:
            reasons.append(f"coverage {base_check['coverage']:.1f}->{fr['coverage']:.1f}%")
        if fr["seam"] > base_check["seam"] + SEAM_GROWTH:
            reasons.append(f"seam px {base_check['seam']}->{fr['seam']}")
        used = {k for k, v in fr["ramps"].items() if v >= RAMP_MIN}
        was = {k for k, v in base_check["ramps"].items() if v >= RAMP_MIN}
        lost, gained = sorted(was - used), sorted(used - was)
    if reasons:
        verdict = "look"
    elif pens_changed:
        verdict = "drift"
    elif rgba_changed:
        verdict = "pack"
    elif base_check:
        verdict = "same"
    else:
        verdict = "new"
    out = {"frame": fr["frame"], "verdict": verdict, "pens": fr["pens"], "rgba": fr["rgba"],
           "pens_expected": expect_pens or None, "coverage": round(fr["coverage"], 2), "reasons": reasons,
           "strays": len(fr["strays"]), "seam": fr["seam"], "ramps": fr["ramps"]}
    if base_check:
        out["base_coverage"] = base_check["coverage"]
    if lost or gained:
        out["ramps_lost"], out["ramps_gained"] = lost, gained
    return out


def scenario_verdict(checks: list[dict], issues: list[dict], has_base: bool) -> str:
    vs = {c["verdict"] for c in checks}
    if any(i["status"] == "new" for i in issues):
        vs.add("look")
    if not has_base:
        vs.add("new")
    return min(vs, key=ORDER.index) if vs else ("same" if has_base else "new")


def frame_span(frames: list[int]) -> str:
    return f"{frames[0]}" if len(frames) == 1 else f"{min(frames)}-{max(frames)}"


def describe(issue: dict) -> str:
    n = len(issue["frames"])
    where = f"frame {issue['frames'][0]}" if n == 1 else f"{n} frames ({frame_span(issue['frames'])})"
    if issue["kind"] == "coverage":
        return f"coverage down to {issue['worst']:.1f}% in {where}"
    size = f", {issue['worst']} px" if issue["kind"] == "seam" else ""
    return f"{issue['kind']} at {issue['at']}{size} in {where}"
