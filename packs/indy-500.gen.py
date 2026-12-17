"""Generates the machine-made paint lines of packs/indy-500.spec.

    python packs/indy-500.gen.py <Indy 500.tgc>  > generated.txt

Replace everything after the `# GENERATED` line of the spec with the output.
1. Road strips (banks 08-15, 2E-33): each strip's grandstand crowd (left of a
   fitted edge, ramp 2) is split from the fence/wall (ramp 3). The edge is a
   robust quadratic fit of the rightmost "noisy" pixel per sheet row.
2. Smoke and dust (ramp D): value-1/2 pixels away from dense value-3 car
   outlines, inside the crash-sprite rectangles in RECTS.
"""
import re, sys
rom = open(sys.argv[1], "rb").read()
PAT = re.compile(r'1*2*3*2*1*$')

def v(b, x, y):
    i = b * 0x4000 + y * 64 + x // 4
    return (rom[i] >> (6 - 2 * (x % 4))) & 3

def candidate(b, x0, x1, y, nruns=3):
    # noise: vertical mismatches in a 5x5 window; crowd is noisy, fence bands are coherent along y
    def noisy(x):
        mv = nv = mh = nh = 0
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                a = v(b, x + dx, y + dy)
                c = v(b, x + dx, y + dy + 1)
                d = v(b, x + dx + 1, y + dy)
                if a or c:
                    nv += 1; mv += a != c
                if a or d:
                    nh += 1; mh += a != d
        return nv >= 8 and nh >= 8 and mv / nv > 0.3 and mh / nh > 0.3
    last = None
    for x in range(x0, x1):
        if 0 <= y - 2 and y + 3 < 256 and v(b, x, y) and noisy(x):
            last = x
    return None if last is None else last + 1

def boundary(b, x0, x1, y0, y1):
    """Robust quadratic fit of the per-row crowd edge (outliers trimmed)."""
    pts = [(y, c) for y in range(y0, y1) if (c := candidate(b, x0, x1, y)) is not None]
    use = pts
    coef = None
    for it in range(6):
        if len(use) < 6:
            break
        # least squares quadratic via normal equations
        import numpy as np
        A = np.array([[1, y, y * y] for y, _ in use], float)
        z = np.array([c for _, c in use], float)
        coef = np.linalg.lstsq(A, z, rcond=None)[0]
        tol = [8, 6, 4, 3, 3, 3][it]
        use = [(y, c) for y, c in pts if abs(c - (coef[0] + coef[1] * y + coef[2] * y * y)) <= tol]
    out = {}
    have = {y for y, _ in pts}
    ys = [y for y, _ in pts]
    for y in range(y0, y1):
        if coef is None or not ys:
            out[y] = None
        else:
            out[y] = max(x0, min(x1, int(round(coef[0] + coef[1] * y + coef[2] * y * y))))
    return out

STRIPS = [  # bank, x0, x1, y0, y1
    (0x08, 0, 62, 0, 180), (0x08, 62, 124, 0, 180), (0x08, 124, 186, 0, 180), (0x08, 186, 250, 0, 180),
    (0x0A, 0, 69, 0, 115), (0x0A, 69, 140, 0, 115), (0x0A, 140, 200, 0, 115),
    (0x0E, 0, 64, 0, 168), (0x0E, 64, 130, 0, 168), (0x0E, 130, 205, 0, 168),
    (0x12, 0, 56, 0, 172), (0x12, 56, 128, 0, 172), (0x12, 128, 200, 0, 172),
    (0x14, 160, 240, 0, 122), (0x14, 160, 240, 124, 252),
    (0x2E, 0, 115, 0, 200), (0x30, 0, 112, 0, 200), (0x32, 0, 120, 0, 200),
]


def vs(b, x, y):
    if not (0 <= x < 256 and 0 <= y < 256):
        return 0
    i = b * 0x4000 + y * 64 + x // 4
    return (rom[i] >> (6 - 2 * (x % 4))) & 3

def runs(b, x0, x1, y0, y1, left, right):
    bd = boundary(b, x0, x1, y0, y1)
    out, prev, start = [], None, y0
    for y in list(range(y0, y1)) + [y1]:
        cur = bd.get(y) if y < y1 else "end"
        if cur != prev:
            if prev is not None and prev != 'end':
                if prev > x0:
                    out.append(f"paint {left} cart {b:02X},{b+1:02X} {x0} {start} {prev} {y}")
                if prev < x1:
                    out.append(f"paint {right} cart {b:02X},{b+1:02X} {prev} {start} {x1} {y}")
            prev, start = cur, y
    return out


RECTS = [  # even bank (odd partner gets the same lines), x0, y0, x1, y1
    (0x2E, 150, 0, 256, 256), (0x30, 150, 0, 256, 256), (0x32, 130, 0, 256, 140),
    (0x20, 30, 0, 198, 210), (0x22, 80, 0, 180, 130), (0x1A, 0, 0, 75, 210),
    (0x26, 0, 0, 256, 256), (0x28, 0, 0, 95, 210), (0x2A, 0, 0, 135, 70), (0x2A, 0, 70, 50, 130), (0x2C, 0, 0, 130, 90),
    (0x08, 0, 180, 256, 256), (0x0A, 95, 125, 150, 185), (0x0C, 128, 150, 185, 256),
    (0x14, 120, 110, 165, 160), (0x16, 100, 60, 256, 256), (0x10, 0, 185, 60, 256),
    (0x12, 200, 0, 256, 130), (0x34, 0, 0, 256, 256),
]

def mask(b, x0, y0, x1, y1):
    v = vs
    def near3(x, y, r):
        # car outlines are dense in value 3; a few stray 3s inside smoke do not count
        need = ({1: 3, 2: 8, 3: 12} if b == 0x20 else {1: 2, 2: 4, 3: 6})[r]  # bank 20 plumes are speckled
        return sum(v(b, x + dx, y + dy) == 3 for dx in range(-r, r + 1) for dy in range(-r, r + 1)) >= need
    raw = {}
    for y in range(y0, y1):
        for x in range(x0, x1):
            c = v(b, x, y)
            if c in (1, 2) and not near3(x, y, 3):
                raw[(x, y)] = True
            elif c in (1, 2):
                raw[(x, y)] = False
    out = set()
    for (x, y), s in raw.items():
        if near3(x, y, 1):
            continue
        votes = [raw[(x + dx, y + dy)] for dx in range(-2, 3) for dy in range(-2, 3) if (x + dx, y + dy) in raw]
        if sum(votes) * 2 >= len(votes):
            out.add((x, y))
    return out


if __name__ == '__main__':
    print("# --- generated: crowd (left of the fitted edge) and wall, per road strip ---")
    for st in STRIPS:
        print("\n".join(runs(*st, '2', '3')))
    print("# --- end generated ---")
    ramp = 'D'
    lines = []
    masks = {}
    for b, x0, y0, x1, y1 in RECTS:
        m = mask(b, x0, y0, x1, y1)
        masks[(b, x0, y0, x1, y1)] = m
        open_runs = {}
        for y in list(range(y0, y1)) + [y1]:
            row = set()
            x = x0
            while y < y1 and x < x1:
                if (x, y) in m:
                    s = x
                    while x < x1 and ((x, y) in m or (vs(b, x, y) == 0 and (x + 1, y) in m)):
                        x += 1
                    row.add((s, x))
                x += 1
            for k in list(open_runs):
                if k not in row:
                    lines.append(f"paint {ramp} cart {b:02X},{b+1:02X} {k[0]} {open_runs.pop(k)} {k[1]} {y}")
            for k in row:
                open_runs.setdefault(k, y)
    print("# --- generated: smoke and dust (dithered pixels away from car outlines) ---")
    print("\n".join(lines))
