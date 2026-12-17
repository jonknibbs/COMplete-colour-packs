# Sonic Jam colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Sonic Jam.tgc> --kernel <external BIOS> \
#       packs/sonic-jam.spec -o packs/sonic-jam.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
cart 8B4A63F9 200000
name Sonic Jam

ramp 1 sonic 10,15,60 25,55,170 50,100,230 235,180,130 255,240,220
ramp 2 jungle 45,30,15 30,85,35 60,140,50 130,190,70 200,230,130
ramp 3 foliage 15,50,20 30,110,40 60,160,60 120,210,90 200,240,160
ramp 4 trunk 50,30,15 100,60,30 150,100,50 200,150,90 240,210,160
ramp 5 rock 40,35,40 90,80,85 140,125,120 190,175,160 235,225,210
ramp 6 sky 20,40,90 40,80,160 70,130,210 110,170,240 150,200,255
ramp 7 cloud 110,125,175 170,185,220 215,225,245 250,252,255 150,200,255
ramp 8 mountain 55,65,110 85,100,150 115,135,180 135,170,220 150,200,255
ramp 9 gold 90,50,0 170,110,10 230,170,20 255,220,80 255,250,200
ramp A enemy 60,10,10 150,30,30 210,60,50 240,150,110 255,230,210
ramp B hud-label 90,50,0 200,140,0 250,200,30 255,235,120 255,255,230
ramp C hud-digit 20,20,40 90,90,120 170,170,200 230,230,245 255,255,255
ramp D metal 30,15,40 80,40,110 130,80,170 190,150,220 240,220,250
ramp E menu 15,20,70 40,50,140 70,90,200 130,150,235 200,210,250
ramp F tails 70,30,0 190,90,10 240,140,30 250,200,120 255,245,225
ramp G mushroom 60,10,40 150,30,80 215,70,120 245,160,180 255,230,240
ramp I cartridge 20,22,30 70,75,90 125,130,145 185,190,200 240,242,245
ramp K knuckles 60,5,10 160,20,30 225,50,60 240,190,150 255,250,245
ramp H logo 10,20,70 30,70,190 60,120,240 170,200,255 255,255,255

# Angel Island (Sonic 3)
# Sky: the full-screen clear blitted from the kernel every frame.
fill 6 kernel 010000 160 200
# Sonic
paint 1 cart 28,29 162 207 206 249
paint 1 cart 28,29 162 65 207 104
paint 1 cart 28,29 162 103 207 142
paint 1 cart 28,29 162 135 207 159
paint 1 cart 2A,2B 221 130 256 170
paint 1 cart 2A,2B 221 169 256 209
paint 1 cart 2E,2F 85 106 125 150
paint 1 cart 2E,2F 85 149 125 193
paint 1 cart 2E,2F 124 150 164 193
paint 1 cart 2E,2F 85 193 125 234
paint 1 cart 2E,2F 195 83 243 115
paint 1 cart 2E,2F 85 233 125 256
paint 1 cart 30,31 130 43 173 83
paint 1 cart 30,31 197 200 237 239
paint 1 cart 30,31 104 220 130 247
paint 1 cart 32,33 37 166 75 205
paint 1 cart 32,33 37 204 75 243
paint 1 cart 32,33 169 0 209 37
paint 1 cart 32,33 169 36 209 73
paint 1 cart 34,35 0 0 38 38
paint 1 cart 34,35 37 75 75 113
paint 1 cart 34,35 0 76 38 114
paint 1 cart 34,35 0 37 38 75
paint 1 cart 34,35 37 38 75 76
paint 1 cart 34,35 0 113 38 151
paint 1 cart 34,35 0 150 38 187
paint 1 cart 34,35 214 69 254 104
paint 1 cart 36,37 188 198 225 226
paint 1 cart 36,37 188 226 225 254
paint 1 cart 36,37 122 187 160 213
paint 1 cart 36,37 122 213 160 239
paint 1 cart 36,37 122 238 160 256
paint 1 cart 36,37 188 253 225 256
paint 1 cart 38,39 62 66 98 98
paint 1 cart 38,39 62 98 98 130
paint 1 cart 38,39 171 154 210 183
paint 1 cart 38,39 171 182 210 211
paint 1 cart 38,39 171 212 210 240
paint 1 cart 38,39 0 105 30 135
paint 1 cart 38,39 0 135 30 165
paint 1 cart 38,39 0 165 30 195
paint 1 cart 38,39 0 195 30 225
paint 1 cart 38,39 98 228 132 252
paint 1 cart 38,39 0 254 30 256
paint 1 cart 38,39 230 218 245 219
paint 1 cart 3A,3B 32 78 63 116
paint 1 cart 3A,3B 216 0 256 28
paint 1 cart 3A,3B 216 27 256 55
paint 1 cart 3A,3B 216 163 256 189
paint 1 cart 3A,3B 216 188 256 214
paint 1 cart 3A,3B 187 182 216 214
paint 1 cart 3A,3B 187 214 216 240
paint 1 cart 3C,3D 0 155 35 182
paint 1 cart 3C,3D 146 149 178 177
paint 1 cart 3C,3D 106 153 143 177
paint 1 cart 3C,3D 106 129 143 153
paint 1 cart 3C,3D 178 147 210 173
paint 1 cart 3E,3F 0 178 29 201
paint 1 cart 3E,3F 78 145 100 171
paint 1 cart 3E,3F 106 200 122 216
# grass, leaves, palm tops
paint 3 cart 24,25 201 214 207 238
paint 3 cart 24,25 201 237 207 256
paint 3 cart 26,27 24 128 93 232
paint 3 cart 26,27 0 128 36 175
paint 3 cart 26,27 93 128 105 152
paint 3 cart 26,27 93 151 105 175
paint 3 cart 26,27 93 170 105 189
paint 3 cart 28,29 108 0 192 65
paint 3 cart 28,29 0 186 77 249
paint 3 cart 28,29 108 163 162 246
paint 3 cart 2A,2B 106 237 117 253
paint 3 cart 2A,2B 157 248 168 256
paint 3 cart 2A,2B 157 242 168 245
paint 3 cart 2A,2B 157 255 190 256
paint 3 cart 2E,2F 124 192 164 235
paint 3 cart 2E,2F 243 207 253 230
paint 3 cart 2E,2F 243 229 253 252
# palm trunks, vines, logs
paint 4 cart 2A,2B 0 159 64 223
paint 4 cart 30,31 237 161 256 201
paint 4 cart 30,31 237 122 256 162
paint 4 cart 3E,3F 106 232 122 248
paint 4 cart 62,63 160 162 237 245
paint 4 cart 62,63 0 200 86 246
paint 4 cart 62,63 0 245 86 256
paint 4 cart 62,63 160 244 237 256
paint 2 cart 6A,6B 142 0 187 101 opaque
paint 2 cart 6A,6B 142 100 187 201 opaque
paint 4 cart 6C,6D 227 153 243 255
paint 4 cart 6C,6D 227 254 243 256
# rocks
paint 5 cart 30,31 73 48 115 92
paint 5 cart 30,31 73 91 115 135
paint 5 cart 30,31 74 64 104 115
# spheres, monitors
paint D cart 2C,2D 74 145 113 190
paint D cart 2C,2D 74 101 113 146
paint D cart 38,39 0 225 30 255
paint D cart 3A,3B 78 156 105 186
# enemies and springs
paint A cart 2E,2F 43 60 87 100
paint A cart 2E,2F 43 99 87 139
paint A cart 30,31 130 82 173 122
paint A cart 30,31 197 238 237 256
paint A cart 38,39 230 240 251 256
paint A cart 3A,3B 78 0 105 44
paint A cart 3A,3B 78 43 105 87
paint A cart 3A,3B 63 115 78 147
paint A cart 3C,3D 106 176 143 200
paint A cart 3E,3F 78 119 100 145
# rings
paint 9 cart 28,29 162 248 206 256
paint 9 cart 2C,2D 237 241 253 256
paint 9 cart 34,35 214 35 254 70
paint 9 cart 38,39 210 241 226 255
paint 9 cart 38,39 230 228 245 239
paint 9 cart 3E,3F 126 102 147 125
paint 9 cart 3E,3F 126 94 147 109
paint 9 cart 3E,3F 106 184 122 200
paint 9 cart 3E,3F 126 89 147 99
paint 9 cart 3E,3F 138 142 154 154
paint 9 cart 3E,3F 0 244 16 256
paint 9 cart 3E,3F 126 86 147 93
paint 9 cart 3E,3F 57 251 79 256
# HUD digits and lives count
paint C cart 18,19 64 24 80 32 opaque
paint C cart 18,19 80 64 96 72 opaque
paint C cart 62,63 141 249 150 255
paint C cart 62,63 93 253 100 256
paint C cart 66,67 88 246 97 252
paint C cart 66,67 148 249 157 255
paint C cart 66,67 157 249 166 255
paint C cart 66,67 166 249 175 255
paint C cart 66,67 175 249 184 255
paint C cart 66,67 184 249 193 255
paint C cart 66,67 134 250 143 256
# HUD labels
paint B cart 66,67 247 32 256 56
paint B cart 66,67 247 56 256 80
paint B cart 66,67 247 80 256 99
# distant mountains
paint 8 cart 62,63 243 64 251 140 opaque
paint 8 cart 6A,6B 187 0 235 80 opaque
paint 8 cart 6A,6B 187 80 235 160 opaque
paint 8 cart 6E,6F 0 100 32 180 opaque
# clouds
paint 7 cart 6E,6F 162 0 195 69 opaque
# terrain tiles
paint 2 cart 48,49 0 0 16 16 opaque
paint 2 cart 48,49 48 0 64 16 opaque
paint 2 cart 48,49 0 16 16 32 opaque
paint 2 cart 48,49 16 16 32 32 opaque
paint 2 cart 48,49 32 16 48 32 opaque
paint 2 cart 48,49 48 16 64 32 opaque
paint 2 cart 48,49 0 32 16 48 opaque
paint 2 cart 48,49 16 32 32 48 opaque
paint 2 cart 48,49 32 32 48 48 opaque
paint 2 cart 48,49 48 32 64 48 opaque
paint 2 cart 48,49 0 48 16 64 opaque
paint 2 cart 48,49 16 48 32 64 opaque
paint 2 cart 48,49 48 48 64 64 opaque
paint 2 cart 48,49 0 64 16 80 opaque
paint 2 cart 48,49 16 64 32 80 opaque
paint 2 cart 48,49 48 64 64 80 opaque
paint 2 cart 48,49 0 80 16 96 opaque
paint 2 cart 48,49 16 80 32 96 opaque
paint 2 cart 48,49 48 80 64 96 opaque
paint 2 cart 48,49 0 96 16 112 opaque
paint 2 cart 48,49 16 96 32 112 opaque
paint 2 cart 48,49 48 96 64 112 opaque
paint 2 cart 48,49 0 112 16 128 opaque
paint 2 cart 48,49 16 112 32 128 opaque
paint 2 cart 48,49 48 112 64 128 opaque
paint 2 cart 48,49 0 128 16 144 opaque
paint 2 cart 48,49 16 128 32 144 opaque
paint 2 cart 48,49 48 128 64 144 opaque
paint 2 cart 48,49 0 144 16 160 opaque
paint 2 cart 48,49 16 144 32 160 opaque
paint 2 cart 48,49 0 160 16 176 opaque
paint 2 cart 48,49 16 160 32 176 opaque
paint 2 cart 48,49 0 176 16 192 opaque
paint 2 cart 48,49 16 176 32 192 opaque
paint 2 cart 48,49 32 176 48 192 opaque
paint 2 cart 48,49 0 192 16 208 opaque
paint 2 cart 48,49 16 192 32 208 opaque
paint 2 cart 48,49 32 192 48 208 opaque
paint 2 cart 48,49 0 208 16 224 opaque
paint 2 cart 48,49 32 208 48 224 opaque
paint 2 cart 48,49 0 224 16 240 opaque
paint 2 cart 48,49 32 224 48 240 opaque
paint 2 cart 48,49 32 240 48 256 opaque
paint 2 cart 48,49 16 0 22 16 opaque
paint 2 cart 48,49 0 240 6 256 opaque
paint 2 cart 48,49 32 0 38 16 opaque
paint 2 cart 48,49 32 144 38 160 opaque
paint 2 cart 48,49 32 160 38 176 opaque
paint 2 cart 48,49 16 240 22 256 opaque
paint 2 cart 4A,4B 0 128 6 144 opaque

# Menus: title, Game Select, Character Select
paint E cart 21 0 0 160 200 opaque
paint E cart 62 0 0 160 200 opaque
paint 2 cart 70 53 0 92 24 opaque
paint I cart 21 160 0 239 104 opaque
paint I cart 21 160 104 239 208 opaque
paint I cart 26,27 0 0 105 128
paint 1 cart 24,25 129 0 209 190
paint 1 cart 60,61 0 200 89 255
paint A cart 24,25 209 0 256 134
paint A cart 26,27 105 196 167 245
paint A cart 62,63 160 0 251 64
paint 9 cart 24,25 129 243 193 253
paint 9 cart 24,25 245 248 256 254
paint 9 cart 26,27 105 0 167 196
paint 9 cart 26,27 93 220 105 230
paint 9 cart 2A,2B 157 128 220 177
paint 9 cart 64 132 0 194 196
paint H cart 2A,2B 123 0 157 126
paint H cart 64 194 0 232 152
paint H cart 65 132 0 256 201 opaque
paint C cart 60 0 0 161 201 opaque
paint F cart 60,61 160 190 251 255
paint 7 cart 64 232 94 254 148 opaque
paint 7 cart 64 223 237 232 256 opaque

# Emerald Hill (Sonic 2) and Mushroom Hill (Sonic & Knuckles)
paint 1 cart 2C,2D 36 101 75 146
paint 1 cart 2E,2F 0 60 44 100
paint 1 cart 2E,2F 0 230 44 256
paint 1 cart 30,31 32 48 74 92
paint 1 cart 30,31 197 122 238 162
paint 1 cart 30,31 197 74 241 100
paint 1 cart 32,33 0 164 37 202
paint 1 cart 34,35 0 38 38 76
paint 1 cart 34,35 175 35 215 70
paint 1 cart 38,39 132 32 171 64
paint 1 cart 38,39 171 94 210 124
paint 1 cart 3C,3D 106 49 143 77
paint A cart 2C,2D 237 129 255 151
paint A cart 2C,2D 237 151 255 173
paint A cart 3E,3F 57 235 79 252
paint G cart 2E,2F 158 0 195 64
paint G cart 2E,2F 158 64 195 128
paint 3 cart 2E,2F 44 174 85 222
paint G cart 32,33 209 64 232 128
paint G cart 32,33 209 0 232 64
paint 4 cart 2A 64 237 106 256
paint 4 cart 2B 64 237 225 256 opaque
paint 4 cart 2E,2F 243 0 256 77
paint 4 cart 3E,3F 138 32 160 48
paint 4 cart 3E,3F 138 48 160 64
paint 5 cart 38,39 210 218 231 241
paint 5 cart 3E,3F 57 120 79 146
paint 5 cart 3E,3F 57 94 79 120
paint 5 cart 3E,3F 106 80 127 103
paint 2 cart 4A,4B 0 32 16 48
paint 2 cart 4A,4B 16 160 32 176
paint 2 cart 4A,4B 16 176 32 192
paint 2 cart 4A,4B 16 192 32 208
paint 2 cart 4A,4B 16 208 32 224
paint 2 cart 4A,4B 16 96 32 112
paint 2 cart 4A,4B 16 112 32 128
paint 2 cart 4A,4B 16 128 32 144
paint 2 cart 4A,4B 16 144 32 160
paint 2 cart 4A,4B 16 48 32 64
paint 2 cart 4A,4B 16 64 32 80
paint 2 cart 4A,4B 16 80 32 96
paint 2 cart 4A,4B 0 144 16 160
paint 2 cart 4A,4B 0 160 16 176
paint 2 cart 4A,4B 0 176 16 192
paint 2 cart 4A,4B 0 96 16 112
paint 2 cart 4A,4B 0 16 16 32
paint 2 cart 4A,4B 0 80 16 96
paint 2 cart 4A,4B 16 32 32 48
paint 2 cart 4A,4B 32 80 48 96
paint 2 cart 4A,4B 32 0 48 16
paint 2 cart 4A,4B 0 0 16 16
paint 2 cart 4A,4B 16 240 32 256
paint 2 cart 4A,4B 32 96 48 112
paint 2 cart 4A,4B 32 112 48 128
paint 2 cart 4A,4B 32 48 48 64
paint 2 cart 4A,4B 32 64 48 80
paint 2 cart 4A,4B 32 16 48 32
paint 2 cart 4A,4B 32 32 48 48
paint 2 cart 4A,4B 32 128 48 144
paint 2 cart 4A,4B 0 192 4 208
paint 2 cart 4A,4B 16 0 20 16
paint 2 cart 4A,4B 16 16 20 32
paint 2 cart 4C,4D 16 80 32 96
paint 2 cart 4C,4D 16 96 32 112
paint 2 cart 4C,4D 16 48 32 64
paint 2 cart 4C,4D 16 64 32 80
paint 2 cart 4C,4D 16 16 32 32
paint 2 cart 4C,4D 16 32 32 48
paint 2 cart 4C,4D 0 240 16 256
paint 2 cart 4C,4D 16 0 32 16
paint 2 cart 4C,4D 0 0 16 16
paint 2 cart 4C,4D 16 208 32 224
paint 2 cart 4C,4D 16 224 32 240
paint 2 cart 4C,4D 16 176 32 192
paint 2 cart 4C,4D 16 192 32 208
paint 2 cart 4C,4D 16 144 32 160
paint 2 cart 4C,4D 16 160 32 176
paint 2 cart 4C,4D 16 112 32 128
paint 2 cart 4C,4D 16 128 32 144
paint 2 cart 4C,4D 0 16 16 32
paint 2 cart 4C,4D 0 192 12 208
paint 2 cart 4C,4D 0 96 12 112
paint 2 cart 4C,4D 0 208 12 224
paint 2 cart 4E 0 0 16 16
paint 2 cart 6A 142 224 181 248 opaque
paint 8 cart 68 185 98 213 181 opaque
paint 8 cart 68,69 227 171 247 251 opaque
paint 8 cart 6A,6B 48 163 96 243 opaque
paint 8 cart 6A,6B 0 163 47 223 opaque
paint 8 cart 6C 227 0 243 153 opaque
paint 8 cart 6C 180 96 200 184 opaque
paint 8 cart 6C 169 212 179 231 opaque
paint 8 cart 6E 157 0 162 78 opaque

# Deeper into each level (surveyed from save states)
paint C cart 18,19 64 16 80 24 opaque
paint C cart 18,19 64 8 80 16 opaque
paint C cart 18,19 64 0 80 8 opaque
paint C cart 18,19 64 32 80 40 opaque
paint E cart 21 0 253 64 256
paint E cart 22 160 185 224 192
paint E cart 22 0 253 64 255
paint E cart 62,63 0 0 160 200
paint 5 cart 24,25 209 198 256 248
paint 5 cart 70,71 0 106 97 159
paint 3 cart 26,27 0 128 93 232
paint 3 cart 28,29 108 0 207 65
paint 4 cart 28,29 77 186 91 215
paint 9 cart 28,29 64 249 72 256
paint 9 cart 2C,2D 75 236 115 253
paint 9 cart 34,35 215 32 255 64
paint 9 cart 38,39 98 72 132 106
paint A cart 2A,2B 28 0 64 80
paint A cart 2C,2D 160 103 188 173
paint A cart 2E,2F 44 58 85 119
paint A cart 2E,2F 125 0 158 73
paint A cart 2E,2F 44 119 85 174
paint A cart 30,31 104 0 130 72
paint A cart 30,31 173 0 197 73
paint 1 cart 2A,2B 221 90 256 130
paint 1 cart 2A,2B 64 237 106 256
paint 1 cart 2C,2D 0 202 36 242
paint 1 cart 2C,2D 36 225 75 256
paint 1 cart 32,33 169 74 209 110
paint 1 cart 32,33 99 184 130 225
paint 1 cart 34,35 175 0 215 35
paint 1 cart 34,35 175 105 215 138
paint 1 cart 34,35 175 138 215 171
paint 1 cart 34,35 70 207 102 247
paint 1 cart 34,35 70 167 102 207
paint 1 cart 34,35 175 171 215 203
paint 1 cart 34,35 215 0 255 32
paint 1 cart 34,35 175 203 215 235
paint 1 cart 34,35 139 222 175 254
paint 1 cart 34,35 215 217 255 245
paint 1 cart 36,37 122 0 160 35
paint 1 cart 36,37 0 202 39 234
paint 1 cart 36,37 0 170 39 202
paint 1 cart 36,37 0 138 39 170
paint 1 cart 38,39 132 0 171 32
paint 1 cart 38,39 62 67 98 99
paint 1 cart 38,39 62 35 98 67
paint 1 cart 38,39 62 195 98 226
paint 1 cart 3C,3D 67 56 106 83
paint I cart 2A,2B 0 223 64 239
paint I cart 2A,2B 157 240 190 256
paint I cart 3E,3F 214 0 246 64
paint I cart 3E,3F 138 154 154 202
paint I cart 6E,6F 162 97 194 125
paint D cart 2C,2D 160 223 188 253
paint D cart 2C,2D 237 67 255 105
paint D cart 30,31 104 188 130 220
paint D cart 3E,3F 79 0 106 29
paint 2 cart 48,49 128 48 144 64
paint 2 cart 48,49 128 80 144 96
paint 2 cart 48,49 128 64 144 80
paint 2 cart 48,49 128 32 144 48
paint 2 cart 4A,4B 32 192 48 208
paint 2 cart 4A,4B 32 208 48 224
paint 2 cart 4A,4B 32 224 48 240
paint 2 cart 4A,4B 32 240 48 256
paint 2 cart 4A,4B 48 0 64 16
paint 2 cart 4A,4B 48 16 64 32
paint 2 cart 4A,4B 48 32 64 48
paint 2 cart 4A,4B 48 48 64 64
paint 2 cart 4A,4B 0 192 16 208
paint 2 cart 4A,4B 16 0 32 16
paint 2 cart 4A,4B 16 16 32 32
paint 2 cart 4A,4B 32 160 48 176
paint 2 cart 4A,4B 0 208 16 224
paint 2 cart 4A,4B 0 48 16 64
paint 2 cart 4A,4B 0 64 16 80
paint 2 cart 4A,4B 0 224 16 240
paint 2 cart 4A,4B 0 112 16 128
paint 2 cart 4A,4B 0 240 16 256
paint 2 cart 4A,4B 0 128 16 144
paint 2 cart 4A,4B 32 176 48 192
paint 2 cart 4A,4B 32 144 48 160
paint 2 cart 4A 134 48 144 64
paint 8 cart 68 185 98 227 181 opaque
paint 8 cart 6C 180 96 211 184 opaque
paint 8 cart 6E,6F 115 100 131 200 opaque

# Sprites cut from whole banks (frames no survey reached)
# Tails band in bank 34, previously mistaken for Sonic
paint F cart 34,35 37 0 75 256
paint 1 cart 2C,2D 36 53 75 101
paint 1 cart 2C,2D 75 182 125 213
paint 1 cart 30,31 32 198 74 230
paint 1 cart 32,33 169 110 209 182
paint 1 cart 3C,3D 106 26 145 49
paint 1 cart 3C,3D 106 105 143 129
paint K cart 32,33 0 202 37 240
paint K cart 32,33 37 84 75 126
paint K cart 36,37 39 78 74 115
paint K cart 38,39 62 163 98 195
paint K cart 38,39 62 226 98 255
paint K cart 38,39 98 170 132 201
paint K cart 3A,3B 216 109 256 136
paint K cart 3A,3B 216 136 256 163
paint F cart 2E,2F 0 134 44 166
paint F cart 30,31 130 192 172 224
paint F cart 34,35 38 223 65 256
paint F cart 34,35 102 222 139 256
paint F cart 36,37 122 99 160 130
paint F cart 36,37 188 70 225 102
paint F cart 38,39 0 0 62 43
paint F cart 38,39 30 79 62 118
paint F cart 38,39 231 201 253 242
paint F cart 3A,3B 0 0 78 80
paint A cart 3C,3D 214 192 245 214
paint A cart 3E,3F 0 201 29 224

# Rare Sonic, Knuckles and Tails frames read off whole-bank grids
paint 1 cart 30,31 30 160 72 195
paint F cart 30,31 64 128 104 256
paint F cart 30,31 0 200 36 240
paint 1 cart 32,33 0 40 32 82
paint 1 cart 32,33 128 0 170 40
paint 1 cart 32,33 128 40 170 80
paint 1 cart 32,33 128 155 170 190
paint K cart 32,33 128 80 170 118
paint K cart 32,33 125 205 170 245
paint K cart 32,33 32 0 64 40
paint K cart 32,33 32 40 64 80
paint 1 cart 36,37 120 38 160 80
paint 1 cart 36,37 120 152 165 190
paint 1 cart 38,39 175 28 215 64
paint 1 cart 38,39 175 118 215 160
paint K cart 38,39 64 136 100 170
paint K cart 38,39 96 115 128 145
paint K cart 38,39 128 140 175 175
paint K cart 38,39 128 175 175 210
paint K cart 3A,3B 208 60 256 112
paint K cart 3A,3B 208 205 256 245
paint 1 cart 3C,3D 64 0 100 35
paint 1 cart 3C,3D 64 32 100 64
paint 1 cart 3C,3D 64 80 100 118
paint K cart 3C,3D 64 155 100 195
paint K cart 3C,3D 64 195 100 235
paint K cart 3C,3D 110 0 150 35
paint K cart 3C,3D 110 80 150 115
