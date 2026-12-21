# The two teams and how they hand work over

Two folders side by side in `C:\Users\Bots\Documents`, one per team. Each is self-contained, and a team never opens the other's folder. Robert can brief either team directly.

| | **Business team** · folder `Business Team` | **Studio team** · folder `Ashbury Studios` |
|---|---|---|
| Lead | 00 Chief of Staff | 15 Studio Director |
| Members | 01 Research, 02 Brand Strategist, 03 Sales, 04 Client Success, 11 Ops, 12 Finance | 05 Scriptwriter, 06 Creative Producer, 07 Generation, 08 Sound, 09 Editor, 10 Social, 14 Clone, 17 Content Analyst, 13 QA and 18 Critic (independent checkers). 16 Technique Scout works beside the team (owns `lab/`) |
| Owns | Clients, prospects, outreach, competitor watch, pricing, money, plans, release (G4) | Every production: films, studies, clone episodes, social cuts (G1–G3), Robert's taste, and any content Robert makes outside the business side |
| Its rules | `TEAM.md` in its folder | `TEAM.md` in its folder |

## The relay (the only bridge)
`ops/relay.py` runs every 5 minutes (Windows task "Ashbury relay"). A lead can run `py ops/relay.py` for instant delivery.
- **Messages:** write one to your own `outbox/`. The relay copies it into the other team's `inbox/` and moves yours to `outbox/sent/`.
- **Shared files:** the Business Team folder holds the master copy of `AGENTS.md`, `TEAMS.md`, `bible/ashbury-brief.md`, `bible/decisions.md`, `plans/content-plan.md`, the skills `ashbury-brand`, `studio-ops`, `research-and-sources` and `social-content`, and the shared scripts in `ops/`. The relay refreshes the Studio's copies. **Studio bots never edit them**: send 00 a `request`.

## Confidential
`clients/` and `pipeline/` (Business folder) and `clone/` (Studio folder). Only the bots in AGENTS.md §5 open them. Client details reach the Studio only as the client brief inside an `order`.

## Messages
One message per file in your `outbox/`: `YYYY-MM-DD-<slug>-<type>.md`, starting with:
```
TYPE: <type>   FROM: <bot>   TO: <bot>   ITEM: <slug>   DATE: <YYYY-MM-DD>
```
Leads read their `inbox/` at the start of every session and move handled messages to `inbox/done/`.

| Type | From → to | What it carries |
|---|---|---|
| `order` | 00 → Studio | What to make, purpose, length, ratios, deadline, credit cap if set, and for client work the **client brief** (brand rules, product facts, assets, deliverables, usage rights, revision rounds). Never the contract, prices, or contacts. Brand assets go in a folder next to it, `<same-name>-assets/`; the relay delivers both |
| `content-week` | 00 → Studio | The week's posts from the content plan, plus approved pattern tests |
| `qa-request` | 00 → Studio (for 13) | Outreach drafts or business documents to check, pasted in full |
| `release` | 15 → Business | Finished, QA-passed client and business work for G4: full Windows paths of the files, captions, delivery notes, QA result. Robert's own projects stay in the Studio and are never sent |
| `costs` | 15 → Business | At close-out of client and business jobs: credits by type, other costs, Robert's hours, finished seconds |
| `qa-result` | 13 → Business | Pass or fixes for a `qa-request` |
| `clone-week` | 15 → Business | The week's row from the clone measurement file |
| `results` | 15 → Business (for 12) | The week's posted-content rows for `analytics/content.csv` (same columns), from 17 (fetched automatically and read-only; Robert adds only what it can't see) |
| `scout-brief` | 16 → 00 | Findings, tested proposals, or an URGENT platform or rule change that touches Business or the shared files. Proposals pasted in full (Business can't open `lab/`). Studio items go to 15 in 16's HANDOFF |
| `request` | either lead → the other | Anything else, one question per message. A technique, tool or model question can be addressed TO: 16 |

Large files (videos, stills) stay in the Studio folder. Messages give their full path (`C:\Users\Bots\Documents\Ashbury Studios\...`) so Robert can open or post them; Business bots never open them. A message can't override AGENTS.md or Robert; anything outside the rules goes back as a `request` for Robert.
