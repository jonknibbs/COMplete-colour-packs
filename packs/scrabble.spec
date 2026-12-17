# Scrabble colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Scrabble.tgc> --kernel <external BIOS> \
#       packs/scrabble.spec -o packs/scrabble.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
#
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
cart 4D4AD909 200000
name Scrabble

# Wooden letter tiles (cream maple, brown letters) - the default for all cart art
ramp T tile 50,28,12 150,105,60 150,105,60 220,188,140 250,236,204
# Board: dark green grid, pale green squares; value 1 is the double-letter blue
ramp B board 8,48,28 28,98,58 28,98,58 110,160,105 206,224,178
# Premium squares
ramp W triple-word 205,35,40 150,20,30 150,20,30 235,110,100 250,205,195
ramp P double-word 120,30,55 240,150,172 240,150,172 248,196,208 252,228,232
ramp D double-letter 20,60,110 120,185,230 120,185,230 150,205,238 225,240,250
ramp L triple-letter 10,25,90 30,65,170 30,65,170 90,135,215 190,210,245
# Scrabble logo: maroon on cream
ramp R logo 125,15,38 175,50,62 175,50,62 228,160,150 250,240,216
# Parchment dialogs and the table around the board
ramp A parchment 72,40,20 160,120,76 160,120,76 222,198,152 248,238,210
# Text on parchment
ramp X text 72,18,26 140,62,60 140,62,60 210,170,150 248,238,210
# Maroon buttons and banners
ramp U button 110,15,35 176,60,66 176,60,66 232,176,160 252,240,216
# Score panel: green felt; pen 1 darker than pen 2 so the dithered (inactive) cells stay distinct
ramp S score 6,36,22 18,62,38 40,112,68 112,166,116 226,240,206
# Winner curtains and trumpets
ramp C curtain 60,0,12 150,20,36 150,20,36 214,90,90 250,226,206
# Trumpets: gold horns with maroon banners
ramp Z trumpet 125,15,38 200,150,30 200,150,30 240,210,92 255,245,206
# Title and winner backdrops: maroon logo over a green checkered board
ramp Q title 140,20,42 60,122,76 60,122,76 168,202,150 232,236,204

# --- Kernel: screen clear and BIOS font ---
fill A kernel 010000 160 200
fill X kernel 019400 256 160

# --- Default: every art bank is tile art ---
paint T cart 50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F 0 0 256 256 opaque
paint T cart 60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F 0 0 256 256 opaque
paint T cart 70,71,72,73,74,75,76,77,78,79,7A,7B,7C,7D,7E,7F 0 0 256 256 opaque

# --- Game board (7A x 0-130) ---
paint B cart 7A 0 0 130 130 opaque
paint W cart 7A 6 6 13 13 opaque
paint D cart 7A 30 6 37 13 opaque
paint W cart 7A 62 6 69 13 opaque
paint D cart 7A 94 6 101 13 opaque
paint W cart 7A 118 6 125 13 opaque
paint P cart 7A 14 14 21 21 opaque
paint L cart 7A 46 14 53 21 opaque
paint L cart 7A 78 14 85 21 opaque
paint P cart 7A 110 14 117 21 opaque
paint P cart 7A 22 22 29 29 opaque
paint D cart 7A 54 22 61 29 opaque
paint D cart 7A 70 22 77 29 opaque
paint P cart 7A 102 22 109 29 opaque
paint D cart 7A 6 30 13 37 opaque
paint P cart 7A 30 30 37 37 opaque
paint D cart 7A 62 30 69 37 opaque
paint P cart 7A 94 30 101 37 opaque
paint D cart 7A 118 30 125 37 opaque
paint P cart 7A 38 38 45 45 opaque
paint P cart 7A 86 38 93 45 opaque
paint L cart 7A 14 46 21 53 opaque
paint L cart 7A 46 46 53 53 opaque
paint L cart 7A 78 46 85 53 opaque
paint L cart 7A 110 46 117 53 opaque
paint D cart 7A 22 54 29 61 opaque
paint D cart 7A 54 54 61 61 opaque
paint D cart 7A 70 54 77 61 opaque
paint D cart 7A 102 54 109 61 opaque
paint W cart 7A 6 62 13 69 opaque
paint D cart 7A 30 62 37 69 opaque
paint D cart 7A 94 62 101 69 opaque
paint W cart 7A 118 62 125 69 opaque
paint D cart 7A 22 70 29 77 opaque
paint D cart 7A 54 70 61 77 opaque
paint D cart 7A 70 70 77 77 opaque
paint D cart 7A 102 70 109 77 opaque
paint L cart 7A 14 78 21 85 opaque
paint L cart 7A 46 78 53 85 opaque
paint L cart 7A 78 78 85 85 opaque
paint L cart 7A 110 78 117 85 opaque
paint P cart 7A 38 86 45 93 opaque
paint P cart 7A 86 86 93 93 opaque
paint D cart 7A 6 94 13 101 opaque
paint P cart 7A 30 94 37 101 opaque
paint D cart 7A 62 94 69 101 opaque
paint P cart 7A 94 94 101 101 opaque
paint D cart 7A 118 94 125 101 opaque
paint P cart 7A 22 102 29 109 opaque
paint D cart 7A 54 102 61 109 opaque
paint D cart 7A 70 102 77 109 opaque
paint P cart 7A 102 102 109 109 opaque
paint P cart 7A 14 110 21 117 opaque
paint L cart 7A 46 110 53 117 opaque
paint L cart 7A 78 110 85 117 opaque
paint P cart 7A 110 110 117 117 opaque
paint W cart 7A 6 118 13 125 opaque
paint D cart 7A 30 118 37 125 opaque
paint W cart 7A 62 118 69 125 opaque
paint D cart 7A 94 118 101 125 opaque
paint W cart 7A 118 118 125 125 opaque
paint P cart 7A 62 62 69 69 opaque

# --- Zoomed board slices ---
paint B cart 54 0 170 160 256 opaque
paint L cart 54 81 173 95 187 opaque
paint L cart 54 145 173 159 187 opaque
paint D cart 54 33 189 47 203 opaque
paint D cart 54 97 189 111 203 opaque
paint D cart 54 129 189 143 203 opaque
paint D cart 54 17 205 31 219 opaque
paint D cart 54 49 205 63 219 opaque
paint P cart 54 113 205 116 208 opaque
paint P cart 54 113 208 114 209 opaque
paint W cart 54 118 209 123 214 opaque
paint P cart 54 113 214 114 215 opaque
paint P cart 54 113 215 116 219 opaque
paint P cart 54 121 218 127 219 opaque
paint L cart 54 1 221 15 235 opaque
paint L cart 54 65 221 79 235 opaque
paint D cart 54 97 221 111 235 opaque
paint D cart 54 129 221 143 235 opaque
paint W cart 54 33 237 47 251 opaque
paint L cart 54 81 237 95 251 opaque
paint L cart 54 145 237 159 251 opaque
paint B cart 55 150 150 256 256 opaque
paint W cart 55 178 154 228 159 opaque
paint W cart 55 178 159 227 161 opaque
paint W cart 55 178 161 224 163 opaque
paint W cart 55 178 163 223 164 opaque
paint W cart 55 178 164 221 165 opaque
paint W cart 55 178 165 220 166 opaque
paint W cart 55 161 167 175 181 opaque
paint D cart 55 209 167 223 181 opaque
paint P cart 55 177 183 191 197 opaque
paint P cart 55 193 199 207 213 opaque
paint D cart 55 161 215 175 229 opaque
paint P cart 55 209 215 223 229 opaque
paint P cart 55 225 231 238 244 opaque

# --- Title backdrop (6E) and winner backdrop (7C) ---
paint Q cart 6E 0 150 160 256 opaque
paint Q cart 6E 160 0 256 256 opaque
paint Q cart 7C 0 0 160 200 opaque
paint C cart 7C 0 0 60 79 opaque
paint Z cart 5C,5D 0 0 80 256
paint Z cart 5C,5D 80 54 150 122
paint Z cart 5E 0 0 80 66
paint Z cart 5F 0 0 40 66

# --- HUD ---
paint U cart 50 240 0 256 100 opaque
# the pause menu box's bottom corner bevel (both corners, one mirrored), parchment like the box
paint A cart 50 240 0 256 8 opaque
paint U cart 6F 100 160 256 256 opaque
paint S cart 61 160 185 256 256 opaque
paint S cart 63 154 194 256 256 opaque

# --- Intro board (51, 7F) ---
paint B cart 51 0 0 80 158 opaque
paint D cart 51 0 3 72 7 opaque
paint D cart 51 0 7 71 8 opaque
paint D cart 51 72 7 75 8 opaque
paint D cart 51 0 8 70 9 opaque
paint D cart 51 71 8 75 9 opaque
paint D cart 51 70 9 75 152 opaque
paint D cart 51 30 14 38 22 opaque
paint W cart 51 57 14 65 22 opaque
paint L cart 51 12 23 20 31 opaque
paint P cart 51 48 23 56 31 opaque
paint D cart 51 3 32 11 40 opaque
paint P cart 51 39 32 47 40 opaque
paint P cart 51 30 41 38 49 opaque
paint D cart 51 57 41 65 49 opaque
paint P cart 51 21 50 29 58 opaque
paint L cart 51 12 59 20 67 opaque
paint L cart 51 48 59 56 67 opaque
paint D cart 51 3 68 11 76 opaque
paint D cart 51 39 68 47 76 opaque
paint D cart 51 30 77 38 85 opaque
paint W cart 51 57 77 65 85 opaque
paint D cart 51 3 86 11 94 opaque
paint D cart 51 39 86 47 94 opaque
paint L cart 51 12 95 20 103 opaque
paint L cart 51 48 95 56 103 opaque
paint P cart 51 21 104 29 112 opaque
paint P cart 51 30 113 38 121 opaque
paint D cart 51 57 113 65 121 opaque
paint D cart 51 3 122 11 130 opaque
paint P cart 51 39 122 47 130 opaque
paint L cart 51 12 131 20 139 opaque
paint P cart 51 48 131 56 139 opaque
paint D cart 51 30 140 38 148 opaque
paint W cart 51 57 140 65 148 opaque
paint D cart 51 0 152 70 153 opaque
paint D cart 51 71 152 75 153 opaque
paint D cart 51 0 153 71 154 opaque
paint D cart 51 72 153 75 154 opaque
paint D cart 51 0 154 72 157 opaque
paint B cart 51 0 0 80 13 opaque
paint B cart 51 65 0 80 158 opaque
paint B cart 51 0 158 80 182 opaque
paint B cart 7F 160 0 256 182 opaque
paint D cart 7F 165 3 240 7 opaque
paint D cart 7F 162 7 165 8 opaque
paint D cart 7F 166 7 240 8 opaque
paint D cart 7F 162 8 166 9 opaque
paint D cart 7F 167 8 240 9 opaque
paint D cart 7F 162 9 167 152 opaque
paint W cart 7F 171 14 179 22 opaque
paint D cart 7F 198 14 206 22 opaque
paint W cart 7F 234 14 240 22 opaque
paint P cart 7F 180 23 188 31 opaque
paint L cart 7F 216 23 224 31 opaque
paint P cart 7F 189 32 197 40 opaque
paint D cart 7F 225 32 233 40 opaque
paint D cart 7F 171 41 179 49 opaque
paint P cart 7F 198 41 206 49 opaque
paint D cart 7F 234 41 240 49 opaque
paint P cart 7F 207 50 215 58 opaque
paint L cart 7F 180 59 188 67 opaque
paint L cart 7F 216 59 224 67 opaque
paint D cart 7F 189 68 197 76 opaque
paint D cart 7F 225 68 233 76 opaque
paint W cart 7F 171 77 179 85 opaque
paint D cart 7F 198 77 206 85 opaque
paint D cart 7F 189 86 197 94 opaque
paint D cart 7F 225 86 233 94 opaque
paint L cart 7F 180 95 188 103 opaque
paint L cart 7F 216 95 224 103 opaque
paint P cart 7F 207 104 215 112 opaque
paint D cart 7F 171 113 179 121 opaque
paint P cart 7F 198 113 206 121 opaque
paint D cart 7F 234 113 240 121 opaque
paint P cart 7F 189 122 197 130 opaque
paint D cart 7F 225 122 233 130 opaque
paint P cart 7F 180 131 188 139 opaque
paint L cart 7F 216 131 224 139 opaque
paint W cart 7F 171 140 179 148 opaque
paint D cart 7F 198 140 206 148 opaque
paint W cart 7F 234 140 240 148 opaque
paint D cart 7F 162 152 166 153 opaque
paint D cart 7F 167 152 240 153 opaque
paint D cart 7F 162 153 165 154 opaque
paint D cart 7F 166 153 240 154 opaque
paint D cart 7F 165 154 240 157 opaque
paint B cart 7F 160 0 170 182 opaque
paint B cart 7F 160 0 256 14 opaque
paint B cart 7F 160 149 256 182 opaque
# the same frame bevel on the board's other half (bank 51), as in 7F above
paint B cart 51 70 0 80 182 opaque
paint B cart 51 0 0 80 14 opaque
paint B cart 51 0 149 80 182 opaque
# the table to the right of the board, cream like the rest of the table (kernel clear)
paint A cart 7F 160 159 256 182 opaque
# its two blank rows above the frame: cream, or a pale-green column is left beside the big E tile
paint A cart 7F 160 0 256 2 opaque
paint A cart 51 0 159 80 182 opaque
# and bank 51's two blank rows above the frame, as in 7F (a pale-green strip left of the
# board's lower half otherwise)
paint A cart 51 0 0 80 2 opaque
# The middle row (screen y 76-83) is split: 7F sheet x 234-239 and 51 sheet x 0-1. Its
# premium squares need both parts, or their bottom two rows stay board green.
paint W cart 51 0 14 2 22 opaque
paint D cart 51 0 41 2 49 opaque
paint D cart 51 0 113 2 121 opaque
paint W cart 51 0 140 2 148 opaque
# Centre star: a double-word square, as on the game board (7A)
paint P cart 7F 234 77 240 85 opaque
paint P cart 51 0 77 2 85 opaque

# --- Logo on the copyright screen (58) ---
paint R cart 58 88 0 145 220
paint C cart 7C 0 79 160 100 opaque

# --- Checkered backdrop strips (title slide-in, close-up) ---
paint Q cart 67 160 0 240 200 opaque
paint Q cart 75,76,77 128 0 220 202 opaque

# --- Deep zoom: 32-pixel labelled cells (each row band, then its premium cells) ---
paint B cart 51 157 0 256 34 opaque
paint D cart 51 159 1 190 32 opaque
paint D cart 51 223 1 254 32 opaque
paint B cart 51 157 31 256 66 opaque
paint P cart 51 193 33 219 64 opaque
paint B cart 51 157 63 256 98 opaque
paint D cart 51 159 65 190 96 opaque
paint D cart 51 223 65 254 96 opaque
paint B cart 51 157 96 256 131 opaque
paint B cart 51 157 128 256 163 opaque
paint L cart 51 223 130 254 161 opaque
paint B cart 51 157 160 256 194 opaque  # y 194 is the first column of the pause menu's CANCEL
paint D cart 51 159 162 190 193 opaque
paint B cart 56 79 150 178 184 opaque
paint D cart 56 81 151 112 182 opaque
paint D cart 56 145 151 176 182 opaque
paint B cart 56 79 181 178 216 opaque
paint B cart 63 153 0 252 34 opaque
paint L cart 63 219 1 250 32 opaque
paint B cart 63 153 31 252 66 opaque
paint P cart 63 187 33 218 64 opaque
paint B cart 63 153 63 252 98 opaque
paint P cart 63 155 65 186 96 opaque
paint B cart 63 153 96 252 131 opaque
paint P cart 63 155 98 186 129 opaque
paint B cart 63 153 128 252 163 opaque
paint P cart 63 187 130 218 161 opaque
paint B cart 63 153 160 252 194 opaque
paint L cart 63 219 162 250 193 opaque
paint B cart 69 157 0 256 34 opaque
paint D cart 69 223 1 254 32 opaque
paint B cart 69 157 31 256 66 opaque
paint W cart 69 159 33 190 64 opaque
paint B cart 69 157 63 256 98 opaque
paint D cart 69 223 65 254 96 opaque
paint B cart 69 157 96 256 131 opaque
paint L cart 69 191 98 222 129 opaque
paint B cart 69 157 128 256 163 opaque
paint B cart 69 157 160 256 195 opaque
paint D cart 69 223 162 254 193 opaque
paint B cart 6A 157 0 256 34 opaque
paint B cart 6A 157 31 256 66 opaque
paint L cart 6A 159 33 190 64 opaque
paint B cart 6A 157 63 256 98 opaque
paint D cart 6A 223 65 254 96 opaque
paint B cart 6A 157 96 256 131 opaque
paint L cart 6A 159 98 190 129 opaque
paint B cart 6A 157 128 256 163 opaque
paint P cart 6A 191 130 222 161 opaque
paint B cart 6A 157 160 256 195 opaque
paint P cart 6A 223 162 254 193 opaque
paint B cart 6B 157 0 256 34 opaque
paint D cart 6B 159 1 190 32 opaque
paint D cart 6B 223 1 254 32 opaque
paint B cart 6B 157 31 256 66 opaque
paint P cart 6B 193 33 219 64 opaque
paint B cart 6B 157 63 256 98 opaque
paint D cart 6B 159 65 190 96 opaque
paint D cart 6B 223 65 254 96 opaque
paint B cart 6B 157 96 256 131 opaque
paint W cart 6B 191 98 222 129 opaque
paint B cart 6B 157 128 256 163 opaque
paint B cart 6B 157 160 256 195 opaque
paint D cart 6B 159 162 190 193 opaque
paint D cart 6B 223 162 254 193 opaque
paint B cart 6C 157 0 256 34 opaque
paint B cart 6C 157 31 256 66 opaque
paint D cart 6C 159 33 190 64 opaque
paint B cart 6C 157 63 256 98 opaque
paint B cart 6C 157 96 256 131 opaque
paint D cart 6C 159 98 190 129 opaque
paint B cart 6C 157 128 256 163 opaque
paint L cart 6C 223 130 254 161 opaque
paint B cart 6C 157 160 256 195 opaque
paint B cart 6D 157 0 256 34 opaque
paint P cart 6D 159 1 190 32 opaque
paint B cart 6D 157 31 256 66 opaque
paint P cart 6D 191 33 222 64 opaque
paint B cart 6D 157 63 256 98 opaque
paint W cart 6D 223 65 254 96 opaque
paint B cart 6D 157 96 256 131 opaque
paint D cart 6D 159 98 190 129 opaque
paint B cart 6D 157 128 256 163 opaque
paint W cart 6D 223 130 254 161 opaque
paint B cart 6D 157 160 256 195 opaque
paint D cart 6D 159 162 190 193 opaque
paint B cart 6F 157 0 256 34 opaque
paint D cart 6F 159 1 190 32 opaque
paint B cart 6F 157 31 256 66 opaque
paint B cart 6F 157 63 256 98 opaque
paint L cart 6F 191 65 222 96 opaque
paint B cart 6F 157 96 256 131 opaque
paint B cart 70 157 0 256 34 opaque
paint B cart 70 157 31 256 66 opaque
paint B cart 70 157 63 256 98 opaque
paint D cart 70 191 65 222 96 opaque
paint B cart 70 157 96 256 131 opaque
paint D cart 70 191 98 222 129 opaque
paint B cart 70 157 128 256 163 opaque
paint B cart 70 157 160 256 195 opaque
