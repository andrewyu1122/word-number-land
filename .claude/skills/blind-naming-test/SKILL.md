---
name: blind-naming-test
description: Check whether a 4-year-old could name each word picture without being told the word. Use after creating or changing any art in assets/words, before pushing, and whenever the owner says pictures are hard to recognise.
---

# Blind naming test

A picture in this game is only good if a child who has never seen it says the **target word** as their first guess.
Reviewing pictures with their filenames visible proves nothing — you already know the answer. So:

1. `python tools/blind_sheets.py [words…]` — builds numbered, **unlabelled**, shuffled sheets in `tools/review/blind_*.jpg`
   and hides the answer key in `tools/review/blind_key.json`. **Do not open the key.**
2. Hand the sheets to a **fresh sub-agent** (it must not have seen the word list or this conversation). Its only instruction:
   "For each numbered picture write the single word a four-year-old would say first. Return a JSON array in number order."
   If you cannot spawn a sub-agent, do it yourself *before* looking at any filename.
3. `python tools/blind_sheets.py --score guesses.json` — lists every miss.
4. Sort each miss into one of two piles:
   - **Bad picture** — the guess is a *different thing* (finger→foot, camel→sheep, monkey→bear, pepper→tomato).
     → Remake the model. Fix the silhouette first, then colour; add one unmistakable feature (hump, long tail, stem).
   - **Ambiguous word** — the picture is fine but the word is a near-synonym or a kind of something
     (hawk/crow/dove → "bird", dime/nickel → "coin", canoe/sailboat → "boat", coach/janitor → "boy", gym/bank → "house").
     No remake can fix this. → Add the word to `AMBIG` in `index.html`. AMBIG words are never used where the picture is the
     only clue (Hunt, Arcade, Little mode, Read sentences); they still appear in Spell, where the word is spoken.
5. Re-run on the remade pictures until they pass. Record the pass rate in the commit message.

Rules of thumb for new words: prefer the everyday word a child uses (rabbit, not hare); one word per look-alike family;
places, jobs and materials (town, janitor, dirt, wind) are almost always ambiguous — put them straight into `AMBIG`.
