# K4 sound, round 2 — 01-desert-short, "The Seam"
18 Critic · 2026-12-01 · hands-off job, standing in for Robert's G3 with 13 · 0 credits spent, nothing generated, no file touched outside `critic/`
Judged: `exports/01-desert-short-9x16-25s-v6.mp4` — verified 1080×1920, 24 fps, 600 frames, 25.000 s, mono AAC 48 kHz. **The video stream is bit-identical to v5** (MD5 `a0be4ee6…` both), so the picture, passed at K4 r2, is untouched and not re-scored. **Sound only.**
Against: `critic/K4-sound.md` fixes 1–6, the addendum's revised fix 5, `sound/mix-sheet-v3.md`, `script/sound-cue-sheet.md`, `brief.md` §"Look and sound", `taste/taste-profile.md` (R-003, R-004, R-007).
Evidence and scripts: `critic/k4sound-r2-evidence/` (`r1`–`r12.py`, extracted tracks, two spectrograms). Frame = second × 24.

**I re-measured every headline claim in 08's report on my own instruments, with v5 as the control in the same run. All of them hold.** I did not take the report at face value and I do not need to correct any number in it. I still have no ears: everything below is measurement plus two spectrograms I read with my eyes.

## Verdict: **FIX** — one fix, 0 credits, no regeneration

The block is lifted. The 756 Hz tone, the 26 Hz sub, the 4.500 s loop grid, the collapsing pour, the footfall clusters and the rolling loudnorm gain are all gone, and I can show it on the same instruments that found them. This is a different mix, not a patched one.

One thing is left, and it is new in v6, not a leftover: **a steady 200.7 Hz line runs the whole film.** It is far weaker than the v5 tone and it may well be inaudible on a phone. It is not weak enough for me to call this a clean pass with a straight face.

| Criterion | v5 | **v6** | Evidence |
|---|---|---|---|
| Idea and story | 3 | **4** | The chart is now in the material, not just in the plan. The pour arrives on the cut and comes forward — 2.6–7.5 kHz band 36.9 dB at f237 → 39.8 dB at f287 — and holds inside 8.3 dB across f237–386, where v5 swung 68 dB and vanished at 11.0 s. The thinning is one fall, steepest in the specified middle third (f387–408 −5.3 dB · **f409–432 −12.5 dB** · f433–450 −4.9 dB; steepest 11-frame slope at **f422**, inside the sheet's 409–432). The silence is 1.250 s of digital zero in the stem. The return is a return: f490 −25.1 dB building to −17.0 dB by f522, where v5 put the film's loudest gust 0.6 s after the silence. |
| Craft | 2 | **3** | Everything named in round 1 is fixed (table below), and one artifact survives: a 200.7 Hz line, Q ≈ 46, present from f0 to f600. |
| Consistency | 2 | **5** | The grid is gone. 1 s waveform correlation at 4.5 s lag is now −0.081 / +0.039 / −0.014 / +0.013 against v5's +0.876 / +0.820 / +0.920 / +0.822; swept over **every** lag from 0.5 to 12 s the worst is **r = +0.164**, against my 0.35 bar. No step sound repeats: the largest correlation between any two of the six placed steps is **0.091** (v5: step 2 vs 5 at +0.848). No level step at the picture cuts: **+0.82 dB at f112, −0.52 dB at f237**. |
| Fit | 2 | **4** | Every element the brief and R-007 name is gone: no riser, no rumble (0.011 % below 40 Hz, 0.058 % below 120 Hz, against v5's 48.3 %), no music, no voice, no horn, no whoosh, no brand tone — checked across the full spectrogram and the band tables. The bed is now audible where a phone can reproduce it: 16.5 % of the energy sits in 300 Hz–3 kHz and 79 % above 1 kHz, and high-passing the finished mix at 300 Hz costs **0.4 LU** (−15.0 → −15.4 LUFS). What stops this being a 5 is the 200.7 Hz line, which the cue sheet's by-ear list bans; I score it once, under craft. |
| Originality | 3 | **4** | Same design, now delivered: no score, one silence as the only event, the pour as the plant. |

Lowest score 3, so: FIX, not PASS.

## The one finding: a 200.7 Hz line, the whole film

**What it is.** Peak 200.7 Hz, −3 dB width 198–202 Hz (**Q = 46**) — a held pitch, roughly G3 +40 cents. Present in the delivered AAC, in `timed-mix-v6.wav` and in `timed-mix-v6-raw.wav` alike at the same level (−13.8 / −13.9 / −13.9 dB against programme), so it is in the design, not the codec.

**How big.** This is the number that decides it:

| | whole film | 9–12 s (its loudest) | 0–3 s |
|---|---|---|---|
| 195–207 Hz as a share of the whole mix | 4.18 % | 4.75 % | 6.28 % |
| …as a share of the 150–300 Hz band | **30.2 %** | **60.4 %** | 29.5 % |
| Cost of notching 193–209 Hz, whole mix | 0.18 dB | 0.21 dB | 0.27 dB |

Between a quarter and three-fifths of everything the film has between 150 and 300 Hz is one held pitch. The body that replaced the sub is substantially a hum. Removing it costs the mix 0.2 dB of level — it is carrying almost nothing but itself.

**Whether it is audible — the honest answer is "probably, faintly, and not on a phone".** Tone-to-noise ratio against the masking noise in its own critical band, local spectral slope removed (calibrated: pure noise −7.6 dB; noise plus a tone 22 dB under it, −0.3 dB): **+1.9 dB whole film, +6.9 dB across 9–12 s.** Above zero means it stands clear of its masker. But A-weighted it falls to −23.2 dB against the mix, and through a 2nd-order roll-off below 500 Hz — a phone speaker — to **−28.9 dB**. On headphones or a laptop I expect a faint low hum; on the phone this film is made for, probably nothing. I cannot settle it; only ears can.

**Where it comes from, and why it got through.** It is a generator fingerprint, the same class as the ~999 Hz component I logged in v5. It is in the raw takes of S1-v2, S2-v2, S3-v1, S3-v2, S5-v1, S5-v2, S6-v3a and S6-v3b (+10.8 to +20.6 dB over their local floor) and absent from S1-v1 and S6-v1 — which is exactly why v5 did not have it (v5's bed was S1-v1; its 195–207 slice measures −37.0 dB) and v6 does. `sound/work/deline.py` searches for persistent lines **from 250 Hz up**. 200.7 Hz is below its floor, so the deline never looked at it. The 140 Hz high-pass then put the bed's loudest region right on top of the line and exposed it.

This is not a reason to undo fix 2 or fix 3. Both are right. One search bound is wrong.

### Fix 7 — owner **08**, source `sound/mix-sheet-v3.md`, **0 credits**
Lower `deline.py`'s search floor from 250 Hz to about 120 Hz (the `lo` bound in `persistent()`), re-run `mkclean.py`, rebuild and re-export. Nothing else changes: no new generation, no new takes, no spend.
*Done when:* the 195–207 Hz slice holds under about 8 % of the 150–300 Hz band at every point in the film, its tone-to-noise ratio is under −3 dB in every 3 s window, and the 300 Hz high-pass cost, the sub-120 Hz share and the loop correlations all stay where v6 has them. Watch that the clamp does not eat the bed: if notching 193–209 Hz costs the whole mix more than about 0.5 dB, the floor went too low.

## What I verified fixed, with the numbers

| Round-1 fix | v5 | v6 (my own measurement) | 08 reported | |
|---|---|---|---|---|
| 1 kill the 756 Hz tone | 745–770 Hz slice **−10.2 dB** vs programme over 13.8–18.9 s; +35 dB over its neighbours | **−29.5 dB**; worst 1/3-octave band over its neighbours **+1.0 dB** (v5 +7.8) | −24 dB; band excess 5.0 dB | **done**, past both bars I set (15 dB, ~6 dB) |
| 2 wind bed with air in it | 48.3 % below 120 Hz, spectral peak 31 Hz | **0.058 %** below 120 Hz, 0.011 % below 40 Hz, 16.5 % in 300 Hz–3 kHz, HP300 costs 0.4 LU | 0.07 %; 0.81 dB | **done** |
| 3 break the 4.500 s grid | r = +0.82 to +0.92 at 4.5 s | **−0.081 to +0.039** at 4.5 s; **+0.164** worst over all lags 0.5–12 s | 0.087 | **done** |
| 4 rebuild the pour | 68.2 dB swing; −86.3 dB at 11.0 s | **8.3 dB** across f237–386; **6.1 dB** across the arrival f237–287; rising +2.9 dB from the cut to f287 | 6.5 dB | **done** |
| 5 make the walk a walk (addendum) | 23-frame lock, clips reused (r +0.848), ~24 footfalls against 3 strides | onsets at **f70.1 / 100.1 / 130.4 / 157.3 / 188.9 / 205.3** against targets 71/101/131/159/191/207 — every one within 2.1 frames; intervals 30/30/28/32/16, no two equal; **exactly six** transients above the stepless bed's own flux maximum in the whole film; step-to-step correlation ≤ 0.091; prominence +3.4 to +5.8 dB over the bed | f71.1/101.1/131.1/158.1/189.6/206.4 | **done** |
| 5b nothing after f212 | f226 and f232 fired on a standing man | two small onsets at f214.3 and f218.8, both **below the bed's own flux maximum** (110.9 and 108.3 against 140.6) and 5–6 dB under every placed step — bed texture, not footfalls | "nothing f212–236" | **done**; 08's wording is a shade stronger than the file, the substance holds |
| 6 loudness | gain stem→delivery +7.2 to +21.0 dB, sd 2.84 | **+1.7 to +5.7 dB, sd 0.32** — one static gain, nothing riding the arc | +3.2 to +4.7 | **done** |
| 7 thinning as one raised cosine | 14 rising frames, +2.25 dB, steepest at f439 | **2** rising frames, largest **+0.17 dB**, steepest at **f422** (sheet: 409–432); true in the raw stem too | steepest f420 | **done** |
| mix sheet corrected | claimed −∞ in the silence | stem **100 % zeros, 1.250 s**; AAC peak **−77.6 dBFS**, 1.217 s all-zero run, 59.3 dB under programme; v3 states this accurately | −78.3 dBFS | **done** |

Also independently confirmed: **−15.0 LUFS integrated, −2.0 dBTP true peak, LRA 9.3 LU**, 25.000 s, 600 frames, audio present. Compliance is 13's call, not mine; I measured it only to check 08's figure. And f237 answers the one open question I left in the addendum: the pour's arrival on the middle cut is now the 12th percentile of spectral change, up from the 1st, and `mix-sheet-v3` records that the onset was kept deliberately. That closes it.

## Weakest part
One sentence: **the body that replaced the sub is between a quarter and three-fifths one held 200.7 Hz pitch, and a single wrong bound in the de-lining script is the whole reason.**

## Is v6 good enough to go to Robert as HOLD, if 15 would rather not spend another round?
**Yes.** Nothing in this mix is broken, every fault I blocked on is measurably gone, and the one defect left is a faint hum that a person settles in three seconds and I cannot settle at all. If it goes now, it goes with one sentence: *listen for a low hum under the whole thing; if you hear it, there is a free fix.*

**My recommendation is to do fix 7 first.** It costs no credits, no generation and no new material, it is one bound in one script, and it is verifiable without ears. Handing Robert a film with a known hum in it when the repair is free is the one thing I would not want him to find.

## Robert check
1. **The low hum, if he plays it on anything but a phone.** The first thing he would name, exactly as he would have named the 756 Hz tone.
2. **He may still find the bed thin.** The sub is gone and what is left is 79 % above 1 kHz. Expect "more air, more sand", not "more level" — unchanged from round 1 and still untested.
3. **He may want the pour louder and longer.** It is the image of the film and it is still written as a detail: it holds inside 8 dB and rises 2.9 dB onto its cut, which is correct to the sheet, and the sheet may be too polite. Unchanged from round 1.

Logged as predictions for `taste/corrections.csv` by 15.

## What I could not judge
- **How any of it sounds.** Nobody has heard this film — not 08, not 13, not me. Timbre and grain are inference from spectra and envelopes. Three things specifically need ears: whether the 200.7 Hz line is audible at all; whether the pour reads as sand rather than water or static; and whether the de-lining, which clamped bins in every single source, left a watery or phasey texture. Spectral clamping is exactly the process that produces that artifact, and no measurement I have will show it.
- **Whether the silence lands.** Structure supports it — graded approach (f440 −37.7 → f455 −39.3 dB), the full 1.250 s, a quiet return. Delivery needs eyes and ears together.
- **Whether the corrected walk feels weighted.** The timing is now the walker's own (contacts f131/159/191, measured off the silhouette in the addendum). Whether it reads as heavy is a choice about the samples, and that needs a person.
- **Picture and motion.** Bit-identical to v5, closed at K4 r2.
- **Rights, claims, loudness compliance, export specs, credits.** 13's call and 15's. For 13: nothing in v6 changes the rights picture — the 200.7 Hz line is a generator artifact, not a musical quote; no melody, no brand tone, no voice. I cannot verify the ~2,480 credit figure; the counter does not move and I do not spend.

## Delivery note for Robert
**The sound is fixed, and one small thing is left.** Everything I blocked the last version for is gone, and I can show each one: the hum-like 756 Hz tone under the reveal, the 26-hertz rumble standing in for wind, the four-and-a-half-second loop that repeated the same gust five times, the sand pour that disappeared at the two moments you watch it fall, and the twenty-odd footsteps scrambling against three strides, two of them landing after the man had already stopped. The walk now lands on the frames where his feet actually hit the sand. The silence is a true 1.25 seconds of nothing, and what comes back after it is quiet, which is the point of the film.

What is left is a faint steady pitch at 200 hertz running under the whole piece — about a G. It is a fingerprint of the sound generator, not a choice anyone made, and it slipped through because the cleaning script was told to look for these only above 250 hertz. It is roughly ten times quieter than the tone I stopped the last version for, and on a phone it is almost certainly gone; on headphones you may hear it as a low hum. Removing it costs nothing — one number in one script, no new recordings, no credits — so my advice is to let 08 do that before you watch it. Nothing has been posted or sent anywhere.

```
HANDOFF
From: 18 Critic   To: 15 Studio Director (cc 13 QA & Rights Auditor, 08 Sound Designer)   Item: 01-desert-short / K4 sound round 2
Done: films/01-desert-short/critic/K4-sound-r2.md, evidence and scripts critic/k4sound-r2-evidence/
      (r1-r12.py, v6 and v5 extracted tracks, spec-v6-full.png, spec-v6-lowmid.png).
      Verdict FIX, block lifted. Scores idea 4 / craft 3 / consistency 5 / fit 4 / originality 4
      (v5 was 3/2/2/2/3). Video stream bit-identical to v5, picture not re-scored.
      I re-measured every headline claim in 08's report with v5 as control in the same run.
      All hold; no number of theirs needs correcting. Fixes 1-7 all verified done: 745-770 Hz slice
      -29.5 dB vs programme (v5 -10.2) and worst 1/3-oct band excess +1.0 dB (v5 +7.8); 0.058% below
      120 Hz (v5 48.3%) with 16.5% in 300 Hz-3 kHz and HP300 costing 0.4 LU; loop correlation +0.164
      worst over ALL lags 0.5-12 s (v5 +0.92 at 4.5 s); pour swing 8.3 dB over f237-386 and rising
      +2.9 dB onto its cut (v5 68.2 dB); six and only six step-level transients, at f70.1/100.1/130.4/
      157.3/188.9/205.3, all within 2.1 frames of the corrected contacts, no clip reused (max r 0.091);
      thinning one fall, 2 rises of +0.17 dB, steepest at f422 inside the specified 409-432; static
      gain +1.7 to +5.7 dB sd 0.32 (v5 +7.2 to +21.0 sd 2.84); silence 1.250 s of stem zero, AAC
      floor -77.6 dBFS. Independently: -15.0 LUFS, -2.0 dBTP, LRA 9.3, 600 frames, 25.000 s.
      ONE NEW FINDING, fix 7: a steady 200.7 Hz line (Q 46) runs the whole film, carrying 30% of all
      150-300 Hz energy and 60% of it across 9-12 s. It is a generator fingerprint, in the raw takes of
      S1-v2, S2-v2, S3-v1/v2, S5-v1/v2 and S6-v3a/b and absent from S1-v1, which is why v5 did not
      have it. deline.py only searches from 250 Hz up, so it was never looked at, and the 140 Hz
      high-pass then exposed it. TNR +1.9 dB whole film, +6.9 dB over 9-12 s, but -23.2 dB A-weighted
      and -28.9 dB through a phone roll-off: probably a faint hum on headphones, probably nothing on
      a phone. The fix is one bound in deline.py, 0 credits, no regeneration.
Needs: 15 returns fix 7 to 08 (free). I have used both my rounds at this checkpoint, so my K4-sound
      is closed either way. If 15 prefers not to spend another build: v6 IS good enough to hand to
      Robert as HOLD for his own listen (taste-loop 9), with the hum named. My recommendation is
      fix 7 first, then release - the repair is free and verifiable without ears.
      0 credits, nothing generated, nothing posted, no file touched outside critic/.
Open questions: none blocking. Unchanged for a person: nobody has heard this film. Three things
      only ears can settle - the 200 Hz hum, whether the pour reads as sand, and whether the
      de-lining (which clamped bins in every source) left a watery texture.
```
