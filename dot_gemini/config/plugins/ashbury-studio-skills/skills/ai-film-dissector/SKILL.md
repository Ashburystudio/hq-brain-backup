---
name: ai-film-dissector
description: "Deeply dissect winning, viral, or fight-scene AI films using deterministic FFmpeg/Whisper telemetry plus a 7-lens studio autopsy. Extracts pacing math, hook framing, color arcs, audio dynamics, fight choreography, and creator workflows into O(1)-token playbooks while strictly blocking asset copying. Use whenever the user shares AI film links, contest winners, local clips, or Drive videos to learn from or add to the contest playbook."
---

# AI Film Dissector (5-Stage Studio Autopsy)

Turn any winning, viral, or standout AI film into repeatable craft rules, pacing math, and anti-duplicate registry entries — without burning tokens watching raw 1080p files directly in the main chat.

## Stage 1 — Zero-Token Extraction (`ops/film_study.py`)
Download temporary `480p` copies strictly into scratch (never inside HQ), then run deterministic FFmpeg/PIL/Whisper extraction:

```powershell
py C:\Users\Bots\Documents\HQ\ops\film_study.py analyze <video> --slug <slug> --out-dir <scratch_out> [--meta <info.json>] [--subs <vtt>] [--whisper] [--action-strip]
```

This produces:
- `facts.md` (`<= 35` lines): runtime, AR, fps, full-film cut count, shot-length stats (`min/med/mean/p90/max`), quartile pacing curve (`Q1–Q4`), peak 15s window, `ebur128` (`LUFS`, `LRA`, `True Peak`), silence %.
- `hook_sheet.jpg`: `0–15s` at `1 fps` (timestamp-labeled tiles).
- `beats_sheet.jpg`: `36` evenly spaced frames spanning `0% → 100%` of the film.
- `action_sheet.jpg`: `2 fps` (30 tiles) across the peak 15s window (automatic if `>= 8` cuts in 15s, or force with `--action-strip`).
- `transcript.txt`: deduplicated VTT/SRT or local `faster-whisper` (`tiny`, CPU) lines.

## Stage 2 — 7-Lens Multimodal Dissection (Delegate to `flash` Subagent)
Never read dozens of contact sheets into the coordinator chat. Dispatch isolated `flash` subagents (one per 3–5 films, or `run_workflow` for large batches) to inspect `facts.md`, `transcript.txt`, `hook_sheet.jpg`, `beats_sheet.jpg`, and `action_sheet.jpg` and write `01_Knowledge/contest_intel/film_studies/<slug>.md` covering:

1. **0–5s Hook & Thumbnail Pull:** exact opening frame, focal accent, curiosity gap, mute-readability.
2. **Story Spine & Turn:** 1-sentence premise + turn, irony/plant, stakes timeline, emotional value flip.
3. **Cinematography & Color Arc:** aspect ratio, lens/framing shifts, dominant palette per act, lighting contrast.
4. **Editing Rhythm & Pacing Math:** actual cut cadence from `facts.md` (`cuts/min`, `Q1→Q4` acceleration/deceleration, median shot length).
5. **Audio & Voice Craft:** `LUFS`/`LRA`/silence usage, music/dialogue/SFX hierarchy, J/L-cut cues, real VO vs. TTS.
6. **AI Pipeline & Consistency Tricks:** verified creator tools/workflow (cited URL + date) + visual craft tricks hiding AI limits (stylization, shot length, cut-on-action, masked morphs).
7. **Why It Won / Went Viral + Off-Limits Assets:** exact jury/viewer edge AND explicit list of assets/plots/characters/prompts that must **never** be copied.

## Stage 3 — Action / Fight Scene Lens (Optional, `--action-strip`)
For anime/fight clips, generate dense `2 fps` strips and additionally record:
- **Anticipation → Impact → Recovery** frame cadence & hit-stop beats.
- **Silhouette & energy-trail readability** (background declutter, hero color separation).
- **Camera-axis continuity & transition hides** (whip-pans, impact flashes, speed lines, dust/smoke wipes hiding AI limb morphs).
- **Sound-drop impact timing** (pre-impact silence → sub-hit).

## Stage 4 — O(1) Vault Distillation
1. Import structured entries into `seen_entries_registry.csv` via `py ops/contest_intel.py import-json <entries.json>` (auto-rebuilds `saturated_tropes_index.md <= 50` lines).
2. Merge only the strongest cross-film principles into `contest_winning_playbook.md` (`<= 75` lines) and specialized playbooks (`shestak_masterclass.md`, `ai_fight_choreography_playbook.md`).
3. Put proposed edits to production skills (`video-prompter-2`, `frame-composer`, `audio-master`, etc.) into `00_Cockpit/inbox_proposals.md` (proposal-only rule).

## Stage 5 — Hygiene & Originality Firewall
- Delete temporary downloaded `.mp4` files from scratch once analysis is complete (keep text/JSON learnings in HQ).
- Run `py C:\Users\Bots\Documents\HQ\ops\graphify_refresh.py`.
- **Never claim you watched frames you didn't inspect.** If a download fails, label the study `Method: web/metadata only`.
- **Off-Limits Rule:** Extract grammar, pacing, lighting ratios, and judging mechanics only — never copy characters, plots, frames, or verbatim prompts.
