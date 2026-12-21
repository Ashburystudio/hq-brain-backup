# Brief: G0 voice audition + style I motion test (from Claude, 2026-11-18)

Two independent jobs. Start a fresh thread for each bot. Run Sound on Claude (it failed twice on free models). Everything here is G0 prep: no episode work, no publishing.

**Locked by the owner (don't ask again):** name **Moat & Dagger** (`@moatanddagger`), style **I (Noir round-heads)**, palette **"Moat and blood"** (see `bible/style-test/G0-packet.md`). No owner voice clone this round. Never use any other channel name.

## Job 1 — Sound: voice audition, round 1
- **Progress file:** `ops/progress/sound.md`. Write the full step list there before any spend; tick each step after its file is saved.
- **Instructions:** `bible/voice-auditions/BRIEF.md`, round 1 only, with these changes:
  - **Skip the owner-clone section.** There is no `owner-sample.wav` and there won't be one this round.
  - **Skip `lane.md`** (the competitor narrator survey). The owner will judge distinctiveness by ear.
  - **Old renders:** `bible/style-test/voice-audition/candidate-01..03.mp3` (Arthur, Desmond, Helena; see `candidates.json`). Reuse one only if it was rendered from the current `bible/voice-auditions/passage.txt` at the default settings, and it isn't a duplicate (01 and 03 have the identical byte size, so check). Otherwise render it again. Reused ones count toward the 6 Higgsfield picks.
- **Budget:** Higgsfield ≤15 credits, ElevenLabs ≤15,000 characters. Check balances before and after (`el_voice.py credits`; Higgsfield `transactions`).
- **Output:** `bible/voice-auditions/round-1/01.mp3 … 12.mp3` (shuffled), `round-1/key.md` (number → voice name, pool, id), and `round-1/measurements.md` (per file: length, words per minute, transcript mismatches, loudness). No notes on how anything sounds.
- **Done when:** all ticks done; report the files, credits and characters actually spent, and any voice that failed.

## Job 2 — Editor: motion test for style I
- **Progress file:** `ops/progress/editor.md`. Step list first, tick as you go.
- **No Higgsfield credits.** Use only files already on disk.
- **Build:** one 5-second, 1920×1080, 30 fps LAYERED shot in Remotion (`.claude/skills/edit-and-finish/remotion/src/Layered.tsx`):
  - Back layer: `bible/style-test/lock-test/I/shot-3.png` (trading floor), slightly blurred and darkened so it reads as far background.
  - Front layer: `bible/style-test/lock-test/I/exec-cutout.png`.
  - Slow push-in (about 8% scale over 5 s), parallax between the layers, a subtle idle loop on the exec (breathing or slight sway), and a thin smoke layer.
- **Output:** `bible/style-test/lock-test/I/motion-test.mp4`, plus `motion-test-notes.md` with measurements only: render settings, and any frames where the halftone visibly shimmers or flickers, if you can detect them by comparing frames. The owner judges the look by eye.
- **If the halftone flickers:** render a second version with less push-in (4%) or a light blur on the halftone, as `motion-test-b.mp4`. Don't change the style.
- **Done when:** all ticks done; report both files (if two) and render time.

## Showrunner, after both are done
Tell the owner: listen to `round-1/01–12` blind and name the top 2; watch `motion-test.mp4`. Then Sound runs round 2 for the top 2 (BRIEF.md, "Round 2"). After that, the G0 packet goes to the owner for APPROVE.
