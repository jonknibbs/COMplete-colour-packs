# Tiger Web Link colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Tiger Web Link.tgc> --kernel <external BIOS> \
#       packs/tiger-web-link.spec -o packs/tiger-web-link.gcpack
#
# Palette: the box art could not be viewed, so the colours follow the cart's own
# look: a navy starfield with electric-cyan glowing lettering (TIGER WEB LINK,
# LINKING..., ESTABLISHED) and a white message strip with navy ink.
#
# Where things come from (pack origins, from `run --tags`):
# - Every screen the cart shows (title, LINKING... with its ring, ESTABLISHED) is
#   an image decompressed into VRAM by the kernel routine at 00BC17, so it is
#   coloured by writer (one ramp). The BIOS menu the cart returns to after the
#   PC hangs up comes from the same routine but is a BIOS frame, which packs
#   never colour.
# - A text message from the PC (command 0B) is drawn at the top in the kernel's
#   small font (bank 06, rows 8-31) on a light strip.
cart 4C13E65B 40000
name Tiger Web Link

# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest).
ramp 1 glow 4,6,24 20,40,100 30,120,170 110,220,235 240,255,255
ramp 2 message 20,30,80 60,80,150 90,110,175 200,210,230 250,250,242

writer kernel 00BC17 1

# Message text.
paint 2 kernel 06 0 8 256 32 opaque
