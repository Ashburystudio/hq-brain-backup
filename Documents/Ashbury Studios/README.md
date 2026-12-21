# Ashbury Studios: the Studio team

12 bots. Nine of them (lead: 15 Studio Director) plan and make every production (films, One Light studies, clone episodes, social cuts, Robert's short dramas and series) and learn Robert's taste from his corrections. They also make content that has nothing to do with the business side. A Critic (18) reviews the work at checkpoints so it stays at a high level, a Technique Scout (16) works beside them tracking new methods and tools, and a Content Analyst (17) tracks how posted content does. The Business team works in its own folder, `Business Team`; the two teams pass messages through a relay (`TEAMS.md`). Robert directs and approves.

## What's here
| Path | What |
|---|---|
| `AGENTS.md`, `TEAMS.md` | Rules for every bot; how the teams work together (read-only copies, kept current by the relay) |
| `TEAM.md` | This team's rules |
| `bots/` | 12 bot files and the roster |
| `workflows/` | Spec film, client film, original film, content week, short form (short dramas, shorts, series) |
| `taste/` | How the studio learns Robert: profile, corrections, library, autonomy levels |
| `films/`, `content/`, `series/` | Every production; weekly posts; series bibles, cast and locations |
| `ideas/`, `results/` | The idea board Robert picks from (G1); the Content Analyst's post ledger, numbers, lessons and weekly notes |
| `lab/` | The Technique Scout's ledger, stack map, weekly briefs, proposals and model profiles |
| `clone/` | Robert's AI clone: consent, persona, examples, measurement (confidential) |
| `bible/`, `plans/` | Read-only copies of the brand brief, decision log and content plan; `bible/sound/` is the brand sound (the Studio's own) |
| `.claude/skills/` | 23 skills (19 Studio, 4 shared with Business) |
| `inbox/`, `outbox/` | Messages from and to Business |
| `packets/` | Gate packets |
| `ops/` | Scripts, logs, backups; `new_film.py` (films, short dramas, shorts, series), `contact_sheet.py` |

## Setup (Bots Windows account)
1. **Once:** run the setup script in the Business Team folder (`ops\setup_split.ps1`; see its README). It also sets this folder's map and weekly task.
2. **MausBot:** create the 12 bots from `bots/` (`bots/README.md`), named `Studio · 15 Studio Director` and so on. Working folder: `C:\Users\Bots\Documents\Ashbury Studios` for every one. Leave MausBot's global instructions box empty.
3. **Tools:** first run `ops\check_tools.cmd` (double-click): it checks Python, Pillow, FFmpeg and the key files and tests the Studio scripts on a short clip, and tells you what to fix. Then: Higgsfield for 07 and 14; ElevenLabs key (`C:\Users\Bots\.elevenlabs\api_key.txt`) for 08 and 14; web search for 05. 17 reads Instagram numbers through a read-only script whose token sits in `C:\Users\Bots\.ashbury\` (step 7). No one else gets keys.
4. **Your taste:** answer `taste/taste-interview.md` and add 10 loved and 5 hated references to `taste/library/`.
5. **Clone:** answer `clone/persona-interview.md`, fill the baseline in `clone/measurement.md`, record the capture session, say "confirmed" to `clone/consent.md`.
6. **Your own content:** to start a project, ask 05 for ideas (it runs your short-drama idea bank), refine, then say go; or brief 15 directly (no `order` needed). Say "hands-off" and the Studio makes it without you: the Critic and QA hold the bar, and the finished piece waits for you. Your own projects never go through Business. Client and spec work arrives as `order` messages from Business.
7. **Instagram numbers (so 17 needs nothing from you):** follow `ops/instagram-numbers-setup.md` once (about 30 minutes, then `ops\ig_connect.cmd` per account and `ops\ig_schedule.cmd`).

Optional: `py ops\build_claude_agents.py` makes the team available as Claude Code subagents.

## How you work with it
- Approve with `G1 APPROVED`, `G2 APPROVED`, `G3 APPROVED`. Every change you make is logged so the Studio learns it.
- QA is easy-going on your own projects: it blocks only direct copying, a real person without consent, or lifting from a movie, show or game, and tells you why. Client work keeps the full checks.
- Nothing is sent, posted, or spent outside an approved cap without you. A hands-off job that can't reach the Critic's bar stops on HOLD (`packets/` has the note) and waits for you.
- Changes to Studio-only files: the Studio Director proposes, you say "confirmed," it backs up, applies, and runs the check. Shared files are changed in the Business folder only.

## Maintenance
| To change… | Edit | Then |
|---|---|---|
| A bot's job or limits | `bots/` | Re-paste it into that bot in MausBot; `py ops\graphify_refresh.py` |
| How a Studio task is done | `.claude/skills/<skill>/SKILL.md` (Studio-only skills) | `py ops\check_setup.py`; graph refresh |
| Your taste | `taste/taste-profile.md` (15, after "confirmed") | Graph refresh |
| Shared rules, brief, decisions, shared skills | The Business Team folder | The relay copies them here |
| What the map covers | `.graphifyignore` | Graph refresh |
| Token budgets | `py ops\token_report.py` (also runs weekly) | Trim any file it flags |
