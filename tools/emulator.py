"""Finding the COMplete emulator checkout and its gc-cli, for the tools that run
scenarios (check.py, review.py)."""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCENARIOS = ROOT / "tests" / "scenarios"
GC_CLI = Path("target") / "release" / ("gc-cli.exe" if os.name == "nt" else "gc-cli")


def find_emulator(given: Path | None) -> tuple[Path, Path]:
    """COMplete's `emulator` folder (`given`, or the first checkout beside this
    repository with a release gc-cli built) and its gc-cli; exits if missing."""
    emulator = given or next(
        (p / "emulator" for p in sorted(ROOT.parent.iterdir())
         if (p / "emulator" / "tests" / "scenarios").is_dir() and (p / "emulator" / GC_CLI).exists()),
        None)
    if emulator is None:
        sys.exit("COMplete checkout not found beside this repository; pass --emulator")
    gc_cli = emulator / GC_CLI
    if not gc_cli.exists():
        sys.exit(f"{gc_cli} not found; build it with cargo build --release -p gc-cli")
    return emulator, gc_cli


def scenario_files(emulator: Path) -> list[Path]:
    """Every colour scenario: this repository's, then the few the emulator keeps
    to test its colour pipeline (those without `colour_pack` are left out by
    the callers that need a pack)."""
    own = sorted(SCENARIOS.glob("*.toml"))
    names = {p.name for p in own}
    kept = [p for p in sorted((emulator / "tests" / "scenarios").glob("*-colour*.toml")) if p.name not in names]
    return own + kept
