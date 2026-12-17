#!/usr/bin/env python3
"""Checks every colour pack's structure, and that README.md lists each pack
with its cartridge CRC and a screenshot. Needs no ROMs and no packages.

    python tools/validate.py [repository root]

Exits with status 1 if any pack has a problem.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HEADER = "gc-colour-pack 1"
SOURCES = ("cart", "kernel")


def check_pack(pack: Path, table: dict[str, str], screenshots: set[str]) -> tuple[list[str], list[str]]:
    """(errors, notes) for one pack."""
    errors, notes = [], []
    lines = pack.read_text(encoding="utf8").split("\n")
    if lines[0] != HEADER:
        errors.append(f"first line is {lines[0]!r}, not {HEADER!r}")
    ramps, used, cart, i = set(), set(), None, 1
    while i < len(lines):
        line, where = lines[i], f"line {i + 1}"
        f = line.split()
        i += 1
        if not f:
            continue
        try:
            if f[0] == "cart":
                if len(f) != 3 or not re.fullmatch(r"[0-9A-F]{8}", f[1]):
                    errors.append(f"{where}: cart <CRC32> <size hex>")
                cart = f[1]
            elif f[0] == "name":
                pass
            elif f[0] == "ramp":
                if len(f) != 8:
                    errors.append(f"{where}: ramp <index> <name> and five r,g,b colours")
                    continue
                for colour in f[3:]:
                    rgb = [int(v) for v in colour.split(",")]
                    if len(rgb) != 3 or not all(0 <= v <= 255 for v in rgb):
                        errors.append(f"{where}: bad colour {colour}")
                if f[1] in ramps:
                    errors.append(f"{where}: ramp {f[1]} defined twice")
                ramps.add(f[1])
            elif f[0] == "region":
                if len(f) != 6 or f[1] not in SOURCES:
                    errors.append(f"{where}: region <source> <offset hex> <stride> <width> <height>")
                    continue
                int(f[2].split(".")[0], 16)
                width, height = int(f[4]), int(f[5])
                rows = lines[i:i + height]
                if len(rows) < height:
                    errors.append(f"{where}: region has {len(rows)} of {height} rows")
                for k, row in enumerate(rows):
                    if len(row) > width:
                        errors.append(f"line {i + k + 1}: row is {len(row)} pixels, region is {width} wide")
                    used |= set(row) - {"."}
                i += height
            elif f[0] == "writer":
                if len(f) != 4 or f[1] not in SOURCES:
                    errors.append(f"{where}: writer <source> <offset hex> <ramp>")
                    continue
                int(f[2], 16)
                used.add(f[3])
            else:
                errors.append(f"{where}: unknown line {line[:40]!r}")
        except ValueError:
            errors.append(f"{where}: bad number in {line[:60]!r}")
    if cart is None:
        errors.append("no cart line")
    if used - ramps:
        errors.append(f"ramps used but not defined: {' '.join(sorted(used - ramps))}")
    if ramps - used:
        notes.append(f"ramps defined but unused: {' '.join(sorted(ramps - used))}")
    if table.get(pack.name) != cart:
        errors.append(f"README lists CRC {table.get(pack.name)}, pack says {cart}")
    spec = pack.with_suffix(".spec")
    if spec.exists():
        spec_cart = next((l.split()[1] for l in spec.read_text(encoding="utf8").splitlines()
                          if l.startswith("cart ")), None)
        if spec_cart != cart:
            errors.append(f"spec says cart {spec_cart}, pack says {cart}")
    if pack.stem not in screenshots:
        notes.append("no screenshot in README")
    return errors, notes


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    readme = (root / "README.md").read_text(encoding="utf8")
    table = dict(re.findall(r"\| `([\w-]+\.gcpack)` \| `([0-9A-F]{8})\.gcpack` \|", readme))
    screenshots = set(re.findall(r"docs/images/([\w-]+)\.png", readme))
    packs = sorted((root / "packs").glob("*.gcpack"))
    failed = 0
    for pack in packs:
        errors, notes = check_pack(pack, table, screenshots)
        for e in errors:
            print(f"error  {pack.name}: {e}")
        for n in notes:
            print(f"note   {pack.name}: {n}")
        failed += bool(errors)
    for name in sorted(set(table) - {p.name for p in packs}):
        print(f"error  README lists {name}, which is not in packs/")
        failed += 1
    crcs = [p for p in table.values()]
    for crc in sorted({c for c in crcs if crcs.count(c) > 1}):
        print(f"error  README lists CRC {crc} more than once")
        failed += 1
    print(f"{len(packs)} packs checked, {failed} with errors")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
