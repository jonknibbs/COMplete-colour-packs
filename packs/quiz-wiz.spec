# Quiz Wiz - Cyber Trivia colour pack source. Build with:
#   python tools/colourize/colourize.py build --rom <Quiz Wiz.tgc> --kernel <external BIOS> \
#       packs/quiz-wiz.spec -o packs/quiz-wiz.gcpack
# Coordinates are in each 16 KiB bank's 256x256 artwork sheet; see tools/colourize/README.md.
# Sheet x is screen y and sheet y is screen x.
#
# A "cyber" look: questions in white on deep purple with yellow and magenta
# bars, the Quiz Wiz book-cover collage in pop-art colours, a purple title oval
# with yellow lettering, teal buttons and pink headings.
# Ramp colours run from LCD pen 0 (darkest) to pen 4 (lightest). Art pixel values
# 3, 2, 1 and 0 show as pens 0, 2 (or 1), 3 and 4.
#
# Art layout: 01-08 (pairs of identical detail planes) and 0A, 0B: cartoon
# animations. 07 x 140-236 y 109+ and 09 x 170-240: buttons. 09 x 0-160: book
# collage backdrop, y 200+: category buttons. 0C, 0D x 74-198: title oval.
# 0C x 208+ and 0E x 160+: headings and option rows. 0E x 0-160: question
# screen frame. Kernel: screen clear and the BIOS font used for questions.
cart 0E018F6A 100000
name Quiz Wiz - Cyber Trivia

# Question screen
ramp 1 screen 255,220,60 200,60,190 200,60,190 90,40,150 25,10,55
ramp 2 font 245,245,255 150,220,255 150,220,255 90,60,160 25,10,55
ramp Q frame 255,220,60 200,60,190 200,60,190 90,40,150 25,10,55
# Menus
ramp C collage 20,20,80 220,50,90 220,50,90 250,200,50 80,200,230
ramp K category 20,20,80 240,120,30 240,120,30 250,210,60 255,255,240
ramp B button 20,10,40 0,150,190 0,150,190 100,220,240 240,250,255
ramp H heading 40,0,80 200,60,190 200,60,190 240,130,230 255,205,250
ramp L logo 40,0,90 150,60,200 150,60,200 120,220,255 255,240,80
ramp A cartoon 30,20,40 60,90,200 60,90,200 230,170,130 255,240,220
# Copyright screen (kernel writer): yellow text on the question screen's deep purple
ramp W copyright 255,220,60 200,60,190 200,60,190 90,40,150 25,10,55

# --- Kernel: screen clear and BIOS font ---
fill 1 kernel 010000 160 200
fill 2 kernel 018000 256 256

# --- Cartoon animations ---
paint A cart 01,02,03,04,05,06,08 0 0 256 256
paint A cart 07 0 0 236 200
paint A cart 0A,0B 0 0 256 256

# --- Buttons ---
paint B cart 07 140 109 236 256 opaque
paint B cart 09 170 0 240 120 opaque
# FOR-WARD button on HOW MANY PLAYERS
paint B cart 09 168 120 240 180 opaque
paint H cart 09 240 0 256 180 opaque

# --- Collage and categories (09) ---
paint C cart 09 0 0 160 200 opaque
paint K cart 09 0 200 160 256 opaque

# --- Title oval (0C, 0D) ---
paint L cart 0C,0D 74 0 198 162

# --- Headings and option rows ---
paint H cart 0C 208 0 256 160 opaque
paint H cart 0E 160 0 256 200 opaque

# --- Question screen frame (0E) ---
paint Q cart 0E 0 0 160 200 opaque

# --- Copyright screen, drawn by the kernel routine at 00BC17 ---
writer kernel 00BC17 W
