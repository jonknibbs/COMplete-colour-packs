# Monopoly colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Monopoly.tgc> --kernel <external BIOS> \
#       packs/monopoly.spec -o packs/monopoly.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Palette after the board and box: board green everywhere by default (the first
# paint), red logo and buttons, white deeds and dice, orange Chance, gold Community
# Chest and money, pewter tokens, and each property group's colour on its strips.
cart D6A65A07 200000
name Monopoly

ramp G board 10,32,20 30,105,60 90,150,95 150,205,160 214,236,208
ramp R logo 0,0,0 205,20,35 150,65,70 245,160,160 255,255,255
ramp M mr-monopoly 10,10,15 70,70,80 130,120,125 232,205,185 255,255,255
ramp D paper 15,15,15 110,110,110 160,160,155 205,205,200 252,252,246
ramp O chance 30,15,0 225,110,25 235,140,55 245,155,60 255,210,140
ramp Y chest 30,20,0 185,135,25 215,170,60 240,205,90 255,240,170
ramp U money 40,35,10 140,120,60 185,165,100 225,205,140 250,240,200
ramp T token 20,20,25 105,110,120 145,150,160 180,185,195 240,240,245
ramp r red 150,0,10 225,30,35 225,30,35 240,80,80 255,140,140
ramp y yellow 180,150,0 240,210,0 240,210,0 255,232,30 255,245,120
ramp o orange 180,80,0 235,130,20 235,130,20 250,160,50 255,190,90
ramp p pink 170,30,110 215,60,150 215,60,150 230,90,170 245,150,200
ramp g green 0,90,40 20,150,70 20,150,70 60,180,100 120,210,140
ramp b blue 0,60,170 30,90,200 30,90,200 80,130,220 150,180,240
ramp l light-blue 60,150,210 120,195,235 120,195,235 150,210,240 170,220,245
ramp n brown 70,30,10 130,70,30 130,70,30 160,90,45 190,130,80

fill G kernel 010000 256 256
paint G cart 20,21,22,23,24,25,26,27,28,29,2A,2B,2C,2D,2E,2F,30,31,32,33,34,35,36,37,38,39,3A,3B,3C,3D,3E,3F,40,41,42,43,44,45,46,47,48,49,4A,4B,4C,4D,4E,4F,50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F,60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F,70,71,72,73,74,75,76,77,78,79,7A,7B,7C,7D,7E,7F 0 0 256 256 opaque

# 20/21
paint D cart 20,21 0 0 105 230 opaque
paint R cart 20,21 190 0 205 235 opaque
paint R cart 20,21 205 90 235 160 opaque
# 22/23 buttons
paint R cart 22,23 0 0 130 256 opaque
# 24/25
paint D cart 24,25 0 0 100 175 opaque
paint M cart 24,25 0 175 100 256 opaque
paint D cart 24,25 100 0 190 115 opaque
paint R cart 24,25 190 0 202 115 opaque
paint D cart 24,25 100 115 200 230 opaque
paint R cart 24,25 215 0 256 190 opaque
# 26/27
paint M cart 26,27 0 0 95 120 opaque
paint M cart 26,27 95 0 200 95 opaque
paint D cart 26,27 95 95 140 210 opaque
paint D cart 26,27 180 60 220 180 opaque
paint R cart 26,27 55 120 80 215 opaque
paint R cart 26,27 230 0 250 130 opaque
# 28/29
paint D cart 28,29 30 50 65 160 opaque
paint R cart 28,29 0 160 60 230 opaque
paint M cart 28,29 0 0 85 50 opaque
paint M cart 28,29 160 30 205 90 opaque
# 31/32
paint R cart 31,32 0 0 75 140 opaque
paint R cart 31,32 0 195 14 232 opaque
paint U cart 31,32 75 0 165 140 opaque
paint R cart 31,32 105 140 145 230 opaque
paint D cart 31,32 165 0 200 130 opaque
paint R cart 31,32 200 0 256 140 opaque
# 35/36 trade window
paint D cart 35,36 35 10 100 155 opaque
paint R cart 35,36 0 200 140 256 opaque
paint U cart 35,36 25 232 50 256 opaque
paint R cart 35,36 195 75 225 120 opaque
paint R cart 35,36 195 128 225 172 opaque
paint R cart 35,36 225 0 256 145 opaque
# 37/38
paint R cart 37,38 0 0 135 256 opaque
paint R cart 37,38 150 125 200 256 opaque
# 39/3A tokens and buttons
paint T cart 39,3A 0 120 50 256 opaque
paint T cart 39,3A 75 60 120 256 opaque
paint T cart 39,3A 135 150 185 256 opaque
paint M cart 39,3A 125 0 185 150 opaque
paint R cart 39,3A 185 0 256 256 opaque
# 3D/3E
paint T cart 3D,3E 0 200 180 256 opaque
paint T cart 3D,3E 225 60 256 256 opaque
paint R cart 3D,3E 243 0 256 62 opaque
# 40/41 deed screen
paint D cart 40,41 0 0 140 200 opaque
paint R cart 40,41 140 0 160 200 opaque
paint T cart 40,41 160 0 256 115 opaque
paint M cart 40,41 160 115 256 256 opaque
# 42/43
paint D cart 42,43 0 0 140 200 opaque
paint R cart 42,43 140 0 160 200 opaque
paint M cart 42,43 0 200 230 256 opaque
paint M cart 42,43 160 150 235 230 opaque
# 44/45
paint D cart 44,45 0 0 140 200 opaque
paint R cart 44,45 140 0 160 200 opaque
paint M cart 44,45 0 200 220 256 opaque
paint T cart 44,45 220 0 256 220 opaque
paint D cart 44,45 220 220 256 256 opaque
# 46/47 board
paint M cart 46,47 0 175 160 256 opaque
paint M cart 46,47 160 0 245 200 opaque
paint r cart 46,47 23 26 30 40 opaque
paint r cart 46,47 23 52 30 79 opaque
paint y cart 46,47 23 91 30 118 opaque
paint y cart 46,47 23 130 30 144 opaque
paint o cart 46,47 30 19 53 26 opaque
paint o cart 46,47 63 19 76 26 opaque
paint p cart 46,47 85 19 108 26 opaque
paint p cart 46,47 117 19 130 26 opaque
paint g cart 46,47 30 144 53 150 opaque
paint g cart 46,47 63 144 76 150 opaque
paint b cart 46,47 96 144 108 150 opaque
paint b cart 46,47 119 144 131 150 opaque
paint l cart 46,47 130 27 136 53 opaque
paint l cart 46,47 130 66 136 79 opaque
paint n cart 46,47 130 105 136 118 opaque
paint n cart 46,47 130 131 136 144 opaque
# 48/49
paint D cart 48,49 135 0 200 115 opaque
paint T cart 48,49 150 115 192 225 opaque
paint D cart 48,49 150 225 192 250 opaque
paint T cart 48,49 0 220 150 256 opaque
paint M cart 48,49 210 0 256 135 opaque
# 4A/4B
paint T cart 4A,4B 0 210 100 256 opaque
paint U cart 4A,4B 100 210 200 256 opaque
paint T cart 4A,4B 215 50 256 256 opaque
# 4C/4D
paint R cart 4C,4D 160 100 190 240 opaque
paint T cart 4C,4D 225 60 256 250 opaque
paint T cart 4C,4D 216 60 225 232 opaque  # walking dog's head and tail
paint M cart 4C,4D 50 95 125 205 opaque
paint M cart 4C,4D 205 0 256 60 opaque
# 4E/4F
paint T cart 4E,4F 75 30 110 240 opaque
paint D cart 4E,4F 110 85 135 190 opaque
paint T cart 4E,4F 140 0 160 256 opaque
paint U cart 4E,4F 160 70 185 160 opaque
paint D cart 4E,4F 190 170 220 230 opaque
paint T cart 4E,4F 50 144 68 212 opaque  # car wheels
paint T cart 4E,4F 62 212 84 246 opaque  # car
paint T cart 4E,4F 130 40 167 250 opaque  # ships, sails included
paint U cart 4E,4F 167 70 195 162 opaque  # $100 bills, whole width
paint T cart 4E,4F 193 58 226 93 opaque  # top hats
paint T cart 4E,4F 193 93 226 138 opaque
paint T cart 4E,4F 164 160 200 201 opaque
paint T cart 4E,4F 164 201 198 240 opaque  # thimble
paint D cart 4E,4F 198 138 226 242 opaque  # dice
# 50/51 tokens
paint T cart 50,51 0 0 110 200 opaque
paint T cart 50,51 0 185 30 220 opaque
# 58/59 auction
paint R cart 58,59 160 0 256 256 opaque
paint M cart 58,59 0 200 150 256 opaque
# 5A/5B title
paint R cart 5A 160 0 230 195 opaque
paint U cart 5A 225 190 250 240 opaque
paint R cart 5B 155 0 215 195 opaque
paint R cart 5B 215 100 240 195 opaque
paint D cart 5B 0 180 60 256 opaque
# 6C
paint D cart 6C 0 115 80 230 opaque
paint R cart 6C 80 115 115 230 opaque
paint R cart 6C 144 0 185 200 opaque
paint R cart 6C 128 68 144 140 opaque
paint R cart 6C 190 140 230 245 opaque
# 6D
paint R cart 6D 0 0 60 200 opaque
paint R cart 6D 65 170 125 256 opaque
paint D cart 6D 135 0 235 230 opaque
# 6E
paint D cart 6E 0 0 200 115 opaque
paint D cart 6E 95 115 200 230 opaque
paint R cart 6E 200 140 256 220 opaque
# 6F
paint D cart 6F 0 0 190 115 opaque
paint O cart 6F 0 115 95 230 opaque
paint D cart 6F 95 115 190 230 opaque
# 70 (the deed runs to sheet x 97, its bottom border)
paint D cart 70 0 0 98 230 opaque
paint R cart 70 220 0 252 162 opaque
paint R cart 70 208 165 234 242 opaque
# 71
paint D cart 71 90 0 185 230 opaque
# 72
paint R cart 72 196 178 222 248 opaque
paint R cart 72 225 0 256 220 opaque
# 73
paint Y cart 73 0 0 95 115 opaque
paint Y cart 73 150 115 215 230 opaque
# cards
paint Y cart 74,75 0 0 195 230 opaque
paint R cart 74 222 0 250 200 opaque
paint R cart 75 198 0 230 122 opaque
paint O cart 76,77,78,79,7A,7B 0 0 195 230 opaque
paint R cart 77 198 0 245 240 opaque
paint R cart 78 220 0 245 235 opaque
paint R cart 79 198 0 222 235 opaque
paint R cart 6B 222 160 252 245 opaque
paint Y cart 79 130 115 195 230 opaque
paint Y cart 7A 0 115 65 230 opaque
# 7C-7F
paint R cart 7C,7D 0 0 140 256 opaque
paint D cart 7E,7F 0 0 85 230 opaque
paint R cart 7E,7F 85 0 256 256 opaque
paint R cart 76 198 0 245 175 opaque  # menu buttons (MORTGAGE PROPERTY ...)
paint R cart 5E 50 218 75 256 opaque  # DONE button
# 3D board close-ups (52-57): property colour strips, one line per strip row
paint b cart 52 66 22 67 90 opaque
paint b cart 52 67 23 68 91 opaque
paint b cart 52 68 24 69 92 opaque
paint b cart 52 69 25 70 93 opaque
paint b cart 52 70 26 71 94 opaque
paint b cart 52 71 27 72 95 opaque
paint b cart 52 72 28 73 96 opaque
paint b cart 52 73 29 74 97 opaque
paint b cart 52 74 30 75 98 opaque
paint b cart 52 75 31 76 99 opaque
paint b cart 52 76 32 77 100 opaque
paint g cart 52 66 235 67 256 opaque
paint g cart 52 67 236 68 256 opaque
paint g cart 52 68 237 69 256 opaque
paint g cart 52 69 238 70 256 opaque
paint g cart 52 70 239 71 256 opaque
paint g cart 52 71 240 72 256 opaque
paint g cart 52 72 241 73 256 opaque
paint g cart 52 73 242 74 256 opaque
paint g cart 52 74 243 75 256 opaque
paint g cart 52 75 244 76 256 opaque
paint g cart 52 76 245 77 256 opaque
paint y cart 52 194 23 195 91 opaque
paint y cart 52 195 24 196 92 opaque
paint y cart 52 196 25 197 93 opaque
paint y cart 52 197 26 198 94 opaque
paint y cart 52 198 27 199 95 opaque
paint y cart 52 199 28 200 96 opaque
paint y cart 52 200 29 201 97 opaque
paint y cart 52 201 30 202 98 opaque
paint y cart 52 202 31 203 99 opaque
paint y cart 52 203 32 204 100 opaque
paint y cart 52 204 33 205 101 opaque
paint y cart 52 194 94 195 162 opaque
paint y cart 52 195 95 196 163 opaque
paint y cart 52 196 96 197 164 opaque
paint y cart 52 197 97 198 165 opaque
paint y cart 52 198 98 199 166 opaque
paint y cart 52 199 99 200 167 opaque
paint y cart 52 200 100 201 168 opaque
paint y cart 52 201 101 202 169 opaque
paint y cart 52 202 102 203 170 opaque
paint y cart 52 203 103 204 171 opaque
paint y cart 52 204 104 205 172 opaque
paint r cart 52 194 236 195 256 opaque
paint r cart 52 195 237 196 256 opaque
paint r cart 52 196 238 197 256 opaque
paint r cart 52 197 239 198 256 opaque
paint r cart 52 198 240 199 256 opaque
paint r cart 52 199 241 200 256 opaque
paint r cart 52 200 242 201 256 opaque
paint r cart 52 201 243 202 256 opaque
paint r cart 52 202 244 203 256 opaque
paint r cart 52 203 245 204 256 opaque
paint r cart 52 204 246 205 256 opaque
paint p cart 53 66 0 67 49 opaque
paint p cart 53 67 0 68 50 opaque
paint p cart 53 68 0 69 51 opaque
paint p cart 53 69 0 70 52 opaque
paint p cart 53 70 0 71 53 opaque
paint p cart 53 71 0 72 54 opaque
paint p cart 53 72 0 73 55 opaque
paint p cart 53 73 0 74 56 opaque
paint p cart 53 74 0 75 57 opaque
paint p cart 53 75 0 76 58 opaque
paint p cart 53 76 0 77 59 opaque
paint p cart 53 66 52 67 120 opaque
paint p cart 53 67 53 68 121 opaque
paint p cart 53 68 54 69 122 opaque
paint p cart 53 69 55 70 123 opaque
paint p cart 53 70 56 71 124 opaque
paint p cart 53 71 57 72 125 opaque
paint p cart 53 72 58 73 126 opaque
paint p cart 53 73 59 74 127 opaque
paint p cart 53 74 60 75 128 opaque
paint p cart 53 75 61 76 129 opaque
paint p cart 53 76 62 77 130 opaque
paint p cart 53 66 194 67 256 opaque
paint p cart 53 67 195 68 256 opaque
paint p cart 53 68 196 69 256 opaque
paint p cart 53 69 197 70 256 opaque
paint p cart 53 70 198 71 256 opaque
paint p cart 53 71 199 72 256 opaque
paint p cart 53 72 200 73 256 opaque
paint p cart 53 73 201 74 256 opaque
paint p cart 53 74 202 75 256 opaque
paint p cart 53 75 203 76 256 opaque
paint p cart 53 76 204 77 256 opaque
paint o cart 53 194 136 195 204 opaque
paint o cart 53 195 137 196 205 opaque
paint o cart 53 196 138 197 206 opaque
paint o cart 53 197 139 198 207 opaque
paint o cart 53 198 140 199 208 opaque
paint o cart 53 199 141 200 209 opaque
paint o cart 53 200 142 201 210 opaque
paint o cart 53 201 143 202 211 opaque
paint o cart 53 202 144 203 212 opaque
paint o cart 53 203 145 204 213 opaque
paint o cart 53 204 146 205 214 opaque
paint o cart 53 194 207 195 256 opaque
paint o cart 53 195 208 196 256 opaque
paint o cart 53 196 209 197 256 opaque
paint o cart 53 197 210 198 256 opaque
paint o cart 53 198 211 199 256 opaque
paint o cart 53 199 212 200 256 opaque
paint o cart 53 200 213 201 256 opaque
paint o cart 53 201 214 202 256 opaque
paint o cart 53 202 215 203 256 opaque
paint o cart 53 203 216 204 256 opaque
paint o cart 53 204 217 205 256 opaque
paint n cart 54 66 52 67 120 opaque
paint n cart 54 67 53 68 121 opaque
paint n cart 54 68 54 69 122 opaque
paint n cart 54 69 55 70 123 opaque
paint n cart 54 70 56 71 124 opaque
paint n cart 54 71 57 72 125 opaque
paint n cart 54 72 58 73 126 opaque
paint n cart 54 73 59 74 127 opaque
paint n cart 54 74 60 75 128 opaque
paint n cart 54 75 61 76 129 opaque
paint n cart 54 76 62 77 130 opaque
paint n cart 54 66 194 67 256 opaque
paint n cart 54 67 195 68 256 opaque
paint n cart 54 68 196 69 256 opaque
paint n cart 54 69 197 70 256 opaque
paint n cart 54 70 198 71 256 opaque
paint n cart 54 71 199 72 256 opaque
paint n cart 54 72 200 73 256 opaque
paint n cart 54 73 201 74 256 opaque
paint n cart 54 74 202 75 256 opaque
paint n cart 54 75 203 76 256 opaque
paint n cart 54 76 204 77 256 opaque
paint l cart 54 194 0 195 20 opaque
paint l cart 54 195 0 196 21 opaque
paint l cart 54 196 0 197 22 opaque
paint l cart 54 197 0 198 23 opaque
paint l cart 54 198 0 199 24 opaque
paint l cart 54 199 0 200 25 opaque
paint l cart 54 200 0 201 26 opaque
paint l cart 54 201 0 202 27 opaque
paint l cart 54 202 0 203 28 opaque
paint l cart 54 203 0 204 29 opaque
paint l cart 54 204 0 205 30 opaque
paint l cart 54 194 94 195 162 opaque
paint l cart 54 195 95 196 163 opaque
paint l cart 54 196 96 197 164 opaque
paint l cart 54 197 97 198 165 opaque
paint l cart 54 198 98 199 166 opaque
paint l cart 54 199 99 200 167 opaque
paint l cart 54 200 100 201 168 opaque
paint l cart 54 201 101 202 169 opaque
paint l cart 54 202 102 203 170 opaque
paint l cart 54 203 103 204 171 opaque
paint l cart 54 204 104 205 172 opaque
paint g cart 55 66 0 67 48 opaque
paint g cart 55 67 0 68 49 opaque
paint g cart 55 68 0 69 50 opaque
paint g cart 55 69 0 70 51 opaque
paint g cart 55 70 0 71 52 opaque
paint g cart 55 71 0 72 53 opaque
paint g cart 55 72 0 73 54 opaque
paint g cart 55 73 0 74 55 opaque
paint g cart 55 74 0 75 56 opaque
paint g cart 55 75 0 76 57 opaque
paint g cart 55 76 0 77 58 opaque
paint g cart 55 66 122 67 190 opaque
paint g cart 55 67 123 68 191 opaque
paint g cart 55 68 124 69 192 opaque
paint g cart 55 69 125 70 193 opaque
paint g cart 55 70 126 71 194 opaque
paint g cart 55 71 127 72 195 opaque
paint g cart 55 72 128 73 196 opaque
paint g cart 55 73 129 74 197 opaque
paint g cart 55 74 130 75 198 opaque
paint g cart 55 75 131 76 199 opaque
paint g cart 55 76 132 77 200 opaque
paint g cart 55 66 193 67 256 opaque
paint g cart 55 67 194 68 256 opaque
paint g cart 55 68 195 69 256 opaque
paint g cart 55 69 196 70 256 opaque
paint g cart 55 70 197 71 256 opaque
paint g cart 55 71 198 72 256 opaque
paint g cart 55 72 199 73 256 opaque
paint g cart 55 73 200 74 256 opaque
paint g cart 55 74 201 75 256 opaque
paint g cart 55 75 202 76 256 opaque
paint g cart 55 76 203 77 256 opaque
paint b cart 55 194 135 195 203 opaque
paint b cart 55 195 136 196 204 opaque
paint b cart 55 196 137 197 205 opaque
paint b cart 55 197 138 198 206 opaque
paint b cart 55 198 139 199 207 opaque
paint b cart 55 199 140 200 208 opaque
paint b cart 55 200 141 201 209 opaque
paint b cart 55 201 142 202 210 opaque
paint b cart 55 202 143 203 211 opaque
paint b cart 55 203 144 204 212 opaque
paint b cart 55 204 145 205 213 opaque
paint r cart 56 66 0 67 49 opaque
paint r cart 56 67 0 68 50 opaque
paint r cart 56 68 0 69 51 opaque
paint r cart 56 69 0 70 52 opaque
paint r cart 56 70 0 71 53 opaque
paint r cart 56 71 0 72 54 opaque
paint r cart 56 72 0 73 55 opaque
paint r cart 56 73 0 74 56 opaque
paint r cart 56 74 0 75 57 opaque
paint r cart 56 75 0 76 58 opaque
paint r cart 56 76 0 77 59 opaque
paint r cart 56 66 52 67 120 opaque
paint r cart 56 67 53 68 121 opaque
paint r cart 56 68 54 69 122 opaque
paint r cart 56 69 55 70 123 opaque
paint r cart 56 70 56 71 124 opaque
paint r cart 56 71 57 72 125 opaque
paint r cart 56 72 58 73 126 opaque
paint r cart 56 73 59 74 127 opaque
paint r cart 56 74 60 75 128 opaque
paint r cart 56 75 61 76 129 opaque
paint r cart 56 76 62 77 130 opaque
paint r cart 56 66 194 67 256 opaque
paint r cart 56 67 195 68 256 opaque
paint r cart 56 68 196 69 256 opaque
paint r cart 56 69 197 70 256 opaque
paint r cart 56 70 198 71 256 opaque
paint r cart 56 71 199 72 256 opaque
paint r cart 56 72 200 73 256 opaque
paint r cart 56 73 201 74 256 opaque
paint r cart 56 74 202 75 256 opaque
paint r cart 56 75 203 76 256 opaque
paint r cart 56 76 204 77 256 opaque
paint y cart 56 194 134 195 204 opaque
paint y cart 56 195 135 196 205 opaque
paint y cart 56 196 136 197 206 opaque
paint y cart 56 197 137 198 207 opaque
paint y cart 56 198 138 199 208 opaque
paint y cart 56 199 139 200 209 opaque
paint y cart 56 200 140 201 210 opaque
paint y cart 56 201 141 202 211 opaque
paint y cart 56 202 142 203 212 opaque
paint y cart 56 203 143 204 213 opaque
paint y cart 56 204 144 205 214 opaque
paint o cart 57 66 0 67 20 opaque
paint o cart 57 67 0 68 21 opaque
paint o cart 57 68 0 69 22 opaque
paint o cart 57 69 0 70 23 opaque
paint o cart 57 70 0 71 24 opaque
paint o cart 57 71 0 72 25 opaque
paint o cart 57 72 0 73 26 opaque
paint o cart 57 73 0 74 27 opaque
paint o cart 57 74 0 75 28 opaque
paint o cart 57 75 0 76 29 opaque
paint o cart 57 76 0 77 30 opaque
paint o cart 57 66 94 67 162 opaque
paint o cart 57 67 95 68 163 opaque
paint o cart 57 68 96 69 164 opaque
paint o cart 57 69 97 70 165 opaque
paint o cart 57 70 98 71 166 opaque
paint o cart 57 71 99 72 167 opaque
paint o cart 57 72 100 73 168 opaque
paint o cart 57 73 101 74 169 opaque
paint o cart 57 74 102 75 170 opaque
paint o cart 57 75 103 76 171 opaque
paint o cart 57 76 104 77 172 opaque
paint p cart 57 66 236 67 256 opaque
paint p cart 57 67 237 68 256 opaque
paint p cart 57 68 238 69 256 opaque
paint p cart 57 69 239 70 256 opaque
paint p cart 57 70 240 71 256 opaque
paint p cart 57 71 241 72 256 opaque
paint p cart 57 72 242 73 256 opaque
paint p cart 57 73 243 74 256 opaque
paint p cart 57 74 244 75 256 opaque
paint p cart 57 75 245 76 256 opaque
paint p cart 57 76 246 77 256 opaque
paint l cart 57 194 136 195 204 opaque
paint l cart 57 195 137 196 205 opaque
paint l cart 57 196 138 197 206 opaque
paint l cart 57 197 139 198 207 opaque
paint l cart 57 198 140 199 208 opaque
paint l cart 57 199 141 200 209 opaque
paint l cart 57 200 142 201 210 opaque
paint l cart 57 201 143 202 211 opaque
paint l cart 57 202 144 203 212 opaque
paint l cart 57 203 145 204 213 opaque
paint l cart 57 204 146 205 214 opaque
paint l cart 57 194 207 195 256 opaque
paint l cart 57 195 208 196 256 opaque
paint l cart 57 196 209 197 256 opaque
paint l cart 57 197 210 198 256 opaque
paint l cart 57 198 211 199 256 opaque
paint l cart 57 199 212 200 256 opaque
paint l cart 57 200 213 201 256 opaque
paint l cart 57 201 214 202 256 opaque
paint l cart 57 202 215 203 256 opaque
paint l cart 57 203 216 204 256 opaque
paint l cart 57 204 217 205 256 opaque

# Small token cels (token select, the board, player boxes): pewter like the real pieces.
paint T cart 24,25 103 232 164 256 opaque
paint T cart 40,41 64 238 86 256 opaque
paint T cart 42,43 208 232 234 254 opaque

# Title animation. The logo band (screen rows 16-82) is redrawn every few frames from
# one of four copies that differ only in the shine (6D x0, 6C x125, 5B x152, 5A x160,
# each 66x200), so all four get the same colours: board green above and below, with
# Mr. Monopoly's hat in it, and logo red on the banner rows (sheet rows 22-57 of the
# strip). Painting them differently made red blocks flash around the logo.
paint G cart 6D 0 0 66 200 opaque
paint R cart 6D 22 2 58 198 opaque
paint G cart 6C 125 0 191 200 opaque
paint R cart 6C 147 2 183 198 opaque
paint G cart 5B 152 0 218 200 opaque
paint R cart 5B 174 2 210 198 opaque
paint G cart 5A 160 0 226 200 opaque
paint R cart 5A 182 2 218 198 opaque
# While Mr. Monopoly flies in, slices of the lower background (screen rows 99-159) are
# redrawn behind him from these rectangles; they are board, like the rest of it.
paint G cart 58 0 200 62 246 opaque
paint G cart 6C 191 0 251 144 opaque
paint G cart 6E 196 0 256 142 opaque
paint G cart 6F 196 0 256 256 opaque
# Chance card (orange): the animated "?" (57x32 opaque blits from 5C/5D) and the pawn
# under it (5A) are drawn with the card's background, so they take the card's ramp.
paint O cart 5C 48 200 105 256 opaque
paint O cart 5C 128 200 242 232 opaque
paint O cart 5C 128 231 185 256 opaque
paint O cart 5D 48 0 105 7 opaque
paint O cart 5D 0 200 57 232 opaque
paint O cart 5A 16 242 34 254 opaque
paint O cart 5D 0 200 114 256 opaque
paint O cart 59 142 240 160 252 opaque
