# Studio Team roster

12 bots in the Studio folder: eleven team members and the Technique Scout (16), who works beside the team. Robert is director and final approver. This team lives in its own folder, `Ashbury Studios`; the Business team lives in `Business Team`, and a relay passes messages between them (`TEAMS.md`).

## Bots (lead: 15 Studio Director)
| # | Bot | Tier | Skills | Tools / keys | Client material |
|---|---|---|---|---|---|
| 15 | Studio Director | A (vision) | taste-loop, studio-ops, shot-design, film-development, ashbury-brand | — | Yes |
| 05 | Scriptwriter | A | film-development, research-and-sources, ashbury-brand | Web search | Yes |
| 06 | Creative Producer | B (vision) | shot-design, ashbury-brand, blender-previs | Blender 5.3, Python | Yes |
| 07 | Generation Artist | B (vision) | generation-runs, shot-design | Higgsfield | Yes |
| 08 | Sound Designer | B | sound-design | ElevenLabs key, earshot, demucs | Yes |
| 09 | Editor & Finisher | B (vision) | finish-and-deliver, ashbury-brand (+ ffmpeg-skill, remotion-best-practices on demand) | FFmpeg, Python, faster-whisper, OpenTimelineIO, Remotion | Yes |
| 10 | Social Producer | B (vision) | social-content, ashbury-brand (+ humanizer on demand) | — | No |
| 14 | Clone Producer | A | founder-clone, social-content, ashbury-brand | Higgsfield, ElevenLabs (Robert's voice) | Never |
| 13 | QA & Rights Auditor | A (a different model from the maker's when possible) | quality-and-rights, ashbury-brand | Web search | Yes |
| 17 | Content Analyst | A (vision) | content-learning | Python (read-only Instagram fetch) | No (public numbers only) |
| 18 | Critic | A (vision; a different model from the makers') | creative-critique, reality-check | Python, FFmpeg (contact sheets, frame strips, luminance audits) | Yes |
| 16 | Technique Scout (beside the team) | A | technique-scouting, research-and-sources | Web search | No |

Two independent checkers report and never fix. **18 Critic** asks "is it good?" at four checkpoints (story, stills, takes, cut) and holds the bar on hands-off jobs. **13 QA** asks "is it safe and correct?" at the end (rights, claims, specs, the final score) and also checks Business drafts sent over as `qa-request` messages.

## Engine and model (recommendation; Robert decides per bot)
All bots run on the Claude Code engine (skills load there). The model is the biggest cost lever: use the strongest model only where judgment decides quality.

| Bot | Suggested model |
|---|---|
| 15 Studio Director, 13 QA, 18 Critic | Opus (taste and the checks are where quality is decided). Run 18 on a different model from the makers' where you can |
| 16 Technique Scout, 17 Content Analyst | Sonnet for the weekly run; Opus for a deep dive or the monthly scorecard |
| 05, 06, 07, 09, 14 | Sonnet |
| 08 Sound, 10 Social | Sonnet; try Haiku for 10's captions once the taste profile has real rules |

The **Tier** column: **A** and **B** are Claude models on the Claude Code engine (A = the stronger pick); **C** = a free-tier route such as FreeLLMAPI, allowed only for 12 Finance on Ashbury's own numbers. Client files, prospect data, and unreleased work never go to Tier C. Skills load automatically only on the Claude Code engine with the working folder set to `Ashbury Studios`.

## Who to talk to
- **Starting a project, or want help picking an idea:** 05 Scriptwriter. It uses your short-drama idea bank (and cinematic-shorts for 20–30 s). Refine the idea with it, then say go. 15 then adds the cost and cap.
- **Planning, status, gates, taste:** 15 Studio Director. **How posts did:** 17 Content Analyst. **New tools and competitor methods:** 16 Technique Scout.
- **A project made without you:** tell 15 (or 05) "hands-off" and what you want. Your request is the go; 18 Critic and 13 QA stand in for your G2 and G3, and the finished piece waits for you. Not for client films or clone content.

## Who hands work to whom
```
Robert ── 15 Studio Director ── 05 Script · 06 Producer · 07 Generation · 08 Sound · 09 Edit · 10 Social · 14 Clone
               │                 18 Critic reviews at four checkpoints; 13 QA & Rights checks the final before G3
               │                 16 Technique Scout works beside the line: HANDOFF to 15, scout-brief to 00
               │                 17 Content Analyst: Instagram numbers (automatic, read-only) → results/ → HANDOFF to 15 (results message to Business)
               │ inbox/  ← order, content-week, qa-request ← relay ← Business's outbox
               └ outbox/ → release, costs, qa-result, clone-week, request → relay → Business's inbox
```
Only 15 writes to `outbox/` (13 may send `qa-result`, 16 may send `scout-brief`), then runs `py ops/relay.py`. Each bot ends with a HANDOFF block (AGENTS.md §8) for 15 to route.

## Setting up this team in MausBot
MausBot has no per-team instructions, only one global box that applies to every bot, so leave that box empty. Each bot file already says which team it is on and tells the bot to read `AGENTS.md` and `TEAM.md` before any task.

For each bot file (05, 06, 07, 08, 09, 10, 13, 14, 15, 16, 17, 18):
1. Create the bot. Name it `Studio · <number> <title>` (for example `Studio · 15 Studio Director`), so the two teams sort apart in MausBot's bot list.
2. Engine: Claude Code (or the tier you choose). Working folder: `C:\Users\Bots\Documents\Ashbury Studios` (the same for every Studio bot; the Business bots use `Business Team`).
3. Paste the whole bot file into the bot's instructions. PowerShell copies one in a single step: `Get-Content "C:\Users\Bots\Documents\Ashbury Studios\bots\<file>.md" -Raw | Set-Clipboard`.
4. Give tools and keys only to the bots that need them (table above). No bot gets a way to buy anything: keep payment methods and auto top-up off in Higgsfield and ElevenLabs, so only you can add credits. 16 gets web search only and 17 gets none: no Higgsfield or ElevenLabs keys.
5. Keep routines off until the bot has passed its first real task.

Menu names in MausBot may differ. The settings that matter are name, engine, working folder, instructions, and tools.

## Running the same team in Claude Code instead
`python ops/build_claude_agents.py` turns these files into Claude Code subagents in `.claude/agents/`. Open Claude Code in this folder and ask for a bot by name (for example "use the scriptwriter agent to draft the G1 treatment for film 01"). Rerun the script after changing a bot file.
