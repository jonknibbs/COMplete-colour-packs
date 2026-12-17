#!/usr/bin/env python3
"""Runs this repository's colour scenarios (tests/scenarios/*.toml) with the
emulator's `gc-cli check`, against the packs in packs/.

    python tools/check.py [SCENARIO ...] [--bless] [--skip-slow] [--emulator DIR]

Needs the COMplete checkout beside this repository (or --emulator), its release
gc-cli built, and the ROMs (the checkout's `Roms` folder, or GC_ROM_DIR).
Scenarios may name a `fixture`: those come from the emulator's tests/fixtures.
Bless only after viewing the frames (tools/review.py, or a failing check's PNG
in the emulator's target/check/).
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from emulator import ROOT, SCENARIOS, find_emulator


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("scenarios", nargs="*", help="scenario names (default: all)")
    ap.add_argument("--bless", action="store_true", help="record the current hashes")
    ap.add_argument("--skip-slow", action="store_true", help="leave out scenarios marked slow = true")
    ap.add_argument("--emulator", type=Path, help="COMplete's emulator folder (default: found beside this repository)")
    a = ap.parse_args()
    emulator, gc_cli = find_emulator(a.emulator)
    cmd = [str(gc_cli.resolve()), "check", "--dir", str(SCENARIOS), *a.scenarios]
    if a.bless:
        cmd.append("--bless")
    if a.skip_slow:
        cmd.append("--skip-slow")
    env = dict(os.environ, GC_COLOUR_PACKS=str(ROOT / "packs"))
    return subprocess.run(cmd, cwd=emulator, env=env).returncode


if __name__ == "__main__":
    sys.exit(main())
