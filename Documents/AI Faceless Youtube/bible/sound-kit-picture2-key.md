# Sound kit, in-picture pass 2, Round B — key
**Owner's hit pick (2026-11-19): repeat 1 of `bible/sound-kit-hit-blind.mp4` = #4 `hitc4_book-snap.wav`** (`library/sfx/openverse/impact/`, licence in `library/sfx/openverse/credits.csv`). Same hit, same level (−15 dBFS peak) and same placement in all three files.

**Question for the owner, per sound:** (1) does it belong with the action on screen, and (2) which variant (1, 2 or 3 of the audition kit) is best? Pick per role, they need not come from the same file. Variant identity is only in this table.

0 credits. Picture is the Editor's `sfx-reel.mp4` (14.0 s, 30 fps, video stream copied untouched), sounds placed from `events.json`. Built by `ops/scratch/roundB/build.py`, checked by `ops/scratch/roundB/check.py`. Order of variants across files was shuffled (seed 20261126).

## Which file is which variant set
| File | Whoosh, pop, tick, riser, sting variant | Hit |
|---|---|---|
| `bible/sound-kit-picture2-v1.mp4` | audition variant 1 (all five roles) | #4 book-snap |
| `bible/sound-kit-picture2-v2.mp4` | audition variant 3 (all five roles) | #4 book-snap |
| `bible/sound-kit-picture2-v3.mp4` | audition variant 2 (all five roles) | #4 book-snap |

## Placement and frame check (per file, measured on each sound alone before AAC)
Alignment: whoosh, pop, tick, sting and hit on **onset** (first sample within 30 dB of the sound's peak); riser on **peak** (head trimmed so it starts at 7.0 s, peak at 9.5 s). Tolerance one frame (33 ms). Gains: peak-normalised to −13 dBFS + `level_db` (whoosh −8, pop −8, tick −10, riser −6, sting −6, hit −2); no ducking, no limiter.

| Event (reel) | Sound | Event frame | Time | Picture first changes on | Alignment | Frame of onset/peak (file 1 / 2 / 3) |
|---|---|---|---|---|---|---|
| ownership line draws on | whoosh | 30 | 1.0 s | 30 (max-pixel change 6→77) | onset | 30.02 / 30.0 / 29.99 |
| node TRUST pop | pop | 90 | 3.0 s | 90 (1→199) | onset | 90.01 / 90.01 / 90.0 |
| year 1927→1928 | tick | 135 | 4.5 s | 135 (1→205) | onset | 135.0 / 135.0 / 134.99 |
| year 1928→1929 | tick | 144 | 4.8 s | 144 (2→212) | onset | 144.0 / 144.0 / 143.99 |
| year 1929→1930 | tick | 153 | 5.1 s | 153 (1→207) | onset | 153.0 / 153.0 / 152.99 |
| push-in; peak on the cut | riser | 285 | 9.5 s | push starts ~211; cut on 285 | peak | 285.0 / 285.0 / 285.01 |
| hard cut + $2.4 BILLION card | hit book-snap | 285 | 9.5 s | 285 (mean change 85.9 vs 4.3 after) | onset | 284.99 / 284.99 / 284.99 |
| title card THE POWER MAP | sting | 375 | 12.5 s | 375 (36→230) | onset | 375.0 / 375.0 / 375.0 |

Not used: `whoosh.long` (same push as the riser, ends on the cut): the riser already covers it. Say if you want it layered on top.

## Checks (each file)
Decodes end to end with no errors; 1920x1080 30 fps 420 frames, AAC 48 kHz stereo 14.0 s present. Decoded sample peak: file 1 −14.5 dBFS, files 2 and 3 −18.0 dBFS (no clipping). Integrated loudness −30.3 / −30.4 / −30.9 LUFS, about 16 dB under a −14 LUFS narration. If too quiet, turn up the volume; the balance stays.
Hit measured alone: onset 9.4998 s = frame 284.99, peak −15.0 dBFS, identical in all three files.
Not checked: by ear. I can't hear, so whether any sound feels right with its action, or which variant is best, is the owner's call.