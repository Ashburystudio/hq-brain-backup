# K4 sound — addendum: the picture-side check of the footfalls

18 Critic · 2026-12-01 · **supplement to `critic/K4-sound.md`, which stays the review of record** · 0 credits, nothing generated, no file touched outside `critic/`

`K4-sound.md` listed the footfall cadence under "What I could not judge": *"Whole-frame motion across shot 2 autocorrelates at r = −0.014 at lag 23… nothing in the picture can settle it."* Whole-frame motion was the wrong instrument — the walker is 54 px in a 1080×1920 frame, about 0.3 % of the picture, so his gait is far below the noise of the drifting haze and the camera move.

Tracking the silhouette instead settles it. Verdict and scores in `K4-sound.md` are unchanged (**REWORK**, idea 3 / craft 2 / consistency 2 / fit 2 / originality 3); this adds one finding, sharpens its fix 5, and corrects one word in its fix 3.

**Method.** Temporal-median background subtraction across shot 2, then the walker isolated by `d > 60` inside y 1250–1760 with an x-histogram cluster pick, frames 112–236. Scripts and outputs: `critic/k4r3-evidence/` (`pic1`–`pic5.py`, `an8.py`, `an9.py`, `gait.txt`, `walker-track.txt`, `flux.txt`, `crops/gait-strip.png`). Frame = second × 24.

---

## New finding: the mix walks at 23 frames per step; the picture walks at 30, and stops early

Two independent measures of the silhouette agree on where the feet land:

| Measure | Contacts |
|---|---|
| Leg spread at maximum (legs apart = foot planted) | **f131, f159, f191** |
| Body lowest (double support) | **f132, f161, f189** |

That is **~30 frames per step — 1.24 s, about 48 steps per minute.** `build_mix_v5.py` places steps at f112/135/158/181/204, a **23-frame (0.9583 s)** cadence: **30 % faster than the man on screen**, and drifting further out of phase with every step. `crops/gait-strip.png` shows it plainly — legs wide at f131/159/191, together at f117/147/174.

**And he stops 27 frames before the sheet assumes.** Horizontal speed falls from ~2.0 px/frame to 0.75 at f208 and 0.29 by f220; leg spread sits at its 30 px minimum — feet closed — **from f209 through f225**. So the half step at **f226** and the last footfall at **f232** land on a figure that has been standing still for 17 and 23 frames. The cue sheet's *"the last footfall lands on frame 236 as the walker comes to a stop"* was written for a walker who stops at 236; this one stops at ~209.

**Each placed step is also a cluster, not a step.** `S3-v1` contains **10 transients, not 3**. 08 cuts 0.7 s windows around peaks at 0.35 / 1.30 / 2.27 s, and those windows capture 3, 5 and 2 hits:

- steps 1, 4, 7 (f112, f181, f232) → 3 footfalls each
- steps 2, 5 (f135, f204) → **5 footfalls inside 0.52 s**
- steps 3, 6 (f158, f226) → 2 each

Confirmed in the delivered file: extra onsets at **f141.4 and f208.9**, both at the **100th percentile** of the stepless bed (spectral flux 120.1 and 95.5 against a bed maximum of 53) — as loud as the steps they follow. The audible count is roughly **24 footfalls against 3 visible strides**. `S3-v2` is no better (10+ transients). For a film the brief calls "slow and weighted", that is a scramble, and it is a worse consistency failure than the rigid spacing already logged.

## Also measured: the thinning curve is not the one curve the sheet specifies

The cue sheet asks for *"one continuous downward raised-cosine in dB… steepest in its middle third (about 409–432). No step, new entry or bump."* Measured on the 9-frame-smoothed level across f387–450:

| | rising frames inside the fall | largest rise | steepest 11-frame slope centred on |
|---|---|---|---|
| Designed (raw stem) | 14 | **+2.25 dB** | **f439** |
| Delivered (AAC) | 8 | +0.89 dB | **f439** |

So the real shape is a wobbly plateau to f432 and then **~18 dB in 14 frames** (f432–446), steepest *outside* the specified third and driven by the S5 pour taper at 437–454, not the bed curve. It is in the stem too, so this is a design fault — each element was shaped, the sum never was — not a codec or loudness artifact. `K4-sound.md` is right that the *approach* to the silence is graded (−26.3 → −35.4 dB over f440–455); the 387–432 half of the same move is not.

The loudness step makes it worse: gain from the raw stem to the final stem varies **+7.20 to +21.01 dB** (mean +16.74, sd 2.84). Single-pass `loudnorm` plus the compressor are riding the level, so every designed fall is partly pushed back up. Two-pass `loudnorm` with measured values applies one static gain and leaves the arc alone.

## One correction to `K4-sound.md`

Its fit row marks the cue sheet's *"audible loop seam ✗"* as failed, and its fix 3 says to **lengthen the crossfade**. The crossfade is not the fault. Log-spectral distance across the five bed joins (t 4.5 / 9.0 / 13.5 / 18.0 / 22.5 s) is **2.23–3.21 dB**, against a non-seam baseline of median 2.67 / 95th percentile 9.09 dB — none reaches the 77th percentile; the S6 join at 17.21 s measures 2.53 dB. The joins are inaudible. What fails is the **repeat**, which `K4-sound.md`'s own waveform r = 0.82–0.92 at 4.500 s proves harder than anything I measured (my detrended envelope r = +0.425 at exactly 4.50 s agrees but is the weaker test). So: **seam ✓, repeat ✗.** 08 should spend the effort on varying the source and the loop offset, not on longer fades — a longer fade over the same 5 s take just shortens the period.

## Revised fix 5, replacing the one in `K4-sound.md` — owner **08**

**Recut the footfalls as single steps and re-time them to the picture, not to the chart.** The chart frames are themselves wrong, so varying them ±4 % does not help.

1. Cut **single** steps by hand — one transient each, ≤0.35 s — instead of 0.7 s windows. `S3-v1` and `S3-v2` give 20 usable individual footfalls between them, so no sound need repeat.
2. Place them on the measured contacts: **f131, f159, f191**, extrapolated back at the same ~30-frame cadence to ~f101 and ~f71 for the arrival, and one closing step at **~f207** as the feet come together.
3. **Nothing after f212.** Drop the f226 half-step and the f232 footfall — he is already standing.
4. Gait table: `critic/k4r3-evidence/gait.txt`. **0 credits** — the takes are already paid for.

*Done when:* the matched filter finds **one** transient per placed step, every step lands within **±2 frames** of a measured contact, and no transient rises above the bed after f212. Re-run `critic/k4r3-evidence/an8.py` and `an9.py`.

*Also add to fix 5 or 6:* shape the thinning on the **summed bus** across f387–454 rather than on each element, and run `loudnorm` two-pass. *Done when:* stem-to-delivery gain is constant within ±0.5 dB (now 7.2–21.0), and the delivered 9-frame-smoothed level falls monotonically from f387 with its steepest third inside f409–432.

## Confirmations, so 08 does not re-measure them

Independently reproduced from the delivered file, agreeing with `K4-sound.md`: I = **−14.3 LUFS**, true peak **−1.4 dBTP**, LRA 7.5 LU, sample peak −1.50 dBFS; 1080×1920, h264, 24 fps, **600 frames, 25.000 s**, AAC mono 48 kHz 182 kbps. S6 tonal in **both** takes (v1: 61.2 dB prominence in **108 of 109** windows; v2: 109 of 109 — nothing to re-pick). The S6 tone audible in the mix **f317–f444 continuously**, 5.3 s, peak 37.7 dB prominence at f365, visible as a streak in `k4r3-evidence/spectrogram.png`. S1-v1 **97.6 %** of its energy below 80 Hz, peak 26.4 Hz, broadband not tonal (8.8 dB prominence) — and because `level()` normalises **full-band** RMS, S1's audible part lands **16.9 dB below its own nominal bed level**, so A-weighted across shot 1 the wind band (400–2600 Hz) and the sand band (2600–7500 Hz) arrive **level** (37.7 % vs 35.9 %) where the sheet asks wind +6 dB. Silence f457–486: exactly zero in the stem, **−50.2 dBFS** with a 1.215 s all-zero run (f457.73–f486.88) in the AAC. No riser sweep, no low-end build-up over time, no brand tone.

One thing worth 08's attention that neither report raised as a fix: the pour's arrival on the **cut at f237** is the **1st percentile** of spectral change in this mix (2.07 dB; f112 is 75th, f487 is 97th). The sheet asks the pour to "arrive on the cut, quiet" — so this may be intentional — but the ear gets nothing to mark the plant, and R-004's straight cuts get no support at the film's middle cut. 08's call; if it is intentional, say so in the sheet.

## What this addendum still cannot judge

- **How it sounds.** Unchanged from `K4-sound.md`: I measured, I did not listen, and nobody has heard this film yet. The two things that most need ears before 08 spends anything are how loud the 756 Hz tone actually is inside the bed, and whether the footfall clusters read as a stumble, as several people, or merely as texture.
- **Whether the corrected walk will feel weighted at speed.** A 30-frame cadence is the right *timing*; whether it reads as heavy is a choice about the step samples, and that needs a person.
- **Rights, claims, loudness compliance, export specs.** 13's call. Nothing here changes `K4-sound.md`'s note for them: the tone is a generator artifact, not a musical quote, and raises no rights question.

## For Robert, added to the delivery note in `K4-sound.md`

One more thing, and it is the one he will notice first: **the footsteps do not match the man.** He takes a step every thirty frames; the mix plays one every twenty-three, and each of those is actually two to five footsteps stacked on top of each other — so you hear roughly twenty-four footfalls where you see three strides, and the last two land after he has already stopped walking. It costs nothing to fix: the recordings are paid for and only need to be cut one step at a time and placed on the frames where his feet actually hit the sand, which I have measured.

```
HANDOFF
From: 18 Critic   To: 15 Studio Director (cc 13 QA & Rights Auditor)   Item: 01-desert-short / K4 sound addendum
Done: films/01-desert-short/critic/K4-sound-addendum.md; evidence and scripts in critic/k4r3-evidence/
      (pic1-pic5.py, an1-an12.py, gait.txt, walker-track.txt, flux.txt, crops/gait-strip.png,
      spectrogram.png). K4-sound.md stays the review of record; verdict REWORK and scores
      idea 3 / craft 2 / consistency 2 / fit 2 / originality 3 unchanged.
      Settles the limit K4-sound.md left open: whole-frame motion was the wrong instrument
      (the walker is 0.3% of the picture). Silhouette tracking gives foot contacts at f131,
      f159, f191 by two independent measures - a ~30-frame cadence against the mix's 23 - and
      the feet are closed and still from f209, so the f226 and f232 footfalls land on a
      standing figure. New: each placed step is a cluster, not a step - S3-v1 holds 10
      transients and 08's 0.7 s windows capture 2-5 each, so ~24 footfalls play against 3
      visible strides (extra onsets at f141.4 and f208.9, both 100th percentile of the
      stepless bed). Fix 5 in K4-sound.md is superseded: varying the chart frames does not
      help because the chart frames are wrong. Also new: the thinning curve is not the
      specified single raised-cosine (14 rising frames inside the fall, up to +2.25 dB,
      steepest at f439 not inside 409-432) and it is wrong in the stem too, so the sum was
      never shaped; single-pass loudnorm rides the gain 7.20-21.01 dB. One correction to
      K4-sound.md: the crossfade joins are inaudible (join LSD 2.23-3.21 dB against a 2.67
      median / 9.09 95th baseline), so seam is fine and the repeat is the fault - 08 should
      vary source and loop offset, not lengthen the fade. 0 credits, nothing generated.
Needs: 15 passes the revised fix 5 to 08 with fixes 1-6 from K4-sound.md. Still 0 credits for
      the footfalls. Round 2 of two; still not a pass then, HOLD for Robert (taste-loop 9).
Open questions: none blocking. One for a person, unchanged: nobody has heard this film yet.
```
