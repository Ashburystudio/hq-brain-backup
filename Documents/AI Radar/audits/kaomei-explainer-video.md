# GitHub Safety & Stack Audit — `kaomei/explainer-video`
- **URL:** https://github.com/kaomei/explainer-video
- **Retrieved:** 2026-12-09 · **Method:** Read-only via `ops/gh_safety_check.py` (never cloned or executed)
- **Safety Grade:** `B`
- **Stack Verdict:** `WATCH`

## 1. Repo Snapshot
- **Stars / Forks / Open Issues:** 188 / 37 / 0
- **Created / Last Pushed:** 2026-12-06 / 2026-12-06
- **License:** MIT · **Primary Language:** HTML

## 2. Security & Hygiene Findings
- **Pattern scan (README + root manifests):** no high-risk flags, no warnings.
- **Provenance & Maturity:** under a week old; maintainer history not checked.
- **Scope / Agent Hygiene:** AGENTS.md, CLAUDE.md, plugin.json read: no injected instructions seen. Ships an MCP server (mcp/server.mjs) and a shell script, neither reviewed.
- **Maintenance:** pushed within the last week; issue contents not reviewed.

## 3. Stack Fit
Overlaps Remotion (programmatic video), so replacement-only; not shown to beat it.

## 4. Safe Next Step
Do not enable the MCP server without reading it. Revisit 2026-12-23.
