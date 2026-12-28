# Wheel of Fortune 2 colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Wheel of Fortune 2.tgc> --kernel <external BIOS> \
#       packs/wheel-of-fortune-2.spec -o packs/wheel-of-fortune-2.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
#
# Styled after the late-1990s TV set: a purple-and-navy stage under a warm
# spotlight, the electronic puzzle board with green blank trilons and white
# letter tiles, a multicoloured wheel, wedges in their own colours (black
# BANKRUPT, white LOSE A TURN, silver $5000), and a gold logo.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Art layout: 02-0D and 12-15 hold the spinning wheel as 70-pixel strips
# (x 0-70, and 70-140 / 140-210 in 12-15). 12-15 x 210-238: wedge value tiles,
# 56 rows each. 03 x 70-248: title logo at three sizes; 02 and 05 y 196+: the
# big 2; 02 x 167+: the big title logo. 04: end-of-round scoreboard (x 70-230) and letter tiles (y 196+).
# 08, 09: contestant photos. 0A-0D: stage backdrops, HOW MANY / CONTESTANTS?
# headings (x 230+) and the title (y 200-250, four 50-pixel screen columns).
# 0E: sunburst. 0F: puzzle board (x 0-48), SPIN/BUY/SOLVE (96-112, 160-176),
# keyboard (112-160), name plates (176+). 10, 11: car prize, WIN logo, buttons,
# name plates. Kernel: screen clear (info panel) and BIOS font.
cart B91E2E32 80000
name Wheel of Fortune 2

# Stage and panels
ramp 1 panel 245,245,255 200,205,240 200,205,240 110,120,200 20,30,110
ramp 2 font 250,250,255 190,200,240 190,200,240 90,100,180 20,30,110
ramp S stage 15,10,60 90,40,170 90,40,170 175,115,235 255,235,170
ramp R sunburst 20,10,70 120,50,190 120,50,190 250,190,60 255,240,170
ramp H heading 15,10,60 130,70,20 130,70,20 235,175,35 255,240,150
ramp A logo 120,20,20 230,150,20 230,150,20 255,220,70 20,20,90
ramp L title-backdrop 120,20,20 230,150,20 230,150,20 255,220,70 20,30,110
ramp Y logo-shine 120,20,20 230,150,20 230,150,20 255,220,70 255,245,200
ramp O logo-on-sunburst 120,20,20 230,150,20 230,150,20 255,220,70 255,240,170
ramp G gold 90,40,0 220,160,20 220,160,20 250,215,90 255,245,200
ramp N plate 30,0,60 150,90,210 150,90,210 195,155,240 240,230,255
ramp F face 40,20,10 150,90,60 150,90,60 220,170,130 255,235,215
ramp C car 20,20,30 190,30,30 190,30,30 240,120,110 250,250,250
# Puzzle board and keyboard
ramp B board 10,20,60 20,120,60 20,120,60 60,180,90 200,240,210
ramp T tile 10,10,10 20,120,60 20,120,60 60,180,90 255,255,255
ramp K key 15,25,90 40,80,200 40,80,200 150,180,250 255,255,255
# Wheel
ramp W wheel 20,20,30 210,40,60 210,40,60 60,110,230 250,215,60
# Wedge tiles
ramp a w5000 15,15,20 150,150,160 175,175,185 205,205,215 240,240,245
ramp b w750 15,15,20 120,50,170 140,70,190 175,120,220 210,175,240
ramp c w600 15,15,20 210,80,150 225,110,170 240,150,200 250,195,225
ramp d bankrupt 0,0,0 40,40,40 80,80,80 200,200,200 255,255,255
ramp e w500 15,15,20 30,90,210 50,120,230 110,165,245 175,210,255
ramp f w400 15,15,20 220,175,0 240,200,30 250,220,90 255,240,160
ramp g w2500 15,15,20 200,130,20 225,160,40 245,195,100 255,225,160
ramp h lose-a-turn 15,15,20 200,200,200 225,225,225 240,240,240 255,255,255
ramp i free-spin 15,15,20 30,150,60 50,180,80 110,215,120 180,240,180
ramp j w300 15,15,20 230,90,20 245,120,40 250,160,90 255,200,150
ramp k w900 15,15,20 200,30,40 220,60,60 240,120,110 255,180,170
ramp l w250 15,15,20 20,160,170 40,190,195 110,220,220 180,240,240

# --- Kernel: info panel (screen clear) and BIOS font ---
fill 1 kernel 010000 160 200
fill 2 kernel 019400 256 160

# --- Wheel strips ---
paint W cart 02,03,04,05,06,07,08,09,0A,0B,0C,0D 0 0 70 200
paint W cart 12,13,14,15 0 0 210 200
paint W cart 08,09 226 0 256 200

# --- Wedge value tiles ---
paint a cart 12 210 0 238 56 opaque
paint b cart 12 210 56 238 112 opaque
paint c cart 12 210 112 238 168 opaque
paint d cart 12 210 168 238 224 opaque
paint d cart 13 210 0 238 56 opaque
paint e cart 13 210 56 238 112 opaque
paint f cart 13 210 112 238 168 opaque
paint g cart 14 210 0 238 56 opaque
paint h cart 14 210 56 238 112 opaque
paint i cart 14 210 112 238 168 opaque
paint j cart 15 210 0 238 56 opaque
paint k cart 15 210 56 238 112 opaque
paint l cart 15 210 112 238 168 opaque

# --- Board intro (02) and sunburst (0E) ---
paint R cart 02 70 0 167 200 opaque
paint B cart 02 84 28 154 172 solid
paint R cart 0E 0 0 256 200 opaque
paint F cart 0E 0 230 64 256 opaque

# --- Small art (03), scoreboard and letter tiles (04) ---
# Zooming WHEEL OF FORTUNE logo over the sunburst, and the big 2.
paint O cart 03 70 0 248 170 opaque
paint G cart 02 0 196 136 256
# Big title logo, drawn with the sunburst's rays behind it: rays, halo and outer
# outline in the sunburst's colours, the letters as outlined shapes.
paint R cart 02 167 0 256 200 opaque
paint O cart 02 167 0 256 200 outlined
paint G cart 05 0 196 120 248
paint F cart 03 70 175 200 215 opaque
paint B cart 04 70 0 230 140 opaque
paint T cart 04 78 4 220 136
paint N cart 04 70 140 230 200 opaque
paint T cart 04 0 196 256 256 opaque

# --- WIN sparkles (05-07) ---
paint G cart 05,06,07 70 0 230 200

# --- Contestant photos (08, 09) ---
paint F cart 08,09 70 0 226 240 opaque

# --- Title strips, backdrops and headings (0A-0D) ---
paint S cart 0A,0D 70 0 230 200 opaque
# Title: four 50-pixel-wide screen columns; logo above screen row 84, text below.
# The letters' highlights are the backdrop's pixel value, so the letters are
# painted as outlined shapes with their own lightest colour. The (R) mark's
# ring would count as one too; it keeps the backdrop inside.
paint L cart 0A,0B,0C,0D 0 200 84 250 opaque
paint Y cart 0A+0B+0C+0D 0 200 84 250 outlined
paint L cart 0D 14 232 26 244 opaque
paint 2 cart 0A,0B,0C,0D 84 200 160 250 opaque
paint S cart 0B,0C 70 0 230 200 opaque
paint H cart 0B,0C 230 0 256 200 opaque

# --- Puzzle board, buttons, keyboard, plates (0F) ---
paint B cart 0F 0 0 48 200 opaque
paint 1 cart 0F 48 0 96 200 opaque
paint G cart 0F 96 0 112 200 opaque
paint K cart 0F 112 0 160 200 opaque
paint G cart 0F 160 0 176 200 opaque
paint N cart 0F 176 0 256 200 opaque

# --- Car prize, WIN logo, buttons (10, 11) ---
paint C cart 10 0 0 196 256 opaque
paint A cart 10 196 0 240 90 opaque
paint G cart 10 196 90 240 160 opaque
paint C cart 11 0 0 60 256 opaque
paint G cart 11 60 0 130 256 opaque
paint F cart 11 60 190 115 256 opaque
paint N cart 11 128 140 162 256 opaque
paint G cart 11 162 0 256 256 opaque
paint G cart 11 220 0 252 200 opaque
