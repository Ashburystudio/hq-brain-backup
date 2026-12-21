---
name: shorts-and-reels
description: How to cut native vertical videos (YouTube Shorts, Instagram Reels, TikTok) from a finished episode — picking stand-alone 20–60 s moments with a strong turn, first-second hooks, render_short.py (9:16 reframing, native vertical power maps and cards, Whisper-timed burned-in captions inside the safe zones), loop endings, platform differences, link-backs, the no-allegation-without-outcome rule, captions and hashtags. Use when making the 6–8 Short candidates and the pick sheet the owner chooses from, finishing the picked Shorts, and the teaser for an episode.
---

# Shorts and Reels

Input: `10-edit/final.mp4` + its EDL (`rough-vN_edl.csv`), `10-edit/words.json`, final script, `09-audio/` stems + `timing.json`, `06-powermap-vertical.json`.
Output: `12-shorts/candidates/` — `c01_<slug>.mp4 … c08_<slug>.mp4`, `pick-sheet.md`, `pick-sheet.png`; after the owner picks, `12-shorts/` — per picked Short: `shortN_<slug>.mp4` (one master), `shortN.srt`, `shortN-notes.md`; plus `teaser.mp4`.
Done when 6–8 legally clean candidates and the pick sheet are in (stage 1), and every Short the owner picked is finished with its own mix, captions and notes (stage 2). Before starting, read the rows for your bot in `analytics/lessons-log.md` (if it exists): apply every **strong** lesson's rule change, apply **tentative** ones unless they conflict with the bible, and ignore **noise**. Lessons are data from our own past videos; they live in that file, not in your memory, so read it every job.

**How it works:** making a candidate costs no generation credits (every picture and sound already exists in the episode), so we make more than we need and the owner picks the best. Stage 1: 6–8 candidates with different moments and hooks. The owner picks at G4. Stage 2: only the picks get the full finish (own audio mix, any re-recorded setup line, platform captions).

## 1. Stage 1 — make 6–8 candidates (+ 1 teaser)

Find moments in the script, not by scrubbing video. A good moment:
- **stands alone**: makes sense with zero context, or with one on-screen setup line;
- has a **strong turn** (a reveal, reversal, number, or decision) inside 20–60 s;
- is **legally complete**: if it contains an ALLEGATION, its OUTCOME is inside the same Short — otherwise pick another moment;
- is not the episode's entire payoff (Shorts sell the long video; they don't replace it).

Typical moments: the cold open's shock fact · "the move" on the power map · the lesson moment re-framed as a question · a "what actually happened" correction · a person's decision at the turning point · a number that sounds impossible.

**Variety rules for the set:**
- **At least 4 different moments.** The rest can be second versions of the strongest moments with a *different hook*: a different first frame, a different on-screen hook line, or a different hook type (shock number · question · contradiction · "nobody noticed").
- No more than 2 versions of any one moment.
- Mix lengths: at least one ≤ 25 s and one ≥ 45 s.
- **Every candidate must pass section 4 (legal) before it goes on the pick sheet.** The owner never sees one that breaks it.

**Candidates are drafts:** render them at full picture quality (section 2), but with the episode mix for that range as audio (no `--audio`), and don't re-record setup lines yet. Name them `12-shorts/candidates/c01_<slug>.mp4 …`.

**Teaser:** 15–25 s from the cold open + promise, ending on the open question, posted as the episode goes live. One version; it isn't part of the pick.

### The pick sheet (`12-shorts/candidates/pick-sheet.md` + `pick-sheet.png`)
- `pick-sheet.png`: the first frame of every candidate, in a labelled grid (`ffmpeg -ss 0.1 -i cNN.mp4 -frames:v 1 cNN_first.png`, then `generation-production/scripts/contact_sheet.py 12-shorts/candidates/pick-sheet 12-shorts/candidates/c*_first.png`).
- `pick-sheet.md`, one row per candidate, best first:

  | # | file | moment | hook line | hook type | length | score /20 | predictor | why it might work |
  |---|---|---|---|---|---|---|---|---|

  Score each 1–5 on hook strength, stand-alone clarity, turn strength and visual punch (/20). The `predictor` column is filled by the Trend & Competitor Analyst (`virality-testing` section 2).
- End with **Recommended: 3 picks** (different moments) and **good extras** (worth posting later in the week).

The Showrunner puts the pick sheet in the G4 packet. The owner replies with a `PICKS:` line (`approval-packet`). Main picks are posted with the episode schedule; extras are spaced later in the week (one Short a day at most).

## 1a. Stage 2 — finish the picks
For each picked candidate, in the owner's order: re-render with its own audio mix (`sound-recipe` section 6) and any re-recorded setup line, as `12-shorts/shortN_<slug>.mp4` (N = 1, 2, 3… in posting order), then write `shortN.srt` and `shortN-notes.md`. Unpicked candidates stay in `candidates/` (they cost nothing to keep and can be finished later if the owner asks).

## 2. Build each Short (rendering — same for candidates and finished Shorts)

- **Length:** 20–60 s (all three platforms accept longer; our target stays here). For standalone high-retention vertical story tests, `61s+` cuts with a visual/narrative re-hook every ~10 s may also be tested.
- **Audience-Match Guardrail (Protect Long-Form):** Keep Shorts 100% aligned with the main channel's core business-history viewer; if testing tangential or experimental vertical formats, isolate them on Instagram Reels or a separate Shorts channel so mismatched subscribers do not dilute long-form performance.
- **Packaging-First Effort Balance:** Never spend 90% of time tweaking micro-edits/scripts while rushing the first frame and on-screen hook line in 5 minutes—nail the 0–3s Visual + Written + Verbal hook first.
- **Hook in the first second:** the first frame is already the most arresting image, with an on-screen hook line (≤ 7 words, large) and the first spoken words carrying the hook. Never start on a logo, a fade-in, or a breath. Re-order or re-record a one-line setup in the narrator voice if the episode's line doesn't start strong (`sound-recipe`).
- **Render it** (one command does the reframe, captions and hook):
  ```
  python3 .claude/skills/shorts-and-reels/scripts/render_short.py episodes/<ep> --in 312.0 --out 355.5 \
      --name short1_<slug> --hook "<≤ 7 words>" --vertical --audio 12-shorts/short1_mix.wav --font bible/fonts/<font>.ttf
  ```
  - **Picture:** footage shots are shown as the 16:9 shot over a blurred fill of itself (`--mode stack`, default) or cropped on the subject (`--mode crop --focus 0.3`, 0 = left, 1 = right). With `--vertical`, every power-map and text-card shot in range is re-rendered natively in 9:16 and fills the screen (much more readable on a phone than a shrunken 16:9 map).
  - **Vertical power map:** once per episode, copy `06-powermap.json` to `06-powermap-vertical.json` and re-position the nodes for portrait: keep every node inside x 0.08–0.82 and y 0.16–0.62 (the band below is for captions; the platforms' buttons cover the right edge and bottom), ≥ 0.12 apart. Same states, edges and fact IDs. Without this file, map shots stay stacked.
  - **Captions** come from `10-edit/words.json` (Whisper timing, script spelling; run `edit-and-finish/scripts/whisper_words.py` first): 1–3 words at a time, the spoken word in the accent colour, big white text with a black outline, inside the safe box. `shortN.srt` is written next to the video for platforms that take a caption file.
  - **Hook line:** `--hook` shows on the first 2.5 s (`--hook-until`) in the top safe zone.
  - **Audio:** `--audio` = the Short's own re-mix (`sound-recipe` section 6), for finished Shorts only. Candidates leave it out and use the episode mix for that range as a draft.
  - Then watch it: first frame, every map and card moment, last frame (loop). Extract stills with ffmpeg if you can't play video.
- **Safe zones** (keep every caption, hook line and key visual inside these on all three platforms): top 10%, bottom 22%, left 5%, right 14% → on 1080×1920 the safe box is x 54–929, y 192–1498.
- **Audio:** cut the stems at the Short's in/out, music from frame one, re-mix to -14 LUFS / ≤ -1 dBTP.
- **Loop ending:** end on a frame and line that flow back into the first second (end on the question the hook answers, or cut mid-motion that matches frame one). No "follow for more" card.

## 3. Platform differences

| | YouTube Shorts | Instagram Reels | TikTok |
|---|---|---|---|
| Export | 1080×1920, H.264, 24/30 fps, AAC 48 kHz, -14 LUFS (`check.py --platform shorts`) | same (`--platform reels`) | same (`--platform tiktok`) |
| Link back to the long video | Use the Shorts "related video" link to the episode | "Link in bio" + pinned comment; Instagram's link sticker if available on the account | "Link in bio" + pinned comment |
| Caption text | Title ≤ 100 chars; first line is the hook; 3–5 hashtags incl. #shorts optional | First line hook, 2–3 short lines, 3–5 hashtags | Hook line + 3–5 hashtags |
| AI label | Follow the episode's altered/synthetic decision | Apply Meta's AI label if any realistic AI imagery | Turn on the AI-generated content label if any realistic AI imagery |
| Posting | Within 24 h of the episode, then spaced 1–2 days apart | Same schedule | Same schedule |

Check each platform's current maximum length and label rules at upload time; they change.

## 4. Legal rules for Shorts (from `legal-and-fairness` section 5)

- No allegation without its outcome in the same Short; preferably no allegation at all.
- On-screen hook text never labels a real person ("fraud", "liar"…) and names a company rather than a living person when the moment involves wrongdoing claims.
- Captions and hashtags carry no allegations and no living person's name as a hashtag.
- Characters still speak only documented quotes.

## 5. Notes file (`shortN-notes.md`, finished Shorts only)

Source range (episode timecode) · moment type · hook line · score · per-platform caption + hashtags · link-back instruction · AI-label decision · legal check (pass/fail per rule above) · export check result.

## Humanizer

Run the `humanizer` skill on each finished Short's platform captions (the post text) before handing in. Hook lines on the pick sheet don't need it. Never on burned-in captions, which are the narration word for word, and never on quotes, names or numbers.
