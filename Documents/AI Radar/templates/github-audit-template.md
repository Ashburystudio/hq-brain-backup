# GitHub Safety & Stack Audit — `<owner/repo>`
- **URL:** <https://github.com/owner/repo>
- **Retrieved:** <YYYY-MM-DD> · **Method:** Read-only via `ops/gh_safety_check.py` (never cloned or executed)
- **Safety Grade:** `<A | B | C | D | F>`
- **Stack Verdict:** `<ADOPT | REPLACE <tool> | TEST | WATCH | SKIP>`

---

## 1. Repo Snapshot
- **Stars / Forks / Open Issues:** <n> / <n> / <n>
- **Created / Last Pushed:** <YYYY-MM-DD> / <YYYY-MM-DD>
- **License:** <SPDX or None>
- **Primary Language:** <lang>

## 2. Security & Hygiene Findings (6-Point Check)
- **Provenance & Maturity:** <owner history, age vs. stars>
- **License Clarity:** <details>
- **Install & Execution Hygiene:** <exact findings from `gh_safety_check.py`>
- **Credential & Filesystem Scope:** <env vars, paths touched>
- **Agent / MCP / Prompt Hygiene:** <if skill/MCP, any hidden instructions or overbroad tools>
- **Maintenance & Issue Health:** <recent activity / security issues>

## 3. Stack Fit vs. `stack/my-stack.md`
- **Overlap:** <what in `my-stack.md` does something similar?>
- **Net Value:** <why adopt/replace/test or skip>

## 4. Safe Next Step for Robert
<Exact bounded verification steps if Grade A–C, or explicit DO NOT INSTALL warning if Grade D–F.>
