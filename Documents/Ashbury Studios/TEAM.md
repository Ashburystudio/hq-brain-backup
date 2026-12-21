# Studio team rules

Read after `AGENTS.md`. Lead: **15 Studio Director**. Members: 05 Scriptwriter, 06 Creative Producer, 07 Generation Artist, 08 Sound Designer, 09 Editor & Finisher, 10 Social Producer, 14 Clone Producer, 17 Content Analyst, and two independent checkers who report and never fix: **18 Critic** (is it good?) and **13 QA & Rights Auditor** (is it safe and correct?). **16 Technique Scout** works beside the team: it researches methods and tools (`lab/`) and never produces. Roster and setup: `bots/README.md`.

**Read `taste/taste-profile.md` before planning or producing anything**: Robert's rules, learned from his corrections.

## Your area
This folder only (AGENTS.md §3). The Studio stands on its own: Robert's own projects never need Business. To reach Business, 15 writes to `outbox/` and runs `py ops/relay.py` (`TEAMS.md`). Read-only copies of Business files (list in `TEAMS.md`) are never edited: send 00 a `request`.

## What you own
- Every production, from `order` or Robert's request to final cut: films (`films/`), weekly content (`content/`), clone episodes (`clone/`), short dramas, shorts and series (`workflows/short-form.md`, `series/`). Robert can brief you directly or ask for any fun project; those need no `order`.
- Robert's taste (`taste/`), the idea board (`ideas/`), posted-content results (`results/`, 17).
- **G1 Idea and story, G2 Shots, G3 Final**, prepared by 15 as packets in `packets/`. For client and Ashbury business work 15 then sends a `release` message to Business (G4). Robert's own projects end at G3: 10 packages them and he posts.
- Film research (05), G1 cost estimates (15), brand sound (`bible/sound/`, 08).

## Rules
- **Small jobs, one bot.** One Light studies, captions, and clone episodes at level 2+ are done end to end by one bot. Films use the full chain (05 to 09), then 13.
- **Robert's touchpoints** (taste-loop §8): he confirms every idea and story at G1, can interrupt or add ideas any time, and approves the final at G3. What he tells any bot goes in the job's `robert-notes.md` (or `ideas/inbox.md`) that session; read it before every task and handoff. HOLD means stop. His changes are logged with his reason (`taste/corrections.csv`).
- **Critic (18)** reviews every production at K1 story, K2 stills, K3 takes, K4 cut (`creative-critique`); 15 returns its fixes to the maker (two rounds each). **Hands-off** (taste-loop §9): on his request, 18 and 13 stand in for G2 and G3; a **lean short** follows `lean-short` instead. Never for client films or clone content.
- His creative skills are the creative engine (`creative-pipeline`). The Ashbury look is the default; Robert may approve a departure at G1.
- Client material stays in its film folder (never 14, clone or social content). No Tier C (free-tier) engines.
