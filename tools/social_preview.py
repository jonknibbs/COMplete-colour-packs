#!/usr/bin/env python3
"""Draws docs/social-preview.png, the repository's link preview, from the
packs' own colour ramps: one column per pack, no game artwork.

    python tools/social_preview.py          # rewrite the image
    python tools/social_preview.py --check  # report whether it is up to date

Needs Pillow. The title is set in Segoe UI where it is installed (Windows),
else DejaVu Sans, else Pillow's built-in font, so the image is only
reproducible byte for byte on the same fonts. After changing it, upload it in
the GitHub repository's Settings -> General -> Social preview.
"""

from __future__ import annotations

import colorsys
import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "social-preview.png"
W, H = 1280, 640
BG = (14, 18, 32)
TITLE, ACCENT, SUBTITLE = (255, 255, 255), (255, 205, 60), (200, 210, 230)

Ramp = list[tuple[int, int, int]]


def font(bold: bool, size: int) -> ImageFont.FreeTypeFont:
    names = (["segoeuib.ttf", "DejaVuSans-Bold.ttf"] if bold
             else ["segoeui.ttf", "DejaVuSans.ttf"])
    for name in names:
        for path in (name, f"C:/Windows/Fonts/{name}"):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default(size)


def ramps(pack: Path) -> list[Ramp]:
    """The pack's five-shade ramps, from its header."""
    out = []
    for line in pack.read_text(encoding="utf8").splitlines():
        if line.startswith(("region ", "writer ")):
            break
        if line.startswith("ramp "):
            cols = [tuple(int(v) for v in c.split(",")) for c in line.split()[3:8]]
            if len(cols) == 5:
                out.append(cols)
    return out


def hls(ramp: Ramp) -> tuple[float, float, float]:
    r, g, b = ramp[2]
    return colorsys.rgb_to_hls(r / 255, g / 255, b / 255)


def vividness(ramp: Ramp) -> float:
    _, l, s = hls(ramp)
    return s * (1 - abs(l - 0.5))


def hue_gap(a: Ramp, b: Ramp) -> float:
    d = abs(hls(a)[0] - hls(b)[0])
    return min(d, 1 - d)


def column(pack: Path) -> list[Ramp]:
    """Five vivid ramps of distinct hues, sorted by hue."""
    picked: list[Ramp] = []
    for r in sorted(ramps(pack), key=vividness, reverse=True):
        if all(hue_gap(r, q) > 0.08 for q in picked):
            picked.append(r)
        if len(picked) == 5:
            break
    if not picked:
        sys.exit(f"{pack}: no ramps")
    while len(picked) < 5:  # packs with few ramps repeat theirs
        picked.append(picked[len(picked) % len(picked)])
    return sorted(picked, key=lambda r: hls(r)[0])


def draw() -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Mosaic: each ramp's three middle shades, light to dark, top to bottom.
    x0, cell, gap, rows = 478, 34, 2, 15
    y0 = (H - rows * cell) // 2
    for i, pack in enumerate(sorted((ROOT / "packs").glob("*.gcpack"))):
        cells = [c for r in column(pack) for c in reversed(r[1:4])]
        for k, c in enumerate(cells[:rows]):
            x, y = x0 + i * cell, y0 + k * cell
            d.rectangle((x + gap // 2, y + gap // 2,
                         x + cell - gap // 2 - 1, y + cell - gap // 2 - 1), fill=c)

    # Fade the mosaic's left edge into the title panel.
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(470, 600):
        fd.line((x, 0, x, H), fill=int(230 * (600 - x) / 130))
    img.paste(Image.new("RGB", (W, H), BG), (0, 0), fade)

    d = ImageDraw.Draw(img)
    d.text((40, 212), "COMplete", font=font(True, 64), fill=TITLE)
    d.text((40, 284), "colour packs", font=font(True, 64), fill=ACCENT)
    d.text((40, 374), "Colour for every Tiger", font=font(False, 28), fill=SUBTITLE)
    d.text((40, 412), "Game.com cartridge", font=font(False, 28), fill=SUBTITLE)
    return img


def main() -> None:
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        sys.exit("usage: social_preview.py [--check]")
    img = draw()
    if check:
        same = OUT.exists() and Image.open(OUT).convert("RGB").tobytes() == img.tobytes()
        print(f"{OUT.relative_to(ROOT)}: {'up to date' if same else 'out of date'}")
        sys.exit(0 if same else 1)
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    OUT.write_bytes(buf.getvalue())
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
