#!/usr/bin/env python3
"""Re-renders the README screenshots (docs/images/<pack>.png) with the current
packs, from the scenario frames they were taken from.

    python tools/screenshots.py [PACK ...]            # update changed screenshots
    python tools/screenshots.py --check [PACK ...]    # report only; exit 1 if any would change
    python tools/screenshots.py --find PACK [--rev REV]

SHOTS below records each screenshot's scenario, frame and the CRC32 of that
frame's LCD pens, which no pack changes. A screenshot is rewritten only when
its pixels change, so unchanged ones keep their bytes, and never when the
frame's pens differ from the recorded CRC: then the emulator or the scenario
has changed, not the pack, and the run no longer shows the same moment. If the
new moment is wanted, take its CRC from --find and update SHOTS.
Screenshots taken from a hand-played run (HAND_PLAYED) can't be replayed: the
tool lists them, and they are checked by eye after a change to their pack.

--find looks for the frame a screenshot shows, for a new screenshot or one
missing from SHOTS: it renders every frame of the pack's scenarios with the
pack as of git revision REV (default HEAD; give the revision the screenshot
was taken at) and prints the closest frame. A distance of 0 is an exact match.
It records each run in TEMP: about 128 MB per 1,000 frames.

Needs the COMplete checkout beside this repository (or --emulator), its release
gc-cli built, the ROMs (--roms, default the checkout's `Roms` folder), numpy
and Pillow.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

import numpy as np
from PIL import Image

from emulator import ROOT, find_emulator, scenario_files
from review import W, H, read_scenario, run_args

IMAGES = ROOT / "docs" / "images"

# Screenshot (pack name) -> (scenario, frame, CRC32 of the frame's pens).
SHOTS = {
    "batman-and-robin": ("batman-colour", 4300, "FE43E57E"),
    "castlevania-sotn-proto": ("castlevania-castle-colour", 524, "4C425F9E"),
    "duke-nukem-3d": ("duke-nukem-3d-colour", 4300, "99ACCC55"),
    "fighters-megamix": ("fighters-megamix-fight-colour", 99, "2311536F"),
    "henry": ("henry-colour", 23, "ECD60751"),
    "indy-500": ("indy-500-colour", 2297, "DD1ED89E"),
    "internet": ("internet-colour", 85, "51C458BE"),
    "jeopardy": ("jeopardy-colour", 4492, "4758530B"),
    "lights-out": ("lights-out-colour", 1884, "0C9FDB37"),
    "lost-world": ("lost-world-colour", 4500, "4237B370"),
    "monopoly": ("monopoly-board-colour", 4600, "236304AB"),
    "mortal-kombat-trilogy": ("mkt-street-colour", 1099, "755F0654"),
    "quiz-wiz": ("quiz-wiz-colour", 2629, "1C9EDE0C"),
    "resident-evil-2": ("re2-colour", 4185, "912FE25D"),
    "scrabble": ("scrabble-colour", 2788, "F4FEFDB8"),
    "tiger-casino": ("tiger-casino-colour", 2873, "646FFA08"),
    "tiger-web-link": ("web-link-colour", 1649, "F181534D"),
    "wheel-of-fortune-2": ("wheel-of-fortune-2-colour", 1885, "7D1AB2AA"),
    "wheel-of-fortune": ("wheel-of-fortune-colour", 1393, "BD618768"),
    "williams-arcade-classics": ("williams-arcade-classics-colour", 2545, "12CF78A8"),
}

# Screenshots from hand-played runs, with the scenario frame closest to each
# (the same scene), to check a pack change against by eye.
HAND_PLAYED = {
    "centipede": ("centipede-updated-colour", 3742),
    "frogger": ("frogger-colour", 3863),
    "sonic-jam": ("sonic-jam-colour", 3201),
}


def scenarios(emulator: Path) -> dict[str, Path]:
    return {p.stem: p for p in scenario_files(emulator)}


def render(gc_cli: Path, emulator: Path, roms: Path, scenario: Path, pack: Path, frame: int) -> tuple[np.ndarray, str]:
    """The frame of a scenario's run with `pack`, as RGB, and the CRC32 of its pens."""
    with tempfile.TemporaryDirectory() as tmp:
        shot, pens = Path(tmp) / "shot.png", Path(tmp) / "pens.bin"
        proc = subprocess.run([str(gc_cli), "run", *run_args(read_scenario(scenario), pack, roms),
                               "--frames", str(frame), "--screenshot", str(shot),
                               "--dump-from", str(frame - 1), "--dump-frames", str(pens)],
                              cwd=emulator, capture_output=True, text=True)
        if proc.returncode != 0:
            sys.exit(f"{scenario.stem}: gc-cli failed: {(proc.stderr or proc.stdout).strip()[-500:]}")
        return np.asarray(Image.open(shot).convert("RGB")), f"{zlib.crc32(pens.read_bytes()[-W * H:]):08X}"


def save(rgb: np.ndarray, path: Path) -> None:
    """Writes `rgb` as a palette PNG when it has at most 256 colours, as the
    screenshots are, else as RGB."""
    img = Image.fromarray(rgb, "RGB")
    colours = img.getcolors(256)
    if colours is None:
        img.save(path, optimize=True)
        return
    palette = [c for _, c in colours]
    index = np.zeros(1 << 24, np.uint8)
    keys = [(r << 16) | (g << 8) | b for r, g, b in palette]
    index[keys] = np.arange(len(palette), dtype=np.uint8)
    flat = rgb.astype(np.uint32)
    pens = index[(flat[..., 0] << 16) | (flat[..., 1] << 8) | flat[..., 2]]
    out = Image.fromarray(pens, "P")
    out.putpalette([v for c in palette for v in c])
    out.save(path, optimize=True)


def update(a, emulator: Path, gc_cli: Path, roms: Path) -> int:
    known = SHOTS | HAND_PLAYED
    for name in a.packs:
        if name not in known:
            sys.exit(f"{name}: no screenshot recorded (see --find)")
    scen = scenarios(emulator)
    changed = moved = 0
    for name, (scenario, frame, pens_crc) in SHOTS.items():
        if a.packs and name not in a.packs:
            continue
        if scenario not in scen:
            sys.exit(f"{name}: scenario {scenario} not found")
        path = IMAGES / f"{name}.png"
        rgb, crc = render(gc_cli, emulator, roms, scen[scenario], ROOT / "packs" / f"{name}.gcpack", frame)
        if crc != pens_crc:
            moved += 1
            print(f"{name:28} SKIPPED: frame {frame} of {scenario} is no longer the same moment "
                  f"(pens {crc}, recorded {pens_crc}); the emulator or scenario changed")
            continue
        old =np.asarray(Image.open(path).convert("RGB")) if path.exists() else None
        if old is not None and old.shape == rgb.shape and np.array_equal(old, rgb):
            print(f"{name:28} unchanged")
            continue
        changed += 1
        diff = "new" if old is None or old.shape != rgb.shape else f"{int(np.any(old != rgb, axis=2).sum())} px differ"
        if a.check:
            print(f"{name:28} would change ({diff})")
        else:
            save(rgb, path)
            print(f"{name:28} updated ({diff})")
    for name, (scenario, frame) in HAND_PLAYED.items():
        if not a.packs or name in a.packs:
            print(f"{name:28} hand-played: check by eye (closest scenario frame: {scenario} {frame})")
    return 1 if moved or (a.check and changed) else 0


def find(a, emulator: Path, gc_cli: Path, roms: Path) -> int:
    if len(a.packs) != 1:
        sys.exit("--find takes one pack name")
    name = a.packs[0]
    target = np.asarray(Image.open(IMAGES / f"{name}.png").convert("RGB")).astype(np.int32)
    blob = subprocess.run(["git", "-C", str(ROOT), "show", f"{a.rev}:packs/{name}.gcpack"], capture_output=True)
    if blob.returncode != 0:
        sys.exit(f"{name}.gcpack not found at {a.rev}")
    best, failed = None, False
    tmp = Path(tempfile.mkdtemp(prefix="screenshots-"))
    try:
        pack = tmp / f"{name}.gcpack"
        pack.write_bytes(blob.stdout)
        for path in scenario_files(emulator):
            sc = read_scenario(path)
            if Path(sc.get("colour_pack", "")).stem != name:
                continue
            frames = int(sc.get("frames") or max(int(c["frame"]) for c in sc["check"]))
            rec, pens = tmp / "rec.rgba", tmp / "pens.bin"
            rec.unlink(missing_ok=True)
            pens.unlink(missing_ok=True)
            proc = subprocess.run([str(gc_cli), "run", *run_args(sc, pack, roms), "--frames", str(frames),
                                   "--dump-from", "0", "--record", str(rec), "--dump-frames", str(pens)],
                                  cwd=emulator, capture_output=True, text=True)
            if proc.returncode != 0:
                print(f"{path.stem}: gc-cli failed, skipped: {(proc.stderr or proc.stdout).strip()[-500:]}",
                      file=sys.stderr)
                failed = True
                continue
            with open(rec, "rb") as f, open(pens, "rb") as fp:
                for i in range(rec.stat().st_size // (W * H * 4)):
                    rgb = np.frombuffer(f.read(W * H * 4), np.uint8).reshape(H, W, 4)[..., :3]
                    frame_pens = fp.read(W * H)
                    d = int(np.abs(rgb.astype(np.int32) - target).sum())
                    if best is None or d < best[0]:
                        # Dump i is frame i + 1.
                        best = (d, path.stem, i + 1, f"{zlib.crc32(frame_pens):08X}")
                    if d == 0:
                        break
            if best and best[0] == 0:
                break
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if best is None:
        sys.exit(f"no scenario using {name}.gcpack could run" if failed else f"no scenario uses {name}.gcpack")
    d, scenario, frame, crc = best
    if d == 0:
        print(f'{name}: {scenario} frame {frame} (exact). For SHOTS:\n    "{name}": ("{scenario}", {frame}, "{crc}"),')
    else:
        print(f'{name}: closest is {scenario} frame {frame} (distance {d}), so likely hand-played. '
              f'For HAND_PLAYED:\n    "{name}": ("{scenario}", {frame}),')
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("packs", nargs="*", help="screenshots to render, by pack name (default: all)")
    ap.add_argument("--check", action="store_true", help="report screenshots that would change, writing nothing")
    ap.add_argument("--find", action="store_true", help="find the scenario frame a screenshot shows")
    ap.add_argument("--rev", default="HEAD", help="with --find, the git revision of the pack to render with")
    ap.add_argument("--emulator", type=Path, help="COMplete's emulator folder (default: found beside this repository)")
    ap.add_argument("--roms", type=Path, help="ROM folder (default: the emulator checkout's Roms)")
    a = ap.parse_args()
    emulator, gc_cli = find_emulator(a.emulator)
    roms = (a.roms or emulator.parent / "Roms").resolve()
    return (find if a.find else update)(a, emulator, gc_cli.resolve(), roms)


if __name__ == "__main__":
    sys.exit(main())
