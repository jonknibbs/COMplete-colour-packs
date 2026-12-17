# Williams Arcade Classics colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Williams Arcade Classics.tgc> --kernel <external BIOS> \
#       packs/williams-arcade-classics.spec -o packs/williams-arcade-classics.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4, so the "black space" of the
# arcade games is pen 4 of each gameplay ramp and sprites take their main colour
# from pen 0.
#
# The cart holds five games: Defender, Joust, Defender II, Sinistar and Robotron
# (select screen: Defender is one scroll left of Joust, Robotron one scroll right
# of Sinistar).
#
# Palette. Shell (title, arcade hall, select, menus): after the Game.com box -
# deep navy with a red "Williams" and orange/gold "ARCADE CLASSICS" logo; the
# hall is neon purple; each cabinet takes its game's colour (Defender green,
# Joust gold, Defender II blue, Sinistar red, Robotron magenta) and the ENTER bar
# and the "1 PLAYER" cursor box are gold. Game menus have dark blue/brown
# grounds so the cursor box (black, see below) stays visible; Sinistar's menu is
# black with red and grey like its arcade logo.
# Gameplay follows the 1980-83 arcade originals: black space everywhere.
# Defender/Defender II: orange-brown mountains, blue scanner frame, white ship
# with magenta/red, green landers with yellow, magenta mutants, purple humanoids,
# red swarmers, magenta pods, green baiters, cyan Stargate, orange explosions.
# Joust: yellow ostrich knight, green buzzards with red riders, cyan
# materialising riders, white eggs, brown platforms, red-orange lava under a dark
# rock bridge. Sinistar: red/grey Sinistar face and pieces, white/red player
# ship, orange workers, violet/red warriors, brown planetoids, white crystals,
# blue HUD. Robotron: white player, red grunts, green hulks, blue/pink family,
# pink electrodes, yellow lasers. Kernel text (GAME OVER, STAGE, WAVE, HUD
# lettering) is yellow.
#
# Art layout: 03-05 title, 06-0A doors and hall zoom, 0B select screen (+ ENTER
# bar, Williams "W" medallions x 200+), 0C/0D scrolled select views, 0E/13
# Defender II menu/options, 0F/14 Joust menu/options (0F x 235+: materialising
# riders and eggs), 10 Robotron menu (+ Joust logo x 160+), 11/16 Sinistar
# menu/options, 12/17 Defender menu/options, 15 Robotron options (x < 156) and
# sprites, 18 Joust, 19 Defender terrain, 1A Defender sprites and font, 1B
# Sinistar. Kernel 04 (calculator picture) is the full-screen clear and the
# source of 1-2 pixel line slivers (scanner frame, Robotron arena border,
# Sinistar HUD line, menu cursor box); kernel 06 is the font.
#
# Compromises (shared artwork has one colour):
# - Defender and Defender II share banks 19 and 1A, so their sprites match.
# - Line slivers cut from the kernel clear can only be one colour (blue), so
#   the Robotron arena border, Sinistar HUD line, Defender scanner frame and the
#   Robotron wave-transition rectangles are all blue.
# - The menu cursor box is drawn at pen 4 from the same kernel picture as the
#   clear, so pen 4 there must stay black (else it shows through in gameplay):
#   the box is black on the coloured menu grounds and gold on Sinistar's.
# - Robotron's HUD life icons sit on a few CPU-written pixels the pack cannot
#   colour (they keep the LCD shade).
cart F894065D 100000
name Williams Arcade Classics

# ---------------------------------------------------------------- ramps
# Space, kernel text, kernel line slivers
ramp Z space 40,90,255 20,45,160 110,150,255 170,200,255 2,2,10
ramp 1 text 255,235,90 255,235,90 255,235,90 200,170,60 2,2,10
ramp Y box 240,190,50 240,190,50 240,190,50 240,190,50 2,2,10
# Shell
ramp T title 12,10,45 200,35,45 200,35,45 250,150,30 255,240,150
ramp H hall 8,6,28 75,45,135 75,45,135 150,115,215 250,225,150
ramp G cab-defender 6,12,8 40,170,80 40,170,80 140,235,120 235,255,220
ramp J cab-joust 12,8,4 215,150,30 215,150,30 255,215,90 255,250,210
ramp Q cab-defender2 6,8,30 45,95,225 45,95,225 125,185,255 230,245,255
ramp S cab-sinistar 16,4,8 205,35,35 205,35,35 255,125,85 255,230,210
ramp R cab-robotron 12,4,22 190,55,205 190,55,205 240,145,250 255,232,255
ramp W williams-w 230,30,40 255,215,60 255,215,60 255,245,180 255,255,255
ramp V enter-bar 10,8,20 220,170,40 220,170,40 255,225,110 255,250,220
# Game title screens
ramp a t-defender 28,18,80 125,45,160 125,45,160 245,125,35 255,230,120
ramp b t-defender2 22,24,90 205,35,35 205,35,35 255,150,35 255,240,130
ramp c t-joust 75,38,12 160,85,25 160,85,25 240,190,45 255,245,190
ramp d t-sinistar 230,40,30 165,165,180 165,165,180 95,95,110 2,2,10
ramp e t-robotron 22,22,85 225,40,60 225,40,60 70,150,255 255,255,255
# Defender / Defender II
ramp 2 mountain 205,110,35 205,110,35 205,110,35 150,75,25 2,2,10
ramp 3 ship 245,245,255 215,60,215 215,60,215 235,40,40 2,2,10
ramp 4 lander 40,225,40 240,220,40 240,220,40 255,250,140 2,2,10
ramp 5 mutant 225,45,225 40,225,40 40,225,40 255,250,140 2,2,10
ramp 6 baiter 60,235,60 150,255,150 150,255,150 255,255,255 2,2,10
ramp 7 bomber 140,90,255 255,60,60 255,60,60 255,255,255 2,2,10
ramp 8 pod 210,40,210 240,40,40 240,40,40 255,220,60 2,2,10
ramp 9 swarmer 240,40,40 255,220,60 255,220,60 255,255,255 2,2,10
ramp A humanoid 190,90,230 60,200,60 60,200,60 255,200,150 2,2,10
ramp B blast 255,140,30 240,40,40 240,40,40 255,240,80 2,2,10
ramp C laser 255,255,255 255,90,90 255,90,90 90,200,255 2,2,10
ramp D scanner 40,90,255 120,160,255 120,160,255 200,220,255 2,2,10
ramp E shot 255,255,255 255,200,80 255,200,80 255,120,60 2,2,10
ramp r stargate 90,230,255 255,255,255 255,255,255 255,90,200 2,2,10
ramp s firebomber 255,110,30 255,220,60 255,220,60 255,255,255 2,2,10
# Joust
ramp F rock 70,35,15 215,60,15 215,60,15 165,110,65 2,2,10
ramp I platform 120,70,30 185,130,65 185,130,65 230,190,120 2,2,10
ramp K ostrich 245,215,50 215,150,30 215,150,30 255,255,255 2,2,10
ramp L buzzard 45,195,65 230,50,40 230,50,40 255,230,120 2,2,10
ramp M egg 230,230,240 120,200,120 120,200,120 255,255,255 2,2,10
ramp t spawn 170,240,255 120,200,255 120,200,255 170,240,255 2,2,10
# Sinistar
ramp N sinistar 225,40,30 170,170,185 170,170,185 100,100,115 2,2,10
ramp O worker 240,120,40 255,200,80 255,200,80 255,255,200 2,2,10
ramp P warrior 140,150,255 230,60,60 230,60,60 230,230,255 2,2,10
ramp U planetoid 150,110,80 205,165,115 205,165,115 240,220,180 2,2,10
ramp X crystal 255,255,255 120,220,255 120,220,255 255,120,255 2,2,10
ramp f sinistar-hud 60,110,255 130,170,255 130,170,255 210,225,255 2,2,10
ramp g player-ship 240,240,255 230,50,50 230,50,50 255,200,80 2,2,10
ramp h stars 255,255,255 255,220,120 255,220,120 140,200,255 2,2,10
# Robotron
ramp i rplayer 255,255,255 230,40,40 230,40,40 70,130,255 2,2,10
ramp j grunt 230,30,30 255,95,40 255,95,40 255,220,40 2,2,10
ramp k hulk 40,200,60 230,40,40 230,40,40 255,255,255 2,2,10
ramp l family 70,130,255 255,120,170 255,120,170 255,220,180 2,2,10
ramp m electrode 255,90,200 90,220,255 90,220,255 255,255,255 2,2,10
ramp n brain 190,80,230 255,140,200 255,140,200 255,255,255 2,2,10
ramp o enforcer 80,220,120 255,200,60 255,200,60 255,255,255 2,2,10
ramp p rlaser 255,255,140 255,255,255 255,255,255 255,255,255 2,2,10

# ---------------------------------------------------------------- kernel
# Full-screen clear (black space) and the line slivers games cut from the
# kernel calculator picture (Defender scanner frame, HUD lines).
fill Z kernel 010000 160 200
# "1 PLAYER" selection box on every game menu
paint Y kernel 04 96 15 112 94 opaque
# Kernel font: GAME OVER, STAGE, WAVE, HUD text
paint 1 kernel 06 0 0 256 256 opaque

# ---------------------------------------------------------------- shell
paint T cart 03,04,05 0 0 256 256 opaque
paint H cart 06,07,08,09,0A 0 0 256 256 opaque
# Select screen: cabinets Joust | Defender II | Sinistar, then ENTER bar
paint H cart 0B 0 0 160 200 opaque
paint J cart 0B 0 0 150 62 opaque
paint Q cart 0B 0 62 150 135 opaque
paint S cart 0B 0 135 150 200 opaque
paint V cart 0B 150 0 200 200 opaque
paint V cart 0B 160 0 200 200
paint W cart 0B 200 0 256 256
# Scrolled select views: Defender | Joust | Defender II, and Sinistar | Robotron
paint H cart 0C 0 0 160 200 opaque
paint G cart 0C 15 22 150 108 opaque
paint J cart 0C 15 108 150 180 opaque
paint Q cart 0C 15 180 150 200 opaque
paint H cart 0D 0 0 160 200 opaque
paint Q cart 0D 0 0 150 12 opaque
paint S cart 0D 0 12 150 88 opaque
paint R cart 0D 0 88 145 170 opaque

# ---------------------------------------------------------------- game titles and options
paint a cart 12,17 0 0 256 256 opaque
paint b cart 0E,13 0 0 256 256 opaque
paint c cart 0F,14 0 0 256 256 opaque
# Joust gameplay sprites kept in the title bank: materialising riders, eggs
paint t cart 0F 235 0 251 72 opaque
paint M cart 0F 243 48 251 116 opaque
paint M cart 0F 235 72 243 116 opaque
paint c cart 10 160 0 256 256 opaque
paint d cart 11,16 0 0 256 256 opaque
paint e cart 10 0 0 160 256 opaque
paint e cart 15 0 0 156 256 opaque

# ---------------------------------------------------------------- Defender / Defender II (19 terrain, 1A sprites)
paint 2 cart 19 0 0 256 256
paint b cart 1A 0 0 54 182
paint B cart 1A 56 0 256 182
paint B cart 1A 104 182 256 256
paint C cart 1A 54 0 56 109
paint D cart 1A 99 172 104 222
paint 4 cart 1A 27 222 51 246
paint E cart 1A 39 198 87 210
paint 6 cart 1A 75 210 99 222
paint 7 cart 1A 87 198 99 210
paint 3 cart 1A 27 182 35 198
paint 3 cart 1A 97 244 100 251
paint 3 cart 1A 88 239 91 244
paint 3 cart 1A 92 244 96 254
paint 8 cart 1A 51 246 78 255
paint 9 cart 1A 43 190 59 198
paint 9 cart 1A 51 182 59 190
paint E cart 1A 91 182 99 198
paint A cart 1A 43 182 51 190
paint A cart 1A 78 246 86 250
# Defender II only: Stargate frames, firebombers and mines
paint b cart 1A 0 182 27 256
paint r cart 1A 63 222 120 246
paint s cart 1A 27 210 75 221
paint 5 cart 1A 53 222 62 246
paint E cart 1A 59 181 91 198
paint A cart 1A 78 246 91 255
paint E cart 1A 78 237 87 246

# ---------------------------------------------------------------- Joust (bank 18)
paint I cart 18 0 0 130 200
paint F cart 18 130 0 256 200
# Sprites are sometimes blitted opaque (a buzzard rider flashing in, frame 1700 of
# williams-joust-colour): their zero pixels take pen 4, the black of every gameplay ramp.
paint K cart 18 0 200 256 256 opaque
paint L cart 18 48 200 72 248
paint L cart 18 136 200 160 248
paint L cart 18 200 212 224 248
paint M cart 18 200 224 208 248
paint K cart 18 48 0 56 6
paint M cart 18 16 24 20 32

# ---------------------------------------------------------------- Sinistar (bank 1B)
# Sinistar's face and build-up pieces fill x 0-52; HUD frame top left; stars
# x 58+ y 121+; explosions top right; sprites x 40-117 y 22-110.
paint N cart 1B 0 0 256 256
paint f cart 1B 0 0 40 68
paint h cart 1B 58 121 256 256
paint B cart 1B 70 0 117 22
paint B cart 1B 30 189 58 217
paint U cart 1B 40 82 70 121
paint U cart 1B 52 53 80 82
paint P cart 1B 58 35 72 53
paint g cart 1B 40 35 50 49
paint P cart 1B 80 52 102 76
paint O cart 1B 70 22 112 52
paint P cart 1B 96 40 112 52
paint P cart 1B 102 52 110 73
paint f cart 1B 67 76 117 110
paint g cart 1B 71 73 79 81
paint g cart 1B 67 89 75 97
paint g cart 1B 83 90 91 98
paint X cart 1B 84 102 87 105 opaque
paint f cart 1B 43 153 48 183
paint f cart 1B 112 28 117 32
paint g cart 1B 47 183 51 187
paint E cart 1B 50 129 52 131
paint E cart 1B 72 51 74 53

# ---------------------------------------------------------------- Robotron (bank 15 sprites)
paint e cart 15 156 0 256 256
# The player strip is also blitted opaque (HUD life icons, the firing frames): its
# zero pixels take pen 4, the black of every gameplay ramp.
paint i cart 15 160 0 172 64 opaque
paint l cart 15 172 0 208 64
paint k cart 15 208 0 220 32
paint n cart 15 220 0 232 32
paint j cart 15 232 0 244 32
paint o cart 15 244 0 256 96
paint m cart 15 160 64 172 108
paint o cart 15 172 64 200 96
paint B cart 15 200 64 212 100
paint p cart 15 226 64 246 128
paint 1 cart 15 212 64 226 140
paint 1 cart 15 160 108 176 128
