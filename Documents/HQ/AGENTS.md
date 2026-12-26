# HQ Command Center — Master Map & Cross-LLM Rules

You are operating inside Robert's **HQ Overlay Workspace** (`C:\Users\Bots\OneDrive\HQ`, junctioned at `C:\Users\Bots\Documents\HQ`).
This folder is the lightweight Meta-Layer, Cockpit, Knowledge Brain, and Skill Master above 8 sibling venture/lab folders in `C:\Users\Bots\Documents\`. Never move or reorganize those sibling folders.

---

## 1. Cross-LLM Entry & Compatibility
- **`AGENTS.md`** is read natively by **Google Antigravity, OpenAI Codex / ChatGPT Desktop, Cursor, Copilot, and OpenCode**.
- **`GEMINI.md`** and **`CLAUDE.md`** are 1-line `@AGENTS.md` shims. No `chatgpt.md` is needed.
- **Web/Mobile Apps (Claude, ChatGPT, Gemini without local disk access):** Attach `AGENTS.md` (or the venture's `CONTEXT.md`) plus the active project's `HANDOFF.md`.

---

## 2. Graph-First Retrieval (Saves Tokens)
`graphify-out/` maps this HQ folder locally. Use it before scanning directories:
1. Start by reading the first 60 lines of `graphify-out/GRAPH_REPORT.md` (never open `graph.json` or `graph.html`).
2. Search `graphify-out/index/*.md` (`Select-String -Pattern "<word>" graphify-out\index\*.md`) or read `graphify-out/INDEX.md` + the single matching shard.
3. Keep atomic concept cards in `01_Knowledge/concepts/` strictly **`<= 40` lines** so 6-month cross-note lookups stay cheap.
4. After editing HQ Markdown/scripts, run `py ops/graphify_refresh.py` before reporting done.

---

## 3. HQ Folder Map (Load `CONTEXT.md` Per Domain)
| Folder | Purpose | Key Files |
|---|---|---|
| `00_Cockpit/` | Goals, post-mortems, daily digest, proposals, visual UI | `CONTEXT.md`, `goals_active.md`, `goals_tracker.csv`, `inbox_proposals.md`, `dashboard.html` |
| `01_Knowledge/` | Long-term brain & 6-month idea connections | `CONTEXT.md`, `00_inbox/`, `knowledge_map.md`, `concepts/`, `lessons_learned.md` |
| `02_Registry/` | Live map of all 8 sibling folders, scouts & skills | `ventures_map.md`, `scouts_and_routines.md`, `skills_master_index.md` |
| `03_Handoffs/` | Cross-LLM session batons | `HANDOFF_TEMPLATE.md`, `active_batons.md` |
| `04_Skills_Master/` | Single canonical master for shared & global skills | `skills_manifest.json`, `<skill-name>/SKILL.md` |
| `99_Backups/` | Disaster-recovery brain zip + restore guide | `RESTORE_GUIDE.md`, `brain-backup-*.zip` |
| `ops/` | Deterministic Python tools (no AI tokens) | `hq_digest.py`, `sync_shared_skills.py`, `backup_brain.py`, `graphify_refresh.py` |

See `02_Registry/ventures_map.md` for paths and isolation rules of all 8 sibling folders (`Business Team`, `Ashbury Studios`, `Content Factory`, `AI Faceless Youtube`, `AI Radar`, `Cinema Lab`, `Viral Lab`, `Game Theory`).

---

## 4. Hard Rules (No Exceptions)
1. **Proposal-Only Autonomy:** Daily scans and Head Agent improvements write ONLY to `00_Cockpit/inbox_proposals.md`. Never edit production venture bots, skills, or schedules until Robert explicitly says `"Approve #..."` (or `"confirmed"`).
2. **Respect Security Firewalls:** From HQ, **NEVER** read or copy `Business Team/clients/`, `Business Team/pipeline/`, or `Ashbury Studios/clone/`. Keep `Content Factory` (unaffiliated films) strictly separate from `Ashbury Studios` (luxury commercial & client work).
3. **Keep Scout Lanes Separate:** `AI Radar` scans general AI tools, frontier models, MCPs & GitHub repos; `Cinema Lab` (`Cinema Architect`) focuses exclusively on AI filmmaking & content-creation craft; `Viral Lab` handles viral hooks/skeletons; `Game Theory` handles predictions & Brier calibration.
4. **Never Delete:** Move superseded or retired files to `_trash/YYYY-MM-DD-<name>`.
5. **Never Publish, Buy, or Contact:** Never post, send emails/DMs, spend money, or bypass logins/CAPTCHAs.
6. **Zero Secrets:** Never write API keys, OAuth tokens, `.env` values, or credentials into HQ files or backups.

---

## 5. Cross-LLM Baton Protocol (`HANDOFF.md`)
- **Start of Session:** Read the local `AGENTS.md`/`CONTEXT.md` and the project's `HANDOFF.md` before touching any files.
- **End of Session:** Update `HANDOFF.md` with four required fields:
  1. `Last Model & Timestamp`
  2. `Completed`
  3. `Locked Decisions`
  4. `Exact Next Step`

---

## 6. Single-Cockpit Dispatch (One Antigravity Project)
Robert works out of **one** Antigravity project (`HQ`). You do **not** need separate Antigravity projects for the other 8 folders:
- **OpenMausBot Teams & Scouts** (`Ashbury Studios`, `Business Team`, `AI Faceless Youtube`, `AI Radar`, `Cinema Lab`, `Viral Lab`, `Game Theory`): Read `00_Cockpit/daily_snapshot.md` first for current status, or dispatch/coordinate directly via the `openmausbot` MCP (`list_bots`, `send_bot_message`, `send_channel_message`).
- **`Content Factory` (No OpenMausBot Team):** When Robert works on an unaffiliated film (e.g., `RED`), load `C:\Users\Bots\Documents\Content Factory\AGENTS.md` and the active project's `HANDOFF.md` on demand—never blend its rules into `Ashbury Studios`.

---

## 7. Verification Commands & Model Routing
- **Verify HQ Health:** `py ops/hq_digest.py` · `py ops/graphify_refresh.py` · `py ops/sync_shared_skills.py --check` · `py .agents/hooks/verify_hooks.py`
- **Deterministic Hooks:** `.agents/hooks.json` enforces firewalls, zero-secrets, no-delete, and draft-only outreach gates automatically before tool calls.
- **Model Routing:**
  - Planning, architecture, story structure -> `Gemini 4 Neon (High)`
  - Routine coding, edits, daily execution -> `Orchestrator (Neon)` or `Gemini 4 Neon (Medium)`
  - Locked-SOP batch tasks -> `Gemini 4 Hydrogen`
  - UI/copy taste (`gift_film_shop`, landing pages) -> `Claude Opus 5.6` + `hallmark` + `visual-qa-ratchet`
  - Fresh-eyes audits -> opposite provider from the builder
  - Binary/rubric QA & lead triage -> `gemini-decision-2` (Decisions API, `$0` output tokens)

