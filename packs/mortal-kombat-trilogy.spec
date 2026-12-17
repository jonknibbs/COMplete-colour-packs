# Mortal Kombat Trilogy colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Mortal Kombat Trilogy.tgc> --kernel <external BIOS> \
#       packs/mortal-kombat-trilogy.spec -o packs/mortal-kombat-trilogy.gcpack
# Fighters share sprites (Noob Saibot is drawn with the ninja banks Reptile uses, Jade with the
# female ninja banks), so each bank gets one fighter's colours. Banks 48/49 and 4E/4F are drawn in
# every fight (effects) and keep the neutral misc ramp.

cart 72893A77 1C0000
name Mortal Kombat Trilogy

# ---- Ramps ----
# Screens
ramp 1 fire 12,0,0 120,15,0 150,25,0 235,110,20 255,215,90
ramp 2 gold 20,10,0 120,70,5 160,100,10 250,195,60 255,240,170
ramp 3 copyright 245,200,70 170,120,25 170,120,25 90,55,10 0,0,0
ramp 5 storytext 255,230,150 255,230,150 255,230,150 255,210,110 255,240,190
ramp 6 menu 0,0,0 45,16,20 75,30,28 120,68,40 245,205,130
ramp 7 selbg 8,4,18 60,22,50 85,30,60 185,85,70 245,170,110
ramp 8 vortex 18,0,28 80,25,100 100,35,120 205,105,60 250,205,125
# Fighters (art 3 = outline, 2 = body, 1 = highlight/skin)
ramp N ninja 5,20,5 30,110,30 40,140,40 160,215,120 200,240,170
ramp F female 10,10,50 30,55,170 40,70,200 235,180,140 250,215,185
ramp R rayden 15,25,65 80,100,160 95,120,180 240,240,230 255,255,255
ramp W nightwolf 35,18,8 120,60,30 150,80,40 230,170,110 250,210,160
ramp S sektor 45,0,0 165,20,20 200,30,30 225,205,205 245,235,235
ramp C cyrax 45,35,0 200,160,10 230,190,20 235,235,215 250,250,240
ramp K kahn 40,8,25 135,80,50 160,100,60 225,205,190 245,235,225
ramp M motaro 30,18,28 100,75,85 125,95,105 215,190,165 240,220,200
ramp L mileena 45,5,35 160,30,120 190,40,140 240,185,150 250,215,190
ramp J jade 5,30,20 20,120,70 30,150,90 235,180,140 250,215,185
ramp P rain 25,5,40 95,40,150 120,55,180 210,170,235 235,215,250
# Stages and HUD
ramp a street 12,14,24 70,75,95 85,90,110 150,150,165 225,195,160
ramp b pavement 15,12,10 80,70,60 95,85,72 160,150,130 210,200,180
ramp c pit 10,10,14 75,70,68 90,85,80 155,145,125 205,195,170
ramp d sewer 8,14,10 45,70,55 55,85,65 120,150,110 185,205,160
ramp e temple 15,10,20 70,55,85 85,65,100 160,140,150 220,205,190
ramp f hud 0,0,0 130,80,0 160,100,0 240,200,40 255,240,150
ramp g font 0,0,0 170,35,15 200,40,20 255,220,60 255,255,200
ramp h bar 0,0,0 30,170,40 30,170,40 190,25,25 250,250,240
ramp X misc 30,20,20 120,100,90 140,120,105 220,200,180 245,230,210
# Screen clear showing past the edge of full-screen art (kernel bank 04, see below)
ramp k blood 20,0,0 110,0,0 150,10,10 220,40,30 250,120,90
ramp i menuedge 0,0,0 30,10,12 30,10,12 45,16,20 45,16,20
ramp j fireedge 12,0,0 60,8,0 60,8,0 120,15,0 120,15,0

# ---- Title (bank 09): fire with the gold dragon medallion and lettering ----
paint 1 cart 09 0 0 160 200 opaque
paint 2 cart 09 8 44 72 152 opaque
paint 2 cart 09 50 75 60 120 opaque
paint 2 cart 09 60 60 70 135 opaque
paint 2 cart 09 70 50 140 147 opaque
paint 2 cart 09 140 58 150 140 opaque
paint 2 cart 09 150 70 160 128 opaque

# ---- Copyright (bank 1E): gold on black ----
paint 3 cart 1E 65 0 225 200 opaque

# ---- Story: backdrop (08/09 right strip + 0B left strip), text (1A, 1B) ----
paint 6 cart 08,09 160 0 256 200 opaque
paint 6 cart 0B 0 0 64 200 opaque
paint 5 cart 1A,1B 0 0 256 256

# ---- Menus: main menu (0A), menu pieces (0F, 08 strip), options icons (17) ----
paint 6 cart 0A 0 0 256 256 opaque
paint 6 cart 0F 0 0 256 256 opaque
paint 6 cart 08 0 0 160 256 opaque
# (bank 08 rows 200 on are the sewer restore strips; see the end)
paint 6 cart 17 0 200 256 256 opaque

# ---- Character select (0B) ----
paint 7 cart 0B 64 0 256 256 opaque
# Portraits: row 1 Reptile, Mileena, Night Wolf, Kitana, Rayden
paint N cart 0B 68 30 104 58 opaque
paint L cart 0B 68 58 104 86 opaque
paint W cart 0B 68 86 104 114 opaque
paint F cart 0B 68 114 104 142 opaque
paint R cart 0B 68 142 104 170 opaque
# row 2 Jade, dragons, Rain
paint J cart 0B 104 46 137 74 opaque
paint 2 cart 0B 104 74 137 130 opaque
paint P cart 0B 104 130 137 158 opaque
# row 3 Sektor, Shao Kahn, Motaro, Cyrax
paint S cart 0B 137 46 170 74 opaque
paint K cart 0B 137 74 170 102 opaque
paint M cart 0B 137 102 170 130 opaque
paint C cart 0B 137 130 170 158 opaque

# ---- Choose your destiny (17 right half) ----
paint 8 cart 17 160 0 256 200 opaque

# ---- Fighters (default per bank) ----
paint F cart 30,31,32,33 0 0 256 256
paint F cart 34,35 0 0 256 256
paint N cart 36,37,38,39,3A,3B 0 0 256 256
paint R cart 3C,3D 0 0 256 256
paint R cart 3E,3F,40,41,42,43 0 0 256 256
paint X cart 48,49,4E,4F 0 0 256 256
# Effects bank 4A (4B its detail plane): blood sprays and splats, and the FINISH HIM/HER
# text that swirls in, in gold.
paint k cart 4A,4B 0 0 256 256
paint 2 cart 4A,4B 88 115 240 250
paint 2 cart 4A,4B 218 78 248 152
paint 2 cart 4A,4B 170 104 215 115
paint 2 cart 4A,4B 52 232 80 256
paint S cart 50,51 0 0 256 256
paint W cart 52,53 0 0 256 256
paint C cart 54,55,56,57 0 0 256 256
paint M cart 58,59,5A,5B,5C,5D,5E,5F,60,61 0 0 256 256
paint W cart 62,63 0 0 256 256
paint S cart 68,69 0 0 256 256
paint F cart 6A,6B,6C,6D 0 0 256 256
paint S cart 6E,6F 0 0 256 256

# ---- Art no scenario reaches yet (unverified in game; coloured so it never shows LCD green) ----
# 04/05 fighter pieces, 18/19 drops and bones: neutral.
paint X cart 04,05 0 0 256 256
paint X cart 18,19 0 0 256 256
# 06/07 finishing moves: body parts in blood, BRUTALITY/FATALITY/FRIENDSHIP/BABALITY in gold.
paint k cart 06,07 0 0 256 256
paint 2 cart 06,07 0 0 62 256
# 1C/1D title logo variants and VICTORY: gold.
paint 2 cart 1C,1D 0 0 256 256
# 0C battle/VS screen, 0D sky and bridge, 0E arena and portal.
paint 7 cart 0C 0 0 256 256 opaque
paint c cart 0D 0 0 256 256 opaque
paint e cart 0E 0 0 256 256 opaque

# ---- Fights: health bars are kernel fills ----
fill h kernel 010000 256 200
# The same clear shows below the main menu art (screen rows 156-159) and right of the
# title art (screen column 199, rows 96-159); there its white would be a bright strip.
# The kernel sheet is column-major: sheet x = screen y, sheet y = screen x.
paint i kernel 04 156 0 160 200 opaque
paint j kernel 04 96 199 160 200 opaque

# ---- Stages ----
paint a cart 44 0 0 256 256 opaque
paint b cart 46 0 0 78 256 opaque
paint c cart 45 0 0 256 256 opaque
paint d cart 17 0 0 160 200 opaque
paint e cart 64,65,66,67 0 0 256 256 opaque

# ---- HUD (46/47 right part) and fonts (4C/4D) ----
paint f cart 46,47 78 0 256 256
# Street pieces kept in the HUD bank: left building, lamp posts, far buildings.
paint a cart 46,47 78 26 160 84
paint a cart 46,47 134 208 229 239
paint a cart 46,47 181 150 245 160
paint g cart 4C,4D 0 0 256 256

# ---- Sewer: strips that restore the wall behind FIGHT! (bank 08, rows 200 on) ----
paint d cart 08 0 200 256 256 opaque
