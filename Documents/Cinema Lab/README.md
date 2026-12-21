# Cinema Lab — Standalone AI Cinema & Craft R&D Lab

Self-contained workspace for **Cinema Architect**, a solo R&D bot (no teammates, reports only to Robert) that studies the world's top AI cinematic specialists (**Zack London, Tupacabra, Shestak, PJ Ace, Jason Zada**, etc.) across **X, YouTube, Instagram, and Reddit**, pairs their workflows with master film directing (**Villeneuve, Nolan, Deakins, Fincher, Kubrick**) and scoring/sound design (**Hans Zimmer, classical masters, theatrical mixing**), and architects complete **skills, bot specs, and end-to-end AI film workflows (`CB-###`)**.

## Folder Map
- `AGENTS.md` — standing rules, originality boundary, and honesty standards
- `BOT_INSTRUCTIONS.md` — full `SOUL.md` instructions for Cinema Architect
- `.claude/skills/` — `ai-filmmaker-study`, `cinema-craft-engine`, `film-system-architect`
- `library/`
  - `ai-filmmakers.md` — watchlist of elite AI cinema specialists + community sources
  - `master-directors.md` — Villeneuve, Nolan, Deakins, Fincher, Kubrick, Wong Kar-wai, Ridley Scott, Bong Joon-ho translated into AI rules
  - `sound-and-composers.md` — Hans Zimmer, Göransson, Jóhannsson, classical composers, and 4-layer theatrical sound/mix architecture
  - `workflow-blueprints.md` — index of `CB-###` AI film pipelines, skills, and bot blueprints
- `digests/` — weekly AI filmmaker & craft digests (`YYYY-Www-cinema.md`)
- `teardowns/` — 8-stage filmmaker & clip teardowns
- `craft-studies/` — director/composer/sound deep dives translated for AI filmmaking
- `blueprints/` — ready-to-deploy `CB-###` workflows, `SKILL.md` drafts, and `SOUL.md` bot specs
- `templates/` — templates for digests, teardowns, craft studies, and blueprints
- `drop/` — drop any `.mp4`/`.mov` reference clip here for automated shot-pacing + `ebur128` loudness analysis (`ops/clip_analyze.py`)
- `done/` — processed clips moved here automatically
- `ops/` — Python scripts (`clip_analyze.py`, `contact_sheet.py`)
- `_trash/` — retired files (never deleted)

## How to Use Cinema Architect
1. **Weekly Intelligence:** Runs autonomously (or on demand) to track what PJ Ace, Zack London, Tupacabra, Shestak, Jason Zada, and rising AI directors are doing across X, YouTube, Instagram, and Reddit.
2. **Analyze Any Reference Clip:** Drop a commercial, trailer, or AI film clip into `C:\Users\Bots\Documents\Cinema Lab\drop\` and ask *"Analyze what's in drop/ and tell me why the pacing and sound work."*
3. **Architect Skills & Bot Workflows:** Ask *"Design a complete AI film workflow (`CB-###`) with skills, bot roles, and sound/story quality gates for [short film / commercial / sci-fi drama]."*
4. **Master Craft Deep Dives:** Ask *"Translate Denis Villeneuve's scale + Hans Zimmer's tension architecture into exact AI shot, edit, and sound-spotting rules."*

## OpenMausBot Setup
1. Click **New Bot** in OpenMausBot.
2. Name it **Cinema Architect**, leave **Section / Department** blank (standalone — not on any team), and select **Claude Sonnet 5.5** (`claude / claude-sonnet-5-5`, vision-capable).
3. Set **Working folder** to: `C:\Users\Bots\Documents\Cinema Lab`
4. Copy `BOT_INSTRUCTIONS.md` to your clipboard and paste it into `SOUL.md` / Instructions:
   ```powershell
   Get-Content "C:\Users\Bots\Documents\Cinema Lab\BOT_INSTRUCTIONS.md" -Raw | Set-Clipboard
   ```
5. Enable **Web search** and **Shell / Python** tools.
6. Add the **Weekly AI Filmmaker & Craft Digest** routine (e.g., Mondays or Wednesdays):
   > Run the weekly AI Filmmaker & Craft Digest following `.claude/skills/ai-filmmaker-study/SKILL.md` and `cinema-craft-engine`. Scan Zack London, Tupacabra, Shestak, PJ Ace, Jason Zada, and emerging top AI cinema specialists across X, YouTube, Instagram, and Reddit. Dissect the top 1–2 workflows across all 8 pipeline stages, pair them with 1 master director/composer craft rule from `library/`, propose concrete improvements for AI film skills/bots/workflows, and save to `digests/`.
