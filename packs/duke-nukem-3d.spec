# Duke Nukem 3D colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Duke Nukem 3D.tgc> --kernel <external BIOS> \
#       packs/duke-nukem-3d.spec -o packs/duke-nukem-3d.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Palette follows the box art and the PC game: red/orange metallic DUKE NUKEM logo, Duke over
# an orange mushroom cloud, gold menu text on gunmetal, a silver status bar with amber trim.
# Enemies as on the PC: pig cops with tan hide in blue uniforms, olive-and-tan assault
# troopers, brown enforcers and ash-brown octabrains with pale tusks.
#
# Every enemy, wall and prop was classified from blit logs of all 15 levels' rooms (309 of the
# 325 segments), not just the first level of each episode.
#
# Art layout: 20-23 and 51-57/7E/7F title mushroom cloud (Duke himself is a sprite in 5C, his arms in 6C), 24
# menu screen, 25-27 episode intro cutscenes, 3A/3B radiation logos, 50 copyright text, 3E rows
# 213-237 the HUD strip, 58-7D paired detail-plane banks of near enemies and first-person
# weapons. Kernel bank 4 holds the full-screen clear and kernel bank 6 the fonts.
#
# Walls come in nine textures, one colour each. Each texture is drawn from four kinds of art:
#   side views      28-39 (0-136, columns 0-200), two banks per texture
#   corridor views  3C-48 (0-136, columns 0-88 and 88-176), mirrored on screen
#   back walls      strips at columns 200-244 of 28-39 and 176-256 of 3C/3D
#   end walls       24-column slices, one per distance, and flat walls, in many banks
# so all four must agree, or a wall changes colour as Duke walks. The strips of 28, 29 and 2A
# serve both the blue tech walls and the equipment racks, so those two share their dark pens.
# Floors have their own ramps, cut along the skirting line in 4-column steps.
#
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). This game shows art
# values 3, 2, 1 and 0 as pens 0, 1, 2 and 4; pen 3 is unused (kept between 2 and 4).
cart 884568D1 200000
name Duke Nukem 3D

ramp 1 steel 10,10,12 62,62,68 132,134,140 172,174,180 212,214,220
ramp 2 brick 14,8,8 90,40,28 165,90,58 200,130,90 235,180,130
ramp 3 tech 6,10,20 40,58,88 100,130,165 145,175,205 190,215,235
ramp 5 hud 10,8,8 128,66,22 226,150,40 223,186,134 220,222,228
ramp 6 font 8,5,3 160,80,18 235,160,45 245,195,80 255,225,110
ramp 7 frame 6,6,10 60,65,80 130,140,155 170,180,192 215,220,230
ramp 8 logo 8,2,2 160,25,12 245,120,30 250,175,75 255,230,120
ramp 9 menu-text 8,5,3 170,100,15 245,190,45 250,215,105 255,245,170
ramp A title-cloud 30,6,10 130,40,22 230,125,40 245,180,100 255,235,160
# Duke on the title: red tank top, blond hair, blue jeans; his arms and guns are a second sprite (6C)
ramp D duke-top 56,8,10 150,30,24 220,155,105 238,190,140 252,222,180
ramp H duke-hair 12,8,8 120,80,30 235,190,80 245,210,95 255,230,120
ramp J duke-jeans 12,16,40 44,62,124 96,124,184 140,164,210 190,205,235
ramp E duke-arms 12,8,8 84,66,62 220,155,105 238,190,140 252,222,180
ramp R radiation 10,8,0 120,90,8 225,185,30 240,212,90 255,240,150
ramp K black 6,4,8 40,30,30 120,110,100 160,150,140 200,190,180
ramp I cutscene 8,10,18 50,60,95 170,130,100 210,178,138 250,225,175
ramp P pigcop 8,8,20 40,58,140 226,168,130 236,192,160 246,216,190
ramp T trooper 14,16,8 98,90,48 212,162,112 227,192,146 242,222,180
ramp O octabrain 18,10,8 94,64,46 170,130,98 206,174,146 242,222,198
ramp B enforcer 14,8,8 124,64,36 218,148,96 232,178,130 246,208,164
ramp G gibs 20,4,4 110,18,12 185,55,38 212,98,74 240,140,110
ramp W weapon 8,8,10 85,75,75 205,155,115 225,185,145 245,215,180
ramp F fire 120,20,0 225,90,10 255,190,50 255,220,120 255,250,200
ramp M medkit 60,10,10 200,200,200 235,235,235 240,140,130 230,30,30
ramp V armour 10,14,6 60,80,35 135,155,75 172,188,112 210,220,150
ramp N neon 20,0,20 170,20,100 250,100,190 252,160,215 255,220,240
ramp Q shopfront 10,8,6 75,55,40 140,155,160 178,192,198 215,230,235
ramp g glass-far 10,8,6 62,74,84 140,155,160 178,192,198 215,230,235
ramp X plant 4,12,4 30,85,30 100,165,65 150,198,108 200,230,150
# Walls: concrete panels, planked concrete, ribbed metal, equipment racks, circuitry, wood panels, train
ramp c panels 10,11,14 66,68,76 146,148,152 180,181,182 214,214,212
ramp p planks 12,10,8 84,70,50 172,152,112 200,183,144 228,214,176
ramp r ribbed 8,12,12 52,66,62 126,146,134 163,181,167 200,216,200
ramp k racks 6,10,20 40,58,88 176,150,104 206,185,142 236,220,180
ramp e circuitry 4,14,16 24,84,80 84,180,150 142,212,182 200,245,215
ramp d woodwall 14,9,6 88,54,30 168,118,70 197,152,100 226,186,130
ramp u train 10,10,14 70,74,92 150,156,170 183,188,199 216,220,228
# Floors: street and building, tech
ramp s floor 10,10,12 62,58,58 134,126,120 165,158,151 196,190,182
ramp t techfloor 6,10,20 40,52,76 98,116,140 138,156,177 178,196,214
# Props: wooden crates, doors and furniture; cola machines, curtains and hydrants; hazard signs; poster
ramp y wood 16,10,6 104,64,32 186,132,78 210,166,114 235,200,150
ramp j red 18,6,8 136,26,30 214,96,80 232,161,147 250,226,214
ramp z hazard 12,12,12 88,78,52 206,170,56 229,204,123 252,238,190
ramp o poster 8,6,10 100,30,30 208,124,88 226,169,134 245,215,180

# --- Base: every artwork bank in steel grey ---
paint 1 cart 20,21,22,23,24,25,26,27,28,29,2A,2B,2C,2D,2E,2F,30,31,32,33,34,35,36,37,38,39,3A,3B,3C,3D,3E,3F,40,41,42,43,44,45,46,47,48,49,4A,4B,4C,4D,4E,4F,50,51,52,53,54,55,56,57,58,59,5A,5B,5C,5D,5E,5F,60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F,70,71,72,73,74,75,76,77,78,79,7A,7B,7C,7D,7E,7F 0 0 256 256 opaque

# --- Kernel: full-screen clear and fonts ---
fill K kernel 010000 160 200
fill 6 kernel 018200 256 16
fill 6 kernel 019400 256 32
fill 6 kernel 01B000 256 48

# --- Walls: side views (two banks per texture) and corridor views ---
paint u cart 28,29 0 0 136 200 opaque
paint r cart 2A,2B 0 0 136 200 opaque
paint e cart 2C,2D 0 0 136 200 opaque
paint 3 cart 2E,2F 0 0 136 200 opaque
paint k cart 30,31 0 0 136 200 opaque
paint c cart 32,33 0 0 136 200 opaque
paint p cart 34,35 0 0 136 200 opaque
paint d cart 36,37 0 0 136 200 opaque
paint 2 cart 38,39 0 0 136 200 opaque
paint u cart 3C 0 0 136 176 opaque
paint e cart 3D 0 0 136 176 opaque
paint e cart 3E 0 0 136 88 opaque
paint 3 cart 3E 0 88 136 176 opaque
paint 3 cart 3F 0 0 136 176 opaque
paint k cart 40 0 0 136 176 opaque
paint k cart 41 0 0 136 88 opaque
paint r cart 41 0 88 136 176 opaque
paint r cart 42 0 0 136 176 opaque
paint c cart 43 0 0 136 176 opaque
paint c cart 44 0 0 136 88 opaque
paint p cart 44 0 88 136 176 opaque
paint p cart 45 0 0 136 176 opaque
paint d cart 46 0 0 136 176 opaque
paint d cart 47 0 0 136 88 opaque
paint 2 cart 47 0 88 136 176 opaque
paint 2 cart 48 0 0 136 176 opaque
# --- Back walls behind open rooms: dark wall above, floor below ---
paint 3 cart 28,29 0 200 80 244 opaque
paint t cart 28,29 80 200 136 244 opaque
paint 3 cart 2A 0 200 80 244 opaque
paint t cart 2A 80 200 136 244 opaque
paint e cart 2C,2D 0 200 80 240 opaque
paint t cart 2C,2D 80 200 136 240 opaque
paint e cart 2E 0 200 80 240 opaque
paint t cart 2E 80 200 136 240 opaque
paint r cart 2F,30,31 0 200 70 240 opaque
paint s cart 2F,30,31 70 200 136 240 opaque
paint c cart 32,33,34 0 200 70 240 opaque
paint s cart 32,33,34 70 200 136 240 opaque
paint p cart 35,36,37 0 200 70 240 opaque
paint s cart 35,36,37 70 200 136 240 opaque
paint d cart 38,39 0 200 70 240 opaque
paint s cart 38,39 70 200 136 240 opaque
paint d cart 3C 0 176 70 216 opaque
paint s cart 3C 70 176 136 216 opaque
paint 2 cart 3C 0 216 70 256 opaque
paint s cart 3C 70 216 136 256 opaque
paint 2 cart 3D 0 176 70 256 opaque
paint s cart 3D 70 176 136 256 opaque
# --- Floors of the side views and corridor views, below the skirting line ---
paint s cart 28,2B,32,34,36,38 113 0 136 4 opaque
paint s cart 28,2B,32,34,36,38 111 4 136 8 opaque
paint s cart 28,2B,32,34,36,38 109 8 136 12 opaque
paint s cart 28,2B,32,34,36,38 107 12 136 16 opaque
paint s cart 28,2B,32,34,36,38 105 16 136 20 opaque
paint s cart 28,2B,32,34,36,38 103 20 136 24 opaque
paint s cart 28,2B,32,34,36,38 101 24 136 28 opaque
paint s cart 28,2B,32,34,36,38 99 28 136 32 opaque
paint s cart 28,2B,32,34,36,38 97 32 136 36 opaque
paint s cart 28,2B,32,34,36,38 95 36 136 40 opaque
paint s cart 28,2B,32,34,36,38 93 40 136 44 opaque
paint s cart 28,2B,32,34,36,38 91 44 136 48 opaque
paint s cart 28,2B,32,34,36,38 89 48 136 52 opaque
paint s cart 28,2B,32,34,36,38 88 52 136 56 opaque
paint s cart 28,2B,32,34,36,38 86 56 136 60 opaque
paint s cart 28,2B,32,34,36,38 84 60 136 64 opaque
paint s cart 28,2B,32,34,36,38 82 64 136 68 opaque
paint s cart 28,2B,32,34,36,38 80 68 136 72 opaque
paint s cart 28,2B,32,34,36,38 78 72 136 76 opaque
paint s cart 28,2B,32,34,36,38 76 76 136 80 opaque
paint s cart 28,2B,32,34,36,38 74 80 136 84 opaque
paint s cart 28,2B,32,34,36,38 72 84 136 88 opaque
paint s cart 28,2B,32,34,36,38 70 88 136 92 opaque
paint s cart 28,2B,32,34,36,38 68 92 136 96 opaque
paint s cart 28,2B,32,34,36,38 66 96 136 100 opaque
paint s cart 28,2B,32,34,36,38 64 100 136 104 opaque
paint s cart 28,2B,32,34,36,38 62 104 136 108 opaque
paint s cart 28,2B,32,34,36,38 60 108 136 112 opaque
paint s cart 28,2B,32,34,36,38 58 112 136 116 opaque
paint s cart 28,2B,32,34,36,38 56 116 136 120 opaque
paint s cart 28,2B,32,34,36,38 56 120 136 124 opaque
paint s cart 28,2B,32,34,36,38 56 124 136 128 opaque
paint s cart 28,2B,32,34,36,38 56 128 136 132 opaque
paint s cart 28,2B,32,34,36,38 56 132 136 136 opaque
paint s cart 28,2B,32,34,36,38 56 136 136 140 opaque
paint s cart 28,2B,32,34,36,38 56 140 136 144 opaque
paint s cart 28,2B,32,34,36,38 56 144 136 148 opaque
paint s cart 28,2B,32,34,36,38 56 148 136 152 opaque
paint s cart 28,2B,32,34,36,38 56 152 136 156 opaque
paint s cart 28,2B,32,34,36,38 56 156 136 160 opaque
paint s cart 28,2B,32,34,36,38 56 160 136 164 opaque
paint s cart 28,2B,32,34,36,38 56 164 136 168 opaque
paint s cart 28,2B,32,34,36,38 56 168 136 172 opaque
paint s cart 28,2B,32,34,36,38 56 172 136 176 opaque
paint s cart 28,2B,32,34,36,38 56 176 136 180 opaque
paint s cart 28,2B,32,34,36,38 56 180 136 184 opaque
paint s cart 28,2B,32,34,36,38 56 184 136 188 opaque
paint s cart 28,2B,32,34,36,38 56 188 136 192 opaque
paint s cart 28,2B,32,34,36,38 56 192 136 196 opaque
paint s cart 28,2B,32,34,36,38 56 196 136 200 opaque
paint t cart 2C,2E,30 118 0 136 4 opaque
paint t cart 2C,2E,30 116 4 136 8 opaque
paint t cart 2C,2E,30 114 8 136 12 opaque
paint t cart 2C,2E,30 113 12 136 16 opaque
paint t cart 2C,2E,30 111 16 136 20 opaque
paint t cart 2C,2E,30 109 20 136 24 opaque
paint t cart 2C,2E,30 107 24 136 28 opaque
paint t cart 2C,2E,30 105 28 136 32 opaque
paint t cart 2C,2E,30 103 32 136 36 opaque
paint t cart 2C,2E,30 101 36 136 40 opaque
paint t cart 2C,2E,30 100 40 136 44 opaque
paint t cart 2C,2E,30 98 44 136 48 opaque
paint t cart 2C,2E,30 96 48 136 52 opaque
paint t cart 2C,2E,30 94 52 136 56 opaque
paint t cart 2C,2E,30 92 56 136 60 opaque
paint t cart 2C,2E,30 90 60 136 64 opaque
paint t cart 2C,2E,30 89 64 136 68 opaque
paint t cart 2C,2E,30 87 68 136 72 opaque
paint t cart 2C,2E,30 85 72 136 76 opaque
paint t cart 2C,2E,30 83 76 136 80 opaque
paint t cart 2C,2E,30 81 80 136 84 opaque
paint t cart 2C,2E,30 79 84 136 88 opaque
paint t cart 2C,2E,30 77 88 136 92 opaque
paint t cart 2C,2E,30 76 92 136 96 opaque
paint t cart 2C,2E,30 74 96 136 100 opaque
paint t cart 2C,2E,30 72 100 136 104 opaque
paint t cart 2C,2E,30 70 104 136 108 opaque
paint t cart 2C,2E,30 68 108 136 112 opaque
paint t cart 2C,2E,30 66 112 136 116 opaque
paint t cart 2C,2E,30 65 116 136 120 opaque
paint t cart 2C,2E,30 63 120 136 124 opaque
paint t cart 2C,2E,30 61 124 136 128 opaque
paint t cart 2C,2E,30 59 128 136 132 opaque
paint t cart 2C,2E,30 57 132 136 136 opaque
paint t cart 2C,2E,30 56 136 136 140 opaque
paint t cart 2C,2E,30 56 140 136 144 opaque
paint t cart 2C,2E,30 56 144 136 148 opaque
paint t cart 2C,2E,30 56 148 136 152 opaque
paint t cart 2C,2E,30 56 152 136 156 opaque
paint t cart 2C,2E,30 56 156 136 160 opaque
paint t cart 2C,2E,30 56 160 136 164 opaque
paint t cart 2C,2E,30 56 164 136 168 opaque
paint t cart 2C,2E,30 56 168 136 172 opaque
paint t cart 2C,2E,30 56 172 136 176 opaque
paint t cart 2C,2E,30 56 176 136 180 opaque
paint t cart 2C,2E,30 56 180 136 184 opaque
paint t cart 2C,2E,30 56 184 136 188 opaque
paint t cart 2C,2E,30 56 188 136 192 opaque
paint t cart 2C,2E,30 56 192 136 196 opaque
paint t cart 2C,2E,30 56 196 136 200 opaque
paint s cart 2A 128 0 136 4 opaque
paint s cart 2A 125 4 136 8 opaque
paint s cart 2A 122 8 136 12 opaque
paint s cart 2A 119 12 136 16 opaque
paint s cart 2A 116 16 136 20 opaque
paint s cart 2A 113 20 136 24 opaque
paint s cart 2A 110 24 136 28 opaque
paint s cart 2A 107 28 136 32 opaque
paint s cart 2A 104 32 136 36 opaque
paint s cart 2A 101 36 136 40 opaque
paint s cart 2A 98 40 136 44 opaque
paint s cart 2A 95 44 136 48 opaque
paint s cart 2A 92 48 136 52 opaque
paint s cart 2A 90 52 136 56 opaque
paint s cart 2A 87 56 136 60 opaque
paint s cart 2A 84 60 136 64 opaque
paint s cart 2A 81 64 136 68 opaque
paint s cart 2A 78 68 136 72 opaque
paint s cart 2A 75 72 136 76 opaque
paint s cart 2A 72 76 136 80 opaque
paint s cart 2A 69 80 136 84 opaque
paint s cart 2A 66 84 136 88 opaque
paint s cart 2A 63 88 136 92 opaque
paint s cart 2A 60 92 136 96 opaque
paint s cart 2A 57 96 136 100 opaque
paint s cart 2A 56 100 136 104 opaque
paint s cart 2A 56 104 136 108 opaque
paint s cart 2A 56 108 136 112 opaque
paint s cart 2A 56 112 136 116 opaque
paint s cart 2A 56 116 136 120 opaque
paint s cart 2A 56 120 136 124 opaque
paint s cart 2A 56 124 136 128 opaque
paint s cart 2A 56 128 136 132 opaque
paint s cart 2A 56 132 136 136 opaque
paint s cart 2A 56 136 136 140 opaque
paint s cart 2A 56 140 136 144 opaque
paint s cart 2A 56 144 136 148 opaque
paint s cart 2A 56 148 136 152 opaque
paint s cart 2A 56 152 136 156 opaque
paint s cart 2A 56 156 136 160 opaque
paint s cart 2A 56 160 136 164 opaque
paint s cart 2A 56 164 136 168 opaque
paint s cart 2A 56 168 136 172 opaque
paint s cart 2A 56 172 136 176 opaque
paint s cart 2A 56 176 136 180 opaque
paint s cart 2A 56 180 136 184 opaque
paint s cart 2A 56 184 136 188 opaque
paint s cart 2A 56 188 136 192 opaque
paint s cart 2A 56 192 136 196 opaque
paint s cart 2A 56 196 136 200 opaque
paint s cart 29,33,35,37,39 110 0 136 4 opaque
paint s cart 29,33,35,37,39 109 4 136 8 opaque
paint s cart 29,33,35,37,39 108 8 136 12 opaque
paint s cart 29,33,35,37,39 107 12 136 16 opaque
paint s cart 29,33,35,37,39 106 16 136 20 opaque
paint s cart 29,33,35,37,39 105 20 136 24 opaque
paint s cart 29,33,35,37,39 104 24 136 28 opaque
paint s cart 29,33,35,37,39 102 28 136 32 opaque
paint s cart 29,33,35,37,39 101 32 136 36 opaque
paint s cart 29,33,35,37,39 100 36 136 40 opaque
paint s cart 29,33,35,37,39 99 40 136 44 opaque
paint s cart 29,33,35,37,39 98 44 136 48 opaque
paint s cart 29,33,35,37,39 97 48 136 52 opaque
paint s cart 29,33,35,37,39 95 52 136 56 opaque
paint s cart 29,33,35,37,39 94 56 136 60 opaque
paint s cart 29,33,35,37,39 93 60 136 64 opaque
paint s cart 29,33,35,37,39 92 64 136 68 opaque
paint s cart 29,33,35,37,39 91 68 136 72 opaque
paint s cart 29,33,35,37,39 90 72 136 76 opaque
paint s cart 29,33,35,37,39 88 76 136 80 opaque
paint s cart 29,33,35,37,39 87 80 136 84 opaque
paint s cart 29,33,35,37,39 86 84 136 88 opaque
paint s cart 29,33,35,37,39 85 88 136 92 opaque
paint s cart 29,33,35,37,39 84 92 136 96 opaque
paint s cart 29,33,35,37,39 83 96 136 100 opaque
paint s cart 29,33,35,37,39 82 100 136 104 opaque
paint s cart 29,33,35,37,39 80 104 136 108 opaque
paint s cart 29,33,35,37,39 79 108 136 112 opaque
paint s cart 29,33,35,37,39 78 112 136 116 opaque
paint s cart 29,33,35,37,39 77 116 136 120 opaque
paint s cart 29,33,35,37,39 76 120 136 124 opaque
paint s cart 29,33,35,37,39 75 124 136 128 opaque
paint s cart 29,33,35,37,39 74 128 136 132 opaque
paint s cart 29,33,35,37,39 72 132 136 136 opaque
paint s cart 29,33,35,37,39 71 136 136 140 opaque
paint s cart 29,33,35,37,39 70 140 136 144 opaque
paint s cart 29,33,35,37,39 69 144 136 148 opaque
paint s cart 29,33,35,37,39 68 148 136 152 opaque
paint s cart 29,33,35,37,39 67 152 136 156 opaque
paint s cart 29,33,35,37,39 65 156 136 160 opaque
paint s cart 29,33,35,37,39 64 160 136 164 opaque
paint s cart 29,33,35,37,39 63 164 136 168 opaque
paint s cart 29,33,35,37,39 62 168 136 172 opaque
paint s cart 29,33,35,37,39 61 172 136 176 opaque
paint s cart 29,33,35,37,39 60 176 136 180 opaque
paint s cart 29,33,35,37,39 58 180 136 184 opaque
paint s cart 29,33,35,37,39 57 184 136 188 opaque
paint s cart 29,33,35,37,39 56 188 136 192 opaque
paint s cart 29,33,35,37,39 56 192 136 196 opaque
paint s cart 29,33,35,37,39 56 196 136 200 opaque
paint t cart 2D,2F,31 91 0 136 4 opaque
paint t cart 2D,2F,31 90 4 136 8 opaque
paint t cart 2D,2F,31 89 8 136 12 opaque
paint t cart 2D,2F,31 88 12 136 16 opaque
paint t cart 2D,2F,31 87 16 136 20 opaque
paint t cart 2D,2F,31 86 20 136 24 opaque
paint t cart 2D,2F,31 84 24 136 28 opaque
paint t cart 2D,2F,31 83 28 136 32 opaque
paint t cart 2D,2F,31 82 32 136 36 opaque
paint t cart 2D,2F,31 81 36 136 40 opaque
paint t cart 2D,2F,31 80 40 136 44 opaque
paint t cart 2D,2F,31 79 44 136 48 opaque
paint t cart 2D,2F,31 78 48 136 52 opaque
paint t cart 2D,2F,31 76 52 136 56 opaque
paint t cart 2D,2F,31 75 56 136 60 opaque
paint t cart 2D,2F,31 74 60 136 64 opaque
paint t cart 2D,2F,31 73 64 136 68 opaque
paint t cart 2D,2F,31 72 68 136 72 opaque
paint t cart 2D,2F,31 71 72 136 76 opaque
paint t cart 2D,2F,31 70 76 136 80 opaque
paint t cart 2D,2F,31 68 80 136 84 opaque
paint t cart 2D,2F,31 67 84 136 88 opaque
paint t cart 2D,2F,31 66 88 136 92 opaque
paint t cart 2D,2F,31 65 92 136 96 opaque
paint t cart 2D,2F,31 64 96 136 100 opaque
paint t cart 2D,2F,31 63 100 136 104 opaque
paint t cart 2D,2F,31 61 104 136 108 opaque
paint t cart 2D,2F,31 60 108 136 112 opaque
paint t cart 2D,2F,31 59 112 136 116 opaque
paint t cart 2D,2F,31 58 116 136 120 opaque
paint t cart 2D,2F,31 57 120 136 124 opaque
paint t cart 2D,2F,31 56 124 136 128 opaque
paint t cart 2D,2F,31 56 128 136 132 opaque
paint t cart 2D,2F,31 56 132 136 136 opaque
paint t cart 2D,2F,31 56 136 136 140 opaque
paint t cart 2D,2F,31 56 140 136 144 opaque
paint t cart 2D,2F,31 56 144 136 148 opaque
paint t cart 2D,2F,31 56 148 136 152 opaque
paint t cart 2D,2F,31 56 152 136 156 opaque
paint t cart 2D,2F,31 56 156 136 160 opaque
paint t cart 2D,2F,31 56 160 136 164 opaque
paint t cart 2D,2F,31 56 164 136 168 opaque
paint t cart 2D,2F,31 56 168 136 172 opaque
paint t cart 2D,2F,31 56 172 136 176 opaque
paint t cart 2D,2F,31 56 176 136 180 opaque
paint t cart 2D,2F,31 56 180 136 184 opaque
paint t cart 2D,2F,31 56 184 136 188 opaque
paint t cart 2D,2F,31 56 188 136 192 opaque
paint t cart 2D,2F,31 56 192 136 196 opaque
paint t cart 2D,2F,31 56 196 136 200 opaque
paint t cart 3D,3E,3F,40,41 133 4 136 8 opaque
paint t cart 3D,3E,3F,40,41 130 8 136 12 opaque
paint t cart 3D,3E,3F,40,41 127 12 136 16 opaque
paint t cart 3D,3E,3F,40,41 124 16 136 20 opaque
paint t cart 3D,3E,3F,40,41 120 20 136 24 opaque
paint t cart 3D,3E,3F,40,41 117 24 136 28 opaque
paint t cart 3D,3E,3F,40,41 114 28 136 32 opaque
paint t cart 3D,3E,3F,40,41 111 32 136 36 opaque
paint t cart 3D,3E,3F,40,41 107 36 136 40 opaque
paint t cart 3D,3E,3F,40,41 104 40 136 44 opaque
paint t cart 3D,3E,3F,40,41 101 44 136 48 opaque
paint t cart 3D,3E,3F,40,41 98 48 136 52 opaque
paint t cart 3D,3E,3F,40,41 95 52 136 56 opaque
paint t cart 3D,3E,3F,40,41 91 56 136 60 opaque
paint t cart 3D,3E,3F,40,41 88 60 136 64 opaque
paint t cart 3D,3E,3F,40,41 85 64 136 68 opaque
paint t cart 3D,3E,3F,40,41 82 68 136 72 opaque
paint t cart 3D,3E,3F,40,41 79 72 136 76 opaque
paint t cart 3D,3E,3F,40,41 75 76 136 80 opaque
paint t cart 3D,3E,3F,40,41 72 80 136 84 opaque
paint t cart 3D,3E,3F,40,41 69 84 136 88 opaque
paint t cart 3D,3E,3F,40 133 92 136 96 opaque
paint t cart 3D,3E,3F,40 130 96 136 100 opaque
paint t cart 3D,3E,3F,40 127 100 136 104 opaque
paint t cart 3D,3E,3F,40 124 104 136 108 opaque
paint t cart 3D,3E,3F,40 120 108 136 112 opaque
paint t cart 3D,3E,3F,40 117 112 136 116 opaque
paint t cart 3D,3E,3F,40 114 116 136 120 opaque
paint t cart 3D,3E,3F,40 111 120 136 124 opaque
paint t cart 3D,3E,3F,40 107 124 136 128 opaque
paint t cart 3D,3E,3F,40 104 128 136 132 opaque
paint t cart 3D,3E,3F,40 101 132 136 136 opaque
paint t cart 3D,3E,3F,40 98 136 136 140 opaque
paint t cart 3D,3E,3F,40 95 140 136 144 opaque
paint t cart 3D,3E,3F,40 91 144 136 148 opaque
paint t cart 3D,3E,3F,40 88 148 136 152 opaque
paint t cart 3D,3E,3F,40 85 152 136 156 opaque
paint t cart 3D,3E,3F,40 82 156 136 160 opaque
paint t cart 3D,3E,3F,40 79 160 136 164 opaque
paint t cart 3D,3E,3F,40 75 164 136 168 opaque
paint t cart 3D,3E,3F,40 72 168 136 172 opaque
paint t cart 3D,3E,3F,40 69 172 136 176 opaque
paint s cart 42 133 4 136 8 opaque
paint s cart 42 130 8 136 12 opaque
paint s cart 42 127 12 136 16 opaque
paint s cart 42 124 16 136 20 opaque
paint s cart 42 120 20 136 24 opaque
paint s cart 42 117 24 136 28 opaque
paint s cart 42 114 28 136 32 opaque
paint s cart 42 111 32 136 36 opaque
paint s cart 42 107 36 136 40 opaque
paint s cart 42 104 40 136 44 opaque
paint s cart 42 101 44 136 48 opaque
paint s cart 42 98 48 136 52 opaque
paint s cart 42 95 52 136 56 opaque
paint s cart 42 91 56 136 60 opaque
paint s cart 42 88 60 136 64 opaque
paint s cart 42 85 64 136 68 opaque
paint s cart 42 82 68 136 72 opaque
paint s cart 42 79 72 136 76 opaque
paint s cart 42 75 76 136 80 opaque
paint s cart 42 72 80 136 84 opaque
paint s cart 42 69 84 136 88 opaque
paint s cart 41,42 133 92 136 96 opaque
paint s cart 41,42 130 96 136 100 opaque
paint s cart 41,42 127 100 136 104 opaque
paint s cart 41,42 124 104 136 108 opaque
paint s cart 41,42 120 108 136 112 opaque
paint s cart 41,42 117 112 136 116 opaque
paint s cart 41,42 114 116 136 120 opaque
paint s cart 41,42 111 120 136 124 opaque
paint s cart 41,42 107 124 136 128 opaque
paint s cart 41,42 104 128 136 132 opaque
paint s cart 41,42 101 132 136 136 opaque
paint s cart 41,42 98 136 136 140 opaque
paint s cart 41,42 95 140 136 144 opaque
paint s cart 41,42 91 144 136 148 opaque
paint s cart 41,42 88 148 136 152 opaque
paint s cart 41,42 85 152 136 156 opaque
paint s cart 41,42 82 156 136 160 opaque
paint s cart 41,42 79 160 136 164 opaque
paint s cart 41,42 75 164 136 168 opaque
paint s cart 41,42 72 168 136 172 opaque
paint s cart 41,42 69 172 136 176 opaque
paint s cart 43,44,45,46,47,48 133 4 136 8 opaque
paint s cart 43,44,45,46,47,48 130 8 136 12 opaque
paint s cart 43,44,45,46,47,48 126 12 136 16 opaque
paint s cart 43,44,45,46,47,48 123 16 136 20 opaque
paint s cart 43,44,45,46,47,48 119 20 136 24 opaque
paint s cart 43,44,45,46,47,48 116 24 136 28 opaque
paint s cart 43,44,45,46,47,48 113 28 136 32 opaque
paint s cart 43,44,45,46,47,48 109 32 136 36 opaque
paint s cart 43,44,45,46,47,48 106 36 136 40 opaque
paint s cart 43,44,45,46,47,48 103 40 136 44 opaque
paint s cart 43,44,45,46,47,48 99 44 136 48 opaque
paint s cart 43,44,45,46,47,48 96 48 136 52 opaque
paint s cart 43,44,45,46,47,48 92 52 136 56 opaque
paint s cart 43,44,45,46,47,48 89 56 136 60 opaque
paint s cart 43,44,45,46,47,48 86 60 136 64 opaque
paint s cart 43,44,45,46,47,48 82 64 136 68 opaque
paint s cart 43,44,45,46,47,48 79 68 136 72 opaque
paint s cart 43,44,45,46,47,48 75 72 136 76 opaque
paint s cart 43,44,45,46,47,48 72 76 136 80 opaque
paint s cart 43,44,45,46,47,48 69 80 136 84 opaque
paint s cart 43,44,45,46,47,48 65 84 136 88 opaque
paint s cart 43,44,45,46,47,48 133 92 136 96 opaque
paint s cart 43,44,45,46,47,48 130 96 136 100 opaque
paint s cart 43,44,45,46,47,48 126 100 136 104 opaque
paint s cart 43,44,45,46,47,48 123 104 136 108 opaque
paint s cart 43,44,45,46,47,48 119 108 136 112 opaque
paint s cart 43,44,45,46,47,48 116 112 136 116 opaque
paint s cart 43,44,45,46,47,48 113 116 136 120 opaque
paint s cart 43,44,45,46,47,48 109 120 136 124 opaque
paint s cart 43,44,45,46,47,48 106 124 136 128 opaque
paint s cart 43,44,45,46,47,48 103 128 136 132 opaque
paint s cart 43,44,45,46,47,48 99 132 136 136 opaque
paint s cart 43,44,45,46,47,48 96 136 136 140 opaque
paint s cart 43,44,45,46,47,48 92 140 136 144 opaque
paint s cart 43,44,45,46,47,48 89 144 136 148 opaque
paint s cart 43,44,45,46,47,48 86 148 136 152 opaque
paint s cart 43,44,45,46,47,48 82 152 136 156 opaque
paint s cart 43,44,45,46,47,48 79 156 136 160 opaque
paint s cart 43,44,45,46,47,48 75 160 136 164 opaque
paint s cart 43,44,45,46,47,48 72 164 136 168 opaque
paint s cart 43,44,45,46,47,48 69 168 136 172 opaque
paint s cart 43,44,45,46,47,48 65 172 136 176 opaque
paint s cart 3C 135 12 136 16 opaque
paint s cart 3C 132 16 136 20 opaque
paint s cart 3C 128 20 136 24 opaque
paint s cart 3C 125 24 136 28 opaque
paint s cart 3C 121 28 136 32 opaque
paint s cart 3C 117 32 136 36 opaque
paint s cart 3C 114 36 136 40 opaque
paint s cart 3C 110 40 136 44 opaque
paint s cart 3C 107 44 136 48 opaque
paint s cart 3C 103 48 136 52 opaque
paint s cart 3C 99 52 136 56 opaque
paint s cart 3C 96 56 136 60 opaque
paint s cart 3C 92 60 136 64 opaque
paint s cart 3C 89 64 136 68 opaque
paint s cart 3C 85 68 136 72 opaque
paint s cart 3C 81 72 136 76 opaque
paint s cart 3C 78 76 136 80 opaque
paint s cart 3C 74 80 136 84 opaque
paint s cart 3C 70 84 136 88 opaque
paint s cart 3C 135 100 136 104 opaque
paint s cart 3C 132 104 136 108 opaque
paint s cart 3C 128 108 136 112 opaque
paint s cart 3C 125 112 136 116 opaque
paint s cart 3C 121 116 136 120 opaque
paint s cart 3C 117 120 136 124 opaque
paint s cart 3C 114 124 136 128 opaque
paint s cart 3C 110 128 136 132 opaque
paint s cart 3C 107 132 136 136 opaque
paint s cart 3C 103 136 136 140 opaque
paint s cart 3C 99 140 136 144 opaque
paint s cart 3C 96 144 136 148 opaque
paint s cart 3C 92 148 136 152 opaque
paint s cart 3C 89 152 136 156 opaque
paint s cart 3C 85 156 136 160 opaque
paint s cart 3C 81 160 136 164 opaque
paint s cart 3C 78 164 136 168 opaque
paint s cart 3C 74 168 136 172 opaque
paint s cart 3C 70 172 136 176 opaque
# --- End walls and flat walls, from the texture of the rooms that draw them (floor: the last rows) ---
paint 3 cart 20 160 0 256 94 opaque
paint t cart 20 253 0 256 94 opaque
paint e cart 20 160 94 256 184 opaque
paint t cart 20 253 94 256 184 opaque
paint k cart 20 160 184 256 240 opaque
paint t cart 20 253 184 256 240 opaque
paint c cart 21 0 200 112 256 opaque
paint s cart 21 104 200 112 256 opaque
paint u cart 21 160 0 256 48 opaque
paint s cart 21 253 0 256 48 opaque
paint r cart 21 160 48 256 96 opaque
paint s cart 21 253 48 256 96 opaque
paint c cart 21 160 96 256 144 opaque
paint s cart 21 253 96 256 144 opaque
paint p cart 21 160 144 256 192 opaque
paint s cart 21 253 144 256 192 opaque
paint d cart 21 160 192 256 240 opaque
paint s cart 21 253 192 256 240 opaque
paint p cart 22 0 200 112 256 opaque
paint s cart 22 104 200 112 256 opaque
paint 2 cart 22 160 0 256 48 opaque
paint s cart 22 253 0 256 48 opaque
paint u cart 22 160 48 256 75 opaque
paint s cart 22 253 48 256 75 opaque
paint u cart 22 160 75 256 99 opaque
paint s cart 22 253 75 256 99 opaque
paint e cart 22 160 147 256 171 opaque
paint t cart 22 253 147 256 171 opaque
paint 3 cart 22 160 171 256 195 opaque
paint t cart 22 253 171 256 195 opaque
paint 3 cart 22 160 195 256 219 opaque
paint t cart 22 253 195 256 219 opaque
paint k cart 22 160 219 256 243 opaque
paint t cart 22 253 219 256 243 opaque
paint d cart 23 0 200 112 256 opaque
paint s cart 23 104 200 112 256 opaque
paint k cart 23 160 0 256 24 opaque
paint t cart 23 253 0 256 24 opaque
paint r cart 23 160 24 256 48 opaque
paint s cart 23 253 24 256 48 opaque
paint r cart 23 160 48 256 72 opaque
paint s cart 23 253 48 256 72 opaque
paint c cart 23 160 72 256 96 opaque
paint s cart 23 253 72 256 96 opaque
paint c cart 23 160 96 256 120 opaque
paint s cart 23 253 96 256 120 opaque
paint p cart 23 160 120 256 144 opaque
paint s cart 23 253 120 256 144 opaque
paint d cart 23 160 144 256 168 opaque
paint s cart 23 253 144 256 168 opaque
paint d cart 23 160 168 256 192 opaque
paint s cart 23 253 168 256 192 opaque
paint 2 cart 23 160 216 256 240 opaque
paint s cart 23 253 216 256 240 opaque
paint 2 cart 24 0 200 112 256 opaque
paint s cart 24 104 200 112 256 opaque
paint r cart 25 0 200 112 255 opaque
paint s cart 25 104 200 112 255 opaque
paint 3 cart 26 160 0 251 82 opaque
paint t cart 26 247 0 251 82 opaque
paint e cart 26 160 82 251 150 opaque
paint t cart 26 247 82 251 150 opaque
paint k cart 26 160 198 251 242 opaque
paint t cart 26 247 198 251 242 opaque
paint r cart 27 160 0 251 40 opaque
paint s cart 27 247 0 251 40 opaque
paint e cart 27 160 40 251 64 opaque
paint t cart 27 247 40 251 64 opaque
paint 3 cart 27 160 64 251 88 opaque
paint t cart 27 247 64 251 88 opaque
paint k cart 27 160 88 251 112 opaque
paint t cart 27 247 88 251 112 opaque
paint r cart 27 160 112 251 136 opaque
paint s cart 27 247 112 251 136 opaque
paint 3 cart 28 136 48 256 72 opaque
paint t cart 28 241 48 256 72 opaque
paint k cart 28 136 72 256 96 opaque
paint t cart 28 241 72 256 96 opaque
paint r cart 28 136 96 256 120 opaque
paint s cart 28 241 96 256 120 opaque
paint c cart 28 136 120 256 144 opaque
paint s cart 28 241 120 256 144 opaque
paint d cart 28 136 168 256 192 opaque
paint s cart 28 241 168 256 192 opaque
paint e cart 29 136 116 248 222 opaque
paint 3 cart 2D 136 0 248 102 opaque
paint t cart 2D 240 0 248 102 opaque
paint k cart 2D 136 102 248 166 opaque
paint t cart 2D 240 102 248 166 opaque
paint u cart 3A 137 109 241 133 opaque
paint s cart 3A 231 109 241 133 opaque
paint 3 cart 3A 137 157 241 181 opaque
paint t cart 3A 231 157 241 181 opaque
paint k cart 3A 137 181 241 205 opaque
paint t cart 3A 231 181 241 205 opaque
paint r cart 3A 137 205 241 229 opaque
paint s cart 3A 231 205 241 229 opaque
paint c cart 3A 137 229 241 253 opaque
paint s cart 3A 231 229 241 253 opaque
# The panel door at middle distance (not an end wall): steel, as it is close up and far away
paint 1 cart 47 0 176 88 233 opaque
paint s cart 47 81 176 88 233 opaque
paint u cart 47 0 233 88 255 opaque
paint s cart 47 81 233 88 255 opaque
paint 3 cart 47 136 56 224 98 opaque
paint t cart 47 217 56 224 98 opaque
paint u cart 47 136 98 224 138 opaque
paint s cart 47 217 98 224 138 opaque
paint c cart 47 136 138 224 178 opaque
paint s cart 47 217 138 224 178 opaque
paint p cart 47 136 178 224 218 opaque
paint s cart 47 217 178 224 218 opaque
paint e cart 47 136 218 224 256 opaque
paint t cart 47 217 218 224 256 opaque
paint d cart 48 136 122 224 162 opaque
paint s cart 48 217 122 224 162 opaque
paint 2 cart 48 136 162 224 202 opaque
paint s cart 48 217 162 224 202 opaque
paint e cart 49 168 48 256 72 opaque
paint t cart 49 246 48 256 72 opaque
paint e cart 49 168 72 256 96 opaque
paint t cart 49 246 72 256 96 opaque
paint e cart 49 168 96 256 120 opaque
paint t cart 49 246 96 256 120 opaque
paint 3 cart 49 168 120 256 144 opaque
paint t cart 49 246 120 256 144 opaque
paint 3 cart 49 168 144 256 168 opaque
paint t cart 49 246 144 256 168 opaque
paint 3 cart 49 168 168 256 192 opaque
paint t cart 49 246 168 256 192 opaque
paint k cart 49 168 192 256 216 opaque
paint t cart 49 246 192 256 216 opaque
paint k cart 49 168 216 256 240 opaque
paint t cart 49 246 216 256 240 opaque
paint e cart 4C 142 111 254 135 opaque
paint t cart 4C 247 111 254 135 opaque
paint 3 cart 4C 142 135 254 159 opaque
paint t cart 4C 247 135 254 159 opaque
paint k cart 4C 142 159 254 183 opaque
paint t cart 4C 247 159 254 183 opaque
paint r cart 4C 142 183 254 207 opaque
paint s cart 4C 247 183 254 207 opaque
paint c cart 4C 142 207 254 231 opaque
paint s cart 4C 247 207 254 231 opaque
paint d cart 4C 142 231 254 255 opaque
paint s cart 4C 247 231 254 255 opaque
paint 2 cart 4F 73 0 185 24 opaque
paint s cart 4F 172 0 185 24 opaque
paint p cart 4F 73 47 177 71 opaque
paint s cart 4F 164 47 177 71 opaque
paint d cart 4F 73 71 177 95 opaque
paint s cart 4F 164 71 177 95 opaque
paint k cart 4F 73 119 161 143 opaque
paint t cart 4F 143 119 161 143 opaque
paint k cart 4F 73 143 161 167 opaque
paint t cart 4F 143 143 161 167 opaque
paint r cart 4F 73 167 161 191 opaque
paint s cart 4F 143 167 161 191 opaque
paint r cart 4F 73 191 161 215 opaque
paint s cart 4F 143 191 161 215 opaque
paint r cart 4F 73 215 161 239 opaque
paint s cart 4F 143 215 161 239 opaque
paint r cart 50 0 0 88 24 opaque
paint s cart 50 72 0 88 24 opaque
paint c cart 50 0 24 88 48 opaque
paint s cart 50 72 24 88 48 opaque
paint c cart 50 0 48 88 72 opaque
paint s cart 50 72 48 88 72 opaque
paint p cart 50 0 72 88 96 opaque
paint s cart 50 72 72 88 96 opaque
paint p cart 50 0 96 88 120 opaque
paint s cart 50 72 96 88 120 opaque
paint p cart 50 0 120 88 144 opaque
paint s cart 50 72 120 88 144 opaque
paint d cart 50 0 144 88 168 opaque
paint s cart 50 72 144 88 168 opaque
paint d cart 50 0 168 88 192 opaque
paint s cart 50 72 168 88 192 opaque
paint d cart 50 0 192 88 216 opaque
paint s cart 50 72 192 88 216 opaque
paint 2 cart 50 0 216 88 240 opaque
paint s cart 50 72 216 88 240 opaque
paint 2 cart 50 88 0 176 24 opaque
paint s cart 50 160 0 176 24 opaque
paint 2 cart 50 88 24 176 48 opaque
paint s cart 50 160 24 176 48 opaque
# Slices no run drew, by their place between those that were
paint 2 cart 28 136 192 256 216 opaque
paint p cart 28 136 144 256 168 opaque
paint u cart 23 160 192 256 216 opaque
paint u cart 7E,7F 160 48 256 72 opaque
paint 2 cart 7E,7F 160 0 256 48 opaque
paint p cart 7F 0 200 112 256 opaque
paint p cart 7E 0 200 112 256 opaque
paint u cart 3A 0 162 136 250 opaque
paint c cart 49 81 54 168 78 opaque
paint p cart 3F 0 228 112 256 opaque
paint s cart 3F 104 228 112 256 opaque
paint p cart 30 136 92 233 116 opaque
paint s cart 30 224 92 233 116 opaque
# X doors of the tech levels
paint 3 cart 2E 136 0 240 108 opaque
paint 3 cart 33 136 0 226 96 opaque
paint 3 cart 3C 136 89 214 177 opaque

# --- Title, menus, cutscenes ---
paint A cart 20,21,22,23,51,52,53,54,55,56,57,7E,7F 0 0 160 200 opaque
paint 7 cart 24 0 0 160 200 opaque
paint 8 cart 24 0 0 40 200 opaque
paint I cart 25,26,27 0 0 160 200 opaque
paint 6 cart 50 96 56 256 256 opaque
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
paint 8 cart 66,67 218 0 256 190
paint 6 cart 2A 136 0 216 190 opaque

# --- Props ---
paint y cart 24 160 0 254 47
paint y cart 28 136 216 256 245
paint y cart 33 136 190 227 246
paint y cart 38 136 162 241 242
paint y cart 3A 137 67 241 109
paint y cart 3B 122 135 240 173
paint y cart 3E 136 232 208 256
paint y cart 3F 0 210 132 228
paint y cart 4F 0 0 73 46
paint y cart 2A 214 0 256 46
paint y cart 2A 214 48 256 92
paint y cart 2C 136 0 240 110
paint y cart 30 136 0 228 92
paint y cart 32 220 138 254 168
paint y cart 35 136 130 200 226
paint y cart 35 200 60 256 108
paint y cart 39 136 0 200 173
paint y cart 39 202 163 254 212
paint y cart 3D 213 106 254 146
paint y cart 40 136 0 218 84
paint y cart 42 0 178 78 246
paint y cart 42 203 0 256 56
paint y cart 45 220 58 254 92
paint y cart 4B 69 112 131 176
paint y cart 4B 128 202 195 256
paint y cart 4D 212 172 236 226
paint j cart 26 0 200 128 240
paint j cart 25 160 56 251 143
paint j cart 2D 136 214 240 256
paint j cart 38 136 0 240 66
paint j cart 40 136 208 214 256
paint j cart 27 160 136 250 250
paint j cart 2B 136 0 238 132
paint j cart 36 136 105 210 200
paint j cart 2A 214 185 252 224
paint j cart 31 220 0 256 38
paint j cart 32 220 105 254 138
paint j cart 3F 210 0 256 50
paint j cart 32 220 58 254 102
paint j cart 47 224 38 248 72
paint j cart 4E 0 225 24 252
paint j cart 4D 212 128 236 172
paint j cart 3D 136 0 213 256
paint j cart 3E 136 0 213 178
paint j cart 41 136 175 215 253
paint j cart 4D 237 115 256 150
paint z cart 31 136 0 220 208
paint z cart 32 136 0 220 102
paint z cart 3F 136 0 210 90
paint z cart 4B 69 35 130 112
paint z cart 4A 0 145 64 212
paint z cart 3F 210 115 236 236
paint z cart 3E 237 0 256 92
paint z cart 3E 237 200 256 256
paint z cart 2B 241 0 256 68
paint z cart 2B 241 112 256 154
paint z cart 37 241 0 256 40
paint o cart 36 136 0 210 87 opaque
paint o cart 42 136 0 203 90 opaque
paint o cart 44 75 176 136 250 opaque
paint N cart 31 220 126 254 246 opaque
paint N cart 36 211 0 251 147 opaque
paint N cart 43 203 140 254 169 opaque
paint N cart 42 203 178 256 205 opaque
paint N cart 46 136 118 204 162 opaque
paint N cart 46 205 32 231 122 opaque
paint N cart 4B 196 58 256 158 opaque
paint N cart 4F 0 92 62 130 opaque
# Glass doors: close, middle distance and far
paint Q cart 3A 137 0 241 67 opaque
paint Q cart 24 160 47 254 105 opaque
# (far away the glass is drawn in the dark tones, which the shopfront ramp keeps for its wooden frames)
paint g cart 40 137 158 218 207 opaque
paint X cart 21 112 247 134 256
paint X cart 21 134 247 151 254
paint X cart 21 229 240 254 250
paint X cart 28 62 244 93 256
paint X cart 24 112 200 160 227
paint X cart 3F 136 218 208 256
paint X cart 4A 65 224 122 254
paint X cart 24 112 227 158 254
paint X cart 3F 210 89 256 116
paint X cart 24 112 200 160 256
paint X cart 24 160 105 254 160
paint X cart 36 136 200 211 246
paint X cart 26 160 150 254 198
# Bar counters, doors, chairs, stools and tables
paint y cart 22 112 200 160 222
paint y cart 23 112 200 160 237
paint y cart 3B 84 180 122 205
paint y cart 3B 84 213 122 244
paint y cart 4B 195 210 255 253
paint y cart 4E 196 0 256 54
paint y cart 24 160 24 255 47
paint y cart 28 136 216 252 246
paint y cart 3B 122 135 254 173
paint y cart 3E 136 232 211 250
paint y cart 3F 0 201 135 228
paint y cart 2A 214 47 256 67
paint y cart 35 200 56 256 108
paint y cart 45 222 215 254 229
paint y cart 4C 0 179 69 241
paint y cart 2A 214 87 255 112
paint y cart 42 203 234 235 254
paint y cart 46 207 0 256 31
paint y cart 4E 67 198 124 235
paint y cart 2F 208 179 254 232
paint y cart 3C 136 0 214 89
paint y cart 43 136 169 201 244
paint y cart 4E 67 0 124 65
# Cinema seats
paint j cart 3E 136 90 213 180
# Glasses
paint Q cart 22 145 242 160 255
paint Q cart 26 113 246 123 255
paint Q cart 28 93 244 106 256
paint Q cart 2D 0 240 18 256
# ONE WAY signs
paint z cart 2B 241 112 256 153
paint z cart 37 245 0 256 33
paint z cart 3E 237 202 256 255
# Cinema poster (sprite)
paint o cart 36 136 0 211 106
paint o cart 42 136 0 203 70
paint o cart 44 75 176 136 238
# Neon signs
paint N cart 42 203 154 256 178 opaque
paint N cart 43 80 226 134 256 opaque

# --- First-person weapons and large sprites (58-7D): Duke's hands and guns by default ---
paint W cart 58,59,5A,5B,5C,5D,5E,5F,60,61,62,63,64,65,66,67,68,69,6A,6B,6C,6D,6E,6F,70,71,72,73,74,75,76,77,78,79,7A,7B,7C,7D 0 0 256 256
# Title Duke (5C): hair, head, tank top, jeans; and his arms with the guns (6C), drawn over him
paint E cart 5C,5D 118 92 136 160
paint H cart 5C,5D 118 92 123 160
paint D cart 5C,5D 136 92 168 160
paint J cart 5C,5D 168 92 251 160
paint E cart 6C,6D 0 148 59 245
paint F cart 6C,6D 122 0 198 100
paint F cart 66,67 0 0 105 105
paint F cart 6E,6F 178 0 256 82
paint Q cart 58,59 0 0 130 186
paint F cart 24 224 249 234 256
paint F cart 26 101 246 113 255
paint F cart 27 119 244 136 256
paint F cart 4D 137 236 162 254
paint F cart 5E,5F 107 132 136 158
paint 9 cart 76 0 72 72 176 opaque
paint 8 cart 66,67 218 0 256 190

# Pig cops
paint P cart 34 136 120 208 187
paint P cart 34 136 187 208 251
paint P cart 35 200 0 256 56
paint P cart 3F 136 92 210 151
paint P cart 41 80 176 135 233
paint P cart 42 80 176 135 228
paint P cart 42 136 166 203 234
paint P cart 42 203 111 256 154
paint P cart 43 80 176 135 226
paint P cart 43 201 49 255 96
paint P cart 44 0 176 75 251
paint P cart 44 136 146 206 215
paint P cart 45 69 176 136 242
paint P cart 49 81 78 154 142
paint P cart 49 81 142 154 200
paint P cart 4A 65 135 123 182
paint P cart 4A 123 133 191 198
paint P cart 4A 191 114 255 167
paint P cart 4B 0 196 69 254
paint P cart 4B 69 177 129 236
paint P cart 4C 0 0 70 64
paint P cart 4C 70 122 142 179
paint P cart 4D 0 0 68 64
paint P cart 4D 0 126 68 186
paint P cart 4D 68 115 137 169
paint P cart 4D 137 126 212 172
paint P cart 4E 0 112 67 166
paint P cart 4E 67 65 124 112
paint P cart 4E 124 141 192 185
paint P cart 4E 196 54 255 109
paint P cart 4E 196 109 255 162
paint P cart 5A,5B 132 163 249 235
paint P cart 5C,5D 0 0 118 116
paint P cart 5C,5D 0 116 116 223
paint P cart 5C,5D 118 160 233 252
paint P cart 5E,5F 140 82 255 174
paint P cart 60,61 0 0 110 109
paint P cart 62,63 0 194 94 252
paint P cart 64,65 0 179 109 251
paint P cart 64,65 113 127 202 208
paint P cart 66,67 0 105 107 206
paint P cart 66,67 107 100 217 192
paint P cart 6A,6B 0 0 110 88
paint P cart 6E,6F 0 178 82 245
paint P cart 6E,6F 83 0 178 93
paint P cart 6E,6F 83 157 175 230
paint P cart 70,71 172 0 256 83
paint P cart 72,73 0 175 86 241
paint P cart 72,73 142 87 229 174
paint P cart 74,75 144 83 235 163
paint P cart 76,77 104 154 191 239
paint P cart 78,79 0 83 90 166
paint P cart 78,79 90 83 175 163
paint P cart 78,79 90 163 175 243
paint P cart 7A,7B 0 148 87 224
paint P cart 7A,7B 141 77 232 151
paint P cart 7C,7D 51 73 136 144
paint P cart 7C,7D 51 144 136 213
paint P cart 7C,7D 136 0 223 70
# Assault troopers
paint T cart 35 200 108 256 157
paint T cart 35 200 157 256 205
paint T cart 35 200 205 256 244
paint T cart 39 136 174 202 223
paint T cart 3E 136 180 213 232
paint T cart 43 201 96 255 140
paint T cart 44 206 41 256 80
paint T cart 44 206 80 256 118
paint T cart 46 136 71 207 119
paint T cart 49 0 193 76 245
paint T cart 49 81 200 154 251
paint T cart 4A 0 71 65 118
paint T cart 4A 65 182 123 224
paint T cart 4A 123 67 191 133
paint T cart 4A 123 198 191 247
paint T cart 4A 191 167 255 215
paint T cart 4C 70 0 142 62
paint T cart 4C 70 62 142 122
paint T cart 4C 70 179 142 235
paint T cart 4D 68 0 137 61
paint T cart 4D 68 61 137 115
paint T cart 4D 137 0 213 52
paint T cart 4E 67 112 124 157
paint T cart 4E 67 157 124 198
paint T cart 4E 124 0 196 50
paint T cart 4E 124 214 184 256
paint T cart 4E 196 162 248 217
paint T cart 58,59 0 186 96 251
paint T cart 58,59 130 119 251 202
paint T cart 5A,5B 132 0 253 81
paint T cart 5A,5B 132 81 253 163
paint T cart 5E,5F 140 0 256 82
paint T cart 5E,5F 140 174 254 253
paint T cart 62,63 0 105 112 194
paint T cart 64,65 0 103 113 179
paint T cart 66,67 107 192 204 256
paint T cart 68,69 136 196 224 256
paint T cart 6A,6B 110 166 206 232
paint T cart 6E,6F 83 93 176 157
paint T cart 70,71 0 194 84 256
paint T cart 70,71 172 83 256 144
paint T cart 70,71 172 144 253 203
paint T cart 72,73 0 98 86 175
paint T cart 74,75 144 163 235 242
paint T cart 76,77 0 176 71 237
paint T cart 76,77 104 86 192 154
paint T cart 78,79 0 166 90 245
paint T cart 78,79 90 0 175 83
paint T cart 78,79 175 0 256 60
paint T cart 7A,7B 0 0 89 79
paint T cart 7A,7B 0 79 89 148
paint T cart 7A,7B 141 0 232 77
paint T cart 7A,7B 141 151 231 215
paint T cart 7C,7D 136 70 207 133
# Enforcers
paint B cart 20 112 200 160 253
paint B cart 21 112 200 160 247
paint B cart 39 202 56 256 109
paint B cart 39 202 109 256 162
paint B cart 3D 213 0 256 63
paint B cart 42 136 90 203 166
paint B cart 42 203 56 256 111
paint B cart 43 0 176 80 251
paint B cart 43 136 0 201 88
paint B cart 43 136 88 201 169
paint B cart 43 201 170 253 232
paint B cart 44 136 0 206 75
paint B cart 44 206 186 255 253
paint B cart 45 0 176 69 251
paint B cart 46 136 163 206 229
paint B cart 48 73 176 136 241
paint B cart 4A 65 0 123 79
paint B cart 4A 123 0 191 67
paint B cart 4B 0 0 69 66
paint B cart 4B 0 66 69 132
paint B cart 4B 0 132 69 196
paint B cart 4B 195 0 256 61
paint B cart 4C 0 64 70 126
paint B cart 4D 0 64 68 126
paint B cart 4E 0 0 67 57
paint B cart 4E 0 57 67 112
paint B cart 4E 0 166 63 224
paint B cart 58,59 130 0 253 119
paint B cart 60,61 0 109 110 218
paint B cart 60,61 110 0 219 109
paint B cart 62,63 0 0 112 105
paint B cart 62,63 112 0 222 106
paint B cart 62,63 112 106 222 208
paint B cart 64,65 0 0 113 103
paint B cart 64,65 113 0 202 127
paint B cart 66,67 107 0 218 100
paint B cart 68,69 0 147 73 248
paint B cart 6A,6B 110 0 211 95
paint B cart 6E,6F 0 0 83 108
paint B cart 6E,6F 0 108 83 178
paint B cart 70,71 0 0 84 104
paint B cart 70,71 84 0 172 96
paint B cart 70,71 84 96 172 191
paint B cart 72,73 0 0 86 98
paint B cart 72,73 142 0 229 87
paint B cart 72,73 142 174 229 253
paint B cart 74,75 0 0 88 86
paint B cart 74,75 0 86 88 171
paint B cart 74,75 0 171 88 255
paint B cart 76,77 104 0 192 86
paint B cart 78,79 0 0 90 83
paint B cart 78,79 175 134 254 218
paint B cart 7C,7D 51 0 136 73
# Octabrains
paint O cart 39 202 0 256 56
paint O cart 3B 0 197 84 255
paint O cart 3C 136 177 214 254
paint O cart 41 0 176 80 253
paint O cart 41 136 84 214 140
paint O cart 45 136 89 220 147
paint O cart 49 0 0 81 59
paint O cart 49 0 59 81 116
paint O cart 4A 0 0 65 71
paint O cart 4A 0 211 64 256
paint O cart 4A 191 0 255 61
paint O cart 4B 129 36 193 83
paint O cart 4B 129 83 192 145
paint O cart 4D 0 186 68 245
paint O cart 5A,5B 0 0 132 125
paint O cart 5A,5B 0 125 127 216
paint O cart 5C,5D 118 0 251 92
paint O cart 5E,5F 0 0 140 95
paint O cart 5E,5F 0 95 107 210
paint O cart 60,61 110 109 219 204
paint O cart 68,69 136 0 238 98
paint O cart 68,69 136 98 237 196
paint O cart 6A,6B 0 88 107 163
paint O cart 6A,6B 0 163 105 238
paint O cart 6A,6B 110 95 209 166
paint O cart 70,71 0 104 84 194
paint O cart 76,77 0 0 104 72
# Corpses and gibs
paint G cart 30 235 202 255 247
paint G cart 32 220 0 254 60
paint G cart 32 220 167 253 245
paint G cart 33 226 175 254 247
paint G cart 36 211 148 254 224
paint G cart 40 218 97 251 166
paint G cart 41 215 87 243 142
paint G cart 41 215 171 242 227
paint G cart 46 233 111 256 170
paint G cart 4D 213 65 237 128
paint G cart 58,59 96 186 130 255
paint G cart 60,61 219 0 256 93
paint G cart 68,69 73 166 117 254
paint G cart 6A,6B 211 0 253 99
paint G cart 6A,6B 211 154 251 240
paint G cart 6E,6F 178 82 248 205
paint G cart 74,75 88 135 144 232
paint G cart 7A,7B 89 135 141 244
paint G cart 7C,7D 0 0 51 125
paint G cart 7C,7D 0 125 47 242
paint O cart 3B 0 180 86 256
paint P cart 70,71 83 190 172 247
paint B cart 78,79 173 60 256 144
paint W cart 6C,6D 190 0 256 86
# Flying gibs
paint G cart 60,61 210 90 256 204
paint G cart 5E,5F 107 90 136 226
paint G cart 40 218 97 251 166
paint F cart 5E,5F 107 132 136 158
# Armour vests
paint V cart 31 220 90 255 127
paint V cart 40 104 234 124 256
paint V cart 41 215 142 243 171
paint V cart 42 235 234 251 252
# Medkits
paint M cart 30 235 82 256 112
paint M cart 46 207 218 233 254
paint M cart 4D 237 177 255 202
# Shotgun pickup
paint W cart 2B 241 202 255 253
paint W cart 3D 213 145 242 246
paint W cart 46 233 31 256 111
paint W cart 4D 237 52 255 116
# Muzzle flames and shotgun shells
paint F cart 24 224 249 234 256
paint F cart 26 101 246 113 255
paint F cart 27 119 244 136 256
paint F cart 4D 137 236 162 254
