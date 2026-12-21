---
name: lean-short
description: Robert's own 20-30 s shorts, directed or hands-off (not client or clone work).
---

# Lean short

Goal: a short worth posting. A story in three beats, a look that stops the scroll, sound with body, no major flaws. At most one 5-hour Claude usage window (aim: half), the card's credit caps, the film under 1 GB on disk.
**Finishing comes first.** Minor flaws are accepted to stay inside the caps and are listed in the packet. Major flaws (below) never ship: fix them for free, use the fallback, or cut the shot.

This skill replaces the short-form workflow, creative-pipeline's step table, the K1-K4 rounds and taste-loop section 9's checkpoints for this job. AGENTS.md applies in full. Where another skill disagrees on an own short, this one wins.

## Two modes (the card says which)
- **Directed (default).** Robert picks the idea (G1), sees the hero frame and the timed rough (G2), and passes the final after watching it with sound (G3). 18 and 13 only block or list fixes; they never pass for him.
- **Hands-off (only when he says "hands-off").** His request is G1. 18 stands in for G2 and G3 under the stricter checks below. The aim is a film he would have passed himself.

## Load only this
AGENTS.md, TEAM.md, your bot file, this skill, `films/<film>/job.md`, and the files your step names. No other films. No treatment, plan, blueprint or ruling files. Skip the graph report: your step names your files.

## Usage budget (every step)
Every tool call re-sends the whole chat, so calls, pictures and long outputs are what spend the window.
| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Tool calls, at most | 8 | 15 | 5 | 35 | 15 | 8 | 25 | 25 | 12 | 8 |
| Images you open, at most | 0 | 0 | 0 | 15 | 0 | 4 | 6 | 4 | 12 | 2 |
- No subagents. One chat per step; never re-read a file already in the chat.
- Command output goes to a file; read only the lines you need (`check.txt` summary lines, never JSON).
- At the cap: finish with what you have (fallbacks, minor flaws listed) and write Status. Never open a second round to stay in budget.
- Your reply to 15 is one line: step, result, next. Details live in `job.md`.
- Models (MausBot): 05 and 18 the strongest; 07, 08, 13 and 15 Sonnet.

## The run: one fresh chat per step
| Step | Bot | Does | Opens | Leaves |
|---|---|---|---|---|
| 1 | 15 | preflight, caps, mode | taste profile | `job.md` (top lines) |
| 2 | 05 | 3 ideas, pick, the card | short-drama-idea-bank, then cinematic-shorts Part 2 | `job.md` |
| 3 | 18 | card check | card | verdict |
| 4 | 07 | hero frame, then start frames | image-prompter-2, taste profile | stills sheet |
| 5 | 08 | temp sound, timed rough from the stills | sound-design | `edit/<film>-rough.mp4` |
| 6 | 18 | stills and rough check (hands-off G2) | card, sheet, rough sheets | verdict |
| 7 | 07 | video, check each take | video-prompter-2, generation-runs | takes |
| 8 | 08 | sound, listen, cut, check sheets | sound-design | `edit/<film>-v1.mp4` |
| 9 | 18 | final check (hands-off G3) | card, sheets, `edit/check.txt` | verdict |
| 10 | 13 | rights, then packet | quality-and-rights blocks, licences | G3 packet |

15 works at step 1 only; to move the job on it sends one line (`lean-short step N, film <slug>`) and reviews nothing. 06 and 09 are not used. Directed: after step 2 Robert picks (G1); after step 6 he sees the hero frame and rough (G2); after step 10 he watches (G3).

## Step 1: preflight (free, before any spend)
Video model returns a price; Higgsfield balance covers the cap; the free ElevenLabs check passes; `ffmpeg -version` and `earshot doctor` run. Any failure: tell Robert at once and stop.

## Step 2: the idea (05)
Run short-drama-idea-bank for a 20-30 s short: at least 3 ideas, each scored, each on one line with its three beats. Directed: Robert picks. Hands-off: take the best-scoring idea that passes the gate. Then cinematic-shorts Part 2 for the shots, inside the card.

**Idea gate: every answer yes, or take the next idea**
1. Three beats a viewer could retell: someone wants something, does something, something changes.
2. A hook in the first 2 seconds: something happens, or an image that raises a question. Never an empty frame.
3. At most 3 shots, 5-10 s each, 20-30 s in all; one place from one master still; one action per shot.
4. Every cut changes shot size or angle strongly; no changing state (pouring, breaking, a walk that must resume) carries across a cut.
5. No on-screen text, close hand work or crowds.

## The card is the only plan
Copy `workflows/job-card.md` to `films/<film>/job.md`. 80 lines at most. No other planning file. A decision is one Status line. The **Look** line follows Robert's taste profile (always gritty film grain, never the sleek AI look); the **Sound** line names its reference.

## Hero frame first (07, step 4)
Write every image prompt with image-prompter-2 and every video prompt with video-prompter-2. Make the hero frame (the turn's image) first. It must be striking alone, as a still someone would save. If 5 tries don't get there, the idea is too weak: back to step 2 once, then HOLD.

## Timed rough (08, step 5)
A rough from the stills before any video credits: each still held for its shot length (`assemble.py` takes `.png`/`.jpg` clips) with temporary sound (`earshot make` or the first ElevenLabs takes). It proves the three beats read at speed. If they don't, fix the card, not the pictures.

## Limits
- Stills: Nano Banana Pro at 2k (generation-runs), at most 5 tries per still. Video: 1 take per shot, plus 1 retry for the whole film. The prompt sent must equal the card's prompt.
- Step 7: run `check_cut.py` on each take (`--step 12`) against **Must see** and **Must not happen**. Fail: the retry, then the shot's **Fallback**.
- Sound: one round of takes (2 per cue at most), one fix pass after 18. Then ship, or HOLD if a major flaw remains.
- Scripts: only `ops/lean/assemble.py`, `check_cut.py`, `size_check.py`, export_check and earshot. Write none; save no frame folders, `.npy` or `.npz`.
- Look at sheets; open at most 2 full frames per step. Reports: 10 lines at most.
- Disk: run `py ops/lean/size_check.py films/<film>` after any step that writes media. FAIL means move superseded media to `_trash/` before going on. The film stays under 1 GB.

## Major flaws (block; never ship)
- An object appears, vanishes, jumps or changes shape across a cut or inside a shot.
- Something starts mid-air, pops in, morphs, or an action restarts after it ended.
- An element looks pasted on, at the wrong scale, or a wipe or seam shows.
- A smudge, patch, ghosting or warp visible at phone size; broken faces, hands or text.
- Sound that is hiss or noise without body; a sound with no visible cause; a key event with no sound; level that ignores the story.
Minor (accept inside the caps, list in the packet): slight grade or grain mismatch, small framing drift, one soft frame.

## Checks (18)
- Card: the gate honestly met, the three beats and hook read, prompts match shots, every shot has a usable fallback.
- Stills and rough: the hero frame is striking alone; same place and light; the rough tells the three beats at speed.
- Final, only a file with sound: walk every shot sheet (`--step 6`) tile by tile against **Must not happen** and the major flaws; look at every cut pair; read `edit/check.txt` (earshot and export_check).
- Stills and meters can fail work, never pass it alone. Hands-off PASS needs all three: clean sheets, a clean listen, the rough read.
- Verdict: PASS (hands-off only), FIX (at most 3, each with a shot or frame) or HOLD. 10 lines.

## Cut, listen and check (08, step 8)
Write `films/<film>/cut.json` (format: `workflows/cut-example.json`), then:
1. `py ops/lean/assemble.py films/<film>/cut.json`
2. `py ops/lean/check_cut.py films/<film>/edit/<film>-v1.mp4 --cuts <frames assemble printed> --step 6` (12-tile pages: `-shot1-p1.jpg` ...)
3. `earshot timeline films/<film>/edit/<film>-v1.mp4 > films/<film>/edit/check.txt`
4. `earshot critique films/<film>/edit/<film>-v1.mp4 >> films/<film>/edit/check.txt`
5. `py .claude/skills/finish-and-deliver/scripts/export_check.py films/<film>/edit/<film>-v1.mp4 --format vertical --seconds <length> >> films/<film>/edit/check.txt`
6. `py ops/lean/size_check.py films/<film>`
Fix any FAIL before step 9. Sound bar: sound-design "Listening".

## Status and usage limits
Add one Status line to `job.md` before you report: step, result, credits, next. Robert notes his Claude usage % (Settings, Usage) before step 1 and after step 10; 15 records both in Status, so each film's real cost is known. If a usage limit stops the run, the next chat reads `job.md` and carries on from the last line.

## Delivery (13)
G3 packet, 10 lines: the file, credits used, the minor flaws left in, what nobody could check. Hands-off: marked "HANDS-OFF: passed 18 and 13; Robert has not seen it". Nothing is posted.
