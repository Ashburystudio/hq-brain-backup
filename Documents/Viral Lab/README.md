# Viral Lab — Standalone Virality Research & Skeleton Engine

Self-contained workspace for **Viral Architect**, a solo bot (not part of any team) dedicated to hunting viral outliers across **Instagram, YouTube (Long-form & Shorts), TikTok, and X**, dissecting *why* they went viral, and distilling them into plug-and-play **Viral Skeletons (`VS-###`)**.

## Folder Map
- `AGENTS.md` — hard limits, originality rules, and honesty standards
- `BOT_INSTRUCTIONS.md` — full `SOUL.md` instructions for Viral Architect
- `.claude/skills/` — `viral-hunt`, `viral-deconstruction`, `skeleton-engine`
- `library/`
  - `skeletons.md` — master index of extracted `VS-###` formulas and validation status
  - `hooks.md` — categorized fill-in-the-blank scroll-stoppers across all 4 platforms
  - `pattern-trends.md` — what meta-patterns are surging, steady, or saturating
  - `watch-targets.md` — autonomous hunt seeds (Track A: Universal cross-niche; Track B: AI cinema/ads, business history, AI/tech)
- `skeletons/` — detailed plug-and-play `VS-###-<slug>.md` blueprints
- `hunts/` — weekly & on-demand multi-platform hunt reports (`YYYY-Www-hunt.md`)
- `breakdowns/` — 7-layer forensic teardowns (`YYYY-MM-DD-<platform>-<slug>/`)
- `templates/` — markdown templates for hunts, breakdowns, and skeletons
- `drop/` — drop any `.mp4`/`.mov` video here (plus optional matching `.txt` note with link/views/followers) for frame-by-frame dissection
- `done/` — processed videos moved here automatically by `ops/viral_extract.py`
- `ops/` — Python scripts (`yt_outliers.py`, `yt_purge.py`, `viral_extract.py`, `contact_sheet.py`)
- `_trash/` — retired files (never deleted)

## How to Use Viral Architect
1. **Autonomous Hunt:** Ask *"Run a viral hunt across IG, YT, TikTok, and X"* (or let the weekly routine run automatically). It finds outliers on its own and updates `hunts/`, `breakdowns/`, `skeletons/`, and `library/`.
2. **Send a Link / Post:** Paste any YouTube, Instagram, TikTok, or X link (or thread text) and ask *"Break this down and extract the skeleton."*
3. **Drop a Video:** Put any video file in `C:\Users\Bots\Documents\Viral Lab\drop\` (optionally add `<filename>.txt` with URL, view count, follower count, and why it caught your eye) and tell Viral Architect *"Break down what's in drop/."*
4. **Plug In Your Content:** Ask *"Plug [topic / product / story] into the best skeleton for [Instagram Reels / YouTube Shorts / YouTube Long-form / TikTok / X]."*

## Tools & Optional Setup
- **YouTube Data API v3 (`ops/yt_outliers.py`):** Automatically reads `YT_API_KEY` from your environment or `%USERPROFILE%\.youtube\api_key.txt`.
- **Video Frame Extraction (`ops/viral_extract.py`):** Uses `ffmpeg`, `ffprobe`, and `Pillow` (all standard in this environment).
- **Optional Audio Transcription:** To auto-transcribe dropped videos locally, run:
  ```powershell
  py -m pip install faster-whisper
  ```

## OpenMausBot Setup (Quick Reference)
1. Click **New Bot** in OpenMausBot.
2. Name it **Viral Architect**, leave **Section / Department** blank (standalone — not on any team), and select **Claude Sonnet 5.5** (`claude / claude-sonnet-5-5`, vision-capable).
3. Set **Working folder** to: `C:\Users\Bots\Documents\Viral Lab`
4. Copy `BOT_INSTRUCTIONS.md` to your clipboard and paste it into `SOUL.md` / Instructions:
   ```powershell
   Get-Content "C:\Users\Bots\Documents\Viral Lab\BOT_INSTRUCTIONS.md" -Raw | Set-Clipboard
   ```
5. Enable **Web search** and **Shell / Python** tools.
6. *(Optional)* Add a **Weekly Viral Hunt** routine (e.g., Monday mornings) with this prompt:
   > Run the weekly autonomous viral hunt following `.claude/skills/viral-hunt/SKILL.md` across Instagram, YouTube (Long-form & Shorts), TikTok, and X (Track A universal + Track B active niches). Save the report to `hunts/`, write full 7-layer breakdowns in `breakdowns/` for the top 3–5 transferable hits, extract or update `VS-###` skeletons in `skeletons/` and `library/`, and summarize the best plug-and-play opportunities.
