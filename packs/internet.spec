# Game.com Internet colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Game.com Internet.tgc> --kernel <external BIOS> \
#       packs/internet.spec -o packs/internet.gcpack
#
# Palette: the box art could not be viewed, so the colours follow the cart's own
# look: a navy starfield with a blue Earth behind the Internet Terminal screens,
# white "paper" dialogs and terminal with navy ink, and steel-blue keys with
# white faces; the Connect button is gold so it stands out.
#
# Where things come from (pack origins, from `run --tags` / `--blit-log`):
# - Starfield, Earth, the "Internet Terminal" header and the whole Delphi menu
#   (its four buttons and Exit) are one image decompressed into VRAM by the
#   kernel routine at 00BC17, so they are coloured by writer (one ramp).
# - Dialog boxes (Local DELPHI no, Setup, Baud rate, Phone no.) and the terminal
#   paper are opaque blits from kernel bank 04; the paper reads value-0 pixels
#   of that bank, the box borders its value-3 pixels.
# - Dialog text is the kernel's 16x8 font (bank 06, rows 80-127).
# - Terminal text and the on-screen keyboard are the cart's 6x6 font
#   (bank 02, x 0-41), also copied through extended RAM, which keeps the tags.
# - Key strips (number row, terminal toolbar), OK/Del/Exit and Connect are cart
#   bank 02 artwork.
cart 7E721A84 40000
name Game.com Internet

# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest).
ramp 1 space 6,8,30 28,50,120 45,95,170 120,180,230 240,246,255
ramp 2 paper 20,30,80 70,90,150 110,130,185 200,210,230 250,250,242
ramp 3 ink 20,30,80 60,80,150 90,110,175 200,210,230 250,250,242
ramp 4 keys 15,25,70 45,75,150 80,120,195 175,205,240 245,248,255
ramp 5 connect 60,40,0 200,140,20 225,170,40 255,225,120 255,250,225

writer kernel 00BC17 1

# Dialog boxes and terminal paper.
paint 2 kernel 04 0 0 160 200 opaque
# Dialog text (16x8 font).
paint 3 kernel 06 0 80 256 128 opaque
# Terminal and keyboard text (6x6 font).
paint 3 cart 02 0 0 42 216 opaque
# Key strips and buttons.
paint 4 cart 02 61 0 144 200 opaque
paint 4 cart 02 208 0 224 200 opaque
paint 4 cart 02 112 203 159 226 opaque
paint 4 cart 02 64 200 80 227 opaque
paint 4 cart 02 64 227 124 235 opaque
paint 4 cart 02 124 235 141 243 opaque
paint 4 cart 02 157 227 224 235 opaque
paint 4 cart 02 146 151 156 172 opaque
paint 5 cart 02 226 1 241 40 opaque
