# Pace test key (do not open until the owner has picked)
- P-A = pace 1.0 (native speed 1.0)
- P-B = pace 0.92 (ffmpeg time-stretch of the 1.0 take)

Why time-stretch: ElevenLabs speed=0.92 on eleven_v4_turbo made almost no difference. Two API takes at 0.92 ran 60.2 s and 61.9 s against 60.9 s at 1.0 (same text, 172 words). So the 0.92 file is the 1.0 take slowed by ffmpeg atempo 0.92 (pitch kept), which isolates pace.
Both files are the same take and wording, loudnorm two-pass to -16 LUFS, TP <= -1.5 (measured -16.2 LUFS, -1.8 dBFS peak each), 48 kHz 192 kbps mp3.
Durations: 1.0 = 60.9 s, 0.92 = 66.2 s. Effective pace: ~170 wpm vs ~156 wpm.
Text: ops/scratch/pace-passage.txt (G0 passage + one added 2-sentence closing paragraph to reach ~60 s). Native 0.92 API takes kept in ops/scratch/pace-092 and pace-092b.
Characters sent: 2,745 (3 renders x 915). The account counter moved 2,960 -> 3,563 (603), so it meters differently from characters sent; 242,882 of 246,445 left.
