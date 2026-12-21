---
name: viral-deconstruction
description: Forensically reverse-engineer any viral video, Reel, Short, TikTok, or X post/thread into 7 structured analytical layers to isolate the transferable mechanics behind its spread.
---

# Viral Deconstruction

Use whenever dissecting a hit from `viral-hunt`, a URL/thread pasted by Robert, or a video dropped into `drop/`.

Read `AGENTS.md` first. Never copy assets; extract **mechanics only**.

## Step 1 — Gather & Inspect the Evidence
Choose the path that matches the input:

### Path A: Local Video in `drop/`
1. Run:
   ```powershell
   py ops/viral_extract.py drop/<filename>
   ```
   This creates `breakdowns/<slug>/` with `hook/` (0.5s frames for first 5s), `scenes/` (cut frames with timestamps), `hook-sheet.jpg`, `scenes-sheet.jpg`, `facts.md`, and `transcript.txt` (if `faster-whisper` is installed), and moves the source video + `.txt` note to `done/`.
2. Read `facts.md`, `hook-sheet.jpg`, `scenes-sheet.jpg`, `transcript.txt` (if created), and Robert's note.
3. Open individual frames in `hook/` or `scenes/` **only** when a contact-sheet tile is too small to read text or visual detail.

### Path B: URL, Post, or Thread (No Local File)
1. Gather public metadata and context via web search/fetch (or `ops/yt_outliers.py` for YouTube stats & channel median).
2. If Higgsfield video URL analysis is available in your tools and it's a YouTube URL, you may analyze by URL (never upload external videos anywhere to publish).
3. If a page hits a login wall or blocks scraping, stop on that route, mark what is `not readable`, and clearly state any blind spots (e.g., *"frame-level pacing not observed; analysis based on public transcript/metadata"*).

## Step 2 — The 7-Layer Forensic Teardown
Create `breakdowns/YYYY-MM-DD-<platform>-<slug>/breakdown.md` from `templates/breakdown-template.md` and fill every layer:

1. **Outlier Proof & Context**
   - Platform, format (Reels, Carousel, YT Long, YT Short, TikTok, X Thread, X Video, X Post), URL, creator/handle, follower/sub baseline, views/engagement, outlier ratio (or velocity notes), publish date, retrieval date.
2. **0–3s Scroll-Stop Hook Audit**
   - **Visual hook:** first frame composition, contrast, motion, subject, camera angle.
   - **Verbal / Audio hook:** exact opening premise (paraphrased/summarized; quote ≤15 words max if needed), sound hit/music drop/silence.
   - **On-Screen Text / X Line 1:** typography/placement or first tweet line.
   - **Viewer Identity & Curiosity Trigger:** what it implies *about the viewer* and what open loop forces the next 3 seconds.
3. **Retention Architecture**
   - **Beat Map:** timed segments (`0:00–0:03`, `0:03–0:10`, ...) or slide/tweet map (`Tweet 1`, `Slide 2`, ...), noting what shifts on screen/text at each beat.
   - **Open Loops & Re-Hooks:** exact points where a new question, escalation, contrast, or pattern interrupt resets attention.
   - **Pacing & Cut Curve:** total cuts, avg shot length (from `facts.md` when available), first-5s cut density vs. body, audio/visual rhythm.
   - **Payoff & Ending:** resolution, twist, loop back to 0:00, or debate/save CTA.
4. **Spread Psychology & Algorithm Triggers** *(label each as `hypothesis`)*
   - **Watch Time / Dwell:** what kept viewers past the 3s and 50% marks.
   - **Share Trigger (Social Currency):** why someone sends this to a friend or reposts it (status, identity, utility, surprise, "you need to see this").
   - **Save / Bookmark Trigger:** why someone saves it for later (checklist, system, reference, visual inspiration).
   - **Comment / Debate Trigger:** intentional ambiguity, polarizing framing, missing piece, or relatable tension.
5. **Signal vs. Noise Separation**
   - **Transferable Signal (keep):** structural mechanics that work regardless of who posts them.
   - **Non-Transferable Noise (strip out):** creator celebrity, massive existing fanbase, timely news luck, high-budget stunt, or unrepeatable access.
   - **Transferability Score:** `1` (unrepeatable luck) to `5` (pure plug-and-play structure).
6. **Skeleton Link (`VS-###`)**
   - Hand off to `skeleton-engine`: either create a new `skeletons/VS-###-<slug>.md` or link to an existing `VS-###` and log this piece as a new cross-niche proof point.
7. **Off-Limits Assets (Never Copy)**
   - Explicitly list footage, likeness, voice, script phrasing, unique data/reporting, music/SFX, and brand marks that belong strictly to the original creator.

## Step 3 — Update Log
Append one concise line to `log.md`.
