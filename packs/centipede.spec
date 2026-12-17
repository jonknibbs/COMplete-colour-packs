# Centipede colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Centipede.tgc> --kernel <external BIOS> \
#       packs/centipede.spec -o packs/centipede.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
#
# Gameplay follows wave 1 of the 1981 arcade (palette from the 6502 disassembly):
# black field, green mushrooms with red trim, green centipede with beige legs and
# red eyes, beige wand, red score text. Both the CLASSIC and UPDATED graphics modes
# are coloured the same way. Menus are black with a blue frame.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Art layout: bank 04 title, 05 menu font / game.com splash / frame tiles /
# watermark, 06 menu headings, 07 CLASSIC sprites, 08 UPDATED sprites,
# 09 and 0A credits. In 07 and 08: x 0-16 font and digits, 16-24 mushrooms,
# 24-32 wand, shot and wand explosion, 32-72 centipede heads (y < 64) and bodies,
# 72-82 spider, 72-82 y 64+ spider scores, other creatures from x 82.
cart 1A041FF0 40000
name Centipede

# Field and text
ramp 1 field 60,60,60 120,120,120 120,120,120 200,200,200 0,0,0
ramp 2 text 255,70,50 235,55,40 235,55,40 170,40,30 0,0,0
# Mushrooms
ramp M mushroom 235,45,35 30,175,50 30,175,50 120,235,100 0,0,0
ramp P poison-mushroom 40,200,60 210,40,210 210,40,210 255,150,255 0,0,0
# Creatures
ramp H centipede-head 245,40,30 25,165,40 25,165,40 70,235,70 0,0,0
ramp B centipede-body 235,215,165 25,165,40 25,165,40 70,235,70 0,0,0
ramp W wand 190,150,100 235,205,160 235,205,160 255,240,215 0,0,0
ramp X explosion 230,40,30 250,150,30 250,150,30 255,235,90 0,0,0
ramp S spider 200,40,220 140,50,210 140,50,210 255,150,255 0,0,0
ramp F flea 40,200,220 30,120,230 30,120,230 180,240,255 0,0,0
ramp C scorpion 60,90,240 220,60,200 220,60,200 255,170,240 0,0,0
ramp Q score-popup 255,250,225 235,215,165 235,215,165 200,180,140 0,0,0
# Menus
ramp D frame 25,45,170 60,110,235 60,110,235 130,205,255 0,0,0
ramp V watermark 30,95,40 25,75,35 25,75,35 20,60,30 0,0,0
ramp L logo 255,255,255 190,200,220 190,200,220 120,130,160 0,0,0
ramp E heading 150,20,20 245,125,20 245,125,20 255,225,70 0,0,0
ramp K credits 245,245,255 130,200,255 130,200,255 60,100,210 0,0,0
# Title (Atari cabinet colours)
ramp T title-ground 255,200,60 190,70,170 190,70,170 95,40,130 12,6,35
ramp G title-creature 0,0,0 40,155,45 40,155,45 175,235,80 255,250,200
ramp N title-logo 200,30,30 245,140,20 245,140,20 255,225,60 12,6,35

# --- Field: kernel full-screen clear ---
fill 1 kernel 010000 160 200

# --- Title (bank 04, one full-screen image) ---
paint T cart 04 0 0 160 200 opaque
paint G cart 04 34 6 132 194 solid
paint N cart 04 0 0 34 200
# game.com logo under the title, traced one screen column per line (sheet row),
# so the stripes around and above it keep the title-ground colours.
paint L cart 04 141 63 142 137
paint L cart 04 142 62 143 138
paint L cart 04 143 61 144 139
paint L cart 04 144 60 145 140
paint L cart 04 145 60 146 140
paint L cart 04 146 60 147 140
paint L cart 04 147 60 148 140
paint L cart 04 148 60 149 140
paint L cart 04 149 60 150 140
paint L cart 04 150 60 151 140
paint L cart 04 151 61 152 140
paint L cart 04 152 61 153 140
paint L cart 04 153 60 154 140
paint L cart 04 154 60 155 140
paint L cart 04 155 60 156 71
paint L cart 04 156 60 157 71
paint L cart 04 157 61 158 70
paint L cart 04 158 61 159 68

# --- Menu font, splash and frame (bank 05) ---
paint D cart 05 16 0 256 256 opaque
paint 2 cart 05 0 0 16 200 opaque
paint B cart 05 0 200 16 256
paint L cart 05 40 20 80 180
paint V cart 05 98 158 136 238 opaque
paint V cart 05 62 196 98 256 opaque
paint M cart 05 24 200 64 256
paint L cart 05 232 0 256 200 opaque

# --- Menu headings (bank 06) ---
paint E cart 06 0 0 256 256 opaque

# --- Credits (banks 09, 0A) ---
paint K cart 09,0A 0 0 160 200 opaque

# --- Sprites: CLASSIC (07) and UPDATED (08) ---
paint 2 cart 07,08 0 0 16 256 opaque
paint 2 cart 07,08 248 0 256 200 opaque
paint M cart 07,08 16 0 24 200 opaque
paint P cart 07 16 64 24 72 opaque
paint W cart 07,08 24 0 32 16
paint X cart 07,08 24 16 32 80
paint H cart 07,08 32 0 72 64
paint B cart 07,08 32 64 72 128
paint S cart 07,08 72 0 82 64
paint Q cart 07,08 72 64 82 120
paint Q cart 07 196 100 210 160
paint X cart 07 82 0 96 96
paint F cart 07,08 96 0 104 128
paint C cart 07 104 0 120 128
paint C cart 08 82 0 96 64
paint C cart 08 104 0 120 128
paint S cart 07 128 0 144 240
paint X cart 07 160 0 176 240
paint Q cart 07 168 20 180 40
# UPDATED big mushrooms and extra critters
paint M cart 08 120 0 136 168
paint M cart 08 140 0 182 168
paint S cart 08 32 188 112 228
