# Business team roster

7 bots in the Business team. Robert is CEO and final approver. This team lives in its own folder, `Business Team`; the Studio team lives in `Ashbury Studios`, and a relay passes messages between them (`TEAMS.md`).

## Bots (lead: 00 Chief of Staff)
| # | Bot | Tier | Skills | Tools / keys | Reads `clients/` |
|---|---|---|---|---|---|
| 00 | Chief of Staff | A | studio-ops, ashbury-brand | — | Yes |
| 01 | Research Analyst | B | research-and-sources, competitor-watch | Web search, YouTube API key, Obscura browser (`.mcp.json`) | No |
| 02 | Brand Strategist | B | ashbury-brand, social-content, competitor-watch | Web search | No |
| 03 | Sales Lead | A | sales-pipeline, ashbury-brand | Web search | Yes |
| 04 | Client Success | A | client-delivery, ashbury-brand | — | Yes |
| 11 | Ops Engineer | A | studio-automation | Python, FFmpeg | No |
| 12 | Finance & Analytics | C allowed | studio-metrics | Python; Higgsfield read-only | Never |

## Engine and model (recommendation; Robert decides per bot)
All bots run on the Claude Code engine (skills load there). The model is the biggest cost lever: use the strongest model only where judgment decides quality.

| Bot | Suggested model |
|---|---|
| 00 Chief of Staff, 03 Sales, 04 Client Success | Sonnet (Opus only if its judgment falls short) |
| 01 Research, 02 Brand Strategist, 11 Ops | Sonnet |
| 12 Finance | Haiku (its maths runs in scripts) |

The **Tier** column: **A** and **B** are Claude models on the Claude Code engine (A = the stronger pick); **C** = a free-tier route such as FreeLLMAPI, allowed only for 12 Finance on Ashbury's own numbers. Client files, prospect data, and unreleased work never go to Tier C. Skills load automatically only on the Claude Code engine with the working folder set to `Business Team`.

## Who hands work to whom
```
Robert ── 00 Chief of Staff ── 01 Research · 02 Strategy · 03 Sales · 04 Client Success · 11 Ops · 12 Finance
               │ outbox/ → order, content-week, qa-request → relay → Studio's inbox
               └ inbox/  ← release, costs, qa-result, clone-week ← relay ← Studio's outbox
```
Only 00 writes to `outbox/` (then `py ops/relay.py`). Each bot ends with a HANDOFF block (AGENTS.md §9) for 00 to route.

## Setting up this team in MausBot
MausBot has no per-team instructions, only one global box that applies to every bot, so leave that box empty. Each bot file already says which team it is on and tells the bot to read `AGENTS.md` and `TEAM.md` before any task.

For each bot file (00, 01, 02, 03, 04, 11, 12):
1. Create the bot. Name it `Business · <number> <title>` (for example `Business · 00 Chief of Staff`), so the two teams sort apart in MausBot's bot list.
2. Engine: Claude Code (or the tier you choose). Working folder: `C:\Users\Bots\Documents\Business Team` (the same for every Business bot; the Studio bots use `Ashbury Studios`).
3. Paste the whole bot file into the bot's instructions. PowerShell copies one in a single step: `Get-Content "C:\Users\Bots\Documents\Business Team\bots\<file>.md" -Raw | Set-Clipboard`.
4. Give tools and keys only to the bots that need them (table above).
5. Keep routines off until the bot has passed its first real task.

Menu names in MausBot may differ. The settings that matter are name, engine, working folder, instructions, and tools.

## Running the same team in Claude Code instead
`python ops/build_claude_agents.py` turns these files into Claude Code subagents in `.claude/agents/`. Open Claude Code in this folder and ask for a bot by name (for example "use the sales-lead agent to draft this week's outreach"). Rerun the script after changing a bot file.
