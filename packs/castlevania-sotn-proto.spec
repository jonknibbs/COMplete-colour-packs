# CastleVania: Symphony of the Night (Prototype) colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <CastleVania - Symphony of the Night (Prototype).tgc> \
#       --kernel <external BIOS> packs/castlevania-sotn-proto.spec -o packs/castlevania-sotn-proto.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
cart EEC4E8E3 200000
name CastleVania: Symphony of the Night (Prototype)

ramp 1 stone 12,12,32 52,56,100 52,56,100 118,122,166 186,190,222
ramp 2 hall 16,12,38 66,58,116 66,58,116 138,132,184 206,200,236
ramp 3 sky 12,8,36 48,36,104 48,36,104 116,92,166 196,178,222
ramp 4 forest 6,16,22 22,52,60 22,52,60 52,98,94 120,150,162
ramp 5 moon 6,6,18 58,58,96 58,58,96 204,198,160 250,246,216
ramp 6 title-bg 10,4,14 58,12,32 58,12,32 108,40,72 160,92,124
ramp 7 logo 44,6,8 156,22,28 156,22,28 224,176,64 255,236,166
ramp 8 hud 12,8,22 124,26,32 124,26,32 218,178,72 250,240,204
# Text: cream, but pen 0 navy: only the Konami copyright draws text at pen 0, dark on white
ramp 9 text 10,10,26 236,222,176 236,222,176 246,238,202 255,252,230
ramp A alucard 40,6,16 46,50,120 46,50,120 214,214,232 250,250,255
ramp B throne 18,8,32 72,40,104 72,40,104 152,112,172 216,192,232
ramp D dracula 30,4,10 116,20,32 116,20,32 206,196,196 246,240,236
ramp R richter 20,14,32 50,72,146 50,72,146 230,190,150 250,240,222
ramp Z zombie 14,26,10 62,98,46 62,98,46 150,182,112 212,226,182
ramp L gremlin 12,30,32 40,110,100 40,110,100 142,200,172 220,240,222
ramp F flame 84,16,0 212,92,16 212,92,16 255,200,72 255,246,204
ramp H item 60,20,4 176,110,20 176,110,20 250,214,90 255,248,214
ramp P portrait 22,12,20 108,70,70 108,70,70 214,180,156 248,232,216
ramp Q panel 10,8,24 90,22,30 90,22,30 214,174,74 248,236,196
ramp G ground 14,14,10 54,48,36 54,48,36 112,104,76 170,162,128
ramp S sea 4,10,28 22,52,100 22,52,100 82,124,176 190,214,240
ramp C cliff 10,12,26 52,58,90 52,58,90 126,136,172 208,214,236
# Splash: the game.com logo, frame and Tiger line, on the white screen clear (pen 4)
ramp K splash 10,14,60 44,52,104 44,52,104 130,140,190 236,240,255
ramp E effect 30,10,50 120,60,170 120,60,170 200,160,240 246,230,255
ramp X rock 22,16,12 82,66,52 82,66,52 150,132,108 214,200,176
# Screen clear: white at pen 4 like the LCD. Its other pens show in fades and at the entrance
# hall's left edge (a dithered fade to black), so they are the castle's muted navy, and match
# the splash ramp (K) so the splash darkens evenly, without its pieces showing as boxes
ramp T clear 10,14,60 44,52,104 44,52,104 130,140,190 236,240,255
ramp M mark 176,132,40 176,132,40 176,132,40 176,132,40 236,240,255
ramp N caption 150,26,36 150,26,36 150,26,36 224,176,64 250,226,160
ramp W press 20,6,12 58,12,32 58,12,32 224,176,64 255,236,166
ramp U button 10,8,24 236,200,110 90,22,30 214,174,74 248,236,196
ramp V digit 60,14,20 236,222,176 236,222,176 246,238,202 255,252,230

# --- Base: every art bank (1E-37, 40-7F) in castle stone ---
paint 1 cart 1E 0 0 256 256 opaque
paint 1 cart 1F 0 0 256 256 opaque
paint 1 cart 20 0 0 256 256 opaque
paint 1 cart 21 0 0 256 256 opaque
paint 1 cart 22 0 0 256 256 opaque
paint 1 cart 23 0 0 256 256 opaque
paint 1 cart 24 0 0 256 256 opaque
paint 1 cart 25 0 0 256 256 opaque
paint 1 cart 26 0 0 256 256 opaque
paint 1 cart 27 0 0 256 256 opaque
paint 1 cart 28 0 0 256 256 opaque
paint 1 cart 29 0 0 256 256 opaque
paint 1 cart 2A 0 0 256 256 opaque
paint 1 cart 2B 0 0 256 256 opaque
paint 1 cart 2C 0 0 256 256 opaque
paint 1 cart 2D 0 0 256 256 opaque
paint 1 cart 2E 0 0 256 256 opaque
paint 1 cart 2F 0 0 256 256 opaque
paint 1 cart 30 0 0 256 256 opaque
paint 1 cart 31 0 0 256 256 opaque
paint 1 cart 32 0 0 256 256 opaque
paint 1 cart 33 0 0 256 256 opaque
paint 1 cart 34 0 0 256 256 opaque
paint 1 cart 35 0 0 256 256 opaque
paint 1 cart 36 0 0 256 256 opaque
paint 1 cart 37 0 0 256 256 opaque
paint 1 cart 40 0 0 256 256 opaque
paint 1 cart 41 0 0 256 256 opaque
paint 1 cart 42 0 0 256 256 opaque
paint 1 cart 43 0 0 256 256 opaque
paint 1 cart 44 0 0 256 256 opaque
paint 1 cart 45 0 0 256 256 opaque
paint 1 cart 46 0 0 256 256 opaque
paint 1 cart 47 0 0 256 256 opaque
paint 1 cart 48 0 0 256 256 opaque
paint 1 cart 49 0 0 256 256 opaque
paint 1 cart 4A 0 0 256 256 opaque
paint 1 cart 4B 0 0 256 256 opaque
paint 1 cart 4C 0 0 256 256 opaque
paint 1 cart 4D 0 0 256 256 opaque
paint 1 cart 4E 0 0 256 256 opaque
paint 1 cart 4F 0 0 256 256 opaque
paint 1 cart 50 0 0 256 256 opaque
paint 1 cart 51 0 0 256 256 opaque
paint 1 cart 52 0 0 256 256 opaque
paint 1 cart 53 0 0 256 256 opaque
paint 1 cart 54 0 0 256 256 opaque
paint 1 cart 55 0 0 256 256 opaque
paint 1 cart 56 0 0 256 256 opaque
paint 1 cart 57 0 0 256 256 opaque
paint 1 cart 58 0 0 256 256 opaque
paint 1 cart 59 0 0 256 256 opaque
paint 1 cart 5A 0 0 256 256 opaque
paint 1 cart 5B 0 0 256 256 opaque
paint 1 cart 5C 0 0 256 256 opaque
paint 1 cart 5D 0 0 256 256 opaque
paint 1 cart 5E 0 0 256 256 opaque
paint 1 cart 5F 0 0 256 256 opaque
paint 1 cart 60 0 0 256 256 opaque
paint 1 cart 61 0 0 256 256 opaque
paint 1 cart 62 0 0 256 256 opaque
paint 1 cart 63 0 0 256 256 opaque
paint 1 cart 64 0 0 256 256 opaque
paint 1 cart 65 0 0 256 256 opaque
paint 1 cart 66 0 0 256 256 opaque
paint 1 cart 67 0 0 256 256 opaque
paint 1 cart 68 0 0 256 256 opaque
paint 1 cart 69 0 0 256 256 opaque
paint 1 cart 6A 0 0 256 256 opaque
paint 1 cart 6B 0 0 256 256 opaque
paint 1 cart 6C 0 0 256 256 opaque
paint 1 cart 6D 0 0 256 256 opaque
paint 1 cart 6E 0 0 256 256 opaque
paint 1 cart 6F 0 0 256 256 opaque
paint 1 cart 70 0 0 256 256 opaque
paint 1 cart 71 0 0 256 256 opaque
paint 1 cart 72 0 0 256 256 opaque
paint 1 cart 73 0 0 256 256 opaque
paint 1 cart 74 0 0 256 256 opaque
paint 1 cart 75 0 0 256 256 opaque
paint 1 cart 76 0 0 256 256 opaque
paint 1 cart 77 0 0 256 256 opaque
paint 1 cart 78 0 0 256 256 opaque
paint 1 cart 79 0 0 256 256 opaque
paint 1 cart 7A 0 0 256 256 opaque
paint 1 cart 7B 0 0 256 256 opaque
paint 1 cart 7C 0 0 256 256 opaque
paint 1 cart 7D 0 0 256 256 opaque
paint 1 cart 7E 0 0 256 256 opaque
paint 1 cart 7F 0 0 256 256 opaque

# --- Boot: game.com splash (bank 77 logo, 5A frame) ---
paint K cart 77 167 58 196 217 opaque
# the logo's middle rows (the dashed band), a strip at the bottom of bank 4A
paint K cart 4A 250 88 255 256 opaque
paint K cart 5A 160 230 239 254 opaque
# its frame: the top and bottom edges repeat bank 62 columns 173-196, the sides bank 40 rows 248-255
paint K cart 62 180 173 188 197 opaque
paint K cart 40 228 248 256 256 opaque
# the (R), TM AND (C) 1999 TIGER ELECTRONICS LTD. line (its marks are gold, below)
paint K cart 2E 248 0 256 146 opaque

# --- Title: demon-vine backdrop (4C), logo (6B), PRESS (A) BUTTON (7A) ---
paint 6 cart 4C 0 0 160 200 opaque
paint 7 cart 6B 144 0 253 181
# The pill is drawn opaque: dark ground, cream letters (pen 4)
paint W cart 7A 235 155 250 240 opaque

# --- Menu: moon and castle (4B), NEW GAME / PASSWORD buttons (1F) ---
paint 5 cart 4B 0 0 160 200 opaque
paint Q cart 1F 34 154 49 250 opaque
# Menu buttons: an unselected button's text (pen 1) in gold on its dark-red box (pen 2)
paint U cart 1F 34 154 49 250 opaque

# --- Prologue: throne room (59, 68), dialogue box (31), portraits (2F, 35) ---
paint B cart 59 0 0 200 240 opaque
paint B cart 68 128 128 160 256 opaque
paint Q cart 31 0 203 65 253
paint P cart 2F 0 147 57 193 opaque
paint P cart 35 196 0 256 240 opaque
# Dracula and Richter
paint D cart 6D 144 216 225 255
paint D cart 75 144 168 224 250
paint D cart 6F 150 96 250 187
paint D cart 7A 153 78 250 155
paint R cart 79 209 145 256 177
paint R cart 74 214 148 256 248
paint R cart 7C 211 0 256 67
paint R cart 32 202 62 256 183

# --- Story cinematics: sea (52/53), cliff (54) ---
paint S cart 52,53 0 0 160 200 opaque
paint C cart 54 0 0 160 200 opaque

# --- Forest: night sky (4F), trees (79), ground tiles ---
paint 3 cart 4F 0 0 160 200 opaque
paint 4 cart 79 50 0 130 128 opaque
paint G cart 31 211 238 242 254 opaque

# --- Entrance hall (5E, 71) ---
paint 2 cart 5E 0 150 144 253 opaque
paint 2 cart 71 0 130 144 250 opaque

# --- Corridor rock pile (5D) ---
paint X cart 5D 146 0 256 218

# --- HUD (37) ---
paint 8 cart 37 114 0 138 112

# --- Alucard (banks 20-29, sprite plane pairs) ---
paint A cart 20,21,22,23,24,25,26,27,28,29 0 0 256 256

# --- Enemies ---
# Zombies
paint Z cart 1E 181 148 229 181
paint Z cart 31 200 64 256 238
paint Z cart 37 0 217 48 255
paint Z cart 37 81 206 113 239
paint Z cart 2E 176 225 221 256
paint Z cart 7C 71 224 116 255
# Fire-spitting gremlins (lower room)
paint L cart 1E 118 52 157 91
paint L cart 2F 146 181 187 218
paint L cart 2F 57 188 93 222
paint L cart 74 79 214 128 247
paint L cart 7B 102 224 154 255
paint L cart 36 213 36 253 84
# Fire, candles, spit
paint F cart 58 170 242 215 256
paint F cart 36 0 160 53 210
paint F cart 2D 104 173 160 211
# Hearts and item drops
paint H cart 6C 23 242 34 256
paint H cart 50 242 236 255 249
paint H cart 51 240 232 253 245
paint H cart 53 192 240 238 255
paint H cart 58 231 242 244 255
# the leaf is also the game.com logo's dot, drawn opaque there: the splash's white under it
paint K cart 5D 119 243 132 256 opaque
paint H cart 5D 119 243 132 256
paint H cart 68 160 243 186 256
paint H cart 43 230 240 246 256
# Dissolve and magic effects
paint E cart 1E 118 128 156 162
paint E cart 1E 229 39 256 72
paint E cart 1F 74 156 99 190
paint E cart 2C 66 70 84 102
paint E cart 37 220 141 250 171
paint E cart 41 168 220 222 251
paint E cart 67 0 227 95 256

# --- Font glyphs (story text, dialogue, HUD digits), scattered in bank bottom rows ---
paint 9 cart 41 182 251 191 256
paint 9 cart 41 211 251 222 255
paint 9 cart 41 200 251 211 255
paint 9 cart 42 0 252 8 256
paint 9 cart 42 8 252 16 256
paint 9 cart 42 30 252 37 256
paint 9 cart 42 44 252 51 256
paint 9 cart 42 58 252 65 256
paint 9 cart 42 65 252 72 256
paint 9 cart 42 51 252 58 256
paint 9 cart 42 72 252 79 256
paint 9 cart 42 86 252 93 256
paint 9 cart 42 16 252 23 256
paint 9 cart 42 244 253 251 256
paint 9 cart 43 220 250 230 256
paint 9 cart 43 151 251 158 256
paint 9 cart 44 215 250 226 256
paint 9 cart 44 204 250 215 256
paint 9 cart 44 7 254 14 255
paint 9 cart 44 0 254 7 255
paint 9 cart 45 180 248 191 256
paint 9 cart 45 191 248 202 256
paint 9 cart 45 202 248 212 256
paint 9 cart 45 212 248 223 255
paint 9 cart 45 223 248 234 255
paint 9 cart 45 234 248 245 255
paint 9 cart 45 245 248 253 256
paint 9 cart 45 174 252 179 256
paint 9 cart 46 172 252 179 256
paint 9 cart 46 207 252 214 256
paint 9 cart 46 221 252 228 256
paint 9 cart 46 214 252 221 256
paint 9 cart 46 179 252 186 256
paint 9 cart 46 193 252 200 256
paint 9 cart 46 165 252 172 256
paint 9 cart 46 251 252 256 256
paint 9 cart 4A 127 244 134 256
paint 9 cart 4A 166 250 173 256
paint 9 cart 4A 152 250 159 256
paint 9 cart 4A 159 250 166 256
paint 9 cart 4A 145 250 152 256
paint 9 cart 4A 180 250 187 255
paint 9 cart 4A 208 250 215 255
paint 9 cart 4A 194 250 201 255
paint 9 cart 4A 173 250 180 255
paint 9 cart 4A 201 250 208 255
paint 9 cart 4A 243 250 250 254
paint 9 cart 4A 215 250 222 254
paint 9 cart 4A 236 250 243 254
paint 9 cart 4B 11 246 22 256
paint 9 cart 4B 33 246 44 256
paint 9 cart 4B 0 246 11 256
paint 9 cart 4B 148 246 159 255
paint 9 cart 4C 160 251 167 255
paint 9 cart 4C 167 251 174 255
paint 9 cart 4C 174 251 181 255
paint 9 cart 4C 191 251 196 256
paint 9 cart 4C 196 251 201 256
paint 9 cart 4C 186 251 191 256
paint 9 cart 4C 244 251 251 254
paint 9 cart 4C 230 251 237 254
paint 9 cart 4C 223 251 230 254
paint 9 cart 4C 237 251 244 254
paint 9 cart 4C 251 251 256 255
paint 9 cart 4D 144 252 151 255
paint 9 cart 4D 151 252 158 255
paint 9 cart 4D 160 250 167 253
paint 9 cart 4D 160 253 167 256
paint 9 cart 4D 237 250 242 254
paint 9 cart 4D 217 250 222 254
paint 9 cart 4D 212 250 217 254
paint 9 cart 4D 207 250 212 254
paint 9 cart 4D 222 250 227 254
paint 9 cart 4D 202 250 207 254
paint 9 cart 4D 192 250 197 254
paint 9 cart 4D 177 250 182 254
paint 9 cart 4D 187 250 192 254
paint 9 cart 4D 172 250 177 254
paint 9 cart 4D 182 250 187 254
paint 9 cart 4D 167 250 172 254
paint 9 cart 4D 227 253 232 256
paint 9 cart 4D 232 250 237 253
paint 9 cart 4D 227 250 232 253
paint 9 cart 50 153 238 160 250
paint 9 cart 51 106 245 117 256
paint 9 cart 51 84 245 95 256
paint 9 cart 51 117 245 128 256
paint 9 cart 52 138 238 143 250
paint 9 cart 57 53 248 63 255
paint 9 cart 57 43 248 53 255
paint 9 cart 57 71 248 79 256
paint 9 cart 57 63 248 71 256
paint 9 cart 57 100 248 107 256
paint 9 cart 57 86 248 93 256
paint 9 cart 57 93 248 100 256
paint 9 cart 57 107 248 114 255
paint 9 cart 58 130 247 141 256
paint 9 cart 5C 111 247 122 256
paint 9 cart 5C 100 247 111 256
paint 9 cart 62 180 244 188 253
paint 9 cart 6C 130 242 141 254
paint 9 cart 76 0 242 11 254

# --- Screen clear: the kernel's full-screen clear, behind the game.com splash and the
# Konami copyright (navy text), white on both as on the LCD ---
fill T kernel 010000 160 200
# Copyright marks: (R), TM and (C) glyphs at the right edge of bank 2E, drawn on the
# copyright screen and on the game.com splash, gold on the white of both
paint M cart 2E 248 0 256 7
paint M cart 2E 248 11 256 20
paint M cart 2E 248 38 256 45

# --- Story drop capitals (W, M), larger glyphs than the rest of the story font ---
paint 9 cart 78 109 240 120 255
paint 9 cart 75 130 240 141 256

# --- Room caption ("Entrance"): dark on the LCD (pen 0), so crimson, not the cream of
# the story and copyright text; its glyphs are used by no other text ---
paint N cart 6C 94 242 106 254
paint N cart 62 180 234 188 253
paint N cart 43 220 250 230 256
paint N cart 45 245 248 253 256
paint N cart 57 63 248 79 256

# --- HUD digits: dark on the cream heart bar (pen 0), cream in the health circle (pen 4).
# The digits the Konami copyright uses at pen 0 (4D 207-221, 227-241) keep the text ramp ---
paint V cart 4D 167 250 207 254
