# SFX test reel — notes (Editor, 2026-11-19)
`sfx-reel.mp4`: 1920x1080, 30 fps, 420 frames, 14.000 s, h264 crf 16, no audio, 11.0 MB. 0 credits, nothing generated; plates reused: `shot-3-2k.png`, `exec-cutout-2k.png`. Style I palette (noir ink, cream, red line, brass). Built with Python/Pillow frames piped to ffmpeg (script `ops/scratch/sfxreel.py`, log `ops/logs/editor-sfxreel-render.txt`), not Remotion; no sound is attached so the render path does not affect the test. Machine-readable: `events.json` (type, role, frame, time, t, g, len, what).

| # | Role | Frame | Time (s) | What is on screen |
|---|---|---|---|---|
| 1 | whoosh.short | 30 | 1.000 | red ownership line FOUNDER to BANK draws on, frames 30-44 (0.5 s) |
| 2 | pop | 90 | 3.000 | node TRUST appears with a short ring pulse (6 frames) |
| 3 | tick | 135 | 4.500 | year 1927 to 1928 (brass flash 3 frames) |
| 4 | tick | 144 | 4.800 | 1928 to 1929 |
| 5 | tick | 153 | 5.100 | 1929 to 1930 |
| 6 | riser + whoosh.long | 210 to 285 | 7.000 to 9.500 | accelerating 2.5 s push-in on the map; peak on frame 285 (first visible movement about frame 211, since it starts from rest) |
| 7 | hit | 285 | 9.500 | hard cut map to a different shot (stock floor + executive), number card "$2.4 BILLION" (marked TEST CARD - NOT A FACT) lands on the cut frame |
| 8 | sting | 375 | 12.500 | title card "THE POWER MAP" lands over a dimmed shot, holds to 14.0 s |

Gaps between events (start to start, apart from the deliberate 0.3 s tick steps): whoosh.short ends 1.5 s, pop at 3.0 (1.5 s clear); pop to first tick 1.5 s; last tick 5.1 to riser 7.0 (1.9 s); hit 9.5 to sting 12.5 (3.0 s). Nothing else moves between events; the only non-event motion is the number card fading out (frames 330-342) and a slow drift on the second shot.

## Frame check (looked at, extracted from the encoded mp4)
Frames 29/30, 89/90, 134/135, 143/144, 152/153, 209/210, 284/285, 374/375 on one contact sheet (`ops/scratch/sfxreel/chk/sheet.png`), plus full-size earlier checks of 285 and 380.
- 29: no line; 30: line has started (arrow tip out of FOUNDER). OK.
- 89: no TRUST node; 90: node and ring visible. OK.
- 134 shows 1927, 135 shows 1928 (flash); 143/144 and 152/153 the same for 1929 and 1930. OK.
- 209 and 210 look the same (push starts from rest); 284 is the map zoomed on HOLDCO, 285 is the new shot with the card on it. Cut and card land on the same frame. OK.
- 374 no title; 375 title card present (scale-settle over 4 frames). OK.
Not judged: the file has no audio and I cannot hear; the whoosh.long and riser are a smooth acceleration, so their "event" is the cut at 285, not their start.
Caveats: the card number is invented test text; the plate carries generated text ("VINTAGE STOCK EXCHANGE"), fine for a test only.
