# Scouts & Scheduled Routines (`02_Registry/scouts_and_routines.md`)

Clean lane boundaries prevent duplicate scanning while preserving specialized depth.

---

## 1. Scout Lane Ownership
| Scout | Folder | Owns | Does NOT Own |
|---|---|---|---|
| **AI Radar** | `AI Radar` | General AI news, frontier labs, MCPs, GitHub repos (`gh_radar.py` + `gh_safety_check.py`), B2B AI plays | Deep AI filmmaking craft (`Cinema Lab`) or viral hook math (`Viral Lab`) |
| **Cinema Architect** | `Cinema Lab` | AI filmmaking & content-creation craft improvements, directing/lighting/audio workflows, multi-model chaining | General non-film AI SaaS/GitHub news (`AI Radar`) |
| **Viral Architect** | `Viral Lab` | Viral outlier hunting (`yt_outliers.py`), hook psychology, `[SLOT]` structural skeletons | Editing venture scripts directly |
| **Game Theory Forecaster** | `Game Theory` | Strategic conflict/business modeling, 2x2 Nash analysis, Brier-scored predictions | Venture creative production |
| **Ashbury Technique Scout (#16)** | `Ashbury Studios\lab\` | Ashbury-specific luxury commercial testing, paid contests, high-pay AI-film jobs/contracts (e.g., OpenAI, Genre.AI), brand-safe model profiles *(narrowed `P-002`)* | Broad general AI scans (reads `HQ/00_Cockpit/daily_snapshot.md` instead) |

---

## 2. Active OpenMausBot Routines (`~/.openmausbot/routines.json`)
| Routine | Enabled | Schedule | Current Target | Notes |
|---|---|---|---|---|
| `Weekly viral hunt` | Yes | 07:00 | `Viral Architect` | Active |
| `Monday scout: techniques, models, paid contests and AI-film jobs` | Yes | 07:00 | `Technique Scout` (Ashbury) | Narrowed to Ashbury commercial/contests/jobs (`P-002` applied `2026-12-17`) |
| `Weekly Top 10 GitHub Repos` | Yes | 07:30 | `AI Radar` | Moved from `MausBot` to `AI Radar` (`P-002` applied `2026-12-17`) |
| `Keep an eye on my day` | No | Every 15 min | `MausBot` | Disabled |

## 3. Active Windows Scheduled Tasks
| Task Name | State | Action |
|---|---|---|
| `Ashbury relay` | Ready (every 5 min) | `C:\Windows\pyw.exe "C:\Users\Bots\Documents\Business Team\ops\relay.py"` |
| `Ashbury Business weekly refresh` | Ready | `cmd.exe /c "C:\Users\Bots\Documents\Business Team\ops\graphify_weekly.cmd"` |
| `Ashbury weekly refresh` | Ready | `cmd.exe /c "C:\Users\Bots\Documents\Ashbury Studios\ops\graphify_weekly.cmd"` |
