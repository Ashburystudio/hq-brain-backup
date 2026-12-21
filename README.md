# HQ Brain, Skills & Workflow Version Mirror

Automated, secret-safe text/code/skills mirror covering:
- `Documents/HQ/` — HQ Cockpit, Knowledge Brain, Registry, Handoffs, `04_Skills_Master`, `ops/`
- `Documents/<Venture>/` — All 8 sibling venture folders (Markdown, scripts, JSON configs only; excludes `clients/`, `pipeline/`, `clone/`)
- `dot_gemini/config/plugins/` — Antigravity plugin skills
- `dot_claude/skills/` — Global Claude skills
- `dot_openmausbot/` — Non-secret structural JSONs

Strictly excludes heavy media, caches, private client/clone folders, files > 2 MB, and any file matching secret filename globs or content API-key patterns.

## Quick Revert / Restore Commands
```powershell
# View recent snapshots (or filter to one skill/file)
py C:\Users\Bots\Documents\HQ\ops\github_sync.py --history
py C:\Users\Bots\Documents\HQ\ops\github_sync.py --history Documents/HQ/04_Skills_Master/video-prompter-2/SKILL.md

# Safely extract an older version into HQ/_trash/restored-YYYY-MM-DD/ without clobbering live files
py C:\Users\Bots\Documents\HQ\ops\github_sync.py --restore <commit> Documents/HQ/04_Skills_Master/video-prompter-2/SKILL.md
```
