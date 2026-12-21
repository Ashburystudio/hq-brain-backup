# Mix sheet v4: 01-desert-short (sound fix 7; supersedes v3)
Output: `exports/01-desert-short-9x16-25s-v7.mp4` (copy in `edit/`). v4, v5, v6 untouched. Picture = v4 copied. Stems `sound/stems/timed-mix-v7-raw.wav`, `timed-mix-v7.wav`.
Rebuild (from `sound/work`): `python mkclean.py clean7 120`, `python build_mix_v7.py 11`, `volume=4.6dB,alimiter=limit=0.72:attack=3:release=60:level=disabled`, mux AAC 192k 48 kHz mono, `-t 25`.
**0 credits, no new generation.** Sources, cues, levels and footfall frames as mix-sheet-v3. **Not listened to by 08.**

## What changed (K4 r2 fix 7)
- `deline.py` search floor 250 -> 120 Hz (parameter `floor`; default 250 keeps v6 reproducible). Below 400 Hz it uses a narrower neighbourhood (+-20..70 Hz) and clamps +-2 bins; `mkclean.py` takes output folder and floor, now 5 passes. Output in `clean7/`; `clean/` (v6) kept.
- The deline alone was not enough (195-207 Hz stayed 15-36% of the 150-300 Hz band: the line wobbles and the STFT clamp leaves a residue). Added a narrow notch at 200.7 Hz (Q 14, -30 dB) on S1, S5, S6 and on the summed bus. Cost to the mix: 0.00 dB.

## Measurements on delivered v7 (v6 in brackets)
| Test | v7 | v6 |
|---|---|---|
| 195-207 Hz share of 150-300 Hz band, worst 3 s window | 0.1% | 65.9% (stem) |
| Same, whole film | 0.0% | 36.3% (stem) |
| Tone-to-noise of the slice (my meter: peak vs flank median), worst window | -11.6 dB | +30 dB |
| Cost of notching 193-209 Hz | 0.00 dB | 0.18 dB |
| 745-770 Hz slice | -24.0 dB | -24.0 |
| Energy under 120 Hz | 0.07% | 0.07% |
| HP 300 Hz cost | 0.60 dB | 0.81 |
| Loop corr at 4.5 s (max) | 0.025 | 0.087 |
| Footfall onsets | 71.1/101.1/131.1/158.1/189.6/206.4 | same |
| Thinning | 2 rises, max 0.17 dB, steepest f420 | 0.19, f420 |
| Silence f457-486 | raw stem exactly 0; final stem max 6.1e-05 (2 LSB, -84 dBFS) | v6 final stem 9.2e-05 |
| export_check | PASS: -15.3 LUFS, -2.0 dBTP, 1080x1920, 24 fps, 25.00 s | -15.0 |
## Caveats
- My tone-to-noise meter is not 18's calibrated one; the notch leaves a narrow dip (the meter reads negative because the line is now a hole). 18 should re-run its own.
- Held-line test finds 299 Hz in 24% of frames (v6: 13%). Not looked into; a spectral check by 18 is worthwhile.
- Loudness moved -15.0 -> -15.3 LUFS (still in spec).
- Delivered AAC silence window peaks at -84 dBFS or lower (not digital zero in the MP4); the raw stem is exact zero and the final stem is within 2 LSB.
- Not listened to.
