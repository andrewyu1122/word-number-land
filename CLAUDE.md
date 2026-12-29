# Word & Number Land — project guide for Claude (Code)

A spelling + counting web game for two kids (Jaron ~4, Jaden ~2½), published on GitHub Pages:
https://andrewyu1122.github.io/word-number-land/  (repo: andrewyu1122/word-number-land, branch `main`).
Everything is one static page: `index.html` + `sw.js` + `manifest.webmanifest` + `assets/`. No build step.

## What the game is
- **Spell**: picture is asleep (grey + 💤). Kid taps letter characters in order; correct letter flies into its slot and
  jumps; wrong one shakes. When the word is complete the picture wakes up (flash + colour + its animation + particles)
  and the recorded voice spells it ("Dog! D, O, G. Dog!"). 4 levels: 3-letter / 4-letter / big / super words.
- **Count**: number characters stand on a scene (`a op b = ?`). Big numeral labels float above each character.
  Correct answer makes the "?" character pop into the answer and everyone dances. Levels: ≤10, ≤20, ≤100 (keypad), ×.
- **Adventure map**: 14 stations through 7 scene worlds (meadow→road→sky→sea→room→night→space), alternating
  spell/math, difficulty rising. 2★ needed to unlock the next station.
- **Daily quest** (5 spell + 5 count → a treasure object), **Star garden** (grows with stars, plants have 3 stages,
  animals wander), **Sticker album**, **profiles** (per-kid progress), **PWA** (offline, installable).
- Adaptive: spaced repetition per word (`store.sr`), math skill per level from last 12 results (`store.mr`).

## Files
- `index.html` — all HTML/CSS/JS. Key constants near the top of the script: `WORDS` (levels→[word, emoji, anim]),
  `ART` (word→animation type for words that have 3D art), `OBJECTS`, `PLANTS/WALKERS/FLYERS`, `AVATARS`.
  State lives in `root` (localStorage key `wnl_v3`): `root.profiles[]`, `root.current`, `root.settings`.
  `store` = the active profile.
- `sw.js` — service worker. **Bump `VERSION` on every deploy** (v1, v2, …) or users keep old files.
  `CORE` is the pre-cached list (letters, numbers, scenes, mascot, garden, objects, small audio); words & big audio
  are cached on first use.
- `assets/` — all WebP art and MP3 voice. `assets/credits*.json` = Sketchfab attributions.
- `tools/convert_assets.py` — PNG renders → WebP (see below).

## Asset conventions (Blender renders)
- Transparent PNG, 512×512, same camera/lights for everything (3/4 view, feet on the ground ~20% from bottom).
- Stills: `{name}_idle.png`, `{name}_sleep.png` (words only, eyes closed).
- Animations: `{name}_{action}_001.png … _024.png` (24 fps, loops). Objects/garden animals use 12 frames.
- Word actions: hop, drive, fly, swim, wiggle, spin, float, grow, flash, ring. drive/swim/fly animate **in place**;
  the game moves them across the stage with CSS.
- Numbers `n0…n10, nq` (`nq` = the "?" character). Letters: lowercase `a…z`, uppercase `A…Z` (`assets/letters_upper/`).
- Mascot states: idle, sleep, happy, cheer, wave, think.
- Garden: plants `{name}_s1/s2/s3.png` (3 growth stages), animals `{name}_idle.png` + `{name}_fly|walk_###.png`.
- Dino Island (`assets/dino/`): 16 dinos `{name}_idle.png`, `{name}_walk_###`, `{name}_roar_###`; egg `egg_s0..s3.png`, `egg_hatch_###`; scene `island`.
  Names are in `DINOS` in index.html. Until a dino's files exist the game shows an emoji (`DINO_MISSING` fallback).
- Operators (`assets/num/op_plus|op_minus|op_times|op_equals`): `_idle.webp` + `_bounce.webp` (12 frames). Treasure chest
  (`assets/objects/chest_closed.webp`, `chest_open.webp`, `chest_open_anim.webp`): when a still and a sequence share a state
  name the converter writes the sequence as `{state}_anim`.
- Sea collection (also in `assets/dino/`): 16 sea creatures `{name}_idle/_swim_###/_happy_###` (clownfish seahorse jellyfish starfish turtle octopus crab dolphin whale shark pufferfish lobster seal penguin narwhal manta), egg `seaegg_s0..s3` + `seaegg_hatch_###`, scene `reef`.
  Toddler mode (`assets/objects/`): shapes circle square triangle star heart and colours red blue yellow green orange purple pink black white, `_idle` + `_jump` (12f).
  Island levels `island_2/3`, Christmas `{scene}_xmas`, `mascot_xmas_idle/_wave`, `objects/hat_santa.png`.
- **Asset refresh (Nov 2026)**: `wb.py` action curves were enlarged (drive 12 cm bounce ±6°, wiggle ±22° + 10% pulse, fly/swim/float bigger; animals with `legs` handles trot). `mascot_idle.webp` is now a 48-frame breathing loop (blink once per loop); mascot_wave uses both arms.
  Scene foreground layers `assets/scenes/{scene}_fg.webp` (RGBA, props in the bottom ~20%) exist for the 7 worlds + island/island_2/island_3/reef; draw them above the characters.
  Numbers: `python tools/align_num.py <png folders> [--out assets/num]` re-crops every n0–n100/nq with one rule (5% pad under the idle feet, 35% headroom) so sizes and feet rows match; re-run it whenever a number is re-rendered.
  `tools/review_sheets.py` builds contact sheets + metrics into `tools/review/`.
- Scenes: 1200×750 opaque, bottom quarter is ground, nothing busy in the centre: meadow sea sky road space room night.

## Converting & publishing new art
```
python tools/convert_assets.py words   ./incoming/words --update-art   # also refreshes ART in index.html
python tools/convert_assets.py letters ./incoming/letters              # etc: upper num objects garden mascot bosses scenes
```
The converter crops every state of a character with ONE shared box (so idle/jump line up), scales to a fixed height,
and writes animated WebP. Then:
1. edit `sw.js`: bump `VERSION`; if you added a new asset folder, add its files to `CORE` (small folders only).
2. `git add -A && git commit -m "..." && git push` — GitHub Pages updates in ~1 min; the app shows a green
   "New version ready" bar.

## Read mode & reader vocabulary
- **Read** (home tile): sight words (`SIGHT`, 50 words) — L1 hear & find the word, L2 spell it (reuses the spelling screen with `sight:true`), L3/L4 build a sentence from word tiles (`SENT_EASY` / `SENT_HARD` templates + a picture noun). Progress in `store.sw`, levels in `store.lvl.read1..4`.
- `EXTRA_WORDS` in index.html lists ~140 picture words from the kids' readers. A word joins the game only when it appears in `ART` (after its 3D art is converted with `--update-art`). Voice: `tools/make_audio8.py`.

## Difficulty rules (learned from play-testing)
- Never jump a whole level inside a round. `genStretch(level)` goes only a small step past the level (L1 → up to 15, L2 → up to 30) and only at skill ≥ 0.9 or ⚡⚡ stations.
- After a success the game auto-advances (`autoNext`) as soon as the voice finishes (+0.2 s).
- Little mode ABC level 1 is "Pop the letters": floating bubbles; a popped letter says its name + sound and shows a picture that starts with it.

## Arcade (added when the kid got bored of the question → star loop)
Home tile 🎮 → `openArcade()`. All three modes use `quickQ(kind,n)` (one-tap questions: `m1..m5` maths, `word` picture→word, `letter` picture→first letter, `abc` letter match, `mix`).
- **Blitz**: 60 s, +10 × combo multiplier (×1–×5), a wrong answer costs 2 s; best score in `store.best.blitz`.
- **Boss Battle**: the 7 map bosses; boss HP 10 (+2 per earlier win, `store.bossWins`), 3 hearts, a time bar per question that gets shorter each win.
- Boss reactions (`bossHurt`, `bossLaugh`, `bossPose`): a hit = red flash, knock-back, 💥, "−1", "Ouch!"; a wrong answer = the boss laughs and heals 1 HP (green glow, "+1 💚"); ≤35% HP = bandage + trembling; 0 HP = spin-out. Dedicated art is used automatically when present: `assets/bosses/{scene}_hurt.webp`, `_laugh.webp`, `_ko.webp` (preloaded by `bossPreload`), otherwise the idle/dance/sleep pictures with CSS effects.
- Boss thinking time is personal and adaptive: `store.bossTime` (starts 16 s, range 10–30). A timeout adds 2 s for the rest of the battle and for next time (and costs a heart, but the boss does not heal); a win with no timeouts and quick answers removes 1 s. Each earlier win over the same boss removes 0.4 s.
- **Duel**: `#duel` overlay split in two halves (top rotated 180°); each player picks their own question kind, first to 7 wins.
Ideas not built yet: spending stars in a shop to decorate the worlds, shiny (rare) creatures, daily mystery box, more arcade games (falling letters, race).

## Coins, shop and decorating
- Every star earned also gives 1 coin (`store.coins`; existing players were seeded with stars/3, max 300).
- The 🛠️ Build button on the home island opens a tray (`renderBuildTray`) with 8 items per world from `DECOR` (id, name, emoji, price). Tap = buy + place; in build mode pieces can be dragged, ✕ returns them to the bag (`store.owned`). Layout in `store.decor[setId]=[{k,x,y}]` (max 14 per world).
- Art: `assets/decor/{setId}_{itemId}.webp` (static, transparent, convert with `python tools/convert_assets.py decor ./incoming/decor`); until a file exists the emoji from `DECOR` is shown.

## Resume
Every finished question stores `store.resume` (game, level/station/kind, next index, running total, and for spelling the exact word queue). Starting the same game again within 6 h — from its tile, the map station, or the green "Keep going!" bar on the home screen — continues at that question. Cleared when the round ends. The update bar is hidden while a round is on screen (`body.ingame`).

## Can the kid tell what the picture is? (blind naming test)
In Dec 2026 a blind test (unlabelled, shuffled sheets) named only 73% of 349 pictures correctly. Almost every miss was not bad art but an **ambiguous word**: the picture shows "a bird", the word is hawk / crow / dove / quail / heron…
- `AMBIG` (index.html) lists those 94 words; `CLEAR(w)` = has art and is not ambiguous. Picture-only contexts (Hunt, Arcade word/letter questions, Little mode Words/Match/ABC, Read sentence nouns) use CLEAR words only.
- Spelling uses every word, so there the word must be *heard*: it is spoken at the start, again whenever the picture or the 🔊 "What is it?" chip is tapped, and automatically every ~6.5 s while the child is idle. Hunt cards have a small 🔊 to hear a picture's name without choosing it.
- Before pushing new word art run the skill in `.claude/skills/blind-naming-test/` (`python tools/blind_sheets.py`).

## Art quality skills (`.claude/skills/`)
- `toy-lookdev` — the one lighting / material / edge / colour recipe every render must use (implementation belongs in `tools/blender/lookdev.py`).
- `reference-and-critique` — feature card from real references before modelling, 12-point rubric after the first render.
- `blind-naming-test` — unlabelled naming test; decides between "remake" and `AMBIG`.

## iPhone stability (Dec 2026: frequent crashes on iOS, none on Android)
Safari kills a page that uses too much memory, so the game now keeps less alive at once:
- `sw.js`: art and sound live in ONE long-lived cache (`wnl-assets-1`); only the shell cache is named after `VERSION`. A release no longer re-downloads ~860 files (that used to happen in parallel on every update). Pre-caching runs four requests at a time. A cached asset older than a day is refreshed in the background, so re-rendered art still arrives. Keep the `const VERSION='vNN';` and `const CORE=[…];` lines in this exact form — the tools edit them.
- `show()` empties the home island whenever another screen is shown (and rebuilds it on return); the sticker album lazy-loads its pictures (`IMG_LAZY`).
- `IOS` flag (`html.ios`): no CSS filters on animated sprites; at most 5 creatures walk at once (`MAXMOVE`; 7–9 elsewhere), the rest stand and take turns; only six sleepers / seven dancers are animated; a race has at most nine runners (flyers first).
- If you add something that shows many animated WebPs at once, cap it the same way.

## Medals
`MEDALS` + `medalEarned()` in index.html; art `assets/objects/medal_{name}_{idle,spin}.webp`; earned medals in `store.medals`; shown in the album and awarded by `checkMedals()` after a round or a hatch.
Read-mode action sentences use `assets/mascot/mascot_{verb}.webp` (`VERBS`).

- Read level 2 ("Listen and spell") draws from `SPELL_CONTENT` (verbs, adjectives, colours, mom/dad…) plus at most one function word per round (`listenSpellQueue`). Verbs in `VERBS` make the mascot act the word out. Voice: `tools/make_audio12.py`.

## Parent report, limits, hints
- `store.log[date]={secs,stars,words[]}` feeds Settings → Parent report (7-day minutes, learned / tricky words, math skill) and the Monday weekly recap.
- `store.limit` (minutes/day) shows the bedtime overlay; a grown-up holds the button for 5 more minutes.
- First-time hand hints: `root.tut.{home,spell,math,hunt}`; `pointAt(el)` / `tutDone(k)`.
- Auto-advance: `autoNext(btnId)` runs after every success (spell, count, read, hunt, little). It shows the Next button and then clicks it by itself once the voice is done
  (min 2.4 s, waits while any `.overlay.on` popup is open, 12 s cap). Tapping Next still skips ahead.
- `readyGo()` plays a "Ready? Go!" before each round. `celebrate(level)` picks one of four celebration effects.

## Sound effects & music
`assets/sfx/*.mp3` and `assets/music/{home,map,play}.mp3` — see the README in each folder for the exact list and specs.
Loaded by `loadSfx()` / `setTrack()`; every sound has a synthesized fallback, so missing files never break anything.
Praise lines `p_praise1..8` are played after a perfect word.

## Family sync
Firebase Firestore project `word-land-121a6` (config in index.html `FB_CFG`, anonymous auth). Data: `families/{CODE}/profiles/{profileId}`.
A 6-letter family code typed into Settings on each device shares all profiles. Merge is field-wise max/union (`mergeProfile`);
`resetAt` lets a reset win over older data. The Firebase SDK (compat, gstatic CDN) is loaded only when a code is set.

## Modes added later
- **Little mode** (profile flag `little`, Jaden default): 6 activities (Colors, Shapes, Count, ABC, Words, Match) × 5 levels each, `store.ll[kind]`; a round of 6 with ≤1 miss levels up, ≥6 misses levels down. See `renderLittle()`. Little home also has a Stickers tile; a correct answer in Words / Match adds that word to `store.album`.
- **Christmas** (`root.settings.xmas` auto/on/off; auto = Dec 1–Jan 6): `sceneArt()`/`mascotArt()` pick `_xmas` variants, `body.xmas` adds Santa hats via CSS and snow.
- **Collections**: `SETS` in index.html — Dino Island (16) then Coral Reef (16, `assets/dino/{sea name}_*`, egg `seaegg`, scene `reef`). State in `store.dino` / `store.sea`. Add a set = push to `SETS` + art + voice (`tools/make_audio5.py` pattern).
- **Horse Ranch** (`SET_HORSE`, 16 horses in `HORSES`): a third collection. Each profile has `theme` ('dino' | 'horse', chosen in Edit player; Jaden = horse) which decides which collection comes first in `SETS`. Art lives in `assets/dino/` like the others: `{id}_idle/walk/happy/eat/sleep/run`, the "egg" is a barn door `barn_s0..s3` + `barn_hatch`, scenes `ranch`, `ranch_2`, `ranch_3` (+ `_night`, `_fg`). Voice `horse_{id}` + `p_hatched_horse` (`tools/make_audio9.py`), sound `assets/sfx/neigh.mp3`.
- **Car City** (`SET_CAR`, 16 vehicles in `CARS`): fourth collection, also selectable as a profile theme ('car'). Art in `assets/dino/`: `{id}_idle/drive/honk/eat/sleep/run` (eat = refuelling, sleep = parked with lights off, run = zooming; `chopper` and `plane` fly, their `run` is the flying loop). "Egg" = garage door `garage_s0..s3` + `garage_hatch`; scenes `city`, `city_2`, `city_3` (+ `_night`, `_fg`). Voice `car_{id}` + `p_hatched_car` (`tools/make_audio10.py`), sound `assets/sfx/honk.mp3`.
- **Train Station** (`SET_TRAIN`, 16 trains in `TRAINS`): fifth collection / theme 'train'. Art in `assets/dino/`: `{id}_idle/drive/toot/eat/sleep/run` (`gondola` hangs in the sky; its `run` is the gliding loop). "Egg" = tunnel `tunnel_s0..s3` + `tunnel_hatch`; scenes `rail`, `rail_2`, `rail_3` (+ `_night`, `_fg`). Voice `train_{id}` + `p_hatched_train` (`tools/make_audio11.py`), sound `assets/sfx/toot.mp3`.
- **Count level 5** "Hundreds ± 1–9" (asked for by Jaron): 3-digit ± 1-digit on the keypad (`genHundreds`), numbers above 100 are drawn with digit characters and spoken as `n_{h}` + `p_hundred` + `n_{rest}`.
- **Count levels 6–8** (Dec 2026 — Jaron, 4, worked out the distributive trick by himself): 6 = *Big times* (`genBigTimes`: 11–19 × 2–9, widening to 21–49 with skill), 7 = *Clever sums* (`genClever`: multiples k+2k+3k…, runs 1+2+…+n, pairs that make ten, repeated numbers, three in a row), 8 = *Missing number* (`genMissing`: `7 × ? = 56`, `? × 8 = 56`, `56 ÷ 8 = ?`; `p.eq` lets the `?` sit anywhere in the equation). All three answer on the keypad and carry `p.steps`: the 💡 on the maths screen (`mathStep`) reveals the shortcut one line at a time (first line free), and the full working is shown after a correct answer. Arcade and Duel pick these kinds up once the level has a star (`arcadeKinds`). Voice words for level 8: `tools/make_audio13.py`.
- **Count level 9** *Many ways* (Dec 2026): no clock, no keypad. One problem plus 4–6 cards; find every card that makes the same number (`WAYS`, a fixed ladder of 24 problems; `store.wayN` = solved so far, afterwards random from problem 7 up). A wrong card shows its own value and is greyed out; 💡 lights one right card and costs a mistake. × / ÷ parts are drawn in a tinted bubble so precedence is visible. Not used in Arcade or Duel.
- **Count levels**: 1 = up to 10, 2 = up to 20 (no two-digit sums beyond 20, by request), 3 = times tables 2–8 (four choices), 4 = nines + mixed 6–9 (keypad). `store.mf` tracks every multiplication fact (`r` right / `w` wrong); `pickFact()` brings weak facts up more often; the parent report lists them.
- Creature images retry on load errors and fall back to the idle picture — never to an emoji unless the idle file itself is missing (`dinoEl`).
- **Hints**: the 💡 button is gated by `hintGate()` — in spelling the first tap only plays the word and the next letter's sound, the second tap (after a 6 s recharge) shows the tile; spamming does nothing.
- **Full-screen play mode** (🔍 on the home island, `setIslandFull`): the island becomes a fixed full-viewport playground. `islandMetrics()` sets `ISLK` (scale `k`, toolbar height `gb`, ground depth `gmax`); creatures roam in depth (`gy`, smaller when further away). Toy box per world in `PLAY` (foods + tools): pick a food and tap the ground or a creature; 🤚 pet, 🪥 brush (rub), 🧽 wash, 🎵 dance, 🏁 race, ⚽ ball. Creatures show thought bubbles (`setWant`) — giving the right thing earns a 💖 (`careHeart`; every 4 hearts = +1 ⭐, max 6 stars a day). Each creature has a favourite food (😍). Horses/dinos sometimes leave a 💩 to tap away. Placed decorations are interactive (`decorTap`, `DECOR_FOOD`, `DECOR_LEAP`): apple tree / hay / carrots / trough hand out food, creatures hop over the jump or ramp; long-press a decoration to enter Build mode.
  Optional extra animations listed in `PLAY[world].extra` are used when `assets/dino/{id}_{drink|groom|roll}.webp` exist, with silent fallback to eat / idle / happy. All 16 horses have them (Dec 2026; `roll` = shaking dry after the wash).
- All creature art in `assets/dino/` faces **right**. The engine flips the sprite (`scaleX(-1)`) only when a creature moves left — keep new art facing right.
- **Stable close-up** (`openStable(name,tool)`, `#stable`): on the Horse Ranch in play mode, tapping a horse with 🧽 or 🪥 opens a full-screen stall with that one horse drawn large. Bottom row = categories (`ST_CATS`), row above = that category's tools (`stTools`): **clean** (soap → bubbles, rinse → shake dry + shine, brush), **food** (every second feed may leave a 💩 to tap away), **dress** (`ST_WEAR`: head / neck emoji + coloured blanket in `store.hc[name].wear`; head + neck also show on the ranch sprite), **care** (🩹 bandage scratches, 🩺 heart scope with ECG, 🌡️ thermometer — sometimes a fever to cool with the 🧊 pack, 🩻 x-ray window that shows bones under the finger, 🔦 torch: the stall goes dark and three leaves must be found), **tricks** (`stTrick`: somersault, flaming hoop, disco dance, balloon float, magic hat that swaps the headwear, giant/tiny), **ride** (`rideStart`: meadow → forest → beach; tap = jump, tap again = double jump; fences/logs/balloons/big star give ⭐, carrots 🥕 feed the horse, puddles splash; after two missed fences the horse jumps by itself; 8+ stars wins a 🏅) and **sleep** (dark stall + lullaby). With no tool in hand, touching the horse pets it. Meters in `store.hc[name]` drift down slowly with real time. Finishing an activity gives a 💖 once per visit (`STB.done`).
- **Island life** (`startIslandLife`): creatures wander/idle/chat, `eat` when food is dropped (tap ground), `run` when playing chase, `sleep` at night (20:00–06:00 or the ☀️/🌙 toggle; scenes `*_night` + `*_night_fg`). Poking a sleeper wakes it briefly.
- **Island stages**: island / island_2 / island_3 by hatched count (6, 12).

## Voice
To add voice lines run `python tools/make_audio3.py` (needs `pip install edge-tts`, internet) — it writes into `assets/audio/` and skips files that exist.
Pre-recorded with Edge TTS voice `en-US-AnaNeural` (scripts in the chat history: `make_audio.py`, `make_audio2.py`).
Keys: `w_{word}` (word), `s_{word}` (spelled celebration), `l_{letter}` (name), `f_{letter}` (phonics sound),
`n_{0-100}`, `x_{0-100}` (excited), `q_{a}p{b}` / `a_{a}p{b}` (whole addition question/answer ≤20; `m` for minus),
`p_*` phrases, `p_combo3/5/8`. `say(keys, fallbackText, altKeys)` in index.html plays a sequence; missing files fall
back to `altKeys`, then to the browser's speechSynthesis.

## Design rules (please keep)
- Kid-first: huge tap targets, no text he must read, every success has sound + motion + confetti.
- Home shows only: Adventure hero, Spell, Count, Today's quest, Stickers, garden. Parent stuff lives behind ⚙️.
- No counting objects / clutter in the math stage — the number characters ARE the visual.
- Audio must be unlocked by the ▶ start button (mobile autoplay rules). Never autoplay before it.
- Keep `index.html` self-contained; relative asset paths (`assets/...`) because the site lives under `/word-number-land/`.
- Test at 420×900 (phone), 1180×820 (iPad landscape), 1280×900 (desktop) before pushing.

## Ideas not yet built
Parent dashboard (per-word accuracy, time limits, custom words), toddler mode for Jaden, listening-only spelling,
find-the-wrong-letter, number-merge animation (3 + 4 walk together → 7), scene "bosses" at the end of each world,
treasure-chest opening animation, 11–20 as single characters, animated operator symbols, hats/accessories shop.

## Blender pipeline (in the repo since Nov 2026)
`tools/blender/` holds the headless scripts for the two collections and the night scenes (see its README): `render_char.py`
renders idle + walk/roar (swim/happy) + **eat / sleep / run** for one character with a single camera; `render_scene.py` renders
`island_night`, `island_2_night`, `island_3_night`, `reef_night` and their `_fg` layers. Every dino / sea creature now has
`{name}_eat|sleep|run.webp` in `assets/dino/`. Sleep is a lying-down breathing loop (frame 1 is not idle — cross-fade in/out).
- Asset sizes (Nov 2026 slimming): `convert_assets.py` now uses words/dino height 320, bosses 420, animated WebP quality 74.
  `python tools/slim_reconvert.py ./incoming <other png roots>` re-converts only characters whose source PNGs match what is committed.
- Added art: mascot verbs `mascot_{run,jump,swim,eat,look,play,go,sit,read,kick,catch,hug}.webp`, scene `library` + `library_fg`,
  lowercase `{letter}_no.webp` (head shake), medals `assets/objects/medal_{words50,words100,words200,math,hunt,read,dino,sea,streak7,map}_{idle,spin}.webp`.
