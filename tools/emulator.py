"""Finding the COMplete emulator checkout and its gc-cli, for the tools that run
scenarios (check.py, review.py)."""

from __future__ import annotations

import functools
import os
import re
import sys
import zlib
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


@functools.lru_cache(maxsize=None)
def carts_by_crc(roms: Path) -> dict[str, Path]:
    """The cartridge images in `roms` by the CRC-32 of their file."""
    carts: dict[str, Path] = {}
    for p in sorted(roms.iterdir()):
        if p.suffix.lower() in (".tgc", ".bin") and p.is_file():
            carts.setdefault(f"{zlib.crc32(p.read_bytes()):08X}", p)
    return carts


def find_cart(cart: str, roms: Path) -> Path:
    """A scenario's `cart`: the CRC-32 of a cartridge in `roms`, or a file name."""
    if re.fullmatch(r"[0-9A-Fa-f]{8}", cart):
        found = carts_by_crc(roms).get(cart.upper())
        if found is None:
            sys.exit(f"no cartridge with CRC-32 {cart.upper()} in {roms}")
        return found
    return roms / cart  # an absolute path stays as it is


def scenario_files(emulator: Path) -> list[Path]:
    """Every colour scenario: this repository's, then the few the emulator keeps
    to test its colour pipeline (those without `colour_pack` are left out by
    the callers that need a pack)."""
    own = sorted(SCENARIOS.glob("*.toml"))
    names = {p.name for p in own}
    kept = [p for p in sorted((emulator / "tests" / "scenarios").glob("*-colour*.toml")) if p.name not in names]
    return own + kept
