---
name: finish-and-deliver
description: Edit plans, roughs, finish sheet, delivery specs, export check, 1 GB rule.
---

# Finish and deliver

## Edit plan — `edit/edit-plan-v1.md`
A cut list per ratio: shot, take file, in, out, transition, sound cue frame. Rules (brief §5 On screen):
- Straight cuts by default, timed to sound (08's cut-on frames).
- Dissolves only for passage of time.
- Fade to the ground (#000000) over 12–20 frames.
- No whip pans, glitch effects or speed ramps by default; use them when the brief's Look and sound line names them (a client's ask or a viral skeleton).
- One beat of complete stillness before the final cut.
- **Each ratio is its own cut** from its own selects. If a 9:16 or 4:5 select is missing, send it back to 06/07. Never crop the 2.39 master.

## Rough assembly (FFmpeg)
For a quick rough: write a concat list of trimmed selects and render a low-bitrate preview to `exports/rough-<ratio>-v1.mp4`. Keep the commands in `edit/rough.sh` (or `.cmd` on Windows) so they can be rerun. Robert's Resolve timeline is the real edit; the rough proves timing.

## Finish sheet for Robert (`edit/finish-sheet-v1.md`)
Everything he needs in Resolve, in order:
1. **Grade:** black floor at ground, not crushed. Shadows lean cool green. Metal, skin, product neutral. Highlights roll off softly with slight halation.
2. **Grain:** fine 35mm-style, about 8–12%, the same on every shot.
3. **Title cards:** Instrument Serif, sentence case, bone `#E4E6DF` on ground. The point appears; at +12 frames the type fades up over 16, holds 2.5 s, fades out over 16.
4. **Captions** (if any): Jost 500, sentence case, no box or stroke, two lines max, ~32 characters a line, ≥ 1.2 s.
5. **End card:** wordmark on ground, the point arrives with the tone, held 2 s.
6. Sound: 08's mix sheet.
7. Exports: the table below.

## Delivery specs (defaults; a client's contract overrides)
| Version | Frame | Size | Video | Audio |
|---|---|---|---|---|
| Hero | 2.39:1 | 3840×1608 (or 1920×804) | ProRes 422 HQ master; H.264 for web | 48 kHz |
| Vertical | 9:16 | 1080×1920 | H.264 High, 24 fps | AAC 48 kHz |
| Portrait | 4:5 | 1080×1350 | H.264 High, 24 fps | AAC 48 kHz |
| Website loop | 2.39:1 | 1920×804 | H.264, no audio track | none |

Frame rate: 24 (23.976 accepted), the same through the whole film. Social loudness: about −14 LUFS integrated, true peak ≤ −1 dBTP. These targets are common platform practice, not brief rules; Robert can change them in `bible/decisions.md`.

File names: `<film>-<ratio>-<length>s-v<n>.<ext>`, for example `01-meridian-gmt-9x16-30s-v2.mp4`.

## Hands-off finish (FFmpeg; no Resolve)
On a hands-off job (taste-loop §9) Robert doesn't finish, so you do. Apply the finish sheet in FFmpeg and keep the commands in `edit/finish.sh` (or `.cmd`) so he can rerun or change them:
1. Cut from the selects; each ratio its own cut.
2. Grade: the brief's Look and sound line (a LUT from `bible/` if one is named, else `eq` and `curves`). Keep it light: a bad grade is worse than none.
3. Grain on by default, gritty but even (taste rule R-008), unless the brief says otherwise; captions and title cards as the brief says (`drawtext` or a subtitle file).
4. Sound: 08's stems and mix sheet, loudness to the targets above (`loudnorm`).
5. Export to the delivery specs, then run export_check.
Write in the handoff what FFmpeg could not match from the finish sheet. Robert can still redo the finish in Resolve.

## Disk: a film stays under 1 GB
- Never save frame sequences. For frames to look at, use `py ops/lean/check_cut.py` (JPG sheets; its frames go to a temp folder that is removed).
- Exports: H.264 CRF 18, capped at 16 Mbps (`ops/lean/assemble.py` does this). One copy per version, in `edit/`, not also in `exports/`. No ProRes or lossless intermediates on own shorts.
- No `.npy`, `.npz` or other measurement dumps.
- Run `py ops/lean/size_check.py films/<film>` after any step that writes media. FAIL: move superseded versions to `_trash/` and keep under the limit.

## Export check (required before QA)
```
python .claude/skills/finish-and-deliver/scripts/export_check.py <file> --format hero|vertical|portrait|loop [--seconds 30]
```
It reads the file with ffprobe and FFmpeg and reports frame shape, size, frame rate, codec, duration, audio, and loudness. FAIL means fix and re-export. Paste its output into the handoff.
