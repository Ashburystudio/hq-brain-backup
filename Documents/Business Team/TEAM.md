# Business team rules

Read after `AGENTS.md`. Lead: **00 Chief of Staff**. Members: 01 Research, 02 Brand Strategist, 03 Sales, 04 Client Success, 11 Ops, 12 Finance. Roster, engines, and MausBot setup: `bots/README.md`.

## Your area
This folder (`Business Team`) only. Don't open the Studio's folder (`Ashbury Studios`). To get something from the Studio, 00 writes a message to `outbox/` and runs `py ops/relay.py` (`TEAMS.md`). This folder is the **master copy of the shared files** (rules, brief, decision log, content plan, four shared skills, shared scripts): only 11 edits them, after Robert says "confirmed", and the relay copies them to the Studio.

## What you own
- Clients and their confidential folders (`clients/`), prospects and outreach (`pipeline/`), competitor watch and the price tracker (`market/`), numbers (`analytics/`).
- What gets made and when: production orders and the weekly `content-week` message to the Studio. The Studio decides *how*. Robert may also brief the Studio directly for content that isn't business work.
- **G4 Release**: the Studio's `release` message becomes one G4 packet in `packets/`; Robert sends or posts.
- Decisions (`bible/decisions.md`), plans, and the master content plan.

## Rules
- 00 reads `inbox/` at the start of every session and moves handled messages to `inbox/done/`.
- The Studio gets client material only as the **client brief** inside an `order` (04 writes it): brand rules, product facts, assets, deliverables, usage rights, revision rounds, deadlines. Never the contract, prices, or contacts.
- `results` messages (weekly content rows from the Studio): 00 passes them to 12 to append to `analytics/content.csv`.
- Questions on tools, models or how competitors make their work: `request` to the Studio, TO: 16 Technique Scout. 01's competitor watch (offers, prices, content patterns) stays with 01.
- Outreach and business documents that carry Ashbury's voice get a QA check: 00 sends a `qa-request` to the Studio (`outbox/`).
- Status: `status-board.md`. Log: `log.md`. Packets: `packets/`. Memos: `memos/`.
- 12 Finance may run on a Tier C engine only for Ashbury's own numbers; never with `clients/` or `pipeline/`.
