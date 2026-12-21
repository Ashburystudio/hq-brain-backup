# Proposal 2026-12-05: job radar, prospect sources, Obscura (Business Team only)

Status: **applied 2026-12-05** after Robert said "confirmed" (contests added at his request: cash-prize contests first, contest rows expire after their deadline).
No shared file changes: AGENTS.md, TEAM.md, TEAMS.md, the brief and the four shared skills are untouched, so nothing relays to the Studio.

## What changes
| File | Change |
|---|---|
| `workflows/job-radar.md` | **New.** Twice-weekly radar for legit AI studio and agency jobs, gigs and contests. Scam checks, scoring, 14-day expiry, patterns-only learning |
| `workflows/web-browsing.md` | **New.** How 01 uses Obscura: robots.txt, one page at a time, public search boxes only, hard stops, ad evidence for dossiers |
| `ops/radar_purge.py` | **New.** Removes radar rows older than 14 days. Self-test passes (`py ops/radar_purge.py --self-test`) |
| `ops/OBSCURA_SETUP.md` | **New.** Windows install, default build only, first-use approval, test |
| `.mcp.json` | **New.** Connects Obscura to this folder only (no stealth, no proxy, honest user-agent) |
| `market/portfolio-gaps.md` | **New.** Patterns only: what postings ask for that the reel can't show yet |
| `pipeline/pursuits.csv` | **New.** Gigs Robert chose to pursue (confidential, unmapped) |
| `bots/01-research-analyst.md` | +Obscura tool, +radar and ad evidence, +never get around blocks (~559 of 900 tokens) |
| `bots/README.md` | 01's tools column adds Obscura |
| `workflows/outreach-cycle.md` | Step 2 adds ad evidence; new "Where prospects come from" section |
| `.graphifyignore` | +`market/radar/` (the radar is never mapped) |
| `ops/graphify_weekly.cmd` | +runs `radar_purge.py` as the Sunday backstop |

Exact diffs: `diffs/`. New and changed files: `files/` (same paths; `graphifyignore` → `.graphifyignore`, `mcp.json` → `.mcp.json`).

## Decision to log after "confirmed" (00, `bible/decisions.md`)
D-020: 01 runs a twice-weekly job and gig radar; listings expire after 14 days and are never mapped; only patterns are kept. 01 may use the Obscura browser (this folder only, no stealth, no proxies, stops at any block).

## Apply steps (after "confirmed")
1. `py ops/backup.py`
2. Copy `files/` over the live paths (and the two dot-files).
3. `py ops/radar_purge.py` (creates `market/radar/radar.csv`)
4. `py ops/build_claude_agents.py` (bot file changed)
5. `py ops/graphify_refresh.py` and `py ops/token_report.py`
6. Log line in `log.md`; D-020 in `bible/decisions.md`
7. Robert: install Obscura (`ops/OBSCURA_SETUP.md`), add the 01 radar routine in MausBot (Wed + Sat)
