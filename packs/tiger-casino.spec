# Tiger Casino colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Tiger Casino.tgc> --kernel <external BIOS> \
#       packs/tiger-casino.spec -o packs/tiger-casino.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
#
# Classic casino colours after the box art and the title collage: green baize, red
# and black playing cards with red-and-white backs, red 100 chips, gold coins, trim,
# buttons and logos, a burgundy-and-gold score panel and payout charts, a red and
# black roulette wheel on a green layout (red numbers on red discs, black on black),
# chrome slot machines with yellow lemons, orange oranges, purple plums, gold bells,
# red cherries and black BARs, orange tigers, green T-Rexes and an olive army War logo.
# (The box art itself could not be viewed; the palette follows the in-game collage.)
#
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
# Every ramp shares the same pen 4 (pale baize): the game erases sprites by
# re-blitting their own artwork with all pixels mapped to pen 4, so those erased
# areas keep the sprite's ramp. A shared pen 4 keeps them the colour of the table.
# For the same reason the whole cartridge is first painted with the felt ramp:
# the game clears the screen from blank parts of many banks.
#
# Art layout: 10-2B x 0-160 are full-screen pictures (10 slot password screen,
# 11-15 swirl backdrops and queens, 16-18 card deals and the JACK / BLACK intro
# letters, 18/19, 1B, 21, 22 payout charts, 1A T-Rex payout scroll, 1C-1E roulette
# ball and wheel zooms, 1F roulette table, 20 fruit machine, 23-24 roulette turret,
# 26 options, 28 scrolled layout); x 160-256 of 19-2B hold the roulette result
# zooms (two per bank), of 16-18 the reel symbols and payline symbols (x 230+).
# 30-32: zoomed betting layout. 33: CHOOSE YOUR MACHINE. 34/35: T-Rex slot.
# 36/37: cash out, out-of-cash screen. 38-41: War intro cards and ball.
# 42-51 (detail-plane pairs): title collage, select icons, logos, tigers, tanks,
# coins, buttons, text and card faces. 52-57: card fans and queen portraits.
# 58: copyright title. Kernel: screen clear and BIOS font.
cart BA698142 1C0000
name Tiger Casino

ramp F felt 5,35,20 30,110,60 30,110,60 120,185,130 205,228,190
ramp C card 15,15,20 200,30,40 200,30,40 215,205,180 205,228,190
ramp K cardback 90,10,20 200,40,50 200,40,50 240,190,190 205,228,190
ramp G gold 40,20,0 150,95,15 150,95,15 225,175,60 205,228,190
ramp P panel 10,8,8 130,20,30 130,20,30 225,180,80 205,228,190
ramp H chip 50,0,0 190,25,35 190,25,35 235,225,215 205,228,190
ramp O coin 60,35,0 175,120,20 175,120,20 240,200,80 205,228,190
ramp R layout 10,10,10 25,110,55 25,110,55 150,200,150 205,228,190
ramp W wheel 10,10,10 175,25,30 175,25,30 140,85,40 205,228,190
ramp M chrome 20,25,35 95,105,125 95,105,125 175,185,200 205,228,190
ramp T tiger 25,15,5 190,95,20 190,95,20 245,170,70 205,228,190
ramp D dino 15,25,10 70,115,40 70,115,40 150,185,90 205,228,190
ramp J jungle 10,30,15 40,100,40 40,100,40 120,170,80 205,228,190
ramp L logo 110,10,15 200,140,30 200,140,30 245,210,100 205,228,190
ramp S night 10,10,40 60,40,120 60,40,120 140,110,200 205,228,190
ramp N paper 40,25,10 120,90,50 120,90,50 200,175,120 205,228,190
ramp X cherry 60,0,10 200,30,40 200,30,40 240,120,110 205,228,190
ramp I ivory 30,30,30 120,115,100 120,115,100 200,195,180 205,228,190
# Ivory whose black is the felt green: the roulette ball and its dizzy-face zoom are
# drawn on a solid black square (art value 3), which must match the screen around it.
ramp E ballfelt 5,35,20 120,115,100 120,115,100 200,195,180 205,228,190
ramp V army 20,25,10 85,95,45 85,95,45 150,160,90 205,228,190
ramp Y lemon 60,50,0 220,190,20 220,190,20 250,235,90 205,228,190
ramp Z orange 70,25,0 235,120,20 235,120,20 250,175,80 205,228,190
ramp U plum 30,0,40 120,40,150 120,40,150 190,120,210 205,228,190
ramp B bar 10,10,10 30,30,30 30,30,30 160,160,160 205,228,190
ramp Q redcell 10,10,10 200,30,40 200,30,40 240,120,110 205,228,190

# --- Kernel: full-screen clear and BIOS font ---
fill F kernel 010000 160 200
fill G kernel 019400 256 160

# --- Base: everything felt, so blank areas used as clears show the table ---
paint F cart 10,11,12,13,14,15,16,17,18,19,1A,1B,1C,1D,1E,1F,20,21,22,23,24,25,26,27,28,29,2A,2B,2C,2D,2E,2F,30,31,32,33,34,35,36,37,38,39,3A,3B,3C,3D,3E,3F,40,41,42,43,44,45,46,47,48,49,4A,4B,4C,4D,4E,4F,50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F,60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F 0 0 256 256 opaque


# --- Bank sweep (sprites no run reached; surveyed objects below win) ---
paint M cart 25 0 0 160 200                         # sprite 185
paint M cart 10 0 0 160 200                         # sprite 0
paint C cart 1B 0 200 157 254                       # sprite 112
paint C cart 16 40 200 158 251                      # sprite 86
paint M cart 1A 0 200 80 256                        # sprite 108
paint M cart 27 37 121 96 184                       # sprite 250
paint G cart 10 104 18 124 177                      # sprite 28
paint M cart 10 5 25 76 59                          # sprite 1
paint M cart 10 5 61 76 95                          # sprite 2
paint M cart 10 5 134 76 168                        # sprite 4
paint X cart 10 19 97 76 132                        # sprite 21
paint G cart 2E 228 171 248 235                     # sprite 471
paint G cart 2F 228 171 248 235                     # sprite 491
paint G cart 1B 0 0 26 47                           # sprite 111
paint C cart 16 0 224 40 250                        # sprite 81
paint C cart 16 2 200 37 223                        # sprite 82
paint M cart 2B 69 165 90 200                       # sprite 302
paint L cart 2F 179 176 204 204                     # sprite 478
paint C cart 14 57 229 90 249                       # sprite 67
paint C cart 16 43 203 76 223                       # sprite 88
paint C cart 17 123 203 156 223                     # sprite 94
paint X cart 10 7 27 28 57                          # sprite 5
paint B cart 10 7 136 28 166                        # sprite 16
paint X cart 25 7 27 28 57                          # sprite 187
paint B cart 25 7 136 28 166                        # sprite 198
paint Z cart 10 54 99 74 130                        # sprite 25
paint B cart 10 54 27 74 57                         # sprite 23
paint Z cart 10 54 63 74 93                         # sprite 24
paint X cart 10 54 136 74 166                       # sprite 26
paint D cart 21 188 222 214 244                     # sprite 184
paint C cart 15 208 230 232 251                     # sprite 78
paint O cart 15 234 221 254 246                     # sprite 80
paint C cart 1B 3 219 32 236                        # sprite 115
paint C cart 17 127 229 155 246                     # sprite 95
paint Z cart 20 165 223 185 246                     # sprite 180
paint Z cart 25 71 69 91 92                         # sprite 204
paint M cart 2A 79 164 92 199                       # sprite 301
paint T cart 1B 133 230 150 255                     # sprite 171
paint U cart 15 234 167 254 188                     # sprite 79
paint U cart 20 45 231 65 252                       # sprite 178
paint U cart 25 71 134 91 155                       # sprite 205
paint T cart 21 43 230 60 254                       # sprite 182
paint C cart 27 39 57 65 72                         # sprite 252
paint C cart 27 39 162 65 177                       # sprite 254
paint C cart 2E 166 182 192 197                     # sprite 463
paint B cart 10 9 139 25 163                        # sprite 17
paint B cart 10 56 30 72 54                         # sprite 27
paint B cart 25 9 139 25 163                        # sprite 199
paint L cart 2F 179 140 204 154                     # sprite 477
paint X cart 10 13 67 26 89                         # sprite 18
paint X cart 25 13 67 26 89                         # sprite 200
paint D cart 21 166 224 181 243                     # sprite 183
paint X cart 10 19 99 28 130                        # sprite 22
paint X cart 25 19 99 28 130                        # sprite 203
paint X cart 10 19 63 28 93                         # sprite 20
paint X cart 25 19 63 28 93                         # sprite 202
paint X cart 10 14 103 26 125                       # sprite 19
paint X cart 25 14 103 26 125                       # sprite 201
paint M cart 1A 3 205 16 224                        # sprite 109
paint G cart 15 0 244 20 256                        # sprite 74
paint O cart 1B 91 10 105 26                        # sprite 145
paint O cart 1B 91 27 105 43                        # sprite 146
paint O cart 1B 91 44 105 60                        # sprite 147
paint X cart 1B 108 105 122 121                     # sprite 159
paint X cart 1B 108 122 122 138                     # sprite 160
paint X cart 1B 108 139 122 155                     # sprite 161
paint C cart 20 15 206 31 220                       # sprite 174
paint C cart 20 15 233 31 247                       # sprite 175
paint C cart 20 55 206 71 220                       # sprite 179
paint C cart 2F 161 142 177 156                     # sprite 473
paint C cart 2F 161 172 177 186                     # sprite 474
paint C cart 2F 161 188 177 202                     # sprite 475
paint C cart 2F 207 142 223 156                     # sprite 487
paint C cart 2F 207 158 223 172                     # sprite 488
paint C cart 2F 207 188 223 202                     # sprite 490
paint C cart 2F 162 157 177 171                     # sprite 476
paint C cart 2F 207 173 222 187                     # sprite 489
paint Z cart 1B 108 11 122 25                       # sprite 156
paint Z cart 1B 108 28 122 42                       # sprite 157
paint Z cart 1B 108 45 122 59                       # sprite 158
paint B cart 1B 92 105 104 121                      # sprite 148
paint B cart 1B 92 122 104 138                      # sprite 149
paint B cart 1B 92 139 104 155                      # sprite 150
paint Y cart 1B 75 10 87 25                         # sprite 137
paint Y cart 1B 75 27 87 42                         # sprite 138
paint Y cart 1B 75 44 87 59                         # sprite 139
paint U cart 1B 75 106 87 119                       # sprite 140
paint U cart 1B 75 123 87 136                       # sprite 141
paint U cart 1B 75 140 87 153                       # sprite 142
paint M cart 2A 69 192 87 200                       # sprite 300
paint G cart 10 108 133 121 144                     # sprite 38
paint G cart 27 123 133 136 144                     # sprite 298
paint G cart 10 108 40 121 50                       # sprite 29
paint G cart 10 108 57 121 67                       # sprite 31
paint G cart 10 108 77 121 87                       # sprite 33
paint G cart 10 108 94 121 104                      # sprite 34
paint G cart 10 108 105 121 115                     # sprite 35
paint G cart 10 108 145 121 155                     # sprite 39
paint G cart 27 123 40 136 50                       # sprite 294
paint G cart 27 123 57 136 67                       # sprite 296
paint G cart 27 123 145 136 155                     # sprite 299
paint H cart 26 8 57 19 68                          # sprite 220
paint H cart 26 8 132 19 143                        # sprite 228
paint G cart 10 108 68 121 76                       # sprite 32
paint G cart 10 108 116 121 124                     # sprite 36
paint G cart 10 108 51 121 55                       # sprite 30
paint G cart 10 108 127 121 131                     # sprite 37
paint G cart 27 123 51 136 55                       # sprite 295
paint G cart 27 123 127 136 131                     # sprite 297
paint C cart 56,57 0 0 134 207                      # sprite b111
paint M cart 46,47 0 0 108 117                      # sprite b38
paint G cart 46,47 195 156 245 255                  # sprite b42
paint L cart 46,47 162 87 195 170                   # sprite b41
paint G cart 4E,4F 119 96 144 186                   # sprite b77
paint L cart 46,47 162 27 195 79                    # sprite b40
paint L cart 48,49 19 27 52 79                      # sprite b45
paint G cart 50,51 0 188 28 242                     # sprite b93
paint L cart 48,49 0 55 17 117                      # sprite b43
paint L cart 46,47 162 0 199 28                     # sprite b39
paint L cart 48,49 19 0 52 26                       # sprite b44
paint H cart 4E,4F 93 230 114 254                   # sprite b65
paint G cart 36,37 229 85 244 118                   # sprite b11
paint C cart 56,57 34 161 54 185                    # sprite b115
paint C cart 56,57 34 92 53 116                     # sprite b114
paint C cart 52,53 144 170 160 197                  # sprite b103
paint C cart 3C,3D 145 14 164 29                    # sprite b26
paint C cart 3C,3D 145 183 164 198                  # sprite b27

# --- Surveyed objects (largest first, so smaller ones win) ---
paint C cart 14,15 0 0 160 200 solid                 # obj 40
paint C cart 16,17 0 0 160 200 solid                 # obj 51
paint P cart 18,19 0 0 160 200                       # obj 70
paint N cart 1A 0 0 160 200 opaque                   # obj 85
paint W cart 24 0 0 160 200                          # obj 143
paint R cart 28,29 0 0 160 200                       # obj 145
paint P cart 2F 0 0 160 200                          # obj 152
paint R cart 30 0 0 160 200                          # obj 154
paint J cart 34,35 0 0 160 200                       # obj 169
paint O cart 42,43 0 0 160 200                       # obj 204
paint L cart 58 0 0 160 200                          # obj 367
paint R cart 31 0 0 160 198                          # obj 160
paint O cart 37 0 0 153 191                          # obj 177
paint C cart 38 0 0 139 197 solid                    # obj 180
paint C cart 39 0 0 134 197 solid                    # obj 184
paint R cart 32 0 0 160 160                          # obj 163
paint C cart 3C 0 0 143 160 solid                    # obj 190
paint W cart 3D 0 0 131 173                          # obj 192
paint C cart 3D 131 0 256 169 solid                  # obj 193
paint C cart 3E 0 0 160 131 solid                    # obj 196
paint W cart 39 134 0 238 200                        # obj 185
paint W cart 3A 134 0 238 200                        # obj 186
paint C cart 3F 0 0 160 130 solid                    # obj 198
paint W cart 10 160 0 256 200                        # obj 0
paint E cart 40 0 0 139 138                          # obj 200
paint C cart 41 0 0 154 122 solid                    # obj 202
paint W cart 12,13 160 0 252 200                     # obj 14
paint C cart 3E 0 131 160 246 solid                  # obj 197
paint C cart 52 0 0 149 123 solid                    # obj 355
paint C cart 41 0 122 151 242 solid                  # obj 203
paint C cart 3F 0 130 160 234 solid                  # obj 199
paint C cart 53 0 0 160 103 solid                    # obj 357
paint C cart 3B 128 0 256 125 solid                  # obj 188
paint C cart 53 0 103 160 197 solid                  # obj 358
paint C cart 38 139 0 256 118 solid                  # obj 181
paint C cart 40 0 138 134 236 solid                  # obj 201
paint C cart 52 0 123 134 220 solid                  # obj 356
paint C cart 54 0 0 131 97 solid                     # obj 359
paint C cart 3C 0 160 132 254 solid                  # obj 191
paint D cart 44,45 0 0 123 98                        # obj 213
paint D cart 44,45 0 98 123 196                      # obj 214
paint D cart 44,45 123 0 246 98                      # obj 215
paint C cart 11 160 100 253 228 solid                # obj 10
paint C cart 3B 128 125 253 209 solid                # obj 189
paint C cart 3D 131 169 256 253 solid                # obj 194
paint K cart 3D 0 173 123 256 solid                  # obj 195
paint W cart 28 160 0 247 110                        # obj 146
paint W cart 2C,2D 160 0 247 110                     # obj 147
paint W cart 2C 160 110 247 220                      # obj 148
paint D cart 2F 160 0 228 140                        # obj 153
paint W cart 11 160 0 255 100                        # obj 11
paint C cart 55 0 140 133 210 solid                  # obj 360
paint C cart 55 0 70 133 140 solid                   # obj 361
paint C cart 55 0 0 133 70 solid                     # obj 362
paint C cart 56 0 0 133 70 solid                     # obj 363
paint W cart 3A 0 183 134 252                        # obj 187
paint C cart 57 0 138 134 207 solid                  # obj 364
paint C cart 57 0 69 134 138 solid                   # obj 365
paint C cart 57 0 0 134 69 solid                     # obj 366
paint D cart 30 160 0 226 140                        # obj 155
paint L cart 44,45 123 98 183 252                    # obj 216
paint D cart 31 160 0 225 140                        # obj 161
paint M cart 42,43 160 0 251 100                     # obj 205
paint D cart 2E 160 10 228 140                       # obj 150
paint L cart 46,47 91 0 143 170                      # obj 232
paint W cart 46,47 0 100 88 200                      # obj 233
paint W cart 48,49 52 100 140 200                    # obj 242
paint X cart 2D 160 110 247 210                      # obj 149
paint C cart 48,49 140 0 183 198 solid               # obj 243
paint D cart 32,33 160 0 218 145                     # obj 164
paint X cart 34 160 0 244 100                        # obj 170
paint C cart 37 0 191 147 248 solid                  # obj 178
paint C cart 11 0 200 145 256 solid                  # obj 12
paint M cart 4A,4B 0 91 86 182                       # obj 256
paint M cart 4A,4B 0 0 86 91                         # obj 257
paint M cart 4A,4B 86 91 172 182                     # obj 258
paint X cart 34 160 100 240 196                      # obj 171
paint W cart 35 160 0 246 86                         # obj 172
paint V cart 48,49 183 0 251 107                     # obj 244
paint C cart 12 0 200 147 245 solid                  # obj 15
paint C cart 35 160 86 236 172 solid                 # obj 173
paint C cart 18 160 143 218 247 solid                # obj 71
paint P cart 4A,4B 172 0 203 191                     # obj 259
paint C cart 10 0 200 159 237 solid                  # obj 1
paint L cart 4C,4D 153 0 186 173                     # obj 274
paint L cart 4C,4D 120 0 153 173                     # obj 275
paint L cart 4C,4D 33 83 66 256                      # obj 276
paint L cart 4C,4D 0 83 33 256                       # obj 277
paint T cart 30 160 140 213 246 solid                # obj 156
paint C cart 31 160 140 215 242 solid                # obj 162
paint L cart 36 160 79 209 193                       # obj 176
paint T cart 33 160 145 213 249 solid                # obj 168
paint T cart 37 153 127 206 224 solid                # obj 179
paint T cart 46 195 65 248 156 solid                 # obj 234
paint T cart 48,49 183 107 232 205 solid             # obj 245
paint T cart 4A,4B 203 0 252 98 solid                # obj 260
paint I cart 35 160 172 226 244                      # obj 174
paint G cart 2E,2F 228 0 254 177                     # obj 151
paint C cart 32 218 0 256 114 solid                  # obj 165
paint E cart 14 160 188 225 252                      # obj 41
paint C cart 13 0 200 151 227 solid                  # obj 30
paint D cart 38 192 118 251 187                      # obj 182
paint D cart 38 192 187 251 256                      # obj 183
paint C cart 14 0 200 152 226 solid                  # obj 42
paint D cart 44,45 183 98 243 159                    # obj 217
paint D cart 44,45 183 159 243 220                   # obj 218
paint I cart 32 160 145 218 204                      # obj 166
paint C cart 42,43 68 200 136 250 solid              # obj 206
paint C cart 42,43 0 200 68 250 solid                # obj 207
paint C cart 42,43 160 200 228 250 solid             # obj 208
paint K cart 44,45 0 196 68 246 solid                # obj 219
paint K cart 46,47 0 200 68 250 solid                # obj 236
paint M cart 10 160 200 240 240                      # obj 2
paint C cart 12 160 200 217 251 solid                # obj 16
paint G cart 4A,4B 203 98 229 198                    # obj 261
paint D cart 15 0 200 59 244                         # obj 47
paint M cart 13 160 213 237 246                      # obj 31
paint I cart 15 59 200 109 250                       # obj 48
paint G cart 4E,4F 119 0 145 96                      # obj 295
paint V cart 44,45 68 196 110 251                    # obj 220
paint V cart 46,47 91 170 133 225                    # obj 237
paint V cart 46,47 143 170 185 225                   # obj 238
paint V cart 48,49 0 170 42 225                      # obj 246
paint G cart 16 231 0 256 90                         # obj 52
paint G cart 4A,4B 31 182 62 250                     # obj 262
paint G cart 4A,4B 0 182 31 250                      # obj 263
paint W cart 17 38 200 76 251                        # obj 55
paint W cart 17 0 200 38 251                         # obj 56
paint C cart 18 0 200 36 253 solid                   # obj 72
paint C cart 18 231 18 250 116 solid                 # obj 73
paint C cart 16 118 200 158 246 solid                # obj 53
paint P cart 10 0 237 129 251                        # obj 3
paint P cart 13 0 241 129 255                        # obj 32
paint P cart 13 0 227 129 241                        # obj 33
paint G cart 4C,4D 153 173 175 255                   # obj 278
paint G cart 30 240 58 254 186                       # obj 157
paint G cart 30 226 128 240 256                      # obj 158
paint G cart 30 226 0 240 128                        # obj 159
paint S cart 48,49 52 200 95 241                     # obj 247
paint S cart 48,49 183 205 225 246                   # obj 248
paint S cart 4A,4B 113 182 155 223                   # obj 264
paint S cart 4E,4F 172 41 214 82                     # obj 296
paint S cart 4E,4F 172 0 214 41                      # obj 297
paint C cart 18 72 200 115 240 solid                 # obj 74
paint G cart 4E,4F 0 174 22 252                      # obj 298
paint S cart 4E,4F 172 207 212 249                   # obj 299
paint S cart 4E,4F 172 165 212 207                   # obj 300
paint S cart 4E,4F 172 123 212 165                   # obj 301
paint S cart 48,49 140 198 183 237                   # obj 249
paint S cart 48,49 95 200 138 239                    # obj 250
paint S cart 4C,4D 217 43 256 86                     # obj 279
paint S cart 4C,4D 217 0 256 43                      # obj 280
paint C cart 4E,4F 214 40 254 80 solid               # obj 302
paint C cart 4E,4F 214 0 254 40 solid                # obj 303
paint C cart 4E,4F 214 119 254 158 solid             # obj 304
paint C cart 4E,4F 214 80 254 119 solid              # obj 305
paint P cart 15 234 0 256 69 opaque                  # obj 49
paint G cart 4C,4D 186 174 213 227                   # obj 281
paint M cart 19 76 200 116 234                       # obj 80
paint G cart 18 231 116 250 186                      # obj 75
paint M cart 19 160 220 200 253                      # obj 81
paint C cart 44,45 183 220 224 252 solid             # obj 221
paint C cart 46,47 91 225 133 256 solid              # obj 239
paint C cart 1A 40 200 80 231 solid                  # obj 86
paint C cart 1A 80 200 120 231 solid                 # obj 87
paint I cart 1A 160 220 195 255                      # obj 88
paint P cart 1B 36 200 62 247 opaque                 # obj 93
paint C cart 14 94 226 134 253 solid                 # obj 43
paint C cart 1A 120 200 160 227 solid                # obj 89
paint C cart 1A 120 227 160 254 solid                # obj 90
paint C cart 1B 200 220 240 247 solid                # obj 94
paint C cart 1B 88 227 128 254 solid                 # obj 95
paint C cart 1B 160 220 200 247 solid                # obj 96
paint C cart 1B 88 200 128 227 solid                 # obj 97
paint C cart 1C,1D 200 220 240 247 solid             # obj 100
paint C cart 1C,1D 0 200 40 227 solid                # obj 101
paint C cart 1C,1D 120 200 160 227 solid             # obj 102
paint C cart 1C,1D 160 220 200 247 solid             # obj 103
paint C cart 1C 40 227 80 254 solid                  # obj 104
paint C cart 1D 80 200 120 227 solid                 # obj 107
paint C cart 1D 120 227 160 254 solid                # obj 108
paint C cart 1D 0 227 40 254 solid                   # obj 109
paint C cart 1D 40 200 80 227 solid                  # obj 110
paint C cart 1E,1F 40 200 80 227 solid               # obj 113
paint C cart 1E 160 220 200 247 solid                # obj 114
paint C cart 1E,1F 0 200 40 227 solid                # obj 115
paint C cart 1E,1F 80 200 120 227 solid              # obj 116
paint C cart 1E,1F 40 227 80 254 solid               # obj 117
paint C cart 1F 120 200 160 227 solid                # obj 118
paint C cart 1F 0 227 40 254 solid                   # obj 119
paint C cart 1F 80 227 120 254 solid                 # obj 120
paint C cart 1F 200 220 240 247 solid                # obj 121
paint C cart 48,49 0 225 40 252 solid                # obj 251
paint C cart 4A,4B 113 223 153 250 solid             # obj 266
paint K cart 4E,4F 214 185 254 212 solid             # obj 308
paint C cart 4E,4F 214 212 254 239 solid             # obj 309
paint C cart 4E,4F 214 158 254 185 solid             # obj 310
paint K cart 50,51 69 54 109 81 solid                # obj 323
paint C cart 50,51 29 189 69 216 solid               # obj 324
paint C cart 50,51 29 162 69 189 solid               # obj 325
paint C cart 50,51 29 135 69 162 solid               # obj 326
paint C cart 50,51 29 108 69 135 solid               # obj 327
paint C cart 50,51 29 81 69 108 solid                # obj 328
paint C cart 50,51 29 54 69 81 solid                 # obj 329
paint C cart 50,51 29 27 69 54 solid                 # obj 330
paint C cart 50,51 29 0 69 27 solid                  # obj 331
paint C cart 50,51 29 216 69 243 solid               # obj 332
paint I cart 17 76 200 100 244                       # obj 57
paint C cart 1C 0 227 38 254 solid                   # obj 105
paint C cart 1C 40 200 78 227 solid                  # obj 106
paint C cart 1D 40 227 78 254 solid                  # obj 111
paint G cart 4E,4F 119 186 141 230                   # obj 311
paint C cart 19 200 220 246 241 solid                # obj 82
paint I cart 4A,4B 172 191 203 221                   # obj 267
paint O cart 4A,4B 172 221 203 251                   # obj 268
paint O cart 4C 120 173 149 204                      # obj 282
paint X cart 4C 87 197 116 228                       # obj 283
paint G cart 20 137 200 156 247                      # obj 123
paint G cart 50,51 85 196 100 254                    # obj 337
paint G cart 50,51 69 199 84 256                     # obj 338
paint I cart 1B 128 200 157 229                      # obj 98
paint O cart 4A,4B 203 223 228 256                   # obj 269
paint O cart 4E,4F 93 177 118 210                    # obj 312
paint O cart 4C,4D 120 204 148 233                   # obj 285
paint C cart 4C,4D 217 187 253 209 solid             # obj 286
paint C cart 4C,4D 217 143 253 165 solid             # obj 287
paint C cart 4C,4D 217 121 253 143 solid             # obj 288
paint C cart 4C,4D 217 165 253 187 solid             # obj 289
paint C cart 4C,4D 217 209 253 231 solid             # obj 290
paint G cart 4C,4D 186 227 213 256                   # obj 291
paint O cart 4C,4D 87 174 119 197                    # obj 292
paint H cart 50,51 85 99 106 134                     # obj 340
paint M cart 21 125 227 152 254                      # obj 124
paint M cart 21 96 229 123 256                       # obj 125
paint M cart 21 125 200 152 227                      # obj 126
paint T cart 21 67 229 94 256 solid                  # obj 127
paint D cart 21 214 220 241 247                      # obj 128
paint C cart 19 76 234 116 252 solid                 # obj 83
paint C cart 19 0 238 40 256 solid                   # obj 84
paint C cart 48,49 140 237 180 255 solid             # obj 252
paint C cart 50,51 69 81 109 99 solid                # obj 341
paint O cart 46,47 68 200 88 234                     # obj 240
paint G cart 4A,4B 62 211 85 240                     # obj 270
paint G cart 22 0 200 16 241                         # obj 130
paint O cart 4C,4D 87 228 112 253                    # obj 293
paint G cart 22 32 200 48 238                        # obj 131
paint G cart 22 16 200 32 238                        # obj 132
paint G cart 4C,4D 120 233 145 256                   # obj 294
paint X cart 13 129 227 151 252                      # obj 34
paint G cart 22 48 200 64 234                        # obj 133
paint G cart 22 144 200 160 233                      # obj 134
paint G cart 22 128 200 144 233                      # obj 135
paint G cart 22 80 200 96 233                        # obj 136
paint G cart 22 112 200 128 233                      # obj 137
paint X cart 15 234 138 255 163                      # obj 50
paint H cart 4E,4F 119 230 140 254                   # obj 314
paint O cart 17 231 0 251 25                         # obj 58
paint O cart 17 231 25 251 50                        # obj 60
paint H cart 42,43 136 234 158 256                   # obj 209
paint X cart 17 231 75 251 99                        # obj 61
paint X cart 17 231 99 251 123                       # obj 62
paint G cart 22 224 220 240 250                      # obj 138
paint G cart 22 208 220 224 250                      # obj 139
paint G cart 22 176 220 192 250                      # obj 140
paint G cart 22 160 220 176 250                      # obj 141
paint G cart 23 0 200 16 230                         # obj 142
paint G cart 50,51 132 64 147 96                     # obj 345
paint G cart 50,51 132 96 147 128                    # obj 346
paint G cart 50,51 132 0 147 32                      # obj 347
paint G cart 50,51 132 32 147 64                     # obj 348
paint G cart 42,43 228 233 250 254                   # obj 210
paint G cart 50,51 11 215 28 242                     # obj 349
paint G cart 50,51 132 128 147 158                   # obj 350
paint G cart 46,47 68 234 88 256                     # obj 241
paint C cart 48,49 95 239 131 251 solid              # obj 253
paint C cart 48,49 52 241 88 253 solid               # obj 254
paint G cart 10 129 237 149 255                      # obj 4
paint C cart 10 160 240 200 249 solid                # obj 5
paint G cart 14 225 236 245 254                      # obj 44
paint G cart 17 231 236 251 254                      # obj 64
paint G cart 17 231 146 251 164                      # obj 65
paint G cart 17 231 218 251 236                      # obj 66
paint G cart 17 231 200 251 218                      # obj 67
paint G cart 17 231 182 251 200                      # obj 68
paint G cart 17 231 164 251 182                      # obj 69
paint G cart 18 231 0 251 18                         # obj 77
paint O cart 4A,4B 203 198 217 223                   # obj 271
paint C cart 10 200 240 240 248 solid                # obj 6
paint G cart 50 132 186 143 214                      # obj 351
paint G cart 50,51 69 161 85 180                     # obj 352
paint H cart 44 224 239 240 255                      # obj 224
paint G cart 4E,4F 214 239 229 256                   # obj 316
paint C cart 44,45 0 246 36 253 solid                # obj 225
paint C cart 48,49 183 246 219 253 solid             # obj 255
paint G cart 13 237 233 247 256                      # obj 35
paint G cart 18 218 213 228 236                      # obj 79
paint G cart 1A 27 233 37 256                        # obj 91
paint G cart 4E,4F 62 238 78 252                     # obj 317
paint P cart 12 147 200 158 220                      # obj 17
paint P cart 12 147 220 158 240                      # obj 18
paint P cart 13 237 213 248 233                      # obj 36
paint G cart 1A 40 231 50 253                        # obj 92
paint O cart 50,51 85 134 96 154                     # obj 354
paint G cart 4E,4F 80 222 93 238                     # obj 318
paint G cart 4E,4F 80 206 93 222                     # obj 319
paint G cart 4E,4F 80 238 91 255                     # obj 320
paint P cart 13 151 200 160 218                      # obj 37
paint P cart 13 151 218 160 236                      # obj 38
paint P cart 13 151 236 160 254                      # obj 39
paint O cart 4A,4B 62 240 71 256                     # obj 272
paint P cart 12 0 245 12 255                         # obj 19
paint P cart 12 60 245 72 254                        # obj 20
paint P cart 12 108 245 120 254                      # obj 21
paint P cart 12 12 245 24 254                        # obj 22
paint P cart 12 24 245 36 254                        # obj 23
paint P cart 12 36 245 48 254                        # obj 24
paint P cart 12 48 245 60 254                        # obj 25
paint P cart 12 72 245 84 254                        # obj 26
paint P cart 12 84 245 96 254                        # obj 27
paint P cart 12 96 245 108 254                       # obj 28
paint P cart 12 217 247 228 254                      # obj 29

# --- Manual splits of full-screen pictures (sheet x = screen y, sheet y = screen x) ---
paint M cart 20 0 0 160 200 opaque
paint P cart 21 0 0 160 200
paint P cart 22 0 0 160 200
paint W cart 23 0 0 160 200
paint I cart 1C 0 0 160 200
paint W cart 1D 0 0 160 200
paint W cart 1E 0 0 160 200
paint R cart 1F 0 0 160 200
paint W cart 1F 0 0 82 120
# Options: chip pile below the gradient header
paint H cart 26 62 0 160 200
# Choose your machine: slot machine
paint M cart 33 60 100 150 190

# Reel cells (banks 16-18, x 160-232): BAR, cherries, orange
paint Z cart 16 160 0 184 36
paint B cart 16 160 36 184 72
paint X cart 16 160 72 184 108
paint B cart 16 160 108 184 145
paint B cart 16 184 0 208 36
paint Z cart 16 184 36 208 72
paint Z cart 16 184 72 208 108
paint X cart 16 184 108 208 145
paint X cart 16 208 0 232 36
paint X cart 16 208 36 232 72
paint Z cart 16 208 72 232 108
paint B cart 16 208 108 232 145
paint B cart 17 160 0 184 36
paint Z cart 17 160 36 184 72
paint Z cart 17 160 72 184 108
paint X cart 17 160 108 184 145
paint X cart 17 184 0 208 36
paint X cart 17 184 36 208 72
paint Z cart 17 184 72 208 108
paint B cart 17 184 108 208 145
paint Z cart 17 208 0 232 36
paint B cart 17 208 36 232 72
paint X cart 17 208 72 232 108
paint B cart 17 208 108 232 145
paint X cart 18 160 0 184 36
paint X cart 18 160 36 184 72
paint Z cart 18 160 72 184 108
paint B cart 18 160 108 184 145
paint Z cart 18 184 0 208 36
paint B cart 18 184 36 208 72
paint X cart 18 184 72 208 108
paint B cart 18 184 108 208 145
paint B cart 18 208 0 232 36
paint Z cart 18 208 36 232 72
paint Z cart 18 208 72 232 108
paint X cart 18 208 108 232 145
# Symbol strip (x 230-256): bet tray, dino head, payline symbols
paint G cart 16 230 0 256 85
paint D cart 16 230 85 256 119
paint X cart 16 230 119 256 150
paint B cart 16 230 150 256 226
paint U cart 16 230 226 256 256
paint Y cart 17 230 0 256 25
paint O cart 17 230 25 256 51
paint B cart 17 230 51 256 76
paint X cart 17 230 76 256 124
paint Z cart 17 230 124 256 149
paint G cart 17 230 149 256 256

# Roulette layout: red-number discs (zoomed boards)
# disc 30 41,9
paint Q cart 30 53 9 60 10
paint Q cart 30 50 10 63 11
paint Q cart 30 48 11 65 12
paint Q cart 30 47 12 66 13
paint Q cart 30 46 13 67 14
paint Q cart 30 45 14 68 15
paint Q cart 30 44 15 69 16
paint Q cart 30 43 16 70 18
paint Q cart 30 42 18 71 21
paint Q cart 30 41 21 72 28
paint Q cart 30 42 28 71 31
paint Q cart 30 43 31 70 33
paint Q cart 30 44 33 69 34
paint Q cart 30 45 34 68 35
paint Q cart 30 46 35 67 36
paint Q cart 30 47 36 66 37
paint Q cart 30 48 37 65 38
paint Q cart 30 50 38 63 39
paint Q cart 30 53 39 60 40
# disc 30 9,41
paint Q cart 30 21 41 28 42
paint Q cart 30 18 42 31 43
paint Q cart 30 16 43 33 44
paint Q cart 30 15 44 34 45
paint Q cart 30 14 45 35 46
paint Q cart 30 13 46 36 47
paint Q cart 30 12 47 37 48
paint Q cart 30 11 48 38 50
paint Q cart 30 10 50 39 53
paint Q cart 30 9 53 40 60
paint Q cart 30 10 60 39 63
paint Q cart 30 11 63 38 65
paint Q cart 30 12 65 37 66
paint Q cart 30 13 66 36 67
paint Q cart 30 14 67 35 68
paint Q cart 30 15 68 34 69
paint Q cart 30 16 69 33 70
paint Q cart 30 18 70 31 71
paint Q cart 30 21 71 28 72
# disc 30 73,41
paint Q cart 30 85 41 92 42
paint Q cart 30 82 42 95 43
paint Q cart 30 80 43 97 44
paint Q cart 30 79 44 98 45
paint Q cart 30 78 45 99 46
paint Q cart 30 77 46 100 47
paint Q cart 30 76 47 101 48
paint Q cart 30 75 48 102 50
paint Q cart 30 74 50 103 53
paint Q cart 30 73 53 104 60
paint Q cart 30 74 60 103 63
paint Q cart 30 75 63 102 65
paint Q cart 30 76 65 101 66
paint Q cart 30 77 66 100 67
paint Q cart 30 78 67 99 68
paint Q cart 30 79 68 98 69
paint Q cart 30 80 69 97 70
paint Q cart 30 82 70 95 71
paint Q cart 30 85 71 92 72
# disc 30 9,73
paint Q cart 30 21 73 28 74
paint Q cart 30 18 74 31 75
paint Q cart 30 16 75 33 76
paint Q cart 30 15 76 34 77
paint Q cart 30 14 77 35 78
paint Q cart 30 13 78 36 79
paint Q cart 30 12 79 37 80
paint Q cart 30 11 80 38 82
paint Q cart 30 10 82 39 85
paint Q cart 30 9 85 40 92
paint Q cart 30 10 92 39 95
paint Q cart 30 11 95 38 97
paint Q cart 30 12 97 37 98
paint Q cart 30 13 98 36 99
paint Q cart 30 14 99 35 100
paint Q cart 30 15 100 34 101
paint Q cart 30 16 101 33 102
paint Q cart 30 18 102 31 103
paint Q cart 30 21 103 28 104
# disc 30 41,105
paint Q cart 30 53 105 60 106
paint Q cart 30 50 106 63 107
paint Q cart 30 48 107 65 108
paint Q cart 30 47 108 66 109
paint Q cart 30 46 109 67 110
paint Q cart 30 45 110 68 111
paint Q cart 30 44 111 69 112
paint Q cart 30 43 112 70 114
paint Q cart 30 42 114 71 117
paint Q cart 30 41 117 72 124
paint Q cart 30 42 124 71 127
paint Q cart 30 43 127 70 129
paint Q cart 30 44 129 69 130
paint Q cart 30 45 130 68 131
paint Q cart 30 46 131 67 132
paint Q cart 30 47 132 66 133
paint Q cart 30 48 133 65 134
paint Q cart 30 50 134 63 135
paint Q cart 30 53 135 60 136
# disc 30 9,137
paint Q cart 30 21 137 28 138
paint Q cart 30 18 138 31 139
paint Q cart 30 16 139 33 140
paint Q cart 30 15 140 34 141
paint Q cart 30 14 141 35 142
paint Q cart 30 13 142 36 143
paint Q cart 30 12 143 37 144
paint Q cart 30 11 144 38 146
paint Q cart 30 10 146 39 149
paint Q cart 30 9 149 40 156
paint Q cart 30 10 156 39 159
paint Q cart 30 11 159 38 161
paint Q cart 30 12 161 37 162
paint Q cart 30 13 162 36 163
paint Q cart 30 14 163 35 164
paint Q cart 30 15 164 34 165
paint Q cart 30 16 165 33 166
paint Q cart 30 18 166 31 167
paint Q cart 30 21 167 28 168
# disc 30 73,137
paint Q cart 30 85 137 92 138
paint Q cart 30 82 138 95 139
paint Q cart 30 80 139 97 140
paint Q cart 30 79 140 98 141
paint Q cart 30 78 141 99 142
paint Q cart 30 77 142 100 143
paint Q cart 30 76 143 101 144
paint Q cart 30 75 144 102 146
paint Q cart 30 74 146 103 149
paint Q cart 30 73 149 104 156
paint Q cart 30 74 156 103 159
paint Q cart 30 75 159 102 161
paint Q cart 30 76 161 101 162
paint Q cart 30 77 162 100 163
paint Q cart 30 78 163 99 164
paint Q cart 30 79 164 98 165
paint Q cart 30 80 165 97 166
paint Q cart 30 82 166 95 167
paint Q cart 30 85 167 92 168
# disc 30 9,169
paint Q cart 30 9 169 40 170
paint Q cart 30 9 170 10 196
# disc 30 41,169
paint Q cart 30 41 169 72 170
paint Q cart 30 41 170 42 196
# disc 30 73,169
paint Q cart 30 73 169 104 170
paint Q cart 30 73 170 74 196
# disc 31 41,9
paint Q cart 31 53 9 60 10
paint Q cart 31 50 10 63 11
paint Q cart 31 48 11 65 12
paint Q cart 31 47 12 66 13
paint Q cart 31 46 13 67 14
paint Q cart 31 45 14 68 15
paint Q cart 31 44 15 69 16
paint Q cart 31 43 16 70 18
paint Q cart 31 42 18 71 21
paint Q cart 31 41 21 72 28
paint Q cart 31 42 28 71 31
paint Q cart 31 43 31 70 33
paint Q cart 31 44 33 69 34
paint Q cart 31 45 34 68 35
paint Q cart 31 46 35 67 36
paint Q cart 31 47 36 66 37
paint Q cart 31 48 37 65 38
paint Q cart 31 50 38 63 39
paint Q cart 31 53 39 60 40
# disc 31 9,41
paint Q cart 31 21 41 28 42
paint Q cart 31 18 42 31 43
paint Q cart 31 16 43 33 44
paint Q cart 31 15 44 34 45
paint Q cart 31 14 45 35 46
paint Q cart 31 13 46 36 47
paint Q cart 31 12 47 37 48
paint Q cart 31 11 48 38 50
paint Q cart 31 10 50 39 53
paint Q cart 31 9 53 40 60
paint Q cart 31 10 60 39 63
paint Q cart 31 11 63 38 65
paint Q cart 31 12 65 37 66
paint Q cart 31 13 66 36 67
paint Q cart 31 14 67 35 68
paint Q cart 31 15 68 34 69
paint Q cart 31 16 69 33 70
paint Q cart 31 18 70 31 71
paint Q cart 31 21 71 28 72
# disc 31 73,41
paint Q cart 31 85 41 92 42
paint Q cart 31 82 42 95 43
paint Q cart 31 80 43 97 44
paint Q cart 31 79 44 98 45
paint Q cart 31 78 45 99 46
paint Q cart 31 77 46 100 47
paint Q cart 31 76 47 101 48
paint Q cart 31 75 48 102 50
paint Q cart 31 74 50 103 53
paint Q cart 31 73 53 104 60
paint Q cart 31 74 60 103 63
paint Q cart 31 75 63 102 65
paint Q cart 31 76 65 101 66
paint Q cart 31 77 66 100 67
paint Q cart 31 78 67 99 68
paint Q cart 31 79 68 98 69
paint Q cart 31 80 69 97 70
paint Q cart 31 82 70 95 71
paint Q cart 31 85 71 92 72
# disc 31 9,73
paint Q cart 31 21 73 28 74
paint Q cart 31 18 74 31 75
paint Q cart 31 16 75 33 76
paint Q cart 31 15 76 34 77
paint Q cart 31 14 77 35 78
paint Q cart 31 13 78 36 79
paint Q cart 31 12 79 37 80
paint Q cart 31 11 80 38 82
paint Q cart 31 10 82 39 85
paint Q cart 31 9 85 40 92
paint Q cart 31 10 92 39 95
paint Q cart 31 11 95 38 97
paint Q cart 31 12 97 37 98
paint Q cart 31 13 98 36 99
paint Q cart 31 14 99 35 100
paint Q cart 31 15 100 34 101
paint Q cart 31 16 101 33 102
paint Q cart 31 18 102 31 103
paint Q cart 31 21 103 28 104
# disc 31 73,73
paint Q cart 31 85 73 92 74
paint Q cart 31 82 74 95 75
paint Q cart 31 80 75 97 76
paint Q cart 31 79 76 98 77
paint Q cart 31 78 77 99 78
paint Q cart 31 77 78 100 79
paint Q cart 31 76 79 101 80
paint Q cart 31 75 80 102 82
paint Q cart 31 74 82 103 85
paint Q cart 31 73 85 104 92
paint Q cart 31 74 92 103 95
paint Q cart 31 75 95 102 97
paint Q cart 31 76 97 101 98
paint Q cart 31 77 98 100 99
paint Q cart 31 78 99 99 100
paint Q cart 31 79 100 98 101
paint Q cart 31 80 101 97 102
paint Q cart 31 82 102 95 103
paint Q cart 31 85 103 92 104
# disc 31 41,105
paint Q cart 31 53 105 60 106
paint Q cart 31 50 106 63 107
paint Q cart 31 48 107 65 108
paint Q cart 31 47 108 66 109
paint Q cart 31 46 109 67 110
paint Q cart 31 45 110 68 111
paint Q cart 31 44 111 69 112
paint Q cart 31 43 112 70 114
paint Q cart 31 42 114 71 117
paint Q cart 31 41 117 72 124
paint Q cart 31 42 124 71 127
paint Q cart 31 43 127 70 129
paint Q cart 31 44 129 69 130
paint Q cart 31 45 130 68 131
paint Q cart 31 46 131 67 132
paint Q cart 31 47 132 66 133
paint Q cart 31 48 133 65 134
paint Q cart 31 50 134 63 135
paint Q cart 31 53 135 60 136
# disc 31 9,137
paint Q cart 31 21 137 28 138
paint Q cart 31 18 138 31 139
paint Q cart 31 16 139 33 140
paint Q cart 31 15 140 34 141
paint Q cart 31 14 141 35 142
paint Q cart 31 13 142 36 143
paint Q cart 31 12 143 37 144
paint Q cart 31 11 144 38 146
paint Q cart 31 10 146 39 149
paint Q cart 31 9 149 40 156
paint Q cart 31 10 156 39 159
paint Q cart 31 11 159 38 161
paint Q cart 31 12 161 37 162
paint Q cart 31 13 162 36 163
paint Q cart 31 14 163 35 164
paint Q cart 31 15 164 34 165
paint Q cart 31 16 165 33 166
paint Q cart 31 18 166 31 167
paint Q cart 31 21 167 28 168
# disc 31 73,137
paint Q cart 31 85 137 92 138
paint Q cart 31 82 138 95 139
paint Q cart 31 80 139 97 140
paint Q cart 31 79 140 98 141
paint Q cart 31 78 141 99 142
paint Q cart 31 77 142 100 143
paint Q cart 31 76 143 101 144
paint Q cart 31 75 144 102 146
paint Q cart 31 74 146 103 149
paint Q cart 31 73 149 104 156
paint Q cart 31 74 156 103 159
paint Q cart 31 75 159 102 161
paint Q cart 31 76 161 101 162
paint Q cart 31 77 162 100 163
paint Q cart 31 78 163 99 164
paint Q cart 31 79 164 98 165
paint Q cart 31 80 165 97 166
paint Q cart 31 82 166 95 167
paint Q cart 31 85 167 92 168
# disc 31 9,169
paint Q cart 31 21 169 28 170
paint Q cart 31 18 170 31 171
paint Q cart 31 16 171 33 172
paint Q cart 31 15 172 34 173
paint Q cart 31 14 173 35 174
paint Q cart 31 13 174 36 175
paint Q cart 31 12 175 37 176
paint Q cart 31 11 176 38 178
paint Q cart 31 10 178 39 181
paint Q cart 31 9 181 40 188
paint Q cart 31 10 188 39 191
paint Q cart 31 11 191 38 193
paint Q cart 31 12 193 37 194
paint Q cart 31 13 194 36 195
paint Q cart 31 14 195 35 196
paint Q cart 31 15 196 34 197
paint Q cart 31 16 197 33 198
paint Q cart 31 18 198 31 199
paint Q cart 31 21 199 28 200
# disc 32 9,41
paint Q cart 32 21 41 28 42
paint Q cart 32 18 42 31 43
paint Q cart 32 16 43 33 44
paint Q cart 32 15 44 34 45
paint Q cart 32 14 45 35 46
paint Q cart 32 13 46 36 47
paint Q cart 32 12 47 37 48
paint Q cart 32 11 48 38 50
paint Q cart 32 10 50 39 53
paint Q cart 32 9 53 40 60
paint Q cart 32 10 60 39 63
paint Q cart 32 11 63 38 65
paint Q cart 32 12 65 37 66
paint Q cart 32 13 66 36 67
paint Q cart 32 14 67 35 68
paint Q cart 32 15 68 34 69
paint Q cart 32 16 69 33 70
paint Q cart 32 18 70 31 71
paint Q cart 32 21 71 28 72
# disc 32 73,41
paint Q cart 32 85 41 92 42
paint Q cart 32 82 42 95 43
paint Q cart 32 80 43 97 44
paint Q cart 32 79 44 98 45
paint Q cart 32 78 45 99 46
paint Q cart 32 77 46 100 47
paint Q cart 32 76 47 101 48
paint Q cart 32 75 48 102 50
paint Q cart 32 74 50 103 53
paint Q cart 32 73 53 104 60
paint Q cart 32 74 60 103 63
paint Q cart 32 75 63 102 65
paint Q cart 32 76 65 101 66
paint Q cart 32 77 66 100 67
paint Q cart 32 78 67 99 68
paint Q cart 32 79 68 98 69
paint Q cart 32 80 69 97 70
paint Q cart 32 82 70 95 71
paint Q cart 32 85 71 92 72
# disc 32 41,73
paint Q cart 32 53 73 60 74
paint Q cart 32 50 74 63 75
paint Q cart 32 48 75 65 76
paint Q cart 32 47 76 66 77
paint Q cart 32 46 77 67 78
paint Q cart 32 45 78 68 79
paint Q cart 32 44 79 69 80
paint Q cart 32 43 80 70 82
paint Q cart 32 42 82 71 85
paint Q cart 32 41 85 72 92
paint Q cart 32 42 92 71 95
paint Q cart 32 43 95 70 97
paint Q cart 32 44 97 69 98
paint Q cart 32 45 98 68 99
paint Q cart 32 46 99 67 100
paint Q cart 32 47 100 66 101
paint Q cart 32 48 101 65 102
paint Q cart 32 50 102 63 103
paint Q cart 32 53 103 60 104
# disc 32 9,105
paint Q cart 32 21 105 28 106
paint Q cart 32 18 106 31 107
paint Q cart 32 16 107 33 108
paint Q cart 32 15 108 34 109
paint Q cart 32 14 109 35 110
paint Q cart 32 13 110 36 111
paint Q cart 32 12 111 37 112
paint Q cart 32 11 112 38 114
paint Q cart 32 10 114 39 117
paint Q cart 32 9 117 40 124
paint Q cart 32 10 124 39 127
paint Q cart 32 11 127 38 129
paint Q cart 32 12 129 37 130
paint Q cart 32 13 130 36 131
paint Q cart 32 14 131 35 132
paint Q cart 32 15 132 34 133
paint Q cart 32 16 133 33 134
paint Q cart 32 18 134 31 135
paint Q cart 32 21 135 28 136
# disc 32 73,105
paint Q cart 32 85 105 92 106
paint Q cart 32 82 106 95 107
paint Q cart 32 80 107 97 108
paint Q cart 32 79 108 98 109
paint Q cart 32 78 109 99 110
paint Q cart 32 77 110 100 111
paint Q cart 32 76 111 101 112
paint Q cart 32 75 112 102 114
paint Q cart 32 74 114 103 117
paint Q cart 32 73 117 104 124
paint Q cart 32 74 124 103 127
paint Q cart 32 75 127 102 129
paint Q cart 32 76 129 101 130
paint Q cart 32 77 130 100 131
paint Q cart 32 78 131 99 132
paint Q cart 32 79 132 98 133
paint Q cart 32 80 133 97 134
paint Q cart 32 82 134 95 135
paint Q cart 32 85 135 92 136
# disc 32 9,137
paint Q cart 32 21 137 28 138
paint Q cart 32 18 138 31 139
paint Q cart 32 16 139 33 140
paint Q cart 32 15 140 34 141
paint Q cart 32 14 141 35 142
paint Q cart 32 13 142 36 143
paint Q cart 32 12 143 37 144
paint Q cart 32 11 144 38 146
paint Q cart 32 10 146 39 149
paint Q cart 32 9 149 40 156
paint Q cart 32 10 156 39 159
paint Q cart 32 11 159 38 161
paint Q cart 32 12 161 37 162
paint Q cart 32 13 162 36 163
paint Q cart 32 14 163 35 164
paint Q cart 32 15 164 34 165
paint Q cart 32 16 165 33 166
paint Q cart 32 18 166 31 167
paint Q cart 32 21 167 28 168
# disc 32 41,169
paint Q cart 32 53 169 60 170
paint Q cart 32 50 170 63 171
paint Q cart 32 48 171 65 172
paint Q cart 32 47 172 66 173
paint Q cart 32 46 173 67 174
paint Q cart 32 45 174 68 175
paint Q cart 32 44 175 69 176
paint Q cart 32 43 176 70 178
paint Q cart 32 42 178 71 181
paint Q cart 32 41 181 72 188
paint Q cart 32 42 188 71 191
paint Q cart 32 43 191 70 193
paint Q cart 32 44 193 69 194
paint Q cart 32 45 194 68 195
paint Q cart 32 46 195 67 196
paint Q cart 32 47 196 66 197
paint Q cart 32 48 197 65 198
paint Q cart 32 50 198 63 199
paint Q cart 32 53 199 60 200
# disc 32 105,169
paint Q cart 32 105 169 128 170
paint Q cart 32 105 170 106 200

# --- Fixes from origin checks ---
# Roulette result zoom frames (two per bank, x 160-256)
paint W cart 19,1A,1B,1C,1D,1E,1F,20,21,22,23,24,25,26,27,28,29,2A,2B 160 0 256 200 opaque
# Card rows along the bottom of the roulette-zoom banks
paint C cart 1C,1D,1E,1F 0 200 256 256
paint C cart 1A,1B 160 200 256 256
