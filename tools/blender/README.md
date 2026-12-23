# Blender pipeline (Dino Island + Coral Reef characters, night scenes)

Headless, needs Blender 5.x. Run from the repo root (`BL` = path to blender.exe):

```
# one character: idle + walk/roar (or swim/happy) + eat/sleep/run, all with ONE camera -> 512x512 PNGs
"$BL" -b --python tools/blender/render_char.py -- trex dino full ./incoming/dino
"$BL" -b --python tools/blender/render_char.py -- clownfish sea full ./incoming/sea
#   modes: check (metrics only) | preview (8 frames per new action, 256px) | full
# night scenes (island_night, island_2_night, island_3_night, reef_night): background and foreground layer
"$BL" -b --python tools/blender/render_scene.py -- island_night bg ./incoming/scenes
"$BL" -b --python tools/blender/render_scene.py -- island_night fg ./incoming/scenes
python tools/blender/sheet.py <preview dir> out.png trex,triceratops     # contact sheet of previews
```

- `wb.py` shared primitives + base actions; `builders_dino.py` / `builders_sea.py` (on top of `builders_meta.py`) build the models.
- `actions.py` eat / sleep / run (neck rig for the long-necked dinos, closed-eye lids, screen-space foot-line checks).
- `tail2.py` camera fit over the union of all actions, then render. The `REPORT` line shows how far each new action
  leaves the old idle/walk/roar box (`grow_h` must stay 1.0 or the sprite changes size in the game).
- Then convert as usual: `python tools/convert_assets.py dino ./incoming/dino` (also for `./incoming/sea`), `... scenes ./incoming/scenes`.

## Words, mascot, letters, medals (added later)

```
# one picture word (idle + action + sleep) -> ./incoming/words/<name>/ ; runw.sh runs 4 Blender processes in parallel
tools/blender/runw.sh full ./incoming/words dad:hop gym:wiggle            # or: preview <dir> ...  (256px idle + sleep only)
python tools/blender/sheet_words.py <preview dir> out.png dad,gym       # contact sheet of previews
# mascot action loops (run jump swim eat look play go sit read kick catch hug) with the camera of the existing idle
"$BL" -b --python tools/blender/render_mascot.py -- full ./incoming/mascot [action,action]
# lowercase letter "no" (frown + head shake, 12 f, FRONT camera like the idle tile); needs the original letter .blend
"$BL" -b <game-assets>/letters/a/a.blend --python tools/blender/letters_no.py -- ./incoming/letters
# medals: idle + spin with a sparkle flash
"$BL" -b --python tools/blender/render_word.py -- medal_words50 spin full ./incoming/objects builders_medals.py nosleep,fixed=3.2
# library scene (same script as the night scenes): library bg / fg
"$BL" -b --python tools/blender/render_scene.py -- library bg ./incoming/scenes
```

- `builders_words3.py` — the 139 reader words (shared `person()` for people, mini-scene helpers for places, `coin()` with 1¢/5¢/10¢/25¢).
- `builders_mascot3.py` — mascot props + the 12 action verbs. `builders_medals.py` — the 10 medals.
- `tools/slim_reconvert.py <png roots>` re-converts every character whose original PNGs still reproduce the committed WebP
  (used after changing HEIGHT / quality in `convert_assets.py`); anything without matching PNGs is left untouched.

## Horse Ranch (third collection)

```
# one horse: idle + walk / happy / eat / sleep / run with ONE camera (use an ABSOLUTE out dir — a relative one lands in C:\)
"$BL" -b --python tools/blender/render_char.py -- chestnut horse full "$PWD/incoming/horse"       # or: preview (8 frames per action, 256px)
# only the play-mode extras (idle + drink / groom / roll), same camera and look as the shipped horses (or: extraprev)
"$BL" -b --python tools/blender/render_char.py -- chestnut horse extra "$PWD/incoming/horse" matte
# the barn door "egg": barn_s0..s3 + barn_hatch_001..024
"$BL" -b --python tools/blender/render_barn.py -- "$PWD/incoming/horse"
# scenes: ranch, ranch_2, ranch_3 and their _night versions, bg + fg
"$BL" -b --python tools/blender/render_scene.py -- ranch_2_night bg "$PWD/incoming/scenes"
python tools/convert_assets.py dino ./incoming/horse
```

- The shipped horses are the look-dev renders: always pass `matte`. `incoming/horse` holds that set (all states of a horse must be converted together);
  the older pre-look-dev PNGs are in `incoming/horse_pre_lookdev` — do not convert those.
- `drink` (puddle, swallow shape keys on the neck, dripping lips), `groom`, `roll` (shaking dry): `EXTRA` in `tail2.py`. They never take part in the camera fit,
  and the `REPORT` line shows how far they leave the older sprite box (must be ≤ 0, otherwise the sprite changes size in the game).
- `builders_horse.py` — ONE parametric `horse()` (body blob, neck pivot, head + jaw, 4 leg pivots, tail pivot) and the 16 variants as parameter sets
  (colours, proportions, mane / tail style, coat pattern painted per polygon, wings, horn, ankle feathers), the horse actions
  (`HORSE_ACTS`: walk, happy = rear up and neigh, eat, sleep = lying down, run = gallop; pegasus flies) and the barn (`b_barn`, `barn_hatch`).

## Car City (fourth collection) and Train Station (fifth)

```
# one vehicle: idle + drive / honk / eat / sleep / run with ONE camera (trains: drive / toot / eat / sleep / run)
"$BL" -b --python tools/blender/render_char.py -- racer car full "$PWD/incoming/car"            # or: preview (8 frames per action, 256px)
"$BL" -b --python tools/blender/render_char.py -- steam train full "$PWD/incoming/train"
python tools/blender/sheet.py <preview dir> out.png racer,police 150 drive,honk,eat,sleep,run    # contact sheet (tile size, actions)
# the "eggs": garage_s0..s3 + garage_hatch_001..024, tunnel_s0..s3 + tunnel_hatch_001..024
"$BL" -b --python tools/blender/render_barn.py -- "$PWD/incoming/car" garage builders_car.py
"$BL" -b --python tools/blender/render_barn.py -- "$PWD/incoming/train" tunnel builders_train.py
# scenes: city, city_2, city_3 / rail, rail_2, rail_3 and their _night versions, bg + fg
"$BL" -b --python tools/blender/render_scene.py -- city_3_night bg "$PWD/incoming/scenes"
python tools/convert_assets.py dino ./incoming/car
```

- `builders_car.py` — the 16 vehicles (body parts hang on one `body` empty that bounces / leans, wheels stay on ROOT), `CAR_ACTS`
  (drive, honk = two jumps + flashing head lights and sirens, eat = a fuel pump pops up — the digger digs, the dump truck tips, the mixer turns its drum —,
  sleep = eyes closed + lights out, run = nose down + smoke puffs; `chopper` and `plane` fly) and the garage (`b_garage`, `garage_hatch`).
  Light materials come from `lmat()` and are put back by `EXTRA_RESTORE` (called from `restore()` in `tail2.py`) before every action.
- Wheels carry 3 hub nubs and rotors / propellers have 2 blades so 2–4 turns per 24-frame loop never alias.
- `builders_words5.py` — single words added later (`up`): `BUILDERS=builders_words5.py tools/blender/runw.sh full ./incoming/words up:float`.
- `builders_train.py` — the 16 trains on top of the car helpers: engine parts on `body`, the wagon on `car`, wheels + coupling rods on ROOT, guideways
  (monorail beam, maglev slab, gondola cable) un-parented with `static()`. `TRAIN_ACTS`: drive (chimney puffs), toot (two jumps + whistle steam),
  eat (a water tower pops up and pours), sleep, run (smoke streams back; `gondola` swings along its cable, `maglev` hovers). Tunnel: `b_tunnel`, `tunnel_hatch`.

## Shop decorations (Coins, shop and decorating)

```
tools/blender/rund.sh ./incoming/decor                 # all 40 -> {world}_{item}_idle.png (512px); or: rund.sh <dir> 256 dino_palm sea_chest
python tools/convert_assets.py decor ./incoming/decor  # -> assets/decor/{world}_{item}.webp (no state suffix)
```

- `builders_decor.py` — 8 static props per world (no faces, no animation); `render_decor.py` fits the camera to the silhouette
  (object centred, base just above the bottom edge). New item = `b_{world}_{item}()` + an entry in `DECOR` in index.html + the file in `CORE`.

## Bosses (rebuilt Dec 2026)

```
"$BL" -b --python tools/blender/render_boss.py -- meadow full "$PWD/incoming/bosses"      # or: preview (256 px, every 3rd frame); optional 4th arg: idle,ko
python tools/convert_assets.py bosses ./incoming/bosses                                    # all six states share ONE crop box; `ko` plays once
```

- The Nov 2026 boss models only survived as PNGs, so `builders_boss.py` rebuilds the 7 bosses (PAL colours, flat soft light: `LIGHT_K` / `AMBIENT` in
  `render_boss.py`) and renders every state with one camera: idle, sleep, dance (24), hurt (12), laugh (12), ko (24, last frame = lying down).
- Faces are swappable (`feye` / `fmouth` build every look, `face()` / `face_key()` show one); sweat, stars and the ring of stars + birds live in `FX`.
- The knock-out turns the boss to face the camera and tips it backwards, away from the camera, so the sprite box stays as narrow as the standing boss
  (the game shows boss art with `object-fit: contain`, a wider box would shrink it).

## Look-dev (trial, Dec 2026)

`lookdev.py` holds the shared "soft vinyl toy" recipe from `.claude/skills/toy-lookdev` (three-point light placed relative to the camera, gradient sky,
matte / gloss / metal materials with a top-to-bottom gradient and an AO node, automatic bevels, EEVEE AO, Standard view transform):
`lookdev.apply(scene, kind)` after the model is built, `lookdev.mat(name, rgb, kind)` for new materials. All numbers live in `lookdev.P`.
`lookdev_test.py` renders a saved `.blend` with its own settings and with the new ones (same camera); `lookdev_sheet.py` builds the comparison
sheets in `tools/review/`. Findings: `tools/review/LOOKDEV.md`. Words are rendered with it (`render_word.py ... lookdev=matte|gloss`, `render_blend_word.py`); plan / run / check: `lookdev_plan.py`, `lookdev_run.sh`, `lookdev_check.py`. `builders_words6.py` holds the 33 remakes.
