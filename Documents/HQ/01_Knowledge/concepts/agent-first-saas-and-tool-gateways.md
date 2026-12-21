# Agent-First SaaS & Tool Gateways (MCP / Pay-Per-Call)

- **Tags:** `#agent-first` `#saas` `#mcp` `#treg` `#pay-per-call` `#g-004`
- **Source:** Olly Rosewell (`https://www.youtube.com/watch?v=C-9wo0OPYsY`) (`2026-12-17`)
- **Ventures:** `AI Radar`, `Business Team` (Parked `G-004` Agent Revenue Lab)

## Core Insight
Instead of building human dashboards, wrapping multi-provider tool gateways (like Treg) into single-job MCP/REST/CLI utilities priced per call lets AI agents discover, invoke, and pay autonomously at ~80%+ gross margins.

## Actionable Workflow / Rule
- **The 7 Rules of Agent-First SaaS:**
  1. **Findable:** Publish `llms.txt`, `SKILL.md`, and tool catalog metadata.
  2. **Callable:** Expose MCP (`/api/mcp`), CLI, and clean REST endpoints.
  3. **Easy Auth:** Single API token or 1-step OAuth—never multi-key configs.
  4. **Pay Per Call:** Prepaid credit balance (agents run in bursts, not monthly seats).
  5. **Show Cost:** Return exact spend in headers/body plus a balance endpoint.
  6. **Errors That Teach:** Stable error codes + plain-English next step (e.g., top-up URL).
  7. **Safe to Retry:** Idempotency keys, 24h caching, rate limits, and daily spend caps.
- **Gateway Wrapper & Guardrails:** Route calls through one server guard (`lib/treg.ts` pattern) enforcing `X-Treg-Meta` per-customer attribution, `X-Treg-Route-Max-Cost`, 24h cache, 1x 5xx retry, cheap/fast synthesis models, and a live margin dashboard.
- **Blank-Agent Ship Test:** Before launch, give a fresh agent *only* the MCP URL and `llms.txt` and verify it can quote, purchase, and read output solo.

## Connected Concepts
- `concepts/agentic-harness-and-skills-architecture.md` — Designing clean `SKILL.md` / `llms.txt` surfaces agents consume reliably.
- `concepts/boring-high-roi-and-software-funnels.md` — Pairing agent-callable APIs with unsexy high-ROI B2B enrichment/audit pain.
- `concepts/speed-and-focus-operating-system.md` — Parked under `G-004` until after the Feb 14 sprint.
