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
