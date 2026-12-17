# Lights Out colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Lights Out.tgc> --kernel <external BIOS> \
#       packs/lights-out.spec -o packs/lights-out.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# All cartridge artwork is in bank 1 (bank 0 is code). Palette follows
# docs/lights-out-colour-plan.md: red lit buttons, charcoal unlit buttons,
# grey surround, gold accents.
cart 496EFA62 8000
name Lights Out

ramp 1 lit 25,12,17 106,22,32 216,0,38 255,138,150 255,23,68
ramp 2 unlit 34,34,44 52,52,66 112,112,126 153,153,165 208,208,212
ramp 3 surround 19,20,24 63,65,68 117,119,122 181,183,181 190,192,194
ramp 4 panel 24,22,20 85,50,10 197,143,40 249,217,129 190,192,194
ramp 5 logo 19,20,24 85,50,10 197,143,40 249,217,129 242,194,48
ramp 7 text 30,32,38 70,72,78 120,122,128 160,162,166 190,192,194
ramp 6 button 19,20,24 85,50,10 197,143,40 249,217,129 245,180,42

# Board background: the cart blits these kernel areas behind the cells.
fill 3 kernel 010000 160 200
fill 3 kernel 014011 160 200

# Kernel font (PUZZLE n, ENTER PUZZLE NO. keypad, exit dialog).
fill 7 kernel 019400 256 48

# Right-hand control panel (EXIT, SELECT, PUZZLE n, modes, +/X, START) and
# its pressed/alternate button variants beside it.
paint 4 cart 1 0 130 160 173 opaque
paint 6 cart 1 160 130 256 166 opaque
paint 6 cart 1 177 214 189 250 opaque

# Title: falling LIGHTS OUT logo letters.
paint 5 cart 1 0 183 131 256

# Board cells: unlit (dark) and lit (light) 23x23 buttons.
# Title marquee and logo "O" pair.
paint 2 cart 1 42 210 65 233 opaque
paint 1 cart 1 65 210 88 233 opaque
# Setup/gameplay board pair.
paint 2 cart 1 182 167 205 190 opaque
paint 1 cart 1 205 167 228 190 opaque

# Title START / EXIT buttons (normal and highlighted).
paint 6 cart 1 84 174 132 210 opaque
