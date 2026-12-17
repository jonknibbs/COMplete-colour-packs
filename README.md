# COMplete colour packs

Colour for every Tiger Game.com cartridge, for the
[COMplete](https://github.com/jonknibbs/COMplete) emulator. A colour pack
(`.gcpack`) gives one cartridge's own artwork and screens a palette, mostly
after its box art or the arcade or console original. Packs are optional: the
emulator works fully without them and they change nothing until installed.

<p>
<img src="docs/images/sonic-jam.png" width="200" alt="Sonic Jam">
<img src="docs/images/frogger.png" width="200" alt="Frogger">
<img src="docs/images/duke-nukem-3d.png" width="200" alt="Duke Nukem 3D">
<img src="docs/images/jeopardy.png" width="200" alt="Jeopardy!">
</p>

## Installing

You need COMplete v0.1.0 or later (the
[latest release](https://github.com/jonknibbs/COMplete/releases/latest) is
recommended) and your own cartridge images. Packs contain no ROM or BIOS data.

1. Download `COMplete-colour-packs-<version>.zip` from
   [Releases](../../releases/latest).
2. Extract its files into COMplete's `colour-packs` folder (create it if it
   isn't there yet):

   | System | Folder |
   |---|---|
   | Windows | `%APPDATA%\COMplete\colour-packs` |
   | macOS | `~/Library/Application Support/COMplete/colour-packs` |
   | Linux | `~/.config/complete-gamecom/colour-packs` |
   | Portable install | `settings/colour-packs` beside the program |

3. Insert a cartridge: its pack loads automatically. Packs can be switched off
   with the **Colour packs** setting.

The packs in the zip are named after their cartridge's CRC32 (the table
below), which is how the emulator matches them. A pack you have already made
or edited for a cartridge in the Colourizer has the same name, so back it up
first. To try one pack without installing it, open it with **Open...** in
**Tools → Colourize...**, or pass `--colour-pack <file>` to `gc-cli run`.

## Games

| Game | Pack in this repository | Installed as |
|---|---|---|
| Batman and Robin | `batman-and-robin.gcpack` | `B336E530.gcpack` |
| CastleVania: Symphony of the Night (Prototype) | `castlevania-sotn-proto.gcpack` | `EEC4E8E3.gcpack` |
| Centipede | `centipede.gcpack` | `1A041FF0.gcpack` |
| Duke Nukem 3D | `duke-nukem-3d.gcpack` | `884568D1.gcpack` |
| Fighters MegaMix | `fighters-megamix.gcpack` | `061E943F.gcpack` |
| Frogger | `frogger.gcpack` | `10E4C5CD.gcpack` |
| Henry | `henry.gcpack` | `75D3C8D8.gcpack` |
| Indy 500 | `indy-500.gcpack` | `845ED281.gcpack` |
| Game.com Internet | `internet.gcpack` | `7E721A84.gcpack` |
| Jeopardy! | `jeopardy.gcpack` | `8C512912.gcpack` |
| Lights Out | `lights-out.gcpack` | `496EFA62.gcpack` |
| The Lost World: Jurassic Park | `lost-world.gcpack` | `B422C5F8.gcpack` |
| Monopoly | `monopoly.gcpack` | `D6A65A07.gcpack` |
| Mortal Kombat Trilogy | `mortal-kombat-trilogy.gcpack` | `72893A77.gcpack` |
| Quiz Wiz - Cyber Trivia | `quiz-wiz.gcpack` | `0E018F6A.gcpack` |
| Resident Evil 2 | `resident-evil-2.gcpack` | `4F09457D.gcpack` |
| Scrabble | `scrabble.gcpack` | `4D4AD909.gcpack` |
| Sonic Jam | `sonic-jam.gcpack` | `8B4A63F9.gcpack` |
| Tiger Casino | `tiger-casino.gcpack` | `BA698142.gcpack` |
| Tiger Web Link | `tiger-web-link.gcpack` | `4C13E65B.gcpack` |
| Wheel of Fortune 2 | `wheel-of-fortune-2.gcpack` | `B91E2E32.gcpack` |
| Wheel of Fortune | `wheel-of-fortune.gcpack` | `048347A0.gcpack` |
| Williams Arcade Classics | `williams-arcade-classics.gcpack` | `F894065D.gcpack` |

Every pack colours at least 95 % of each screen checked. The menus of the
Game.com itself (the BIOS) are coloured by the emulator, not by packs. A few
of the looks:

- **Sonic Jam:** its title, Game Select and Character Select screens, and the
  first level of each game: Angel Island (Sonic 3), Emerald Hill (Sonic 2) and
  Mushroom Hill (Sonic & Knuckles).
- **Frogger:** the 1981 arcade look, with a black road, navy river, purple
  verges and green home hedges; the title after the Parker Brothers box art.
- **Centipede:** both graphics modes in the arcade's first-wave colours, with
  green mushrooms with red trim and a green centipede with red eyes.
- **Wheel of Fortune 1 and 2:** the late-1990s TV set, with a purple stage,
  green and white puzzle board and a wheel whose wedges keep their own colours.
- **Jeopardy!:** royal-blue monitors with gold dollar values and white clue
  text.
- **Quiz Wiz:** a purple "cyber" look, with the book collage in pop-art
  colours.

## Screenshots

Each pack at the Game.com's native 200x160:

|   |   |   |   |
|---|---|---|---|
| <img src="docs/images/batman-and-robin.png" width="200" alt="Batman & Robin"><br>Batman & Robin | <img src="docs/images/castlevania-sotn-proto.png" width="200" alt="Castlevania SotN (prototype)"><br>Castlevania SotN (prototype) | <img src="docs/images/centipede.png" width="200" alt="Centipede"><br>Centipede | <img src="docs/images/duke-nukem-3d.png" width="200" alt="Duke Nukem 3D"><br>Duke Nukem 3D |
| <img src="docs/images/fighters-megamix.png" width="200" alt="Fighters MegaMix"><br>Fighters MegaMix | <img src="docs/images/frogger.png" width="200" alt="Frogger"><br>Frogger | <img src="docs/images/internet.png" width="200" alt="Game.com Internet"><br>Game.com Internet | <img src="docs/images/henry.png" width="200" alt="Henry"><br>Henry |
| <img src="docs/images/indy-500.png" width="200" alt="Indy 500"><br>Indy 500 | <img src="docs/images/jeopardy.png" width="200" alt="Jeopardy!"><br>Jeopardy! | <img src="docs/images/lights-out.png" width="200" alt="Lights Out"><br>Lights Out | <img src="docs/images/lost-world.png" width="200" alt="The Lost World"><br>The Lost World |
| <img src="docs/images/monopoly.png" width="200" alt="Monopoly"><br>Monopoly | <img src="docs/images/mortal-kombat-trilogy.png" width="200" alt="Mortal Kombat Trilogy"><br>Mortal Kombat Trilogy | <img src="docs/images/quiz-wiz.png" width="200" alt="Quiz Wiz"><br>Quiz Wiz | <img src="docs/images/resident-evil-2.png" width="200" alt="Resident Evil 2"><br>Resident Evil 2 |
| <img src="docs/images/scrabble.png" width="200" alt="Scrabble"><br>Scrabble | <img src="docs/images/sonic-jam.png" width="200" alt="Sonic Jam"><br>Sonic Jam | <img src="docs/images/tiger-casino.png" width="200" alt="Tiger Casino"><br>Tiger Casino | <img src="docs/images/tiger-web-link.png" width="200" alt="Tiger Web Link"><br>Tiger Web Link |
| <img src="docs/images/wheel-of-fortune.png" width="200" alt="Wheel of Fortune"><br>Wheel of Fortune | <img src="docs/images/wheel-of-fortune-2.png" width="200" alt="Wheel of Fortune 2"><br>Wheel of Fortune 2 | <img src="docs/images/williams-arcade-classics.png" width="200" alt="Williams Arcade Classics"><br>Williams Arcade Classics |    |

## Making and changing packs

Packs are plain text; the format is described in COMplete's
[colour pack plan](https://github.com/jonknibbs/COMplete/blob/main/emulator/docs/colour-pack-plan.md).
Small changes are easiest in the emulator's **Tools → Colourize...**. To work
on this repository, clone it beside your COMplete checkout, so the emulator's
tests find it:

```sh
git clone https://github.com/jonknibbs/COMplete-colour-packs.git
```

### Layout

- `packs/`: one `.gcpack` per game, with the `.spec` it was generated from
  (`indy-500.gen.py` writes part of the Indy 500 spec). **The `.gcpack` is the
  source of truth**: several were finished in the desktop Colourizer, and
  rebuilding them from their specs would lose that work (see
  [tools/colourize](tools/colourize/README.md)).
- `tools/colourize/`: builds packs from specs and headless runs
  (`pip install -r tools/colourize/requirements.txt`).
- `tools/validate.py`: checks every pack's structure and this README's table.
  CI runs it on every push; it needs no ROMs.
- `tools/check.py`: runs the colour scenarios in `tests/scenarios/` (see Testing).
- `tools/review.py`: colour review. Replays the colour scenarios and gives
  each a verdict: `same`, `new` (no baseline yet), `pack` (colours changed,
  nothing worse), `drift` (the emulator plays the frame differently, colours
  no worse: safe to re-bless the hashes) or `look` (worse, or an issue that is
  neither accepted in `tests/review-accept.toml` nor known from the baseline in
  `tests/baselines/`). Only new issues are printed; `review/summary.json` has
  the rest. `--no-images` judges without images; `--bless`, after looking,
  records the run as the baseline. With images it also writes `review/index.html`: each frame as LCD, coloured, a ramp map
  (each ramp its own hue, uncoloured pixels magenta) and a seam map (straight
  colour edges the LCD frame doesn't have), plus a contact sheet per scenario.
  Needs the emulator checkout, its release `gc-cli`, the ROMs, numpy and
  Pillow; `python tools/review.py frogger` reviews one game.
- `tools/screenshots.py`: re-renders the screenshots in `docs/images` with the
  current packs, from the scenario frames they were taken from, and rewrites
  only those whose colours changed; `--check` reports without writing. It
  won't rewrite a screenshot whose frame the emulator now plays differently,
  and it lists the three taken from hand-played runs (Centipede, Frogger,
  Sonic Jam) to check by eye. Needs the same as `tools/review.py`.
- `tools/social_preview.py`: redraws `docs/social-preview.png`, the
  repository's link preview, from the packs' colour ramps; `--check` reports
  without writing. A new image must be uploaded by hand in the repository's
  **Settings → General → Social preview**.
- `tools/release.py`: builds the release zip.
- `docs/`: the per-game colour plans, [development notes](docs/status.md) and
  the screenshots.

### Testing

Each pack's scenarios are in [`tests/scenarios/`](tests/scenarios) (`<game>-colour.toml`, in
the emulator's [scenario format](https://github.com/jonknibbs/COMplete/blob/main/emulator/tests/scenarios/README.md)).
They run with the emulator's `gc-cli`, so they need the COMplete checkout beside
this repository (newer than v0.2.1: scenarios name their cartridge by CRC-32) with its release
`gc-cli` built, and the ROMs:

```sh
python tools/check.py                 # every scenario
python tools/check.py frogger-colour  # one
python tools/check.py --bless         # record new hashes, only after viewing the frames
```

A scenario's `fixture` comes from the emulator's `tests/fixtures`. The emulator
keeps a few colour scenarios of its own (`bios-colour*`, `batman-colour`,
`lights-out-colour`, `mkt-colour`) to test its colour pipeline; a change to
those packs must be re-blessed there too. Its pack round-trip test also uses
this repository's `packs` folder when it is cloned beside the emulator, or
wherever `GC_COLOUR_PACKS` points.

After changing a pack, run `python tools/validate.py`, rerun the pack's
scenarios, and bless the new hashes once the frames look right. Then run
`python tools/screenshots.py <pack>` to bring its screenshot up to date.

### Releasing

```sh
python tools/release.py v0.1.1
```

writes `dist/COMplete-colour-packs-v0.1.1.zip`: every pack named by its CRC,
with an install note and the licence. Attach it to a GitHub release and add
the version's notes to [CHANGELOG.md](CHANGELOG.md).

## Licence

MIT, the same as COMplete; see [LICENSE](LICENSE). The licence covers this
repository's own work: the packs' colours and maps, the specs, the tools and
the documentation. It grants no rights in the games themselves.

## Disclaimer

This is an unofficial fan project. It is not affiliated with, endorsed by or
sponsored by Tiger Electronics, Hasbro or any game's publisher or developer.
Game.com and all game titles, characters and artwork are trademarks or
copyrights of their respective owners and are named here only to identify
which cartridge each pack is for. Screenshots show the packs in use, for
illustration. No ROM or BIOS images are included or linked to.

A pack contains no ROM data, but it does record which pixels of each game's
artwork take which colour, so its maps follow the shapes of that artwork.

If you hold rights in one of these games and have a concern about this
project, please [open an issue](../../issues) and it will be addressed
promptly.
