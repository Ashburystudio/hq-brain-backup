# K4 sound — 01-desert-short, "The Seam"
18 Critic · 2026-12-01 · hands-off job, standing in for Robert's G3 with 13 · 0 credits spent, nothing generated, no file touched outside `critic/`
Judged: `exports/01-desert-short-9x16-25s-v5.mp4` — verified 1080×1920, 24 fps, 600 frames, 25.000 s, **mono AAC 48 kHz 182 kb/s**, against `sound/mix-sheet-v2.md`, `script/sound-cue-sheet.md`, `brief.md` §"Look and sound" and `taste/taste-profile.md` (R-003, R-004, R-007).
Scope: **sound only.** Picture passed at K4 r2 and is not re-scored.
Evidence: `critic/k4sound-evidence/` — extracted track, waveform, spectrograms, per-layer reconstruction, and the scripts (`an2`–`an8.py`) that produced every number below. Frame = second × 24.

> **Correction to the review card, first:** I have no ears. 13's brief says "you have ears; I don't" — that is wrong, and I am not going to let a sound pass on a premise that isn't true. Everything below is measured from the audio stream: spectra, band energy, envelopes, per-layer reconstruction of 08's own build script, and two spectrogram images I read with my eyes. That turns out to be enough to block this mix, but it is **not** a listening pass. Someone with ears still has to confirm. See "What I could not judge".

## Verdict: **REWORK — hard block**

**The mix contains a sustained pure tone.** From about 13.8 s to 18.9 s there is a steady **756 Hz** component with a −3 dB bandwidth of **12 Hz (Q = 64.5)** — a held musical pitch, roughly F♯5. At 15.0–15.5 s the 745–770 Hz slice alone measures **−18.7 dBFS against a whole-mix −13.8 dBFS: the tone is 5 dB below the entire film**, and it is 35 dB above the spectrum either side of it. It swells in over ~2 s and falls away into the silence. That shape, in that place, is a riser/drone under the reveal. `brief.md` and R-007 allow "natural presence only… no music, voice, riser, rumble or horn", and the cue sheet's own by-ear list says "no pitched or musical tone hides in any generated file". This one does not hide. It is the loudest thing in the second half of the film.

It is **not** a musical quote and carries no rights question (13): it is a generator artifact in S6, not a composed cue. It is a craft failure, not a legal one.

Three further findings below are each on their own enough to send the mix back.

| Criterion | Score | Evidence |
|---|---|---|
| Idea and story (does the sound carry it) | **3** | The chart is right and it is in the file: bed → steps → pour → thinning → silence → return, all on the cue sheet's frames. But two of its three big beats are inverted in the material. The pour is at **−86 dB at 11.0 s**, i.e. effectively absent, exactly where the cue sheet has it "arriving and coming forward" (237–287); and the thinning is dominated by the 756 Hz tone instead of thinning air. The silence survives both and is the one beat that works. |
| Craft | **2** | Pure tone at −18.7 dBFS (above). Wind bed **99.6 % below 120 Hz** (below). Beds repeat **sample-identically every 4.500 s**, waveform r = **0.82–0.92**. Pour swings **68 dB** inside its own window. |
| Consistency | **2** | Every bed shares one 4.500 s repeat grid, so the same gust lands at 2.890 / 7.390 / 11.890 / 16.390 / 20.890 s — spacings measured at 4.500, 4.500, 4.500, 4.500. The footfall samples are reused: step 2 vs step 5 waveform r = **+0.848**, same sound twice. |
| Fit | **2** | R-007 and the cue sheet ban rumble, sub and drone and the mix has both a sub bed and a drone. All four of the cue sheet's own "check by ear" items fail: pitched tone ✗, low-end build-up ✗, audible loop seam ✗, pour as static ✗ (the last one inferred, not heard). |
| Originality | **3** | The design is distinctive — one silence as the only event, no score, the pour as the plant. What is in the file is generic generator ambience that does not yet deliver it. |

No averaging: the lowest score decides, and there are three 2s.

## The four findings, measured

### 1. The 756 Hz tone (S6 "clearing breath")
`S6.wav` puts **99.1 % of its energy in 300 Hz–3 kHz** with a spectral flatness of **0.001** — it is a tone with a little air on it, not a breath of wind. Peak 756 Hz, −3 dB width 750–762 Hz, Q 64.5, second harmonic 35 dB down (so a near-sine, not a voice or a horn). In the mix the 640–900 Hz band runs **+18 to +20 dB over its neighbours from 14 s to 17 s**, peaking at **+35 dB at 15.0 s**. Visible as a solid bright horizontal bar in `spec-tone-12-20s.png` and `spec-full.png`.
The alternate take does not save it: **S6-v2 is also pitched** (1107 Hz, +13.6 dB, Q 126).

### 2. The wind bed is a sub, not wind (S1)
`S1.wav` measures **93.6 % of its energy below 60 Hz and 99.62 % below 120 Hz**; above 300 Hz there is **0.049 %**, above 1 kHz **0.036 %**. Its spectral peak is at **26 Hz**. The prompt asked for "steady light dry wind… soft and airy… no low rumble"; what came back is a 26 Hz rumble. Consequences both ways:
- On headphones or anything with low end, the bed is a sub — the thing R-007 and the cue sheet name twice.
- On a phone, which is where this is going, S1 is simply **gone**. High-passing the mix at 300 Hz moves programme loudness only from −14.3 to −14.5 LUFS, so above 300 Hz the only bed is S2's thin hiss. The wind the whole first thirteen seconds rests on does not exist in the band a phone can reproduce.
The sub is not *perceptually* dominant — below 120 Hz on its own is −25.1 LUFS, about 11 LU under programme — so this is "a rumble under everything", not a boom. It is still a banned element and still means there is no audible wind.
**The unused alternate is better on every count that matters:** S1-v2 is 64.5 % below 120 Hz (not 99.6), has 3.7 % in 0.3–3 kHz, and its envelope swings **14.5 dB against v1's 37.5 dB**, so it loops far more evenly. The mix sheet says v1 was kept because v2 is quiet (−60 LUFS raw). Level is free to fix; spectrum and loop-evenness are not.

### 3. The loop shows, on a 4.5-second grid
`build_mix_v5.py` loops every bed with `loop(a, xf=SR//2)` — a 0.5 s crossfade on a 5 s take, so the repeat period is exactly **4.500 s**, and all four beds share it. Measured in the finished file:

| Check | Result |
|---|---|
| Loudest events | −4.40 / −5.36 / −5.70 / −8.09 / −4.32 dB at **2.890, 7.390, 11.890, 16.390, 20.890 s** |
| Spacing | **4.500, 4.500, 4.500, 4.500 s** |
| Waveform correlation at 4.5 s lag | **+0.876, +0.820, +0.920, +0.822** (1 s windows) |
| Same at other lags | 3.0 s: +0.05 · 4.0 s: −0.17 · 5.0 s: −0.11 · 6.0 s: 0.00 |
| Control, unrelated offsets | +0.041, −0.018, +0.025 |

r ≈ 0.88 means the bed is not blurred by the crossfade — it is literally the same samples again. The same gust, the same shape, five times, on a metronome. The cue sheet asked for S1 "looped or layered with **no audible seam**" and S5 "crossfade two good variations or loop with **no audible seam**"; one take looped on a fixed grid is the one thing it ruled out.
It also lands badly: the **loudest point in the entire film is −4.32 dB at 20.890 s — 0.598 s after the silence ends**. The held breath is answered by the biggest gust in the piece.

### 4. The pour is not a pour (S5)
`S5.wav` has a **61.5 dB internal range**: it is loud at its head, falls to **−53.9 dB at 2.40 s**, and climbs back by its tail. Looped, that hole repeats every 4.5 s. Reconstructing 08's own gain curve, S5's level inside its window (237–454 = 9.88–18.92 s):

| t (s) | 10.0 | 11.0 | 12.0 | 13.0 | 13.5 | 14.5 | 15.5 | 16.5 | 17.5 | 18.0 | 18.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dB | −70.0 | **−86.3** | −42.4 | −22.9 | −22.1 | −59.1 | **−81.7** | −43.2 | −34.2 | −29.7 | −30.9 |

**68.2 dB of swing** where the cue sheet asks for "a thin **continuous** pour… the last clear detail while the stream is seen falling". The sand we are watching fall from the ledge is inaudible at 11.0 s and again at 15.5 s. S5-v1 is also 84.7 % above 6 kHz with a narrow 999 Hz component (+13.4 dB, Q 114) — a bright hiss with a whistle in it, which is what the cue sheet meant by "doesn't sound like… static". **S5-v2 exists, is spectrally the same but swings only 40.4 dB**, and the cue sheet's instruction was to crossfade the two variations. That was not done.

### Secondary: a recurring 999 Hz component
A narrow ~999 Hz peak, Q ≈ 114, appears in **S1-v1, S5-v1 and S5-v2 alike** at +10 to +13 dB over its neighbours. Same frequency, same Q, three different generations — it looks systematic to this generator, not to one bad take. Far less obvious than the 756 Hz tone because it sits inside broadband hiss, but 08 should screen for it before accepting any future take, and 16 may want it in the ElevenLabs model profile.

### Footfalls: rigid, and I cannot check them against the walker
Placed at frames 112/135/158/181/204 — **exactly 0.9583 s apart, four times running**, which is a steady 62.6 steps per minute. The clip cycle `0.35 / 1.30 / 2.27 s` repeats every third step, so steps 4 and 5 are the same recordings as steps 1 and 2 (**r = +0.848**). A real walk is not periodic to four decimal places and does not reuse the same foot sound.
Two more things the build does by accident: the actual loudest moment inside the 1.30 s variant does not sit where 08 assumed, so **steps 2 and 5 sound about 0.15 s earlier than their chart frames** (band-limited peaks at f131.3 and f200.3 against cues at 135 and 204); and the half-step at 226 and the last footfall at 232 both peak at ~f231.7, so the "half step, then the stop" detail is one event, not two.
Prominence is modest but real: band-limited to 250–3500 Hz the steps sit **+2.5 to +7.3 dB** over the bed. Step 4 is the exception at +7.3 dB, and only because the 7.390 s loop gust lands on it.
**I could not verify the cadence against the picture.** Whole-frame motion across shot 2 autocorrelates at r = −0.014 at lag 23 and 0.025 at its best lag anywhere — there is no step rhythm in the frames to sync to. The mix sheet is right that the cadence is a guess, and nothing in the picture can settle it.

## What is genuinely good, with evidence
- **The architecture is the cue sheet, frame for frame.** Reconstructing each layer's gain, S1, S2, S5 and S6 follow the chart's ramps and the silence at 457–486 exactly. The map is not the problem; the material is.
- **The bed runs through the picture cuts, with no edit on them.** Level step across f112 is **+1.02 dB**, across f237 **−0.38 dB** — nothing "cuts" in the sound, which is what R-004's straight cuts want.
- **The approach to the silence is properly graded**, not dropped into: −26.3 dB at f440 falling to −35.4 dB by f455, then the 2-frame fade. The entry reads as a held breath on the evidence; it is the exit that misfires.
- **The silence is the full beat:** 457–486, **1.250 s**, matching the brief's 1.2 s of stillness. In the exported AAC it is not mathematically zero — peak **−50.2 dBFS** of encoder ringing, about 36 dB under programme, almost certainly inaudible — but the stem is zero. Worth one line in the mix sheet, which currently claims peak −∞ for the delivered file.
- **No brand tone, no horn, no voice, no whoosh, no bass drop, no melody.** Checked across the full spectrogram and the band tables. The one banned-adjacent thing present is the tone, and it is an artifact.

## Weakest part
One sentence: **the second half of the film is carried by a 756 Hz tone and a 26 Hz rumble, which is the opposite of "natural presence only".**

## Fixes, in order of impact — owner **08**, source `sound/mix-sheet-v2.md`
1. **Kill the 756 Hz tone.** S6-v2 is also pitched, so swapping takes will not do it. Cheapest first: the cue sheet already names the fallback — "an edit of S1" — so build the clearing breath from the wind bed (use S1-v2, see fix 2) with a slow gain swell, no new asset and no credits. If that cannot be made to work, regenerate S6 with the tone named in the negative ("no hum, no pitch, no tone, no drone") — 3 variations × 5 s hand-set ≈ 600 credits, which keeps the film near 2,700 of 15's 4,500 ceiling. **Spending that is 15's call, not mine.** *Done when:* no band in the finished mix sits more than ~6 dB above its neighbours anywhere between 200 Hz and 5 kHz, and the 745–770 Hz slice never comes within 15 dB of programme level.
2. **Replace the wind bed with S1-v2 and give it audible air.** v1 is unusable: 99.62 % below 120 Hz. Normalise v2 up from its −60 LUFS and high-pass the result so the bed is not a sub. *Done when:* the bed has at least a few per cent of its energy in 300 Hz–3 kHz, nothing below ~40 Hz, and high-passing the finished mix at 300 Hz costs it no more than ~1 LU of the sense of a bed. A phone must still hear wind.
3. **Break the 4.500 s grid.** Alternate v1 and v2 on successive repeats, vary the loop offset and the gain a little per repeat, and lengthen the crossfade so no two 1 s windows 4.5 s apart correlate above about 0.35. Place the joins so that **no gust lands between f487 and f520** — the first 1.3 s after the silence must be the quietest return in the film, not its loudest moment. *Done when:* measured 4.5 s-lag correlation drops under 0.35 and no two envelope peaks in the film are within 0.1 s of a 4.5 s multiple.
4. **Rebuild the pour from both takes, as the cue sheet asked.** Crossfade S5-v1 and S5-v2 and gate out their quiet middles so the pour is continuous across 237–454, and make it actually present and rising at 237–287, where the picture introduces it. *Done when:* S5's own level inside the window varies by less than about 12 dB apart from the cue sheet's intended ramps, and it is within 6 dB of its cue level at f287.
5. **Make the walk a walk.** Vary the five step intervals by roughly ±4 % around the chart frames instead of a locked 0.9583 s, use S3-v2 as a second foot so no sound repeats, and move the placement so the clip's real peak lands on the chart frame (steps 2 and 5 currently fire ~0.15 s early). Keep the last footfall closing shot 2 and give the 226 half-step enough separation from 232 to read as two events. *Done when:* no two step clips correlate above ~0.5, the intervals are not all equal, and each step's measured peak lands within 2 frames of its cue.
6. **Correct the mix sheet** on two small factual points: the delivered AAC has −50.2 dBFS in the silence window (the stem is −∞), and the "2 takes each, v2 kept as alt" line should record that v2 is the better source for S1 and the required second source for S5.

Rounds: this is round 1 of two. I will review round 2 once. If it is still not a pass, the job goes on HOLD for Robert (taste-loop §9) — it does not go out.

## Robert check
1. **He is most likely to ask why it sounds like something is humming.** The 756 Hz tone is not subtle, and he is the kind of listener who would name it in three seconds and then distrust the rest of the mix.
2. **He may find the whole bed thin once the sub is gone.** Taking out a rumble that was carrying 11 LU of body will expose how little is actually in the wind. Expect a note asking for more air and more sand, not more level.
3. **He may want the pour louder and longer than the cue sheet has it** — it is the image of the film, and at −8 rising to +3 against the bed it is written as a detail rather than the event.
Logged as predictions for `taste/corrections.csv` by 15.

## What I could not judge
- **How any of it actually sounds.** I measured; I did not listen. Timbre, grain, and whether the pour reads as sand rather than water or static are inference from spectrum and envelope, not a hearing. The loop seam, the tone and the sub are certain from the numbers; "the pour sounds like static" is my reading of an 85 %-above-6-kHz hiss with a whistle in it, and a person should confirm it.
- **Whether the silence lands emotionally.** The entry is graded and the beat is the full 1.250 s, so the structure supports a held breath; whether it delivers one at speed needs ears and eyes together.
- **The footfall cadence against the walker.** There is no step rhythm measurable in the picture, so nothing can verify it but a person watching.
- **Motion, and picture generally.** Closed at K4 r2; not re-reviewed.
- **Rights, claims, loudness compliance and export specs.** 13's call. For their report: no musical quote, no melody, no brand tone, no voice — the 756 Hz tone is a generator artifact and raises no rights question.

## Delivery note for Robert
**This does not go out yet, and the reason is sound, not picture.** The cut is good and passed. The sound is built exactly to a good plan, but three of the six generated beds are unusable as delivered: the "clearing breath" is a steady 756 Hz tone that becomes the loudest thing in the second half, the "wind" is a 26 Hz rumble with no air in it at all (and vanishes entirely on a phone), and every bed repeats the same 4.5 seconds over and over, so the biggest gust in the film lands five times on a metronome — once right after the silence. The sand pour, which is the image the film is built on, is inaudible at two of the moments we are watching it fall. None of it is a rights problem and none of it is wasted picture work. Most of the repair costs nothing: better takes are already generated and sitting unused. Only the breath may need one more small ElevenLabs generation, and that is 15's decision inside your ceiling. Nothing has been posted or sent anywhere.

```
HANDOFF
From: 18 Critic   To: 13 QA & Rights Auditor (cc 15 Studio Director)   Item: 01-desert-short / K4 sound
Done: films/01-desert-short/critic/K4-sound.md, evidence and scripts in critic/k4sound-evidence/.
      Verdict REWORK with a hard block. Scores: idea 3 / craft 2 / consistency 2 / fit 2 / originality 3.
      Block: a sustained 756 Hz pure tone (Q 64.5) in S6 runs 13.8-18.9 s at -18.7 dBFS, 5 dB under
      the whole mix and +35 dB over its neighbours - a drone/riser under the reveal, banned by R-007
      and by the cue sheet's own by-ear list. Not a musical quote: a generator artifact, no rights issue.
      Three more, each enough on its own: S1 wind is 99.62% below 120 Hz (a 26 Hz sub, gone on a phone);
      all beds repeat sample-identically every 4.500 s (waveform r 0.82-0.92, gusts at 2.890/7.390/
      11.890/16.390/20.890 s, the loudest 0.598 s after the silence); the S5 pour swings 68 dB inside
      its window and is at -86 dB at 11.0 s where the cue sheet has it arriving.
      Good and verified: the build follows the cue sheet frame for frame, the bed does not step at the
      picture cuts (+1.02 / -0.38 dB), the approach to the silence is properly graded, and the silence
      is the full 1.250 s. No brand tone, horn, voice, whoosh or melody.
      0 credits, nothing generated, no file touched outside critic/.
Needs: 15 returns fixes 1-6 to 08. Fixes 2-6 cost nothing (better takes already generated and unused);
      fix 1 may need one S6 regeneration, about 600 credits, 15's call inside the 4,500 ceiling.
      I review round 2 once. Still not a pass after that: HOLD for Robert.
Open questions: none for me. One for a person: nobody has heard this film yet, including me.
```
