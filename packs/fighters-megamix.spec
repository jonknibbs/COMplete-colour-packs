# Fighters MegaMix colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Fighters MegaMix.tgc> --kernel <external BIOS> \
#       packs/fighters-megamix.spec -o packs/fighters-megamix.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest).
#
# Palette after the box art and the Saturn game: a yellow-orange FIGHTERS MEGAMIX logo
# with a deep red outline, navy menus with gold text, each fighter of the attract roll in
# their own colours (Akira blue, Bahn maroon, Pai teal, Candy pink, Lion khaki, Sanman
# red, Jacky crimson, Mahler purple) on the title's pale sky blue, crimson name banners, and stage 1's
# outdoor ring in blue sky, green grass and trees, with blue-grey mountains.
#
# Fight sprites (banks 40-58) hold every fighter's frames interleaved, even within one
# bank (Akira's and Bahn's idle frames alternate between banks), so they share one
# fighter ramp: indigo cloth, skin-tone highlights. The art's own shading keeps Akira's
# white gi light and Bahn's coat dark.
#
# Art layout: 20-22, 59-5F stage backgrounds and trees; 23-2C attract-roll figures,
# portraits and names, timer digits; 25-26 HUD bars; 2D-2F menu portraits and labels;
# 30-31 title logo, PRESS A, menu fonts and boxes; 32-33 copyright; 40-58 fight sprites
# (58 also HUD text); 60-73 win portraits. Kernel bank 04: the screen clear.
cart 061E943F 200000
name Fighters MegaMix

# Front end
ramp C clear 8,10,30 12,16,44 12,16,44 120,150,190 186,214,244
ramp T text 255,236,170 255,236,170 255,236,170 255,236,170 255,248,220
ramp G logo 90,10,10 230,110,20 230,110,20 250,200,60 186,214,244
ramp M menu 8,10,30 40,46,96 40,46,96 230,184,72 255,236,170
ramp I icon 14,12,24 96,72,64 96,72,64 222,184,150 250,236,214
ramp N banner 30,8,10 130,20,24 130,20,24 240,180,60 255,232,130
# Attract-roll fighters: outline, costume, costume, skin, pale backdrop. The backdrop is the
# screen clear's light pen (C's pen 4), because Bahn's, Sanman's and Mahler's screens leave
# part of it undrawn and the clear shows through; a tint of its own would show as a box.
ramp 1 akira 14,12,20 50,72,150 50,72,150 232,190,150 186,214,244
ramp 2 bahn 16,8,14 96,30,56 96,30,56 226,182,142 186,214,244
ramp 3 pai 10,20,24 36,138,146 36,138,146 246,206,172 186,214,244
ramp 4 candy 24,8,24 206,64,150 206,64,150 250,210,190 186,214,244
ramp 5 lion 20,16,8 150,122,44 150,122,44 240,202,160 186,214,244
ramp 6 sanman 22,8,4 196,52,22 196,52,22 244,194,64 186,214,244
ramp 7 jacky 24,8,8 168,28,34 168,28,34 240,202,162 186,214,244
ramp 8 mahler 16,8,24 104,52,146 104,52,146 222,190,172 186,214,244
# Fight
ramp F fighter 12,10,20 52,48,100 52,48,100 222,172,132 248,240,228
ramp H hud 10,10,24 180,40,30 180,40,30 240,196,60 255,246,200
ramp S field 20,34,22 70,120,60 70,120,60 150,190,110 196,222,160
ramp Y sky 30,40,70 112,142,200 112,142,200 150,182,226 186,214,244
ramp E tree 8,24,12 30,86,42 30,86,42 90,140,70 176,214,244
ramp K mountain 30,36,60 84,100,140 84,100,140 140,160,190 176,214,244
ramp P portrait 20,12,18 110,70,72 110,70,72 222,184,156 248,234,216

# --- Screen clear (kernel): navy behind menus and copyright; its light pen is the sky
# behind the title and the stage (the backgrounds leave the sky to it) ---
fill C kernel 010000 160 200

# --- Copyright (32, 33) ---
paint T cart 32,33 0 0 256 256

# --- Attract roll: figure (opaque), portrait, name; crimson banner ---
paint N cart 23 234 0 253 200 opaque
paint 1 cart 2B 0 0 148 107 opaque
paint 1 cart 2B 148 101 245 196 opaque
paint N cart 25 159 172 173 225 opaque
paint 2 cart 25 0 0 145 130 opaque
paint 2 cart 23 137 0 234 129 opaque
paint N cart 25 187 172 201 220 opaque
paint 3 cart 25 0 130 145 215 opaque
paint 3 cart 29 138 104 235 207 opaque
paint N cart 30 103 66 117 92 opaque
paint 4 cart 29 0 0 138 120 opaque
paint 4 cart 23 137 129 234 251 opaque
paint N cart 30 73 168 87 223 opaque
paint 5 cart 27 0 117 143 221 opaque
paint 5 cart 2B 148 0 245 101 opaque
paint N cart 23 111 214 125 255 opaque
paint 6 cart 23 0 0 137 143 opaque
paint 6 cart 29 138 0 235 104 opaque
paint N cart 23 97 143 111 219 opaque
paint 7 cart 2B 0 107 146 201 opaque
paint 7 cart 29 0 120 97 229 opaque
paint N cart 25 173 172 187 223 opaque
paint 8 cart 27 0 0 143 117 opaque
paint 8 cart 23 0 143 97 256 opaque
paint N cart 23 111 143 125 214 opaque

# --- Title: logo (30/31 and its layer in 27), PRESS (A) ---
paint G cart 30,31 7 0 71 172 opaque
paint G cart 27 143 0 208 171 opaque
paint G cart 30,31 103 0 122 66

# --- Menus: fonts, cursor, boxes and bars (30/31), portraits and labels (2D-2F) ---
paint M cart 30,31 0 172 71 256
paint M cart 30,31 0 0 7 172
paint M cart 30,31 71 0 103 139
paint M cart 30,31 115 188 134 208
# Frame and cursor boxes (a row at the top of 30/31)
paint M cart 30,31 122 0 256 29
paint M cart 30 174 75 200 98 opaque
paint M cart 2D,2E,2F 0 0 256 256 opaque
paint I cart 2D,2E,2F 0 0 22 155 opaque
paint I cart 2D,2E,2F 207 0 233 46 opaque
paint I cart 2D,2E,2F 17 134 48 226 opaque
paint I cart 2D,2E,2F 0 233 26 256 opaque
paint I cart 2D,2E,2F 78 56 208 79 opaque
paint M cart 2D,2E,2F 0 63 22 155 opaque

# --- Fight: stage 1 backgrounds (sky, grass, ring), trees, mountains ---
paint S cart 20,21,22,59,5A,5B,5C,5D,5E 0 0 160 200 opaque
paint E cart 20 73 240 125 256
paint E cart 21 0 200 60 247
paint E cart 22 160 200 215 237
paint E cart 22 84 220 140 247
paint E cart 59 0 200 49 241
# Cloud texture at the top of the sky
paint Y cart 5A 160 0 225 200
# Sky fill: the sky of the rotated ring views and the horizon band of the front view
paint Y cart 5A 225 0 255 256 opaque
# Front view: sky above the horizon (screen rows 0-97 are sheet x 0-97 in 5E)
paint Y cart 5E 0 0 98 200 opaque
paint S cart 5A 160 200 225 256
paint K cart 5F 0 0 256 256

# --- Fight sprites (every fighter) ---
paint F cart 40,41,42,43,44,45,46,47,48,49,4A,4B,4C,4D,4E,4F 0 0 256 256
paint F cart 50,51,52,53,54,55,56,57,58 0 0 256 256

# --- HUD: timer box and digits (23/24), bars and icons (25/26), text (56, 58) ---
paint H cart 23,24 125 143 134 194
paint H cart 23 234 200 253 225
paint H cart 23,24 97 249 106 256
paint H cart 23,24 125 161 134 167
paint H cart 25 201 172 209 237 opaque
paint H cart 25 41 215 48 239 opaque
paint H cart 25 69 215 76 236 opaque
paint H cart 25 7 241 14 255
paint H cart 25,26 0 228 34 241
paint H cart 56 67 153 121 201
paint H cart 56 221 233 234 250
paint H cart 58 172 0 256 112
paint H cart 58 142 112 256 256

# --- Win portraits (60-73) ---
paint P cart 60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F 0 0 256 256
paint P cart 70,71,72,73 0 0 256 256
