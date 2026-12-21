---
name: shot-design
description: Turns the final script into a timed shot list with keyframe and motion prompts locked to the channel's graphic-novel visual system — shot kinds (most motion made cheaply in the edit: LAYERED cut-outs and reusable LIBRARY clips; new video only for the first minute and the WOW), the library-first rule, character sheets and continuity, the power-map spec and renderer, the wow shot, rare flagged photoreal shots, shot lengths and per-shot credit estimates. Use when writing 06-shotlist.md and 06-powermap.json, or designing any keyframe or motion prompt.
---

# Shot design

Input: `04-script-final.md` (the version the owner approved in the script session), the bible (visual system, palette, characters), `03-factsheet.md` (players, relationships), `library/index.md`.
Output: `06-shotlist.md`, `06-powermap.json`, rendered map previews in `07-keyframes/map/`.
Done when every narration line has a shot, the library was checked first, and the total estimate fits the credit cap.

## 1. Shot kinds — pick the cheapest kind that does the job

Real video is the most expensive thing we make. **Most motion comes from the edit (Remotion), not from video models.** New video clips are spent on the first minute and the WOW, nothing else unless the library can't cover it.

| Kind | What it is | Credits | Use for |
|---|---|---|---|
| **LAYERED** | Background plate + cut-out characters/props (transparent PNGs), moved in Remotion: parallax camera, slide/pop entrances, idle sway/bob/breathe, dust, falling papers, flicker | images only, often 0 (library) | **The workhorse after the first minute**: people arriving, confrontations, reactions, crowds, places with life in them |
| **LIBRARY** | A reusable clip from `library/clips/` (made once, reused every episode) | 0 | Recurring actions: handshake, signing, trading-floor panic, factory line, phones ringing, money moving |
| **STILL** | One keyframe + a camera move done in the edit (push, pan) | image only | Establishing places and objects, quick cutaways |
| **ANIMATED** | New keyframe animated image-to-video | image + video | **First minute only**, or a moment where real motion carries the meaning and nothing in the library fits |
| **MAP** | Power-map state, rendered by script (never generated) | 0 | Every ownership / board / money / control change |
| **TEXT** | Title, date, number or quote card, animated in Remotion | 0 | Dates, key numbers, quotes on screen, the WHAT IF tag |
| **WOW** | The one hero shot/sequence, may chain 2–3 clips | highest | "The move" or the biggest reveal |
| **PHOTOREAL** | Realistic generated shot of a place or object — **never people** | image + video | Max 3 per episode; flagged `DISCLOSE` for QA |

**Target mix for a 13-minute episode (~130–170 shots):**
- **First 60 seconds:** ANIMATED and WOW-grade motion is allowed for most shots (it's the retention-critical minute).
- **After the first minute:** LAYERED ~40%, LIBRARY 10–20%, MAP ~15%, STILL ≤ 15%, TEXT as needed, ANIMATED ≤ 5% (each one justified in its `Flags:` line), 1 WOW, ≤ 3 PHOTOREAL.
- No two LAYERED shots in a row with the same camera move and the same entrance. Vary them.
- **Crowds of more than 5 people are LAYERED shots built from library cut-outs** (an empty or silhouette-only background plus approved figures at different depths), not generated crowds. It's cheaper, and with a strict face rule (round heads) it's the only way crowds never drift.

## 1a. Library first

The channel's `library/` (beside `episodes/`) holds reusable pieces in the bible's style, listed in `library/index.md`:
- `library/backgrounds/`: empty plates (boardroom, trading floor, factory, harbour office, street at night, bank lobby…).
- `library/cutouts/`: transparent PNGs of generic characters (the bible's recurring archetypes: executives, bankers, traders, workers, crowd groups) in a few poses, and props (briefcase, contract, phone, stacks of money, ship, car silhouette).
- `library/clips/`: short reusable video clips, ideally loopable, with no identifiable named person.

**Before designing any shot, check `library/index.md`.** Use a library piece when one fits; only design a new asset when nothing does. When a new asset would obviously recur (a new archetype pose, a new place type), mark it `LIBRARY-ADD` in its `Flags:` line so Production saves it to the library. **Up to 3 new library clips per episode** may be budgeted as ANIMATED shots marked `LIBRARY-ADD`. That's how the library grows and each episode gets cheaper.

A real person in the story is their bible character (`bible/characters/`), never a generic archetype passed off as them. Their cut-outs live in `bible/characters/<slug>/cutouts/` and are reused in every episode they appear in.

## 2. Timing

- Use script_check's computed timeline (150 wpm) for first timings; the Editor re-times to the recorded narration.
- Shot length: **first minute 2–5 s; after that 4–8 s; WOW up to 12 s.** This is how `retention-playbook` pacing is met.
- Video models generate ≥ 3–5 s; for shorter ANIMATED shots generate the model minimum and note `trim to N s`.
- Every narration sentence is covered; a sentence may span shots, a shot never spans two blocks unless it's a MAP hold.

## 3. Visual system lock

Copy the bible's visual system into a **STYLE BLOCK** at the top of the shot list and paste it, unchanged, into every keyframe prompt. Example shape (the real values come from the bible):

> graphic-novel illustration, [variant A: heavy black inks, hard shadows, cross-hatching, halftone texture | variant B: painterly brushwork, soft dramatic light, visible brush texture], original stylized characters with simplified serious faces (no realistic skin, no likeness of real people, never cute or chibi), cinematic composition and depth, limited palette of [hex list], 16:9, no text, no letters, no logos, no photorealism

Rules:
- **Never ask an image model for words.** Names, numbers, dates and labels are added in the edit or by the map renderer.
- Real people appear only as their bible character (`bible/characters/<slug>.md`). No real faces, no likenesses, no real logos inside generated images.
- Camera language per bible: slow push-ins for tension, lateral tracks for time, locked frames for the board. One camera move per shot.
- Screen direction: in a rivalry, side A stays left and side B right for the whole episode. Note it in the style block.

## 4. Characters and continuity

- Each recurring character has a sheet in `bible/characters/` with a Higgsfield **reference element id**. Put `<<<element_id>>>` in the keyframe prompt where the character appears (supported image models include `nano_banana_pro`, `gpt_image_2_6`, `seedream_v4_5`; check `manage_reference_elements` notes for the current list).
- A new character needed by this episode: write its sheet (who it stands for, signature colour, silhouette, props) and add a `NEW CHARACTER` line in the shot list; Production generates the sheet and element first, and it goes to the owner at G3 with the keyframes.
- Continuity notes per shot: wardrobe era, props carried over, time of day.

## 5. Prompts

**Keyframe prompt order (graphic novel):** STYLE BLOCK → shot size & angle → characters (element refs, pose, expression in graphic-novel terms: brow shadow, jaw set, eye direction) → action frozen mid-moment → environment (era, place, 3–5 readable props) → light & mood as colour (e.g. "cold blue night, one warm window") → palette accents → `no text, no logos`.

**Motion prompt (image-to-video):** one camera move + one primary action + secondary motion (paper, smoke, ticker lights), and: "keep the graphic-novel illustration style, no 3D render look, no photoreal faces, faces keep their character design, no new characters, no text". Never re-describe what the keyframe already shows. **No sound** — audio is made separately by Sound.

**Cut-out prompt (for a LAYERED layer):** STYLE BLOCK → one character or prop, full figure head to toe (nothing cropped), the pose and expression → `on a plain flat light-grey background, even light, no ground shadow, no other objects` → `no text, no logos`. Production removes the background afterwards. **Background plate prompt:** STYLE BLOCK → the place, empty of people, with room left where layers will stand (say where: "open floor space in the left third") → light & mood → `no people, no text, no logos`.

**Your existing prompt skills:**
- `cinematic-video-director` — use for ANIMATED and WOW motion prompts. Always state up front: mode I2V, single shot (or sequence for WOW), **no sound**, the beat's emotion, and the camera move, so it skips its intake questions. Remove any film-stock or lens-physics language it adds; append the style lock sentence above.
- `image-prompter-2` — built for **photorealism**. Use it only for PHOTOREAL shots. Give it a complete context block (story beat, continuity with the episode, environment & palette, aspect 16:9) so it doesn't stop to ask questions. Do **not** use it for illustrated keyframes — its realism rules (film stock, lens, grain) fight the style.

Template file with filled examples: `references/prompt-templates.md`.

## 6. The power map

The signature visual. It is **rendered by script** so names, percentages and lines are always exact and consistent across episodes.

1. Write `06-powermap.json` (schema in `references/powermap-schema.md`): nodes from the fact sheet's players, and one **state per story beat** where the map changes. Every edge carries the fact ID that proves it.
2. Render and check:
   ```
   python3 .claude/skills/shot-design/scripts/powermap.py episodes/NN-slug/06-powermap.json \
       --out episodes/NN-slug/07-keyframes/map --sheet
   ```
   It writes one 1920×1080 PNG per state (new or changed lines drawn in the accent colour) plus `map-sheet.png` for G2, and warns about edges without a fact ID.
3. In the shot list, MAP shots reference a state (`MAP state-04`) and say what the edit animates (lines drawing on, node pulse, push-in to a node).

## 7. The wow shot

Exactly one, matching the script's `wow` block. Design it as a short sequence (2–3 clips or a map move + clips), describe the moment the viewer should screenshot, and budget it up to ~20% of the episode's video credits.

## 8. Credit estimate

Get unit prices from the Higgsfield `estimate_image_cost` / `estimate_video_cost` tools for the models and durations you plan (one call per model + duration combination, not per shot), then multiply. Count every new image: backgrounds, each cut-out, stills and keyframes (a library piece costs 0). Add 25% for retries.

**Episode budget:** the bible's credit cap decides. Until the bible sets one, aim for **≤ 800 credits per episode**, falling toward **≤ 500** as the library grows. If the total exceeds the cap, cut in this order and say so in the summary: ANIMATED after the first minute → LIBRARY or LAYERED; new backgrounds → library backgrounds; new cut-outs → library cut-outs; then fewer first-minute clips (never the WOW).

## 9. Shot list format (`06-shotlist.md`)

```markdown
# Shot list — Episode NN — for script v[N]
Summary: 148 shots · first minute 16 (ANIMATED 11) · after: LAYERED 58 (44%) · LIBRARY 21 · MAP 22 · STILL 17 · TEXT 9 · ANIMATED 3 · WOW 1 · PHOTOREAL 0
Library: 41 pieces reused · 9 new LIBRARY-ADD (6 cut-outs, 1 background, 2 clips)
Estimate: images 52 new × 1.5 = 78 · video 17 clips ≈ 480 · +25% = 700 / cap 800
Wow shot: S097–S099 — [one-line description]
New characters: none
Style block: [pasted from the bible]

### S001 · B01 · 00:00.0–00:03.5 · 3.5 s · ANIMATED
Narration: "For a few hours in October 2008, …"
Characters: trader-generic (<<<element_id>>>)
Environment: Frankfurt trading floor, 2008, night
Camera: slow push-in
Keyframe prompt: [full prompt]
Motion prompt: [full prompt] — trim to 3.5 s
Model: image nano_banana_pro · video seedance_2_5 (480p draft → 1080p)
Est. credits: 2 + 30
Flags: —

### S014 · B03 · 00:41.0–00:46.0 · 5.0 s · MAP state-02
Animate: ownership line Porsche → VW draws on, "42.6%" label fades in
Flags: —
```

Flags: `DISCLOSE` (photoreal), `NEW CHARACTER`, `TRIM`, `WOW`, `HIGH RISK` (complex motion likely to need retries), `LIBRARY-ADD` (save this asset to the library), `MOTION-NEEDED: <why>` (required on any ANIMATED shot after the first minute). `DEADPAN` marks a deadpan beat, when the bible's style uses visual humor (e.g. style I: 2–4 per episode, never on serious-harm moments, at least 2 minutes apart; rules in the bible).

LAYERED shots list their background and layers; the edit renders the motion (`edit-and-finish/scripts/render_motion.py`). Paths are relative to the episode folder, or to the channel folder for `library/...` and `bible/...`:
```
### S052 · B11 · 05:02.0–05:07.0 · 5.0 s · LAYERED
Background: library/backgrounds/boardroom-night.png
Layer: bible/characters/piech/cutouts/seated-stern.png | depth 0.5 | x 0.3 | y 0.95 | h 0.6 | idle breathe
Layer: library/cutouts/banker-standing-a.png | depth 0.8 | x 0.72 | y 1 | h 0.75 | enter right | idle sway | delay 0.4
Layer: 07-keyframes/S052_contract.png | depth 0.9 | x 0.5 | y 1.02 | h 0.2 | enter pop | delay 1.2
Camera: push-in
FX: dust, vignette
Flags: —
```
- `Layer:` options: `depth` 0–1 (1 = nearest, moves most with the camera), `x` centre and `y` bottom edge as 0–1 of the frame, `h` height as a fraction of the frame, `enter` left/right/bottom/top/pop/fade/none, `idle` sway/bob/breathe/none, `delay` seconds, `flip`. Nearer layers are drawn on top.
- `Camera:` push-in, push-out, pan-left, pan-right, drift, shake (shake for a shock beat, max 1 s worth), none. `FX:` any of dust, papers, flicker, vignette.
- Up to 4 layers. A new cut-out in an episode is named `07-keyframes/S###_<what>.png` and needs a keyframe prompt (on a plain flat background, full figure, nothing cropped) in its own `Layer prompt:` line.

LIBRARY shots name the clip; add `| loop` for a loopable clip longer shots can repeat:
```
### S060 · B12 · 05:40.0–05:44.0 · 4.0 s · LIBRARY
Clip: library/clips/trading-floor-panic-a.mp4 | loop
```

TEXT shots carry their content on lines under the header, which the edit renders directly (`edit-and-finish/scripts/render_motion.py`):
```
### S031 · B07 · 03:12.0–03:15.0 · 3.0 s · TEXT
Text: "€30 billion in two days"
Kicker: "28 October 2008"
### S044 · B09 · 04:40.0–04:46.0 · 6.0 s · TEXT
Quote: "<verbatim, from a fact-sheet row marked quote>"
Speaker: "<name, role>"
Source: "<publisher, date>"
```
Keep `Text:` ≤ 6 words; quotes ≤ 30 words. MAP shots need only `MAP state-NN` in the header: the animation (nodes in, lines drawing, highlight pulse, push) comes from the state data, and its sound cues come with it. For Shorts, also write `06-powermap-vertical.json` (same states, nodes re-positioned for 9:16, see `shorts-and-reels`).
