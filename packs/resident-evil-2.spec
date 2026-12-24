# Resident Evil 2 colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Resident Evil 2.tgc> --kernel <external BIOS> \
#       packs/resident-evil-2.spec -o packs/resident-evil-2.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
#
# Palette after screenshots of the original game: Leon's blue R.P.D. vest, jeans and auburn
# hair, grey-green zombies in olive trousers, the crimson licker, terracotta brick alleys,
# red barrels and fire engine, a yellow taxi, the bus and the station's teal doors, tan
# plaster and brown wood in the police station, grey-green concrete in its basement and
# the laboratory, whose WEST AREA and EAST AREA lettering is red.
#
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). THE GAME NEVER SHOWS PEN 3:
# rooms and stills draw art values 3, 2, 1, 0 as pens 0, 1, 2, 4, and figures draw 3, 2, 1 as
# pens 0, 1, 4. So pens 1 and 2 carry a ramp's colour (pen 1 alone for figures); pen 3 is
# only an in-between, in case.
#
# EVERY RAMP SHARES ONE PEN 4. The game clears the screen between frames in a way the tag
# tracker does not see, then draws each room with transparent blits, so the light floor keeps
# the tags of whatever was drawn there before (the title eye, the LOAD GAME text, a passing
# figure). A common pen 4 makes those stale tags invisible. Do not give a ramp its own pen 4.
# The sound dialog dims that floor to pen 2 and the death fade to pen 1, so the ramps of the
# front end that leave their tags there (eye, logo, clear) also share pens 1 and 2.

#
# Art layout, from the game's own tables (file offsets):
#   012000  room pieces, 6 bytes: flags, height, width, sheet y, sheet x, bank + 10
#   014001  room views: a count, then 7 bytes per piece (address, x, y, size, 41 = mirrored);
#           background pieces first, then foreground
#   00A000, 020000  body pieces, 5 bytes: height, width, sheet y, sheet x, bank + 10
#   00C000, 00E000, 010000, 01C000, 01E000, 02A000  animations and frames; a frame is legs,
#           torso, arms (a second torso after FE for the other zombie)
# No two characters share a body piece, so each piece has one ramp by character and part;
# a standing torso's top 15 % of the figure's height is the head.
# Banks: 0C-12 small (distant) body pieces; 13-14 story text, small logo, THE END; 15 YOU
# DIED; 15-1F, 30-48, 4C-4F room pieces; 20-21 HUD and inventory frames, Leon portrait;
# 22-23 item descriptions and icons; 24-26, 49-4B stills with captions; 50-53 title eye and
# intro stills; 50-6F body pieces, the alligator, blasts and the title logo (59).
cart 4F09457D 1C0000
name Resident Evil 2

ramp 1 leon-vest 10,10,16 36,76,170 92,132,204 154,172,198 214,208,190
ramp 2 jeans 10,10,16 58,84,140 100,130,178 158,170,184 214,208,190
ramp 3 leon-head 10,10,16 150,72,34 212,150,108 214,180,150 214,208,190
ramp L zombie-skin 10,10,16 112,126,90 156,166,124 184,190,156 214,208,190
ramp N zombie-shirt 10,10,16 96,122,152 140,160,178 178,184,184 214,208,190
ramp O trousers 10,10,16 74,68,46 118,110,78 168,160,136 214,208,190
ramp C flesh 10,10,16 142,40,42 190,92,80 210,140,124 214,208,190
ramp D dog 10,10,16 122,58,38 164,104,74 190,150,120 214,208,190
ramp E gator 10,10,16 56,92,44 116,142,76 160,174,130 214,208,190
ramp P concrete 10,10,16 56,76,70 112,136,122 162,176,158 214,208,190
ramp Q plaster 10,10,16 98,80,50 164,142,98 190,176,144 214,208,190
ramp A brick 10,10,16 122,52,34 176,100,70 200,152,124 214,208,190
ramp V stone 10,10,16 88,84,88 146,140,132 180,174,160 214,208,190
ramp U wood 10,10,16 108,62,28 168,114,64 194,164,128 214,208,190
ramp X tiles 10,10,16 112,92,66 178,160,126 196,184,158 214,208,190
ramp W asphalt 10,10,16 70,76,90 134,140,146 176,176,170 214,208,190
ramp 9 street 10,10,16 46,62,96 98,122,148 158,166,170 214,208,190
ramp Z night 10,10,16 34,46,96 82,108,168 148,160,180 214,208,190
ramp S steel 10,10,16 60,74,92 122,138,152 168,174,172 214,208,190
ramp T teal 10,10,16 28,82,82 84,136,128 148,180,168 214,208,190
ramp R red 10,10,16 146,26,22 200,74,56 212,142,122 214,208,190
ramp Y amber 10,10,16 158,96,16 222,172,60 220,192,126 214,208,190
ramp 4 text 4,4,6 112,112,118 170,170,176 212,212,212 214,208,190
ramp 5 hud 4,10,10 22,70,62 58,124,108 136,168,150 214,208,190
ramp 6 photo 6,6,10 42,50,68 96,106,118 156,158,154 214,208,190
ramp 7 blood 24,0,0 104,0,6 172,14,14 204,44,38 214,208,190
ramp 8 eye 6,3,3 96,12,12 150,106,62 200,150,62 214,208,190
ramp B logo 8,2,2 96,12,12 150,106,62 190,60,50 214,208,190
ramp M clear 4,4,6 96,12,12 150,106,62 212,212,212 214,208,190
ramp F badge 20,14,4 104,70,12 196,148,38 222,188,90 214,208,190
ramp G umbrella 30,4,4 140,14,16 200,36,30 230,120,100 214,208,190
ramp H virus 8,20,10 28,82,44 84,146,66 150,180,110 214,208,190
ramp I item 12,14,18 62,66,76 130,128,122 176,164,120 214,208,190
ramp J herb 8,26,8 30,96,34 72,152,58 130,190,90 214,208,190
ramp K blast 40,16,4 190,74,16 242,166,52 245,210,130 214,208,190

# Screen clear (black behind the title, story text and HUD).
fill M kernel 010000 160 200

# --- Base, for artwork no table lists ---
paint 1 cart 0C,0D,0E,0F,10,11,12 0 0 256 256 opaque
paint 1 cart 50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F 0 0 256 256 opaque
paint 1 cart 60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F 0 0 256 256 opaque
paint P cart 15,16,17,18,19,1A,1B,1C,1D,1E,1F 0 0 256 256 opaque
paint P cart 30,31,32,33,34,35,36,37,38,39,3A,3B,3C,3D,3E,3F 0 0 256 256 opaque
paint P cart 40,41,42,43,44,45,46,47,48,4C,4D,4E,4F 0 0 256 256 opaque

# --- Text, HUD, items, cutscene stills ---
paint 4 cart 13,14,22,23 0 0 256 256 opaque
paint 5 cart 20,21 0 0 256 256 opaque
paint 6 cart 24,25,26,49,4A,4B 0 0 256 256 opaque

# --- Room pieces: one line per entry of the game's piece table (012000-01322E), then lit
# windows, signs, wheels and other details inside a piece ---
paint W cart 33 0 120 72 220 opaque
paint R cart 31 108 226 128 248 opaque
paint R cart 32 223 224 234 249 opaque
paint W cart 34 232 20 252 120 opaque
paint 9 cart 33 146 0 216 100 opaque
paint 9 cart 33 76 100 146 200 opaque
paint U cart 35 194 154 244 200 opaque
paint 9 cart 32 0 238 85 254 opaque
paint 9 cart 36 0 118 27 152 opaque
paint V cart 35 170 0 194 144 opaque
paint W cart 36 106 22 118 222 opaque
paint T cart 33 216 0 254 88 opaque
paint 9 cart 33 76 0 146 100 opaque
paint W cart 34 212 20 232 220 opaque
paint S cart 31 134 62 247 78 opaque
paint U cart 36 28 22 106 54 opaque
paint U cart 36 28 54 106 78 opaque
paint U cart 31 84 226 107 248 opaque
paint U cart 32 223 157 253 183 opaque
paint A cart 32 0 0 135 66 opaque
paint P cart 31 134 42 249 62 opaque
paint 2 cart 34 128 20 192 112 opaque
paint U cart 30 114 234 154 246 opaque
paint V cart 31 134 244 208 256 opaque
paint A cart 32 135 0 223 100 opaque
paint P cart 30 0 200 114 246 opaque
paint W cart 36 0 152 26 208 opaque
paint V cart 31 134 124 244 144 opaque
paint V cart 31 0 100 130 126 opaque
paint T cart 35 194 200 242 242 opaque
paint R cart 32 88 168 134 238 opaque
paint S cart 30 160 58 250 196 opaque
paint S cart 34 128 112 192 184 opaque
paint S cart 35 194 0 256 38 opaque
paint S cart 31 0 226 84 250 opaque
paint S cart 35 0 104 89 155 opaque
paint U cart 34 68 100 128 170 opaque
paint U cart 36 28 78 62 122 opaque
paint T cart 33 0 220 72 252 opaque
paint V cart 32 0 166 88 220 opaque
paint S cart 31 222 144 242 244 opaque
paint S cart 31 108 126 128 226 opaque
paint W cart 34 192 20 212 220 opaque
paint A cart 32 0 66 88 166 opaque
paint A cart 35 0 50 89 104 opaque
paint A cart 36 136 18 226 36 opaque
paint A cart 31 0 126 108 226 opaque
paint U cart 32 88 66 134 168 opaque
paint T cart 32 135 156 211 254 opaque
paint 2 cart 33 146 100 216 144 opaque
paint 2 cart 35 98 0 170 52 opaque
paint 2 cart 35 98 144 150 205 opaque
paint 2 cart 35 98 74 150 144 opaque
paint 2 cart 32 223 92 255 138 opaque
paint 2 cart 32 223 46 255 92 opaque
paint S cart 30 0 0 160 200 opaque
paint 2 cart 35 0 207 72 247 opaque
paint 2 cart 35 0 155 72 207 opaque
paint 2 cart 35 194 94 244 154 opaque
paint 2 cart 34 68 170 122 240 opaque
paint 2 cart 32 223 0 255 46 opaque
paint 2 cart 36 0 208 26 254 opaque
paint 2 cart 33 216 144 252 190 opaque
paint Q cart 36 0 22 28 118 opaque
paint S cart 30 160 196 250 234 opaque
paint S cart 33 0 96 73 120 opaque
paint V cart 35 98 52 170 74 opaque
paint 9 cart 33 76 200 146 251 opaque
paint W cart 30 114 200 155 221 opaque
paint R cart 34 128 184 190 244 opaque
paint R cart 33 146 144 214 244 opaque
paint V cart 31 134 144 222 244 opaque
paint T cart 33 0 0 76 96 opaque
paint Y cart 30 51 246 69 256 opaque
paint A cart 30 160 0 256 58 opaque
paint W cart 35 89 50 97 178 opaque
paint Y cart 32 223 138 254 157 opaque
paint Y cart 32 223 207 251 224 opaque
paint V cart 35 0 0 98 50 opaque
paint V cart 30 0 246 51 254 opaque
paint S cart 35 98 205 150 247 opaque
paint T cart 32 135 100 219 156 opaque
paint W cart 32 211 156 219 230 opaque
paint S cart 36 0 0 136 22 opaque
paint S cart 30 160 234 250 252 opaque
paint S cart 32 223 183 251 207 opaque
paint V cart 32 0 220 86 238 opaque
paint S cart 34 68 0 128 100 opaque
paint Z cart 33 216 116 254 144 opaque
paint V cart 34 0 0 68 99 opaque
paint U cart 34 0 235 58 251 opaque
paint U cart 30 114 221 154 234 opaque
paint U cart 34 128 0 252 20 opaque
paint U cart 36 136 0 236 18 opaque
paint S cart 32 88 238 124 252 opaque
paint U cart 34 0 99 66 147 opaque
paint U cart 31 134 0 252 42 opaque
paint U cart 34 0 191 66 235 opaque
paint U cart 35 194 38 248 94 opaque
paint U cart 33 216 190 250 250 opaque
paint U cart 34 0 147 66 191 opaque
paint Y cart 34 232 120 249 160 opaque
paint A cart 31 134 78 246 124 opaque
paint A cart 31 0 0 134 100 opaque
paint Z cart 33 216 88 254 116 opaque
paint U cart 33 216 205 250 256 opaque
paint V cart 3E 226 220 254 248 opaque
paint T cart 39 0 0 88 100 opaque
paint T cart 3B 92 184 204 230 opaque
paint X cart 3A 173 124 245 224 opaque
paint S cart 3B 0 188 90 198 opaque
paint P cart 38 0 244 106 256 opaque
paint S cart 3C 0 232 96 246 opaque
paint P cart 3E 226 108 256 164 opaque
paint P cart 38 0 0 108 100 opaque
paint P cart 3C 100 58 210 74 opaque
paint P cart 40 0 82 88 98 opaque
paint P cart 3B 92 138 204 184 opaque
paint T cart 3E 172 168 222 214 opaque
paint P cart 37 134 152 222 252 opaque
paint P cart 3D 222 0 256 54 opaque
paint P cart 37 0 0 134 100 opaque
paint T cart 3A 173 24 245 124 opaque
paint S cart 40 7 112 19 196 opaque
paint P cart 3F 174 0 186 200 opaque
paint S cart 40 29 212 45 254 opaque
paint S cart 40 53 206 69 222 opaque
paint S cart 40 29 162 45 212 opaque
paint P cart 40 88 0 202 20 opaque
paint S cart 3F 228 60 250 88 opaque
paint P cart 3A 43 208 131 252 opaque
paint P cart 3F 202 22 216 120 opaque
paint T cart 3C 0 106 98 160 opaque
paint P cart 40 0 36 88 62 opaque
paint S cart 40 53 162 69 188 opaque
paint T cart 37 222 214 256 234 opaque
paint S cart 3F 202 120 216 176 opaque
paint T cart 3D 126 146 220 178 opaque
paint S cart 3F 228 140 250 160 opaque
paint Q cart 3C 154 156 210 232 opaque
paint U cart 3E 172 82 224 142 opaque
paint V cart 3D 126 106 222 146 opaque
paint T cart 3E 0 44 68 114 opaque
paint U cart 39 88 96 214 128 opaque
paint V cart 3A 0 200 42 236 opaque
paint S cart 3A 43 0 131 96 opaque
paint S cart 38 170 106 250 118 opaque
paint R cart 3F 228 218 246 246 opaque
paint U cart 3F 87 0 174 39 opaque
paint U cart 3C 100 0 210 58 opaque
paint U cart 3C 100 20 210 78 opaque
paint U cart 3A 173 234 242 253 opaque
paint S cart 3F 202 176 216 206 opaque
paint T cart 3D 126 54 222 106 opaque
paint S cart 3F 115 61 135 161 opaque
paint S cart 3F 202 206 214 234 opaque
paint T cart 3D 0 234 58 256 opaque
paint U cart 38 108 44 250 92 opaque
paint U cart 38 170 118 250 128 opaque
paint T cart 3E 112 128 170 148 opaque
paint U cart 3F 87 209 113 253 opaque
paint S cart 3E 0 176 66 212 opaque
paint Y cart 3F 228 176 248 218 opaque
paint U cart 3C 0 174 96 232 opaque
paint T cart 3E 112 236 167 256 opaque
paint S cart 40 29 112 45 162 opaque
paint S cart 3E 0 114 68 140 opaque
paint U cart 3F 22 157 60 220 opaque
paint S cart 3F 186 22 202 142 opaque
paint T cart 3E 0 212 66 240 opaque
paint V cart 3B 0 104 90 144 opaque
paint S cart 3A 245 186 253 212 opaque
paint T cart 3E 68 180 108 226 opaque
paint T cart 3D 0 0 62 100 opaque
paint T cart 3D 222 54 256 98 opaque
paint S cart 3E 0 140 66 176 opaque
paint T cart 3F 186 142 202 242 opaque
paint T cart 3F 135 226 161 246 opaque
paint P cart 3B 0 144 90 172 opaque
paint U cart 38 0 100 108 144 opaque
paint S cart 3B 92 70 204 138 opaque
paint P cart 3C 210 62 254 134 opaque
paint S cart 3D 62 0 126 87 opaque
paint P cart 37 222 0 256 88 opaque
paint U cart 3F 135 61 173 113 opaque
paint Y cart 3F 228 116 250 140 opaque
paint J cart 3E 0 240 24 256 opaque
paint U cart 3B 0 198 88 254 opaque
paint S cart 3B 204 90 252 110 opaque
paint V cart 40 53 140 71 162 opaque
paint V cart 3C 210 48 256 62 opaque
paint U cart 3D 0 172 62 196 opaque
paint S cart 3A 245 24 255 178 opaque
paint U cart 3B 204 110 251 178 opaque
paint Q cart 39 0 100 88 200 opaque
paint V cart 3F 216 22 228 136 opaque
paint U cart 38 170 234 244 252 opaque
paint U cart 3D 126 0 222 54 opaque
paint Q cart 3D 62 131 126 165 opaque
paint V cart 3F 78 81 86 249 opaque
paint V cart 3B 0 86 92 104 opaque
paint Q cart 3D 126 178 220 202 opaque
paint Q cart 3B 204 70 252 90 opaque
paint U cart 3E 112 0 172 76 opaque
paint V cart 3D 62 87 126 131 opaque
paint T cart 3F 228 88 250 116 opaque
paint R cart 3F 174 200 186 230 opaque
paint Q cart 3C 100 242 146 256 opaque
paint V cart 3F 22 56 87 81 opaque
paint V cart 3F 22 0 87 56 opaque
paint V cart 3C 0 0 100 72 opaque
paint V cart 40 45 112 53 212 opaque
paint U cart 39 220 82 256 144 opaque
paint 2 cart 3C 210 134 254 200 opaque
paint U cart 3F 22 131 78 157 opaque
paint S cart 3A 245 212 253 224 opaque
paint U cart 3E 172 214 198 254 opaque
paint V cart 3E 112 76 170 104 opaque
paint Y cart 3F 228 160 250 176 opaque
paint U cart 3E 68 98 112 118 opaque
paint V cart 3E 0 0 112 44 opaque
paint V cart 3B 0 0 92 86 opaque
paint Y cart 3D 62 243 94 255 opaque
paint V cart 3E 226 208 256 220 opaque
paint V cart 3C 100 190 154 242 opaque
paint Y cart 3C 0 246 20 256 opaque
paint Y cart 40 7 98 81 112 opaque
paint V cart 3F 135 157 161 226 opaque
paint 2 cart 3F 115 235 133 255 opaque
paint S cart 39 220 168 256 184 opaque
paint Q cart 3D 222 98 255 224 opaque
paint V cart 3B 92 0 252 34 opaque
paint Q cart 3A 43 152 131 208 opaque
paint T cart 39 88 66 216 96 opaque
paint Q cart 38 108 0 251 44 opaque
paint Q cart 37 0 100 88 200 opaque
paint Q cart 37 88 100 134 200 opaque
paint Q cart 3A 43 96 131 152 opaque
paint U cart 3D 62 211 120 243 opaque
paint U cart 37 0 200 112 252 opaque
paint U cart 37 222 234 254 252 opaque
paint Y cart 3E 68 226 106 248 opaque
paint Y cart 3E 68 44 112 98 opaque
paint S cart 3A 245 224 253 234 opaque
paint V cart 3F 60 211 78 251 opaque
paint U cart 3F 87 181 115 209 opaque
paint Q cart 3F 161 157 173 253 opaque
paint S cart 3A 131 199 173 230 opaque
paint U cart 39 220 0 256 82 opaque
paint Q cart 40 19 112 29 198 opaque
paint Y cart 3B 204 202 250 256 opaque
paint Y cart 3A 131 230 171 254 opaque
paint U cart 3C 100 74 154 190 opaque
paint U cart 38 108 92 170 256 opaque
paint U cart 3F 22 220 48 252 opaque
paint U cart 3D 0 136 62 172 opaque
paint R cart 3C 210 0 256 48 opaque
paint Q cart 3E 112 104 170 128 opaque
paint U cart 3D 0 100 62 136 opaque
paint V cart 3F 216 136 228 236 opaque
paint U cart 38 170 92 250 106 opaque
paint U cart 39 88 160 212 202 opaque
paint U cart 3B 92 34 252 60 opaque
paint U cart 3B 92 60 252 70 opaque
paint Q cart 39 88 202 202 250 opaque
paint U cart 37 134 0 222 152 opaque
paint U cart 37 134 50 222 152 opaque
paint U cart 3F 87 39 173 61 opaque
paint S cart 3F 186 242 202 254 opaque
paint V cart 3B 0 172 90 188 opaque
paint S cart 3A 0 236 38 250 opaque
paint U cart 3D 62 165 126 181 opaque
paint S cart 3A 245 234 251 254 opaque
paint V cart 3E 226 188 256 208 opaque
paint S cart 40 53 112 71 140 opaque
paint U cart 3D 222 224 252 256 opaque
paint T cart 3A 173 0 255 24 opaque
paint T cart 3E 112 148 170 166 opaque
paint U cart 3E 112 166 168 236 opaque
paint 2 cart 3C 210 200 254 256 opaque
paint V cart 39 88 0 220 66 opaque
paint Q cart 37 222 88 256 214 opaque
paint Q cart 3D 126 202 214 254 opaque
paint Q cart 40 0 98 7 250 opaque
paint Q cart 3F 0 0 22 196 opaque
paint V cart 39 88 128 214 160 opaque
paint V cart 3B 92 230 204 252 opaque
paint S cart 40 53 188 69 206 opaque
paint V cart 3E 226 0 256 108 opaque
paint V cart 39 0 200 88 256 opaque
paint U cart 38 0 144 106 244 opaque
paint U cart 38 170 134 248 198 opaque
paint V cart 3F 22 81 78 131 opaque
paint Q cart 38 170 198 246 234 opaque
paint Q cart 3D 62 181 122 211 opaque
paint Q cart 3B 204 178 251 202 opaque
paint Q cart 3D 94 243 110 255 opaque
paint V cart 3F 115 215 135 235 opaque
paint Q cart 39 202 234 212 252 opaque
paint S cart 38 170 128 250 134 opaque
paint U cart 3F 87 137 115 181 opaque
paint U cart 3C 154 232 210 250 opaque
paint Q cart 40 0 0 88 36 opaque
paint Q cart 39 220 184 254 254 opaque
paint Q cart 3F 135 113 173 157 opaque
paint Q cart 39 202 202 212 234 opaque
paint X cart 3A 173 224 243 234 opaque
paint R cart 3F 87 61 115 137 opaque
paint R cart 3F 115 161 135 215 opaque
paint Z cart 3C 0 72 100 106 opaque
paint Z cart 3F 186 0 252 22 opaque
paint Q cart 3C 0 160 98 174 opaque
paint U cart 3E 68 118 110 180 opaque
paint V cart 3E 172 142 224 168 opaque
paint V cart 3F 174 230 186 244 opaque
paint S cart 39 88 250 100 256 opaque
paint Q cart 40 0 62 88 82 opaque
paint Q cart 39 220 144 256 168 opaque
paint Y cart 3D 0 196 60 234 opaque
paint U cart 37 112 200 134 256 opaque
paint V cart 3F 60 157 78 211 opaque
paint U cart 3F 0 196 22 248 opaque
paint V cart 3E 226 164 256 188 opaque
paint U cart 3E 172 0 226 82 opaque
paint U cart 3C 154 74 210 156 opaque
paint S cart 3E 24 240 54 252 opaque
paint V cart 3F 48 220 60 250 opaque
paint V cart 3F 228 22 250 60 opaque
paint V cart 3A 245 178 255 186 opaque
paint Y cart 3E 198 214 222 254 opaque
paint V cart 3E 54 240 66 256 opaque
paint Y cart 3C 20 246 38 256 opaque
paint P cart 3A 131 0 173 199 opaque
paint P cart 3A 0 0 43 200 opaque
paint P cart 37 0 12 134 112 opaque
paint U cart 3F 22 178 60 241 opaque
paint U cart 3F 22 186 60 249 opaque
paint P cart 3A 18 0 43 200 opaque
paint S cart 44 110 102 158 202 opaque
paint S cart 47 198 0 246 34 opaque
paint Z cart 44 158 46 248 90 opaque
paint Z cart 47 86 36 152 68 opaque
paint Z cart 44 56 122 108 160 opaque
paint S cart 42 226 176 244 230 opaque
paint S cart 44 110 0 158 102 opaque
paint S cart 47 86 124 150 158 opaque
paint S cart 42 0 168 74 236 opaque
paint S cart 45 40 122 114 154 opaque
paint S cart 45 114 132 158 166 opaque
paint S cart 42 226 230 244 248 opaque
paint S cart 44 56 228 108 256 opaque
paint S cart 46 50 0 150 40 opaque
paint S cart 47 24 223 58 245 opaque
paint S cart 46 184 226 214 250 opaque
paint S cart 42 74 68 136 166 opaque
paint S cart 45 40 242 102 256 opaque
paint T cart 41 132 100 220 160 opaque
paint T cart 41 0 100 124 198 opaque
paint S cart 41 220 196 254 256 opaque
paint S cart 46 106 200 144 224 opaque
paint S cart 41 220 0 256 102 opaque
paint T cart 42 136 130 244 176 opaque
paint S cart 46 0 216 50 246 opaque
paint S cart 47 152 0 166 164 opaque
paint S cart 47 62 136 86 156 opaque
paint S cart 46 230 114 246 244 opaque
paint P cart 41 132 216 220 246 opaque
paint S cart 45 234 0 256 60 opaque
paint S cart 46 230 54 250 114 opaque
paint S cart 41 0 250 72 256 opaque
paint S cart 42 136 0 252 30 opaque
paint S cart 44 158 144 244 180 opaque
paint S cart 45 158 198 228 234 opaque
paint S cart 43 0 200 72 236 opaque
paint S cart 45 0 218 38 252 opaque
paint T cart 43 72 0 140 100 opaque
paint T cart 47 0 0 62 51 opaque
paint S cart 46 50 142 106 156 opaque
paint T cart 46 106 106 148 124 opaque
paint T cart 47 166 154 196 168 opaque
paint S cart 45 234 60 256 116 opaque
paint T cart 44 56 98 110 122 opaque
paint S cart 43 232 0 256 102 opaque
paint S cart 41 124 200 132 256 opaque
paint S cart 45 40 154 112 212 opaque
paint S cart 41 110 232 124 254 opaque
paint S cart 45 114 0 158 100 opaque
paint S cart 44 158 206 240 220 opaque
paint S cart 41 124 100 132 200 opaque
paint R cart 47 86 98 152 124 opaque
paint S cart 47 0 85 58 127 opaque
paint S cart 45 114 166 158 188 opaque
paint S cart 47 86 206 132 246 opaque
paint S cart 45 234 234 250 256 opaque
paint T cart 41 220 102 254 196 opaque
paint S cart 46 50 40 106 106 opaque
paint S cart 46 214 218 228 244 opaque
paint A cart 42 136 30 248 76 opaque
paint A cart 41 0 0 132 100 opaque
paint T cart 47 166 168 194 224 opaque
paint S cart 44 158 238 234 256 opaque
paint S cart 46 78 228 102 253 opaque
paint Z cart 46 0 84 50 168 opaque
paint S cart 45 234 116 254 216 opaque
paint Y cart 43 140 184 230 244 opaque
paint A cart 44 0 178 56 250 opaque
paint A cart 46 50 106 106 142 opaque
paint S cart 41 162 246 188 256 opaque
paint S cart 46 106 168 144 200 opaque
paint Z cart 46 0 0 50 84 opaque
paint S cart 46 106 124 144 168 opaque
paint S cart 46 106 224 144 244 opaque
paint A cart 45 40 0 114 62 opaque
paint A cart 44 158 0 252 36 opaque
paint Y cart 43 140 0 232 72 opaque
paint Y cart 43 140 142 232 184 opaque
paint S cart 47 62 100 86 136 opaque
paint S cart 46 150 136 214 192 opaque
paint T cart 41 0 198 110 250 opaque
paint S cart 45 158 56 234 112 opaque
paint S cart 44 56 0 110 98 opaque
paint T cart 44 0 100 56 178 opaque
paint S cart 45 158 0 234 56 opaque
paint S cart 47 24 177 58 223 opaque
paint T cart 42 74 166 136 248 opaque
paint T cart 44 158 90 244 144 opaque
paint T cart 42 136 176 226 256 opaque
paint Y cart 44 0 0 56 100 opaque
paint Y cart 47 166 64 198 110 opaque
paint S cart 44 158 220 239 238 opaque
paint S cart 47 132 158 146 174 opaque
paint S cart 46 150 192 214 226 opaque
paint S cart 43 0 236 70 252 opaque
paint Y cart 47 132 190 140 244 opaque
paint S cart 41 110 198 124 232 opaque
paint Y cart 45 234 216 254 234 opaque
paint T cart 47 0 51 60 85 opaque
paint P cart 47 74 156 86 256 opaque
paint P cart 47 62 156 74 256 opaque
paint S cart 46 78 156 106 228 opaque
paint S cart 46 50 156 78 256 opaque
paint S cart 47 198 48 224 82 opaque
paint P cart 45 0 118 38 218 opaque
paint S cart 41 132 246 162 256 opaque
paint S cart 43 140 244 182 256 opaque
paint T cart 46 106 88 148 106 opaque
paint S cart 47 62 0 86 100 opaque
paint T cart 47 86 68 152 98 opaque
paint P cart 47 0 127 24 227 opaque
paint P cart 47 0 131 24 231 opaque
paint S cart 45 114 188 156 244 opaque
paint S cart 47 166 0 198 64 opaque
paint T cart 46 150 226 184 248 opaque
paint S cart 45 158 234 224 253 opaque
paint T cart 47 86 0 152 36 opaque
paint P cart 41 132 0 220 100 opaque
paint P cart 42 0 0 136 68 opaque
paint P cart 46 150 0 252 32 opaque
paint P cart 42 136 76 248 120 opaque
paint S cart 44 158 180 240 206 opaque
paint S cart 43 0 100 72 200 opaque
paint S cart 47 132 174 146 190 opaque
paint T cart 46 150 100 230 136 opaque
paint S cart 47 24 127 58 177 opaque
paint S cart 42 0 236 74 254 opaque
paint S cart 46 150 32 252 54 opaque
paint S cart 45 40 212 112 242 opaque
paint S cart 45 228 138 234 208 opaque
paint S cart 45 158 138 228 198 opaque
paint S cart 47 0 227 24 251 opaque
paint S cart 43 140 72 232 142 opaque
paint S cart 43 232 102 256 202 opaque
paint S cart 43 0 0 72 100 opaque
paint S cart 44 110 202 158 246 opaque
paint S cart 45 114 100 158 132 opaque
paint S cart 44 158 36 252 46 opaque
paint S cart 42 136 120 248 130 opaque
paint S cart 45 158 112 234 138 opaque
paint S cart 44 56 194 108 228 opaque
paint S cart 45 0 0 40 118 opaque
paint T cart 45 40 62 114 122 opaque
paint T cart 45 40 76 114 136 opaque
paint S cart 43 72 174 138 214 opaque
paint T cart 43 72 100 140 134 opaque
paint S cart 44 56 160 108 194 opaque
paint S cart 43 72 134 138 174 opaque
paint T cart 43 72 214 138 250 opaque
paint S cart 46 214 136 230 218 opaque
paint S cart 41 132 160 220 216 opaque
paint S cart 42 244 130 248 234 opaque
paint S cart 46 106 40 148 88 opaque
paint S cart 46 0 168 50 216 opaque
paint S cart 42 0 68 74 168 opaque
paint S cart 47 198 34 244 48 opaque
paint S cart 46 150 54 230 100 opaque
paint S cart 47 86 158 132 206 opaque
paint S cart 47 166 110 196 154 opaque
paint S cart 43 232 202 256 246 opaque
paint S cart 41 220 42 256 144 opaque
paint S cart 47 152 39 166 203 opaque
paint S cart 47 152 15 166 179 opaque
paint S cart 42 148 0 256 30 opaque
paint S cart 43 232 44 256 146 opaque
paint T cart 43 72 50 140 150 opaque
paint S cart 45 171 0 247 56 opaque
paint 2 cart 1D 0 172 48 230 opaque
paint P cart 1A 162 0 230 102 opaque
paint P cart 1C 198 146 220 196 opaque
paint Y cart 4A 220 72 256 104 opaque
paint P cart 1F 98 26 144 74 opaque
paint S cart 1E 22 224 64 256 opaque
paint S cart 1E 144 116 194 152 opaque
paint A cart 4A 110 200 202 256 opaque
paint P cart 1C 198 96 220 146 opaque
paint S cart 4D 0 238 160 256 opaque
paint S cart 1E 102 82 144 112 opaque
paint V cart 1A 230 208 254 222 opaque
paint P cart 1C 56 0 110 100 opaque
paint P cart 1D 180 146 188 200 opaque
paint P cart 1F 98 120 128 166 opaque
paint V cart 4A 220 154 254 256 opaque
paint P cart 1A 230 0 256 48 opaque
paint S cart 1E 210 116 230 172 opaque
paint P cart 18 88 189 108 245 opaque
paint Q cart 4D 160 126 252 210 opaque
paint Q cart 48 160 83 256 149 opaque
paint F cart 4B 215 206 255 246 opaque
paint V cart 1C 0 156 56 188 opaque
paint T cart 19 212 40 256 78 opaque
paint Q cart 19 122 90 212 174 opaque
paint Z cart 1D 116 94 194 116 opaque
paint U cart 15 193 204 253 242 opaque
paint Q cart 19 0 171 90 255 opaque
paint Q cart 4C 160 122 254 206 opaque
paint P cart 1A 162 220 230 246 opaque
paint P cart 16 0 192 112 248 opaque
paint P cart 1C 110 238 174 254 opaque
paint P cart 1D 116 116 193 146 opaque
paint P cart 1D 0 0 48 102 opaque
paint P cart 1B 228 0 256 66 opaque
paint Z cart 1F 0 0 98 34 opaque
paint Z cart 1D 48 234 112 256 opaque
paint Z cart 1F 186 30 240 58 opaque
paint Q cart 4D 160 0 254 82 opaque
paint C cart 1A 0 94 80 170 opaque
paint J cart 1D 116 56 194 94 opaque
paint S cart 4F 120 100 150 168 opaque
paint S cart 1E 144 68 194 116 opaque
paint P cart 1C 110 0 222 46 opaque
paint V cart 19 122 174 212 216 opaque
paint U cart 15 193 62 253 162 opaque
paint P cart 1D 194 32 254 52 opaque
paint P cart 1D 194 0 254 32 opaque
paint V cart 17 160 100 248 200 opaque
paint F cart 19 122 0 212 90 opaque
paint U cart 18 217 79 243 165 opaque
paint V cart 4B 110 150 214 250 opaque
paint V cart 1A 0 170 80 216 opaque
paint P cart 1C 198 196 220 244 opaque
paint P cart 1C 222 0 256 42 opaque
paint P cart 1F 98 166 128 204 opaque
paint P cart 1B 152 76 228 92 opaque
paint S cart 18 0 0 110 100 opaque
paint S cart 17 160 0 248 100 opaque
paint S cart 4E 0 114 130 140 opaque
paint S cart 4E 132 175 254 255 opaque
paint P cart 1B 138 132 150 232 opaque
paint P cart 1A 80 169 160 207 opaque
paint P cart 1C 110 46 222 76 opaque
paint T cart 4F 120 168 150 233 opaque
paint S cart 1E 64 190 102 220 opaque
paint T cart 1B 66 238 126 256 opaque
paint T cart 1D 194 52 252 82 opaque
paint S cart 4C 0 200 160 240 opaque
paint R cart 1E 64 100 102 190 opaque
paint P cart 18 110 168 200 252 opaque
paint P cart 1B 66 174 138 238 opaque
paint T cart 1C 0 218 56 248 opaque
paint P cart 4E 0 150 126 194 opaque
paint P cart 1F 98 204 128 238 opaque
paint T cart 1F 0 156 65 185 opaque
paint S cart 4B 215 100 255 160 opaque
paint R cart 1E 194 182 200 248 opaque
paint T cart 1C 56 100 110 168 opaque
paint P cart 4C 160 206 254 238 opaque
paint P cart 19 212 0 256 40 opaque
paint T cart 1A 80 207 160 243 opaque
paint S cart 1E 144 152 192 210 opaque
paint S cart 4B 136 250 148 256 opaque
paint S cart 4B 225 246 237 256 opaque
paint R cart 1E 22 94 64 182 opaque
paint R cart 1A 230 154 254 186 opaque
paint R cart 17 248 178 256 244 opaque
paint T cart 4F 150 199 250 238 opaque
paint V cart 49 94 244 110 254 opaque
paint R cart 1C 222 42 255 96 opaque
paint P cart 19 212 78 256 106 opaque
paint P cart 1A 230 48 256 90 opaque
paint T cart 15 193 44 255 62 opaque
paint Y cart 1A 230 118 254 154 opaque
paint S cart 1E 64 220 94 256 opaque
paint J cart 1A 230 90 256 118 opaque
paint C cart 19 90 171 120 225 opaque
paint V cart 4A 220 132 256 154 opaque
paint S cart 1E 210 82 232 116 opaque
paint J cart 1E 144 0 194 68 opaque
paint R cart 1E 194 0 232 82 opaque
paint R cart 1E 102 0 144 82 opaque
paint S cart 48 160 205 256 211 opaque
paint T cart 1D 48 190 114 234 opaque
paint T cart 1D 194 82 248 134 opaque
paint T cart 4A 220 0 256 40 opaque
paint S cart 1E 232 0 248 100 opaque
paint S cart 4B 215 160 255 206 opaque
paint P cart 1B 0 100 66 200 opaque
paint P cart 1A 80 147 162 169 opaque
paint S cart 1E 0 223 22 245 opaque
paint S cart 4D 160 82 254 106 opaque
paint P cart 1A 0 216 80 254 opaque
paint P cart 1A 80 125 162 147 opaque
paint V cart 4A 220 104 256 132 opaque
paint P cart 1F 0 185 64 219 opaque
paint P cart 16 116 66 252 94 opaque
paint P cart 1C 110 76 222 96 opaque
paint P cart 1B 66 74 152 88 opaque
paint P cart 17 0 213 160 243 opaque
paint P cart 1D 116 146 180 208 opaque
paint T cart 48 160 149 256 205 opaque
paint P cart 1B 138 88 152 132 opaque
paint P cart 1B 152 166 224 212 opaque
paint T cart 1D 116 208 180 252 opaque
paint C cart 4C 160 0 254 122 opaque
paint C cart 1C 110 196 198 238 opaque
paint P cart 1D 194 232 246 248 opaque
paint P cart 19 90 225 120 255 opaque
paint S cart 1E 194 82 210 182 opaque
paint P cart 1B 228 84 244 184 opaque
paint T cart 1D 48 86 114 146 opaque
paint P cart 17 248 0 256 178 opaque
paint P cart 1B 244 84 252 208 opaque
paint S cart 48 0 200 160 256 opaque
paint S cart 4D 0 200 160 238 opaque
paint V cart 49 233 60 251 160 opaque
paint P cart 1D 48 0 116 66 opaque
paint Q cart 4D 0 100 160 200 opaque
paint Q cart 49 110 0 252 60 opaque
paint Y cart 4A 0 240 100 254 opaque
paint P cart 15 0 205 82 245 opaque
paint Y cart 1A 230 186 254 208 opaque
paint S cart 4B 0 200 88 254 opaque
paint Q cart 4F 0 0 150 100 opaque
paint P cart 16 0 184 114 192 opaque
paint P cart 16 0 248 112 256 opaque
paint V cart 49 233 226 251 242 opaque
paint P cart 1D 0 102 48 172 opaque
paint P cart 15 0 171 84 191 opaque
paint P cart 1F 0 122 66 156 opaque
paint P cart 1C 0 0 56 100 opaque
paint Y cart 18 217 165 243 217 opaque
paint P cart 1B 0 0 66 100 opaque
paint S cart 1E 102 112 142 150 opaque
paint S cart 48 160 0 256 83 opaque
paint P cart 1C 222 160 254 218 opaque
paint Q cart 19 0 125 120 171 opaque
paint S cart 4E 0 194 126 220 opaque
paint S cart 4F 238 238 250 252 opaque
paint U cart 15 193 162 253 204 opaque
paint P cart 1F 98 74 128 120 opaque
paint P cart 17 160 200 248 252 opaque
paint S cart 1E 102 214 142 234 opaque
paint P cart 1F 0 86 66 122 opaque
paint S cart 4D 160 210 252 226 opaque
paint P cart 4F 150 238 238 254 opaque
paint P cart 1C 110 154 198 196 opaque
paint P cart 15 84 211 172 255 opaque
paint S cart 4D 160 226 250 236 opaque
paint P cart 15 0 151 84 171 opaque
paint P cart 1B 228 66 256 84 opaque
paint P cart 1D 116 0 194 56 opaque
paint P cart 1A 0 0 80 94 opaque
paint P cart 1D 194 134 248 184 opaque
paint P cart 18 200 222 212 248 opaque
paint P cart 1B 152 92 226 166 opaque
paint E cart 48 0 0 160 200 opaque
paint P cart 15 237 242 249 254 opaque
paint P cart 19 212 106 254 206 opaque
paint P cart 1F 0 34 80 66 opaque
paint S cart 4B 88 200 110 250 opaque
paint P cart 1F 0 66 80 86 opaque
paint S cart 4D 160 106 254 126 opaque
paint P cart 1B 234 184 242 230 opaque
paint P cart 1B 228 184 234 250 opaque
paint V cart 49 0 244 94 256 opaque
paint S cart 4C 160 238 254 254 opaque
paint P cart 1A 80 91 162 125 opaque
paint P cart 18 217 217 243 253 opaque
paint P cart 1C 222 96 254 160 opaque
paint P cart 15 193 242 237 254 opaque
paint P cart 1D 48 146 114 190 opaque
paint P cart 1C 222 218 254 251 opaque
paint S cart 4F 150 180 251 199 opaque
paint S cart 48 160 252 168 255 opaque
paint P cart 18 243 200 254 218 opaque
paint V cart 4A 0 200 106 224 opaque
paint P cart 19 212 206 254 250 opaque
paint V cart 49 0 200 110 244 opaque
paint P cart 1A 230 222 253 236 opaque
paint S cart 1E 102 186 142 214 opaque
paint P cart 1B 0 200 66 244 opaque
paint P cart 18 200 168 216 222 opaque
paint P cart 1C 56 232 108 250 opaque
paint V cart 49 233 160 251 226 opaque
paint P cart 1C 110 96 198 154 opaque
paint P cart 1C 0 100 56 156 opaque
paint S cart 4B 237 246 245 254 opaque
paint V cart 4A 0 224 102 240 opaque
paint P cart 18 0 189 88 247 opaque
paint P cart 1F 98 0 186 26 opaque
paint J cart 1D 194 184 248 232 opaque
paint P cart 1C 56 168 110 232 opaque
paint P cart 4F 0 215 118 251 opaque
paint P cart 15 172 211 192 231 opaque
paint A cart 16 0 0 116 100 opaque
paint S cart 1E 102 150 142 186 opaque
paint P cart 15 193 0 255 44 opaque
paint P cart 15 172 231 184 251 opaque
paint S cart 1E 144 210 190 252 opaque
paint P cart 19 122 231 208 245 opaque
paint S cart 1E 232 100 238 190 opaque
paint S cart 4C 0 240 118 256 opaque
paint V cart 49 252 19 256 33 opaque
paint S cart 4B 88 250 100 256 opaque
paint S cart 1E 22 0 64 94 opaque
paint P cart 1D 0 230 42 250 opaque
paint P cart 1A 162 192 230 220 opaque
paint S cart 4C 118 240 158 252 opaque
paint P cart 1D 48 66 116 86 opaque
paint P cart 1B 152 212 224 248 opaque
paint V cart 4A 220 40 256 72 opaque
paint V cart 49 233 242 251 256 opaque
paint S cart 1E 22 182 64 224 opaque
paint P cart 1B 152 0 228 76 opaque
paint P cart 1C 0 188 56 218 opaque
paint P cart 17 0 243 38 255 opaque
paint P cart 15 0 191 84 205 opaque
paint P cart 1F 186 0 240 30 opaque
paint S cart 4E 0 220 120 256 opaque
paint S cart 4E 0 140 130 150 opaque
paint S cart 4F 120 233 150 247 opaque
paint S cart 1E 0 0 22 180 opaque
paint P cart 1A 162 102 230 192 opaque
paint S cart 1E 64 0 102 100 opaque
paint P cart 1F 0 219 64 247 opaque
paint S cart 4B 110 250 136 256 opaque
paint P cart 18 243 0 255 200 opaque
paint S cart 4B 215 0 255 100 opaque
paint T cart 48 160 211 254 252 opaque
paint S cart 4B 100 250 108 255 opaque
paint V cart 4A 202 200 220 246 opaque
paint S cart 4D 160 236 249 252 opaque
paint S cart 1E 0 180 22 223 opaque
paint P cart 19 122 216 211 231 opaque
paint V cart 49 252 0 256 19 opaque
paint V cart 49 252 33 255 48 opaque
paint S cart 4B 215 246 225 256 opaque
paint V cart 4A 214 246 220 252 opaque
paint V cart 4A 202 246 214 256 opaque
paint S cart 4C 0 221 160 256 opaque
paint P cart 1F 112 204 142 238 opaque
paint P cart 1F 117 204 147 238 opaque
paint P cart 4C 189 206 256 238 opaque
paint S cart 1E 144 152 192 210 opaque
paint P cart 1B 0 112 66 212 opaque
paint P cart 1B 0 150 66 250 opaque
paint R cart 17 248 193 256 256 opaque
paint S cart 4D 47 200 207 238 opaque
paint V cart 24 110 200 172 214 opaque
paint Y cart 33 76 138 96 172 opaque
paint R cart 33 100 128 117 197 opaque
paint Y cart 33 117 139 143 174 opaque
paint U cart 33 117 175 146 190 opaque
paint R cart 33 78 18 96 83 opaque
paint Y cart 33 101 25 127 90 opaque
paint T cart 33 172 8 186 79 opaque
paint S cart 33 189 9 216 64 opaque
paint S cart 32 183 210 211 238 opaque
paint S cart 33 193 164 214 207 opaque
paint Z cart 33 172 172 185 203 opaque
paint Z cart 31 170 146 197 155 opaque
paint Z cart 31 170 168 197 177 opaque
paint Z cart 31 170 190 197 200 opaque
paint Z cart 31 170 214 197 224 opaque
paint Z cart 31 170 238 197 244 opaque
paint Z cart 30 32 0 85 17 opaque
paint Z cart 30 30 28 82 53 opaque
paint Z cart 30 37 57 75 70 opaque
paint Z cart 30 43 98 72 151 opaque
paint Z cart 30 36 174 77 185 opaque
paint Z cart 30 30 192 85 200 opaque

# --- Figures: one line per body piece (tables 00A000 and 020000), heads over their torsos ---
paint C cart 50 0 0 132 172
paint D cart 50 0 172 116 234
paint D cart 50 132 200 232 252
paint 1 cart 50 0 234 70 256
paint 3 cart 50 0 234 11 256
paint 2 cart 50 35 234 70 256
paint E cart 50 116 172 132 242
paint S cart 50 242 0 256 70
paint E cart 50 242 70 256 140
paint E cart 50 242 140 256 210
paint O cart 50 70 234 116 254
paint L cart 50 242 210 256 256
paint O cart 50 232 200 242 254
paint N cart 50 116 242 132 256
paint E cart 51 220 0 256 192
paint C cart 51 0 200 80 252
paint D cart 51 110 200 184 256
paint E cart 51 220 192 256 250
paint E cart 51 184 200 220 256
paint 1 cart 51 80 200 110 256
paint L cart 51 220 250 246 256
paint L cart 51 246 250 256 256
paint E cart 52 220 0 256 192
paint D cart 52 0 200 80 250
paint D cart 52 110 200 184 254
paint E cart 52 184 200 220 256
paint C cart 52 220 192 256 246
paint O cart 52 80 200 110 256
paint 1 cart 52 220 246 254 256
paint L cart 52 0 250 26 256
paint L cart 52 26 250 52 256
paint L cart 52 52 250 78 256
paint E cart 53 110 0 202 192
paint D cart 53 110 192 202 250
paint C cart 53 202 0 256 94
paint C cart 53 202 94 256 186
paint C cart 53 0 200 88 242
paint C cart 53 202 186 256 252
paint C cart 53 88 200 110 254
paint L cart 53 0 242 44 256
paint O cart 53 44 242 88 254
paint L cart 53 110 250 136 256
paint L cart 53 136 250 158 256
paint E cart 54 0 0 92 192
paint E cart 54 92 0 184 192
paint C cart 54 184 0 254 86
paint C cart 54 184 154 252 242
paint C cart 54 92 192 180 234
paint C cart 54 0 192 90 228
paint C cart 54 184 86 254 128
paint 1 cart 54 0 228 90 256
paint 3 cart 54 0 228 14 256
paint 2 cart 54 45 228 90 256
paint 1 cart 54 184 128 254 154
paint 3 cart 54 184 128 195 154
paint 2 cart 54 219 128 254 154
paint 1 cart 54 92 234 156 256
paint 3 cart 54 92 234 102 256
paint 2 cart 54 124 234 156 256
paint O cart 54 184 242 226 256
paint D cart 54 156 234 180 256
paint 1 cart 54 226 242 252 256
paint E cart 55 0 0 92 192
paint D cart 55 92 0 172 200
paint C cart 55 172 0 254 80
paint C cart 55 0 192 88 234
paint C cart 55 92 200 172 232
paint C cart 55 172 196 252 228
paint 1 cart 55 172 228 250 254
paint 3 cart 55 172 228 184 254
paint 2 cart 55 211 228 250 254
paint D cart 55 92 232 160 256
paint 2 cart 55 0 234 58 256
paint 1 cart 55 58 234 88 256
paint 1 cart 55 160 232 172 256
paint 1 cart 55 88 192 92 228
paint E cart 56 0 0 94 166
paint E cart 56 94 0 188 166
paint E cart 56 188 52 254 250
paint E cart 56 0 166 80 246
paint E cart 56 94 166 174 246
paint C cart 56 188 0 256 52
paint O cart 56 80 166 94 234
paint E cart 56 174 166 188 224
paint S cart 56 0 246 52 256
paint 1 cart 56 174 224 188 256
paint L cart 56 94 246 138 256
paint 1 cart 56 138 246 172 256
paint Q cart 56 80 234 94 256
paint E cart 57 0 0 66 198
paint E cart 57 66 0 128 192
paint E cart 57 128 0 180 192
paint C cart 57 180 182 236 256
paint C cart 57 66 192 128 256
paint C cart 57 128 192 180 254
paint C cart 57 180 0 256 42
paint D cart 57 180 42 256 84
paint J cart 57 180 84 256 122
paint J cart 57 180 148 254 182
paint D cart 57 0 222 62 254
paint 1 cart 57 180 122 256 148
paint 3 cart 57 180 122 191 148
paint 2 cart 57 218 122 256 148
paint 1 cart 57 0 198 66 222
paint 3 cart 57 0 198 10 222
paint 2 cart 57 33 198 66 222
paint 1 cart 57 236 182 254 244
paint Q cart 57 236 244 254 256
paint L cart 57 236 244 245 256
paint E cart 58 0 0 50 198
paint C cart 58 50 0 136 104
paint E cart 58 136 0 236 86
paint E cart 58 50 104 136 204
paint C cart 58 136 86 198 202
paint E cart 58 198 86 236 184
paint C cart 58 50 204 136 246
paint D cart 58 136 202 198 254
paint E cart 58 0 198 50 254
paint C cart 58 198 184 236 254
paint 1 cart 58 236 0 256 66
paint C cart 58 236 66 256 128
paint C cart 58 236 128 256 190
paint L cart 58 236 190 256 252
paint L cart 58 50 246 94 256
paint 1 cart 58 94 246 128 256
paint 3 cart 58 94 246 99 256
paint 2 cart 58 111 246 128 256
paint C cart 58 128 246 136 254
paint E cart 59 0 0 44 192
paint E cart 59 44 0 88 192
paint E cart 59 134 0 172 192
paint E cart 59 172 0 252 78
paint D cart 59 172 78 252 140
paint C cart 59 172 170 251 216
paint C cart 59 88 172 134 236
paint D cart 59 0 192 44 256
paint C cart 59 44 192 88 248
paint 1 cart 59 172 140 252 170
paint 3 cart 59 172 140 184 170
paint 2 cart 59 212 140 252 170
paint C cart 59 134 192 172 250
paint 1 cart 59 172 216 250 242
paint 3 cart 59 172 216 184 242
paint 2 cart 59 211 216 250 242
paint 2 cart 59 88 236 134 256
paint O cart 59 172 242 214 256
paint 2 cart 59 214 242 250 256
paint L cart 59 44 248 76 256
paint 1 cart 59 252 0 256 36
paint C cart 59 76 248 82 256
paint E cart 5A 0 0 78 80
paint D cart 5A 0 142 66 234
paint D cart 5A 78 0 144 92
paint C cart 5A 144 0 230 70
paint C cart 5A 144 134 194 242
paint C cart 5A 78 92 142 168
paint D cart 5A 0 80 78 142
paint D cart 5A 78 168 142 230
paint C cart 5A 194 134 230 226
paint E cart 5A 230 0 256 118
paint C cart 5A 144 70 230 104
paint 1 cart 5A 144 104 230 134
paint 3 cart 5A 144 104 157 134
paint 2 cart 5A 187 104 230 134
paint N cart 5A 230 118 256 186
paint L cart 5A 230 118 250 186
paint 1 cart 5A 230 118 238 186
paint O cart 5A 78 230 140 256
paint E cart 5A 230 186 256 242
paint 2 cart 5A 0 234 58 256
paint 1 cart 5A 194 226 230 256
paint 1 cart 5A 144 242 186 256
paint 1 cart 5A 230 242 256 256
paint 3 cart 5A 230 242 241 256
paint L cart 5A 66 229 78 255
paint 1 cart 5A 58 234 66 254
paint C cart 5A 186 242 194 256
paint C cart 5B 0 0 58 92
paint C cart 5B 58 0 120 86
paint D cart 5B 120 0 181 87
paint C cart 5B 58 86 120 166
paint C cart 5B 58 166 120 244
paint O cart 5B 181 0 223 112
paint O cart 5B 181 112 223 198
paint C cart 5B 120 87 180 145
paint D cart 5B 120 145 180 201
paint C cart 5B 223 0 255 104
paint C cart 5B 223 104 255 198
paint 2 cart 5B 0 92 58 134
paint E cart 5B 181 198 223 254
paint 2 cart 5B 0 134 58 172
paint 2 cart 5B 0 172 58 210
paint D cart 5B 0 210 58 248
paint O cart 5B 120 201 180 237
paint E cart 5B 223 198 255 256
paint 1 cart 5B 120 237 176 255
paint L cart 5B 58 244 102 256
paint L cart 5B 0 248 32 256
paint 1 cart 5B 102 244 120 256
paint 1 cart 5B 32 248 58 256
paint D cart 5C 0 0 52 82
paint D cart 5C 0 82 52 164
paint C cart 5C 52 0 100 88
paint C cart 5C 0 164 52 244
paint C cart 5C 100 0 154 74
paint C cart 5C 100 74 154 148
paint C cart 5C 154 0 218 62
paint C cart 5C 154 116 216 180
paint C cart 5C 154 180 216 244
paint C cart 5C 154 62 218 116
paint C cart 5C 100 148 154 206
paint C cart 5C 218 0 256 82
paint C cart 5C 218 82 256 158
paint C cart 5C 218 158 256 234
paint E cart 5C 52 88 100 144
paint E cart 5C 52 144 100 200
paint E cart 5C 52 200 100 256
paint 2 cart 5C 100 206 154 250
paint 1 cart 5C 218 234 256 256
paint 3 cart 5C 218 234 232 256
paint 1 cart 5C 0 244 44 256
paint 1 cart 5C 154 244 194 256
paint 1 cart 5C 194 244 216 256
paint 3 cart 5C 194 244 203 256
paint C cart 5C 44 244 50 254
paint C cart 5D 0 0 46 86
paint D cart 5D 46 0 102 69
paint D cart 5D 46 69 102 136
paint C cart 5D 102 0 136 104
paint C cart 5D 136 0 186 70
paint C cart 5D 136 70 186 140
paint C cart 5D 186 0 248 56
paint D cart 5D 136 140 186 208
paint C cart 5D 46 136 102 196
paint E cart 5D 46 196 102 250
paint C cart 5D 102 104 136 190
paint C cart 5D 0 86 46 144
paint C cart 5D 0 144 46 202
paint C cart 5D 136 208 186 256
paint E cart 5D 0 202 46 252
paint C cart 5D 102 190 136 254
paint 2 cart 5D 186 82 246 118
paint 2 cart 5D 186 118 246 154
paint 2 cart 5D 186 154 246 190
paint 2 cart 5D 186 190 246 218
paint 2 cart 5D 186 218 246 246
paint 2 cart 5D 186 56 248 82
paint L cart 5D 186 246 230 256
paint L cart 5D 248 0 256 32
paint L cart 5D 248 32 256 64
paint L cart 5D 248 64 256 96
paint L cart 5D 248 96 256 126
paint L cart 5D 248 126 256 152
paint L cart 5D 248 152 256 176
paint 1 cart 5D 230 246 246 256
paint L cart 5D 248 192 254 218
paint L cart 5D 248 218 254 244
paint C cart 5D 248 176 256 192
paint C cart 5E 0 0 42 82
paint D cart 5E 42 0 92 68
paint C cart 5E 92 0 180 38
paint C cart 5E 92 38 180 76
paint O cart 5E 0 82 42 160
paint E cart 5E 180 0 208 116
paint E cart 5E 180 116 208 232
paint D cart 5E 42 68 92 132
paint C cart 5E 42 132 92 196
paint C cart 5E 0 160 42 236
paint E cart 5E 92 197 146 255
paint C cart 5E 42 196 92 256
paint C cart 5E 92 76 180 108
paint C cart 5E 92 108 180 138
paint 1 cart 5E 92 138 180 168
paint 3 cart 5E 92 138 105 168
paint 2 cart 5E 136 138 180 168
paint C cart 5E 92 168 180 197
paint E cart 5E 208 0 256 52
paint E cart 5E 208 52 256 98
paint E cart 5E 208 98 256 142
paint O cart 5E 208 142 256 186
paint C cart 5E 208 186 256 228
paint 1 cart 5E 146 197 180 255
paint 1 cart 5E 208 228 256 256
paint 2 cart 5E 0 236 42 256
paint 1 cart 5E 180 232 208 256
paint D cart 5F 0 0 44 72
paint D cart 5F 0 72 44 144
paint D cart 5F 0 144 44 216
paint O cart 5F 44 0 86 74
paint C cart 5F 86 0 136 62
paint C cart 5F 136 0 172 84
paint C cart 5F 44 74 86 144
paint C cart 5F 172 0 202 98
paint E cart 5F 44 144 86 212
paint C cart 5F 172 98 202 190
paint 2 cart 5F 202 0 256 44
paint C cart 5F 202 208 254 252
paint 1 cart 5F 86 62 136 104
paint C cart 5F 86 104 136 146
paint E cart 5F 86 146 136 188
paint E cart 5F 86 188 136 230
paint E cart 5F 172 190 202 256
paint 2 cart 5F 202 44 256 80
paint C cart 5F 136 84 172 138
paint E cart 5F 136 138 172 192
paint D cart 5F 136 192 172 246
paint C cart 5F 44 212 86 256
paint 2 cart 5F 202 80 256 114
paint C cart 5F 0 216 44 256
paint C cart 5F 202 114 256 146
paint O cart 5F 202 146 256 178
paint O cart 5F 202 178 256 208
paint O cart 5F 86 230 136 256
paint 1 cart 5F 136 246 168 256
paint E cart 60 0 0 52 56
paint E cart 60 0 56 52 112
paint 2 cart 60 52 0 108 50
paint C cart 60 108 0 150 66
paint E cart 60 108 66 150 132
paint E cart 60 108 132 150 198
paint C cart 60 150 0 180 90
paint 2 cart 60 52 50 108 98
paint E cart 60 180 0 222 64
paint E cart 60 180 64 222 124
paint 1 cart 60 150 90 180 174
paint C cart 60 222 0 256 74
paint 2 cart 60 52 98 108 142
paint 1 cart 60 222 74 256 144
paint O cart 60 52 142 108 184
paint 2 cart 60 52 184 108 226
paint D cart 60 108 198 150 254
paint D cart 60 180 124 222 180
paint 1 cart 60 222 144 256 212
paint D cart 60 180 180 222 234
paint E cart 60 0 112 52 154
paint E cart 60 0 154 52 196
paint O cart 60 150 174 180 236
paint 1 cart 60 0 196 52 230
paint O cart 60 52 226 108 254
paint C cart 60 222 212 256 256
paint O cart 60 0 230 52 256
paint O cart 60 180 234 222 256
paint Q cart 60 150 236 180 256
paint L cart 60 150 236 163 256
paint C cart 61 0 0 40 66
paint C cart 61 40 0 78 68
paint E cart 61 0 66 40 130
paint C cart 61 78 0 110 80
paint C cart 61 78 80 110 160
paint C cart 61 78 160 110 240
paint C cart 61 40 68 78 134
paint D cart 61 0 130 40 192
paint D cart 61 0 192 40 254
paint 1 cart 61 110 0 138 88
paint O cart 61 110 88 138 176
paint E cart 61 138 0 162 98
paint E cart 61 162 0 202 58
paint O cart 61 162 58 202 114
paint C cart 61 110 176 138 256
paint C cart 61 40 134 78 192
paint C cart 61 162 114 202 168
paint C cart 61 162 168 202 222
paint E cart 61 40 192 78 248
paint E cart 61 202 70 252 112
paint 1 cart 61 138 98 162 182
paint E cart 61 202 112 252 150
paint C cart 61 138 182 162 256
paint O cart 61 202 150 252 184
paint C cart 61 202 184 252 216
paint 1 cart 61 202 0 254 30
paint 1 cart 61 202 216 252 246
paint C cart 61 162 222 202 256
paint 2 cart 61 202 30 254 54
paint O cart 61 202 54 254 70
paint Q cart 61 78 240 110 256
paint L cart 61 78 240 94 256
paint L cart 61 202 246 246 256
paint L cart 61 40 248 72 256
paint E cart 62 0 0 46 50
paint E cart 62 0 50 46 100
paint C cart 62 0 100 46 148
paint C cart 62 46 0 88 52
paint 1 cart 62 46 52 88 104
paint C cart 62 88 0 122 64
paint C cart 62 122 0 154 68
paint C cart 62 154 0 194 54
paint O cart 62 154 54 194 108
paint O cart 62 154 108 194 162
paint D cart 62 46 104 88 155
paint C cart 62 0 148 46 194
paint 1 cart 62 0 194 46 240
paint C cart 62 122 68 154 134
paint O cart 62 46 155 88 205
paint O cart 62 46 205 88 255
paint 2 cart 62 194 86 252 122
paint 2 cart 62 194 122 252 158
paint O cart 62 194 158 252 194
paint O cart 62 154 162 194 212
paint 2 cart 62 194 194 252 228
paint 1 cart 62 88 64 122 122
paint E cart 62 88 122 122 180
paint E cart 62 122 134 154 194
paint C cart 62 88 180 122 234
paint 1 cart 62 122 194 154 250
paint E cart 62 154 212 194 256
paint O cart 62 194 228 252 256
paint 2 cart 62 194 0 254 26
paint 1 cart 62 194 26 254 46
paint 3 cart 62 194 26 203 46
paint 2 cart 62 224 26 254 46
paint 1 cart 62 194 46 254 66
paint 3 cart 62 194 46 203 66
paint 2 cart 62 224 46 254 66
paint 1 cart 62 194 66 254 86
paint 3 cart 62 194 66 203 86
paint 2 cart 62 224 66 254 86
paint O cart 62 88 234 122 256
paint 2 cart 62 0 240 44 256
paint C cart 63 0 0 56 38
paint E cart 63 56 0 94 56
paint 1 cart 63 94 0 140 46
paint D cart 63 140 0 182 50
paint E cart 63 56 56 94 110
paint E cart 63 56 110 94 164
paint 1 cart 63 56 164 94 218
paint E cart 63 140 50 182 98
paint E cart 63 182 0 222 50
paint E cart 63 182 50 222 100
paint E cart 63 182 100 222 148
paint E cart 63 182 148 222 194
paint D cart 63 222 0 256 54
paint D cart 63 222 54 256 108
paint D cart 63 222 108 256 162
paint O cart 63 0 38 56 70
paint S cart 63 140 98 182 140
paint E cart 63 140 140 182 182
paint N cart 63 94 46 140 84
paint L cart 63 94 46 110 84
paint 1 cart 63 95 46 101 84
paint D cart 63 94 84 140 122
paint 1 cart 63 94 122 140 160
paint 1 cart 63 94 160 140 198
paint E cart 63 222 162 256 212
paint C cart 63 182 194 222 236
paint 1 cart 63 94 198 140 234
paint E cart 63 140 182 182 220
paint O cart 63 0 70 56 98
paint O cart 63 0 98 56 126
paint O cart 63 0 126 56 154
paint 1 cart 63 140 220 182 256
paint E cart 63 222 212 256 256
paint 2 cart 63 0 154 56 180
paint 2 cart 63 0 180 56 206
paint O cart 63 0 206 56 232
paint C cart 63 56 218 94 256
paint O cart 63 0 232 56 256
paint 1 cart 63 94 234 138 256
paint 1 cart 63 182 236 222 256
paint C cart 64 0 0 38 52
paint E cart 64 0 52 38 104
paint E cart 64 0 104 38 156
paint 2 cart 64 38 0 96 34
paint 2 cart 64 38 34 96 68
paint 2 cart 64 38 68 96 102
paint 2 cart 64 38 102 96 136
paint 2 cart 64 38 136 96 170
paint O cart 64 38 170 96 204
paint E cart 64 0 156 38 206
paint E cart 64 0 206 38 256
paint E cart 64 96 0 134 50
paint E cart 64 96 50 134 100
paint 1 cart 64 96 100 134 150
paint C cart 64 134 0 170 52
paint E cart 64 134 52 170 104
paint 2 cart 64 38 204 96 236
paint 2 cart 64 170 0 228 32
paint 2 cart 64 170 32 228 64
paint C cart 64 228 0 256 66
paint C cart 64 96 150 134 198
paint C cart 64 96 198 134 246
paint C cart 64 134 104 170 154
paint 2 cart 64 170 64 228 94
paint 2 cart 64 170 94 228 124
paint 2 cart 64 170 124 228 154
paint 2 cart 64 170 154 228 184
paint C cart 64 228 66 256 128
paint E cart 64 134 154 170 202
paint O cart 64 170 184 228 212
paint O cart 64 170 212 228 240
paint 1 cart 64 228 128 256 184
paint E cart 64 134 202 170 244
paint C cart 64 228 184 256 238
paint O cart 64 38 236 96 256
paint 1 cart 64 170 240 226 256
paint 1 cart 64 228 238 256 256
paint 1 cart 64 134 244 170 256
paint L cart 64 96 246 128 256
paint 1 cart 65 0 0 44 42
paint E cart 65 44 0 66 84
paint O cart 65 66 0 114 38
paint C cart 65 114 0 152 48
paint E cart 65 114 48 152 96
paint E cart 65 114 96 152 144
paint E cart 65 114 144 152 192
paint E cart 65 114 192 152 240
paint C cart 65 152 0 176 76
paint C cart 65 152 76 176 152
paint C cart 65 152 152 176 226
paint 1 cart 65 0 42 44 82
paint C cart 65 176 0 214 46
paint 1 cart 65 66 38 114 74
paint C cart 65 176 46 214 90
paint E cart 65 176 90 214 134
paint E cart 65 214 0 256 38
paint Q cart 65 214 38 256 76
paint L cart 65 214 38 229 76
paint 1 cart 65 0 82 44 118
paint 1 cart 65 66 74 114 106
paint 1 cart 65 214 76 256 112
paint E cart 65 214 112 256 148
paint E cart 65 214 148 256 184
paint E cart 65 214 184 256 220
paint 1 cart 65 0 118 44 152
paint 1 cart 65 0 152 44 186
paint 1 cart 65 44 84 66 152
paint D cart 65 44 152 66 218
paint C cart 65 176 134 214 172
paint E cart 65 176 172 214 210
paint O cart 65 66 106 114 136
paint 1 cart 65 66 136 114 166
paint O cart 65 66 166 114 196
paint 1 cart 65 66 196 114 226
paint D cart 65 66 226 114 256
paint 1 cart 65 214 220 256 254
paint 1 cart 65 0 186 44 218
paint E cart 65 0 218 44 250
paint C cart 65 176 210 214 246
paint C cart 65 44 218 66 256
paint L cart 65 152 226 176 256
paint 1 cart 65 114 240 152 256
paint 3 cart 65 114 240 128 256
paint 1 cart 65 176 246 206 256
paint E cart 66 0 0 30 58
paint C cart 66 30 0 62 54
paint 1 cart 66 62 0 96 50
paint E cart 66 62 50 96 100
paint E cart 66 62 100 96 150
paint C cart 66 96 0 120 70
paint O cart 66 120 0 138 92
paint C cart 66 0 58 30 112
paint E cart 66 138 0 178 40
paint C cart 66 30 54 62 104
paint D cart 66 30 104 62 154
paint D cart 66 30 154 62 204
paint 1 cart 66 178 0 224 34
paint 1 cart 66 178 34 224 68
paint N cart 66 178 68 224 102
paint L cart 66 178 68 196 102
paint 1 cart 66 181 68 187 102
paint C cart 66 0 112 30 164
paint 1 cart 66 30 204 62 252
paint 1 cart 66 224 0 256 48
paint E cart 66 224 48 256 96
paint E cart 66 224 96 256 144
paint E cart 66 224 144 256 192
paint C cart 66 96 70 120 134
paint E cart 66 0 164 30 214
paint 1 cart 66 178 102 224 134
paint Q cart 66 178 134 224 166
paint L cart 66 178 134 196 166
paint 2 cart 66 138 40 178 76
paint 2 cart 66 138 76 178 112
paint E cart 66 138 112 178 148
paint E cart 66 138 148 178 184
paint N cart 66 138 184 178 220
paint L cart 66 138 184 153 220
paint 1 cart 66 138 184 144 220
paint E cart 66 62 150 96 192
paint C cart 66 224 192 256 236
paint 1 cart 66 178 166 224 196
paint 1 cart 66 178 196 224 226
paint 1 cart 66 178 226 224 256
paint D cart 66 138 220 178 254
paint E cart 66 62 192 96 232
paint C cart 66 96 134 120 188
paint 1 cart 66 0 214 30 256
paint O cart 66 96 188 120 240
paint C cart 66 120 92 138 152
paint C cart 66 120 152 138 210
paint 1 cart 66 62 232 96 256
paint C cart 66 120 210 138 250
paint 1 cart 66 224 236 256 256
paint 1 cart 66 96 240 120 256
paint E cart 67 0 0 36 42
paint O cart 67 0 42 36 84
paint D cart 67 0 84 36 126
paint D cart 67 0 126 36 168
paint C cart 67 36 0 64 54
paint E cart 67 36 54 64 108
paint 2 cart 67 64 0 122 26
paint O cart 67 64 26 122 52
paint O cart 67 64 52 122 78
paint O cart 67 64 78 122 104
paint O cart 67 64 104 122 130
paint O cart 67 64 130 122 156
paint 2 cart 67 64 156 122 182
paint 2 cart 67 64 182 122 208
paint 2 cart 67 64 208 122 234
paint 2 cart 67 122 0 180 26
paint O cart 67 122 26 180 52
paint O cart 67 122 52 180 78
paint O cart 67 122 78 180 104
paint 1 cart 67 180 0 230 30
paint 1 cart 67 180 30 230 60
paint 1 cart 67 36 108 64 160
paint 1 cart 67 36 160 64 212
paint 1 cart 67 0 168 36 208
paint 1 cart 67 0 208 36 248
paint E cart 67 230 0 256 54
paint O cart 67 122 104 180 128
paint 2 cart 67 122 128 180 152
paint 2 cart 67 122 152 180 176
paint 2 cart 67 122 176 180 200
paint O cart 67 122 200 180 224
paint 1 cart 67 180 152 228 180
paint O cart 67 180 60 230 86
paint C cart 67 230 54 256 104
paint E cart 67 230 104 256 154
paint 1 cart 67 230 154 256 204
paint 2 cart 67 64 234 122 256
paint O cart 67 122 224 180 246
paint 1 cart 67 180 180 228 206
paint O cart 67 180 206 228 232
paint C cart 67 230 204 256 252
paint D cart 67 36 212 64 256
paint 1 cart 67 180 86 230 110
paint O cart 67 180 110 230 134
paint 1 cart 67 180 232 228 256
paint O cart 67 180 134 230 152
paint L cart 67 122 246 166 256
paint L cart 67 0 248 32 256
paint 1 cart 67 166 246 180 254
paint E cart 68 0 0 28 52
paint 1 cart 68 28 0 58 48
paint L cart 68 58 0 100 34
paint L cart 68 100 0 144 32
paint C cart 68 144 0 176 44
paint E cart 68 144 44 176 88
paint E cart 68 144 88 176 132
paint 1 cart 68 176 0 198 64
paint O cart 68 176 64 198 128
paint C cart 68 0 52 28 102
paint E cart 68 0 102 28 152
paint 1 cart 68 28 48 58 94
paint C cart 68 28 94 58 140
paint 1 cart 68 28 140 58 186
paint 2 cart 68 198 184 254 208
paint 2 cart 68 198 208 254 232
paint L cart 68 58 34 100 66
paint L cart 68 58 66 100 98
paint 1 cart 68 58 98 100 130
paint O cart 68 58 130 100 162
paint L cart 68 58 162 100 194
paint 1 cart 68 144 132 176 174
paint 1 cart 68 144 174 176 216
paint 1 cart 68 0 152 28 200
paint 1 cart 68 100 32 144 62
paint 1 cart 68 100 62 144 92
paint 1 cart 68 100 92 144 122
paint 2 cart 68 100 122 144 152
paint O cart 68 100 152 144 182
paint C cart 68 28 186 58 230
paint 1 cart 68 0 200 28 246
paint C cart 68 144 216 176 256
paint O cart 68 198 0 256 22
paint O cart 68 198 22 256 44
paint 1 cart 68 58 194 100 224
paint 2 cart 68 58 224 100 254
paint 2 cart 68 198 232 254 254
paint 1 cart 68 100 182 144 210
paint 1 cart 68 100 210 144 238
paint O cart 68 198 44 256 64
paint O cart 68 198 64 256 84
paint O cart 68 198 84 256 104
paint O cart 68 198 104 256 124
paint 2 cart 68 198 124 256 144
paint O cart 68 198 144 256 164
paint O cart 68 198 164 256 184
paint C cart 68 176 128 198 176
paint C cart 68 176 176 198 222
paint 2 cart 68 100 238 144 256
paint L cart 68 28 230 58 256
paint 1 cart 68 176 222 198 256
paint 1 cart 68 0 246 26 256
paint 1 cart 69 0 0 46 30
paint Q cart 69 46 0 84 36
paint L cart 69 46 0 61 36
paint L cart 69 46 36 84 72
paint C cart 69 84 0 120 38
paint L cart 69 120 0 160 34
paint 1 cart 69 160 0 194 40
paint E cart 69 194 0 226 42
paint E cart 69 194 42 226 84
paint E cart 69 194 84 226 126
paint E cart 69 194 126 226 168
paint L cart 69 194 168 226 210
paint 1 cart 69 194 210 226 252
paint 1 cart 69 226 0 256 44
paint 1 cart 69 84 38 120 74
paint E cart 69 84 74 120 110
paint C cart 69 46 72 84 106
paint 1 cart 69 0 30 46 58
paint 1 cart 69 0 58 46 86
paint 2 cart 69 120 34 160 66
paint 1 cart 69 120 66 160 98
paint L cart 69 120 98 160 130
paint L cart 69 120 130 160 162
paint L cart 69 120 162 160 194
paint 2 cart 69 120 194 160 226
paint 2 cart 69 0 138 44 166
paint E cart 69 84 110 120 144
paint O cart 69 84 144 120 178
paint L cart 69 84 178 120 212
paint L cart 69 84 212 120 246
paint C cart 69 160 40 194 76
paint 1 cart 69 160 76 194 112
paint 1 cart 69 160 112 194 148
paint L cart 69 160 148 194 184
paint 1 cart 69 46 106 84 138
paint 1 cart 69 46 138 84 170
paint 2 cart 69 120 226 160 256
paint 1 cart 69 226 44 256 84
paint 1 cart 69 226 84 256 124
paint C cart 69 226 124 256 164
paint C cart 69 226 164 256 204
paint L cart 69 226 204 256 244
paint O cart 69 0 86 46 112
paint O cart 69 0 112 46 138
paint 1 cart 69 160 184 194 218
paint 1 cart 69 160 218 194 252
paint C cart 69 0 166 44 192
paint 2 cart 69 0 192 44 218
paint 1 cart 69 0 218 44 244
paint C cart 69 46 170 84 200
paint 1 cart 69 46 200 84 230
paint 1 cart 69 46 230 84 256
paint O cart 69 0 244 38 256
paint 1 cart 69 226 244 256 256
paint L cart 69 84 246 116 254
paint 1 cart 6A 0 0 32 42
paint 2 cart 6A 32 0 72 32
paint L cart 6A 32 32 72 64
paint L cart 6A 32 64 72 96
paint L cart 6A 32 96 72 128
paint 1 cart 6A 0 42 32 82
paint 1 cart 6A 0 82 32 122
paint C cart 6A 72 0 114 30
paint L cart 6A 72 30 114 60
paint L cart 6A 72 60 114 90
paint 2 cart 6A 72 90 114 120
paint O cart 6A 114 0 162 26
paint O cart 6A 114 26 162 52
paint 1 cart 6A 114 52 162 78
paint 1 cart 6A 114 78 162 104
paint 1 cart 6A 162 0 188 48
paint 1 cart 6A 162 48 188 96
paint 2 cart 6A 188 0 244 22
paint D cart 6A 188 160 216 204
paint D cart 6A 188 204 216 248
paint 1 cart 6A 0 122 32 160
paint 1 cart 6A 0 160 32 198
paint C cart 6A 0 198 32 236
paint 2 cart 6A 32 128 72 158
paint O cart 6A 32 158 72 188
paint O cart 6A 32 188 72 218
paint 2 cart 6A 72 120 114 148
paint 1 cart 6A 72 148 114 176
paint 1 cart 6A 216 160 244 202
paint 1 cart 6A 216 202 244 244
paint 2 cart 6A 114 184 158 210
paint 2 cart 6A 114 210 158 236
paint 1 cart 6A 162 96 188 140
paint 1 cart 6A 162 140 188 184
paint 1 cart 6A 162 184 188 228
paint 2 cart 6A 188 22 244 42
paint 1 cart 6A 188 42 244 62
paint 2 cart 6A 188 62 244 82
paint 2 cart 6A 188 82 244 102
paint 2 cart 6A 188 102 244 122
paint 2 cart 6A 188 122 244 142
paint 2 cart 6A 72 176 114 202
paint 1 cart 6A 72 202 114 228
paint N cart 6A 72 228 114 254
paint L cart 6A 72 228 87 254
paint 1 cart 6A 72 228 78 254
paint 1 cart 6A 114 104 162 126
paint 1 cart 6A 114 126 162 148
paint O cart 6A 32 218 72 244
paint O cart 6A 188 142 244 160
paint O cart 6A 114 236 158 256
paint O cart 6A 114 148 162 166
paint 1 cart 6A 114 166 162 184
paint C cart 6A 162 228 188 256
paint 1 cart 6A 0 236 32 256
paint 2 cart 6A 32 244 66 256
paint 1 cart 6A 216 244 244 256
paint L cart 6A 188 248 214 256
paint 1 cart 6B 0 0 30 40
paint C cart 6B 30 0 54 50
paint 1 cart 6B 30 50 54 100
paint C cart 6B 54 0 74 60
paint 2 cart 6B 74 0 108 34
paint E cart 6B 74 34 108 68
paint 1 cart 6B 108 0 144 32
paint 1 cart 6B 108 32 144 64
paint 1 cart 6B 144 0 176 36
paint 1 cart 6B 144 36 176 72
paint L cart 6B 176 0 214 30
paint 1 cart 6B 0 40 30 78
paint O cart 6B 30 100 54 146
paint 2 cart 6B 214 0 256 26
paint 2 cart 6B 214 26 256 52
paint 2 cart 6B 214 52 256 78
paint O cart 6B 214 78 256 104
paint O cart 6B 74 68 108 100
paint 1 cart 6B 108 64 144 94
paint 1 cart 6B 108 94 144 124
paint 2 cart 6B 108 124 144 154
paint 1 cart 6B 108 154 144 184
paint 1 cart 6B 0 78 30 114
paint 1 cart 6B 0 114 30 150
paint E cart 6B 0 150 30 186
paint E cart 6B 0 186 30 222
paint O cart 6B 176 30 214 58
paint L cart 6B 54 60 74 112
paint 1 cart 6B 144 72 176 104
paint 1 cart 6B 144 104 176 136
paint C cart 6B 144 136 176 168
paint C cart 6B 144 168 176 200
paint 1 cart 6B 144 200 176 232
paint 1 cart 6B 74 100 108 130
paint E cart 6B 74 130 108 160
paint 1 cart 6B 74 160 108 190
paint 1 cart 6B 74 190 108 220
paint 2 cart 6B 0 222 30 256
paint 2 cart 6B 214 104 256 128
paint 2 cart 6B 214 128 256 152
paint 1 cart 6B 214 152 256 176
paint 2 cart 6B 214 176 256 200
paint 2 cart 6B 214 200 256 224
paint Q cart 6B 214 224 256 248
paint L cart 6B 214 224 229 248
paint O cart 6B 108 184 144 212
paint D cart 6B 108 212 144 240
paint 1 cart 6B 30 146 54 188
paint 1 cart 6B 30 188 54 230
paint 1 cart 6B 176 58 214 84
paint C cart 6B 54 112 74 160
paint E cart 6B 54 160 74 208
paint Q cart 6B 74 220 108 248
paint L cart 6B 74 220 90 248
paint C cart 6B 176 84 214 108
paint N cart 6B 176 108 214 132
paint L cart 6B 176 108 191 132
paint 1 cart 6B 176 108 182 132
paint N cart 6B 176 132 214 156
paint L cart 6B 176 132 192 156
paint 1 cart 6B 177 132 183 156
paint C cart 6B 54 208 74 252
paint 1 cart 6B 176 156 214 178
paint 1 cart 6B 176 178 214 200
paint 3 cart 6B 176 178 190 200
paint 1 cart 6B 176 200 214 222
paint 3 cart 6B 176 200 191 222
paint Q cart 6B 176 222 214 244
paint L cart 6B 176 222 189 244
paint 2 cart 6B 144 232 176 256
paint 1 cart 6B 30 230 54 256
paint 2 cart 6B 108 240 144 256
paint 2 cart 6B 176 244 210 256
paint 1 cart 6B 74 248 106 256
paint L cart 6B 214 248 240 256
paint 1 cart 6C 0 0 28 40
paint 1 cart 6C 0 40 28 80
paint 1 cart 6C 28 0 54 42
paint 1 cart 6C 28 42 54 84
paint E cart 6C 54 0 84 36
paint O cart 6C 84 0 128 24
paint 2 cart 6C 84 24 128 48
paint 1 cart 6C 84 48 128 72
paint 2 cart 6C 128 0 168 26
paint C cart 6C 128 26 168 52
paint Q cart 6C 128 52 168 78
paint L cart 6C 128 52 143 78
paint 2 cart 6C 128 78 168 104
paint 2 cart 6C 128 104 168 130
paint 1 cart 6C 128 130 168 156
paint C cart 6C 28 84 54 124
paint C cart 6C 28 124 54 164
paint 1 cart 6C 168 0 200 32
paint E cart 6C 168 32 200 64
paint E cart 6C 168 64 200 96
paint 1 cart 6C 168 96 200 128
paint E cart 6C 54 36 84 70
paint 1 cart 6C 200 0 239 26
paint N cart 6C 84 232 126 256
paint L cart 6C 84 232 99 256
paint 1 cart 6C 84 232 90 256
paint C cart 6C 0 80 28 116
paint 1 cart 6C 0 116 28 152
paint 1 cart 6C 28 164 54 202
paint 1 cart 6C 28 202 54 240
paint 1 cart 6C 0 152 28 187
paint 2 cart 6C 84 72 128 94
paint 2 cart 6C 84 94 128 116
paint O cart 6C 128 156 168 180
paint C cart 6C 128 180 168 204
paint O cart 6C 128 204 168 228
paint L cart 6C 128 228 168 252
paint 1 cart 6C 168 128 200 158
paint 1 cart 6C 168 158 200 188
paint 1 cart 6C 168 188 200 218
paint N cart 6C 168 218 200 248
paint L cart 6C 168 218 183 248
paint 1 cart 6C 169 218 175 248
paint C cart 6C 54 70 84 102
paint 1 cart 6C 54 102 84 132
paint 3 cart 6C 54 102 68 132
paint C cart 6C 54 132 84 162
paint E cart 6C 54 162 84 192
paint E cart 6C 54 192 84 222
paint 1 cart 6C 0 187 28 219
paint 2 cart 6C 84 116 128 136
paint 2 cart 6C 84 136 128 156
paint 2 cart 6C 84 156 128 176
paint O cart 6C 84 176 128 196
paint E cart 6C 54 222 84 250
paint 1 cart 6C 0 219 28 249
paint Q cart 6C 200 26 238 48
paint L cart 6C 200 26 218 48
paint 1 cart 6C 200 48 238 70
paint O cart 6C 84 196 128 214
paint O cart 6C 84 214 128 232
paint 1 cart 6C 239 25 255 73
paint N cart 6C 200 70 238 90
paint L cart 6C 200 70 216 90
paint 1 cart 6C 201 70 207 90
paint L cart 6C 239 73 255 117
paint 1 cart 6C 200 90 238 108
paint L cart 6C 200 108 238 126
paint 1 cart 6C 200 126 238 144
paint 3 cart 6C 200 126 216 144
paint 1 cart 6C 200 144 238 162
paint 3 cart 6C 200 144 214 162
paint 1 cart 6C 200 162 238 180
paint 3 cart 6C 200 162 214 180
paint 1 cart 6C 200 180 238 198
paint N cart 6C 200 198 238 216
paint L cart 6C 200 198 216 216
paint 1 cart 6C 201 198 207 216
paint C cart 6C 239 117 255 157
paint L cart 6C 239 157 255 197
paint 1 cart 6C 200 216 238 232
paint 3 cart 6C 200 216 214 232
paint 1 cart 6C 200 232 238 248
paint 1 cart 6C 239 197 255 235
paint 1 cart 6C 239 0 256 25
paint 2 cart 6C 28 240 54 256
paint 1 cart 6C 239 235 255 255
paint 1 cart 6C 168 248 192 256
paint 1 cart 6C 200 248 220 256
paint C cart 6D 0 0 22 46
paint C cart 6D 0 46 22 92
paint E cart 6D 0 92 22 138
paint O cart 6D 0 138 22 184
paint 2 cart 6D 22 0 64 24
paint 1 cart 6D 64 0 100 28
paint L cart 6D 64 28 100 56
paint 1 cart 6D 100 0 124 42
paint L cart 6D 100 42 124 84
paint L cart 6D 100 84 124 126
paint 1 cart 6D 124 0 150 38
paint 1 cart 6D 124 38 150 76
paint 1 cart 6D 124 76 150 114
paint 1 cart 6D 124 114 150 152
paint O cart 6D 150 0 191 24
paint C cart 6D 0 184 22 228
paint C cart 6D 191 0 213 44
paint L cart 6D 150 24 190 48
paint 1 cart 6D 150 48 190 72
paint 1 cart 6D 150 72 190 96
paint 1 cart 6D 150 96 190 120
paint 1 cart 6D 100 126 124 166
paint 1 cart 6D 100 166 124 206
paint 1 cart 6D 100 206 124 246
paint 2 cart 6D 64 56 100 82
paint 1 cart 6D 64 82 100 108
paint 1 cart 6D 64 108 100 134
paint Q cart 6D 64 134 100 160
paint L cart 6D 64 134 82 160
paint N cart 6D 64 160 100 186
paint L cart 6D 64 160 80 186
paint 1 cart 6D 65 160 71 186
paint 1 cart 6D 124 152 150 188
paint 1 cart 6D 124 188 150 224
paint O cart 6D 22 24 64 46
paint N cart 6D 22 46 64 68
paint L cart 6D 22 46 36 68
paint 1 cart 6D 23 46 28 68
paint L cart 6D 22 68 64 90
paint 2 cart 6D 22 90 64 112
paint 2 cart 6D 22 112 64 134
paint O cart 6D 22 134 64 156
paint 1 cart 6D 191 44 213 86
paint O cart 6D 191 86 213 128
paint O cart 6D 191 128 213 170
paint 1 cart 6D 150 120 190 142
paint 1 cart 6D 150 142 190 164
paint 3 cart 6D 150 142 164 164
paint 1 cart 6D 150 164 190 186
paint 3 cart 6D 150 164 164 186
paint 1 cart 6D 150 186 190 208
paint 3 cart 6D 150 186 164 208
paint 1 cart 6D 191 170 213 210
paint 1 cart 6D 191 210 213 250
paint 1 cart 6D 64 186 100 210
paint 1 cart 6D 64 210 100 234
paint O cart 6D 22 156 64 176
paint O cart 6D 22 176 64 196
paint O cart 6D 22 196 64 216
paint O cart 6D 22 216 64 236
paint O cart 6D 22 236 64 256
paint 2 cart 6D 213 0 255 20
paint 2 cart 6D 213 20 255 40
paint O cart 6D 213 40 255 60
paint O cart 6D 213 60 255 80
paint O cart 6D 213 80 255 100
paint O cart 6D 213 100 255 120
paint O cart 6D 213 120 255 140
paint 1 cart 6D 124 224 150 256
paint O cart 6D 150 208 190 228
paint 1 cart 6D 150 228 190 248
paint 1 cart 6D 64 234 100 256
paint 2 cart 6D 213 140 255 158
paint 2 cart 6D 213 158 255 176
paint 2 cart 6D 213 176 255 194
paint 2 cart 6D 213 194 255 212
paint 2 cart 6D 213 212 255 230
paint O cart 6D 213 230 255 248
paint 1 cart 6D 0 228 22 254
paint Q cart 6D 100 246 124 256
paint L cart 6D 100 246 114 256
paint L cart 6D 150 248 176 256
paint L cart 6E 0 0 24 40
paint N cart 6E 24 0 58 28
paint L cart 6E 24 0 39 28
paint 1 cart 6E 24 0 30 28
paint 1 cart 6E 24 28 58 56
paint 1 cart 6E 24 56 58 84
paint 1 cart 6E 58 0 76 52
paint L cart 6E 0 40 24 78
paint 1 cart 6E 76 0 111 26
paint D cart 6E 58 52 76 102
paint 2 cart 6E 111 0 143 28
paint 2 cart 6E 111 28 143 56
paint C cart 6E 111 56 143 84
paint K cart 6E 111 84 143 112
paint N cart 6E 111 112 143 140
paint L cart 6E 111 112 125 140
paint 1 cart 6E 111 112 117 140
paint 1 cart 6E 111 140 143 168
paint 1 cart 6E 111 168 143 196
paint 2 cart 6E 24 84 58 110
paint 1 cart 6E 24 110 58 136
paint 2 cart 6E 24 136 58 162
paint 2 cart 6E 24 162 58 188
paint C cart 6E 143 0 169 34
paint C cart 6E 169 0 191 40
paint 1 cart 6E 191 0 211 44
paint L cart 6E 191 44 211 88
paint L cart 6E 191 88 211 132
paint 1 cart 6E 0 78 24 114
paint 1 cart 6E 0 114 24 150
paint 1 cart 6E 0 150 24 186
paint 2 cart 6E 191 132 211 174
paint 1 cart 6E 191 174 211 216
paint O cart 6E 169 40 191 78
paint 2 cart 6E 111 196 143 222
paint E cart 6E 111 222 143 248
paint 1 cart 6E 143 34 169 66
paint L cart 6E 143 66 169 98
paint L cart 6E 143 98 169 130
paint L cart 6E 143 130 169 162
paint O cart 6E 143 162 169 194
paint 1 cart 6E 143 194 169 226
paint 1 cart 6E 24 188 58 212
paint 1 cart 6E 24 212 58 236
paint 1 cart 6E 76 47 110 71
paint 1 cart 6E 76 71 110 95
paint 1 cart 6E 76 95 110 119
paint 2 cart 6E 76 119 110 143
paint 1 cart 6E 76 143 110 167
paint Q cart 6E 76 167 110 191
paint L cart 6E 76 167 91 191
paint 1 cart 6E 76 191 110 215
paint 1 cart 6E 191 216 211 256
paint 1 cart 6E 169 78 191 114
paint 1 cart 6E 169 114 191 150
paint 1 cart 6E 169 150 191 186
paint 1 cart 6E 143 226 169 256
paint 1 cart 6E 0 186 24 218
paint 1 cart 6E 0 218 24 250
paint O cart 6E 211 0 253 18
paint O cart 6E 211 18 253 36
paint O cart 6E 211 36 253 54
paint O cart 6E 211 54 253 72
paint 2 cart 6E 211 72 253 90
paint 2 cart 6E 211 90 253 108
paint 1 cart 6E 211 108 253 126
paint 2 cart 6E 211 126 253 144
paint 2 cart 6E 211 144 253 162
paint O cart 6E 211 162 253 180
paint O cart 6E 211 180 253 198
paint O cart 6E 211 198 253 216
paint 2 cart 6E 76 215 110 237
paint C cart 6E 169 186 191 220
paint L cart 6E 169 220 191 254
paint 2 cart 6E 76 26 111 47
paint C cart 6E 58 102 76 142
paint 1 cart 6E 58 142 76 182
paint 2 cart 6E 24 236 58 256
paint 2 cart 6E 211 216 253 232
paint O cart 6E 211 232 253 248
paint C cart 6E 58 182 76 218
paint L cart 6E 58 218 76 254
paint 1 cart 6E 76 237 110 255
paint 1 cart 6F 0 0 36 24
paint 1 cart 6F 0 24 36 48
paint 3 cart 6F 0 24 14 48
paint 1 cart 6F 0 48 36 72
paint 3 cart 6F 0 48 14 72
paint 1 cart 6F 36 0 66 28
paint E cart 6F 36 28 66 56
paint E cart 6F 36 56 66 84
paint Q cart 6F 36 84 66 112
paint L cart 6F 36 84 50 112
paint 1 cart 6F 36 112 66 140
paint 1 cart 6F 66 0 94 30
paint 1 cart 6F 66 30 94 60
paint 1 cart 6F 66 60 94 90
paint Q cart 6F 66 90 94 120
paint L cart 6F 66 90 80 120
paint L cart 6F 94 0 126 26
paint 2 cart 6F 94 26 126 52
paint 1 cart 6F 94 52 126 78
paint 2 cart 6F 94 78 126 104
paint 1 cart 6F 0 72 36 94
paint 1 cart 6F 0 94 36 116
paint 1 cart 6F 0 116 36 138
paint 1 cart 6F 0 138 36 160
paint 3 cart 6F 0 138 14 160
paint 1 cart 6F 0 160 36 182
paint 3 cart 6F 0 160 15 182
paint 1 cart 6F 0 182 36 204
paint 2 cart 6F 0 204 36 226
paint O cart 6F 66 120 94 148
paint 1 cart 6F 66 148 94 176
paint 1 cart 6F 66 176 94 204
paint Q cart 6F 36 140 66 166
paint L cart 6F 36 140 49 166
paint 1 cart 6F 36 166 66 192
paint 1 cart 6F 36 192 66 218
paint 1 cart 6F 36 218 66 244
paint N cart 6F 126 0 156 26
paint L cart 6F 126 0 139 26
paint 1 cart 6F 126 0 131 26
paint 1 cart 6F 126 26 156 52
paint O cart 6F 156 0 182 30
paint 1 cart 6F 156 30 182 60
paint 1 cart 6F 156 60 182 90
paint 1 cart 6F 156 90 182 120
paint 2 cart 6F 156 120 182 150
paint 1 cart 6F 94 104 126 128
paint 1 cart 6F 94 128 126 152
paint 1 cart 6F 94 152 126 176
paint E cart 6F 94 176 126 200
paint Q cart 6F 94 200 126 224
paint L cart 6F 94 200 109 224
paint O cart 6F 94 224 126 248
paint L cart 6F 182 0 214 24
paint 1 cart 6F 182 24 214 48
paint L cart 6F 182 48 214 72
paint 1 cart 6F 182 72 214 95
paint L cart 6F 66 204 94 230
paint L cart 6F 66 230 94 256
paint 1 cart 6F 156 150 182 178
paint 1 cart 6F 156 178 182 206
paint O cart 6F 214 168 254 186
paint 1 cart 6F 0 226 36 246
paint L cart 6F 126 52 156 76
paint 1 cart 6F 126 76 156 100
paint 1 cart 6F 126 100 156 124
paint C cart 6F 126 124 156 148
paint 1 cart 6F 126 148 156 172
paint N cart 6F 126 172 156 196
paint L cart 6F 126 172 138 196
paint 1 cart 6F 127 172 132 196
paint L cart 6F 126 196 156 220
paint L cart 6F 126 220 156 244
paint 2 cart 6F 182 95 214 117
paint 2 cart 6F 182 117 214 139
paint 2 cart 6F 182 139 214 161
paint 1 cart 6F 182 161 214 183
paint 1 cart 6F 182 183 214 205
paint 1 cart 6F 182 205 214 227
paint Q cart 6F 182 227 214 249
paint L cart 6F 182 227 197 249
paint 1 cart 6F 156 206 182 232
paint 1 cart 6F 214 0 256 16
paint O cart 6F 214 16 256 32
paint 2 cart 6F 214 32 256 48
paint 2 cart 6F 214 48 256 64
paint 2 cart 6F 214 64 256 80
paint O cart 6F 214 80 256 96
paint O cart 6F 214 96 256 112
paint 1 cart 6F 214 186 254 202
paint 1 cart 6F 214 202 254 218
paint 1 cart 6F 156 232 182 256
paint 2 cart 6F 214 112 256 126
paint 2 cart 6F 214 126 256 140
paint 2 cart 6F 214 140 256 154
paint O cart 6F 214 154 256 168
paint 2 cart 6F 214 218 254 232
paint 2 cart 6F 214 232 254 246
paint 1 cart 6F 36 244 66 256
paint 1 cart 6F 126 244 156 256
paint 1 cart 6F 0 246 30 256
paint 1 cart 6F 214 246 240 256
paint 1 cart 6F 240 246 252 256
paint L cart 0C 0 0 24 32
paint 1 cart 0C 0 32 24 64
paint 1 cart 0C 0 64 24 96
paint 1 cart 0C 24 0 44 38
paint 1 cart 0C 24 38 44 76
paint 1 cart 0C 24 76 44 114
paint N cart 0C 24 114 44 152
paint L cart 0C 24 114 33 152
paint 1 cart 0C 24 114 28 152
paint 1 cart 0C 44 0 78 22
paint 1 cart 0C 44 22 78 44
paint 3 cart 0C 44 22 58 44
paint 1 cart 0C 44 44 78 66
paint 1 cart 0C 44 66 78 88
paint 1 cart 0C 44 88 78 110
paint Q cart 0C 44 110 78 132
paint L cart 0C 44 110 60 132
paint 1 cart 0C 44 132 78 154
paint Q cart 0C 44 154 78 176
paint L cart 0C 44 154 61 176
paint Q cart 0C 44 176 78 198
paint L cart 0C 44 176 59 198
paint Q cart 0C 44 198 78 220
paint L cart 0C 44 198 59 220
paint N cart 0C 44 220 78 242
paint L cart 0C 44 220 59 242
paint 1 cart 0C 48 220 53 242
paint N cart 0C 78 0 112 22
paint L cart 0C 78 0 94 22
paint 1 cart 0C 79 0 85 22
paint N cart 0C 78 22 112 44
paint L cart 0C 78 22 94 44
paint 1 cart 0C 79 22 85 44
paint 1 cart 0C 78 44 112 66
paint 2 cart 0C 78 66 112 88
paint 1 cart 0C 78 88 112 110
paint 1 cart 0C 78 110 112 132
paint 3 cart 0C 78 110 92 132
paint 2 cart 0C 78 132 112 154
paint 1 cart 0C 78 154 112 176
paint Q cart 0C 78 176 112 198
paint L cart 0C 78 176 93 198
paint N cart 0C 78 198 112 220
paint L cart 0C 78 198 93 220
paint 1 cart 0C 78 198 84 220
paint 1 cart 0C 112 0 134 34
paint O cart 0C 134 0 162 26
paint 1 cart 0C 112 34 134 67
paint D cart 0C 162 0 198 20
paint N cart 0C 162 20 198 40
paint L cart 0C 162 20 173 40
paint 1 cart 0C 163 20 167 40
paint N cart 0C 162 40 198 60
paint L cart 0C 162 40 178 60
paint 1 cart 0C 163 40 169 60
paint N cart 0C 162 60 198 80
paint L cart 0C 162 60 177 80
paint 1 cart 0C 162 60 168 80
paint 1 cart 0C 162 80 198 100
paint 2 cart 0C 162 100 198 120
paint 1 cart 0C 162 120 198 140
paint 3 cart 0C 162 120 176 140
paint 2 cart 0C 162 140 198 160
paint 1 cart 0C 162 160 198 180
paint N cart 0C 162 180 198 200
paint L cart 0C 162 180 177 200
paint 1 cart 0C 162 180 168 200
paint N cart 0C 162 200 198 220
paint L cart 0C 162 200 177 220
paint 1 cart 0C 162 200 168 220
paint N cart 0C 162 220 198 240
paint L cart 0C 162 220 177 240
paint 1 cart 0C 162 220 168 240
paint L cart 0C 198 0 228 24
paint L cart 0C 198 24 228 48
paint L cart 0C 198 48 228 72
paint L cart 0C 198 72 228 96
paint L cart 0C 198 96 228 120
paint 1 cart 0C 198 120 228 144
paint 1 cart 0C 198 144 228 168
paint L cart 0C 198 168 228 192
paint L cart 0C 198 192 228 216
paint 1 cart 0C 0 96 24 126
paint 1 cart 0C 0 126 24 156
paint 1 cart 0C 0 156 24 186
paint 1 cart 0C 0 186 24 216
paint O cart 0C 0 216 24 246
paint 1 cart 0C 24 152 44 188
paint C cart 0C 24 188 44 224
paint 1 cart 0C 112 67 134 99
paint O cart 0C 112 99 134 131
paint 1 cart 0C 112 131 134 163
paint 2 cart 0C 78 220 112 240
paint Q cart 0C 134 26 162 50
paint L cart 0C 134 26 145 50
paint 1 cart 0C 134 50 162 74
paint L cart 0C 134 74 162 98
paint 1 cart 0C 198 216 228 238
paint 1 cart 0C 112 163 134 193
paint 1 cart 0C 112 193 134 223
paint 1 cart 0C 112 223 134 253
paint 1 cart 0C 24 224 44 256
paint 1 cart 0C 134 98 162 120
paint 1 cart 0C 134 120 162 142
paint 3 cart 0C 134 120 148 142
paint 1 cart 0C 134 142 162 164
paint N cart 0C 134 164 162 186
paint L cart 0C 134 164 143 186
paint 1 cart 0C 135 164 138 186
paint N cart 0C 134 186 162 208
paint L cart 0C 134 186 142 208
paint 1 cart 0C 134 186 137 208
paint Q cart 0C 134 208 162 230
paint L cart 0C 134 208 142 230
paint N cart 0C 134 230 162 252
paint L cart 0C 134 230 148 252
paint 1 cart 0C 135 230 140 252
paint 1 cart 0C 228 0 256 22
paint 1 cart 0C 228 22 256 44
paint L cart 0C 228 44 256 66
paint O cart 0C 162 240 198 256
paint 1 cart 0C 228 66 256 86
paint 1 cart 0C 228 86 256 106
paint 1 cart 0C 228 106 256 126
paint 1 cart 0C 228 126 256 146
paint 1 cart 0C 228 146 256 166
paint 1 cart 0C 228 166 256 186
paint 1 cart 0C 78 240 112 256
paint 1 cart 0C 198 238 228 256
paint 1 cart 0C 228 186 256 204
paint 1 cart 0C 228 204 256 222
paint L cart 0C 228 222 256 240
paint 2 cart 0C 44 242 78 256
paint 1 cart 0C 228 240 256 256
paint 1 cart 0C 0 246 24 256
paint 1 cart 0D 0 0 24 30
paint L cart 0D 0 30 24 60
paint L cart 0D 24 0 44 36
paint 1 cart 0D 24 36 44 72
paint L cart 0D 24 72 44 108
paint 1 cart 0D 24 108 44 144
paint 1 cart 0D 24 144 44 180
paint Q cart 0D 44 0 76 22
paint L cart 0D 44 0 54 22
paint Q cart 0D 44 22 76 44
paint L cart 0D 44 22 59 44
paint 1 cart 0D 44 44 76 66
paint Q cart 0D 44 66 76 88
paint L cart 0D 44 66 59 88
paint Q cart 0D 44 88 76 110
paint L cart 0D 44 88 59 110
paint Q cart 0D 44 110 76 132
paint L cart 0D 44 110 59 132
paint 1 cart 0D 44 132 76 154
paint N cart 0D 44 154 76 176
paint L cart 0D 44 154 59 176
paint 1 cart 0D 44 154 50 176
paint L cart 0D 44 176 76 198
paint N cart 0D 44 198 76 220
paint L cart 0D 44 198 58 220
paint 1 cart 0D 44 198 50 220
paint 1 cart 0D 76 0 90 50
paint L cart 0D 76 50 90 100
paint 1 cart 0D 90 0 113 30
paint 2 cart 0D 113 0 147 20
paint 2 cart 0D 113 20 147 40
paint 2 cart 0D 113 40 147 60
paint 2 cart 0D 113 60 147 80
paint O cart 0D 113 80 147 100
paint N cart 0D 113 100 147 120
paint L cart 0D 113 100 128 120
paint 1 cart 0D 113 100 119 120
paint 1 cart 0D 113 120 147 140
paint 1 cart 0D 113 140 147 160
paint 2 cart 0D 113 160 147 180
paint 1 cart 0D 113 180 147 200
paint 1 cart 0D 113 200 147 220
paint Q cart 0D 113 220 147 240
paint L cart 0D 113 220 128 240
paint Q cart 0D 147 0 181 20
paint L cart 0D 147 0 162 20
paint O cart 0D 147 20 181 40
paint N cart 0D 147 40 181 60
paint L cart 0D 147 40 164 60
paint 1 cart 0D 148 40 154 60
paint 1 cart 0D 24 180 44 214
paint 1 cart 0D 24 214 44 248
paint 1 cart 0D 181 0 201 34
paint L cart 0D 181 34 201 68
paint 1 cart 0D 181 68 201 102
paint O cart 0D 181 102 201 136
paint Q cart 0D 181 136 201 170
paint L cart 0D 181 136 190 170
paint L cart 0D 201 0 227 26
paint L cart 0D 201 26 227 52
paint Q cart 0D 44 220 76 241
paint L cart 0D 44 220 60 241
paint 1 cart 0D 0 60 24 88
paint 1 cart 0D 76 100 90 148
paint L cart 0D 90 30 112 60
paint 1 cart 0D 181 170 201 202
paint 1 cart 0D 201 52 227 76
paint 1 cart 0D 201 76 227 100
paint Q cart 0D 201 100 227 124
paint L cart 0D 201 100 209 124
paint L cart 0D 201 124 227 148
paint L cart 0D 201 148 227 172
paint 1 cart 0D 0 88 24 114
paint 1 cart 0D 0 114 24 140
paint 1 cart 0D 0 140 24 166
paint C cart 0D 0 166 24 192
paint 1 cart 0D 0 192 24 218
paint 1 cart 0D 0 218 24 244
paint 1 cart 0D 147 60 181 78
paint N cart 0D 147 78 181 96
paint L cart 0D 147 78 162 96
paint 1 cart 0D 147 78 153 96
paint 2 cart 0D 147 96 181 114
paint 2 cart 0D 147 114 181 132
paint Q cart 0D 147 132 181 150
paint L cart 0D 147 132 162 150
paint N cart 0D 147 150 181 168
paint L cart 0D 147 150 164 168
paint 1 cart 0D 148 150 154 168
paint 1 cart 0D 181 202 201 232
paint D cart 0D 76 148 90 190
paint Q cart 0D 201 172 227 194
paint L cart 0D 201 172 214 194
paint 2 cart 0D 201 194 227 216
paint 1 cart 0D 201 216 227 238
paint L cart 0D 90 60 112 86
paint L cart 0D 90 86 112 112
paint O cart 0D 90 112 112 138
paint O cart 0D 90 138 112 164
paint L cart 0D 90 164 112 190
paint 1 cart 0D 90 190 112 216
paint 2 cart 0D 113 240 147 256
paint 2 cart 0D 147 168 181 184
paint E cart 0D 147 184 181 200
paint Q cart 0D 147 200 181 216
paint L cart 0D 147 200 162 216
paint Q cart 0D 147 216 181 232
paint L cart 0D 147 216 162 232
paint O cart 0D 147 232 181 248
paint C cart 0D 90 216 112 240
paint Q cart 0D 227 0 255 18
paint L cart 0D 227 0 241 18
paint Q cart 0D 227 18 255 36
paint L cart 0D 227 18 238 36
paint 1 cart 0D 227 36 255 54
paint 1 cart 0D 227 54 255 72
paint 1 cart 0D 227 72 255 90
paint N cart 0D 227 90 255 108
paint L cart 0D 227 90 238 108
paint 1 cart 0D 227 90 232 108
paint N cart 0D 227 108 255 126
paint L cart 0D 227 108 238 126
paint 1 cart 0D 227 108 231 126
paint 1 cart 0D 181 232 201 256
paint L cart 0D 76 190 90 224
paint 1 cart 0D 201 238 227 256
paint Q cart 0D 44 241 76 255
paint L cart 0D 44 241 60 255
paint 1 cart 0D 227 126 255 142
paint 1 cart 0D 227 142 255 158
paint 1 cart 0D 227 158 255 174
paint 1 cart 0D 227 174 255 190
paint 1 cart 0D 227 190 255 206
paint 3 cart 0D 227 190 239 206
paint N cart 0D 227 206 255 222
paint L cart 0D 227 206 236 222
paint 1 cart 0D 227 206 231 222
paint Q cart 0D 227 222 255 238
paint L cart 0D 227 222 242 238
paint N cart 0D 227 238 255 254
paint L cart 0D 227 238 239 254
paint 1 cart 0D 228 238 232 254
paint 1 cart 0D 76 224 90 256
paint Q cart 0D 90 240 112 256
paint L cart 0D 90 240 103 256
paint N cart 0D 0 244 24 256
paint L cart 0D 0 244 14 256
paint 1 cart 0D 0 244 6 256
paint 1 cart 0E 0 0 30 22
paint 1 cart 0E 0 22 30 44
paint Q cart 0E 0 44 30 66
paint L cart 0E 0 44 14 66
paint L cart 0E 0 66 30 88
paint L cart 0E 0 88 30 110
paint 2 cart 0E 30 0 66 18
paint 1 cart 0E 30 18 66 36
paint 1 cart 0E 30 36 66 54
paint 1 cart 0E 30 54 66 72
paint 1 cart 0E 30 72 66 90
paint 1 cart 0E 30 90 66 108
paint 1 cart 0E 30 108 66 126
paint 1 cart 0E 30 126 66 144
paint 1 cart 0E 30 144 66 162
paint 1 cart 0E 30 162 66 180
paint N cart 0E 30 180 66 198
paint L cart 0E 30 180 45 198
paint 1 cart 0E 30 180 36 198
paint L cart 0E 66 0 84 36
paint 1 cart 0E 84 0 116 20
paint C cart 0E 84 20 116 40
paint C cart 0E 84 40 116 60
paint C cart 0E 84 60 116 80
paint Q cart 0E 84 80 116 100
paint L cart 0E 84 80 99 100
paint N cart 0E 84 100 116 120
paint L cart 0E 84 100 100 120
paint 1 cart 0E 85 100 91 120
paint 2 cart 0E 84 120 116 140
paint 1 cart 0E 84 140 116 160
paint 1 cart 0E 84 160 116 180
paint 1 cart 0E 84 180 116 200
paint O cart 0E 66 36 84 70
paint O cart 0E 66 70 84 104
paint 1 cart 0E 116 0 132 38
paint L cart 0E 116 38 132 76
paint L cart 0E 116 76 132 114
paint N cart 0E 116 114 132 152
paint 1 cart 0E 0 110 30 130
paint C cart 0E 0 130 30 150
paint N cart 0E 0 150 30 170
paint L cart 0E 0 150 8 170
paint 1 cart 0E 0 150 3 170
paint Q cart 0E 0 170 30 190
paint L cart 0E 0 170 8 190
paint N cart 0E 0 190 30 210
paint L cart 0E 0 190 15 210
paint 1 cart 0E 1 190 7 210
paint 1 cart 0E 0 210 30 230
paint Q cart 0E 0 230 30 250
paint L cart 0E 0 230 13 250
paint 1 cart 0E 132 0 162 20
paint 1 cart 0E 132 20 162 40
paint 1 cart 0E 132 40 162 60
paint 1 cart 0E 132 60 162 80
paint 1 cart 0E 162 0 182 30
paint L cart 0E 162 30 182 60
paint 1 cart 0E 162 60 182 90
paint 1 cart 0E 162 90 182 120
paint S cart 0E 182 0 192 58
paint O cart 0E 30 198 66 214
paint N cart 0E 30 214 66 230
paint L cart 0E 30 214 46 230
paint 1 cart 0E 31 214 37 230
paint N cart 0E 30 230 66 246
paint L cart 0E 30 230 46 246
paint 1 cart 0E 31 230 37 246
paint O cart 0E 192 0 228 16
paint 2 cart 0E 192 16 228 32
paint 1 cart 0E 192 32 228 48
paint 1 cart 0E 192 48 228 64
paint 2 cart 0E 192 64 228 80
paint N cart 0E 192 80 228 96
paint L cart 0E 192 80 208 96
paint 1 cart 0E 193 80 199 96
paint 1 cart 0E 84 200 116 218
paint 1 cart 0E 84 218 116 236
paint Q cart 0E 84 236 116 254
paint L cart 0E 84 236 100 254
paint 1 cart 0E 66 104 84 136
paint C cart 0E 66 136 84 168
paint L cart 0E 116 152 132 188
paint 1 cart 0E 162 120 182 148
paint 1 cart 0E 162 148 182 176
paint L cart 0E 162 176 182 204
paint O cart 0E 162 204 182 232
paint 1 cart 0E 192 166 226 182
paint O cart 0E 192 182 226 198
paint O cart 0E 192 198 226 214
paint O cart 0E 192 214 226 230
paint O cart 0E 192 230 226 246
paint L cart 0E 116 188 132 222
paint C cart 0E 116 222 132 256
paint 1 cart 0E 132 80 162 98
paint 1 cart 0E 132 98 162 116
paint 1 cart 0E 132 116 162 134
paint 1 cart 0E 132 134 162 152
paint Q cart 0E 132 152 162 170
paint L cart 0E 132 152 144 170
paint N cart 0E 132 170 162 188
paint L cart 0E 132 170 145 188
paint 1 cart 0E 132 170 137 188
paint L cart 0E 132 188 162 206
paint L cart 0E 132 206 162 224
paint 1 cart 0E 132 224 162 242
paint 1 cart 0E 66 168 84 198
paint 1 cart 0E 66 198 84 228
paint S cart 0E 182 58 192 110
paint 1 cart 0E 192 96 228 110
paint 1 cart 0E 192 110 228 124
paint 1 cart 0E 192 124 228 138
paint 2 cart 0E 192 138 228 152
paint 2 cart 0E 192 152 228 166
paint 1 cart 0E 66 228 84 256
paint 1 cart 0E 162 232 182 256
paint 1 cart 0E 228 0 256 16
paint 3 cart 0E 228 0 238 16
paint 1 cart 0E 228 16 256 32
paint 1 cart 0E 228 32 256 48
paint 3 cart 0E 228 32 239 48
paint Q cart 0E 228 48 256 64
paint L cart 0E 228 48 238 64
paint 1 cart 0E 228 64 256 80
paint 1 cart 0E 228 80 256 96
paint N cart 0E 228 96 256 112
paint L cart 0E 228 96 239 112
paint 1 cart 0E 228 96 232 112
paint N cart 0E 228 112 256 128
paint L cart 0E 228 112 239 128
paint 1 cart 0E 228 112 233 128
paint L cart 0E 182 110 192 154
paint L cart 0E 182 154 192 198
paint 1 cart 0E 132 242 162 256
paint 1 cart 0E 228 128 256 142
paint 1 cart 0E 228 142 256 156
paint 1 cart 0E 228 156 256 170
paint 1 cart 0E 228 170 256 184
paint 1 cart 0E 228 184 256 198
paint D cart 0E 228 198 256 212
paint L cart 0E 228 212 256 226
paint 1 cart 0E 228 226 256 240
paint Q cart 0E 228 240 256 254
paint L cart 0E 228 240 242 254
paint L cart 0E 182 198 192 236
paint 1 cart 0E 30 246 54 256
paint 1 cart 0E 192 246 216 256
paint C cart 0E 182 236 192 256
paint C cart 0E 216 246 226 256
paint L cart 0E 54 246 66 256
paint 1 cart 0F 0 0 32 18
paint N cart 0F 0 18 32 36
paint L cart 0F 0 18 17 36
paint 1 cart 0F 1 18 7 36
paint 1 cart 0F 32 0 56 24
paint C cart 0F 32 24 56 48
paint C cart 0F 32 48 56 72
paint 1 cart 0F 32 72 56 96
paint 1 cart 0F 32 96 56 120
paint 1 cart 0F 32 120 56 144
paint Q cart 0F 56 0 82 22
paint L cart 0F 56 0 71 22
paint N cart 0F 56 22 82 44
paint L cart 0F 56 22 71 44
paint 1 cart 0F 56 22 62 44
paint 1 cart 0F 56 44 82 66
paint 1 cart 0F 56 66 82 88
paint 1 cart 0F 56 88 82 110
paint L cart 0F 56 110 82 132
paint 2 cart 0F 82 0 122 14
paint 1 cart 0F 82 14 122 28
paint 1 cart 0F 82 28 102 56
paint 1 cart 0F 82 56 102 84
paint 1 cart 0F 82 84 102 112
paint 1 cart 0F 82 112 102 140
paint O cart 0F 122 0 156 16
paint O cart 0F 122 16 156 32
paint O cart 0F 122 32 156 48
paint 1 cart 0F 122 48 156 64
paint 1 cart 0F 122 64 156 80
paint 2 cart 0F 122 80 156 96
paint Q cart 0F 122 96 156 112
paint L cart 0F 122 96 137 112
paint Q cart 0F 122 112 156 128
paint L cart 0F 122 112 137 128
paint O cart 0F 122 128 156 144
paint O cart 0F 122 144 156 160
paint O cart 0F 122 160 156 176
paint O cart 0F 122 176 156 192
paint Q cart 0F 156 0 172 34
paint 1 cart 0F 0 140 30 158
paint 1 cart 0F 0 158 30 176
paint N cart 0F 0 176 30 194
paint L cart 0F 0 176 15 194
paint 1 cart 0F 0 176 6 194
paint 1 cart 0F 172 0 190 30
paint 1 cart 0F 172 30 190 60
paint 1 cart 0F 172 60 190 90
paint 1 cart 0F 172 90 190 120
paint 1 cart 0F 172 120 190 150
paint C cart 0F 172 150 190 180
paint L cart 0F 172 180 190 210
paint L cart 0F 172 210 190 240
paint L cart 0F 190 0 208 30
paint L cart 0F 190 30 208 60
paint L cart 0F 190 60 208 90
paint 1 cart 0F 32 144 56 166
paint Q cart 0F 32 166 56 188
paint L cart 0F 32 166 42 188
paint 1 cart 0F 32 188 56 210
paint 1 cart 0F 32 210 56 232
paint N cart 0F 32 232 56 254
paint L cart 0F 32 232 43 254
paint 1 cart 0F 34 232 38 254
paint 1 cart 0F 208 0 232 22
paint L cart 0F 208 22 232 44
paint 1 cart 0F 208 44 232 66
paint 1 cart 0F 208 66 232 88
paint 1 cart 0F 208 88 232 110
paint L cart 0F 208 110 232 132
paint N cart 0F 208 132 232 154
paint L cart 0F 208 132 219 154
paint 1 cart 0F 209 132 213 154
paint 1 cart 0F 190 90 208 119
paint 1 cart 0F 56 132 82 152
paint 1 cart 0F 56 152 82 172
paint 1 cart 0F 56 172 82 192
paint 1 cart 0F 56 192 82 212
paint 1 cart 0F 56 212 82 232
paint Q cart 0F 56 232 82 252
paint L cart 0F 56 232 65 252
paint C cart 0F 82 140 102 166
paint O cart 0F 82 166 102 192
paint L cart 0F 82 192 102 218
paint 1 cart 0F 82 218 102 244
paint 1 cart 0F 102 28 122 54
paint Q cart 0F 0 36 32 52
paint L cart 0F 0 36 15 52
paint N cart 0F 0 52 32 68
paint L cart 0F 0 52 16 68
paint 1 cart 0F 0 52 6 68
paint 1 cart 0F 0 68 32 84
paint Q cart 0F 0 84 32 100
paint L cart 0F 0 84 16 100
paint N cart 0F 0 100 32 116
paint L cart 0F 0 100 15 116
paint 1 cart 0F 0 100 6 116
paint L cart 0F 156 34 172 66
paint 1 cart 0F 190 119 208 147
paint 1 cart 0F 190 147 208 175
paint L cart 0F 190 175 208 203
paint 1 cart 0F 190 203 208 231
paint 1 cart 0F 0 194 30 210
paint 3 cart 0F 0 194 13 210
paint L cart 0F 0 210 30 226
paint 1 cart 0F 0 226 30 242
paint N cart 0F 208 154 232 174
paint L cart 0F 208 154 221 174
paint 1 cart 0F 208 154 213 174
paint Q cart 0F 208 174 232 194
paint L cart 0F 208 174 222 194
paint 1 cart 0F 208 194 232 214
paint 1 cart 0F 208 214 232 234
paint 1 cart 0F 208 234 232 254
paint 1 cart 0F 232 0 256 20
paint L cart 0F 232 20 256 40
paint 1 cart 0F 232 40 256 60
paint 1 cart 0F 232 60 256 80
paint 1 cart 0F 102 54 122 78
paint 1 cart 0F 102 78 122 102
paint 1 cart 0F 102 102 122 126
paint 1 cart 0F 102 126 122 150
paint O cart 0F 156 66 172 96
paint 1 cart 0F 156 96 172 126
paint 1 cart 0F 156 126 172 156
paint 1 cart 0F 156 156 172 186
paint L cart 0F 156 186 172 216
paint 1 cart 0F 156 216 172 246
paint 2 cart 0F 122 192 156 206
paint 2 cart 0F 122 206 156 220
paint 2 cart 0F 122 220 156 234
paint O cart 0F 122 234 156 248
paint 1 cart 0F 102 150 122 172
paint 1 cart 0F 102 172 122 194
paint 1 cart 0F 102 194 122 216
paint 1 cart 0F 102 216 122 238
paint 1 cart 0F 232 80 256 98
paint 1 cart 0F 232 98 256 116
paint 1 cart 0F 232 116 256 134
paint 1 cart 0F 232 134 256 152
paint 1 cart 0F 232 152 256 170
paint 1 cart 0F 232 170 256 188
paint 1 cart 0F 232 188 256 206
paint 1 cart 0F 232 206 256 224
paint 1 cart 0F 232 224 256 242
paint 1 cart 0F 190 231 208 255
paint 1 cart 0F 0 242 30 256
paint 1 cart 0F 0 116 32 128
paint 1 cart 0F 0 128 32 140
paint 2 cart 0F 102 238 122 256
paint N cart 0F 232 242 256 256
paint L cart 0F 232 242 247 256
paint 1 cart 0F 233 242 239 256
paint L cart 0F 172 240 190 256
paint 1 cart 0F 82 244 102 256
paint C cart 10 0 0 22 24
paint O cart 10 0 24 22 48
paint L cart 10 22 0 34 44
paint L cart 10 34 0 60 20
paint 1 cart 10 34 20 60 40
paint 1 cart 10 34 40 60 60
paint N cart 10 34 60 60 80
paint L cart 10 34 60 43 80
paint 1 cart 10 34 60 38 80
paint 1 cart 10 60 0 78 28
paint L cart 10 78 0 103 20
paint 1 cart 10 0 48 22 70
paint K cart 10 0 70 22 92
paint Q cart 10 0 92 22 114
paint L cart 10 0 92 8 114
paint Q cart 10 0 114 22 136
paint L cart 10 0 114 16 136
paint 1 cart 10 0 136 22 158
paint L cart 10 0 158 22 180
paint L cart 10 0 180 22 202
paint 1 cart 10 0 202 22 224
paint Q cart 10 0 224 22 246
paint L cart 10 0 224 10 246
paint N cart 10 103 0 125 22
paint L cart 10 103 0 118 22
paint 1 cart 10 103 0 109 22
paint L cart 10 103 22 125 44
paint 1 cart 10 125 0 155 16
paint 1 cart 10 125 16 155 32
paint 3 cart 10 125 16 137 32
paint 1 cart 10 125 32 155 48
paint 1 cart 10 125 48 155 64
paint 3 cart 10 125 48 137 64
paint N cart 10 125 64 155 80
paint L cart 10 125 64 135 80
paint 1 cart 10 125 64 129 80
paint L cart 10 22 44 34 84
paint O cart 10 155 0 189 14
paint 2 cart 10 155 14 189 28
paint 2 cart 10 155 28 189 42
paint 2 cart 10 155 42 189 56
paint 2 cart 10 155 56 189 70
paint 1 cart 10 34 80 60 98
paint 1 cart 10 34 98 60 116
paint 1 cart 10 34 116 60 134
paint 1 cart 10 34 134 60 152
paint C cart 10 34 152 60 170
paint Q cart 10 34 170 60 188
paint L cart 10 34 170 45 188
paint 1 cart 10 34 188 60 206
paint 3 cart 10 34 188 44 206
paint Q cart 10 34 206 60 224
paint L cart 10 34 206 45 224
paint Q cart 10 34 224 60 242
paint L cart 10 34 224 46 242
paint N cart 10 189 0 215 18
paint L cart 10 189 0 201 18
paint 1 cart 10 190 0 194 18
paint L cart 10 189 18 215 36
paint 1 cart 10 189 36 215 54
paint 1 cart 10 189 54 215 72
paint 1 cart 10 189 72 215 90
paint 3 cart 10 189 72 200 90
paint Q cart 10 189 90 215 108
paint L cart 10 189 90 200 108
paint Q cart 10 189 108 215 126
paint L cart 10 189 108 203 126
paint 1 cart 10 60 28 78 54
paint 1 cart 10 60 54 78 80
paint 1 cart 10 60 80 78 106
paint 1 cart 10 60 106 78 132
paint 1 cart 10 60 132 78 158
paint 1 cart 10 22 84 34 122
paint 1 cart 10 22 122 34 160
paint 1 cart 10 78 20 103 38
paint 1 cart 10 215 0 231 28
paint 1 cart 10 215 28 231 56
paint 1 cart 10 215 56 231 84
paint L cart 10 215 84 231 112
paint 1 cart 10 215 112 231 140
paint 1 cart 10 215 140 231 168
paint O cart 10 155 84 189 97
paint 1 cart 10 103 44 125 64
paint 1 cart 10 103 64 125 84
paint 1 cart 10 103 84 125 104
paint Q cart 10 103 104 125 124
paint L cart 10 103 104 112 124
paint 1 cart 10 103 124 125 144
paint 1 cart 10 103 144 125 164
paint L cart 10 103 164 125 184
paint L cart 10 103 184 125 204
paint 1 cart 10 103 204 125 224
paint N cart 10 78 49 102 67
paint L cart 10 78 49 89 67
paint 1 cart 10 79 49 83 67
paint L cart 10 78 67 102 85
paint L cart 10 78 85 102 103
paint L cart 10 78 103 102 121
paint L cart 10 78 121 102 139
paint L cart 10 78 139 102 157
paint L cart 10 78 157 102 175
paint L cart 10 78 175 102 193
paint L cart 10 78 193 102 211
paint L cart 10 78 211 102 229
paint 1 cart 10 60 158 78 182
paint L cart 10 60 182 78 206
paint L cart 10 60 206 78 230
paint 1 cart 10 125 80 155 94
paint 1 cart 10 125 94 155 108
paint C cart 10 125 108 155 122
paint 1 cart 10 125 122 155 136
paint 1 cart 10 125 136 155 150
paint 1 cart 10 125 150 155 164
paint 1 cart 10 189 126 215 142
paint 1 cart 10 189 142 215 158
paint 1 cart 10 189 158 215 174
paint 1 cart 10 189 174 215 190
paint C cart 10 189 190 215 206
paint Q cart 10 189 206 215 222
paint L cart 10 189 206 200 222
paint Q cart 10 189 222 215 238
paint L cart 10 189 222 200 238
paint Q cart 10 189 238 215 254
paint L cart 10 189 238 200 254
paint L cart 10 215 168 231 194
paint 2 cart 10 215 194 231 220
paint 1 cart 10 215 220 231 246
paint 2 cart 10 155 97 189 109
paint O cart 10 155 109 189 121
paint O cart 10 155 121 189 133
paint 2 cart 10 155 133 189 145
paint 2 cart 10 155 145 189 157
paint 2 cart 10 155 157 189 169
paint 2 cart 10 155 169 189 181
paint 2 cart 10 155 181 189 193
paint 2 cart 10 155 193 189 205
paint O cart 10 155 205 189 217
paint O cart 10 155 217 189 229
paint O cart 10 155 229 189 241
paint 1 cart 10 103 224 125 242
paint L cart 10 60 230 78 252
paint 1 cart 10 125 164 153 178
paint 1 cart 10 125 178 153 192
paint 3 cart 10 125 178 138 192
paint 1 cart 10 125 192 153 206
paint 3 cart 10 125 192 139 206
paint 1 cart 10 125 206 153 220
paint 3 cart 10 125 206 137 220
paint N cart 10 78 229 102 245
paint L cart 10 78 229 89 245
paint 1 cart 10 78 229 82 245
paint N cart 10 231 0 255 16
paint L cart 10 231 0 245 16
paint 1 cart 10 231 0 237 16
paint 1 cart 10 231 16 255 32
paint Q cart 10 231 32 255 48
paint L cart 10 231 32 245 48
paint Q cart 10 231 48 255 64
paint L cart 10 231 48 242 64
paint Q cart 10 231 64 255 80
paint L cart 10 231 64 242 80
paint 1 cart 10 231 80 255 96
paint 1 cart 10 231 96 255 112
paint N cart 10 231 112 255 128
paint L cart 10 231 112 241 128
paint 1 cart 10 231 112 235 128
paint L cart 10 231 128 255 144
paint Q cart 10 231 144 255 160
paint L cart 10 231 144 241 160
paint 1 cart 10 231 160 255 176
paint 3 cart 10 231 160 240 176
paint Q cart 10 231 176 255 192
paint L cart 10 231 176 240 192
paint 1 cart 10 231 192 255 208
paint 3 cart 10 231 192 241 208
paint Q cart 10 231 208 255 224
paint L cart 10 231 208 242 224
paint 1 cart 10 231 224 255 240
paint Q cart 10 231 240 255 256
paint L cart 10 231 240 245 256
paint 1 cart 10 22 160 34 192
paint L cart 10 22 192 34 224
paint N cart 10 34 242 60 256
paint L cart 10 34 242 45 256
paint 1 cart 10 34 242 38 256
paint Q cart 10 155 241 181 255
paint L cart 10 155 241 166 255
paint 1 cart 10 125 220 153 232
paint 3 cart 10 125 220 137 232
paint 1 cart 10 125 232 153 244
paint 1 cart 10 125 244 153 256
paint 3 cart 10 125 244 137 256
paint C cart 10 22 224 34 252
paint 1 cart 10 103 242 125 256
paint 1 cart 10 78 38 103 49
paint 1 cart 10 0 246 22 256
paint 1 cart 10 78 245 100 255
paint 3 cart 10 78 245 87 255
paint L cart 11 0 0 14 32
paint L cart 11 0 32 14 64
paint L cart 11 0 64 14 96
paint L cart 11 0 96 14 128
paint L cart 11 0 128 14 160
paint 1 cart 11 14 0 34 22
paint 1 cart 11 14 22 34 44
paint L cart 11 34 0 53 23
paint 1 cart 11 0 160 14 190
paint C cart 11 0 190 14 220
paint Q cart 11 53 0 79 16
paint L cart 11 53 0 64 16
paint N cart 11 53 16 79 32
paint L cart 11 53 16 67 32
paint 1 cart 11 54 16 59 32
paint 1 cart 11 53 32 79 48
paint 3 cart 11 53 32 64 48
paint 1 cart 11 53 48 79 64
paint 3 cart 11 53 48 64 64
paint Q cart 11 53 64 79 80
paint L cart 11 53 64 64 80
paint 1 cart 11 53 80 79 96
paint 1 cart 11 79 0 95 26
paint Q cart 11 79 26 95 52
paint L cart 11 79 52 95 78
paint L cart 11 79 78 95 104
paint N cart 11 79 104 95 130
paint 1 cart 11 79 130 95 156
paint 1 cart 11 14 44 34 64
paint 1 cart 11 14 64 34 84
paint 1 cart 11 14 84 34 104
paint 1 cart 11 14 104 34 124
paint 1 cart 11 14 124 34 144
paint 1 cart 11 14 144 34 164
paint Q cart 11 14 164 34 184
paint L cart 11 14 164 27 184
paint 1 cart 11 14 184 34 204
paint N cart 11 14 204 34 224
paint L cart 11 14 204 28 224
paint 1 cart 11 15 204 20 224
paint 1 cart 11 95 0 117 18
paint 1 cart 11 95 18 117 36
paint 1 cart 11 95 36 117 54
paint N cart 11 95 54 117 72
paint L cart 11 95 54 104 72
paint 1 cart 11 95 54 99 72
paint Q cart 11 95 72 117 90
paint L cart 11 95 72 105 90
paint 1 cart 11 95 90 117 108
paint 1 cart 11 95 108 117 126
paint 1 cart 11 95 126 117 144
paint 1 cart 11 95 144 117 162
paint 1 cart 11 95 162 117 180
paint C cart 11 34 32 52 54
paint 1 cart 11 34 54 52 76
paint 3 cart 11 34 54 48 76
paint 1 cart 11 34 76 52 98
paint 1 cart 11 34 98 52 120
paint C cart 11 0 220 14 248
paint O cart 11 117 0 131 28
paint N cart 11 131 0 155 16
paint L cart 11 131 0 141 16
paint 1 cart 11 131 0 135 16
paint N cart 11 131 16 155 32
paint L cart 11 131 16 144 32
paint 1 cart 11 131 16 136 32
paint N cart 11 131 32 155 48
paint L cart 11 131 32 145 48
paint 1 cart 11 131 32 137 48
paint Q cart 11 131 48 155 64
paint L cart 11 131 48 145 64
paint Q cart 11 131 64 155 80
paint L cart 11 131 64 145 80
paint 1 cart 11 131 80 155 96
paint 1 cart 11 79 156 95 180
paint 1 cart 11 79 180 95 204
paint L cart 11 79 204 95 228
paint L cart 11 79 228 95 252
paint L cart 11 155 0 171 24
paint Q cart 11 53 96 79 110
paint L cart 11 53 96 64 110
paint 1 cart 11 53 110 79 124
paint N cart 11 53 124 79 138
paint L cart 11 53 124 64 138
paint 1 cart 11 53 124 57 138
paint N cart 11 53 138 79 152
paint L cart 11 53 138 66 152
paint 1 cart 11 53 138 58 152
paint N cart 11 53 152 79 166
paint L cart 11 53 152 64 166
paint 1 cart 11 53 152 57 166
paint N cart 11 53 166 79 180
paint L cart 11 53 166 64 180
paint 1 cart 11 53 166 57 180
paint 1 cart 11 53 180 79 194
paint N cart 11 53 194 79 208
paint L cart 11 53 194 64 208
paint 1 cart 11 53 194 58 208
paint N cart 11 53 208 79 222
paint L cart 11 53 208 64 222
paint 1 cart 11 53 208 57 222
paint N cart 11 53 222 79 236
paint L cart 11 53 222 64 236
paint 1 cart 11 53 222 57 236
paint N cart 11 53 236 79 250
paint L cart 11 53 236 67 250
paint 1 cart 11 53 236 59 250
paint C cart 11 117 28 131 54
paint 1 cart 11 117 54 131 80
paint L cart 11 117 80 131 106
paint N cart 11 131 96 155 111
paint L cart 11 131 96 140 111
paint 1 cart 11 131 96 135 111
paint J cart 11 14 224 34 242
paint 1 cart 11 171 0 191 18
paint J cart 11 171 18 191 36
paint 1 cart 11 171 36 191 54
paint J cart 11 171 54 191 72
paint 1 cart 11 171 72 191 90
paint J cart 11 171 90 191 108
paint 1 cart 11 171 108 191 126
paint 1 cart 11 171 126 191 144
paint 1 cart 11 171 144 191 162
paint 1 cart 11 171 162 191 180
paint 1 cart 11 171 180 191 198
paint L cart 11 34 120 52 140
paint E cart 11 34 140 52 160
paint Q cart 11 34 160 52 180
paint Q cart 11 34 180 52 200
paint L cart 11 34 180 50 200
paint 1 cart 11 34 200 52 220
paint L cart 11 34 220 52 240
paint 1 cart 11 191 0 209 20
paint N cart 11 191 20 209 40
paint L cart 11 191 20 207 40
paint 1 cart 11 192 20 198 40
paint 1 cart 11 95 180 117 196
paint Q cart 11 95 196 117 212
paint L cart 11 95 196 106 212
paint Q cart 11 95 212 117 228
paint L cart 11 95 212 105 228
paint 1 cart 11 95 228 117 244
paint 1 cart 11 209 0 231 16
paint Q cart 11 209 16 231 32
paint L cart 11 209 16 219 32
paint 1 cart 11 209 32 231 48
paint N cart 11 209 48 231 64
paint L cart 11 209 48 218 64
paint 1 cart 11 209 48 213 64
paint 1 cart 11 209 64 231 80
paint 1 cart 11 155 24 171 46
paint 1 cart 11 155 46 171 68
paint 1 cart 11 155 68 171 90
paint 1 cart 11 155 90 171 112
paint 1 cart 11 155 112 171 134
paint 1 cart 11 155 134 171 156
paint L cart 11 155 156 171 178
paint 1 cart 11 155 178 171 200
paint L cart 11 155 200 171 222
paint 1 cart 11 155 222 171 244
paint N cart 11 131 111 155 125
paint L cart 11 131 111 146 125
paint 1 cart 11 131 111 137 125
paint 1 cart 11 131 125 155 139
paint 1 cart 11 131 139 155 153
paint 1 cart 11 131 153 155 167
paint 3 cart 11 131 153 139 167
paint 1 cart 11 131 167 155 181
paint 3 cart 11 131 167 140 181
paint N cart 11 131 181 155 195
paint L cart 11 131 181 142 195
paint 1 cart 11 132 181 136 195
paint N cart 11 131 195 155 209
paint L cart 11 131 195 145 209
paint 1 cart 11 131 195 137 209
paint 1 cart 11 131 209 155 223
paint 1 cart 11 131 223 155 237
paint Q cart 11 131 237 155 251
paint L cart 11 131 237 142 251
paint 1 cart 11 231 0 255 14
paint 1 cart 11 231 14 255 28
paint N cart 11 231 28 255 42
paint L cart 11 231 28 246 42
paint 1 cart 11 231 28 237 42
paint L cart 11 231 42 255 56
paint L cart 11 231 56 255 70
paint N cart 11 231 70 255 84
paint L cart 11 231 70 242 84
paint 1 cart 11 231 70 235 84
paint N cart 11 231 84 255 98
paint L cart 11 231 84 245 98
paint 1 cart 11 231 84 237 98
paint N cart 11 231 98 255 112
paint L cart 11 231 98 241 112
paint 1 cart 11 231 98 235 112
paint 1 cart 11 117 106 131 130
paint 1 cart 11 117 130 131 154
paint 1 cart 11 117 154 131 178
paint 1 cart 11 117 178 131 202
paint L cart 11 117 202 131 226
paint L cart 11 117 226 131 250
paint 1 cart 11 191 40 209 58
paint C cart 11 191 58 209 76
paint C cart 11 191 76 209 94
paint L cart 11 191 94 209 112
paint Q cart 11 171 198 191 214
paint L cart 11 171 198 185 214
paint N cart 11 171 214 191 230
paint 1 cart 11 171 230 191 246
paint 3 cart 11 171 230 178 246
paint 1 cart 11 209 80 231 94
paint 3 cart 11 209 80 217 94
paint Q cart 11 209 94 231 108
paint L cart 11 209 94 219 108
paint Q cart 11 209 108 231 122
paint L cart 11 209 108 217 122
paint Q cart 11 209 122 231 136
paint L cart 11 209 122 219 136
paint 1 cart 11 209 136 231 150
paint 3 cart 11 209 136 218 150
paint Q cart 11 209 150 231 164
paint L cart 11 209 150 220 164
paint N cart 11 209 164 231 178
paint L cart 11 209 164 218 178
paint 1 cart 11 209 164 213 178
paint 1 cart 11 209 178 231 192
paint N cart 11 209 192 231 206
paint L cart 11 209 192 219 206
paint 1 cart 11 210 192 214 206
paint N cart 11 209 206 231 220
paint L cart 11 209 206 219 220
paint 1 cart 11 210 206 214 220
paint 1 cart 11 209 220 231 234
paint 3 cart 11 209 220 218 234
paint 1 cart 11 209 234 231 248
paint 3 cart 11 209 234 217 248
paint N cart 11 231 112 255 124
paint L cart 11 231 112 246 124
paint 1 cart 11 231 112 237 124
paint Q cart 11 231 124 255 136
paint L cart 11 231 124 245 136
paint Q cart 11 231 136 255 148
paint L cart 11 231 136 245 148
paint Q cart 11 231 148 255 160
paint L cart 11 231 148 246 160
paint 1 cart 11 231 160 255 172
paint Q cart 11 231 172 255 184
paint L cart 11 231 172 246 184
paint N cart 11 231 184 255 196
paint L cart 11 231 184 240 196
paint 1 cart 11 232 184 235 196
paint 1 cart 11 231 196 255 208
paint 3 cart 11 231 196 240 208
paint 1 cart 11 231 208 255 220
paint 1 cart 11 231 220 255 232
paint 3 cart 11 231 220 240 232
paint L cart 11 231 232 255 244
paint N cart 11 34 240 52 256
paint L cart 11 34 240 48 256
paint 1 cart 11 34 240 40 256
paint Q cart 11 191 112 209 128
paint L cart 11 191 112 205 128
paint 1 cart 11 191 128 209 144
paint K cart 11 191 144 209 160
paint Q cart 11 191 160 209 176
paint Q cart 11 191 176 209 192
paint L cart 11 191 176 199 192
paint N cart 11 191 192 209 208
paint L cart 11 191 192 200 208
paint 1 cart 11 192 192 195 208
paint N cart 11 191 208 209 224
paint L cart 11 191 208 199 224
paint 1 cart 11 191 208 194 224
paint 1 cart 11 191 224 209 240
paint 1 cart 11 191 240 209 256
paint 1 cart 11 14 242 34 256
paint 1 cart 11 95 244 117 256
paint 3 cart 11 95 244 104 256
paint N cart 11 231 244 253 256
paint L cart 11 231 244 241 256
paint 1 cart 11 231 244 235 256
paint 1 cart 11 171 246 191 256
paint 1 cart 11 155 244 171 256
paint N cart 11 34 23 53 32
paint L cart 11 34 23 43 32
paint 1 cart 11 34 23 38 32
paint 1 cart 12 0 0 16 22
paint 1 cart 12 0 22 16 44
paint L cart 12 16 0 30 24
paint N cart 12 30 0 42 28
paint 1 cart 12 42 0 62 16
paint 1 cart 12 42 16 62 32
paint 1 cart 12 42 32 62 48
paint 1 cart 12 42 48 62 64
paint L cart 12 0 44 16 64
paint 1 cart 12 0 64 16 84
paint Q cart 12 62 0 88 12
paint L cart 12 62 0 75 12
paint Q cart 12 62 12 88 24
paint L cart 12 62 12 73 24
paint Q cart 12 62 24 88 36
paint L cart 12 62 24 73 36
paint N cart 12 62 36 88 48
paint L cart 12 62 36 73 48
paint 1 cart 12 62 36 66 48
paint Q cart 12 62 48 88 60
paint L cart 12 62 48 73 60
paint Q cart 12 62 60 88 72
paint L cart 12 62 60 73 72
paint N cart 12 62 72 88 84
paint L cart 12 62 72 73 84
paint 1 cart 12 62 72 66 84
paint N cart 12 62 84 88 96
paint L cart 12 62 84 73 96
paint 1 cart 12 62 84 66 96
paint L cart 12 30 28 42 54
paint 1 cart 12 30 54 42 80
paint L cart 12 30 80 42 106
paint Q cart 12 30 106 42 132
paint L cart 12 30 132 42 158
paint N cart 12 62 96 88 110
paint L cart 12 62 96 73 110
paint 1 cart 12 62 96 66 110
paint 1 cart 12 62 110 84 124
paint 3 cart 12 62 110 71 124
paint N cart 12 62 124 84 138
paint L cart 12 62 124 76 138
paint 1 cart 12 62 124 68 138
paint 1 cart 12 16 24 30 46
paint 1 cart 12 16 46 30 68
paint 1 cart 12 16 68 30 90
paint 1 cart 12 16 90 30 112
paint 1 cart 12 16 112 30 134
paint 1 cart 12 0 84 16 103
paint 1 cart 12 88 0 98 30
paint C cart 12 0 103 16 121
paint 1 cart 12 0 121 16 139
paint 1 cart 12 30 158 42 182
paint 1 cart 12 30 182 42 206
paint 1 cart 12 42 64 62 78
paint 3 cart 12 42 64 51 78
paint Q cart 12 42 78 62 92
paint L cart 12 42 78 52 92
paint 1 cart 12 42 92 62 106
paint 1 cart 12 42 106 62 120
paint Q cart 12 42 120 62 134
paint L cart 12 42 120 51 134
paint Q cart 12 42 134 62 148
paint L cart 12 42 134 52 148
paint Q cart 12 42 148 62 162
paint L cart 12 42 148 51 162
paint Q cart 12 42 162 62 176
paint L cart 12 42 162 52 176
paint 1 cart 12 42 176 62 190
paint 1 cart 12 42 190 62 204
paint Q cart 12 42 204 62 218
paint L cart 12 42 204 51 218
paint Q cart 12 42 218 62 232
paint L cart 12 42 218 51 232
paint Q cart 12 42 232 62 246
paint L cart 12 42 232 51 246
paint 1 cart 12 16 134 30 154
paint 1 cart 12 16 154 30 174
paint 1 cart 12 16 174 30 194
paint 1 cart 12 16 194 30 214
paint 1 cart 12 62 138 84 150
paint N cart 12 62 150 84 162
paint L cart 12 62 150 71 162
paint 1 cart 12 62 150 66 162
paint N cart 12 62 162 84 174
paint L cart 12 62 162 71 174
paint 1 cart 12 62 162 66 174
paint N cart 12 62 174 84 186
paint L cart 12 62 174 71 186
paint 1 cart 12 62 174 66 186
paint 1 cart 12 62 186 84 198
paint Q cart 12 62 198 84 210
paint L cart 12 62 198 70 210
paint Q cart 12 62 210 84 222
paint L cart 12 62 210 72 222
paint 1 cart 12 62 222 84 234
paint N cart 12 62 234 84 246
paint L cart 12 62 234 71 246
paint 1 cart 12 62 234 66 246
paint N cart 12 98 0 120 12
paint L cart 12 98 0 108 12
paint 1 cart 12 98 0 102 12
paint C cart 12 30 206 42 228
paint 1 cart 12 30 228 42 250
paint L cart 12 120 0 132 22
paint 1 cart 12 120 22 132 44
paint N cart 12 120 44 132 66
paint L cart 12 88 30 98 56
paint N cart 12 0 139 16 155
paint L cart 12 0 139 14 155
paint 1 cart 12 0 139 6 155
paint 1 cart 12 0 155 16 171
paint Q cart 12 0 171 16 187
paint L cart 12 0 171 8 187
paint Q cart 12 0 187 16 203
paint L cart 12 0 187 8 203
paint L cart 12 0 203 16 219
paint 1 cart 12 0 219 16 235
paint 1 cart 12 0 235 16 251
paint L cart 12 132 0 148 16
paint L cart 12 98 226 116 240
paint 1 cart 12 98 240 116 254
paint 1 cart 12 148 0 166 14
paint 1 cart 12 148 14 166 28
paint N cart 12 148 28 166 42
paint L cart 12 148 28 156 42
paint 1 cart 12 148 28 151 42
paint 1 cart 12 16 214 30 232
paint 1 cart 12 16 232 30 250
paint 1 cart 12 132 121 146 139
paint 1 cart 12 98 102 118 114
paint N cart 12 98 114 118 126
paint L cart 12 98 114 107 126
paint 1 cart 12 98 114 102 126
paint N cart 12 98 126 118 138
paint L cart 12 98 126 108 138
paint 1 cart 12 99 126 103 138
paint Q cart 12 98 138 118 150
paint L cart 12 98 138 107 150
paint Q cart 12 98 150 118 162
paint L cart 12 98 150 107 162
paint N cart 12 98 162 118 174
paint L cart 12 98 162 108 174
paint 1 cart 12 99 162 103 174
paint N cart 12 98 174 118 186
paint L cart 12 98 174 108 186
paint 1 cart 12 99 174 103 186
paint 2 cart 12 120 66 132 86
paint 1 cart 12 120 86 132 106
paint L cart 12 88 56 98 80
paint Q cart 12 132 16 148 30
paint 1 cart 12 132 30 148 44
paint Q cart 12 132 44 148 58
paint L cart 12 132 44 143 58
paint N cart 12 132 58 148 72
paint L cart 12 132 58 143 72
paint 1 cart 12 132 58 136 72
paint N cart 12 132 139 146 155
paint L cart 12 132 139 146 155
paint 1 cart 12 133 139 139 155
paint Q cart 12 132 155 146 171
paint L cart 12 132 155 146 171
paint 1 cart 12 132 171 146 187
paint Q cart 12 132 187 146 203
paint 1 cart 12 132 203 146 219
paint 1 cart 12 132 219 146 235
paint 1 cart 12 132 235 146 251
paint L cart 12 148 134 162 150
paint 1 cart 12 62 246 84 256
paint 3 cart 12 62 246 71 256
paint N cart 12 98 12 120 22
paint L cart 12 98 12 107 22
paint 1 cart 12 98 12 102 22
paint N cart 12 98 22 120 32
paint L cart 12 98 22 108 32
paint 1 cart 12 99 22 103 32
paint 1 cart 12 98 32 120 42
paint 3 cart 12 98 32 107 42
paint 1 cart 12 98 42 120 52
paint 3 cart 12 98 42 106 52
paint 1 cart 12 98 52 120 62
paint N cart 12 98 62 120 72
paint L cart 12 98 62 108 72
paint 1 cart 12 99 62 103 72
paint N cart 12 98 72 120 82
paint L cart 12 98 72 111 82
paint 1 cart 12 99 72 104 82
paint N cart 12 98 82 120 92
paint L cart 12 98 82 107 92
paint 1 cart 12 98 82 102 92
paint L cart 12 98 92 120 102
paint N cart 12 88 80 98 102
paint L cart 12 88 102 98 124
paint Q cart 12 88 124 98 146
paint Q cart 12 148 42 166 54
paint L cart 12 148 42 156 54
paint 1 cart 12 148 54 166 66
paint 1 cart 12 148 66 166 78
paint 1 cart 12 148 78 166 90
paint 1 cart 12 148 90 166 102
paint 1 cart 12 148 102 166 114
paint 1 cart 12 120 106 132 124
paint 1 cart 12 120 124 132 142
paint L cart 12 120 142 132 160
paint Q cart 12 42 246 62 256
paint L cart 12 42 246 51 256
paint Q cart 12 98 186 118 196
paint L cart 12 98 186 107 196
paint Q cart 12 98 196 118 206
paint L cart 12 98 196 110 206
paint Q cart 12 98 206 118 216
paint L cart 12 98 206 107 216
paint Q cart 12 98 216 118 226
paint L cart 12 98 216 107 226
paint C cart 12 148 150 162 164
paint Q cart 12 148 164 162 178
paint L cart 12 148 164 156 178
paint N cart 12 148 178 162 192
paint L cart 12 148 178 157 192
paint 1 cart 12 149 178 152 192
paint 1 cart 12 148 192 162 206
paint 1 cart 12 132 108 147 121
paint K cart 12 132 72 148 84
paint 1 cart 12 132 84 148 96
paint L cart 12 132 96 148 108
paint 1 cart 12 120 160 132 176
paint 1 cart 12 120 176 132 192
paint 1 cart 12 148 114 166 124
paint 1 cart 12 148 124 166 134
paint 1 cart 12 148 206 162 218
paint 1 cart 12 148 218 162 230
paint K cart 12 148 230 162 242
paint K cart 12 148 242 162 254
paint C cart 12 120 192 132 206
paint K cart 12 120 206 132 220
paint N cart 12 120 220 132 234
paint L cart 12 120 220 132 234
paint 1 cart 12 121 220 125 234
paint 1 cart 12 88 146 98 162
paint 1 cart 12 120 234 132 246
paint 1 cart 12 166 0 178 12
paint 1 cart 12 166 12 178 24
paint 1 cart 12 166 24 178 36
paint L cart 12 166 36 178 48
paint L cart 12 166 48 178 60
paint 1 cart 12 166 60 178 72
paint Q cart 12 88 162 98 176
paint L cart 12 88 162 98 176
paint 1 cart 12 166 72 178 83
paint 1 cart 12 166 83 178 94
paint 1 cart 12 166 94 178 105
paint Q cart 12 88 176 98 188
paint L cart 12 88 176 96 188
paint N cart 12 88 188 98 200
paint L cart 12 88 188 97 200
paint 1 cart 12 89 188 92 200
paint O cart 13 103 87 131 145
paint O cart 13 0 200 18 252
paint L cart 13 18 200 26 206

# --- Title eye and intro stills ---
paint 8 cart 50 0 0 132 172 opaque
paint P cart 50 132 0 242 200 opaque
paint F cart 51 0 0 110 200 opaque
paint Z cart 51 110 0 220 200 opaque
# The explosion, a disc in 3-pixel strips
paint K cart 51 144 129 147 149 opaque
paint K cart 51 147 123 150 155 opaque
paint K cart 51 150 119 153 159 opaque
paint K cart 51 153 116 156 162 opaque
paint K cart 51 156 114 159 164 opaque
paint K cart 51 159 112 162 166 opaque
paint K cart 51 162 111 165 167 opaque
paint K cart 51 165 110 168 168 opaque
paint K cart 51 168 109 171 169 opaque
paint K cart 51 171 109 174 169 opaque
paint K cart 51 174 109 177 169 opaque
paint K cart 51 177 110 180 168 opaque
paint K cart 51 180 110 183 168 opaque
paint K cart 51 183 111 186 167 opaque
paint K cart 51 186 113 189 165 opaque
paint K cart 51 189 115 192 163 opaque
paint K cart 51 192 118 195 160 opaque
paint K cart 51 195 121 198 157 opaque
paint K cart 51 198 127 201 151 opaque
paint G cart 52 0 0 110 200 opaque
paint H cart 52 110 0 220 200 opaque
paint 6 cart 53 0 0 110 200 opaque
# Title logo (letters are drawn in pen 4; the red is in the shading)
paint B cart 59 88 0 134 172
# Title menu text (NEW GAME / LOAD GAME)
paint M cart 5A 64 136 78 228
paint M cart 6A 236 0 256 256
# Copyright screens: cream text over the bottom of the eye
paint 8 cart 55 92 0 172 200 opaque
paint 8 cart 20 160 0 240 200 opaque
paint 8 cart 13 0 0 68 200 opaque

# --- Spider's body; blasts and gas clouds ---
paint D cart 55 172 78 252 196
paint K cart 56 0 165 82 246
paint K cart 56 88 165 172 246
paint K cart 58 40 106 136 186
paint K cart 58 136 0 242 84
paint K cart 59 172 0 256 82
paint K cart 5A 0 0 80 80

# --- Splats and YOU DIED ---
paint 7 cart 15 0 0 83 150
paint 7 cart 1A 85 0 176 96
paint 7 cart 1B 74 88 150 174
paint 7 cart 4B 115 0 226 142

# --- Leon still ---
paint 1 cart 4B 0 0 110 200 opaque
paint 3 cart 4B 0 88 46 128 opaque

# --- Story text banks: THE END, small logo and eye ---
paint 7 cart 13 68 86 104 218
paint 8 cart 13 88 0 136 86 opaque

# --- Items and portrait ---
paint I cart 22 0 200 148 256
paint I cart 22 230 0 256 256
paint J cart 23 212 104 244 164
paint 3 cart 21 17 14 41 32 opaque

# --- Exit dialog (menu button) and other kernel text: the kernel font, cells drawn opaque ---
paint 5 kernel 06 0 0 256 256 opaque
