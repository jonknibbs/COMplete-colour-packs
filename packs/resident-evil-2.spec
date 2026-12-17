# Resident Evil 2 colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Resident Evil 2.tgc> --kernel <external BIOS> \
#       packs/resident-evil-2.spec -o packs/resident-evil-2.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
#
# Palette follows the box art and the 1998 game: the dark red RESIDENT EVIL
# logo over a blood-red reptile eye, Leon's navy RPD uniform, blood red, the
# Raccoon City night street in slate blue, the police station's muted browns,
# brick red, cold blue-grey and teal for the lab and sewers, green herbs, gold
# S.T.A.R.S. badge, the red-and-white Umbrella logo, a dark teal-steel HUD and
# inventory, and greyed cinematic stills for the story pictures.
#
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4; some blits use other blit
# palettes (the title logo is drawn in pen 4).
#
# EVERY RAMP SHARES ONE PEN 4 (224,218,204). The game clears the screen between
# scenes in a way the tag tracker does not see, then draws each room with
# transparent blits, so the light floor keeps the tags of whatever was drawn
# there before (the title eye, the LOAD GAME text, the inventory). A common
# pen 4 makes those stale tags invisible. Do not give a ramp its own pen 4.
#
# Art layout: banks 00-0B code and data; 0C-12 small (distant) body pieces;
# 13-14 story text, small logo, THE END; 15 YOU DIED, wall pictures; 16-1F room
# pieces (doors, lockers, ladders, splats) and 1E map labels; 20-21 HUD and
# inventory frames, Leon portrait; 22-23 item descriptions and item icons;
# 24-26 cutscene stills with captions; 27-2F data / empty; 30-3F police station
# and Raccoon City street backgrounds (31-36 the street); 40-48 lab, train and
# sewer; 49-4A, 4B (Leon still) cutscenes; 4C-4F corridors and item close-ups;
# 50-53 title eye and intro stills (left) with sprite strips (right); 53-59
# alligator frames, spider/plant creatures, blasts, the title logo (59);
# 5A-5E dogs among body pieces; 5A-6F body pieces of Leon and the zombies.
# Body pieces are shared between characters (one sprite is assembled from a
# torso, legs and arms from different banks), so all of them use one figure
# ramp: navy uniform shadows with skin-tone highlights.
cart 4F09457D 1C0000
name Resident Evil 2

ramp 1 station 18,14,12 66,50,40 116,94,74 170,150,122 224,218,204
ramp 2 metal 10,13,20 42,54,72 84,100,122 146,160,176 224,218,204
ramp 3 figure 10,12,28 32,42,82 76,90,128 188,160,134 224,218,204
ramp 4 text 4,4,6 112,112,118 170,170,176 212,212,212 224,218,204
ramp 5 hud 4,8,10 26,50,56 60,98,102 128,168,166 224,218,204
ramp 6 photo 6,6,10 40,44,56 86,90,104 150,148,146 224,218,204
ramp 7 blood 24,0,0 96,0,6 156,12,14 204,44,38 224,218,204
ramp 8 eye 6,3,3 58,10,8 128,36,18 200,150,62 224,218,204
ramp 9 street 10,12,20 40,46,62 82,88,102 142,140,136 224,218,204
ramp A brick 20,10,8 84,36,26 140,70,50 190,130,100 224,218,204
ramp B logo 8,2,2 96,6,10 150,18,20 190,60,50 224,218,204
ramp C creature 26,6,10 104,30,36 164,70,68 210,140,124 224,218,204
ramp D dog 16,10,8 66,44,34 116,82,62 172,136,104 224,218,204
ramp E gator 8,18,10 32,58,34 64,98,54 124,150,88 224,218,204
ramp F badge 20,14,4 90,64,14 170,128,30 222,188,90 224,218,204
ramp G umbrella 30,4,4 140,14,16 200,36,30 230,120,100 224,218,204
ramp H virus 8,20,10 30,70,40 70,120,60 150,180,110 224,218,204
ramp I item 14,14,16 60,60,66 110,110,116 176,164,120 224,218,204
ramp J herb 8,26,8 26,84,30 58,136,48 130,190,90 224,218,204
ramp K blast 40,16,4 150,70,20 220,140,50 245,210,130 224,218,204
ramp L sewer 6,16,16 26,62,60 60,104,96 130,164,150 224,218,204
# Screen clear and title menu art: black, but navy at pen 1. Their tags stay on
# the street floor (the room is drawn with transparent blits), which the death
# fade shows at pen 1; navy matches the figure ghosts left there too.
ramp M clear 4,4,6 32,42,82 170,170,176 212,212,212 224,218,204

# Screen clear (black behind the title, story text and HUD).
fill M kernel 010000 160 200

# --- Sprites: body pieces (Leon, zombies) ---
paint 3 cart 0C,0D,0E,0F,10,11,12 0 0 256 256 opaque
paint 3 cart 50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F 0 0 256 256 opaque
paint 3 cart 60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F 0 0 256 256 opaque

# --- Text, HUD, items ---
paint 4 cart 13,14,22,23 0 0 256 256 opaque
paint 5 cart 20,21 0 0 256 256 opaque

# --- Cutscene stills ---
paint 6 cart 24,25,26,49,4A,4B 0 0 256 256 opaque

# --- Room pieces ---
paint 1 cart 15,16,18,19,1A,1C,1D 0 0 256 256 opaque
paint 2 cart 17,1B,1F 0 0 256 256 opaque
paint 5 cart 1E 0 0 256 256 opaque
paint 1 cart 30,37,38,39,3A,3B,3C,3D,3E,3F,40 0 0 256 256 opaque
paint A cart 31 0 0 256 256 opaque
paint 9 cart 32,33,34,35,36 0 0 256 256 opaque
paint 2 cart 41,42,43,44,45,46,47,4C,4D,4E,4F 0 0 256 256 opaque
paint L cart 48 0 0 256 256 opaque

# --- Title eye and intro stills ---
paint 8 cart 50 0 0 132 172 opaque
paint 6 cart 50 132 0 240 200 opaque
paint F cart 51 0 0 110 200 opaque
paint 6 cart 51 110 0 230 200 opaque
paint G cart 52 0 0 110 200 opaque
paint H cart 52 110 0 230 200 opaque
paint 6 cart 53 0 0 120 200 opaque
# Title logo (letters are drawn in pen 4; the red is in the shading)
paint B cart 59 92 0 140 180
paint B cart 13 96 0 128 64

# --- Alligator, creatures, dogs, blasts ---
paint E cart 51,52 230 0 256 200
paint E cart 53 120 0 205 205
paint E cart 54 0 0 195 190
paint E cart 55 0 0 68 182
paint C cart 55 172 0 256 212
paint E cart 56 0 0 62 182
paint E cart 56 95 0 196 182
paint E cart 56 196 50 256 256
paint K cart 56 0 172 172 256
paint E cart 57 0 0 172 205
paint E cart 58 0 0 52 205
paint C cart 58 52 0 180 182
paint K cart 58 70 100 145 172
paint K cart 58 168 0 242 64
paint E cart 59 0 0 92 192
paint E cart 59 140 0 174 192
paint K cart 59 174 0 256 80
paint K cart 5A 0 0 82 82
paint D cart 5A 0 150 62 256
paint D cart 5A 98 18 162 132
paint 4 cart 5A 70 160 92 256
paint E cart 5A 228 0 256 256
paint D cart 5B 118 0 162 92
paint D cart 5C 0 0 42 152
paint D cart 5D 52 0 102 122
paint D cart 5D 152 48 178 122
paint E cart 5E 188 0 216 256

# --- Splats and YOU DIED ---
paint 7 cart 15 0 0 78 170
paint 7 cart 1A 85 0 176 96
paint 7 cart 1B 74 88 150 174
paint 7 cart 4B 115 0 226 142
paint D cart 5F 0 0 42 165
paint 4 cart 55 78 0 180 196 opaque
paint D cart 61 0 140 34 256
paint D cart 62 40 90 76 176
paint D cart 63 126 0 172 62
paint D cart 63 218 0 256 132
paint D cart 66 24 118 62 202
paint D cart 67 0 90 40 256
paint D cart 67 40 188 76 256
paint D cart 6A 172 168 202 232
# Title menu text (NEW GAME / LOAD GAME)
paint M cart 6A 236 0 256 256

# --- Story text banks: THE END, small logo and eye ---
paint 7 cart 13 76 88 132 210
paint 8 cart 13 128 0 168 66 opaque
# --- Items and portrait ---
paint I cart 22 0 200 148 256
paint I cart 22 230 0 256 256
paint J cart 23 212 104 244 164
paint 3 cart 21 22 14 52 32 opaque

# --- Exit dialog (menu button) and other kernel text: the kernel font, cells drawn opaque ---
paint 5 kernel 06 0 0 256 256 opaque
