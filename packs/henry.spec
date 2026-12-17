# Henry colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Henry.tgc> --kernel <external BIOS> \
#       packs/henry.spec -o packs/henry.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Palette: the box art could not be checked (no image or description found online),
# so this is a bright toy-box palette in the spirit of Tiger's packaging: sky-blue
# menu backdrop with the HENRY word pattern, red-and-yellow logo with blue sound
# waves, a purple game board with golden push-button tiles, a red side panel, teal
# menu buttons, a teal-and-gold Henry toy in the intro and options art, and
# each picture icon in its natural colour (red fruit, green leaves, gold bells...).
#
# Art layout: 02/03 logo, option bars and picture icons (two planes), 04/05 more
# icons, the Henry toy (options), tiles, side-panel buttons and menu buttons,
# 06/07 menu backdrop and side panel, 08/09 backdrop pattern, 0A game board,
# 0B-15 title zoom (dissolve clouds, logos, sound-wave rings), 16-1B toy zoom
# frames, 1B also the PLAYER ONE/TWO dialogs, 1C/1D copyright title and
# YOU WIN / YOU LOSE art.
cart 75D3C8D8 100000
name Henry

ramp 1 backdrop 20,40,110 50,90,190 70,120,215 130,180,245 185,220,255
ramp 2 board 30,10,60 90,40,150 115,60,180 175,130,225 235,215,250
ramp 3 tile 70,35,0 175,95,10 215,135,20 250,200,60 255,240,150
ramp 4 panel 60,0,15 165,25,35 205,45,45 250,150,110 255,230,200
ramp 5 button 0,35,60 0,105,130 20,145,160 120,215,210 230,255,250
ramp 6 dialog 15,15,55 60,60,125 90,90,160 200,205,235 255,245,205
ramp a paper 25,20,60 90,80,120 120,110,150 210,200,180 255,245,205
ramp 7 toy 5,30,45 20,90,105 35,130,135 240,200,60 255,245,205
ramp 8 logo 25,20,80 170,25,30 215,50,40 255,170,40 255,230,80
ramp 9 waves 10,30,100 40,90,210 60,120,235 140,190,255 220,240,255
# Picture icons (pen 4 matches the tile face, for opaque icon blits)
ramp i icon 15,15,60 70,60,150 90,80,180 170,160,230 255,240,150
ramp r red 60,0,0 190,20,30 220,40,40 255,140,120 255,240,150
ramp g green 0,45,10 30,140,40 50,170,50 150,230,110 255,240,150
ramp y gold 90,50,0 220,150,0 240,180,20 255,235,90 255,240,150
ramp b blue 0,20,70 30,80,200 50,110,230 140,190,255 255,240,150
ramp n brown 50,25,5 140,80,30 170,105,45 225,170,110 255,240,150
ramp k grey 15,15,25 90,90,110 120,120,140 200,200,215 255,240,150
ramp p purple 40,0,60 130,40,170 160,70,200 220,160,250 255,240,150
ramp o orange 70,25,0 220,100,10 245,130,30 255,200,120 255,240,150
ramp s skin 60,25,10 200,120,80 225,150,110 250,205,170 255,240,150

# --- Screen clear (kernel artwork) behind the intro and title zoom ---
fill a kernel 010000 160 200

# --- Menu backdrop, HENRY word pattern, options gradient bands ---
paint 1 cart 06,07 0 0 160 200 opaque
paint 1 cart 08,09 0 0 160 200 opaque
paint 1 cart 0B 0 0 160 200 opaque

# --- Logos and sound-wave rings ---
paint 8 cart 02,03 0 0 63 159 solid
paint a cart 0B 160 0 223 159 opaque
paint 8 cart 0B 160 0 223 159 solid
paint a cart 0B 219 159 253 246 opaque
paint 8 cart 0B 219 159 253 246 solid
paint 9 cart 0B 160 159 219 236
paint 9 cart 0B 0 200 40 256
paint 9 cart 0B 223 0 246 112
paint 7 cart 0C,0D,0E,0F,10,11,12,13,14,15 0 0 160 200 opaque
paint 9 cart 0C 160 0 235 99
paint a cart 0C 160 99 238 233 opaque
paint 8 cart 0C 160 99 238 233 solid
paint a cart 0D 160 0 222 158 opaque
paint 8 cart 0D 160 0 222 158 solid
paint 9 cart 0D 160 158 207 219
paint a cart 0E,0F,10 160 0 222 158 opaque
paint 8 cart 0E,0F,10 160 0 222 158 solid
paint a cart 11 160 0 204 111 opaque
paint 8 cart 11 160 0 204 111 solid

# --- Henry toy zoom frames ---
paint 7 cart 16,17,18,19,1A 0 0 256 153 opaque
paint 7 cart 1B 0 0 121 153 opaque
paint 6 cart 1B 121 0 171 86 opaque
paint 4 cart 1B 121 86 128 117 opaque
paint 6 cart 1B 171 0 221 86 opaque
paint 5 cart 1B 221 0 256 256 opaque

# --- Copyright title, YOU WIN / YOU LOSE ---
paint 6 cart 1C,1D 0 0 160 200 opaque
paint 8 cart 1C,1D 5 10 65 170 solid
paint 5 cart 1C,1D 0 200 12 256 opaque
paint 8 cart 1C,1D 160 0 256 256 solid
paint 7 cart 1C,1D 160 0 256 60 solid

# --- Game board ---
paint 2 cart 0A 0 0 160 155 opaque
paint 4 cart 0A 0 155 160 200 opaque
paint 4 cart 06 0 200 160 240 opaque
paint 5 cart 06 160 0 256 200 opaque
paint 5 cart 06 205 81 220 162 opaque

# --- Bank 04/05: toy, buttons, tiles ---
paint i cart 04,05 0 0 42 256 opaque
paint i cart 04,05 42 0 64 120 opaque
paint 7 cart 04,05 64 0 192 171 solid
paint 5 cart 04,05 42 119 60 191 opaque
paint 4 cart 04,05 42 191 60 224 opaque
paint 4 cart 04,05 57 119 66 171 opaque
paint 4 cart 04,05 60 171 192 224 opaque
paint 3 cart 04,05 42 224 192 256 opaque
paint 5 cart 04,05 192 0 256 256 opaque

# --- Bank 02/03: option bars, icons ---
paint i cart 02,03 0 159 256 256 opaque
paint i cart 02,03 233 0 256 159 opaque
paint 5 cart 02,03 75 0 235 192 solid

# --- Kernel font (pause and exit dialogs) ---
paint 6 kernel 06 0 0 256 256 opaque

# --- Picture icons, one natural colour each ---
paint r cart 02,03 203 223 224 244 opaque
paint n cart 02,03 95 223 116 244 opaque
paint y cart 02,03 203 181 224 202 opaque
paint b cart 02,03 116 202 137 223 opaque
paint b cart 02,03 74 202 95 223 opaque
paint k cart 02,03 74 223 95 244 opaque
paint r cart 02,03 53 221 74 242 opaque
paint y cart 02,03 77 181 98 202 opaque
paint r cart 02,03 140 199 161 220 opaque
paint r cart 02,03 161 198 182 219 opaque
paint k cart 02,03 182 202 203 223 opaque
paint n cart 02,03 119 181 140 202 opaque
paint b cart 02,03 224 185 245 206 opaque
paint y cart 02,03 182 181 203 202 opaque
paint p cart 02,03 225 60 245 81 opaque
paint k cart 02,03 225 19 245 40 opaque
paint y cart 02,03 225 101 245 122 opaque
paint o cart 02,03 225 143 245 164 opaque
paint p cart 02,03 224 206 245 226 opaque
paint g cart 02,03 98 181 119 201 opaque
paint r cart 02,03 225 122 245 143 opaque
paint n cart 02,03 95 202 116 222 opaque
paint n cart 02,03 116 223 137 242 opaque
paint k cart 02,03 161 219 182 238 opaque
paint b cart 02,03 56 181 77 200 opaque
paint r cart 02,03 137 237 158 256 opaque
paint k cart 02,03 140 181 161 199 opaque
paint n cart 02,03 32 217 50 238 opaque
paint r cart 02,03 225 0 244 19 opaque
paint y cart 02,03 158 238 179 255 opaque
paint b cart 02,03 15 191 32 212 opaque
paint b cart 02,03 15 212 32 233 opaque
paint k cart 02,03 32 196 49 217 opaque
paint k cart 02,03 15 233 32 254 opaque
paint g cart 02,03 161 181 182 198 opaque
paint r cart 02,03 137 220 158 237 opaque
paint s cart 02,03 182 223 203 240 opaque
paint n cart 02,03 12 159 33 175 opaque
paint g cart 02,03 0 222 15 243 opaque
paint y cart 02,03 35 181 56 196 opaque
paint k cart 02,03 0 180 14 201 opaque
paint p cart 02,03 35 168 56 181 opaque
paint y cart 02,03 0 159 12 180 opaque
paint k cart 02,03 33 159 54 168 opaque
paint y cart 04,05 42 97 64 119 opaque
paint r cart 04,05 42 0 64 21 opaque
paint g cart 04,05 0 230 21 251 opaque
paint o cart 04,05 0 126 21 147 opaque
paint k cart 04,05 21 222 42 243 opaque
paint p cart 04,05 0 0 21 21 opaque
paint g cart 04,05 0 63 21 84 opaque
paint n cart 04,05 0 84 21 105 opaque
paint r cart 04,05 0 105 21 126 opaque
paint y cart 04,05 0 168 21 189 opaque
paint b cart 04,05 21 161 42 182 opaque
paint b cart 04,05 0 42 21 63 opaque
paint b cart 04,05 21 140 42 161 opaque
paint k cart 04,05 0 147 21 168 opaque
paint n cart 04,05 21 58 42 79 opaque
paint n cart 04,05 0 189 21 210 opaque
paint n cart 04,05 21 79 42 100 opaque
paint y cart 04,05 21 37 42 58 opaque
paint g cart 04,05 42 40 64 60 opaque
paint y cart 04,05 0 210 21 230 opaque
paint n cart 04,05 21 182 42 202 opaque
paint y cart 04,05 42 76 62 97 opaque
paint s cart 04,05 42 21 64 40 opaque
paint b cart 04,05 21 121 42 140 opaque
paint y cart 04,05 21 0 42 19 opaque
paint g cart 04,05 21 19 42 37 opaque
paint g cart 04,05 42 60 57 76 opaque
# Icons no survey reached, read off the bank sheets
paint o cart 02,03 55 201 76 222 opaque
paint r cart 02,03 224 222 245 243 opaque
paint k cart 02,03 203 201 224 222 opaque
paint k cart 02,03 224 164 245 185 opaque
paint n cart 02,03 15 180 32 201 opaque
paint k cart 02,03 0 201 15 222 opaque
paint y cart 02,03 224 40 245 60 opaque
paint b cart 02,03 224 81 245 101 opaque
paint o cart 04,05 0 21 21 42 opaque
paint s cart 04,05 21 19 42 37 opaque
paint n cart 04,05 21 100 42 121 opaque
paint k cart 04,05 21 202 42 222 opaque
