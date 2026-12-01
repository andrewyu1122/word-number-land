---
name: reference-and-critique
description: Make a new model from real references and grade your own render before shipping it. Use for every new or remade word picture, creature, vehicle, boss or decoration.
---

# Reference first, then critique

Models made from imagination come out generic ("a four-legged brown animal"). Two cheap habits fix most of it.

## Before modelling: the feature card
1. Look at **three references** of the real thing (web image search is fine; a toy / cartoon version and a photo).
2. Write a 5-line feature card in the builder's docstring:
   - **Silhouette** in one sentence ("long S-neck, small head, big body, short tail").
   - **Two features nothing else has** (camel: humps + knobbly knees; monkey: long curled tail + big round ears).
   - **Proportions** as ratios (head : body, leg length : body height).
   - **Colours** (max three) with hex values.
   - **The look-alike** it must not be confused with, and what separates them (wolf vs dog: narrower snout, bushier tail).
3. Exaggerate the two unique features by ~30%. Recognition comes from exaggeration, not accuracy.

## After the first render: the rubric (score 0–2 each, ship at ≥ 9/12)
| | 0 | 1 | 2 |
|---|---|---|---|
| Silhouette | could be several things | right family | unmistakable as a black shape |
| Unique features | missing | present but small | first thing you notice |
| Proportions | off / stiff | fine | appealing (big head, chunky limbs) |
| Colour | muddy or > 3 colours | ok | clean, saturated, reads at 80 px |
| Face | misplaced / creepy | fine | friendly, looks at the viewer |
| Finish | seams, facets, floating parts | minor issues | follows the toy-lookdev recipe |

Look at the render itself (not the code) when scoring. Below 9: change the **lowest-scoring row** and render again —
at most three rounds, then pick the best round. Write the final score in the commit message.

## Also
- Reuse parts from `wb.py` (eyes, mouths, limbs, wheels) so everything belongs to the same family.
- Animation must keep the silhouette readable on every frame; check the middle frame of the loop, not only frame 1.
- Then run `.claude/skills/blind-naming-test`.
