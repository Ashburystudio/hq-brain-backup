---
name: studio-automation
description: Changing the setup safely: propose, confirm, back up, apply, check; scripts, keys, map, backups.
---

# Studio automation

## Change procedure (every change to AGENTS.md, bots/, .claude/skills/, ops/)
1. **Propose:** the exact change (old text → new text, or the new file) and why, in a memo or packet.
2. **Wait** for Robert to write "confirmed".
3. **Back up:** copy every file you'll touch to `ops/backups/YYYY-MM-DD-<change>/`, keeping its path.
4. **Apply** the change.
5. **Check:** `python ops/check_setup.py`, then `python ops/graphify_refresh.py` (or `py`). Both must pass.
6. **Report:** what changed, the backup path, the check output. If a bot file changed, tell Robert to re-paste it into that bot in MausBot (MausBot keeps its own copy of the instructions).
Rollback: copy the backup files back and rerun step 5.

## The Windows side (Bots account)
- The bots run in the **Bots** Windows account (standard user, not admin). Two sibling folders in `C:\Users\Bots\Documents`: `Business Team` (this team) and `Ashbury Studios` (the Studio team). Each is self-contained. Ops (11) maintains the shared files (the list is in `TEAMS.md`), and edits them only here; the relay copies them to the Studio folder. The Studio Director (15) maintains the Studio-only files.
- **The relay** (`ops/relay.py`, scheduled task "Ashbury relay", every 5 minutes) is the only bridge between the folders: it moves `outbox/` messages into the other team's `inbox/` and refreshes the Studio's read-only copies of the shared files. Run `py ops/relay.py` to deliver right now. Log: `ops/logs/relay-last.txt`.
- Claude's desktop shell is a Linux VM that mounts this folder. It can't run Windows commands or install Windows programs. For Windows steps, write a `.ps1` or `.cmd` into `ops/`, have it log to `ops/logs/<name>-last.txt`, ask Robert to run the one-line command, then read the log.
- A PowerShell window is admin only if its title bar says "Administrator:". Nothing here needs admin.

## Keys and tools
| Tool | Who | Where the key lives |
|---|---|---|
| Higgsfield | 07, 14 (12 read-only) | Its MCP or app sign-in in the Bots account |
| ElevenLabs | 08, 14 | `C:\Users\Bots\.elevenlabs\api_key.txt` (the key alone) or env var `ELEVENLABS_API_KEY` |
| FFmpeg, Python 3.10+ | 09, 11, 12 | On PATH in the Bots account (already installed for the YouTube team) |
Never write a key into this folder, a log, or chat.

## Script standards
- Python 3.10+, standard library unless there's a strong reason. A docstring at the top: what it does, usage, what it reads and writes, exit codes.
- Scripts never delete. They move to `_trash/`.
- Print plain PASS/WARN/FAIL lines a bot can paste into a handoff.
- Paths relative to the project root, so the folder can move.
- Test on a real input before handing it over, and say what you ran.

## Graph map (graphify)
See `GRAPHIFY.md`. Refresh with `python ops/graphify_refresh.py` after changing mapped files. Weekly backstop: Windows scheduled task "Ashbury Business weekly refresh" (the Studio folder has its own). Confidential and fast-changing folders are excluded in `.graphifyignore`. Never add `clients/` or `pipeline/` to the graph.

## Backups
MausBot has no team export, so this folder is the master copy of the team. The weekly task runs `ops/backup.py`, which zips the setup (text files) into `ops/backups/weekly-YYYY-MM-DD.zip` and keeps the last 8.
