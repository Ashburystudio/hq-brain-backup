# Business Team: Ashbury Studio's business bots

7 bots (lead: 00 Chief of Staff) that run clients, sales, competitor watch, pricing, money, plans, and release. The Studio team makes every production in its own folder, `Ashbury Studios`; the two teams pass messages through a relay (`TEAMS.md`). Robert directs and approves.

## What's here
| Path | What |
|---|---|
| `AGENTS.md` | Rules for every bot. **Start here** |
| `TEAMS.md` | The two teams, the relay, message types |
| `TEAM.md` | This team's rules |
| `bots/` | 7 bot files and the roster |
| `workflows/` | Outreach cycle, competitor watch, client film, content week |
| `bible/` | Brand brief and decision log (master copies; the Studio keeps read-only copies) |
| `plans/` | Operating plan, content plan (master) |
| `.claude/skills/` | 9 skills (5 Business, 4 shared with the Studio) |
| `pipeline/`, `clients/` | Prospects and outreach; client folders (confidential) |
| `market/` | Competitors, prices, patterns, weekly scans |
| `analytics/` | Film costs, content numbers, clone numbers, weekly reports |
| `inbox/`, `outbox/` | Messages from and to the Studio |
| `packets/`, `memos/` | G4 release packets, decision memos |
| `ops/` | Scripts, logs, backups, and the relay |

## Setup (Bots Windows account)
1. **Once:** in a normal PowerShell window run `powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Users\Bots\Documents\Business Team\ops\setup_split.ps1"`. It checks both folders, rebuilds both maps, registers the weekly upkeep tasks and the relay task, and logs to `ops/logs/setup-split-last.txt`.
2. **MausBot:** create the 7 bots from `bots/` (`bots/README.md`), named `Business · 00 Chief of Staff` and so on. Working folder: `C:\Users\Bots\Documents\Business Team` for every one. Leave MausBot's global instructions box empty.
3. **Tools:** YouTube key (`YT_API_KEY`) and web search for 01; web search for 02 and 03. No one else gets keys.
4. **First job:** tell 00 Chief of Staff to send the Meridian GMT order to the Studio. The Studio Director brings you G1.

## How you work with it
- Approve with `G1 APPROVED` … `G4 APPROVED`. Anything else is feedback.
- Nothing is sent, posted, or spent outside an approved cap without you.
- Changes to shared files (rules, brief, decision log, content plan, shared skills): Ops (11) proposes, you say "confirmed", it backs up, applies, and the relay copies the change to the Studio.

## Maintenance
| To change… | Edit | Then |
|---|---|---|
| A bot's job or limits | `bots/` | Re-paste it into that bot in MausBot; `py ops\graphify_refresh.py` |
| How a task is done | `.claude/skills/<skill>/SKILL.md` | `py ops\check_setup.py`; `py ops\relay.py` if the skill is shared |
| Rules for everyone / this team | `AGENTS.md` / `TEAM.md` | `py ops\relay.py` (AGENTS.md is shared) |
| Brand or a decision | `bible/` | `py ops\relay.py` |
| What the map covers | `.graphifyignore` | `py ops\graphify_refresh.py` |
| Token budgets | `py ops\token_report.py` (also runs weekly) | Trim any file it flags |
