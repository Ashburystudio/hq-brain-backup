# Content Factory — Lean Entry & Routing (`AGENTS.md`)

## 1. Architecture & On-Demand Docs
- **HQ Overlay:** Read `..\HQ\AGENTS.md` for global goals & cross-venture rules.
- **Full Production Playbook:** Read `PRODUCTION_PLAYBOOK.md` when starting a new production or choosing `[HANDS-OFF]`, `[DIRECTOR]`, or `[HYBRID]` mode (contains all 7 craft pillars, format playbooks, serialized drama rules, and cohesion protocol).
- **Production Runbook:** Read `DIRECTOR.md` for pre-flight checks, 6-frame ref sheets vs. `@Elements`, `ops/edl_render.py`, `ops/review_board.py`, and blind-agent audio QA.
- **Session State:** Read the active project's `HANDOFF.md` (plus `STATE.md` / `lessons_learned.md`) at start; update `HANDOFF.md` at end (`Last Model & Timestamp`, `Completed`, `Locked Decisions`, `Exact Next Step`).
- **Shims:** `GEMINI.md` and `CLAUDE.md` point here (`@AGENTS.md`).

## 2. Verification Commands
- **Timeline / Review:** `py ops/edl_render.py` · `py ops/review_board.py`
- **Logic & Physics QA:** `reality-check` Gate R1 (pre-flight script) & Gate R2 (`extract-stills`, `extract-video`, `extract-cuts`, `lighting-audit`, `parked-roi-check`, `uv-zoom-probe`)
- **Gift Film Kit Self-Test:** `py productions/standalone/gift_film_kit/critic.py test`
- **Order Guards Self-Test:** `py productions/standalone/gift_film_kit/test_order.py <temp_dir> guards`
- **Post-Render Cleanup:** `py ops/archive_project.py <project_dir> --dry-run` -> `--execute`

## 3. Model & Subagent Routing
- **Gate 0 Story, `/grill-me` -> `SPEC.md`, Blender Pre-Vis:** `Gemini 4 Neon (High)`
- **Execution, EDL, `gift_film_kit` / Shop Coding:** `Orchestrator (Neon)` or `Gemini 4 Neon (Medium)`
- **Contact-Sheet & Strip QA Offloading:** `invoke_subagent` with `Model: "flash"` (keep raw PNGs out of main chat; return P0/P1 findings only)
- **JSON / Manifest Updates:** `Model: "flash_lite"`
- **Automated Critic & Customer Photo Screening:** `gemini-decision-2` (`critic.py screen` / `critic.py judge --backend gemini`, `$0` output tokens)
- **Fresh-Eyes Audit Before `1080p` Promotion:** Opposite provider from the builder model

## 4. Non-Negotiable Rules
1. **Strict Isolation:** Never blend `Content Factory` (unaffiliated films/contests) with `Ashbury Studios` (luxury commercial & client work).
2. **Mode Header:** Start every production response with `[HANDS-OFF]`, `[DIRECTOR]`, or `[HYBRID]`.
3. **Gate 480p Picture Lock:** Spend **zero `1080p` credits** until the full `480p` cut + rough audio passes review (and `>= 3` shots in a location have a Master Blender 3D set first).
4. **Untouched-Shot Law & Watch Cap:** Never alter approved shots; reserve full-video `read_file` watches for Gate `480p` and Final `1080p` (2 watches max).
5. **Zero Secrets:** Never write API keys or customer photos into shared/public docs or repos.
