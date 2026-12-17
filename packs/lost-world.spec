# The Lost World: Jurassic Park colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Lost World.tgc> --kernel <external BIOS> \
#       packs/lost-world.spec -o packs/lost-world.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# The game starts many screens with a full-screen opaque blit that reuses the last
# source address, so backgrounds show stray artwork from whatever bank that was.
# Ramps seen that way (1, 2, 3, 4, 5, 9, C, H) keep pen 0 black and ramps 1 and 3
# share their lightest pen, so those backgrounds stay plain black (or cream) as on
# the LCD instead of turning into patchwork.
cart B422C5F8 200000
name The Lost World: Jurassic Park

# Pen 2 is the trail field's grass green: the lower field is this screen clear, the
# upper field grass tiles (ramp D), one grey on the LCD.
ramp 1 display 0,0,0 30,55,30 90,140,40 200,170,70 240,220,180
ramp 2 logo 0,0,0 120,25,10 210,60,20 245,190,40 255,245,200
ramp 3 trex 0,0,0 80,55,30 135,95,55 190,150,100 240,220,180
ramp 4 earth 0,0,0 20,40,110 40,100,170 90,160,80 220,235,240
ramp 5 sunset 0,0,0 120,30,40 220,90,40 250,180,70 255,240,180
ramp 6 harding 30,20,10 95,70,40 160,130,80 215,185,130 245,225,190
ramp 7 tembo 20,20,10 70,65,35 120,110,60 185,165,105 235,220,170
# Character-select portraits: drawn as rectangles on the black select screen, so pen 0
# is the screen's black, or each rectangle shows as a tinted box
ramp M harding-portrait 0,0,0 95,70,40 160,130,80 215,185,130 245,225,190
ramp N tembo-portrait 0,0,0 70,65,35 120,110,60 185,165,105 235,220,170
ramp 8 stego 25,30,20 70,80,50 125,125,75 205,150,70 240,215,160
ramp 9 raptor 0,0,0 110,70,35 170,120,60 220,180,110 245,230,190
ramp A vehicle 20,25,25 70,80,80 125,135,130 190,195,185 240,240,230
ramp B humvee 0,0,0 50,60,30 95,110,55 160,170,100 230,230,170
ramp C hud 0,0,0 90,50,20 170,90,30 240,190,60 255,245,200
ramp D grass 20,35,10 50,90,25 90,140,40 150,190,70 210,230,140
ramp E jungle 10,30,15 30,75,35 60,120,50 120,175,80 200,225,150
ramp F trunk 35,22,12 85,55,30 135,95,55 185,150,100 230,210,170
ramp G rock 30,28,25 75,70,60 125,115,100 180,170,150 230,225,210
ramp H sky 0,0,0 80,110,120 130,170,180 190,220,225 245,250,240
ramp I map 0,0,0 40,70,30 80,130,50 150,190,90 230,240,170
ramp J egg 40,30,20 120,90,60 190,160,120 235,215,180 255,250,235
# Nest sky: the sky ramp with the canopy tiles' pale green as its lightest pen, so the
# sky between the trees is one colour whichever bank the backdrop blit reads.
ramp K nestsky 0,0,0 80,110,120 130,170,180 190,220,225 200,225,150
# Trail backdrop (bank 71): blue-grey clouds (pen 1) and a warm setting sun (pen 2)
# on the cream sky of the screen clear.
ramp L dusk 0,0,0 80,110,120 245,170,90 190,220,225 240,220,180

# Kernel artwork: the grid backdrop of the menu screens (full-screen clear) and the
# 8x8 font of the HUD digits.
fill 1 kernel 010000 160 200
fill C kernel 018200 256 16

# Nest area: each frame starts with a full-screen opaque blit that reuses the last
# source address (bank 5A) and wraps within the bank, so the canopy gaps show zero
# pixels from all over bank 5A. Colour those as sky; the paints below override the
# non-zero pixels of the sprites in the bank.
paint K cart 5A 0 0 256 256 opaque

# Banks 17-1F: large striped raptor pieces (with their outline planes), not reached by
# the survey runs; whole banks painted, menu details below override.
paint 9 cart 17,18 0 0 256 256
paint 9 cart 19,1A 0 0 256 256
paint 9 cart 1B,1C 0 0 256 256
paint 9 cart 1D,1E 0 0 256 256
paint 9 cart 1F 0 0 169 256 opaque

# Nest-area sprites no survey reached (bank sweep): Tembo, other dinosaurs, nests.
paint A cart 47,48 0 0 83 159
paint E cart 47,48 0 0 227 256
paint E cart 47,48 135 0 158 125
paint E cart 49,4A 0 0 256 255
paint E cart 4B,4C 109 49 126 73
paint E cart 57,58 0 25 19 51
paint E cart 57,58 0 130 137 256
paint E cart 5B,5C 0 0 111 27
paint F cart 57,58 50 220 72 256
paint C cart 49,4A 50 177 58 187
paint C cart 4B,4C 40 110 43 121
paint C cart 4B,4C 40 168 43 179
paint C cart 4B,4C 44 110 51 122
paint C cart 4B,4C 44 168 51 180
paint C cart 4B,4C 47 83 51 94
paint C cart 4B,4C 47 140 51 151
paint C cart 4B,4C 127 16 133 31
paint C cart 4B,4C 127 57 133 72
paint C cart 4B,4C 133 68 152 94
paint C cart 4B,4C 201 120 217 125
paint C cart 4B,4C 202 157 216 164
paint C cart 4B,4C 203 114 215 121
paint C cart 4B,4C 215 31 223 42
paint C cart 4B,4C 215 73 223 84
paint C cart 4D,4E 48 23 56 34
paint C cart 4D,4E 48 76 56 87
paint C cart 51,52 227 13 232 27
paint C cart 51,52 233 6 237 24
paint C cart 51,52 238 6 243 29
paint C cart 53,54 44 204 55 212
paint C cart 53,54 44 248 55 256
paint C cart 53,54 121 38 137 43
paint C cart 53,54 122 77 136 84
paint C cart 53,54 123 32 135 39
paint C cart 55,56 94 249 177 254
paint C cart 55,56 221 221 225 232
paint C cart 55,56 222 122 226 133
paint C cart 55,56 239 134 254 252
paint C cart 57,58 0 126 15 143
paint C cart 57,58 82 0 256 56
paint C cart 57,58 170 186 256 254
paint C cart 59,5A 0 212 15 229
paint C cart 59,5A 31 13 36 27
paint C cart 59,5A 37 6 41 24
paint C cart 59,5A 42 6 47 29
paint C cart 59,5A 227 214 254 256
paint C cart 5B,5C 208 241 221 256
paint C cart 5D,5E 109 247 119 253
paint C cart 5D,5E 129 235 136 241
paint C cart 5D,5E 130 240 139 249
paint 7 cart 47,48 183 0 256 112
paint 7 cart 49,4A 0 185 47 230
paint 7 cart 49,4A 0 230 101 256
paint 7 cart 49,4A 58 185 105 230
paint 7 cart 49,4A 101 230 166 255
paint 7 cart 4B,4C 0 105 39 134
paint 7 cart 4B,4C 0 134 39 163
paint 7 cart 4B,4C 0 163 39 190
paint 7 cart 4B,4C 0 162 196 239
paint 7 cart 4B,4C 62 82 198 144
paint 7 cart 4B,4C 63 135 196 173
paint 7 cart 4B,4C 64 0 126 41
paint 7 cart 4B,4C 64 41 108 82
paint 7 cart 4B,4C 133 94 198 115
paint 7 cart 4B,4C 133 189 196 216
paint 7 cart 4B,4C 133 216 195 250
paint 7 cart 4B,4C 155 0 255 29
paint 7 cart 4B,4C 155 42 255 74
paint 7 cart 4B,4C 198 84 255 113
paint 7 cart 4B,4C 198 125 255 158
paint 7 cart 4B,4C 198 164 255 202
paint 7 cart 4B,4C 198 229 255 256
paint 7 cart 4D,4E 0 0 235 82
paint 7 cart 4D,4E 0 106 60 170
paint 7 cart 4D,4E 0 170 60 234
paint 7 cart 4D,4E 0 234 60 256
paint 7 cart 4D,4E 60 23 121 56
paint 7 cart 4D,4E 60 115 235 185
paint 7 cart 4D,4E 121 82 255 256
paint 7 cart 4D,4E 178 0 255 92
paint 7 cart 4D,4E 178 92 235 122
paint 7 cart 4F,50 0 0 112 120
paint 7 cart 4F,50 0 87 56 129
paint 7 cart 4F,50 0 120 255 192
paint 7 cart 4F,50 0 189 222 256
paint 7 cart 4F,50 7 36 18 44
paint 7 cart 4F,50 112 0 167 43
paint 7 cart 4F,50 112 0 256 84
paint 7 cart 4F,50 112 177 255 256
paint 7 cart 4F,50 167 84 222 136
paint 7 cart 4F,50 222 64 256 141
paint 7 cart 51,52 0 0 101 64
paint 7 cart 51,52 0 21 51 42
paint 7 cart 51,52 0 42 51 79
paint 7 cart 51,52 0 79 51 116
paint 7 cart 51,52 0 116 150 256
paint 7 cart 51,52 51 228 150 256
paint 7 cart 51,52 101 127 150 154
paint 7 cart 51,52 101 157 197 208
paint 7 cart 51,52 150 193 255 256
paint 7 cart 51,52 197 39 256 72
paint 7 cart 51,52 197 72 256 132
paint 7 cart 51,52 197 132 256 192
paint 7 cart 53,54 0 212 79 253
paint 7 cart 53,54 40 0 189 110
paint 7 cart 53,54 40 168 118 201
paint 7 cart 53,54 79 200 189 256
paint 7 cart 53,54 80 144 118 172
paint 7 cart 53,54 118 84 156 123
paint 7 cart 53,54 118 180 156 208
paint 7 cart 55,56 0 154 63 212
paint 7 cart 55,56 0 212 32 255
paint 7 cart 55,56 185 0 239 42
paint 7 cart 55,56 185 0 256 134
paint 7 cart 55,56 185 213 213 242
paint 7 cart 57,58 0 220 50 256
paint 7 cart 57,58 15 100 75 130
paint 7 cart 57,58 22 0 82 30
paint 7 cart 57,58 22 51 82 81
paint 7 cart 57,58 75 55 137 130
paint 7 cart 57,58 170 225 216 256
paint 7 cart 57,58 216 0 256 28
paint 7 cart 59,5A 0 4 30 37
paint 7 cart 59,5A 0 28 229 124
paint 7 cart 59,5A 0 69 60 93
paint 7 cart 59,5A 0 148 58 189
paint 7 cart 59,5A 0 205 172 256
paint 7 cart 59,5A 15 189 58 217
paint 7 cart 59,5A 60 0 117 30
paint 7 cart 59,5A 60 58 174 89
paint 7 cart 59,5A 60 87 173 128
paint 7 cart 59,5A 60 118 117 147
paint 7 cart 59,5A 60 147 173 213
paint 7 cart 59,5A 60 176 117 205
paint 7 cart 59,5A 117 0 255 29
paint 7 cart 59,5A 117 128 173 159
paint 7 cart 59,5A 172 212 226 253
paint 7 cart 59,5A 179 179 226 204
paint 7 cart 5B,5C 0 21 111 97
paint 7 cart 5B,5C 0 27 251 212
paint 7 cart 5B,5C 0 199 56 252
paint 7 cart 5B,5C 111 0 158 27
paint 7 cart 5B,5C 158 0 255 75
paint 7 cart 5B,5C 158 128 206 165
paint 7 cart 5B,5C 206 102 251 129
paint 7 cart 5B,5C 206 129 249 170
paint 7 cart 5B,5C 208 211 251 239
paint 7 cart 5D,5E 0 0 153 72
paint 7 cart 5D,5E 0 35 41 70
paint 7 cart 5D,5E 0 66 81 100
paint 7 cart 5D,5E 0 94 79 133
paint 7 cart 5D,5E 0 128 39 166
paint 7 cart 5D,5E 0 166 39 195
paint 7 cart 5D,5E 0 195 39 223
paint 7 cart 5D,5E 0 223 38 253
paint 7 cart 5D,5E 41 133 79 163
paint 7 cart 5D,5E 41 163 79 190
paint 7 cart 5D,5E 41 190 78 221
paint 7 cart 5D,5E 41 221 78 250
paint 7 cart 5D,5E 83 189 124 256
paint 7 cart 5D,5E 116 42 152 76
paint 9 cart 47,48 223 112 256 174
paint 9 cart 47,48 227 174 253 256
paint 9 cart 49,4A 108 167 166 230
paint 9 cart 49,4A 166 167 231 255
paint 9 cart 49,4A 198 167 230 230
paint 9 cart 51,52 51 63 150 128
paint 9 cart 51,52 51 128 150 191
paint 9 cart 51,52 101 0 150 63
paint 9 cart 51,52 150 0 226 65
paint 9 cart 51,52 150 113 197 157
paint 9 cart 53,54 0 0 40 57
paint 9 cart 53,54 0 57 40 113
paint 9 cart 53,54 0 113 40 225
paint 9 cart 53,54 40 56 79 112
paint 9 cart 53,54 40 110 118 168
paint 9 cart 53,54 156 62 222 154
paint 9 cart 53,54 189 0 222 62
paint 9 cart 53,54 222 0 255 126
paint 9 cart 55,56 0 0 94 157
paint 9 cart 55,56 32 199 63 256
paint 9 cart 55,56 63 71 94 134
paint 9 cart 55,56 63 134 94 195
paint 9 cart 55,56 63 195 94 256
paint 9 cart 55,56 94 0 155 82
paint 9 cart 55,56 94 63 125 126
paint 9 cart 55,56 94 126 125 188
paint 9 cart 55,56 94 188 125 248
paint 9 cart 55,56 125 82 239 246
paint 9 cart 55,56 155 0 185 63
paint 9 cart 55,56 155 63 185 125
paint 9 cart 57,58 137 176 169 252
paint 9 cart 59,5A 174 124 226 179
paint 9 cart 59,5A 229 105 254 166
paint 9 cart 59,5A 229 166 254 214
paint 9 cart 5B,5C 0 45 51 103
paint 9 cart 5B,5C 0 150 120 256
paint 9 cart 5B,5C 120 172 208 247
paint 9 cart 5D,5E 84 72 168 137
paint 9 cart 5D,5E 153 0 184 38
paint 8 cart 59,5A 229 27 254 105
paint 8 cart 5D,5E 84 104 147 189
paint 8 cart 7C,7D 69 189 111 234
paint 8 cart 7E,7F 0 0 71 165
paint 8 cart 7E,7F 0 0 252 227
paint 8 cart 7E,7F 0 218 117 247
paint 8 cart 7E,7F 24 43 56 74
paint 8 cart 7E,7F 131 179 183 253
paint 8 cart 7E,7F 194 119 251 253
paint J cart 4B,4C 0 0 64 105
paint J cart 4D,4E 0 57 121 115
paint J cart 4D,4E 61 185 96 209
paint J cart 51,52 150 65 197 113
paint J cart 53,54 118 123 256 254
paint J cart 57,58 129 55 216 176
paint J cart 57,58 170 56 256 187

# Trail sprites no survey reached: other vehicles, riders, dinosaurs, scenery.
paint C cart 62,63 0 0 137 256
paint C cart 62,63 39 0 194 88
paint C cart 62,63 108 0 256 254
paint D cart 62,63 37 167 86 249
paint D cart 64,65 92 223 114 249
paint D cart 64,65 188 42 217 76
paint D cart 64,65 188 119 204 154
paint D cart 64,65 190 76 204 95
paint D cart 64,65 195 96 204 114
paint D cart 64,65 204 76 213 88
paint D cart 64,65 217 59 230 65
paint D cart 64,65 225 63 234 74
paint D cart 64,65 234 53 251 68
paint D cart 64,65 235 67 249 80
paint D cart 64,65 237 41 249 59
paint D cart 64,65 239 73 250 91
paint E cart 62,63 91 240 100 255
paint E cart 64,65 0 0 255 253
paint E cart 64,65 22 161 26 167
paint E cart 64,65 122 197 204 250
paint E cart 64,65 185 154 219 192
paint E cart 66,67 0 0 121 81
paint E cart 66,67 0 79 59 145
paint E cart 66,67 0 145 91 256
paint E cart 66,67 59 79 102 148
paint E cart 66,67 92 148 101 162
paint E cart 66,67 239 224 256 232
paint G cart 62,63 75 201 91 243
paint G cart 62,63 119 202 132 235
paint A cart 6C,6D 104 182 164 254
paint A cart 6C,6D 124 117 213 182
paint A cart 6C,6D 164 182 220 253
paint A cart 6E,6F 0 61 206 233
paint A cart 6E,6F 0 153 52 224
paint A cart 6E,6F 148 0 204 61
paint A cart 6E,6F 204 0 255 62
paint A cart 6E,6F 206 62 255 121
paint 7 cart 6C,6D 105 79 174 117
paint 7 cart 6C,6D 213 117 254 150
paint 7 cart 6E,6F 0 224 46 250
paint 9 cart 66,67 92 153 253 256
paint 9 cart 68,69 81 160 114 193
paint 9 cart 68,69 113 0 254 74
paint 9 cart 68,69 236 160 253 174
paint 9 cart 6A,6B 0 0 175 52
paint 9 cart 6A,6B 0 52 101 101
paint 9 cart 6A,6B 0 101 105 150
paint 9 cart 6A,6B 165 124 242 164
paint 9 cart 6A,6B 181 76 241 123
paint 9 cart 6A,6B 238 164 254 186
paint 9 cart 6C,6D 0 60 75 101
paint 9 cart 6C,6D 0 100 75 181
paint 9 cart 6C,6D 0 136 35 172
paint 9 cart 6C,6D 0 172 72 201
paint 9 cart 6C,6D 0 201 34 226
paint 9 cart 6C,6D 0 226 34 247
paint 9 cart 6C,6D 56 0 120 87
paint 9 cart 6C,6D 75 111 124 169
paint 9 cart 6C,6D 119 31 137 45
paint 9 cart 6C,6D 119 45 138 60
paint 9 cart 6C,6D 120 0 248 31
paint 9 cart 6C,6D 175 73 233 117
paint 8 cart 68,69 0 0 113 53
paint 8 cart 68,69 0 53 112 107
paint 8 cart 68,69 0 107 116 159
paint 8 cart 68,69 0 159 175 254
paint 8 cart 68,69 116 74 209 135
paint 8 cart 68,69 116 135 210 194
paint 8 cart 68,69 210 160 254 191
paint 8 cart 6A,6B 84 124 165 204
paint 8 cart 6A,6B 101 45 174 86
paint 8 cart 6A,6B 105 86 181 124
paint 8 cart 6C,6D 34 216 104 256
paint 8 cart 6C,6D 35 199 71 217
paint 8 cart 6C,6D 105 60 129 79
paint 8 cart 6C,6D 138 31 199 62

# Remaining tiles, font and title-sequence artwork from the bank sweep.
paint E cart 40 0 0 256 256
paint F cart 40 196 230 255 250
paint F cart 40 199 105 217 110
paint E cart 41 0 0 256 256
paint E cart 41 0 211 4 224
paint E cart 41 5 212 8 224
paint E cart 41 132 93 136 98
paint E cart 41 178 168 241 235
paint E cart 41 213 240 251 256
paint E cart 41 244 205 253 226
paint E cart 41 245 161 253 201
paint E cart 41 245 235 253 240
paint E cart 41 247 4 256 10
paint E cart 42 0 0 255 256
paint E cart 42 125 103 130 123
paint E cart 43 0 0 256 256
paint E cart 43 125 32 129 39
paint E cart 43 134 34 138 44
paint E cart 43 183 200 207 256
paint E cart 43 207 240 211 251
paint E cart 43 224 234 250 255
paint E cart 43 242 0 256 33
paint G cart 44 0 0 33 32
paint E cart 44 0 0 253 256
paint F cart 44 0 200 33 250
paint F cart 44 0 252 31 256
paint E cart 44 203 0 256 97
paint F cart 44 225 193 254 222
paint E cart 44 225 222 254 256
paint E cart 44 236 5 243 17
paint G cart 45 0 0 254 256
paint G cart 45 35 121 41 127
paint E cart 45 174 170 243 204
paint G cart 45 202 23 206 27
paint E cart 46 0 0 90 250
paint F cart 46 72 29 105 70
paint 1 cart 60 1 97 15 104
paint 1 cart 60 1 208 15 256
paint 1 cart 60 17 0 31 39
paint 1 cart 60 17 40 31 88
paint 1 cart 60 34 1 46 7
paint 1 cart 60 34 17 46 23
paint 1 cart 60 34 25 46 31
paint 1 cart 60 34 33 46 39
paint 1 cart 60 34 41 46 47
paint 1 cart 60 34 49 46 55
paint 1 cart 60 34 57 46 63
paint 1 cart 60 34 65 46 71
paint 1 cart 60 34 73 46 79
paint 1 cart 60 34 98 46 103
paint 1 cart 60 34 209 46 215
paint 1 cart 60 34 217 46 223
paint 1 cart 60 50 9 62 15
paint 1 cart 60 95 12 108 17
paint 1 cart 60 99 19 108 21
paint 1 cart 60 101 9 107 12
paint 1 cart 60 104 0 113 4
paint 9 cart 60 139 146 224 195
paint F cart 60 139 195 189 234
paint 1 cart 60 140 9 152 14
paint 1 cart 60 144 16 154 19
paint 1 cart 60 145 21 151 24
paint 1 cart 60 147 0 155 6
paint A cart 60 193 0 255 68
paint 9 cart 60 193 98 221 125
paint 9 cart 60 231 39 250 74
paint 1 cart 61 0 112 16 128
paint 1 cart 61 2 217 14 223
paint 1 cart 61 2 225 14 231
paint 1 cart 61 2 233 14 239
paint 1 cart 61 18 1 30 7
paint 1 cart 61 18 9 30 15
paint 1 cart 61 18 49 30 55
paint 1 cart 61 18 65 30 71
paint 1 cart 61 18 73 30 79
paint 1 cart 61 18 81 30 87
paint 1 cart 61 32 112 48 130
paint 1 cart 61 33 0 47 8
paint 1 cart 61 33 16 47 80
paint 1 cart 61 33 97 47 104
paint 1 cart 61 33 208 47 256
paint 1 cart 61 49 0 63 39
paint 1 cart 61 49 40 63 88
paint 1 cart 61 50 96 57 101
paint 1 cart 61 50 108 57 112
paint 1 cart 61 50 113 57 118
paint 1 cart 61 65 211 72 215
paint 1 cart 61 75 210 93 254
paint 1 cart 61 103 203 123 211
paint 1 cart 61 128 201 132 207
paint 1 cart 61 134 208 138 217
paint 1 cart 61 140 196 165 232
paint 1 cart 61 157 207 164 213
paint 1 cart 61 165 213 189 215
paint 1 cart 61 233 46 238 73
paint 1 cart 61 235 22 238 32
paint 1 cart 61 239 54 247 60
paint D cart 70 0 0 163 254
paint D cart 70 163 0 168 200
paint D cart 70 171 0 179 200
paint D cart 70 179 0 254 200
paint D cart 70 201 0 229 46
paint D cart 70 202 153 224 178
paint D cart 70 202 181 215 191
paint D cart 70 203 33 207 39
paint D cart 70 205 178 214 182
paint D cart 70 206 124 216 147
paint D cart 70 208 43 218 47
paint D cart 70 208 82 222 93
paint D cart 70 213 102 221 107
paint D cart 70 213 135 229 163
paint D cart 70 216 25 221 32
paint D cart 70 216 172 229 186
paint D cart 70 218 38 226 47
paint D cart 70 220 82 229 88
paint D cart 70 220 189 225 193
paint D cart 70 222 40 229 69
paint D cart 70 223 163 229 171
paint L cart 71 0 0 128 212
paint L cart 71 41 0 47 15
paint L cart 71 128 0 149 200
paint L cart 71 133 27 136 48
paint L cart 71 144 36 148 46
paint L cart 71 144 155 147 171
paint L cart 71 144 172 147 200
paint L cart 71 151 59 153 74
paint L cart 71 154 25 158 68
paint L cart 71 154 81 158 121
paint L cart 71 159 33 163 73
paint L cart 71 159 86 163 129
paint L cart 71 165 0 169 43
paint L cart 71 165 56 169 96
paint L cart 71 172 54 180 107
paint L cart 71 180 0 188 43
paint L cart 71 180 53 188 96
paint L cart 71 188 67 192 110
paint L cart 71 188 123 192 163
paint L cart 71 192 0 203 94
paint L cart 71 205 26 208 70
paint L cart 71 205 102 214 196
paint L cart 71 208 0 213 91
paint L cart 71 213 6 218 102
paint 1 cart 72 217 191 227 201
paint 1 cart 72 247 121 254 125
paint 1 cart 72 247 126 254 130
paint 1 cart 72 247 131 254 135
paint 1 cart 72 247 136 254 140
paint 1 cart 72 247 141 254 145
paint 1 cart 72 247 146 254 150
paint 1 cart 72 247 168 254 177
paint 1 cart 72 247 182 254 186
paint 1 cart 72 247 187 254 191
paint 3 cart 74 0 0 225 254
paint 1 cart 74 238 223 242 232
paint 1 cart 74 241 199 250 226
paint 1 cart 74 247 0 254 5
paint 1 cart 74 247 6 254 10
paint 1 cart 74 247 16 254 20
paint 1 cart 74 247 21 254 25
paint 1 cart 74 247 30 254 34
paint 1 cart 74 247 35 254 39
paint 1 cart 74 247 40 254 44
paint 1 cart 74 247 51 254 55
paint 1 cart 74 247 61 254 65
paint 1 cart 74 249 180 255 202
paint 4 cart 75 0 200 146 240
paint 4 cart 75 146 26 256 256
paint 4 cart 75 153 207 159 216
paint 4 cart 75 160 0 255 62
paint 4 cart 75 217 226 226 239
paint 1 cart 75 232 206 246 224
paint 4 cart 75 235 0 250 9
paint 4 cart 75 235 169 254 194
# bank 76 is intro T-rex artwork; its screen-clear blits show any part of it
paint 3 cart 76 0 0 256 256 opaque
paint 3 cart 76 0 200 161 256
paint 3 cart 76 60 240 73 254
paint 3 cart 76 167 46 253 190
paint 3 cart 77 0 0 182 238
paint 3 cart 77 14 200 18 208
paint 3 cart 77 14 200 55 241
paint 3 cart 77 49 200 65 221
paint 3 cart 77 65 200 87 236
paint 3 cart 77 84 209 101 220
paint 3 cart 77 84 228 115 249
paint 3 cart 77 95 201 109 226
paint 3 cart 77 118 210 133 225
paint 3 cart 77 126 223 135 228
paint 4 cart 77 160 0 254 192
paint 4 cart 77 175 221 224 251
paint 4 cart 77 212 184 251 214
paint 4 cart 77 217 221 223 229
paint 4 cart 77 220 113 247 156
paint 4 cart 77 240 147 247 156
paint 3 cart 78 0 0 223 256
paint 3 cart 79 0 0 144 182
paint 3 cart 79 0 219 6 225
paint 3 cart 79 0 225 42 250
paint 3 cart 79 3 200 117 254
paint 3 cart 79 41 236 56 250
paint 3 cart 79 47 225 58 235
paint 3 cart 79 100 219 144 250
paint 2 cart 79 103 2 151 62
paint 2 cart 79 129 36 137 45
paint 2 cart 79 141 0 159 64
paint 2 cart 79 192 174 193 187
paint 2 cart 79 195 181 196 201
paint 2 cart 79 195 203 196 215
paint 2 cart 79 198 168 199 185
paint 2 cart 79 201 179 202 191
paint 2 cart 79 204 165 205 194
paint 4 cart 79 211 162 255 243
paint 4 cart 79 240 230 249 239
paint 3 cart 7A 0 0 243 247
paint 3 cart 7A 73 235 125 253
paint 4 cart 7A 199 229 208 234
paint 4 cart 7A 206 128 248 153
paint 4 cart 7A 243 0 253 20
paint E cart 7B 0 0 254 252
paint E cart 7B 0 141 91 237
paint E cart 7B 148 174 164 224
paint E cart 7B 164 189 208 222
paint E cart 7B 212 149 253 181
paint 1 cart 60 48 24 209 225 opaque  # 193
# the intro T-rex's lower jaw (two halves, drawn over the head)
paint 3 cart 60 64 0 193 146
paint H cart 61 64 0 225 201 opaque  # 242
paint H cart 6F 0 0 161 201 opaque  # 348
paint 3 cart 72 0 0 161 201 opaque  # 360
paint 3 cart 75 0 0 161 201 opaque  # 400
paint 3 cart 76 61 0 222 201 opaque  # 412
paint H cart 63 144 0 256 201 opaque  # 290
paint 1 cart 1F 169 0 256 201 opaque  # 4
paint 3 cart 76 126 124 256 256 opaque  # 413
paint 3 cart 77 0 0 81 157 opaque  # 417
paint 1 cart 74 0 178 161 256 opaque  # 391
paint 3 cart 6F 164 121 256 256 opaque  # 349
paint B cart 7B 0 0 88 137 opaque  # 440
paint 1 cart 18 123 173 256 256 opaque  # 1
paint 3 cart 74 48 0 131 132 opaque  # 392
paint 3 cart 76 0 0 61 150 opaque  # 414
paint 3 cart 74 0 0 48 178 opaque  # 393
paint 3 cart 72 4 200 164 251 opaque  # 361
paint 4 cart 79 160 0 221 129 opaque  # 430
paint 4 cart 7A 122 0 183 129 opaque  # 436
paint 4 cart 7A 61 0 122 129 opaque  # 437
paint 4 cart 7A 0 0 61 129 opaque  # 438
paint N cart 78 0 155 126 217 opaque  # 426
paint 4 cart 78 126 0 187 128 opaque  # 427
paint 4 cart 78 126 128 187 256 opaque  # 428
paint 1 cart 73 0 200 152 251 opaque  # 376
paint 3 cart 73 160 0 254 81 opaque  # 377
paint 2 cart 72 160 0 201 170 opaque  # 362
paint 3 cart 73 66 99 153 167 opaque  # 379
paint 3 cart 73 160 178 255 240 opaque  # 380
paint 1 cart 74 160 68 229 152 opaque  # 395
paint H cart 63 197 164 256 256 opaque  # 291
paint 8 cart 7C 0 0 55 97 opaque  # 441
paint 2 cart 7A 183 0 224 128 opaque  # 439
paint M cart 70 34 200 153 242 opaque  # 350
paint 5 cart 74 184 152 233 254 opaque  # 396
paint G cart 45 95 109 230 143 opaque  # 35
paint 2 cart 78 187 0 220 136 opaque  # 429
paint 3 cart 73 0 105 66 168 opaque  # 381
paint 8 cart 7C 0 97 59 167 opaque  # 442
paint 3 cart 76 0 200 118 233 opaque  # 415
paint 1 cart 1F 122 227 256 256 opaque  # 5
paint C cart 5C 0 234 161 256 opaque  # 175
paint 3 cart 73 31 0 112 42 opaque  # 382
paint 3 cart 73 0 0 31 105 opaque  # 383
paint E cart 46 0 107 36 195 opaque  # 38
paint 1 cart 75 243 26 256 227 opaque  # 401
paint 4 cart 74 233 68 253 180 opaque  # 397
paint 3 cart 74 48 132 104 172 opaque  # 398
paint 4 cart 77 160 0 180 112 opaque  # 418
paint 4 cart 77 180 0 200 112 opaque  # 419
paint 4 cart 77 220 0 240 112 opaque  # 420
paint 4 cart 77 200 0 220 112 opaque  # 421
paint 4 cart 79 221 0 241 112 opaque  # 431
paint 5 cart 79 221 112 245 202 opaque  # 432
paint 3 cart 73 66 167 128 200 opaque  # 384
paint 3 cart 76 235 0 253 112 opaque  # 416
paint 2 cart 79 160 155 181 251 opaque  # 433
paint 3 cart 73 82 42 124 84 opaque  # 385
paint 4 cart 73 237 81 256 171 opaque  # 386
paint 4 cart 75 213 26 228 140 opaque  # 402
paint 4 cart 75 198 26 213 139 opaque  # 403
paint 4 cart 75 160 26 179 115 opaque  # 404
paint 4 cart 75 179 26 198 115 opaque  # 405
paint 4 cart 72 216 0 231 112 opaque  # 363
paint 4 cart 72 201 0 216 112 opaque  # 364
paint 4 cart 75 160 115 179 202 opaque  # 406
paint 4 cart 75 228 26 243 136 opaque  # 407
paint 4 cart 75 179 115 198 199 opaque  # 408
paint 1 cart 79 160 129 221 155 opaque  # 434
paint 4 cart 72 231 0 246 105 opaque  # 365
paint 4 cart 75 198 140 217 222 opaque  # 409
paint 3 cart 73 31 42 58 99 opaque  # 387
paint 3 cart 73 112 0 151 36 opaque  # 388
paint 3 cart 73 58 42 82 99 opaque  # 389
paint 3 cart 73 173 240 256 256 opaque  # 390
paint E cart 41 41 164 58 236 opaque  # 12
paint 1 cart 79 53 200 117 219 opaque  # 435
paint 4 cart 72 231 105 246 185 opaque  # 366
paint 4 cart 72 201 112 215 191 opaque  # 367
paint 4 cart 77 240 0 254 79 opaque  # 422
paint 4 cart 77 160 112 174 191 opaque  # 423
paint 4 cart 72 215 112 229 190 opaque  # 368
paint E cart 44 228 152 253 191 opaque  # 31
paint 1 cart 77 174 112 220 133 opaque  # 424
paint F cart 42 148 233 190 248 opaque  # 18
paint C cart 62 0 0 3 200 opaque  # 259
paint C cart 62 3 0 6 200 opaque  # 260
paint C cart 62 6 0 9 200 opaque  # 261
paint 1 cart 1F 122 209 153 228 opaque  # 6
paint E cart 42 190 200 201 248 opaque  # 19
paint G cart 45 123 240 155 256 opaque  # 36
paint E cart 41 225 30 256 45 opaque  # 15
paint D cart 62 140 164 197 172 opaque  # 264
paint D cart 62 140 172 197 180 opaque  # 265
paint D cart 62 140 180 197 188 opaque  # 266
paint C cart 5A 227 241 256 256 opaque  # 162
paint 4 cart 72 247 213 256 256 opaque  # 371
paint E cart 43 204 200 211 233 opaque  # 26
paint C cart 70 11 240 34 248 opaque  # 352
paint 4 cart 72 247 197 255 205 opaque  # 373
paint 4 cart 72 247 205 255 213 opaque  # 374
paint L cart 71 201 102 205 112 opaque  # 359
paint 1 cart 72 188 178 198 182 opaque  # 375
paint E cart 44 69 0 204 153  # 29
paint G cart 49,4A 0 0 129 86  # 46
paint 3 cart 6E 164 121 249 248  # 346
paint 1 cart 73 160 81 237 178  # 378
paint 8 cart 66,67 102 83 167 175  # 295
paint I cart 74 160 0 247 68  # 394
paint E cart 46 0 29 72 107  # 37
paint 8 cart 66,67 121 0 186 83  # 296
paint 8 cart 66,67 92 175 160 253  # 297
paint 8 cart 68,69 0 159 54 254  # 306
paint 8 cart 66,67 184 83 248 153  # 298
paint 8 cart 66,67 184 153 246 224  # 299
paint E cart 4D,4E 60 115 121 185  # 72
paint 8 cart 6A,6B 0 150 67 212  # 316
paint 8 cart 6A,6B 0 52 84 101  # 317
paint E cart 57,58 0 160 68 220  # 144
paint 8 cart 68,69 175 194 241 255  # 307
paint 8 cart 68,69 194 0 254 63  # 308
paint 8 cart 68,69 116 74 176 135  # 309
paint 8 cart 68,69 116 135 178 194  # 310
paint 8 cart 68,69 81 194 143 253  # 311
paint 8 cart 7C,7D 0 167 69 216  # 443
paint 8 cart 6A,6B 100 0 175 45  # 318
paint E cart 59,5A 0 90 58 148  # 154
paint E cart 42 148 153 190 233  # 16
paint 8 cart 6C,6D 0 0 56 60  # 329
paint 8 cart 6A,6B 0 212 76 256  # 319
paint L cart 71 148 163 205 220  # 354
paint 8 cart 7C,7D 55 0 87 97  # 444
paint 8 cart 7C,7D 114 0 154 77  # 445
paint 8 cart 6A,6B 175 0 256 38  # 320
paint 8 cart 6A,6B 84 204 144 255  # 321
paint 8 cart 7E,7F 0 0 71 43  # 474
paint 8 cart 6A,6B 175 38 254 76  # 322
paint 8 cart 6A,6B 159 165 238 202  # 323
paint E cart 44 137 161 228 193  # 30
paint 8 cart 7C,7D 231 116 256 228  # 446
paint E cart 66,67 50 149 92 214  # 300
paint E cart 42 140 66 193 116  # 17
paint E cart 53,54 156 0 189 80  # 114
paint D cart 62 195 0 218 112  # 250
paint F cart 4F,50 222 179 255 256  # 90
paint 8 cart 7C,7D 87 0 114 94  # 447
paint G cart 47,48 91 159 117 256  # 39
paint 8 cart 49,4A 0 86 31 167  # 47
paint 8 cart 49,4A 31 86 62 167  # 48
paint A cart 6E 115 120 164 170  # 347
paint 8 cart 6A,6B 144 204 192 255  # 324
paint E cart 55,56 185 167 238 213  # 126
paint 8 cart 68,69 209 63 255 116  # 312
paint 8 cart 49,4A 152 86 182 167  # 49
paint 8 cart 49,4A 122 86 152 167  # 50
paint 6 cart 4F,50 0 44 56 87  # 91
paint D cart 41 225 45 255 122  # 10
paint 8 cart 49,4A 210 86 238 167  # 51
paint 8 cart 49,4A 182 86 210 167  # 52
paint 8 cart 6A,6B 192 202 240 249  # 325
paint 8 cart 6A,6B 0 101 46 150  # 326
paint 8 cart 55,56 63 0 94 71  # 127
paint E cart 66,67 0 173 43 224  # 301
paint F cart 4F,50 222 0 256 64  # 92
paint 8 cart 6A,6B 0 0 41 52  # 327
paint 6 cart 57,58 82 55 129 100  # 145
paint 8 cart 7C,7D 69 141 113 189  # 448
paint 6 cart 4D,4E 121 82 178 119  # 73
paint 8 cart 53,54 222 186 253 254  # 115
paint 6 cart 4F,50 112 85 167 123  # 93
paint D cart 43 137 174 163 254  # 20
paint 8 cart 68,69 210 116 256 160  # 313
paint 8 cart 7C,7D 59 97 104 141  # 449
paint 6 cart 4F,50 56 120 112 155  # 94
paint D cart 40 140 0 248 18  # 7
paint 8 cart 6C,6D 199 31 245 73  # 330
paint F cart 43 0 156 119 172  # 21
paint 8 cart 6C,6D 56 30 119 60  # 331
paint 8 cart 66,67 203 0 255 36  # 302
paint 8 cart 66,67 203 36 255 72  # 303
paint F cart 43 0 241 130 255  # 22
paint E cart 64,65 0 200 34 253  # 292
paint 8 cart 68,69 113 0 137 74  # 314
paint D cart 62 19 147 37 245  # 251
paint 6 cart 5B,5C 208 170 251 211  # 164
paint 8 cart 66,67 0 224 55 256  # 304
paint 8 cart 7C,7D 154 0 198 40  # 450
paint 6 cart 4D,4E 178 122 235 152  # 74
paint D cart 62 218 0 233 112  # 252
paint 8 cart 5D,5E 84 137 116 189  # 181
paint D cart 62 37 170 58 249  # 253
paint 8 cart 6C,6D 129 62 175 98  # 332
paint 6 cart 4D,4E 178 181 235 210  # 75
paint 6 cart 59,5A 117 29 174 58  # 155
paint 8 cart 7C,7D 114 77 142 136  # 451
paint 6 cart 49,4A 36 230 101 255  # 53
paint 6 cart 51,52 197 193 255 221  # 102
paint 6 cart 55,56 185 84 239 114  # 128
paint 6 cart 4B,4C 0 190 64 215  # 68
paint L cart 71 230 0 238 200  # 355
paint 6 cart 53,54 79 69 118 110  # 116
paint 8 cart 7C,7D 142 77 164 148  # 452
paint 6 cart 4B,4C 198 202 255 229  # 69
paint C cart 62 144 0 162 85  # 254
paint 8 cart 7C,7D 198 0 236 40  # 453
paint 6 cart 51,52 101 96 150 127  # 103
paint D cart 41 23 163 41 247  # 11
paint 6 cart 4F,50 167 30 222 57  # 95
paint 8 cart 7C,7D 164 73 191 128  # 454
paint 8 cart 5D,5E 83 189 105 256  # 182
paint F cart 40 169 133 195 189  # 8
paint 8 cart 7C,7D 113 136 142 186  # 455
paint 8 cart 7C,7D 0 216 53 243  # 456
paint 6 cart 51,52 51 228 101 255  # 104
paint 8 cart 7C,7D 195 66 225 110  # 457
paint 8 cart 7C,7D 142 148 183 180  # 458
paint 6 cart 4D,4E 121 210 178 233  # 76
paint 6 cart 4D,4E 178 210 235 233  # 77
paint L cart 71 218 0 230 109  # 356
paint 6 cart 55,56 32 157 63 199  # 129
paint 6 cart 53,54 189 217 222 256  # 117
paint E cart 57,58 0 143 75 160  # 146
paint 6 cart 51,52 150 202 197 229  # 105
paint 8 cart 7C,7D 225 66 250 116  # 459
paint D cart 62 91 167 108 240  # 255
paint 6 cart 5B,5C 206 75 251 102  # 165
paint 8 cart 7C,7D 113 186 155 214  # 460
paint 8 cart 7C,7D 195 40 240 66  # 461
paint 8 cart 5D,5E 153 38 177 86  # 183
paint 1 cart 60,61 227 74 245 138  # 194
paint 8 cart 7C,7D 53 234 109 254  # 462
paint 6 cart 53,54 118 123 156 152  # 118
paint 8 cart 7C,7D 183 128 209 170  # 463
paint 6 cart 5B,5C 101 197 120 254  # 166
paint E cart 64,65 215 0 241 41  # 293
paint 8 cart 7C,7D 113 214 154 240  # 464
paint G cart 49,4A 231 203 251 255  # 54
paint 8 cart 5D,5E 124 179 142 234  # 184
paint 8 cart 7C,7D 201 229 256 247  # 465
paint E cart 43 227 200 256 234  # 23
paint 8 cart 7E,7F 0 43 24 84  # 475
paint 8 cart 7C,7D 183 170 208 207  # 466
paint E cart 57,58 72 220 97 256  # 147
paint C cart 62 240 0 256 54  # 256
paint 1 cart 60 193 67 227 92  # 195
paint 8 cart 6C,6D 35 80 75 101  # 333
paint 8 cart 6C,6D 35 101 73 123  # 334
paint 8 cart 6C,6D 75 117 104 145  # 335
paint 8 cart 6C,6D 75 87 102 117  # 336
paint 8 cart 6C,6D 75 60 105 87  # 337
paint 8 cart 68,69 210 160 236 191  # 315
paint C cart 62,63 19 107 39 147  # 257
paint 8 cart 6C,6D 35 60 75 80  # 338
paint 8 cart 7C,7D 154 222 181 251  # 467
paint 8 cart 7C,7D 182 207 201 248  # 468
paint E cart 41 157 137 254 145  # 13
paint 8 cart 7C,7D 209 148 228 188  # 469
paint D cart 62 233 0 240 107  # 258
paint 1 cart 72 229 185 247 226  # 369
paint 8 cart 6C,6D 75 145 102 172  # 339
paint 1 cart 74 160 152 177 194  # 399
paint 8 cart 6C,6D 105 79 127 111  # 340
paint 8 cart 7C,7D 209 116 231 148  # 470
paint D cart 44 245 58 256 121  # 32
paint 1 cart 75 233 223 254 256  # 410
paint 8 cart 6C,6D 73 172 102 195  # 341
paint C cart 55,56 239 0 256 39  # 130
paint 8 cart 6C,6D 72 195 103 216  # 342
paint 1 cart 75 233 192 254 223  # 411
paint E cart 4D,4E 235 82 255 114  # 78
paint 8 cart 6C,6D 34 237 66 256  # 343
paint 8 cart 6C,6D 34 217 64 237  # 344
paint C cart 62 213 164 232 195  # 262
paint L cart 71 0 200 49 212  # 357
paint 1 cart 77 0 200 14 242  # 425
paint E cart 5B,5C 51 97 62 150  # 167
paint D cart 44 232 87 243 137  # 33
paint 1 cart 72 233 226 253 253  # 370
paint E cart 41 23 140 45 163  # 14
paint E cart 62 195 139 217 162  # 263
paint G cart 47,48 133 125 175 137  # 40
paint 8 cart 5D,5E 115 189 124 245  # 185
paint 8 cart 6C,6D 104 111 124 136  # 345
paint 1 cart 44 204 138 236 152  # 34
paint L cart 71 230 200 238 256  # 358
paint 8 cart 7C,7D 208 188 231 206  # 471
paint E cart 64,65 76 223 92 248  # 294
paint 1 cart 72 246 0 253 55  # 372
paint 8 cart 6A,6B 241 76 255 103  # 328
paint E cart 62,63 108 202 119 236  # 267
paint E cart 43 167 161 186 180  # 24
paint E cart 62 216 112 235 131  # 268
paint C cart 47,48 108 137 124 159  # 41
paint 8 cart 7C,7D 201 207 217 229  # 472
paint C cart 5D,5E 152 86 168 104  # 186
paint C cart 62,63 108 236 124 254  # 269
paint E cart 62 217 131 233 149  # 270
paint C cart 62,63 140 188 149 219  # 271
paint C cart 62,63 149 188 158 219  # 272
paint C cart 62,63 158 188 167 219  # 273
paint C cart 4D,4E 235 205 251 222  # 79
paint C cart 4D,4E 235 222 251 239  # 80
paint E cart 43 125 140 139 159  # 25
paint 8 cart 7C,7D 250 0 253 87  # 473
paint 1 cart 19 240 214 256 230  # 2
paint 1 cart 1A 240 214 256 230  # 3
paint C cart 47,48 165 159 181 174  # 42
paint C cart 62,63 58 201 75 214  # 274
paint C cart 62 222 195 235 212  # 275
paint C cart 62 209 195 222 212  # 276
paint D cart 40 241 0 253 18  # 9
paint C cart 62,63 10 218 18 245  # 277
paint E cart 62 217 149 231 164  # 278
paint C cart 70 11 200 21 220  # 351
paint 8 cart 66,67 79 214 90 232  # 305
paint F cart 43 112 156 124 172  # 27
paint C cart 62 197 164 213 176  # 279
paint E cart 62,63 124 235 135 252  # 280
paint C cart 59,5A 242 241 254 256  # 156
paint C cart 62,63 9 245 25 256  # 281
paint F cart 43 123 241 135 255  # 28
paint G cart 49,4A 62 86 92 91  # 55
paint C cart 51,52 197 243 208 256  # 106
paint C cart 51,52 239 243 250 256  # 107
paint C cart 57,58 97 220 108 233  # 148
paint C cart 55,56 239 234 254 243  # 131
paint C cart 55,56 239 225 254 234  # 132
paint C cart 55,56 239 216 254 225  # 133
paint C cart 55,56 239 243 254 252  # 134
paint C cart 59,5A 227 247 242 256  # 157
paint C cart 5B,5C 0 234 15 243  # 168
paint C cart 5B,5C 15 234 30 243  # 169
paint C cart 5B,5C 0 243 15 252  # 170
paint C cart 5B,5C 15 243 30 252  # 171
paint 1 cart 60,61 32 136 48 144  # 196
paint 1 cart 60,61 48 16 64 24  # 197
paint 1 cart 60,61 32 248 48 256  # 198
paint 1 cart 60,61 48 0 64 8  # 199
paint 1 cart 60,61 32 200 48 208  # 200
paint 1 cart 60,61 32 240 48 248  # 201
paint 1 cart 60,61 32 160 48 168  # 202
paint 1 cart 60,61 32 168 48 176  # 203
paint 1 cart 60,61 0 136 16 144  # 204
paint 1 cart 60,61 0 88 16 96  # 205
paint 1 cart 60,61 0 144 16 152  # 206
paint 1 cart 60,61 0 152 16 160  # 207
paint 1 cart 60,61 0 160 16 168  # 208
paint 1 cart 60,61 0 168 16 176  # 209
paint 1 cart 60,61 0 176 16 184  # 210
paint 1 cart 60,61 0 184 16 192  # 211
paint 1 cart 60,61 0 192 16 200  # 212
paint 1 cart 60,61 0 200 16 208  # 213
paint 1 cart 60,61 0 208 16 216  # 214
paint 1 cart 60,61 0 0 16 8  # 215
paint 1 cart 60,61 0 8 16 16  # 216
paint 1 cart 60,61 0 16 16 24  # 217
paint 1 cart 60,61 0 24 16 32  # 218
paint 1 cart 60,61 0 32 16 40  # 219
paint 1 cart 60,61 0 40 16 48  # 220
paint 1 cart 60,61 0 48 16 56  # 221
paint 1 cart 60,61 0 56 16 64  # 222
paint 1 cart 60,61 0 64 16 72  # 223
paint 1 cart 60,61 0 72 16 80  # 224
paint 1 cart 60,61 32 176 48 184  # 225
paint 1 cart 60,61 32 152 48 160  # 226
paint 1 cart 60,61 32 224 48 232  # 227
paint 1 cart 60,61 32 80 48 88  # 228
paint 1 cart 60,61 32 88 48 96  # 229
paint 1 cart 60,61 32 8 48 16  # 230
paint 1 cart 60,61 32 232 48 240  # 231
paint 1 cart 60,61 32 192 48 200  # 232
paint 1 cart 60,61 32 184 48 192  # 233
paint 1 cart 60,61 32 144 48 152  # 234
paint 1 cart 60,61 16 40 32 48  # 235
paint 1 cart 60,61 16 32 32 40  # 236
paint 1 cart 60,61 0 248 16 256  # 237
paint 1 cart 60,61 0 240 16 248  # 238
paint 1 cart 60,61 16 56 32 64  # 239
paint 1 cart 60,61 16 16 32 24  # 240
paint 1 cart 60,61 16 24 32 32  # 241
paint 1 cart 61 48 24 64 32  # 243
paint 1 cart 61 48 32 64 40  # 244
paint 1 cart 61 48 56 64 64  # 245
paint 1 cart 61 48 64 64 72  # 246
paint 1 cart 61 48 40 64 48  # 247
paint 1 cart 61 48 72 64 80  # 248
paint 1 cart 61 48 48 64 56  # 249
paint E cart 62,63 132 202 138 223  # 282
paint E cart 62 197 176 207 188  # 283
paint 1 cart 17 123 173 136 182  # 0
paint C cart 5B,5C 30 234 43 243  # 172
paint C cart 59,5A 104 242 117 250  # 158
paint C cart 5B,5C 30 243 43 251  # 173
paint C cart 5B,5C 75 128 88 136  # 174
paint C cart 59,5A 227 241 242 247  # 159
paint E cart 62,63 0 241 9 249  # 284
paint E cart 62,63 0 229 6 241  # 285
paint E cart 62,63 9 187 16 196  # 286
paint E cart 62,63 6 226 10 241  # 287
paint E cart 62,63 10 196 16 205  # 288
paint C cart 70 22 220 31 226  # 353
paint E cart 62,63 0 222 10 226  # 289
paint C cart 53,54 253 197 256 209  # 119
paint G cart 49,4A 253 79 254 80  # 56

# Character select: the backdrop blit (bank 63 from x=144, painted above) is 161 wide,
# so it wraps into the start of the next row; last so it wins over objects there.
paint H cart 63 0 1 49 187 opaque
paint H cart 63 16 187 49 202 opaque
paint H cart 63 0 187 9 202 opaque
