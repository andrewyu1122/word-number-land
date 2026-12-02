# Look-dev trial (Dec 2026)

Recipe: `.claude/skills/toy-lookdev`. Implementation: `tools/blender/lookdev.py`. Nothing in `assets/` was touched.

Ten saved models, each rendered twice with the same camera — once exactly as saved in its `.blend` ("old"), once after
`lookdev.apply()` ("new"). Sheets: `lookdev_compare.jpg` (top row old, bottom row new) and `lookdev_compare_80.jpg`
(the same at 80 px per picture).

```
"$BL" -b <character>.blend --python tools/blender/lookdev_test.py -- <name> <matte|gloss|metal> <outdir>
python tools/blender/lookdev_sheet.py <outdir> cat,frog,apple,banana,car,bus,cup,key,a,n3
```

Kinds used: cat, frog, apple, banana = matte; car, bus, cup, letter a, number 3 = gloss; key = metal.
The "old" renders were checked against the existing `*_idle.png` files and match them.

## What `lookdev.apply()` does

| Part | Setting |
|---|---|
| Key | area 5 m, 360 W, 45° to the camera's left, 50° up, 5200 K |
| Fill | area 6 m, 30 % of the key, from the right, cool white |
| Rim | area 3 m, 60 % of the key, opposite the key, 52° up |
| World | gradient sky (warm white horizon → light blue top), strength 0.6, film transparent |
| matte | roughness 0.55, specular 0.42, subsurface 0.10 in the body colour |
| gloss | roughness 0.25, clear coat 0.35; very dark parts (tyres) stay matte |
| metal | metallic 1, roughness 0.3 (materials named gold / silver are always metal) |
| Every material | base colour × top-to-bottom gradient (7 %) × ambient-occlusion node (floor 0.78); an existing texture is kept and only shaded |
| Eyes | sclera gloss white, pupils navy #2B2A55 |
| Edges | bevel modifier (3 segments, 7 % of the thinnest side, 0.012–0.05) on every flat-shaded part that has none |
| Render | EEVEE, 64 samples, ray tracing + horizon-scan AO, view transform Standard, look None, exposure 0 |

The lights are placed relative to the camera, so "left" is left in the picture for both the 3/4 camera and the letters'
front camera. The camera itself is never changed.

## Numbers (opaque pixels only)

| picture | saturation old → new | brightness old → new | near-black % | pure-white / clipped % old → new |
|---|---|---|---|---|
| cat | 0.51 → 0.51 | 0.64 → 0.64 | 0.2 → 0.2 | 0.0 → 0.0 |
| frog | 0.36 → 0.38 | 0.56 → 0.74 | 0 → 0 | 0.0 → 0.7 |
| apple | 0.59 → 0.64 | 0.44 → 0.59 | 0 → 0 | 0.0 → 1.0 |
| banana | 0.48 → 0.49 | 0.74 → 0.87 | 0 → 0 | 0.0 → 13.5 |
| car | 0.38 → 0.38 | 0.84 → 0.77 | 0 → 0 | 54.8 → 15.6 |
| bus | 0.45 → 0.43 | 0.56 → 0.78 | 0 → 0 | 0.0 → 0.0 |
| cup | 0.28 → 0.21 | 0.60 → 0.76 | 0 → 0 | 0.0 → 0.3 |
| key | 0.60 → 0.62 | 0.65 → 0.78 | 0 → 0 | 0.0 → 4.2 |
| a | 0.16 → 0.18 | 0.91 → 0.77 | 0 → 0 | 57.6 → 1.1 |
| n3 | 0.64 → 0.60 | 0.94 → 0.84 | 0 → 0 | 50.2 → 3.5 |

("clipped" counts pixels whose brightest channel is at the maximum, so a pure red or yellow also counts.)

## Checklist from section 6 of the skill

| Check | Result |
|---|---|
| Visible rim highlight | Partly. Clear on the bus roof, the key ring, the top of the apple and the car roof. Weak on the frog and banana, absent on the letter and the number (their bright faces swallow it). |
| No pure-black shadow | Yes — 0 % near-black pixels in every new render. |
| Soft highlight on rounded forms | Yes on frog, apple, banana, cup, key. |
| Bevel highlights on hard edges | Yes on bus, car, the letter tile, the number blocks. The bus gains the most: its box edges now read as moulded plastic. |
| Colours at least as saturated | **Not everywhere.** Up or equal on frog, apple, banana, key, car, letter a. Down on cup (0.28 → 0.21), number 3 (0.64 → 0.60) and bus (0.45 → 0.43). |
| Reads at 80 px | Yes. Frog, apple and bus separate from the background better than before; the others read the same. Nothing turned into a blob. |

## Better

- **apple, frog, bus** — the three that were under-lit before. The apple was a dark maroon ball and is now red with a
  highlight; the frog went from flat olive to a bright toy green with shape; the bus from brown-olive to school-bus yellow.
- **key** — real metal now: bright ring, darker shaft, instead of flat mustard.
- **car** — the roof and bonnet were clipped to a flat pink-white (55 % of pixels at maximum); now there is a gradient and
  the windows have an edge. Tyres stay rubber-dark.
- **Eyes** — navy pupils with a catch-light look softer than pure black on every picture.

## Worse, or no gain

- **cat — no change at all.** Its material is an emission shader with a baked texture (a Sketchfab import), so lights and
  material settings do nothing. Every model of that kind needs its shader rebuilt on a Principled BSDF before look-dev
  can help; I have not counted how many of the word pictures are like this.
- **cup** — paler. The blue-grey body lost saturation under the brighter, bluer light plus clear coat; it now reads as
  white china with a blue tint. The coffee surface also went lighter.
- **letter a** — the white tile is now light grey-cream (brightness 0.91 → 0.77) and the "a" on it is lower contrast.
  The old render was lit about three times as hard as the word pictures, which is why it was pure white.
- **number 3** — slightly less vivid yellow (0.94 → 0.84 brightness, saturation 0.64 → 0.60), for the same reason.
- **banana** — brighter, but 13 % of its pixels are now at maximum yellow; it is close to clipping.

## Recommendation

Keep: the three-point rig placed relative to the camera, the gradient sky, the texture-preserving restyle, navy pupils,
automatic bevels, dark-parts-stay-matte, Standard view transform.

Adjust before a full re-render:
1. **Whites and pale colours go grey.** Either raise the key to about 420 W together with a lower sky (0.45), or stop the
   AO / gradient nodes from darkening materials whose colour is nearly white. The second is safer for the banana.
2. **Clear coat on pale gloss objects washes them out** (cup). Try coat 0.2, or boost the base-colour saturation by
   about 8 % inside `_soft_nodes` to compensate for the stronger fill.
3. **Letters and numbers** were deliberately lit harder than words. If they must stay as bright as today they need their
   own exposure constant — one per family in `lookdev.P`, not per picture.
4. **Emission-shader imports** (cat) need a material conversion step first; otherwise a full re-render changes nothing
   for them and the set will look less uniform, not more.
5. The rim is still modest on matte animals; rim ratio 0.8 is worth one more trial.

Not done in this trial: no blind naming test was run (nothing was converted), and only idle frames were rendered.

---

# Trial 2 (same day): the adjustments from the recommendation, applied

Sheets now have three rows: **old** / **trial 1** / **trial 2** (`lookdev_compare.jpg`, `lookdev_compare_80.jpg`).
`python tools/blender/lookdev_sheet.py <dir> <names> old,v1,new`

## What changed in `lookdev.py`

| # | Change |
|---|---|
| 1 | Near-white materials (darkest channel >= 0.80) get almost no AO / gradient darkening (floor 0.94, gradient x 0.4) |
| 2 | Clear coat on gloss 0.35 -> 0.20; flat colours get 8 % more saturation (`sat_boost`) |
| 3 | One exposure constant per family: word 1.0, letter 1.3, number 1.25 (`P["exposure"]`, `apply(..., family=)`) |
| 4 | `convert_emission()`: Emission-shader imports with a baked texture are rebuilt on a Principled BSDF with the same texture |
| 5 | Key 360 -> 380 W, rim 60 % -> 80 % of the key |

## Numbers, old -> trial 2

| picture | saturation old -> new | value old -> new | near-black % old -> new | blown-out % old -> new |
|---|---|---|---|---|
| cat | 0.51 -> 0.46 | 0.64 -> 0.57 | 0.2 -> 0.0 | 0.0 -> 0.0 |
| frog | 0.36 -> 0.42 | 0.56 -> 0.75 | 0.0 -> 0.0 | 0.0 -> 1.0 |
| apple | 0.59 -> 0.64 | 0.44 -> 0.61 | 0.0 -> 0.0 | 0.0 -> 1.4 |
| banana | 0.48 -> 0.58 | 0.74 -> 0.88 | 0.0 -> 0.0 | 0.0 -> 18.7 |
| car | 0.38 -> 0.45 | 0.84 -> 0.78 | 0.0 -> 0.0 | 54.8 -> 30.3 |
| bus | 0.45 -> 0.50 | 0.56 -> 0.80 | 0.0 -> 0.0 | 0.0 -> 0.2 |
| cup | 0.28 -> 0.24 | 0.60 -> 0.77 | 0.0 -> 0.0 | 0.0 -> 0.6 |
| key | 0.60 -> 0.75 | 0.65 -> 0.78 | 0.0 -> 0.0 | 0.0 -> 4.7 |
| a | 0.16 -> 0.20 | 0.91 -> 0.81 | 0.0 -> 0.0 | 57.6 -> 5.5 |
| n3 | 0.64 -> 0.73 | 0.94 -> 0.88 | 0.0 -> 0.0 | 50.2 -> 16.4 |

## What I see

- **Saturation is now up on 8 of 10** (trial 1: 5 of 10). bus 0.45 -> 0.50, car 0.38 -> 0.45, key 0.60 -> 0.75,
  number 3 0.64 -> 0.73, banana 0.48 -> 0.58, frog 0.36 -> 0.42.
- **cup** is still paler than the original (0.28 -> 0.24, trial 1 was 0.21). Its blue-grey is a low-saturation colour;
  under any brighter light it drifts towards white. Fixing it means changing the cup's colour, not the look-dev.
- **cat** now reacts to the lights (the emission shader was converted) and gets real shading on its back and tail - but
  it is **darker and duller** than before (brightness 0.64 -> 0.57, saturation 0.51 -> 0.46), because its texture already
  has shading painted in and the lights now shade it a second time. It matches the others better; on its own it is not
  prettier.
- **letter a**: the tile went from grey-cream back towards white (0.77 -> 0.81) but is still not the pure white of today
  (0.91). The face it shows the camera points away from the key light. **number 3** is close to the original now
  (0.94 -> 0.88) with more saturated yellow.
- **Rim**: a little stronger on the bus, car and key; still weak on the matte animals.
- **banana / car**: more pixels at full yellow / red than in trial 1 (19 % and 30 %) - the saturation boost pushes
  already-bright colours to the limit. Still far below the old car (55 %).
- **80 px**: trial 2 reads at least as well as the old row for every picture; frog, apple, bus, key are clearly stronger.

## Where this leaves the decision

Good enough to roll out to the code-built models (bus, car, key, banana, letters, numbers style): yes, with trial 2 settings.
Still open:
1. **Textured imports** (cat-type): converted, they come out darker. Either accept that, or give converted materials
   their own brightness lift - needs a decision after looking at more than one of them. I have not counted how many
   word pictures are of this type.
2. **Letter tiles**: if they must be as white as today, raise `exposure["letter"]` further (about 1.6) and re-check the
   green band for clipping.
3. `sat_boost` 1.08 is at the edge for pure yellows and reds; 1.05 would be safer.

Still not done: no blind naming test (nothing converted), idle frames only.

---

# Trial 3: the three open points

Sheets: `lookdev_compare_t3.jpg` / `lookdev_compare_t3_80.jpg` (two rows: old / trial 3) — the six unlit imports, two textured
models (horse, panda), the letter, the number, and bus + banana as controls. `lookdev_compare.jpg` still shows trials 1 and 2.

## 1. How many models are unlit imports

`blender -b --python tools/blender/lookdev_scan.py -- <list.txt> <out.json>` over the newest `.blend` of every word that has art:

| Kind | Count | |
|---|---|---|
| flat (code-built, plain colours) | 267 | the recipe applies directly |
| textured (Principled + image texture) | 42 | lights already work; the texture is kept and shaded |
| emission (unlit baked texture) | 6 | book, calendar, cat, rat, shark, truck — need `convert_emission()` |
| no `.blend` on this machine | 34 | ape axe bone bow bun crow dove foot gem hand hawk jar kiwi lamb lamp lock log moth mug nest pan pear pot road salt saw shoe sock soup taco tub van wave yak |

The `.blend` files are the last saved ones; a few may be older than the picture that is in the game today.

## 2. What changed

- Converted imports get `import_lift` 1.3 on their texture (it already has shading painted in).
- `exposure["letter"]` 1.3 → 1.6. `sat_boost` 1.08 → 1.05.

## 3. Numbers, old → trial 3

| picture | saturation | brightness | clipped % |
|---|---|---|---|
| cat | 0.51 → 0.47 | 0.64 → 0.64 | 0.0 → 0.0 |
| rat | 0.14 → 0.11 | 0.84 → 0.82 | 5.2 → 15.0 |
| shark | 0.79 → 0.69 | 0.97 → 0.94 | 90.3 → 52.8 |
| truck | 0.22 → 0.18 | 0.85 → 0.83 | 0.0 → 24.1 |
| book | 0.53 → 0.36 | 0.59 → 0.67 | 0.0 → 0.2 |
| calendar | 0.35 → 0.30 | 0.96 → 0.89 | 82.8 → 21.2 |
| horse | 0.14 → 0.17 | 0.30 → 0.37 | 0.0 → 0.1 |
| panda | 0.03 → 0.05 | 0.37 → 0.52 | 0.0 → 17.4 |
| a | 0.16 → 0.19 | 0.91 → 0.84 | 57.6 → 15.9 |
| n3 | 0.64 → 0.68 | 0.94 → 0.88 | 50.2 → 16.4 |
| bus | 0.45 → 0.47 | 0.56 → 0.80 | 0.0 → 0.2 |
| banana | 0.48 → 0.54 | 0.74 → 0.88 | 0.0 → 18.7 |

## 4. What I see

- **Imports**: with the lift the cat is back at its old brightness and now has real shading. Shark, rat, truck and calendar
  were flat cut-outs (shark 90 % of pixels at full value) and now have form and a highlight — the biggest visual gain of
  this round. Their measured saturation drops a little because part of each surface is now in shade; they do not look paler.
- **book** is the exception: clearly lighter and less saturated (0.53 → 0.36). The lift is too much for a dark brown
  texture; 1.15 would suit it better than 1.3. One constant will not be perfect for all six.
- **panda**: the white is white again (it was grey), the black stays black. **horse** is a near-black model and stays dark;
  look-dev cannot fix a colour choice.
- **letter a**: tile brightness 0.84 at exposure 1.6 (0.91 today). The green band and the red flag are not clipped. Going
  higher starts to flatten the face, so I would stop here.
- **sat_boost 1.05**: banana and bus keep their gain with fewer pixels at the limit.

## 5. Settings I would roll out

Trial 3 values as they are in `lookdev.P`, with `import_lift` lowered to 1.2 as a compromise between cat/shark and book.
Before a full re-render: wire `lookdev.apply()` into `tail_word.py` / `tail2.py` (it is not called by any render script yet),
pass `kind` per word (vehicles and plastic = gloss, metal things = metal, the rest matte), then re-render, run the blind
naming test on everything, and only then convert.

---

# Roll-out to the word pictures (2 Dec 2026)

All 349 word pictures now use the look-dev (`import_lift` 1.2, other values as in trial 3). Before / after of every word at
80 px, alphabetical: `lookdev_words_before.jpg`, `lookdev_words_after.jpg`.

| | |
|---|---|
| Re-rendered from the builder scripts | 264 |
| Re-rendered from a saved `.blend` (imports and a few early models; whole-body animation only) | 52 |
| Remade from scratch (`builders_words6.py`, feature card in each docstring) | 33 |

How the sources were matched: every word was first rendered small and its silhouette compared with the picture in the game
(`lookdev_check.py`); 13 words were switched to another builder file or `.blend`, 3 more (bear, deer, wolf) to `builders_meta.py`.
For 28 words no saved model matched the shipped picture (their builders were never committed) — those were remade:
piano guitar cookie horse bow box hen chicken rat turtle corn snow hamster mouse elephant jet cloud road foot trumpet web parrot
goat butterfly pumpkin truck moth octopus. Five weak pictures found by the blind test were remade as well: hand nose whale glove shoe.
Plan and overrides: `lookdev_plan.txt`, `lookdev_plan_remakes.txt`, `lookdev_overrides.json`.

Blind naming test on all 349 (8 sheets, a fresh sub-agent each): **241 named on the first guess** (230 before the re-render).
Of the 28 first remakes 24 were named correctly; hen, rat, jet, web were read as chicken, mouse, airplane, spider (look-alike
families, already in AMBIG). The five second-pass remakes were all named correctly (shoe and glove as plurals).
New in AMBIG: pen, marker, queen.

Not done yet: letters, numbers, creatures (dino / sea / horse / car / train), bosses, decorations, mascot, objects.

---

# Roll-out to the collections, eggs, bosses, decorations and letters (2 Dec 2026)

| Family | How | Count |
|---|---|---|
| Dino Island, Coral Reef, Horse Ranch, Car City, Train Station | rebuilt from the builders, `render_char.py <name> <kind> full <out> matte|gloss` | 80 characters x 6 states |
| egg, seaegg, barn, garage, tunnel | `render_barn.py <out> <name> <builders> matte` | 5 x (4 stills + hatch) |
| Bosses | `render_boss.py <name> full <out> - matte` | 7 x 6 states |
| Shop decorations | `render_decor.py <name> <out> 512 matte` | 40 |
| Letters | from the saved `.blend` (the jump is stored in the file), `render_blend_letter.py`, family "letter" (exposure 1.6) | 26 lowercase (idle, jump, no) + 26 uppercase (idle, jump) |

Runners: `lookdev_run_sets.sh <outroot>`, `lookdev_run_letters.sh <outroot>`. 717 WebP files replaced; every one has the same pixel
height, a width within 6 % and the same number of frames as the file it replaces, so nothing changes size in the game.
The models are unchanged; cars and trains are gloss, everything else matte. The bosses lose their flat, dim light.
Letter tiles are a little less pure white than before (the trade-off noted in trial 3).

## Roll-out 3 - mascot, objects, garden (Dec 2026)

| Set | How | Files |
|---|---|---|
| Mascot | `LD=matte render_mascot.py full <out> idle,happy,...,hug,sleep` (sleep must be last); Christmas mascot through `render_word.py mascot_xmas wave full <out> builders_xmas2.py nosleep,lookdev=matte` | 18 states + 2 |
| Objects (treasures, toddler shapes and colours, medals, hats) | from the saved `.blend` with its own camera and animation: `render_blend_anim.py`, plan `tools/review/lookdev_plan_objects.txt` (medals, crown, trophy = gloss) | 49 characters |
| Garden (plants s1-s3 + idle, animals idle + move) | same, plan `tools/review/lookdev_plan_garden.txt` | 57 plan lines |

Runner: `lookdev_run_blends.sh <plan> <outdir> [preview]`. Same heights and frame counts as before (medal spins store 22 instead of 23
frames because two identical frames merge); widths within a few pixels, the Christmas mascot is padded back to its old 253 px canvas.
Converter traps: the object `medal` (medal_idle + medal_jump_###) is mis-grouped by the `medal_[a-z0-9]+` rule - convert it by hand
with one shared box; plant `_idle` pictures keep their own crop (not the s1-s3 box).

## Roll-out 4 - numbers and operators (Dec 2026)

Only n0-n10 and nq had a saved model (plus old backups of 11, 19, 27, 35, 47, 100). The backups show how the two-digit numbers
were made, so `render_number.py` composes n11-n99 again from parts: white ten-columns from the 27 backup (one row up to 30, a front
and a back row on a slab from 40), the single-digit character scaled 1.3 as the ones (7 and 9 use the two-column versions from
the 27 and 19 backups), tens left arm + ones right arm, the small numeral, and the hats / glasses of 20-90 rebuilt from the
pictures. 11-20 also get the jump of n10 and a sleep picture (now with closed lids on the ones too).
n0-n10, nq and n100 come straight from their files (`render_blend_anim.py ... gloss number`); the four operators from
`render_op.py` (minus = plus without the upright bar, equals = two bars; finer subdivision, smooth shading).
Runner: `lookdev_run_numbers.sh <out>`, then `python tools/align_num.py <out> --out assets/num` and
`python tools/convert_assets.py num <ops folder>`. Sources live in `game-assets/num` (`n27_src`, `n19_src`, `n11_src`, `n100_src`,
`op_plus_src`, `op_times_src` `.blend`).
Bug fixed on the way: `lookdev.bevel_hard` now gives linked duplicates their own mesh (the smooth flag is per mesh, so only the
first of several objects sharing a cube got its bevel and the rest turned pillowy).

## Roll-out 5 - the last seven without a model (Dec 2026)

shell, acorn, pretzel (treasures), snail, hedgehog, peacock (garden) and the treasure chest had no model matching the shipped
picture, so they were remade in `builders_rest.py` (feature cards in the docstrings) and rendered with the look-dev through
`lookdev_run_rest.sh <outroot>`. The chest is one model: frame 1 = `chest_closed`, the 24-frame `open` action = `chest_open_anim`,
its last frame = `chest_open`. Same heights and frame counts as before; widths differ because these are new shapes.

Still on the old look: the scenes (backgrounds are meant to stay quieter than the characters; not planned).
