# Business OS & Marketing Agent Fleet Guardrails

- **Tags:** `#business-os` `#agents` `#media-buying` `#qa` `#meta-ads` `#guardrails`
- **Source:** Davie Fogarty (`https://www.youtube.com/watch?v=Rv_vXzuUV70`), Airdev (`https://www.youtube.com/watch?v=Bw7SM_C6OQw`) (`2026-12-18`)
- **Ventures:** `All`, `Business Team`, `Ashbury Studios`

## Core Insight
Coding agents shift founder leverage upstream into system architecture—combining deterministic rules, narrow single-job AI sub-instances, explicit playbooks, and a central CEO-agent orchestrator can run a `\$30K/mo` marketing stack for `~\$1.2K/mo` while keeping human taste and approvals at the bottleneck.

## Actionable Workflow / Rule
- **3-Tier Business OS Split (Airdev):** Build around SOPs (`Store -> Transform -> Expose`) using (1) **Deterministic Code** for predictable rules/assembly (zero tokens, zero hallucination), (2) **Constrained AI** strictly for extraction/transformation/generation, and (3) **Human Judgment** at open-ended approvals and anomaly bottlenecks.
- **4-Role Marketing Fleet + CEO Glue Layer (Fogarty):**
  - *Creative Strategist:* Audit raw client Google Drive footage against live Meta ads to uncover unused winning clips (strong zero-shoot B2B pitch angle).
  - *Editor:* Spin up **fresh per-video instances** from briefs to kill context bloat, split into narrow skills (`UGC`, `horizontal`, `organic`) with tight QA loops.
  - *Media Buyer:* Output daily `Campaign / Ad Set / Ad` **Raise / Hold / Cut** tables for human approval (explicitly catching geo/country leaks & exclusion bugs).
  - *Web Dev:* Anchor landing pages to customer wins and run **automated QA across 10 viewports + button-click checks** before sending paid traffic.
  - *CEO Agent:* Centralize routing, top-model summaries, and approvals (matches HQ Single-Cockpit).
- **Hard Guardrails:** **Never wire Meta's official MCP directly to live ad-account mutations** (stability & ban risk — use an intermediate API connector + human approval table). Encode explicit playbooks on budget scaling/exclusions so agents never fall back to generic Reddit folklore; protect human taste as the final moat.

## Connected Concepts
- `concepts/agentic-harness-and-skills-architecture.md` — Aligns narrow per-asset sub-instances and explicit playbooks with HQ's `AGENTS.md` harness.
- `concepts/seasonal-gift-movie-meta-ads-playbook.md` — Hardens `G-001c` Meta ad-spend safety, 10-viewport QA, and deterministic order fulfillment.
- `concepts/zero-shoot-ad-refresh-and-ip-safety.md` — Adds Drive-vs-Live-Ads unused-winner audits as an IP-safe DTC angle.
- `concepts/boring-high-roi-and-software-funnels.md` — Applies the 3-tier SOP-to-OS blueprint to future `G-004` systems.
