# CastleVania: Symphony of the Night (Prototype) colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <CastleVania - Symphony of the Night (Prototype).tgc> \
#       --kernel <external BIOS> packs/castlevania-sotn-proto.spec -o packs/castlevania-sotn-proto.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). The game never shows pen 3
# (11,000 frames checked), and pens 1 and 2 are different tones: scenery values 3, 2, 1 and 0
# show as pens 0, 1, 2 and 4; sprites use other mappings (most have no pen 1 or no pen 2).
#
# Palette after the PlayStation game: a slate title with lavender letters on red, the violet
# night sky, the dark marble Entrance hall with red drapes and windows on the garden, cream
# marble blocks and stairs, mauve brick below, orange mermen, blue candle flames.
cart EEC4E8E3 200000
name CastleVania: Symphony of the Night (Prototype)

# Scenery
ramp 1 stone 16,12,20 50,43,58 86,77,94 132,122,136 178,168,178
# Entrance hall. The game draws the windows see-through, so their light pixels keep whatever
# hall artwork was there before: every hall ramp must share one pen 4, the moonlit violet sky
ramp 2 hall 14,10,16 48,34,48 84,64,78 126,107,139 168,150,200
ramp a drape 30,4,10 88,10,22 146,22,32 157,86,116 168,150,200
ramp b window 16,12,28 36,28,50 56,46,76 112,98,138 168,150,200
ramp c garden 8,22,14 18,58,36 40,112,58 104,131,129 168,150,200
ramp d marble 26,20,28 96,86,94 150,140,142 183,173,174 216,206,206
ramp e brick 12,8,18 32,24,40 56,42,66 87,70,93 118,98,120
ramp f arch 10,6,14 70,60,74 122,110,122 163,152,159 204,194,196
ramp X rock 10,8,18 56,56,74 114,114,134 168,167,174 222,220,214
ramp 3 sky 16,10,34 44,28,82 94,66,140 139,112,176 184,158,212
ramp 4 forest 6,20,14 20,62,38 50,124,62 100,157,96 150,190,130
ramp g garden-wall 12,14,20 38,46,56 78,90,98 114,124,129 150,158,160
ramp G ground 10,8,14 44,34,48 100,90,98 152,142,144 204,194,190
# Front end and story
ramp 5 moon 8,8,30 42,38,62 98,92,116 154,147,162 210,202,208
ramp 6 title-bg 12,16,20 44,54,58 96,110,108 123,135,132 150,160,156
# The outline round the letters (pen 0) is the red plate of the PlayStation logo
ramp 7 logo 178,26,12 104,66,160 112,78,172 159,129,208 206,180,244
ramp h subtitle 12,16,20 90,80,120 150,140,190 195,188,218 240,236,246
ramp W press 12,16,20 44,54,58 96,110,108 171,171,147 246,232,186
ramp Q panel 8,8,30 24,28,92 84,92,170 162,165,200 240,238,230
ramp U button 10,8,24 236,200,110 116,18,28 182,127,112 248,236,196
ramp S sea 6,8,30 22,36,86 62,92,152 131,151,191 200,210,230
ramp C cliff 12,8,24 46,36,72 98,84,130 154,141,174 210,198,218
# Prologue. The wall shows as a dither of pens 1 and 2 that breaks up the hems of the curtains, so
# every throne room ramp has the same dark pen 1: colours then meet only on drawn outlines
ramp B throne 10,12,14 18,18,22 32,52,48 91,129,114 150,206,180
ramp y throne-skull 10,12,14 18,18,22 50,92,80 105,152,135 160,212,190
ramp i curtain-swag 20,6,8 18,18,22 146,34,20 191,66,30 236,98,40
ramp w curtain 20,6,8 18,18,22 98,24,18 134,39,22 170,54,26
ramp x curtain-back 20,6,8 18,18,22 72,18,30 98,26,37 124,34,44
ramp j throne-pillar 16,12,12 18,18,22 108,90,78 154,136,118 200,182,158
ramp k throne-step 12,12,24 18,18,22 60,62,98 92,96,133 124,130,168
ramp l throne-carpet 30,4,6 18,18,22 100,14,20 136,24,24 172,34,28
ramp m throne-floor 24,6,6 18,18,22 150,50,20 188,81,31 226,112,42
# Dracula: black cloak with a red lining, brown and gold clothes, pale face, hands and hair
ramp D dracula-cloak 10,6,12 186,16,26 222,28,34 233,130,124 244,232,214
ramp z dracula-clothes 10,6,12 96,68,40 176,138,80 210,185,147 244,232,214
ramp J dracula-pale 10,6,12 136,120,134 238,218,204 246,233,222 255,248,240
ramp R richter 18,14,54 34,48,150 58,90,224 153,151,196 248,212,168
ramp P dracula-face 16,10,18 82,72,84 156,144,150 197,186,184 238,228,218
ramp n richter-face 26,12,12 112,62,34 188,124,84 219,171,133 250,218,182
ramp u cape 14,8,16 150,20,36 188,150,96 207,173,115 226,196,134
# Alucard is drawn in two planes: the even banks hold his black cloth (pen 0), its sheen
# (pen 1; the cape has its own ramp, with a red lining) and trim (pen 4), the odd banks only his hair, face and blade (pen 4)
ramp A alucard 14,8,16 74,64,92 188,150,96 207,173,115 226,196,134
ramp o alucard-hair 60,64,90 110,116,146 170,176,204 206,210,229 242,244,255
# Enemies, fire, items
ramp Z zombie 20,28,16 60,78,40 104,128,62 159,171,106 214,214,150
ramp L merman 74,20,12 140,58,16 212,104,28 233,158,68 255,212,108
ramp F flame 120,22,6 206,66,16 244,132,30 249,186,105 255,240,180
ramp p candle-flame 44,80,214 70,120,240 120,178,255 178,213,255 236,248,255
ramp q candlestick 132,86,32 170,116,44 212,160,70 232,196,117 252,232,164
ramp H item 60,20,4 150,86,16 206,146,44 230,191,102 255,236,160
ramp E effect 40,14,80 92,50,160 140,90,214 188,156,234 236,222,255
# HUD: olive-gold frame, blue magic bar, red heart
ramp 8 hud 12,14,40 84,72,40 150,130,66 193,175,111 236,220,156
ramp v orb 14,14,48 48,64,140 92,124,204 160,182,229 228,240,255
ramp r hud-bar 8,16,56 20,72,176 52,146,240 86,177,247 120,208,255
ramp s hud-panel 12,14,40 84,72,40 150,130,66 186,175,147 222,220,228
ramp t hud-heart 210,18,36 210,18,36 210,18,36 216,119,132 222,220,228
ramp V digit 24,16,48 236,222,176 236,222,176 246,238,202 255,252,240
# Text: cream, but pen 0 navy: only the Konami copyright draws text at pen 0, dark on white
ramp 9 text 10,10,26 236,222,176 236,222,176 246,238,202 255,252,230
# The room caption is drawn at pen 0: white, as on the PlayStation
ramp N caption 244,238,226 244,238,226 244,238,226 244,238,226 255,255,255
# Splash: the game.com logo, frame and Tiger line, on the white screen clear (pen 4). The clear
# has the same colours, so the splash darkens evenly, without its pieces showing as boxes
ramp K splash 10,14,60 44,52,104 44,52,104 130,140,190 236,240,255
ramp T clear 10,14,60 44,52,104 44,52,104 130,140,190 236,240,255
ramp M mark 176,132,40 176,132,40 176,132,40 176,132,40 236,240,255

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
# the logo's middle rows: the frames of a shimmer, 5-pixel strips in several banks
paint K cart 1F 103 0 163 160 opaque
paint K cart 37 250 66 255 226 opaque
paint K cart 6A,6F,7A 251 0 256 160 opaque
paint K cart 4A 250 88 255 256 opaque
paint K cart 5A 220 230 239 254 opaque
# its frame: the top and bottom edges repeat bank 62 columns 173-196, the sides bank 40 rows 248-255
paint K cart 62 180 173 188 197 opaque
paint K cart 40 228 248 256 256 opaque
# the (R), TM AND (C) 1999 TIGER ELECTRONICS LTD. line (its marks are gold, below)
paint K cart 2E 248 0 256 146 opaque

# --- Title: demon-vine backdrop (4C), logo (6B), PRESS (A) BUTTON (7A) ---
paint 6 cart 4C 0 0 160 200 opaque
paint 7 cart 6B 144 0 253 181
paint h cart 6B 227 27 253 181
paint h cart 6B 223 40 227 86
paint h cart 6B 223 105 227 181
# The pill is drawn opaque: dark ground, cream letters (pen 4)
paint W cart 7A 235 155 250 240 opaque

# --- Menu: moon and castle (4B), NEW GAME / PASSWORD buttons (1F) ---
paint 5 cart 4B 0 0 160 200 opaque
paint Q cart 1F 34 154 49 250 opaque
# Menu buttons: an unselected button's text (pen 1) in gold on its dark-red box (pen 2)
paint U cart 1F 34 154 49 250 opaque

# --- Prologue: throne room (59, 68), dialogue box (31), portraits (2F, 35) ---
paint B cart 59 0 0 200 256 opaque
# Traced from the art: curtains, pillar, skull, steps and carpet
paint y cart 59 25 238 90 254 opaque
paint y cart 59 25 243 105 254 opaque
paint y cart 59 25 244 122 254 opaque
paint j cart 59 25 154 181 169 opaque
paint j cart 59 156 154 181 171 opaque
paint j cart 59 157 154 181 172 opaque
paint j cart 59 158 154 181 173 opaque
paint j cart 59 159 154 181 175 opaque
paint w cart 59 25 169 94 170 opaque
paint w cart 59 27 169 86 171 opaque
paint w cart 59 31 169 86 172 opaque
paint w cart 59 34 169 86 173 opaque
paint w cart 59 38 169 86 174 opaque
paint w cart 59 42 169 86 175 opaque
paint w cart 59 45 169 86 176 opaque
paint w cart 59 49 169 86 177 opaque
paint w cart 59 52 169 86 178 opaque
paint w cart 59 56 169 86 179 opaque
paint w cart 59 59 169 86 180 opaque
paint w cart 59 62 169 86 181 opaque
paint w cart 59 64 169 86 182 opaque
paint w cart 59 67 169 86 183 opaque
paint w cart 59 69 169 86 184 opaque
paint w cart 59 72 169 86 185 opaque
paint w cart 59 74 172 98 186 opaque
paint w cart 59 76 172 98 187 opaque
paint w cart 59 77 233 80 235 opaque
paint w cart 59 78 172 98 188 opaque
paint w cart 59 78 232 87 234 opaque
paint w cart 59 79 231 87 234 opaque
paint w cart 59 80 172 98 189 opaque
paint w cart 59 81 173 114 190 opaque
paint w cart 59 81 230 87 234 opaque
paint w cart 59 82 173 114 191 opaque
paint w cart 59 82 229 87 234 opaque
paint w cart 59 83 173 114 193 opaque
paint w cart 59 83 228 88 233 opaque
paint w cart 59 84 173 114 194 opaque
paint w cart 59 84 227 91 232 opaque
paint w cart 59 85 173 114 195 opaque
paint w cart 59 85 226 91 232 opaque
paint w cart 59 86 173 114 196 opaque
paint w cart 59 86 224 108 231 opaque
paint w cart 59 87 173 114 198 opaque
paint w cart 59 87 223 108 231 opaque
paint w cart 59 88 173 114 199 opaque
paint w cart 59 88 221 108 231 opaque
paint w cart 59 89 169 93 201 opaque
paint w cart 59 89 219 108 231 opaque
paint w cart 59 90 173 114 202 opaque
paint w cart 59 90 216 108 231 opaque
paint w cart 59 91 173 114 224 opaque
paint w cart 59 89 171 98 201 opaque
paint w cart 59 96 167 97 232 opaque
paint w cart 59 98 173 106 232 opaque
paint w cart 59 99 169 103 171 opaque
paint w cart 59 104 172 109 230 opaque
paint w cart 59 108 169 111 171 opaque
paint w cart 59 91 173 112 226 opaque
paint w cart 59 113 172 119 179 opaque
paint w cart 59 91 182 125 219 opaque
paint w cart 59 91 182 120 223 opaque
paint w cart 59 91 182 117 224 opaque
paint w cart 59 116 169 125 171 opaque
paint w cart 59 117 169 120 175 opaque
paint w cart 59 91 182 123 221 opaque
paint w cart 59 84 183 128 194 opaque
paint w cart 59 91 183 127 217 opaque
paint w cart 59 91 183 126 219 opaque
paint w cart 59 91 195 137 209 opaque
paint w cart 59 91 210 133 215 opaque
paint w cart 59 84 184 130 194 opaque
paint w cart 59 81 185 136 190 opaque
paint w cart 59 84 185 133 194 opaque
paint w cart 59 129 185 133 215 opaque
paint w cart 59 83 185 134 192 opaque
paint w cart 59 129 193 135 209 opaque
paint w cart 59 129 193 134 213 opaque
paint w cart 59 81 186 139 190 opaque
paint w cart 59 91 198 138 209 opaque
paint w cart 59 91 202 139 207 opaque
paint w cart 59 81 187 144 190 opaque
paint w cart 59 139 187 144 192 opaque
paint w cart 59 91 203 140 206 opaque
paint w cart 59 140 187 143 193 opaque
paint w cart 59 139 188 145 191 opaque
paint i cart 59 25 170 27 179 opaque
paint i cart 59 25 171 31 179 opaque
paint i cart 59 26 173 38 180 opaque
paint i cart 59 27 173 38 181 opaque
paint i cart 59 29 173 38 185 opaque
paint i cart 59 25 172 34 179 opaque
paint i cart 59 31 175 45 186 opaque
paint i cart 59 33 175 45 187 opaque
paint i cart 59 34 176 49 189 opaque
paint i cart 59 36 177 52 192 opaque
paint i cart 59 37 178 56 195 opaque
paint i cart 59 29 174 42 185 opaque
paint i cart 59 38 178 56 198 opaque
paint i cart 59 39 179 59 199 opaque
paint i cart 59 41 180 62 200 opaque
paint i cart 59 43 181 64 201 opaque
paint i cart 59 44 182 67 202 opaque
paint i cart 59 47 183 69 203 opaque
paint i cart 59 49 184 72 204 opaque
paint i cart 59 51 184 72 205 opaque
paint i cart 59 52 185 74 206 opaque
paint i cart 59 55 186 76 207 opaque
paint i cart 59 57 187 78 208 opaque
paint i cart 59 59 188 80 209 opaque
paint i cart 59 61 190 82 210 opaque
paint i cart 59 63 191 83 211 opaque
paint i cart 59 65 193 84 212 opaque
paint i cart 59 67 195 86 213 opaque
paint i cart 59 69 196 87 214 opaque
paint i cart 59 70 198 88 215 opaque
paint i cart 59 71 199 89 216 opaque
paint i cart 59 72 199 89 217 opaque
paint i cart 59 73 201 90 218 opaque
paint i cart 59 74 201 90 219 opaque
paint i cart 59 75 193 84 228 opaque
paint i cart 59 75 188 79 232 opaque
paint i cart 59 75 187 77 234 opaque
paint i cart 59 75 187 78 233 opaque
paint i cart 59 75 189 81 231 opaque
paint i cart 59 75 190 82 230 opaque
paint i cart 59 75 191 83 229 opaque
paint i cart 59 67 194 85 213 opaque
paint i cart 59 75 198 88 223 opaque
paint i cart 59 75 195 86 226 opaque
paint i cart 59 75 194 85 227 opaque
paint i cart 59 75 196 87 224 opaque
paint i cart 59 75 199 89 221 opaque
paint i cart 59 71 202 91 216 opaque
paint x cart 59 34 199 41 202 opaque
paint x cart 59 34 207 57 211 opaque
paint x cart 59 34 189 36 191 opaque
paint x cart 59 35 197 38 202 opaque
paint x cart 59 35 204 41 211 opaque
paint x cart 59 35 229 68 232 opaque
paint x cart 59 36 193 37 212 opaque
paint x cart 59 36 225 68 232 opaque
paint x cart 59 36 195 38 212 opaque
paint x cart 59 37 206 55 219 opaque
paint x cart 59 37 224 38 234 opaque
paint x cart 59 35 198 39 202 opaque
paint x cart 59 36 199 41 212 opaque
paint x cart 59 38 206 55 232 opaque
paint x cart 59 36 200 43 203 opaque
paint x cart 59 36 201 45 203 opaque
paint x cart 59 36 202 47 203 opaque
paint x cart 59 46 203 49 205 opaque
paint x cart 59 49 204 51 232 opaque
paint x cart 59 49 205 53 232 opaque
paint x cart 59 53 206 55 233 opaque
paint x cart 59 38 208 59 232 opaque
paint x cart 59 56 209 60 233 opaque
paint x cart 59 38 209 61 232 opaque
paint x cart 59 38 210 63 232 opaque
paint x cart 59 61 211 64 233 opaque
paint x cart 59 38 211 65 232 opaque
paint x cart 59 38 212 67 232 opaque
paint x cart 59 65 213 68 233 opaque
paint x cart 59 38 213 69 231 opaque
paint x cart 59 38 214 70 231 opaque
paint x cart 59 38 215 71 231 opaque
paint x cart 59 38 216 72 231 opaque
paint x cart 59 71 219 75 232 opaque
paint x cart 59 38 217 73 231 opaque
paint x cart 59 38 218 74 231 opaque
paint x cart 59 73 219 75 234 opaque
paint k cart 59 154 201 172 205 opaque
paint k cart 59 155 201 164 224 opaque
paint k cart 59 154 222 156 229 opaque
paint k cart 59 155 201 156 234 opaque
paint k cart 59 163 193 181 203 opaque
paint k cart 59 155 201 172 213 opaque
paint k cart 59 172 176 181 203 opaque
paint l cart 59 148 234 181 254 opaque
paint l cart 59 156 224 181 254 opaque
paint l cart 59 164 213 181 254 opaque
paint l cart 59 172 203 181 254 opaque
paint m cart 59 181 154 182 254 opaque
paint m cart 68 140 150 160 256 opaque
paint Q cart 31 0 203 65 253
paint n cart 2F 0 147 57 193 opaque
paint P cart 35 196 0 256 240 opaque
# Dracula and Richter
paint D cart 6D 144 216 225 255
paint D cart 75 144 168 224 250
paint D cart 6F 150 96 250 187
paint D cart 7A 153 78 250 155
paint D cart 5D 146 122 256 218
# Standing: clothes, collar, face and hair, the hand and cravat on his chest
paint z cart 6D 153 216 173 245
paint z cart 6D 173 216 225 230
paint z cart 6D 173 230 200 246
paint D cart 6D 149 245 154 255
paint J cart 6D 144 229 154 245
paint J cart 6D 164 236 170 246
paint J cart 6D 156 247 160 250
# Cloak thrown open: sleeves and trousers, face, shirt and hands; the sash and lining stay red
paint z cart 75 149 175 158 203
paint z cart 75 149 219 157 241
paint z cart 75 155 199 170 211
paint z cart 75 171 206 200 210
paint z cart 75 171 210 180 222
paint z cart 75 180 219 198 224
paint J cart 75 144 203 156 220
paint J cart 75 156 210 165 221
paint J cart 75 146 168 157 175
paint J cart 75 147 241 156 250
paint R cart 79 209 145 256 177
paint R cart 74 214 148 256 248
paint R cart 7C 211 0 256 67
paint R cart 32 202 62 256 183
paint R cart 37 0 217 48 255

# --- Story cinematics: sea (52/53), cliff (54) ---
paint S cart 52,53 0 0 160 200 opaque
paint C cart 54 0 0 160 200 opaque

# --- Forest: night sky (4F), trees (79), ground tiles ---
paint 3 cart 4F 0 0 160 200 opaque
paint 4 cart 79 50 0 130 128 opaque
paint g cart 79 92 0 130 128 opaque
# The strip that continues the trees to the right, 14 rows lower in its bank
paint 4 cart 43 80 240 144 256 opaque
paint g cart 43 106 240 144 256 opaque
paint G cart 31 211 238 242 254 opaque
paint G cart 32 168 240 183 256 opaque
# Marble blocks of the gate
paint d cart 2C 235 238 251 254 opaque
paint d cart 2E 142 240 174 256 opaque
paint d cart 2F 0 238 48 254 opaque
paint d cart 30 22 240 86 256 opaque
paint d cart 76 216 240 248 256 opaque
paint d cart 7C 211 239 227 255 opaque

# --- Entrance hall (5E, 71) ---
paint 2 cart 5E 0 150 144 253 opaque
paint 2 cart 71 0 130 144 250 opaque
# Drapes: the valance over wall and windows, and a pair beside each niche
paint a cart 5E 0 150 15 253 opaque
paint a cart 5E 15 167 118 180 opaque
paint a cart 5E 15 222 118 237 opaque
paint a cart 71 0 130 17 250 opaque
# Window panes: sky above, trees at the left and lower right, the hedge below
paint b cart 71 18 172 24 203 opaque
paint b cart 71 24 166 30 209 opaque
paint b cart 71 30 161 100 212 opaque
paint c cart 71 38 161 100 175 opaque
paint c cart 71 88 190 99 211 opaque
paint c cart 71 100 161 140 212 opaque
# Floor and ceiling edges, broken blocks and stairs at both ends
paint d cart 33 246 36 256 256 opaque
paint d cart 6D 246 98 253 172 opaque
paint d cart 6A 131 154 140 242 opaque
paint d cart 1E 0 53 44 105 opaque
paint d cart 1E 0 188 44 224 opaque
paint d cart 7E 213 53 256 101 opaque

# --- Corridor and lower room: brick wall (46) and its dark edge (5A), stairs (57, 2D),
# ledges (1E, 37), alcove with gargoyle (7F), hanging platform (52) ---
paint e cart 46 144 126 256 246 opaque
paint e cart 5A 160 230 220 254 opaque
paint d cart 57 166 0 256 136 opaque
paint e cart 7E 82 200 148 252 opaque
paint d cart 2D 210 0 256 110 opaque
paint d cart 1E 102 0 118 140 opaque
paint d cart 37 138 74 150 146 opaque
paint e cart 37 150 74 170 146 opaque
paint f cart 7F 0 222 48 245 opaque
paint d cart 52 144 200 160 248 opaque

# --- Corridor rock pile (5D) ---
paint X cart 5D 146 0 256 122

# --- HUD (37) ---
paint 8 cart 37 114 0 138 112
paint r cart 37 118 33 126 89
paint s cart 37 126 33 131 89
paint t cart 37 126 50 131 56
# The magic bar's fill (two shimmer frames) and the orb
paint r cart 48 246 200 251 254 opaque
paint r cart 61 144 179 149 233 opaque
paint v cart 43 230 240 246 256

# --- Alucard (banks 20-29, sprite plane pairs) ---
paint A cart 20,22,24,26,28 0 0 256 256
# Cape, cel by cel
paint u cart 20 0 0 20 30
paint u cart 20 0 96 20 128
paint u cart 20 0 178 20 208
paint u cart 20 64 200 95 238
paint u cart 20 149 0 178 40
paint u cart 20 149 90 170 120
paint u cart 20 149 176 176 210
paint u cart 20 220 0 246 32
paint u cart 20 212 125 240 165
paint u cart 20 222 181 250 192
paint u cart 22 0 0 26 38
paint u cart 22 0 90 24 130
paint u cart 22 0 154 24 192
paint u cart 22 65 182 80 212
paint u cart 22 131 0 150 30
paint u cart 22 131 81 150 110
paint u cart 22 131 163 150 200
paint u cart 22 208 0 244 24
paint u cart 22 197 120 232 140
paint u cart 22 195 154 214 192
paint u cart 22 205 216 250 236
paint u cart 24 10 0 28 38
paint u cart 24 6 99 30 132
paint u cart 24 6 156 30 188
paint u cart 24 62 43 82 70
paint u cart 24 62 145 82 170
paint u cart 24 100 45 112 75
paint u cart 24 100 162 116 196
paint u cart 24 142 0 166 26
paint u cart 24 135 135 160 165
paint u cart 24 175 0 200 32
paint u cart 24 190 86 206 120
paint u cart 24 195 138 218 156
paint u cart 24 185 175 222 196
paint u cart 24 232 0 254 30
paint u cart 26 12 0 35 32
paint u cart 26 10 57 40 88
paint u cart 26 0 115 28 148
paint u cart 26 0 169 18 190
paint u cart 26 6 219 48 240
paint u cart 26 48 0 66 30
paint u cart 26 58 50 72 80
paint u cart 26 48 157 62 182
paint u cart 26 58 210 88 236
paint u cart 26 115 0 133 34
paint u cart 26 115 54 133 88
paint u cart 26 110 107 137 140
paint u cart 26 158 0 187 30
paint u cart 26 160 50 182 78
paint u cart 26 160 190 183 210
paint u cart 26 168 211 182 235
paint u cart 26 205 0 230 32
paint u cart 26 200 48 243 66
paint u cart 26 205 84 243 98
paint u cart 28 18 0 44 22
paint u cart 28 15 45 36 72
paint u cart 28 20 83 42 104
paint u cart 28 56 0 78 26
paint u cart 28 66 50 80 76
paint u cart 28 64 95 82 128
paint u cart 28 65 143 92 160
paint u cart 28 102 0 124 30
paint u cart 28 104 74 124 100
paint u cart 28 140 107 163 122
paint u cart 28 138 202 167 218
paint u cart 28 178 45 198 72
paint u cart 28 186 131 204 160
paint u cart 28 222 218 236 236
# Hair the even bank also draws, in the frames where it streams out
paint o cart 26 0 72 10 96
paint o cart 28 0 9 15 32
paint o cart 28 0 58 10 84
paint o cart 28 0 92 14 121
paint o cart 28 48 70 60 92
paint o cart 28 48 144 60 178
paint o cart 28 86 5 101 31
paint o cart 28 171 143 184 153
paint o cart 24 135 84 149 109
paint o cart 20 212 20 222 50
paint o cart 20 64 78 72 90
paint o cart 21,23,25,27,29 0 0 256 256

# --- Enemies ---
# Zombies
paint Z cart 31 200 64 256 238
paint Z cart 37 81 206 113 239
paint Z cart 2E 176 225 221 256
paint Z cart 7C 71 224 116 255
# Fire-spitting mermen (lower room)
paint L cart 1E 181 148 229 181
paint L cart 1E 118 52 157 91
paint L cart 2F 146 181 187 218
paint L cart 2F 57 188 93 222
paint L cart 74 79 214 128 247
paint L cart 7B 102 224 154 255
paint L cart 36 213 36 253 84
# Fire, candles, spit
# Candles: three frames, blue flame over a gold stick
paint q cart 58 170 242 215 256
paint p cart 58 170 242 175 256
paint p cart 58 185 242 190 256
paint p cart 58 200 242 205 256
paint F cart 47 140 226 150 255
paint F cart 36 0 160 53 210
paint F cart 2D 104 173 160 211
# Hearts and item drops. Most are the game.com logo's spinning dot, drawn opaque there:
# the splash's white under them
paint K cart 50 242 236 255 249 opaque
paint K cart 51 240 232 253 245 opaque
paint K cart 58 231 242 244 255 opaque
paint K cart 68 160 243 186 256 opaque
paint H cart 6C 23 242 34 256
paint H cart 50 242 236 255 249
paint H cart 51 240 232 253 245
paint H cart 53 192 240 238 255
paint H cart 58 231 242 244 255
# the leaf is also the game.com logo's dot, drawn opaque there: the splash's white under it
paint K cart 5D 119 243 132 256 opaque
paint H cart 5D 119 243 132 256
paint H cart 68 160 243 186 256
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
