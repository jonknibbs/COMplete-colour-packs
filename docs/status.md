# Pack status (development notes)

Working notes on how the packs were made and checked. Release notes are in
[CHANGELOG.md](../CHANGELOG.md). Paths such as `Roms/` are in the emulator's
checkout; the colour scenarios are in this repository's `tests/scenarios/`
(moved from the emulator on 2026-12-09, bar the few it keeps).

Rollout decided 2026-12-05: every cart gets a pack, palettes faithful to box
art. Done bar: >=95 % coloured per captured scene, no false colours on sprites,
a blessed `tests/scenarios/<game>-colour.toml`.

## Done (23 packs in `packs/`)

- Earlier packs: Centipede, Frogger, Jeopardy!, Lights Out, Quiz Wiz, Sonic Jam,
  Wheel of Fortune, Wheel of Fortune 2.
- Batch 1: Monopoly, Scrabble, Tiger Casino, Williams Arcade Classics.
- Batch 2: Batman and Robin, Henry, Indy 500, Duke Nukem 3D.
- Batch 3: Mortal Kombat Trilogy, Fighters MegaMix, Resident Evil 2, Lost World,
  Castlevania SotN prototype (no box art; uses SotN's own look).
- Batch 5: Frogger got a colour scenario; all older packs re-checked at >=95 %
  except one Jeopardy! board frame (94.4 %), fixed 2026-12-06 (now 100 %,
  scenario `jeopardy-colour`).
- Batch 4 (2026-12-06): Game.com Internet and Tiger Web Link, 100 % on every
  screen reached (scenarios `internet-colour`, `web-link-colour`, which also
  check `rgba_hash`). Both are mostly one image from kernel writer `00BC17`;
  their BIOS-menu frames are never pack-coloured.
- BIOS colouring: separate enhancement (`gc_enhance::bios_colour`,
  the emulator's [BIOS colour plan](https://github.com/jonknibbs/COMplete/blob/main/emulator/docs/bios-colour-plan.md)), scenarios `bios-colour*`.
- Tooling: `colourize.py` takes `writer` lines in specs and has a `check`
  command; `run --tags` reports coverage against the loaded pack.
- Visual review 2026-12-09: Centipede and Sonic Jam had their first one
  (scenarios `centipede-colour`, `centipede-updated-colour`, `sonic-jam-colour`).
  Centipede's title boxes are fixed (released in v0.1.2). Sonic Jam has two
  open issues: the character-select arrows show in green boxes (artwork shared
  with the Emerald Hill slope; see the colourizer README), and the title intro
  is navy above screen line 124 and black below it for a few frames. Its pack
  is Colourizer-edited, so that one is a fix in the desktop Colourizer.

- Review 2026-12-28 of Duke Nukem 3D and both Wheel of Fortune packs: titles
  recoloured, and Duke's doors given one colour at every distance. Every door
  of all 15 levels was rendered at its three distances (close, middle, far:
  three separate artworks per door type) by freezing `$C0`, `$C2`, `$C4` (lane)
  and `$C6` (depth); only the panel door (type `01`) and the glass doors (type
  `00`) changed colour. The Wheel of Fortune scenarios now check the titles.

## Remaining

Nothing. The rollout is complete and every pack meets the >=95 % bar on its checked
screens. Both known Sonic Jam dumps are byte-identical (CRC32 `8B4A63F9`), so
`sonic-jam.gcpack` covers either.

## Repository

The repository was made public on 2026-12-17, with `docs/social-preview.png`
as its social preview. Its history was squashed into one commit that day
(older commits named the original ROM dump files) and the repository
re-created, so only the v0.1.2 release remains on GitHub;
[CHANGELOG.md](../CHANGELOG.md) still describes v0.1.0 and v0.1.1.

The social preview can only be set on a public repository (or a private one
that already had an image): **Settings → General → Social preview**, below
"Template repository".

## Follow-ups

- Optional: fix Sonic Jam's two open issues (above) in the desktop Colourizer.
- The three Duke Nukem 3D scenarios and three Fighters MegaMix ones
  (`-colour`, `-fight-colour`, `-stages-colour`) fail on the emulator's
  development build for the same reason as `internet-colour` below (pen hashes
  differ with no pack loaded); re-bless them with it. The Duke README
  screenshot waits on that too.
- `internet-colour` frame 2250 has a new hash on the v0.2.6 development build
  (`drift`, colours fine); re-bless it once that version is released.

## Known traps

- Games that start a screen with a full-screen opaque blit reusing the last
  source address leave patchwork backgrounds; find with `run --origin-at` /
  `--blit-log`, fix with opaque paints and a shared black pen 0.
- Packs edited in the desktop Colourizer are the source of truth;
  `colourize.py check` shows which specs still rebuild their pack exactly.
- Resident Evil 2 never shows pen 3, and its rooms and figures are listed in ROM
  tables (see its spec header). Only its first streets, menus and death screen
  were checked in play after the 2026-12-24 recolour; the rest was checked in an
  offline render.
- Castlevania never shows pen 3 either, and its pens 1 and 2 are different tones:
  give them different colours.
- Fighters MegaMix's fight sprites are painted cel by cel from the ROM's tables at
  044000 and 048000; those spec lines are machine-made.
- Any Duke Nukem 3D room can be reached by freezing `$C0` (level) and `$C2` (room)
  with a cheats file. Freezing `$C4` and `$C6` too puts Duke in a lane at a depth.
- Duke's end-wall slices end in a floor strip whose first row differs from slice
  to slice. Painted too high, it shows as a grey patch at the foot of the wall
  beside a side wall (seen from the first or last lane, one to three steps from
  the far wall).
- An artwork that shows a door at a distance looks like an end wall in a blit
  log. Check a door at all three distances after classifying end walls.
