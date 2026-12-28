# Changelog

## v0.1.5

Two Duke Nukem 3D fixes, still for COMplete v0.1.0 or later. The other 22
packs are unchanged.

- Duke Nukem 3D: the lower half of the menu's 3D is orange like the rest of
  the logo instead of steel grey.
- Duke Nukem 3D: no grey patch at the foot of a wall where it meets the side
  wall. The floor colour started a few rows too high on ten wall pieces, most
  visibly on Shrapnel City's brick.

### Known issues

- The issues listed under v0.1.4 and v0.1.3 remain.

## v0.1.4

Three packs fixed after a review of their title screens and Duke Nukem 3D's
doors, still for COMplete v0.1.0 or later. The other 20 are unchanged.

- Duke Nukem 3D: doors keep one colour as Duke walks up to them. The panel
  door was steel close up and far away but wood-brown in between, and the
  glass doors turned steel grey at a distance.
- Duke Nukem 3D: on the title, Duke has blond hair, a red tank top and blue
  jeans, and his arms have the same skin colour as the rest of him.
- Wheel of Fortune 1 and 2: on the copyright title, the logo's highlights are
  pale gold instead of the backdrop's navy, and the backdrop is one navy
  without an edge through the bottom of FORTUNE.
- Wheel of Fortune 2: on the main title, the rays behind the logo are purple
  like the rest of the sunburst instead of orange, and the logo has a cream
  halo.
- Both Wheel of Fortune scenarios now check their title screens.
- `colourize.py`: `paint ... outlined` colours only shapes drawn with a dark
  outline (a logo drawn into its backdrop), and banks joined with `+` are
  treated as one picture cut into strips.

### Known issues

- The issues listed under v0.1.3 remain.
- The Duke Nukem 3D scenarios, three Fighters MegaMix scenarios and one
  `internet-colour` frame no longer match their recorded frames on COMplete's
  development build, with or without these changes. They are to be
  re-blessed once that version is released.

## v0.1.3

Four packs recoloured, still for COMplete v0.1.0 or later. The other 19 are
unchanged.

- Castlevania: Symphony of the Night: recoloured after the PlayStation game,
  with a lavender-on-red title, a throne room of red curtains and carpeted
  stairs, a red-draped Entrance hall with garden windows, grey rock, orange
  mermen, and Alucard in black with a red-lined cape and silver hair.
- Duke Nukem 3D: each enemy type keeps its colours in every frame, each wall
  texture has one colour with separate floors, and doors, crates, signs and
  furniture are coloured.
- Fighters MegaMix: each of the 12 fighters has their own costume and skin
  colours in fights, portraits and menus, and the later stages have their own
  backdrop colours. The ring ropes are red and navy.
- Resident Evil 2: recoloured after the original game. Leon, the zombies and
  each monster have their own colours, and rooms are coloured by material.
  The orange zombie frame, blue portrait and red box behind the sound dialog
  are fixed.
- New scenarios for Duke Nukem 3D (two), Fighters MegaMix and Resident Evil 2.
- `tools/review.py` and `tools/screenshots.py` find cartridges by CRC-32 too.
- Scenarios name their cartridge by the CRC-32 of its file
  (`cart = "8B4A63F9"  # Sonic Jam ...`) instead of its file name, so a
  renamed dump still runs. They need COMplete v0.2.2 or later.

### Known issues

- Resident Evil 2: blue and olive patches show briefly as the screen fades
  after a death.
- Duke Nukem 3D: pig cops lose their blue during the white damage flash.
- Not yet seen in play: Resident Evil 2 beyond its first streets, Castlevania
  beyond the lower room, Duke Nukem 3D's rocket launcher, and four of Fighters
  MegaMix's win portraits.
- Sonic Jam: both issues listed under v0.1.2 remain.

## v0.1.2

One pack fix, still for COMplete v0.1.0 or later; checked on v0.2.1.

- Centipede: the title's game.com logo is coloured letter by letter, with no
  lilac box around it, and the title's corners and borders now match on
  both sides.
- The colour scenarios moved here from the emulator (`tests/scenarios/`), so
  a pack change and its new test hashes are in the same repository.
  `tools/check.py` runs them; it needs COMplete v0.2.0 or later.
- `tools/screenshots.py` re-renders the README screenshots with the current
  packs. Castlevania, The Lost World and Scrabble's screenshots are updated.
- `tools/review.py` gives each scenario a verdict (`same`, `new`, `pack`,
  `drift` or `look`) against recorded baselines and an accept list, so a
  review needs no images unless something got worse.
- Five scenarios have new frame hashes for COMplete v0.2.1 (Fighters MegaMix,
  Henry and three Mortal Kombat Trilogy stages), which plays those games
  slightly differently; their colours are unchanged.

### Known issues

- Sonic Jam: the character-select arrows show inside green boxes, because
  they share artwork with the Emerald Hill slope.
- Sonic Jam: for a few frames of the title intro, the screen is navy above
  line 124 and black below it.

## v0.1.1

Fixes from a frame-by-frame visual review of every pack, still for COMplete
v0.1.0 or later. No new packs; 14 of the 23 change.

- CastleVania: Symphony of the Night (Prototype): the splash and Konami
  copyright are white like the LCD, with no white boxes around the logo;
  menu buttons, story drop capitals, room caption and HUD digits coloured.
- Fighters MegaMix: the attract roll's backdrop matches the title's sky blue,
  so no tinted boxes show behind the fighters.
- Frogger: the crocodile jaws and FROGGER logo are traced cleanly; the logo
  halo is darker.
- Indy 500: the car colours no longer spill onto lettering and smoke.
- Lights Out and Quiz Wiz - Cyber Trivia: the copyright screen is coloured.
- The Lost World: Jurassic Park: the trail and nest backdrops are coloured,
  and the character-select portraits no longer show as tinted boxes.
- Monopoly: the title's four logo copies match (no flashing red blocks); the
  fly-in background, Chance card and a property deed are fixed.
- Scrabble: the board's lower half matches its upper half, including the
  centre double-word square; the pause menu's corners are parchment.
- Mortal Kombat Trilogy, Resident Evil 2, Tiger Casino and Williams Arcade
  Classics: assorted smaller fixes.
- `tools/review.py` replays the colour scenarios and writes a visual review
  page: each frame as LCD and in colour, with maps of uncoloured pixels and
  colour seams.

## v0.1.0

The first release: a colour pack for every Game.com cartridge, for COMplete
v0.1.0 or later.

- 23 packs: Batman and Robin, CastleVania: Symphony of the Night (Prototype),
  Centipede, Duke Nukem 3D, Fighters MegaMix, Frogger, Game.com Internet,
  Henry, Indy 500, Jeopardy!, Lights Out, The Lost World: Jurassic Park,
  Monopoly, Mortal Kombat Trilogy, Quiz Wiz - Cyber Trivia, Resident Evil 2,
  Scrabble, Sonic Jam, Tiger Casino, Tiger Web Link, Wheel of Fortune,
  Wheel of Fortune 2 and Williams Arcade Classics.
- Each colours at least 95 % of every screen checked by the emulator's colour
  scenarios.
- The release zip names each pack by its cartridge CRC, so extracting it into
  COMplete's `colour-packs` folder installs them all.
- `tools/colourize` builds packs from specs and headless runs;
  `tools/validate.py` checks pack structure.
