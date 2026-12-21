# Brief — sound kit, in-picture pass, version 2 (G0)

**Why v2.** The owner watched `bible/sound-kit-picture-v{1,2,3}.mp4` on 2026-11-19 and the test failed for two reasons.

1. **The sounds were not placed on actions.** The footage is a 5 s push-in over a still image followed by another push-in over the same still. Nothing happens on screen at 1.5 s or 2.5 s, so the tick and the pop played against no event and the whole set read as random. The times in the v1 brief were picked in advance — my mistake, not Sound's. `sound-recipe` section 4 step 1b now forbids this: the event list comes first, the footage must contain real events, and sync is checked frame by frame before reporting.
2. **The hit is wrong as a hit.** earshot's `pro_impact/deep` is "beads dropping with a deep impact behind it" and all three variants are seeds of the same synthesis, so no seed fixes it. The kit's hit must be a **real recording**. See `sound-recipe` 4.1b, "The hit must be a real recording".

The five v1 files are superseded. Leave them on disk; the new key supersedes `bible/sound-kit-picture-key.md`.

Read `sound-recipe` section 4 step 1b in full before starting. **0 credits for every step** (Remotion and ffmpeg only; Openverse is free).

## Step 1 — Editor: build the test reel
Progress file: `ops/progress/editor-sfx-reel.md` (step list first, tick as you save).

The approved motion test has no events to hang sounds on, so build a short reel that does. Remotion, style I look (`bible/style-test/I-lock-rules.md`), reuse existing plates (`bible/style-test/lock-test/I/shot-3-2k.png`, `exec-cutout-2k.png`) — generate nothing new.

`bible/style-test/lock-test/I/sfx-reel.mp4`, 1920x1080, 30 fps, about 14 s, no audio, with one unmistakable event per role, each separated by at least 1.0 s of nothing so the owner can hear each in isolation:

| Role | Event on screen |
|---|---|
| whoosh.short | a power-map ownership line draws on across the frame (about 0.5 s) |
| pop | a power-map node appears |
| tick | a date or counter steps up, 3 steps, about 0.3 s apart |
| hit | a hard cut to a different shot, with a number card landing on the cut |
| riser + whoosh.long | a 2.5 s push or build into the cut above (its peak on the cut frame) |
| sting | the title card lands on the last beat |

Write `events.json` the same shape `render_motion.py` produces (type, frame, time, what), next to the reel, and list every event with its frame and time in `sfx-reel-notes.md`. Check the render by looking at frames (`edit-and-finish` section 0): each event is visible and lands on the frame `events.json` claims. Report the path, the event table and 0 credits.

## Step 2 — Sound: new hit candidates (real recordings)
Progress file: `ops/progress/sound-hit.md`.

1. Find real-recording hit candidates with `openverse_sfx.py search` / `get` (CC0 and Public Domain Mark first, CC BY only with a credit line; never BY-SA/NC/ND). Try at least these: `ledger book slam`, `heavy book close`, `rubber stamp`, `wooden desk thud`, `leather book drop`, `felt thud`, `drawer slam`, `gavel`. Save into `library/sfx/openverse/impact/` and log every file in `credits.csv` as the script does.
2. Keep **6 candidates**. Each one: trimmed to a single clean event, no secondary event in the tail (that is what the owner heard in the earshot hit — check with `earshot sfx check` and by looking at the envelope), 48 kHz, peak-normalised, under about 0.8 s, low and felt rather than bright and clicky.
3. **Defect pass (audio only), hit alone.** One file, the 6 candidates in order with about 0.9 s gaps, plus `bible/hit-candidates-key.md` naming each in order with its source and licence. Tell the owner the question: real not synthetic, clean, one event only. No picture in this file; it is only to throw out the broken ones.
4. Report both files and wait. Do not put any candidate in the kit yet.

## Step 3 — Sound: in-picture pass (after step 1 and the owner's step-2 answer)
Progress file: `ops/progress/sound-kit-picture-v2.md`.

Follow `sound-recipe` 4.1b exactly: event list first (from the reel's `events.json`), then shape each sound to its action, then check sync frame by frame.

- Variants 1-3 of whoosh, pop, tick, riser, sting from the existing kit renders; the hit comes from whichever candidates survived step 2.
- One video per variant set: `bible/sound-kit-picture2-v1.mp4`, `-v2.mp4`, `-v3.mp4`. Then one extra file per surviving hit candidate, built on the variant set the owner liked best if he said, otherwise on v1, so the hit can be judged against the cut on its own.
- Kit about 12-18 dB under where narration will sit.
- `bible/sound-kit-picture2-key.md`: for each sound, the event it lands on, the frame and time, the alignment used, the gain, and which frames you looked at to confirm sync. Say plainly that the question is "does each sound belong with its action, and which variant".
- Checks before reporting: every file decodes, audio present, no clipping, and the sync check above. Say what you could not judge (you cannot hear).

## After the owner picks
The Channel Architect records the chosen variant per role, and the chosen hit with its licence, in the bible as a bible change. A CC BY hit needs its credit line in `sfx-credits.md` and in every description. `pro_impact/deep` is retired as the hit role in `bible/sound-kit.json`.
