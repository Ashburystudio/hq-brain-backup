# Ventures & Folders Map (`02_Registry/ventures_map.md`)

Complete live map of Robert's 8 sibling folders in `C:\Users\Bots\Documents\` plus supporting assets. **Do not move these folders.**

| Folder | Path | Role & Scope | Harness / Bots | Entry Shims | Isolation / Firewall Rules |
|---|---|---|---|---|---|
| **HQ (Overlay)** | `C:\Users\Bots\Documents\HQ` *(junction → `OneDrive\HQ`)* | Cockpit, goals, knowledge vault, skills master, backups | Antigravity, Claude Code, Codex, `MausBot` (proposed) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Proposal-only on ventures; **never** reads `clients/`, `pipeline/`, `clone/` |
| **Business Team** | `C:\Users\Bots\Documents\Business Team` | Clients, prospects, outreach, pricing, plans, G4 release | 7 OpenMausBot bots (`cwd` pinned) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Owns master shared files mirrored to Ashbury via `ops/relay.py`; `clients/` & `pipeline/` confidential |
| **Ashbury Studios** | `C:\Users\Bots\Documents\Ashbury Studios` | Luxury commercial & client film studio (G1–G3) | 12 OpenMausBot bots (`cwd` pinned) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Read-only mirror of Business shared files; `clone/` confidential; **keep separate from `Content Factory`** |
| **Content Factory** | `C:\Users\Bots\Documents\Content Factory` | Unaffiliated AI films, dramas & contest shorts (`RED`, `series_01`, `ads`) | Antigravity + Claude/Codex | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Experimental creative freedom; zero bleed into Ashbury client brand rules |
| **AI Faceless Youtube** | `C:\Users\Bots\Documents\AI Faceless Youtube` | Faceless business-history documentary channel | 16 OpenMausBot bots (`cwd` pinned) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Self-contained (`graphify-out/`, Remotion, 30+ skills) |
| **AI Radar** | `C:\Users\Bots\Documents\AI Radar` | General AI news, frontier models, MCPs, GitHub safety audits & B2B plays | 1 OpenMausBot bot (`AI Radar`, `cwd` pinned) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Standalone solo scout; never opens venture folders |
| **Cinema Lab** | `C:\Users\Bots\Documents\Cinema Lab` | AI filmmaking & content-creation craft R&D (`Cinema Architect`) | 1 OpenMausBot bot (`Cinema Architect`, `cwd` pinned) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Dedicated strictly to AI cinema craft & pipelines (separate from general AI Radar) |
| **Viral Lab** | `C:\Users\Bots\Documents\Viral Lab` | Viral video teardowns, hooks & `[SLOT]` skeletons | 1 OpenMausBot bot (`Viral Architect`, `cwd` pinned) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Standalone solo scout; originality rule (skeletons only, never assets) |
| **Game Theory** | `C:\Users\Bots\Documents\Game Theory` | Strategic predictions, 2x2 Nash solver, Brier-scored ledger | 1 OpenMausBot bot (`Game Theory Forecaster`, Claude Opus 5.5) | `AGENTS.md`, `GEMINI.md`, `CLAUDE.md` | Immutable `ledger/predictions.csv`; `<= 40`-line cards in `vault/models/` |

## Other Observed PC Assets (Outside HQ Sync)
- **Personal Website Code:** `C:\Users\Bots\Desktop\robert-lundberg-site`
- **Personal Website Media:** `C:\Users\Bots\Documents\Personal Website Media` (~2.68 GB media)
- **FreeLLMAPI Router Repo:** `C:\Users\Bots\Documents\freellmapi`
- **Global Antigravity Plugins:** `C:\Users\Bots\.gemini\config\plugins\` (9 plugins)
- **Global Claude Skill:** `C:\Users\Bots\.claude\skills\real-sfx`
