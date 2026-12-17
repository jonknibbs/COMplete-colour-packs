# Duke Nukem 3D colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Duke Nukem 3D.tgc> --kernel <external BIOS> \
#       packs/duke-nukem-3d.spec -o packs/duke-nukem-3d.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Palette follows the Duke Nukem 3D box art and the PC game's look: red/orange metallic
# DUKE NUKEM logo, Duke over an orange mushroom cloud on the title, gold menu text and
# HUD on gunmetal, brick-red Hollywood Holocaust streets, steel-blue Lunar Apocalypse
# corridors, warm shopfronts in Shrapnel City. Enemies: blue-uniformed pig cops with
# pink snouts, tan-armoured assault troopers, green lizard enforcers, red-brown brutes,
# purple octabrains, red gibs; Duke's hands and boot in skin tones over gunmetal.
#
# Art layout: banks 00-0F blank, 10-1D code. 20-23 and 51-57/7E title mushroom cloud
# (Duke himself is a sprite in 5C), 24 menu screen (logo + frame) plus brick strips,
# 25-27 episode intro cutscenes, 28-39 room/corridor views (rows 0-136) with props
# below, 2E/2F menu words and EPISODE n, 3A/3B radiation logos and shop doors,
# 3C-3F and 47/48 street and tech corridor views, 3E rows 213-237 the HUD strip,
# 40-4E props and small enemy sprites, 50 copyright text, 58-7D paired detail-plane
# banks of large enemy sprites and first-person weapons. Kernel bank 4 holds the
# full-screen clear and kernel bank 6 the fonts (HUD numbers, menus, ENTERING text).
# Every bank gets a base ramp first so nothing is left in LCD colours; later lines
# classify walls, menus and each sprite seen in play.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). This game shows art
# values 3, 2, 1 and 0 as pens 0, 1, 2 and 4; pen 3 is unused (kept between 2 and 4).
cart 884568D1 200000
name Duke Nukem 3D

ramp 1 env 10,9,12 60,54,52 125,115,105 170,160,145 215,205,185
ramp 2 brick 14,8,8 90,40,28 165,90,58 200,130,90 235,180,130
ramp 3 tech 6,10,20 40,58,88 100,130,165 145,175,205 190,215,235
ramp 5 hud 12,8,6 140,40,22 220,150,40 240,195,95 255,235,150
ramp 6 font 8,5,3 160,80,18 235,160,45 245,195,80 255,225,110
ramp 7 frame 6,6,10 60,65,80 130,140,155 170,180,192 215,220,230
ramp 8 logo 8,2,2 160,25,12 245,120,30 250,175,75 255,230,120
ramp 9 menu-text 8,5,3 170,100,15 245,190,45 250,215,105 255,245,170
ramp A title-cloud 30,6,10 130,40,22 230,125,40 245,180,100 255,235,160
ramp D duke 12,8,8 140,35,28 220,155,105 238,190,108 255,225,110
ramp R radiation 10,8,0 120,90,8 225,185,30 240,212,90 255,240,150
ramp K black 6,4,8 40,30,30 120,110,100 160,150,140 200,190,180
ramp I cutscene 8,10,18 50,60,95 170,130,100 210,178,138 250,225,175
ramp P pigcop 6,6,20 35,50,135 120,140,215 190,170,200 255,200,190
ramp T trooper 12,10,4 105,78,35 190,160,85 218,195,128 245,230,170
ramp L lizard 4,14,4 40,95,35 130,190,65 178,218,108 225,245,150
ramp O octabrain 14,4,18 105,40,115 205,120,195 230,165,218 255,210,240
ramp B brute 18,6,6 115,42,32 205,115,75 228,158,118 250,200,160
ramp G gibs 20,4,4 110,18,12 185,55,38 212,98,74 240,140,110
ramp W weapon 8,8,10 85,75,75 205,155,115 225,185,145 245,215,180
ramp F fire 120,20,0 225,90,10 255,190,50 255,220,120 255,250,200
ramp M medkit 60,10,10 200,200,200 235,235,235 240,140,130 230,30,30
ramp V armour 10,14,6 60,80,35 135,155,75 172,188,112 210,220,150
ramp N neon 20,0,20 170,20,100 250,100,190 252,160,215 255,220,240
ramp Q shopfront 10,8,6 75,55,40 140,155,160 178,192,198 215,230,235
ramp X plant 4,12,4 30,85,30 100,165,65 150,198,108 200,230,150

# --- Base: every artwork bank in the environment ramp ---
paint 1 cart 20,21,22,23,24,25,26,27,28,29,2A,2B,2C,2D,2E,2F,30,31,32,33,34,35,36,37,38,39,3A,3B,3C,3D,3E,3F,40,41,42,43,44,45,46,47,48,49,4A,4B,4C,4D,4E,4F,50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F,60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F,70,71,72,73,74,75,76,77,78,79,7A,7B,7C,7D,7E,7F 0 0 256 256 opaque

# --- Enemy sheets (paired detail-plane banks 58-7D): alien green by default,
# then first-person weapons, explosions and gibs read off the banks; sprites seen
# in play are classified individually further down.
paint L cart 58,59,5A,5B,5C,5D,5E,5F,60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F,70,71,72,73,74,75,76,77,78,79,7A,7B,7C,7D 0 0 256 256
paint W cart 5A,5B,5E,5F 0 222 130 256
paint W cart 5C,5D 0 228 100 256
paint W cart 60,61 0 225 222 256
paint G cart 60,61 222 0 256 200
paint B cart 60,61 0 110 110 220
paint B cart 60,61 110 0 225 110
paint O cart 60,61 110 110 225 215
paint W cart 62,63 0 222 135 256
paint W cart 64,65 200 0 256 210
paint W cart 64,65 110 212 200 250
paint W cart 68,69 0 0 135 150
paint W cart 72,73 90 0 142 150
paint W cart 74,75 86 0 142 100
paint W cart 74,75 142 0 256 60
paint W cart 7A,7B 89 0 141 135
paint W cart 6C,6D 0 0 256 256
paint F cart 6C,6D 122 0 198 100
paint F cart 66,67 0 0 105 105
paint F cart 6E,6F 178 0 256 82
# Flying glass shards.
paint Q cart 58,59 0 0 130 186

# --- Kernel: full-screen clear and fonts ---
fill K kernel 010000 160 200
fill 6 kernel 018200 256 16
fill 6 kernel 019400 256 32
fill 6 kernel 01B000 256 48

# --- Walls ---
paint 2 cart 3C,3D 0 0 136 256 opaque
paint 2 cart 47,48 0 0 136 176 opaque
paint 3 cart 3E,3F 0 0 136 176 opaque
paint 3 cart 28,29,2A,2B,2C,2D,2E,2F,30,31,32,33,34,35,36,37,38,39 0 0 136 136 opaque
# Lunar Apocalypse wall strips, ceiling and X doors.
paint 3 cart 28,29,2A 0 200 136 224 opaque
paint 3 cart 28 136 48 256 72 opaque
paint 3 cart 2D 136 0 248 102 opaque
paint 3 cart 2E 136 0 240 108 opaque
paint 3 cart 26 160 0 251 48 opaque
paint 3 cart 27 160 64 251 88 opaque
paint 3 cart 49 168 144 256 192 opaque
paint 3 cart 3A 137 157 241 181 opaque
paint 3 cart 4C 142 135 254 159 opaque
paint 3 cart 33 136 0 226 96 opaque
paint 3 cart 3C 136 89 214 177 opaque
paint 3 cart 22 160 171 256 219 opaque
# Hollywood Holocaust brick strips; Raw Meat shop doors.
paint 2 cart 24 0 200 160 256 opaque
paint Q cart 3A 137 0 241 157 opaque
paint Q cart 24 160 47 254 105 opaque

# --- Title, menus, cutscenes ---
paint A cart 20,21,22,23,51,52,53,54,55,56,57,7E,7F 0 0 160 200 opaque
paint D cart 5C,5D 118 92 251 160
paint 7 cart 24 0 0 160 200 opaque
paint 8 cart 24 0 0 40 200 opaque
paint I cart 25,26,27 0 0 160 200 opaque
paint 6 cart 50 96 56 256 256 opaque
paint 6 cart 50 0 216 88 240 opaque
paint R cart 3A 0 0 137 138 opaque
paint R cart 3B 0 0 122 123 opaque
paint 8 cart 2E 240 32 256 136 opaque
paint 9 cart 2F 136 0 208 224 opaque
paint 9 cart 34 136 0 208 120 opaque
paint 9 cart 47 88 176 136 256 opaque
paint 9 cart 48 225 0 249 180 opaque
paint 9 cart 76 0 72 72 176 opaque
paint 9 cart 27 136 200 160 256 opaque

# --- HUD ---
paint 5 cart 3E 213 0 237 200 opaque
# Pig cops (blue uniform, pink snout)
paint P cart 34 136 120 208 187
paint P cart 3F 136 92 210 151
paint P cart 43 201 49 255 96
paint P cart 44 0 176 75 251
paint P cart 49 81 142 154 200
paint P cart 4A 65 135 123 182
paint P cart 4B 0 196 69 254
paint P cart 4B 69 177 129 236
paint P cart 4C 70 122 142 179
paint P cart 4E 196 54 255 109
paint P cart 4E 67 65 124 112
paint P cart 5A,5B 132 163 249 235
paint P cart 5C,5D 0 0 118 116
paint P cart 5C,5D 118 160 233 252
paint P cart 5E,5F 140 82 255 174
paint P cart 64,65 0 179 109 251
paint P cart 66,67 107 100 217 192
paint P cart 6A,6B 0 0 110 88
paint P cart 6E,6F 83 157 175 230
paint P cart 7C,7D 51 73 136 144
paint P cart 7C,7D 136 0 223 70

# Assault troopers (tan armour)
paint T cart 39 136 174 202 211
paint T cart 3E 136 180 213 232
paint T cart 44 206 41 256 80
paint T cart 44 206 80 256 118
paint T cart 46 136 71 207 119
paint T cart 49 0 193 76 245
paint T cart 4A 123 198 191 247
paint T cart 4A 0 71 65 109
paint T cart 4A 191 167 255 202
paint T cart 58,59 130 119 251 202
paint T cart 58,59 0 186 96 251
paint T cart 5A,5B 132 81 253 132
paint T cart 5E,5F 140 174 254 224
paint T cart 64,65 0 103 113 153
paint T cart 68,69 136 196 224 256
paint T cart 6A,6B 110 166 206 232
paint T cart 70,71 172 83 256 144
paint T cart 70,71 172 144 253 203
paint T cart 70,71 0 194 84 239
paint T cart 78,79 175 0 256 60

# Lizard enforcers (green)
paint L cart 41 80 176 135 233
paint L cart 42 136 166 203 234
paint L cart 42 80 176 135 228
paint L cart 43 136 0 201 88
paint L cart 43 136 128 201 169
paint L cart 43 201 96 255 140
paint L cart 44 136 38 206 75
paint L cart 45 0 213 69 251
paint L cart 49 81 200 154 251
paint L cart 4A 123 67 191 133
paint L cart 4C 70 0 142 62
paint L cart 4C 70 62 142 122
paint L cart 4D 68 0 137 61
paint L cart 4D 68 61 137 115
paint L cart 4E 196 162 248 217
paint L cart 5A,5B 132 0 253 81
paint L cart 5C,5D 0 149 116 223
paint L cart 5E,5F 140 0 256 82
paint L cart 60,61 0 0 110 109
paint L cart 66,67 0 105 107 206
paint L cart 6A,6B 110 0 211 95
paint L cart 70,71 172 0 256 83
paint L cart 72,73 142 87 229 174
paint L cart 72,73 0 98 86 175
paint L cart 72,73 0 175 86 241
paint L cart 74,75 144 163 235 242
paint L cart 76,77 104 154 191 239
paint L cart 76,77 104 86 192 154
paint L cart 78,79 0 83 90 166
paint L cart 78,79 0 166 90 245
paint L cart 78,79 90 0 175 83
paint L cart 78,79 90 83 175 163
paint L cart 7A,7B 141 0 232 77
paint L cart 7C,7D 51 144 136 213

# Brutes (red-brown flesh)
paint B cart 35 200 0 256 56
paint B cart 35 200 108 256 157
paint B cart 35 200 157 256 205
paint B cart 35 200 205 256 244
paint B cart 42 203 111 256 154
paint B cart 46 136 163 206 229
paint B cart 4A 123 0 191 67
paint B cart 4B 0 66 69 132
paint B cart 4C 0 64 70 126
paint B cart 4C 70 179 142 235
paint B cart 4D 137 0 213 52
paint B cart 4E 124 0 196 50
paint B cart 4E 67 112 124 157
paint B cart 4E 124 214 184 256
paint B cart 4E 67 157 124 198
paint B cart 62,63 0 105 112 194
paint B cart 66,67 107 192 204 256
paint B cart 6E,6F 83 0 178 92
paint B cart 6E,6F 83 93 176 157
paint B cart 6E,6F 0 178 82 245
paint B cart 72,73 142 0 229 87
paint B cart 72,73 142 174 229 253
paint B cart 74,75 0 86 88 171
paint B cart 74,75 0 171 88 255
paint B cart 76,77 104 0 192 86
paint B cart 76,77 0 176 71 237
paint B cart 7A,7B 0 0 89 79
paint B cart 7A,7B 141 77 232 151
paint B cart 7A,7B 0 79 89 148
paint B cart 7A,7B 141 151 231 215
paint B cart 7C,7D 136 70 207 133

# Octabrains (purple)
paint O cart 3C 136 177 214 254
paint O cart 45 136 89 220 147
paint O cart 49 0 59 81 116
paint O cart 4A 0 0 65 71
paint O cart 4A 191 0 255 61
paint O cart 4A 0 211 64 256
paint O cart 4B 129 83 192 145
paint O cart 5A,5B 0 12 132 125
paint O cart 5A,5B 0 125 127 216
paint O cart 5E,5F 0 0 140 95
paint O cart 5E,5F 0 95 107 210
paint O cart 68,69 136 104 237 196
paint O cart 76,77 0 0 104 72

# Corpses and gibs
paint G cart 30 235 202 255 247
paint G cart 33 226 175 254 247
paint G cart 36 211 148 254 224
paint G cart 40 218 97 251 166
paint G cart 41 215 87 243 142
paint G cart 58,59 96 186 130 255
paint G cart 68,69 73 166 117 254
paint G cart 6A,6B 211 0 253 99
paint G cart 6A,6B 211 154 251 240
paint G cart 6E,6F 178 82 248 194
paint G cart 7A,7B 89 135 141 244
paint G cart 7C,7D 0 125 47 234

# Armour vests
paint V cart 31 220 90 255 127
paint V cart 40 104 234 124 256
paint V cart 41 215 142 243 171
paint V cart 42 235 234 251 252

# Medkits
paint M cart 30 235 82 256 112
paint M cart 46 207 218 233 254
paint M cart 4D 237 177 255 202

# Duke's weapons and hands, shotgun pickup
paint W cart 3D 213 145 242 246
paint W cart 58,59 178 202 239 240
paint W cart 5E,5F 51 210 104 238
paint W cart 62,63 222 0 256 78
paint W cart 62,63 112 208 154 249
paint W cart 62,63 154 208 194 236
paint W cart 6C,6D 0 148 59 245
paint W cart 6C,6D 190 0 256 86
paint W cart 72,73 86 147 142 254

# Muzzle flames
paint F cart 24 224 249 234 256
paint F cart 26 101 246 113 255
paint F cart 27 119 244 136 256
paint F cart 4D 137 236 162 254
# Sparks and casings flying from Duke's guns on the title.
paint F cart 5E,5F 107 132 136 158

# Plants
paint X cart 24 160 105 254 160
paint X cart 36 136 200 211 246

# Neon signs
paint N cart 42 203 154 256 178 opaque
paint N cart 43 80 226 134 256 opaque

# Sprites first seen on deeper runs.
paint B cart 39 202 0 256 56
paint G cart 41 215 171 242 227
paint L cart 43 0 176 80 251
paint L cart 4A 65 0 123 79
paint T cart 4A 191 167 255 215
paint B cart 4A 65 182 123 224
paint B cart 4D 0 64 68 126
paint L cart 4E 0 112 67 166
paint O cart 5C,5D 118 0 251 92
paint T cart 5E,5F 140 174 254 253
paint B cart 62,63 0 0 112 105
paint P cart 6E,6F 83 0 178 93
paint G cart 6E,6F 178 82 248 205
paint O cart 70,71 0 104 84 194
paint G cart 7C,7D 0 0 51 125
paint G cart 7C,7D 0 125 47 242
