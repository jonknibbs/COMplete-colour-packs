# Jeopardy! colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Jeopardy!.tgc> --kernel <external BIOS> \
#       packs/jeopardy.spec -o packs/jeopardy.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
#
# Styled after the 1997-98 TV set: royal-blue monitors with gold dollar values,
# white category and clue text, a navy grid backdrop, a white-and-blue logo,
# gold buttons and contestant podiums.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Art layout: 03 x 0-36 large fonts (BUZZ-IN, CORRECT!, categories), 36-48 lit
# board cell, 48-80 dollar-value cells, 80-220 giant logo letters (zoom), 220+
# big letters. 04 x 0-150 y 0-100 giant logo letters, x 0-96 y 100+ score
# boxes, 96-150 y 100+ big letters, 149-219 blank and dollar-value board cells
# (also the clue screen backdrop), 219-239 score display, 239+ board floor.
# 05: OPTIONS backdrop (x 0-160), menu logo (160-218), OK button (y 181+).
# 06 x 0-25 clue header bar, 25-50 clue font, 170+ small fonts and logo.
# 07-0E: logo zoom overlays. 0F x 129-209 and 11 x 160-240: title (logo rows
# 0-80, copyright rows 80-160). 12, 13: contestants (two detail planes).
cart 8C512912 100000
name Jeopardy!

# Backdrop and text
ramp 1 backdrop 40,55,160 30,45,140 30,45,140 15,25,90 5,10,45
ramp 2 font 255,255,255 200,210,250 200,210,250 110,130,230 5,10,45
# Monitors
ramp M monitor 6,12,190 30,40,150 30,40,150 120,140,235 255,205,50
ramp C clue-text 6,12,190 60,70,210 60,70,210 180,190,250 255,255,255
ramp H header 10,20,110 40,60,200 40,60,200 130,150,240 255,210,60
ramp T big-text 10,20,110 60,90,220 60,90,220 190,200,250 255,255,255
ramp L lit-cell 10,20,110 230,170,30 230,170,30 250,215,90 255,235,150
ramp G button 60,30,0 210,150,20 210,150,20 245,205,80 255,240,190
# Podiums and people
ramp P podium 10,20,110 120,80,45 120,80,45 190,150,100 240,220,180
ramp F face 40,20,10 150,90,60 150,90,60 220,170,130 255,235,215
# Logo
ramp W white-on-navy 5,10,45 60,70,140 60,70,140 170,180,230 255,255,255
ramp A logo 10,20,110 60,110,230 60,110,230 170,200,255 255,255,255

# --- Kernel: screen clear and BIOS font ---
fill 1 kernel 010000 160 200
fill 2 kernel 019400 256 160

# --- Bank 03 ---
paint T cart 03 0 0 36 256
paint L cart 03 36 100 48 180 opaque
paint M cart 03 48 0 80 256 opaque
paint A cart 03 80 0 220 256 opaque
paint A cart 03 220 0 256 256

# --- Bank 04 ---
paint A cart 04 0 0 150 100 opaque
paint M cart 04 0 100 96 256 opaque
paint A cart 04 96 100 149 256
paint M cart 04 149 0 219 256 opaque
paint H cart 04 219 0 239 140 opaque
paint 1 cart 04 239 0 256 200 opaque

# --- Bank 05 ---
paint 1 cart 05 0 0 160 200 opaque
paint A cart 05 160 0 218 181
paint G cart 05 160 181 200 256 opaque

# --- Bank 06 ---
paint H cart 06 0 0 25 256 opaque
paint C cart 06 25 0 50 256
paint G cart 06 14 200 42 256 opaque
paint C cart 06 170 0 187 256
paint A cart 06 187 140 256 256
paint C cart 06 200 0 256 140

# --- Logo zooms and backdrops (07-0E) ---
paint A cart 07,08,09,0A,0B,0C,0D,0E 0 0 160 250
paint L cart 07 160 0 200 210

# --- Title and Daily Double (0F, 11) ---
paint A cart 0F 0 0 129 125 opaque
paint A cart 0F 129 0 209 200 opaque
paint W cart 11 160 0 240 200 opaque
paint 2 cart 10 160 0 172 110

# --- Contestants (12, 13) ---
paint F cart 12,13 0 0 256 256
paint P cart 12,13 0 0 76 130
paint M cart 12,13 136 104 256 242
