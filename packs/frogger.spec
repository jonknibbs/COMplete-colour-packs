# Frogger colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Frogger.tgc> --kernel <external BIOS> \
#       packs/frogger.spec -o packs/frogger.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Gameplay follows the 1981 arcade: black road, navy river, purple verges, green
# home hedges. Menus use navy backgrounds with arcade-style bright text.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Art layout: banks 20 title, 21 font / game.com splash / menu backdrop,
# 22 menu headings, 23/24 credits, 25 frog and creature sprites, 26 home row
# and verges, 27/2A/2B/2C river lanes, 28/29 road lanes (28: modern traffic). Each lane is a pre-drawn 16-pixel strip
# blitted opaque, so every lane bank is first painted opaque with its ground,
# then each sprite `solid` so hollow outlines get filled bodies.
cart 10E4C5CD 100000
name Frogger

# Ground
ramp 1 road 175,175,185 120,120,130 120,120,130 70,70,80 0,0,0
ramp 2 water 120,140,220 60,80,180 60,80,180 30,40,130 0,0,71
ramp 3 hedge 10,90,20 40,170,40 40,170,40 90,220,70 0,0,71
ramp 4 verge 45,0,85 85,20,140 85,20,140 120,40,180 150,60,210
# Road vehicles
ramp T truck 95,95,110 150,150,160 150,150,160 205,205,210 235,235,235
ramp Y yellow-car 130,80,0 210,160,0 210,160,0 255,240,140 250,220,40
ramp P pink-car 110,10,95 190,40,160 190,40,160 255,170,235 235,80,200
ramp B bulldozer 250,250,250 230,230,230 230,230,230 150,240,150 60,200,70
ramp R race-car 200,30,30 230,40,40 230,40,40 255,220,0 245,245,245
ramp X red-car 90,0,0 170,20,20 170,20,20 255,120,100 230,40,40
ramp V blue-car 10,30,110 30,70,190 30,70,190 150,190,255 60,120,240
ramp Z teal-car 0,70,70 20,140,140 20,140,140 150,240,230 40,200,190
ramp J bus 110,50,0 200,110,10 200,110,10 255,210,120 250,160,30
# River
ramp L log 85,45,15 150,90,40 150,90,40 215,150,85 190,120,60
ramp C crocodile 15,75,20 50,140,40 50,140,40 110,215,70 70,170,50
ramp U turtle 120,0,10 200,30,30 200,30,30 255,110,80 240,60,40
ramp W lily-pad 10,90,30 40,170,60 40,170,60 100,230,90 40,170,60
# Creatures
ramp F frog 0,100,20 40,190,40 40,190,40 110,240,70 240,240,60
ramp S skull 255,255,255 170,170,170 170,170,170 230,230,230 255,255,255
ramp K splash 255,255,255 120,170,240 120,170,240 200,230,255 180,220,255
ramp N snake 70,100,10 140,180,30 140,180,30 200,230,60 230,240,120
ramp O otter 70,35,10 140,80,40 140,80,40 200,140,80 170,110,60
ramp G lady-frog 140,20,90 230,90,160 230,90,160 255,190,220 255,150,200
ramp Q score 255,255,255 255,120,200 255,120,200 255,180,220 255,255,255
ramp I fly 120,40,200 170,80,240 170,80,240 230,180,255 200,120,255
# HUD and menus
ramp 5 hud 70,220,60 50,170,50 50,170,50 40,120,40 0,0,0
ramp 6 font 255,255,240 210,210,220 210,210,220 150,150,160 0,0,0
ramp 7 digits 255,70,60 220,60,60 220,60,60 150,40,40 0,0,0
ramp 8 frame 250,220,60 70,200,90 70,200,90 40,60,150 8,10,50
ramp 9 watermark 35,80,100 25,60,85 25,60,85 18,40,70 8,10,50
ramp A logo 190,20,20 240,140,20 240,140,20 255,210,40 255,240,130
ramp M logo-halo 60,10,10 120,40,15 170,70,20 255,210,40 255,240,130
# Title (Parker Brothers box art)
ramp D title-ground 250,220,60 30,100,50 30,100,50 40,140,60 8,10,50
ramp E title-frog 10,15,40 50,160,50 50,160,50 120,220,60 250,230,80
ramp H title-croc 10,15,40 70,100,30 70,100,30 120,150,50 245,245,235

# --- Title (bank 20, one full-screen image) ---
paint D cart 20 0 0 160 200 opaque
paint E cart 20 22 38 145 172 solid
# Crocodile: the jaws inside the ring, one screen column per line (sheet row =
# screen column). A rectangle cut the ring and the frog's hands at screen y 92.
paint H cart 20 113 86 127 87 opaque
paint H cart 20 113 87 128 88 opaque
paint H cart 20 113 88 128 89 opaque
paint H cart 20 113 89 128 90 opaque
paint H cart 20 113 90 128 91 opaque
paint H cart 20 113 91 128 92 opaque
paint H cart 20 113 92 129 93 opaque
paint H cart 20 113 93 129 94 opaque
paint H cart 20 113 94 129 95 opaque
paint H cart 20 113 95 129 96 opaque
paint H cart 20 113 96 129 97 opaque
paint H cart 20 113 97 129 98 opaque
paint H cart 20 94 98 129 99 opaque
paint H cart 20 94 99 129 100 opaque
paint H cart 20 94 100 129 101 opaque
paint H cart 20 94 101 129 102 opaque
paint H cart 20 94 102 129 103 opaque
paint H cart 20 94 103 129 104 opaque
paint H cart 20 94 104 129 105 opaque
paint H cart 20 94 105 129 106 opaque
paint H cart 20 94 106 128 107 opaque
paint H cart 20 94 107 128 108 opaque
paint H cart 20 94 108 128 109 opaque
paint H cart 20 94 109 128 110 opaque
paint H cart 20 94 110 128 111 opaque
paint H cart 20 94 111 127 112 opaque
paint H cart 20 94 112 127 113 opaque
paint H cart 20 94 113 127 114 opaque
paint H cart 20 94 114 127 115 opaque
paint H cart 20 94 115 126 116 opaque
paint H cart 20 94 116 126 117 opaque
paint H cart 20 94 117 126 118 opaque
paint H cart 20 94 118 125 119 opaque
paint H cart 20 94 119 125 120 opaque
paint H cart 20 94 120 124 121 opaque
paint H cart 20 94 121 124 122 opaque
paint H cart 20 94 122 123 123 opaque
paint H cart 20 94 123 123 124 opaque
paint H cart 20 94 124 122 125 opaque
paint H cart 20 94 125 122 126 opaque
paint H cart 20 94 126 121 127 opaque
paint H cart 20 94 127 120 128 opaque
paint H cart 20 94 128 120 129 opaque
# FROGGER logo: its halo, letters and outline, traced from the art one screen
# column per line, so the halo follows the logo's shape and stays off the frame
# lines and the frog's head.
paint A cart 20 25 46 32 47 opaque
paint A cart 20 24 47 38 48 opaque
paint A cart 20 23 48 40 49 opaque
paint A cart 20 22 49 45 50 opaque
paint A cart 20 22 50 46 51 opaque
paint A cart 20 22 51 46 52 opaque
paint A cart 20 22 52 46 53 opaque
paint A cart 20 22 53 46 54 opaque
paint A cart 20 21 54 46 55 opaque
paint A cart 20 21 55 46 56 opaque
paint A cart 20 21 56 46 57 opaque
paint A cart 20 21 57 46 58 opaque
paint A cart 20 20 58 46 59 opaque
paint A cart 20 20 59 44 60 opaque
paint A cart 20 20 60 43 61 opaque
paint A cart 20 20 61 43 62 opaque
paint A cart 20 19 62 43 63 opaque
paint A cart 20 19 63 43 64 opaque
paint A cart 20 19 64 43 65 opaque
paint A cart 20 18 65 43 66 opaque
paint A cart 20 18 66 43 67 opaque
paint A cart 20 18 67 41 68 opaque
paint A cart 20 42 67 43 68 opaque
paint A cart 20 18 68 41 69 opaque
paint A cart 20 18 69 41 70 opaque
paint A cart 20 18 70 41 71 opaque
paint A cart 20 19 71 41 72 opaque
paint A cart 20 19 72 41 73 opaque
paint A cart 20 20 73 41 74 opaque
paint A cart 20 21 74 41 75 opaque
paint A cart 20 22 75 41 76 opaque
paint A cart 20 20 76 41 77 opaque
paint A cart 20 19 77 41 78 opaque
paint A cart 20 18 78 39 79 opaque
paint A cart 20 18 79 39 80 opaque
paint A cart 20 17 80 39 81 opaque
paint A cart 20 17 81 39 82 opaque
paint A cart 20 16 82 39 83 opaque
paint A cart 20 16 83 39 84 opaque
paint A cart 20 15 84 39 85 opaque
paint A cart 20 15 85 39 86 opaque
paint A cart 20 15 86 39 87 opaque
paint A cart 20 15 87 39 88 opaque
paint A cart 20 16 88 39 89 opaque
paint A cart 20 16 89 39 90 opaque
paint A cart 20 16 90 39 91 opaque
paint A cart 20 16 91 39 92 opaque
paint A cart 20 17 92 38 93 opaque
paint A cart 20 18 93 36 94 opaque
paint A cart 20 18 94 35 95 opaque
paint A cart 20 17 95 34 96 opaque
paint A cart 20 16 96 34 97 opaque
paint A cart 20 15 97 34 98 opaque
paint A cart 20 14 98 34 99 opaque
paint A cart 20 13 99 34 100 opaque
paint A cart 20 13 100 35 101 opaque
paint A cart 20 13 101 35 102 opaque
paint A cart 20 12 102 35 103 opaque
paint A cart 20 12 103 35 104 opaque
paint A cart 20 12 104 35 105 opaque
paint A cart 20 12 105 35 106 opaque
paint A cart 20 12 106 35 107 opaque
paint A cart 20 12 107 35 108 opaque
paint A cart 20 12 108 35 109 opaque
paint A cart 20 12 109 35 110 opaque
paint A cart 20 12 110 35 111 opaque
paint A cart 20 12 111 35 112 opaque
paint A cart 20 12 112 31 113 opaque
paint A cart 20 12 113 31 114 opaque
paint A cart 20 12 114 31 115 opaque
paint A cart 20 12 115 31 116 opaque
paint A cart 20 11 116 31 117 opaque
paint A cart 20 10 117 31 118 opaque
paint A cart 20 10 118 31 119 opaque
paint A cart 20 10 119 31 120 opaque
paint A cart 20 10 120 31 121 opaque
paint A cart 20 10 121 31 122 opaque
paint A cart 20 10 122 31 123 opaque
paint A cart 20 10 123 31 124 opaque
paint A cart 20 10 124 31 125 opaque
paint A cart 20 10 125 31 126 opaque
paint A cart 20 10 126 31 127 opaque
paint A cart 20 10 127 31 128 opaque
paint A cart 20 10 128 31 129 opaque
paint A cart 20 10 129 31 130 opaque
paint A cart 20 9 130 29 131 opaque
paint A cart 20 9 131 29 132 opaque
paint A cart 20 9 132 29 133 opaque
paint A cart 20 9 133 29 134 opaque
paint A cart 20 9 134 29 135 opaque
paint A cart 20 9 135 29 136 opaque
paint A cart 20 9 136 29 137 opaque
paint A cart 20 9 137 29 138 opaque
paint A cart 20 9 138 29 139 opaque
paint A cart 20 9 139 29 140 opaque
paint A cart 20 9 140 29 141 opaque
paint A cart 20 9 141 29 142 opaque
paint A cart 20 9 142 29 143 opaque
paint A cart 20 9 143 29 144 opaque
paint A cart 20 9 144 29 145 opaque
paint A cart 20 9 145 28 146 opaque
paint A cart 20 9 146 29 147 opaque
paint A cart 20 3 147 6 148 opaque
paint A cart 20 9 147 29 148 opaque
paint A cart 20 3 148 6 149 opaque
paint A cart 20 9 148 28 149 opaque
paint A cart 20 3 149 6 150 opaque
paint A cart 20 9 149 28 150 opaque
paint A cart 20 3 150 6 151 opaque
paint A cart 20 9 150 27 151 opaque
paint A cart 20 3 151 6 152 opaque
paint A cart 20 9 151 25 152 opaque
paint A cart 20 4 152 7 153 opaque
paint A cart 20 9 152 25 153 opaque
paint A cart 20 4 153 7 154 opaque
paint A cart 20 9 153 26 154 opaque
paint A cart 20 5 154 8 155 opaque
paint A cart 20 9 154 27 155 opaque
paint A cart 20 5 155 27 156 opaque
paint A cart 20 6 156 27 157 opaque
paint A cart 20 7 157 27 158 opaque
paint A cart 20 8 158 26 159 opaque
paint A cart 20 10 159 15 160 opaque
paint A cart 20 18 159 26 160 opaque
paint A cart 20 19 160 25 161 opaque
paint A cart 20 21 161 23 162 opaque
# The logo's halo (its 3D shadow) darker than the letters, so they stand out.
paint M cart 20 25 46 32 47 opaque
paint M cart 20 24 47 38 48 opaque
paint M cart 20 23 48 40 49 opaque
paint M cart 20 22 49 27 50 opaque
paint M cart 20 29 49 45 50 opaque
paint M cart 20 22 50 25 51 opaque
paint M cart 20 33 50 46 51 opaque
paint M cart 20 22 51 25 52 opaque
paint M cart 20 40 51 46 52 opaque
paint M cart 20 22 52 25 53 opaque
paint M cart 20 43 52 46 53 opaque
paint M cart 20 22 53 25 54 opaque
paint M cart 20 43 53 46 54 opaque
paint M cart 20 21 54 24 55 opaque
paint M cart 20 29 54 32 55 opaque
paint M cart 20 43 54 46 55 opaque
paint M cart 20 21 55 24 56 opaque
paint M cart 20 28 55 32 56 opaque
paint M cart 20 36 55 38 56 opaque
paint M cart 20 42 55 46 56 opaque
paint M cart 20 21 56 24 57 opaque
paint M cart 20 28 56 32 57 opaque
paint M cart 20 36 56 46 57 opaque
paint M cart 20 21 57 24 58 opaque
paint M cart 20 28 57 31 58 opaque
paint M cart 20 35 57 46 58 opaque
paint M cart 20 20 58 24 59 opaque
paint M cart 20 28 58 31 59 opaque
paint M cart 20 35 58 46 59 opaque
paint M cart 20 20 59 24 60 opaque
paint M cart 20 28 59 31 60 opaque
paint M cart 20 35 59 44 60 opaque
paint M cart 20 20 60 25 61 opaque
paint M cart 20 27 60 32 61 opaque
paint M cart 20 34 60 43 61 opaque
paint M cart 20 20 61 43 62 opaque
paint M cart 20 19 62 23 63 opaque
paint M cart 20 28 62 43 63 opaque
paint M cart 20 19 63 22 64 opaque
paint M cart 20 32 63 37 64 opaque
paint M cart 20 39 63 43 64 opaque
paint M cart 20 19 64 22 65 opaque
paint M cart 20 36 64 37 65 opaque
paint M cart 20 38 64 43 65 opaque
paint M cart 20 18 65 22 66 opaque
paint M cart 20 36 65 37 66 opaque
paint M cart 20 38 65 43 66 opaque
paint M cart 20 18 66 21 67 opaque
paint M cart 20 37 66 43 67 opaque
paint M cart 20 18 67 21 68 opaque
paint M cart 20 38 67 41 68 opaque
paint M cart 20 42 67 43 68 opaque
paint M cart 20 18 68 21 69 opaque
paint M cart 20 38 68 41 69 opaque
paint M cart 20 18 69 21 70 opaque
paint M cart 20 37 69 41 70 opaque
paint M cart 20 18 70 21 71 opaque
paint M cart 20 37 70 41 71 opaque
paint M cart 20 19 71 22 72 opaque
paint M cart 20 38 71 41 72 opaque
paint M cart 20 19 72 22 73 opaque
paint M cart 20 38 72 41 73 opaque
paint M cart 20 20 73 23 74 opaque
paint M cart 20 39 73 41 74 opaque
paint M cart 20 21 74 24 75 opaque
paint M cart 20 32 74 34 75 opaque
paint M cart 20 40 74 41 75 opaque
paint M cart 20 22 75 25 76 opaque
paint M cart 20 31 75 34 76 opaque
paint M cart 20 39 75 40 76 opaque
paint M cart 20 20 76 35 77 opaque
paint M cart 20 38 76 41 77 opaque
paint M cart 20 19 77 24 78 opaque
paint M cart 20 31 77 36 78 opaque
paint M cart 20 37 77 41 78 opaque
paint M cart 20 18 78 22 79 opaque
paint M cart 20 33 78 36 79 opaque
paint M cart 20 37 78 39 79 opaque
paint M cart 20 18 79 21 80 opaque
paint M cart 20 36 79 39 80 opaque
paint M cart 20 17 80 20 81 opaque
paint M cart 20 36 80 39 81 opaque
paint M cart 20 17 81 20 82 opaque
paint M cart 20 36 81 39 82 opaque
paint M cart 20 16 82 19 83 opaque
paint M cart 20 36 82 39 83 opaque
paint M cart 20 16 83 19 84 opaque
paint M cart 20 36 83 39 84 opaque
paint M cart 20 15 84 18 85 opaque
paint M cart 20 36 84 39 85 opaque
paint M cart 20 15 85 18 86 opaque
paint M cart 20 36 85 39 86 opaque
paint M cart 20 15 86 18 87 opaque
paint M cart 20 36 86 37 87 opaque
paint M cart 20 15 87 18 88 opaque
paint M cart 20 37 87 39 88 opaque
paint M cart 20 16 88 19 89 opaque
paint M cart 20 35 88 39 89 opaque
paint M cart 20 16 89 19 90 opaque
paint M cart 20 33 89 39 90 opaque
paint M cart 20 16 90 19 91 opaque
paint M cart 20 32 90 39 91 opaque
paint M cart 20 16 91 20 92 opaque
paint M cart 20 31 91 39 92 opaque
paint M cart 20 17 92 21 93 opaque
paint M cart 20 31 92 38 93 opaque
paint M cart 20 18 93 22 94 opaque
paint M cart 20 30 93 36 94 opaque
paint M cart 20 18 94 23 95 opaque
paint M cart 20 30 94 35 95 opaque
paint M cart 20 17 95 27 96 opaque
paint M cart 20 29 95 34 96 opaque
paint M cart 20 16 96 22 97 opaque
paint M cart 20 26 96 28 97 opaque
paint M cart 20 29 96 34 97 opaque
paint M cart 20 15 97 19 98 opaque
paint M cart 20 26 97 27 98 opaque
paint M cart 20 29 97 34 98 opaque
paint M cart 20 14 98 18 99 opaque
paint M cart 20 22 98 28 99 opaque
paint M cart 20 29 98 34 99 opaque
paint M cart 20 13 99 17 100 opaque
paint M cart 20 19 99 24 100 opaque
paint M cart 20 26 99 28 100 opaque
paint M cart 20 29 99 34 100 opaque
paint M cart 20 13 100 16 101 opaque
paint M cart 20 18 100 21 101 opaque
paint M cart 20 24 100 25 101 opaque
paint M cart 20 30 100 35 101 opaque
paint M cart 20 13 101 16 102 opaque
paint M cart 20 18 101 20 102 opaque
paint M cart 20 21 101 27 102 opaque
paint M cart 20 31 101 35 102 opaque
paint M cart 20 12 102 15 103 opaque
paint M cart 20 17 102 19 103 opaque
paint M cart 20 20 102 28 103 opaque
paint M cart 20 32 102 35 103 opaque
paint M cart 20 12 103 15 104 opaque
paint M cart 20 17 103 19 104 opaque
paint M cart 20 20 103 29 104 opaque
paint M cart 20 31 103 32 104 opaque
paint M cart 20 33 103 34 104 opaque
paint M cart 20 12 104 15 105 opaque
paint M cart 20 17 104 18 105 opaque
paint M cart 20 19 104 24 105 opaque
paint M cart 20 26 104 29 105 opaque
paint M cart 20 31 104 33 105 opaque
paint M cart 20 34 104 35 105 opaque
paint M cart 20 12 105 15 106 opaque
paint M cart 20 17 105 18 106 opaque
paint M cart 20 19 105 23 106 opaque
paint M cart 20 27 105 29 106 opaque
paint M cart 20 31 105 35 106 opaque
paint M cart 20 12 106 15 107 opaque
paint M cart 20 17 106 18 107 opaque
paint M cart 20 19 106 23 107 opaque
paint M cart 20 27 106 29 107 opaque
paint M cart 20 31 106 33 107 opaque
paint M cart 20 34 106 35 107 opaque
paint M cart 20 12 107 15 108 opaque
paint M cart 20 17 107 19 108 opaque
paint M cart 20 20 107 22 108 opaque
paint M cart 20 24 107 25 108 opaque
paint M cart 20 26 107 29 108 opaque
paint M cart 20 31 107 33 108 opaque
paint M cart 20 34 107 35 108 opaque
paint M cart 20 12 108 15 109 opaque
paint M cart 20 17 108 19 109 opaque
paint M cart 20 20 108 22 109 opaque
paint M cart 20 24 108 25 109 opaque
paint M cart 20 26 108 29 109 opaque
paint M cart 20 31 108 32 109 opaque
paint M cart 20 33 108 35 109 opaque
paint M cart 20 12 109 16 110 opaque
paint M cart 20 17 109 18 110 opaque
paint M cart 20 19 109 22 110 opaque
paint M cart 20 24 109 25 110 opaque
paint M cart 20 30 109 32 110 opaque
paint M cart 20 33 109 35 110 opaque
paint M cart 20 13 110 17 111 opaque
paint M cart 20 18 110 22 111 opaque
paint M cart 20 24 110 31 111 opaque
paint M cart 20 32 110 35 111 opaque
paint M cart 20 14 111 22 112 opaque
paint M cart 20 24 111 30 112 opaque
paint M cart 20 31 111 35 112 opaque
paint M cart 20 14 112 23 113 opaque
paint M cart 20 25 112 29 113 opaque
paint M cart 20 30 112 31 113 opaque
paint M cart 20 14 113 20 114 opaque
paint M cart 20 29 113 31 114 opaque
paint M cart 20 13 114 17 115 opaque
paint M cart 20 25 114 31 115 opaque
paint M cart 20 12 115 15 116 opaque
paint M cart 20 27 115 31 116 opaque
paint M cart 20 11 116 14 117 opaque
paint M cart 20 28 116 31 117 opaque
paint M cart 20 10 117 13 118 opaque
paint M cart 20 29 117 31 118 opaque
paint M cart 20 10 118 13 119 opaque
paint M cart 20 19 118 23 119 opaque
paint M cart 20 29 118 31 119 opaque
paint M cart 20 10 119 12 120 opaque
paint M cart 20 17 119 25 120 opaque
paint M cart 20 30 119 31 120 opaque
paint M cart 20 10 120 12 121 opaque
paint M cart 20 16 120 25 121 opaque
paint M cart 20 30 120 31 121 opaque
paint M cart 20 10 121 11 122 opaque
paint M cart 20 16 121 26 122 opaque
paint M cart 20 10 122 11 123 opaque
paint M cart 20 16 122 20 123 opaque
paint M cart 20 22 122 26 123 opaque
paint M cart 20 10 123 11 124 opaque
paint M cart 20 16 123 20 124 opaque
paint M cart 20 22 123 26 124 opaque
paint M cart 20 10 124 11 125 opaque
paint M cart 20 16 124 19 125 opaque
paint M cart 20 23 124 26 125 opaque
paint M cart 20 10 125 12 126 opaque
paint M cart 20 17 125 19 126 opaque
paint M cart 20 23 125 25 126 opaque
paint M cart 20 30 125 31 126 opaque
paint M cart 20 10 126 12 127 opaque
paint M cart 20 16 126 19 127 opaque
paint M cart 20 23 126 25 127 opaque
paint M cart 20 30 126 31 127 opaque
paint M cart 20 10 127 13 128 opaque
paint M cart 20 15 127 18 128 opaque
paint M cart 20 29 127 31 128 opaque
paint M cart 20 10 128 18 129 opaque
paint M cart 20 28 128 31 129 opaque
paint M cart 20 10 129 19 130 opaque
paint M cart 20 27 129 31 130 opaque
paint M cart 20 9 130 11 131 opaque
paint M cart 20 15 130 20 131 opaque
paint M cart 20 26 130 29 131 opaque
paint M cart 20 9 131 10 132 opaque
paint M cart 20 20 131 29 132 opaque
paint M cart 20 9 132 10 133 opaque
paint M cart 20 27 132 29 133 opaque
paint M cart 20 28 133 29 134 opaque
paint M cart 20 28 134 29 135 opaque
paint M cart 20 13 135 16 136 opaque
paint M cart 20 28 135 29 136 opaque
paint M cart 20 13 136 16 137 opaque
paint M cart 20 20 136 24 137 opaque
paint M cart 20 28 136 29 137 opaque
paint M cart 20 13 137 16 138 opaque
paint M cart 20 20 137 24 138 opaque
paint M cart 20 28 137 29 138 opaque
paint M cart 20 13 138 16 139 opaque
paint M cart 20 20 138 23 139 opaque
paint M cart 20 27 138 29 139 opaque
paint M cart 20 12 139 15 140 opaque
paint M cart 20 20 139 23 140 opaque
paint M cart 20 27 139 29 140 opaque
paint M cart 20 12 140 15 141 opaque
paint M cart 20 19 140 23 141 opaque
paint M cart 20 27 140 29 141 opaque
paint M cart 20 9 141 10 142 opaque
paint M cart 20 12 141 16 142 opaque
paint M cart 20 19 141 23 142 opaque
paint M cart 20 27 141 29 142 opaque
paint M cart 20 9 142 23 143 opaque
paint M cart 20 27 142 29 143 opaque
paint M cart 20 14 143 24 144 opaque
paint M cart 20 26 143 29 144 opaque
paint M cart 20 19 144 29 145 opaque
paint M cart 20 9 145 14 146 opaque
paint M cart 20 25 145 28 146 opaque
paint M cart 20 9 146 10 147 opaque
paint M cart 20 13 146 19 147 opaque
paint M cart 20 26 146 29 147 opaque
paint M cart 20 3 147 6 148 opaque
paint M cart 20 9 147 10 148 opaque
paint M cart 20 18 147 25 148 opaque
paint M cart 20 26 147 29 148 opaque
paint M cart 20 3 148 6 149 opaque
paint M cart 20 9 148 10 149 opaque
paint M cart 20 18 148 19 149 opaque
paint M cart 20 25 148 28 149 opaque
paint M cart 20 3 149 6 150 opaque
paint M cart 20 9 149 10 150 opaque
paint M cart 20 18 149 19 150 opaque
paint M cart 20 20 149 28 150 opaque
paint M cart 20 3 150 6 151 opaque
paint M cart 20 9 150 10 151 opaque
paint M cart 20 18 150 20 151 opaque
paint M cart 20 21 150 27 151 opaque
paint M cart 20 3 151 6 152 opaque
paint M cart 20 9 151 10 152 opaque
paint M cart 20 17 151 21 152 opaque
paint M cart 20 22 151 25 152 opaque
paint M cart 20 4 152 7 153 opaque
paint M cart 20 9 152 11 153 opaque
paint M cart 20 16 152 21 153 opaque
paint M cart 20 22 152 25 153 opaque
paint M cart 20 4 153 7 154 opaque
paint M cart 20 9 153 12 154 opaque
paint M cart 20 14 153 17 154 opaque
paint M cart 20 20 153 22 154 opaque
paint M cart 20 23 153 26 154 opaque
paint M cart 20 5 154 8 155 opaque
paint M cart 20 10 154 16 155 opaque
paint M cart 20 17 154 19 155 opaque
paint M cart 20 21 154 22 155 opaque
paint M cart 20 23 154 27 155 opaque
paint M cart 20 5 155 9 156 opaque
paint M cart 20 11 155 15 156 opaque
paint M cart 20 16 155 19 156 opaque
paint M cart 20 21 155 23 156 opaque
paint M cart 20 24 155 27 156 opaque
paint M cart 20 6 156 10 157 opaque
paint M cart 20 15 156 20 157 opaque
paint M cart 20 22 156 23 157 opaque
paint M cart 20 24 156 27 157 opaque
paint M cart 20 7 157 20 158 opaque
paint M cart 20 24 157 27 158 opaque
paint M cart 20 8 158 21 159 opaque
paint M cart 20 23 158 26 159 opaque
paint M cart 20 10 159 15 160 opaque
paint M cart 20 18 159 26 160 opaque
paint M cart 20 19 160 25 161 opaque
paint M cart 20 21 161 23 162 opaque

# --- Font, HUD and menus (bank 21) ---
paint 8 cart 21 16 0 256 256 opaque
# FROGGER watermark behind the menus.
# (two rectangles, kept off the game.com splash image above and left of it)
paint 9 cart 21 95 150 140 256 opaque
paint 9 cart 21 40 200 95 256 opaque
# Spinning frog cursor and menu frog.
paint F cart 21 24 205 56 256 solid
paint F cart 21 0 240 16 256 solid
# Font: letters, then digits (score red, as in the arcade), frog life icon.
paint 6 cart 21 0 0 16 240
paint 7 cart 21 8 0 16 80
paint F cart 21 8 80 16 88 solid
# HUD backdrop and time bar: kernel full-screen clear.
fill 5 kernel 010000 160 200

# --- Menu headings and Press (A) (bank 22) ---
paint 8 cart 22 0 0 256 256 opaque
paint A cart 22 0 0 190 256 solid
paint F cart 22 190 0 210 256 solid

# --- Credits (banks 23, 24) ---
paint 8 cart 23,24 0 0 160 200 opaque

# --- Frog and creatures (bank 25) ---
paint F cart 25 0 0 32 100 solid
paint Q cart 25 16 0 32 33 solid
paint I cart 25 16 33 32 48 solid
paint K cart 25 0 97 16 143
paint S cart 25 0 143 16 160 solid
paint F cart 25 0 160 16 222 solid
paint C cart 25 0 222 32 256 solid
paint N cart 25 16 95 32 190 solid
paint N cart 25 150 0 180 100 solid
paint O cart 25 16 190 32 207 solid
paint G cart 25 16 207 32 225 solid

# --- Home row and verges (bank 26) ---
paint 4 cart 26 48 0 256 256 opaque
paint 3 cart 26 0 0 48 256 opaque

# --- Lanes: ground first ---
paint 1 cart 28,29 0 0 256 256 opaque
paint 2 cart 27 0 0 256 256 opaque
paint 2 cart 2A,2B 0 0 256 256 opaque
paint 2 cart 2C 0 0 256 256 opaque


# trucks
paint T cart 29 2 1 14 30 solid
paint T cart 29 2 97 14 126 solid
paint T cart 29 18 1 30 30 solid
paint T cart 29 18 73 30 102 solid
paint T cart 29 18 137 30 166 solid
paint T cart 29 18 201 30 230 solid
paint T cart 28 0 17 32 48 solid
paint T cart 28 0 89 48 136 solid
paint T cart 28 0 201 16 232 solid
paint T cart 28 32 1 96 72 solid
paint T cart 28 32 89 80 224 solid
paint T cart 28 64 177 96 232 solid
paint T cart 28 84 19 85 52 solid
paint T cart 28 84 187 85 220 solid
paint T cart 28 96 225 112 256 solid
paint T cart 28 160 201 176 232 solid
paint T cart 28 196 171 197 204 solid

# yellow cars
paint Y cart 29 34 0 46 17 solid
paint Y cart 29 34 88 46 105 solid
paint Y cart 29 34 176 46 193 solid
paint Y cart 28 97 144 111 168 solid
paint Y cart 28 113 160 127 184 solid
paint Y cart 28 161 8 175 32 solid
paint Y cart 28 161 152 175 176 solid
paint Y cart 28 177 216 191 240 solid
paint Y cart 28 241 24 255 48 solid
paint Y cart 28 241 208 255 232 solid

# pink cars
paint P cart 29 50 0 62 17 solid
paint P cart 29 50 56 62 73 solid
paint P cart 29 50 112 62 129 solid
paint P cart 29 50 168 62 185 solid
paint P cart 29 50 224 62 241 solid
paint P cart 29 66 0 78 17 solid
paint P cart 29 66 40 78 57 solid
paint P cart 29 66 80 78 97 solid
paint P cart 29 66 120 78 137 solid
paint P cart 29 66 160 78 177 solid
paint P cart 29 66 200 78 217 solid
paint P cart 28 113 80 127 104 solid
paint P cart 28 209 64 223 88 solid
paint P cart 28 209 167 223 193 solid
paint P cart 28 225 39 239 65 solid

# bulldozers
paint B cart 29 81 40 95 56 solid
paint B cart 29 81 96 95 112 solid
paint B cart 29 81 152 95 168 solid
paint B cart 29 81 208 95 224 solid
paint B cart 29 86 48 90 53 solid
paint B cart 29 86 104 90 109 solid
paint B cart 29 86 160 90 165 solid
paint B cart 29 86 216 90 221 solid
paint B cart 29 97 32 111 48 solid
paint B cart 29 97 80 111 96 solid
paint B cart 29 97 128 111 144 solid
paint B cart 29 97 176 111 192 solid
paint B cart 29 97 224 111 240 solid
paint B cart 29 102 40 106 45 solid
paint B cart 29 102 88 106 93 solid
paint B cart 29 102 136 106 141 solid
paint B cart 29 102 184 106 189 solid
paint B cart 29 102 232 106 237 solid

# race cars
paint R cart 29 112 199 128 216 solid
paint R cart 29 112 239 256 256 solid
paint R cart 29 118 204 122 208 solid
paint R cart 29 118 244 122 248 solid
paint R cart 29 128 167 144 184 solid
paint R cart 29 134 172 138 176 solid
paint R cart 29 134 244 138 248 solid
paint R cart 29 144 143 160 160 solid
paint R cart 29 144 191 160 208 solid
paint R cart 29 150 148 154 152 solid
paint R cart 29 150 196 154 200 solid
paint R cart 29 150 244 154 248 solid
paint R cart 29 160 111 192 128 solid
paint R cart 29 166 116 170 120 solid
paint R cart 29 166 244 170 248 solid
paint R cart 29 176 47 192 64 solid
paint R cart 29 176 175 192 192 solid
paint R cart 29 182 52 186 56 solid
paint R cart 29 182 116 186 120 solid
paint R cart 29 182 180 186 184 solid
paint R cart 29 182 244 186 248 solid
paint R cart 29 192 167 208 184 solid
paint R cart 29 198 172 202 176 solid
paint R cart 29 198 244 202 248 solid
paint R cart 29 208 143 224 160 solid
paint R cart 29 208 191 224 208 solid
paint R cart 29 214 148 218 152 solid
paint R cart 29 214 196 218 200 solid
paint R cart 29 214 244 218 248 solid
paint R cart 29 224 111 256 128 solid
paint R cart 29 230 116 234 120 solid
paint R cart 29 230 244 234 248 solid
paint R cart 29 240 47 256 64 solid
paint R cart 29 240 175 256 192 solid
paint R cart 29 246 52 250 56 solid
paint R cart 29 246 116 250 120 solid
paint R cart 29 246 180 250 184 solid
paint R cart 29 246 244 250 248 solid

# red cars
paint X cart 28 113 0 127 26 solid
paint X cart 28 129 31 143 57 solid
paint X cart 28 129 183 143 209 solid
paint X cart 28 177 151 191 177 solid
paint X cart 28 209 15 223 41 solid

# blue cars
paint V cart 28 129 64 143 88 solid
paint V cart 28 129 152 143 176 solid
paint V cart 28 145 24 159 48 solid
paint V cart 28 145 136 159 160 solid
paint V cart 28 177 0 191 24 solid
paint V cart 28 193 24 207 48 solid
paint V cart 28 193 96 207 120 solid
paint V cart 28 225 168 239 192 solid

# teal cars
paint Z cart 28 81 104 96 128 solid
paint Z cart 28 97 64 112 88 solid
paint Z cart 28 161 80 176 104 solid
paint Z cart 28 241 80 256 104 solid
paint Z cart 28 241 152 256 176 solid

# buses
paint J cart 28 145 72 159 112 solid
paint J cart 28 177 64 191 104 solid
paint J cart 28 192 161 208 208 solid

# logs
paint L cart 27 2 0 14 64 solid
paint L cart 27 2 128 14 192 solid
paint L cart 27 18 0 30 64 solid
paint L cart 27 18 128 30 192 solid
paint L cart 27 34 32 46 136 solid
paint L cart 27 50 32 62 136 solid
paint L cart 27 66 32 78 136 solid
paint L cart 27 82 0 94 64 solid
paint L cart 27 82 128 94 192 solid
paint L cart 27 194 120 206 176 solid
paint L cart 27 210 120 222 176 solid
paint L cart 27 226 120 238 176 solid
paint L cart 27 242 120 254 176 solid
paint L cart 2A 194 200 206 232 solid
paint L cart 2A 210 200 222 232 solid
paint L cart 2A 226 0 238 48 solid
paint L cart 2A 226 136 238 184 solid
paint L cart 2A 242 0 254 48 solid
paint L cart 2A 242 136 254 184 solid
paint L cart 2C 2 0 14 64 solid
paint L cart 2C 2 128 14 192 solid
paint L cart 2C 18 0 30 56 solid
paint L cart 2C 18 128 30 184 solid
paint L cart 2C 34 0 46 56 solid
paint L cart 2C 50 0 62 56 solid
paint L cart 2C 66 0 78 48 solid
paint L cart 2C 66 176 78 224 solid
paint L cart 2C 82 0 94 48 solid
paint L cart 2C 82 176 94 224 solid
paint L cart 2C 98 0 110 48 solid
paint L cart 2C 98 176 110 224 solid
paint L cart 2C 114 0 126 64 solid
paint L cart 2C 130 0 142 64 solid
paint L cart 2C 146 0 158 64 solid
paint L cart 2C 162 0 174 40 solid
paint L cart 2C 162 136 174 168 solid
paint L cart 2C 162 192 174 232 solid
paint L cart 2C 178 0 190 40 solid
paint L cart 2C 178 136 190 168 solid
paint L cart 2C 178 192 190 232 solid
paint L cart 2C 194 64 206 112 solid
paint L cart 2C 194 200 206 248 solid
paint L cart 2C 210 0 222 40 solid
paint L cart 2C 210 128 222 168 solid
paint L cart 2C 226 0 238 32 solid
paint L cart 2C 226 64 238 96 solid
paint L cart 2C 226 128 238 160 solid
paint L cart 2C 226 192 238 224 solid
paint L cart 2B 210 88 222 120 solid
paint L cart 2B 210 208 222 240 solid
paint L cart 2B 226 8 238 56 solid
paint L cart 2B 226 144 238 192 solid

# crocodiles
paint C cart 27 196 0 224 47 solid
paint C cart 27 228 0 256 47 solid
paint C cart 2A 196 73 224 120 solid
paint C cart 2A 228 73 256 120 solid
paint C cart 2A 228 193 256 240 solid
paint C cart 2C 36 129 64 176 solid
paint C cart 2C 65 82 78 143 solid
paint C cart 2C 82 81 94 143 solid
paint C cart 2C 96 82 110 143 solid
paint C cart 2C 113 130 126 191 solid
paint C cart 2C 130 129 142 191 solid
paint C cart 2C 144 130 158 191 solid
paint C cart 2C 164 65 192 112 solid
paint C cart 2C 242 0 254 24 solid
paint C cart 2C 242 64 254 88 solid
paint C cart 2C 242 128 254 152 solid
paint C cart 2C 242 192 254 216 solid

# turtles (and diving turtles)
paint U cart 27 130 0 141 14 solid
paint U cart 27 130 16 141 30 solid
paint U cart 27 130 48 141 62 solid
paint U cart 27 130 64 141 78 solid
paint U cart 27 130 96 141 110 solid
paint U cart 27 130 112 141 126 solid
paint U cart 27 130 144 141 158 solid
paint U cart 27 130 160 141 174 solid
paint U cart 27 130 176 141 190 solid
paint U cart 27 130 208 141 222 solid
paint U cart 27 130 224 141 238 solid
paint U cart 27 145 48 158 62 solid
paint U cart 27 145 64 158 78 solid
paint U cart 27 145 144 158 158 solid
paint U cart 27 145 160 158 174 solid
paint U cart 27 145 176 158 190 solid
paint U cart 27 148 4 154 12 solid
paint U cart 27 148 20 154 28 solid
paint U cart 27 148 100 154 108 solid
paint U cart 27 148 116 154 124 solid
paint U cart 27 148 212 154 220 solid
paint U cart 27 148 228 154 236 solid
paint U cart 27 161 48 174 63 solid
paint U cart 27 161 64 174 79 solid
paint U cart 27 161 144 174 159 solid
paint U cart 27 161 160 174 175 solid
paint U cart 27 161 176 174 191 solid
paint U cart 27 178 48 189 62 solid
paint U cart 27 178 64 189 78 solid
paint U cart 27 178 144 189 158 solid
paint U cart 27 178 160 189 174 solid
paint U cart 27 178 176 189 190 solid
paint U cart 2A 2 0 13 14 solid
paint U cart 2A 2 16 13 30 solid
paint U cart 2A 2 32 13 46 solid
paint U cart 2A 2 88 13 102 solid
paint U cart 2A 2 104 13 118 solid
paint U cart 2A 2 120 13 134 solid
paint U cart 2A 2 176 13 190 solid
paint U cart 2A 2 192 13 206 solid
paint U cart 2A 2 208 13 222 solid
paint U cart 2A 17 0 30 14 solid
paint U cart 2A 17 16 30 30 solid
paint U cart 2A 17 32 30 46 solid
paint U cart 2A 17 176 30 190 solid
paint U cart 2A 17 192 30 206 solid
paint U cart 2A 17 208 30 222 solid
paint U cart 2A 20 92 26 100 solid
paint U cart 2A 20 108 26 116 solid
paint U cart 2A 20 124 26 132 solid
paint U cart 2A 33 0 46 15 solid
paint U cart 2A 33 16 46 31 solid
paint U cart 2A 33 32 46 47 solid
paint U cart 2A 33 176 46 191 solid
paint U cart 2A 33 192 46 207 solid
paint U cart 2A 33 208 46 223 solid
paint U cart 2A 50 0 61 14 solid
paint U cart 2A 50 16 61 30 solid
paint U cart 2A 50 32 61 46 solid
paint U cart 2A 50 176 61 190 solid
paint U cart 2A 50 192 61 206 solid
paint U cart 2A 50 208 61 222 solid
paint U cart 2A 65 0 78 14 solid
paint U cart 2A 65 16 78 30 solid
paint U cart 2A 65 32 78 46 solid
paint U cart 2A 65 176 78 190 solid
paint U cart 2A 65 192 78 206 solid
paint U cart 2A 65 208 78 222 solid
paint U cart 2A 81 0 94 15 solid
paint U cart 2A 81 16 94 31 solid
paint U cart 2A 81 32 94 47 solid
paint U cart 2A 81 176 94 191 solid
paint U cart 2A 81 192 94 207 solid
paint U cart 2A 81 208 94 223 solid
paint U cart 2A 84 92 90 100 solid
paint U cart 2A 84 108 90 116 solid
paint U cart 2A 84 124 90 132 solid
paint U cart 2A 98 0 109 14 solid
paint U cart 2A 98 16 109 30 solid
paint U cart 2A 98 48 109 62 solid
paint U cart 2A 98 64 109 78 solid
paint U cart 2A 98 96 109 110 solid
paint U cart 2A 98 112 109 126 solid
paint U cart 2A 98 144 109 158 solid
paint U cart 2A 98 160 109 174 solid
paint U cart 2A 98 200 109 214 solid
paint U cart 2A 98 216 109 230 solid
paint U cart 2A 113 0 126 14 solid
paint U cart 2A 113 16 126 30 solid
paint U cart 2A 113 96 126 110 solid
paint U cart 2A 113 112 126 126 solid
paint U cart 2A 113 200 126 214 solid
paint U cart 2A 113 216 126 230 solid
paint U cart 2A 116 52 122 60 solid
paint U cart 2A 116 68 122 76 solid
paint U cart 2A 116 148 122 156 solid
paint U cart 2A 116 164 122 172 solid
paint U cart 2A 129 0 142 15 solid
paint U cart 2A 129 16 142 31 solid
paint U cart 2A 129 96 142 111 solid
paint U cart 2A 129 112 142 127 solid
paint U cart 2A 129 200 142 215 solid
paint U cart 2A 129 216 142 231 solid
paint U cart 2A 146 0 157 14 solid
paint U cart 2A 146 16 157 30 solid
paint U cart 2A 146 96 157 110 solid
paint U cart 2A 146 112 157 126 solid
paint U cart 2A 146 200 157 214 solid
paint U cart 2A 146 216 157 230 solid
paint U cart 2A 161 0 174 14 solid
paint U cart 2A 161 16 174 30 solid
paint U cart 2A 161 96 174 110 solid
paint U cart 2A 161 112 174 126 solid
paint U cart 2A 161 200 174 214 solid
paint U cart 2A 161 216 174 230 solid
paint U cart 2A 177 0 190 15 solid
paint U cart 2A 177 16 190 31 solid
paint U cart 2A 177 96 190 111 solid
paint U cart 2A 177 112 190 127 solid
paint U cart 2A 177 200 190 215 solid
paint U cart 2A 177 216 190 231 solid
paint U cart 2A 180 52 186 60 solid
paint U cart 2A 180 68 186 76 solid
paint U cart 2A 180 148 186 156 solid
paint U cart 2A 180 164 186 172 solid
paint U cart 2B 2 0 13 14 solid
paint U cart 2B 2 16 13 30 solid
paint U cart 2B 2 48 13 62 solid
paint U cart 2B 2 64 13 78 solid
paint U cart 2B 2 96 13 110 solid
paint U cart 2B 2 112 13 126 solid
paint U cart 2B 2 144 13 158 solid
paint U cart 2B 2 160 13 174 solid
paint U cart 2B 2 176 13 190 solid
paint U cart 2B 2 208 13 222 solid
paint U cart 2B 2 224 13 238 solid
paint U cart 2B 17 48 30 62 solid
paint U cart 2B 17 64 30 78 solid
paint U cart 2B 17 144 30 158 solid
paint U cart 2B 17 160 30 174 solid
paint U cart 2B 17 176 30 190 solid
paint U cart 2B 20 4 26 12 solid
paint U cart 2B 20 20 26 28 solid
paint U cart 2B 20 100 26 108 solid
paint U cart 2B 20 116 26 124 solid
paint U cart 2B 20 212 26 220 solid
paint U cart 2B 20 228 26 236 solid
paint U cart 2B 33 48 46 63 solid
paint U cart 2B 33 64 46 79 solid
paint U cart 2B 33 144 46 159 solid
paint U cart 2B 33 160 46 175 solid
paint U cart 2B 33 176 46 191 solid
paint U cart 2B 50 48 61 62 solid
paint U cart 2B 50 64 61 78 solid
paint U cart 2B 50 144 61 158 solid
paint U cart 2B 50 160 61 174 solid
paint U cart 2B 50 176 61 190 solid
paint U cart 2B 66 0 77 14 solid
paint U cart 2B 66 16 77 30 solid
paint U cart 2B 66 48 77 62 solid
paint U cart 2B 66 64 77 78 solid
paint U cart 2B 66 96 77 110 solid
paint U cart 2B 66 112 77 126 solid
paint U cart 2B 66 144 77 158 solid
paint U cart 2B 66 160 77 174 solid
paint U cart 2B 66 176 77 190 solid
paint U cart 2B 66 208 77 222 solid
paint U cart 2B 66 224 77 238 solid
paint U cart 2B 81 0 94 14 solid
paint U cart 2B 81 16 94 30 solid
paint U cart 2B 81 96 94 110 solid
paint U cart 2B 81 112 94 126 solid
paint U cart 2B 81 208 94 222 solid
paint U cart 2B 81 224 94 238 solid
paint U cart 2B 84 52 90 60 solid
paint U cart 2B 84 68 90 76 solid
paint U cart 2B 84 148 90 156 solid
paint U cart 2B 84 164 90 172 solid
paint U cart 2B 84 180 90 188 solid
paint U cart 2B 97 0 110 15 solid
paint U cart 2B 97 16 110 31 solid
paint U cart 2B 97 96 110 111 solid
paint U cart 2B 97 112 110 127 solid
paint U cart 2B 97 208 110 223 solid
paint U cart 2B 97 224 110 239 solid
paint U cart 2B 114 0 125 14 solid
paint U cart 2B 114 16 125 30 solid
paint U cart 2B 114 96 125 110 solid
paint U cart 2B 114 112 125 126 solid
paint U cart 2B 114 208 125 222 solid
paint U cart 2B 114 224 125 238 solid
paint U cart 2B 194 105 205 117 solid
paint U cart 2B 194 225 205 237 solid
paint U cart 2B 195 90 206 102 solid
paint U cart 2B 195 210 206 222 solid
paint U cart 2B 226 105 237 117 solid
paint U cart 2B 227 90 238 102 solid
paint U cart 2B 242 89 253 101 solid
paint U cart 2B 243 74 254 86 solid

# lily pads
paint W cart 2A 194 33 205 45 solid
paint W cart 2A 194 169 205 181 solid
paint W cart 2A 195 2 206 15 solid
paint W cart 2A 195 18 206 30 solid
paint W cart 2A 195 138 206 151 solid
paint W cart 2A 195 154 206 166 solid
paint W cart 2A 210 33 221 45 solid
paint W cart 2A 210 169 221 181 solid
paint W cart 2A 211 2 222 15 solid
paint W cart 2A 211 18 222 30 solid
paint W cart 2A 211 138 222 151 solid
paint W cart 2A 211 154 222 166 solid
paint W cart 2B 194 41 205 53 solid
paint W cart 2B 194 177 205 189 solid
paint W cart 2B 195 10 206 23 solid
paint W cart 2B 195 26 206 38 solid
paint W cart 2B 195 146 206 159 solid
paint W cart 2B 195 162 206 174 solid
paint W cart 2B 210 41 221 53 solid
paint W cart 2B 210 177 221 189 solid
paint W cart 2B 211 10 222 23 solid
paint W cart 2B 211 26 222 38 solid
paint W cart 2B 211 146 222 159 solid
paint W cart 2B 211 162 222 174 solid
paint W cart 2B 242 217 253 229 solid
paint W cart 2B 243 10 254 23 solid
paint W cart 2B 243 26 254 38 solid
paint W cart 2B 243 138 254 151 solid
paint W cart 2B 243 154 254 166 solid
paint W cart 2B 243 202 254 214 solid
