#!/usr/bin/env python3
"""Builds the release zip: every pack named by its cartridge CRC, at the top
of the zip, so that extracting it into COMplete's `colour-packs` folder
installs them all.

    python tools/release.py v0.1.0

Writes dist/COMplete-colour-packs-<version>.zip. The zip's contents and dates
are fixed, so the same packs always give the same zip.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAMP = (2026, 1, 1, 0, 0, 0)

INSTALL = """\
COMplete colour packs {version}
https://github.com/jonknibbs/COMplete-colour-packs

Colour packs for the COMplete Game.com emulator
(https://github.com/jonknibbs/COMplete), v0.1.0 or later.

To install, copy the .gcpack files into COMplete's colour-packs folder
(create it if needed):

  Windows   %APPDATA%\\COMplete\\colour-packs
  macOS     ~/Library/Application Support/COMplete/colour-packs
  Linux     ~/.config/complete-gamecom/colour-packs
  Portable  settings/colour-packs beside the program

Each file is named after its cartridge's CRC32 and loads whenever that
cartridge is inserted. A pack you made in the Colourizer for the same
cartridge has the same name, so back it up first. Packs contain no ROM or
BIOS data; you need your own cartridges.

{listing}

MIT licence (COMplete-colour-packs-LICENSE.txt). Unofficial fan project, not
affiliated with Tiger Electronics, Hasbro or any game's publisher. All game
names and artwork belong to their respective owners.
"""


def pack_info(pack: Path) -> tuple[str, str]:
    """(CRC, game name) from a pack's header."""
    crc = name = None
    for line in pack.read_text(encoding="utf8").splitlines():
        if line.startswith("cart "):
            crc = line.split()[1]
        elif line.startswith("name "):
            name = line[5:].strip()
        elif line.startswith(("region ", "writer ")):
            break
    if crc is None:
        sys.exit(f"{pack}: no cart line")
    return crc, name or pack.stem


def add(zf: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, STAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data, compresslevel=9)


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].startswith("v"):
        sys.exit("usage: release.py v<version>")
    version = sys.argv[1]
    packs = sorted((ROOT / "packs").glob("*.gcpack"))
    infos = {pack: pack_info(pack) for pack in packs}
    crcs = [crc for crc, _ in infos.values()]
    if len(set(crcs)) != len(crcs):
        sys.exit("two packs share a cartridge CRC")
    listing = "\n".join(f"  {crc}.gcpack  {name}"
                        for crc, name in sorted(infos.values(), key=lambda i: i[1].lower()))
    out = ROOT / "dist" / f"COMplete-colour-packs-{version}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w") as zf:
        for pack in sorted(packs, key=lambda p: infos[p][0]):
            # Packs are stored with LF endings whatever the checkout uses.
            text = pack.read_bytes().replace(b"\r\n", b"\n")
            add(zf, f"{infos[pack][0]}.gcpack", text)
        add(zf, "COMplete-colour-packs-README.txt",
            INSTALL.format(version=version, listing=listing).replace("\n", "\r\n").encode("utf8"))
        add(zf, "COMplete-colour-packs-LICENSE.txt", (ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n"))
    print(f"wrote {out.relative_to(ROOT)} ({len(packs)} packs, {out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
