# Sound kit, in-picture pass (G0) — key
Question for the owner: **which variant (1, 2 or 3) fits the picture?** Listen to each file once with picture; judge whether the sounds feel real (paper, felt, wood, brass, typewriter), clean, and unobtrusive. This pass is the real verdict; the kit is recorded in the bible only after you pick.
0 credits. ffmpeg only (`adelay` + `amix`). Built by `ops/scratch/pic/build_pic.py`; sounds are cut from `bible/sound-kit-audition.wav` (3 seeds per role: variant 1/2/3 = seed 1/2/3, same order as `sound-kit-audition-key.md`).

## Files (all 1920x1080, 30 fps, H.264 + AAC 48 kHz stereo, 11.2 s)
| File | Whoosh/tick/pop/riser/sting | Hit |
|---|---|---|
| `bible/sound-kit-picture-v1.mp4` | variant 1 | variant 1 |
| `bible/sound-kit-picture-v2.mp4` | variant 2 | variant 2 (pro_impact/deep take 2, the flagged one) |
| `bible/sound-kit-picture-v3.mp4` | variant 3 | variant 3 |
| `bible/sound-kit-picture-v2-hit1.mp4` | variant 2 | **swapped to variant 1** |
| `bible/sound-kit-picture-v2-hit3.mp4` | variant 2 | **swapped to variant 3** |

Hit-swap files: identical to v2 except the hit. Play v2 against them to hear whether the beads-and-deep-impact problem is audible against picture. (Brief asked for one swap file, "variant 1 or 3"; I made both so you can compare.)

## Picture
Slow clip `motion-test-v2-slow.mp4` (0.0–5.0 s) then fast clip `motion-test-v2-fast.mp4` (5.0–10.0 s), both approved footage, unaltered. I added a 1.2 s hold of the last frame (10.0–11.2 s) so the sting's tail can ring; nothing else was changed. The footage has no audio, so there is no narration in these files.

## What lands when (seconds)
| Time | Sound | Aligned |
|---|---|---|
| 0.00 | whoosh, start of push-in | onset |
| 1.50 | tick | onset |
| 2.50 | pop | onset |
| 2.15–4.95 | riser into the fast clip; its peak lands at 4.95 | peak |
| 5.00 | hit, on the cut | onset |
| 9.97 | sting, last frame (rings into the hold) | onset |

Note: the riser overlaps the pop (2.5 s) and builds into the hit. In variant 2 the hit's loudest point is 0.22 s after its onset (variants 1 and 3: 0.10 s), so it lands slightly later after the cut.

## Levels
No narration in the test, so the target is the same relative level: narration at −14 LUFS with peaks near −3 dBFS, kit sounds about 12–18 dB under that. Each sound was peak-normalised to **−13 dBFS + its `level_db` from `bible/sound-kit.json`** (whoosh −8 → −21, hit −2 → −15, tick −10 → −23, pop −8 → −21, riser −6 → −19, sting −6 → −19). Mix: `amix normalize=0`, no ducking, no limiter.
Measured on the finished files: peak −15.0 dBFS (v1 −14.8), integrated about −30 LUFS (v1 −29.3, v2 −30.4, v3 −30.0). That is roughly 16 dB under a −14 LUFS narration. If it is too quiet to judge, turn the volume up; the relative balance stays the same.

Per-sound gain applied (variant, target peak dBFS, gain dB, peak time in the sound, s):
| Sound | Target peak | Gain | Peak at |
|---|---|---|---|
| whoosh1 | -21 | -20.0 | 0.156 |
| whoosh2 | -21 | -20.0 | 0.164 |
| whoosh3 | -21 | -20.0 | 0.158 |
| hit1 | -15 | -14.0 | 0.096 |
| hit2 | -15 | -14.0 | 0.222 |
| hit3 | -15 | -14.0 | 0.096 |
| tick1 | -23 | -22.0 | 0.016 |
| tick2 | -23 | -22.0 | 0.016 |
| tick3 | -23 | -22.0 | 0.015 |
| pop1 | -21 | -20.0 | 0.032 |
| pop2 | -21 | -20.0 | 0.027 |
| pop3 | -21 | -20.0 | 0.03 |
| riser1 | -19 | -18.0 | 2.774 |
| riser2 | -19 | -18.0 | 2.804 |
| riser3 | -19 | -18.0 | 2.803 |
| sting1 | -19 | -18.0 | 0.09 |
| sting2 | -19 | -18.0 | 0.093 |
| sting3 | -19 | -18.0 | 0.096 |

## Checks (each of the 5 files)
Decodes end to end without errors; video 1920x1080 30 fps, audio AAC 48 kHz stereo present; sample peak −15.0 dBFS (v1 −14.8); flat factor and peak counts show no clipping; 0 credits.
Not checked: by ear (I can't listen). Whether variant 2's hit problem is audible against picture is the owner's call.
