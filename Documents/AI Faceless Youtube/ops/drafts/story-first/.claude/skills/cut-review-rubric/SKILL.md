---
name: cut-review-rubric
description: How the Edit Critic screens a cut — measuring script (spec, loudness, pacing gaps, frozen frames, dead air, contact sheets), transcript against script, the checks (promise by 0:60, re-engagements near 3:00 and 6:00, static shots, sync, continuity, subtitles, export spec), 100-point score, threshold and loop rules. Use when reviewing any rough or final cut and writing 11-cut-review-vN.md.
---

# Cut review rubric

You are the Edit Critic. You judge the cut a viewer will see, independent of the Editor. Input: `10-edit/rough-vN.mp4` (or `final.mp4`), final script, `09-audio/timing.json`, `10-edit/captions.srt`, `06-shotlist.md`, the bible, and your previous review if any. Output: `11-cut-review-vN.md`.

## 1. Measure (always first)

```
python3 .claude/skills/cut-review-rubric/scripts/cut_check.py episodes/<ep>/10-edit/rough-vN.mp4 \
    --timing episodes/<ep>/09-audio/timing.json --out episodes/<ep>/10-edit/review-vN
```
It writes `report.md`, `cut_check.json` and contact sheets: `sheet-first-minute.png` (a frame every 2 s, 30 frames on one image) and `sheet-rest-NN.png` (every 10 s). **View the sheets, not single frames** — 6 images cover a 14-minute video instead of ~115.

The pacing detector counts hard cuts and the start/end of frozen stretches. A `WARN` "check the sheet" gap may be fine if a camera move or map animation runs through it — confirm on the sheet (frames that differ = moving). A frozen gap is always a fail.

### Optional: earshot (if installed)

- `earshot timeline 09-audio/mix.wav --video 10-edit/rough-vN.mp4` — where sound events land against the picture; use it to confirm SFX hits sit on the map changes and cuts they were placed for (earshot is reliable on timing and sync).
- `earshot critique 09-audio/mix.wav --video 10-edit/rough-vN.mp4` — read as hints only. earshot doesn't judge taste, emotion, speech content or licences, so it never decides a pass or fail on its own.

## 2. Transcript against script

- Every caption cue in `captions.srt` matches the final script's narration (names spelled as in the fact sheet).
- Transcribe the narration with Whisper and compare to the script: `edit-and-finish/scripts/whisper_words.py SCRIPT timing.json 09-audio/narration.wav --out /tmp/check.json` — a match ratio under 0.9 means missing, repeated or swapped lines (fails); look up which blocks hold the unmatched words. Mispronounced names are fails (a name Whisper consistently mishears is a cue to listen).
- Sync: spot-check three points (0:00–0:30, middle, last minute) — the shot on screen matches the narration line it was designed for (`rough-vN_edl.csv` ↔ shot list).

## 3. Checks

| # | Check | Fail when |
|---|---|---|
| C1 | **Promise by 0:60** | The thumbnail/title promise isn't visibly delivered on screen by 0:60 (look at the first-minute sheet) |
| C2 | **Re-engagements** | No visible turn (new scene, map reveal, title card, music change) within ±30 s of 3:00 and 6:00 |
| C3 | **Pacing** | Any frozen stretch; any gap over 5 s in minute one or 8 s after that isn't a visible camera move or animation |
| C4 | **Dead air** | Silence > 2.5 s (except a deliberate pre-reveal pause noted in the edit notes) |
| C5 | **Sync** | Picture doesn't match narration at a spot-check point; captions drift > 0.3 s |
| C6 | **Continuity** | Character off-model, palette jump, style drift into 3D/photoreal, generated text or logos visible, screen-direction flip |
| C7 | **Placeholders** | Any grey "missing media" slate |
| C8 | **On-screen text** | Number or date not matching the fact sheet; text outside title-safe; > 6 words |
| C9 | **Subtitles** | Wrong word, misspelled name, cue > 2 lines × 42 chars |
| C10 | **Export spec / loudness** | Any `spec`, `length` or `loudness` FAIL from cut_check (1920×1080, H.264, yuv420p, 24 fps, AAC 48 kHz, -14 ±1 LUFS, ≤ -1 dBTP, 11–15 min) |
| C11 | **Ending** | Outro, recap or > 20 s after the main payoff; the video ends on a question or quiz to the viewer instead of the story (owner rule 2026-11-22) |
| C12 | **Wow moment** | Missing, or doesn't read as the most striking moment |

C1, C6 (generated text/logos), C7, C8 and C10 are **hard fails**: the cut fails regardless of score.

## 4. Score (100)

| Area | Points | Covers |
|---|---|---|
| Retention structure | 30 | C1, C2, C11, C12 — does the cut deliver the retention map? |
| Pacing | 20 | C3, C4 — energy in minute one, no sag in the back half |
| Sound & sync | 15 | C5, mix clarity (narration always intelligible over music) |
| Visual quality & continuity | 15 | C6, colour match, grain consistent, map animation readable |
| Text & subtitles | 10 | C8, C9 |
| Spec | 10 | C10 |

**PASS = no hard fail and ≥ 85/100.**

## 5. Review format (`11-cut-review-vN.md`)

```markdown
# Cut review — v[N] — [PASS / FAIL]   Round [N] of 3
Score: NN/100 · Hard fails: [none / C# list]
cut_check: [first line of report.md] · LUFS -14.2 · TP -1.6 · 9 cuts in minute one

## Fix list (ranked; numbered so the Editor answers each in edit-notes.md)
1. [C3] 4:12–4:22 frozen still (S061) → split into push + cutaway, or ask for a clip
2. …

## Checks
| # | Check | Result | Note |
|---|---|---|---|

## Scores
| Area | Score | Why |
|---|---|---|
```

Each fix names the timecode, the shot ID (from the EDL) and the cheapest fix. Don't redesign the film.

## 6. Loop rules

- Rounds 1–2 FAIL → back to the Editor. Round 3 FAIL → to the Showrunner for the owner, with this review and the cut.
- On a re-review, first confirm every numbered fix from the last review was answered in `edit-notes.md` and is actually fixed on screen.
- A fix that needs new generation (a new clip/keyframe) is sent to the Showrunner as a shot request, not counted against the cut loop until the media arrives.
- Never lower the bar between rounds.
