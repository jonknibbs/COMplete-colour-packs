# Batman and Robin colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Batman and Robin.tgc> --kernel <external BIOS> \
#       packs/batman-and-robin.spec -o packs/batman-and-robin.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Palette: the 1997 film's look (the Game.com box art could not be checked): Batman
# charcoal and blue-black, Robin black, red and gold, a navy night sky with a
# yellow bat signal and gold city lights, the logo in silver-blue, menus on navy.
# Henchmen: Mr. Freeze's hockey thugs ice blue and white, street punks purple,
# gangsters ochre; Poison Ivy green, Bane brown. Gotham's streets are dusky
# violet-grey stone, the museum cream marble, the sewer green brick under a black
# spotlight vignette, Ivy's lair leaf green, Freeze's ice cyan.
#
# Art layout (banks of 16 KiB; odd partner banks are detail planes drawn on top):
#   2C title sky; 2E/34 bat-signal beams; 52/53 and 57 x>=160 title city lights
#   35/36 hero select figures and item icons; 37/38 selected-hero poses, menu text,
#     equipment backdrop tile; 39/3A font and bat-pattern backdrops
#   40-45, 48-53 street props; 4A-51 props of later levels (unreached)
#   54 manhole, sewer spotlight vignette; 58-5B Robin; 60-65 Batman
#   66-68 skyline backdrops; 69, 6A, 6C, 6D street facades; 6B museum; 6E sewer
#   6F/70 and 46/47 Ivy's lair and vines; 71/72 HUD, pickups, car, museum front
#   73/74, 75/76, 77/78 henchmen; 79/7A Bane; 7B/7C Freeze's men; 7D Poison Ivy
#   7F sewer wall (x 0-27: street strip); 3B-3D, 55/56 ice levels (unreached)
#   22-31 cutscene art (unreached). Kernel: bank 04 the full-screen clear (health
#   bar, card and dialog backgrounds), bank 06 the fonts.
cart B336E530 200000
name Batman and Robin

# Heroes
ramp 1 batman 6,6,14 28,32,58 52,60,100 150,160,195 235,220,200
ramp 2 robin 8,8,8 120,14,22 180,32,30 240,196,48 250,236,210
# Villains and henchmen
ramp 3 hockey-thug 12,20,40 50,80,130 80,120,170 190,215,235 245,250,255
ramp 4 punk 20,8,28 90,30,100 140,55,140 230,170,150 250,235,220
ramp 5 ivy 8,36,12 30,110,40 70,160,50 170,225,110 245,235,210
ramp 6 bane 22,14,10 90,55,35 140,90,55 205,165,120 245,230,210
ramp 7 freeze-thug 10,22,45 40,95,150 80,150,205 185,230,250 245,252,255
ramp 9 gangster 24,16,10 95,60,30 150,95,45 225,180,120 250,238,215
# Scenery
ramp A street 16,16,28 60,48,74 100,84,110 165,148,150 220,210,195
ramp B museum 28,22,22 96,80,72 150,132,116 214,198,176 248,242,228
ramp C sewer 2,2,2 20,58,46 44,100,72 100,156,104 170,212,150
ramp D metal 14,18,28 60,74,96 104,122,144 170,184,200 230,236,242
ramp E skyline 8,8,30 30,32,82 62,60,132 112,104,176 178,166,220
ramp F lair 10,30,15 40,82,36 80,132,60 150,192,100 214,232,172
ramp G ice 10,30,60 50,110,170 100,170,220 190,230,250 245,252,255
ramp H car 12,10,24 110,20,30 170,40,40 230,140,120 245,230,220
# Front end
ramp I title-sky 4,4,18 18,28,70 38,58,120 90,118,180 170,190,232
ramp J signal 14,14,24 110,92,36 196,166,56 250,224,108 255,250,200
ramp K city-lights 4,4,16 50,36,90 226,166,48 255,220,120 255,250,220
ramp L menu 4,4,20 20,24,62 40,50,104 72,88,152 112,132,192
ramp M font 8,8,30 70,110,180 140,180,230 205,228,252 255,255,255
ramp N cutscene 10,12,28 50,58,96 96,108,150 170,180,210 236,236,244
ramp O hud 8,8,24 60,72,140 228,180,40 250,232,120 255,255,255
ramp Q clear 6,6,18 30,34,52 44,50,70 150,160,190 240,240,250
ramp R menu-bats 4,4,20 18,24,64 30,40,94 46,60,126 74,94,164
ramp P logo 4,8,28 40,60,110 92,122,182 172,196,232 242,246,255

# --- Title ---
paint I cart 2C 0 0 256 256 opaque
paint J cart 2E 0 0 256 256
paint J cart 34 0 0 256 256
paint K cart 52,53 160 0 256 200
paint K cart 57 160 0 256 200 opaque
paint F cart 57 0 0 160 256 opaque

# --- Hero select and equipment ---
paint 1 cart 35,36 0 0 256 256
# Hero select (bank 35, detail plane 36): Batman left, Robin right
paint 2 cart 35,36 0 0 250 52
paint 2 cart 35,36 0 177 214 240
# Equipment item icons
paint O cart 35,36 214 130 250 205
paint 1 cart 37,38 0 0 256 256
# Selected-hero poses: Batman at y 0-94, Robin at y 94-204
paint 2 cart 37,38 0 94 100 204
paint M cart 37,38 186 0 256 256
# Equipment screen backdrop tile (bat pattern)
paint R cart 37,38 190 0 210 54 opaque
paint M cart 39,3A 0 0 67 256
paint L cart 39,3A 67 0 256 256

# --- Gameplay heroes ---
paint 2 cart 58,59,5A,5B 0 0 256 256
paint 1 cart 60,61,62,63,64,65 0 0 256 256

# --- Henchmen and villains ---
paint 9 cart 73,74 0 0 256 256
paint 4 cart 75,76 0 0 256 256
paint 3 cart 77,78 0 0 256 256
paint 6 cart 79,7A 0 0 256 256
paint 7 cart 7B,7C 0 0 256 256
paint 5 cart 7D 0 0 256 256
paint F cart 46,47 0 0 256 256

# --- Scenery ---
paint A cart 40,41,42,43,44,45,48,49,4A,4B,4C,4D,4E,4F,50,51,52,53 0 0 256 256
paint K cart 52,53 160 0 256 200
paint C cart 54 0 0 256 256
paint E cart 66,67,68 0 0 256 256 opaque
paint A cart 69,6A,6C,6D 0 0 256 256 opaque
paint B cart 6B 0 0 256 256 opaque
paint C cart 6E 0 0 256 256 opaque
paint F cart 6F,70 0 0 256 256
paint A cart 7F 0 0 256 256 opaque
# Sewer brick wall and floor (the street uses only the strip at x 0-27)
paint C cart 7F 27 0 256 256 opaque
paint D cart 71,72 0 0 256 256
# Parked sports car
paint H cart 71,72 150 0 213 90
# HUD: score and lives digits, hero head, skull and small icons
paint O cart 71,72 0 0 7 66
paint O cart 71,72 7 53 23 65
paint O cart 71,72 0 66 16 99
paint O cart 71,72 0 99 25 112
# Health bar and screen clears: the kernel's full-screen clear artwork
fill Q kernel 010000 160 200
# LEVEL / STAGE cards, Continue and Exit dialogs: the kernel's fonts (cells drawn opaque)
paint M kernel 06 0 0 256 256 opaque
paint G cart 3B,3C,3D,55,56 0 0 256 256

# --- Cutscenes ---
paint N cart 22,23,24,25,26,27,28,29,2A,2B,2D,2F,30,31 0 0 256 256

# --- CPU-drawn screens ---
# The Batman & Robin logo screens are decompressed by the BIOS routine at 00BC17.
writer kernel 00BC17 P
