# Hit blind test: key (Round A). Do not show the owner before they pick.
File: `bible/sound-kit-hit-blind.mp4` (19.5 s, 1920x1080, 30 fps, AAC 48 kHz stereo). It repeats the build-and-cut moment of `sfx-reel.mp4` (reel 7.0-10.5 s: push-in on the map, hard cut at reel frame 285 to shot 3 with the $2.4 BILLION card) five times, 3.5 s each, 0.5 s black between. Same riser (kit variant 1) and same levels in every repeat, so only the hit differs.

**The question for the owner:** which of the five hits feels right landing on this cut (one per repeat, numbered 1-5 in play order)? Real, felt rather than clicky, not distracting. Say which pass, which are out.

| Repeat | Plays at (s) | Hit | Source file | Hit onset in repeat | Frame | Peak (hit alone) | Gain |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-3.5 | #4 book-snap | `hitc4_book-snap.wav` | 2.4998 s | 75.0 | -15.0 dBFS | -14 dB from -1 dB peak file |
| 2 | 4.0-7.5 | #6 thud1 | `hitc6_thud1.wav` | 2.4999 s | 75.0 | -15.0 | same |
| 3 | 8.0-11.5 | #1 drop05 | `hitc1_drop05.wav` | 2.5001 s | 75.0 | -15.0 | same |
| 4 | 12.0-15.5 | #3 pillow-hit | `hitc3_pillow-hit.wav` | 2.5002 s | 75.0 | -15.0 | same |
| 5 | 16.0-19.5 | #5 gavel-desk | `hitc5_gavel-desk.wav` | 2.4998 s | 75.0 | -15.0 | same |

Shuffle: random.seed 20261119. Repeat starts are at 0, 4, 8, 12 and 16 s. The cut frame of repeat n is video frame (n-1)x120 + 75 (reel frame 285).

**Placement.** Each repeat is reel 7.0-10.5 s, re-encoded from `sfx-reel.mp4` (no re-render). Cut at 2.5 s into the repeat (frame 75). Hit: its own onset (first sample within 30 dB of its peak, 24-48 ms into each file) is aligned to 2.5 s. Riser: `ops/scratch/pic/riser1.wav` (kit variant 1), peak aligned to 2.5 s, so its first 0.27 s is trimmed by the clip start. Riser peak -19 dBFS (-13 + kit level -6), hit peak -15 dBFS (-13 + kit level -2): about 12-18 dB under narration at -14 LUFS. All five hits are peak-normalised the same way, so loudness still differs by character. Where the riser peak and hit overlap the combined mix peaks at -11 dBFS in float, -13.5 dBFS decoded from the file; nothing clips.

**Frame check.** For each repeat I extracted frames 74, 75 and 76 of the repeat (`ops/scratch/blind/f_<n>_<frame>.png`). Frame 74 to 75 changes by 80 grey levels (the hard cut); frame 75 to 76 by 1.1 (settled). The cut is on frame 75 in all five. The hit's onset, measured on the audio with the riser subtracted, is 2.4998-2.5002 s (frame 74.99-75.01), inside one frame (33 ms). Hit peaks fall 2-8 ms after onset.

**Checks:** decodes (h264 + AAC, 585 frames, 19.53 s), audio present, max sample -13.5 dBFS decoded, integrated -27 LUFS (roughly 13 dB under -14 LUFS narration). No clipping.

**Cannot judge:** I cannot hear. I have not judged how any hit sounds or feels against the picture. Candidate #2 is excluded by the owner. The Round B hit is not chosen; nothing is in the kit.


## Owner's pick (2026-11-19)
Repeat 1 only = #4 book-snap (`hitc4_book-snap.wav`). Used as the hit in all Round B files.
