---
name: toy-lookdev
description: The shared "soft vinyl toy" look for every picture in Word & Number Land — lighting, materials, edges, colour. Use whenever rendering or re-rendering any character, word picture, decoration or boss, and when the owner says the art looks plain, flat, cheap or "not pretty".
---

# Toy look-dev

The models are built from code (`tools/blender/builders_*.py`, primitives in `wb.py`). Their shapes are simple, so the
picture lives or dies by **light, material and edges**. A grey sphere can look like a cheap CG ball or like a toy you
want to pick up — the difference is this recipe. Apply all of it, to everything, so 400 pictures look like one toy box.

Put the implementation in **one place** — `tools/blender/lookdev.py` — and have every render script call it
(`lookdev.apply(scene)` after the model is built, `lookdev.mat(name, rgb, kind)` for materials). Never tune one picture
by hand. Blender's Python API moves between versions: check the docs for the installed version (5.x) before using a
property name, wrap optional settings in `try/except`, and judge by the render, not by whether the script ran.

## 1. Light (three-point + soft sky)
- **Key**: large area light (size ≥ 4 m), 45° left and 50° above the subject, warm white (≈ 5200 K).
- **Fill**: area light from the right at ~30% of the key, cool white. Shadows must never go black.
- **Rim**: a light behind and above, opposite the key, ~60% of the key — gives every silhouette a bright edge so it
  separates from any background in the game.
- **World**: a soft gradient sky (light blue-white top → warm white horizon) or a neutral studio HDRI at low strength;
  it only tints reflections and fills shadows. Film stays **transparent**.
- A soft **contact shadow** is baked into the game by CSS — do not render a ground plane.

## 2. Material ("soft vinyl")
One helper, three kinds:
- `matte` (animals, food, cloth): roughness 0.55, a little subsurface scattering in the body colour (soft, not waxy),
  specular a touch below default.
- `gloss` (vehicles, plastic toys, eyes): roughness 0.25, clear coat on.
- `metal` only for things that are metal (coins, trumpet, key): metallic 1, roughness 0.3.
Add a **subtle top-to-bottom gradient** (5–8% lighter on top) to large single-colour surfaces — flat colour is what makes
a render look cheap. Emission only for things that glow (fire, lamp, screen).

## 3. Edges
- Every hard-surface part gets a **bevel** (2–3 segments) wide enough to catch a highlight at 320 px. No knife edges.
- Organic parts: subdivision 2 + smooth shading. No visible facets unless the object is a gem.
- Where two parts meet (leg into body), overlap them deeply or add a tiny fillet sphere; visible seams read as "CG".

## 4. Colour
- Max **three main colours** per character + neutral eyes/mouth. Saturated but not neon: keep value 0.55–0.9.
- Never pure black or pure grey bodies: darkest allowed body colour ≈ #3b3a52, greys get a tint (blue or warm).
- Eyes: white sclera, dark navy pupil (#2B2A55), one small white catch-light **on the same side as the key light**.
- View transform **Standard** (not Filmic / AgX) so colours stay bright; look "None"; exposure 0.

## 5. Render settings
Ambient occlusion / contact darkening on (parts should sit on each other, not float), soft shadows, enough samples that
gradients do not band. 512×512 RGBA as before — the camera fit (`tail2.py` / `tail_word.py`) must not change, or the
sprite changes size in the game.

## 6. Acceptance — always compare, never assume
1. Render the same character **before and after** and place them side by side (`tools/blender/sheet.py`).
2. The "after" must show: a visible rim highlight, no pure-black shadow, a soft highlight on rounded forms, bevel
   highlights on hard edges, and colours at least as saturated as before.
3. View it at **80 px** too (the size of a Hunt card on a phone). If it turns into a blob, increase contrast between
   parts, not detail.
4. Re-run the blind naming test (`.claude/skills/blind-naming-test`) on everything re-rendered: prettier must not mean
   less recognisable.
5. Only then convert and push. Ship the comparison sheet in `tools/review/` with the commit.
