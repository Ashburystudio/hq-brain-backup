# Graphify map of this folder

A local knowledge graph of this team's rules, bot files, skills, workflows, plans, and scripts, so the bots look things up instead of re-reading files. It lives in `graphify-out/`. Building it uses no AI model and no tokens, and it works whichever LLM a bot runs on. This folder (Business Team) has its own map; the other team's folder has another.

## What is mapped
`AGENTS.md`'s companions (`TEAMS.md`, `TEAM.md`), bot files, skills, `bible/`, `plans/`, workflows, README, and `ops/` scripts.
**Not mapped, on purpose** (`.graphifyignore`):
- Confidential: `clients/` and `pipeline/` (client and prospect details).
- Working files that change daily: `analytics/`, `market/scans/`, `memos/`, `inbox/`, `outbox/`, packets.
- Logs, backups, media, CSV files.

## Keeping it current
- After changing a skill, bot file, rule file, workflow, plan, or bible file: `py ops/graphify_refresh.py` from this folder (seconds, no tokens). Don't use `graphify update`.
- **Weekly backstop:** the Windows scheduled task **"Ashbury Business weekly refresh"** in the Bots account runs `ops/graphify_weekly.cmd` every Sunday at 3:45 AM, or at the next sign-in if the PC was off. It also zips a backup of the setup (`ops/backup.py`) and checks token budgets. Logs: `ops/logs/graphify-refresh-last.txt`, `ops/logs/backup-last.txt`, `ops/logs/token-report-last.txt`.
- To stop the weekly task: `Unregister-ScheduledTask -TaskName "Ashbury Business weekly refresh" -Confirm:$false`.

## For Robert
`graphify-out\graph.html` is a clickable picture of the map (needs internet to draw). The bots never open it.

## Taking it out
Delete the block between the graphify markers in `AGENTS.md`, then `graphify-out/`, `.graphifyignore`, `ops/graphify_refresh.py`, and this file, and unregister the task.
