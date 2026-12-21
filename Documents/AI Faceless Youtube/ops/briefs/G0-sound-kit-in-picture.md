# Brief — sound kit, in-picture pass (G0)

Owner verdict on the audio-only defect pass (2026-11-19): the kit is **usable but not locked**. One flag: **hit, variant 2** ("pro_impact/deep") sounds like beads dropping with a deep impact behind it — that is the secondary event earshot's audit already flagged in the hit tails. Treat hit variant 2 as rejected unless the in-picture pass proves otherwise.

Method: `sound-recipe` section 4, "Set up once (G0)", step 1b, in-picture pass. No credits. ffmpeg only.

## Sound — job
Progress file: `ops/progress/sound-kit-picture.md` (write the step list first).

1. Read `sound-recipe` section 4 step 1b, `bible/sound-kit-audition-key.md` and `bible/sound-kit.json`.
2. Source footage, already approved by the owner: `bible/style-test/lock-test/I/motion-test-v2-slow.mp4` and `motion-test-v2-fast.mp4` (5.0 s each, 1920x1080, 30 fps). Don't re-render or re-generate anything.
3. For each of the 3 variants of **whoosh, hit, tick, pop, riser, sting**, build one short video per variant set (3 videos total, variant 1 / 2 / 3), each placing that variant's sounds on the footage:
   - slow clip: whoosh at the start of the push-in, tick at ~1.5 s, pop at ~2.5 s, hit on the end cut.
   - fast clip joined after it: riser into it, sting on the last frame.
   - Place with `adelay` + `amix`; kit sounds about 12-18 dB below where narration will sit (no narration in the test, so aim for the same relative level, not loud).
4. Name them `bible/sound-kit-picture-v1.mp4`, `-v2.mp4`, `-v3.mp4`, and write `bible/sound-kit-picture-key.md`: which variant each file uses, what sound lands at what time, levels used.
5. Also make one variant-2 file **with the hit replaced by variant 1 or 3**, so the owner can hear whether the beads-and-impact problem is audible against picture. Name it and note it in the key.
6. Check each render before reporting (`edit-and-finish` section 0 rules apply to any render): the files play, the audio is present, nothing clips.
7. Report to the Showrunner: file paths, what is on each, levels, 0 credits, and that the owner now picks the kit by picture.

## After the owner picks
The Channel Architect records the chosen variant per role in the bible as a bible change (the kit is a bible value; `sound-recipe` says changing it later is a bible change). Rejected variants stay in `library/sfx/channel-kit/` but are not registered as the main tier.
