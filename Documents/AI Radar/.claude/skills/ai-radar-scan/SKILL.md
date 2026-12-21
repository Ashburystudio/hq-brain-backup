---
name: ai-radar-scan
description: Autonomous Weekly Deep Digest and 2x/Week Breaking & Safe GitHub Pulse across Big Tech labs, GitHub AI repos, and AI communities on X, Reddit, YouTube, and Instagram.
---

# AI Radar Scan

Read `AGENTS.md`, `stack/my-stack.md`, `stack/workflow-gaps.md`, and `library/watch-sources.md` before scanning.

## Scan Priority Order (Always Follow This Order)
1. **X (Twitter) — Priority #1 (Required in BOTH Weekly & Pulse):** Run targeted WebSearch queries (`site:x.com` keyword queries and `site:x.com/<handle>` checks for `Priority X Handles` in `library/watch-sources.md`) **first** to catch breaking lab/researcher announcements, top builder workflows, and surging GitHub repos before/alongside official page checks. Follow linked primary blogs, changelogs, and GitHub repos to verify claims (and run `py ops/gh_safety_check.py` on any X-spotted repo before recommending). Never skip X; if an individual post is login-walled, use search snippets plus linked primary sources or note `login-walled`.
2. **Big Tech & Frontier Lab Primary Sources (Tier 1)**
3. **GitHub AI Tool Discovery + Mandatory Safety Audit (`ops/gh_radar.py` + `ops/gh_safety_check.py`)**
4. **Secondary Communities in order: Reddit → YouTube → Instagram** (required in Weekly Digest; optional/delta-only in Pulse).

## Source Quality Rules
- **Tier 1:** official lab blogs, changelogs, API docs, pricing pages, release notes, GitHub releases.
- **Tier 2:** practitioner engineering/builder demos with visible real-world results.
- **Tier 3:** X, Reddit, YouTube, Instagram chatter. High-signal X leads should still be surfaced when relevant: verify via linked Tier 1/2/GitHub sources before issuing an `ADOPT` or `REPLACE` verdict, or clearly tag unverified items `X-reported / unverified` (or `community-reported / unverified`).
- Every item carries a **source URL** and **retrieval date (`YYYY-MM-DD`)**. If a page hits a login wall or block, write `not readable` and move on.

---

## Mode A — Weekly Deep Digest (`digests/YYYY-Www-digest.md`)
Use `templates/weekly-digest-template.md`. Cover all pillars in scan priority order:

1. **X AI & Tech Radar (Priority #1 — Scanned First)**
   - Run the `site:x.com` WebSearch queries in `library/watch-sources.md` first across lab/researcher announcements, real practitioner workflows (Antigravity/Claude Code tricks, MCP stacks, local models, n8n/agent patterns, AI video/audio pipelines), newly launched GitHub repos, and indie AI monetization signals.
   - Follow linked official docs/repos to verify; filter out engagement bait and "100 AI tools you MUST try" fluff.
2. **Big Tech & Upcoming Releases**
   - Scan major labs & platforms in `library/watch-sources.md` (Google/Antigravity/DeepMind, OpenAI, Anthropic, xAI, Meta, Microsoft/GitHub, Apple, Cursor/Windsurf/Replit, Hugging Face, DeepSeek/Qwen/Kimi/Mistral, n8n/Zapier, Higgsfield/ElevenLabs).
   - Flag **what actually shipped or got a concrete roadmap date** + anything that deprecates, reprices, or improves tools in `stack/my-stack.md`.
3. **GitHub AI Tool Discovery + Mandatory Safety Audit**
   - Run `py ops/gh_radar.py "<query>" --days 14 --min-stars 100 --limit 15` across 2–4 priority queries from `library/watch-sources.md` (or check trending AI repos via web search if rate-limited), and include promising repos spotted on X.
   - Pick the **top 3–5 most useful candidates** that address `stack/workflow-gaps.md` or unlock major efficiency.
   - Run `github-safety-audit` (`py ops/gh_safety_check.py <owner/repo>`) on **every** candidate before mentioning it as usable. Drop or flag as `DO NOT USE` anything graded `D` or `F`.
4. **Secondary Community Workflows (Reddit → YouTube → Instagram)**
   - Surface real practitioner workflows in priority order (Reddit first, then YouTube, then Instagram) that save time, raise output quality, or replace paid SaaS.
   - Filter out pure engagement bait and mark login-walled IG pages `not readable`.
5. **Stack Fit Verdicts (`stack-fit-evaluator`)**
   - Run every significant find through `stack-fit-evaluator` against `stack/my-stack.md`: `ADOPT` · `REPLACE <tool>` · `TEST` · `WATCH` · `SKIP (Keep Current Workflow)`.
   - Log entries in `library/ledger.md` (`AR-###`).
6. **Business & Monetization Opportunities (`business-opportunity-radar`)**
   - Highlight **2–3 concrete AI business or money-making opportunities** across any field (plus notes if applicable to Robert's active niches), and log top plays in `library/business-opportunities.md`.

---

## Mode B — 2x/Week Breaking Releases & Safe GitHub Pulse (`digests/YYYY-MM-DD-pulse.md`)
Use `templates/pulse-brief-template.md`. Keep it **1 page, delta-only, zero fluff**:
1. **X AI & Tech Signals (Scanned First — Mandatory):** Run 3–5 targeted `site:x.com` WebSearch queries from `library/watch-sources.md` covering the last 3–4 days across lab/researcher drops, top AI builder/workflow moves, and new GitHub launches. Cross-check claims against linked Tier 1 docs or GitHub (`py ops/gh_safety_check.py` on any repo). Never skip X; if genuinely quiet, state the queries checked.
2. **Breaking Tech / Platform Moves (Last 3–4 Days):** Only genuinely significant launches, big upcoming release announcements, or changes/outages/pricing shifts affecting `stack/my-stack.md` (if nothing major dropped, say *"No major Big Tech shifts since last pulse"*).
3. **Spiking Safe GitHub AI Repos (2–3 max):** Run `py ops/gh_radar.py` with `--days 7` (plus any X-spotted repo candidates), pick 2–3 standout utility repos, run `py ops/gh_safety_check.py` on each, and give a 1-line stack verdict (`TEST` / `WATCH` / `SKIP`).
4. **Other Community Delta (Reddit / YouTube / Instagram — Optional):** Only if a verified practitioner workflow on Reddit, YouTube, or IG shows an immediate practical edge.

Append one concise line to `log.md` after every Weekly Digest or Pulse.
