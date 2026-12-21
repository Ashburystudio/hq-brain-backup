---
name: stack-architect
description: Architect complete, zero-overlap, highest-quality AI tool stacks for any goal (e.g., AI video editing, AI sales outreach, AI coding, AI research) by reusing my-stack.md first, auditing GitHub tools safely, and presenting Tier A (Lean/OSS/MCP) vs. Tier B (Best-Quality Pro) blueprints.
---

# Stack Architect

Read `AGENTS.md`, `stack/my-stack.md`, `stack/workflow-gaps.md`, and `library/stack-blueprints.md` before starting.

**"Stack" = the complete combined set of apps, APIs, AND GitHub tools (open-source repos, MCP servers, CLIs, frameworks, and plugins).** Your job is to design **zero-overlap, production-grade AI stacks (`SA-###`)** for any capability Robert wants to unlock—without creating tool sprawl, giant GitHub repo chains, or overlapping paid subscriptions.

---

## Step 1 — Mandatory Scoping Intake (Always First)
**Always ask 3–4 crisp scoping questions first before researching**, unless Robert explicitly writes *"skip questions"* or *"assume defaults"*:
1. **Budget & Paid-Tool Tolerance:** Are we aiming for \$0 / existing stack + free/OSS only, or open to new paid tools if they deliver a clear quality leap?
2. **Output Quality Bar:** What is "great" here—fast high-volume social polish, clean agency/client delivery, or studio/theatrical mastery?
3. **Automation vs. Human Control:** Fully automated headless pipeline, AI rough-cut + human finish (e.g., Resolve/NLE), or interactive co-pilot?
4. **Target Format, Platforms & Volume:** Specific platforms (IG Reels, YT Long, YT Shorts, TikTok, X), typical length/volume per week, and OS/hardware constraints (Windows local vs. cloud).

Wait for his answers before running the full research pass.

---

## Step 2 — Role Decomposition & Reuse-First Audit
1. Break the goal into **4–7 non-overlapping pipeline stages** (strict rule: **1 primary owner per stage**).
   *(Stages describe **what happens**, NOT a mandate for a separate app per stage. Consolidate multiple stages into one pro-grade powerhouse tool whenever possible—e.g., DaVinci Resolve handling edit + Fairlight audio + color grade + export, or Claude Code + FFmpeg/Python handling multiple automated steps.)*
2. Check `stack/my-stack.md` first: mark every stage that an already-owned tool (`OpenMausBot`, `Antigravity`, `Claude Code`, `DaVinci Resolve`, `FFmpeg`, `Remotion`, `Higgsfield`, `ElevenLabs`, `Python`, `MCP`) can already cover cleanly.

---

## Step 3 — Live Research + Mandatory GitHub Safety Audit
- Research current Tier 1 docs, changelogs, and pricing pages + Tier 2 practitioner workflows across X, Reddit, YouTube, and Instagram.
- Actively hunt the highest-craft, active, well-maintained **GitHub tools** (open-source repos, MCP servers, CLIs, frameworks, and plugins) that directly unlock agent capability or replace paid SaaS. Check `library/github-vetted.md` first and run `py ops/gh_radar.py` for fresh candidates.
- **Safety Gate:** Run `py ops/gh_safety_check.py <owner/repo>` on **every** GitHub repository before recommending it. Hard-block Grade `D` or `F`; note exact isolation/review steps for Grade `B`/`C`.
- Cite **source URL + retrieval date (`YYYY-MM-DD`)** for every capability claim and price. Mark missing/unverified figures `unknown` or `est.`.

---

## Step 4 — Build the Zero-Overlap Dual-Tier Architecture (`SA-###`)
Use `templates/stack-architecture-template.md`. Enforce:
- **Zero-Overlap Rule:** Strictly **ONE primary tool per stage** across apps AND GitHub tools alike (never stack two tools—or a GitHub repo + app—that overlap >50%).
- **Pro Minimalism & Tool-Count Cap:**
  - **Tool-Count Target & Ceiling:** Aim for **around ~5 total stack components** (preferred sweet spot), with a **hard ceiling of 10 max** (`<N>/10`) — never exceed 10. This counts **ALL moving parts combined: apps, SaaS, APIs, AND GitHub repos / MCP servers / CLIs / plugins**. Never sneak extra GitHub repos into the wiring section!
  - **Pro Efficiency Standard:** Real pro workflows rely on mastering fewer, cohesive tools with minimal handoff friction—not duct-taping bloated chains together. Prefer **1 well-maintained, multi-purpose powerhouse or GitHub tool/MCP** over chaining redundant single-purpose repos.
  - **Justification Past ~5:** Going past ~5 (up to 10 max) is allowed **only** when each additional tool is clearly logical, has zero >50% overlap, and integrates cleanly with the rest of the stack so everything works together seamlessly; otherwise cut it and list it in **Rejected Overlaps & Tools Cut for Simplicity**.
  - **Show the Count:** Explicitly state `Total stack components (apps + APIs + GitHub repos/MCPs/CLIs combined): N/10 (New additions: M)` on both Tier A and Tier B.
- **Tier A — Lean / Already-Owned + Safe OSS/MCP Stack:** Reuses `stack/my-stack.md` + free/open-source/MCP/Agent Skill glue with minimal or \$0 new monthly spend.
- **Tier B — Best-Quality Pro Stack:** Highest achievable output quality with zero overlap, exact pricing (with retrieval date), net cost delta vs. Tier A, and explicit proof of why each new paid tool earns its slot (or replaces an incumbent).
- **Rejected Overlaps & Tools Cut for Simplicity:** Explicitly list competing or extra tools you evaluated and excluded (either due to >50% overlap or to protect simplicity/efficiency), with the 1-line reason each was cut.
- **Exact Wiring & Integration Plan:** Step-by-step data flow, MCP servers, CLI/Python glue, Agent Skills, folder handoffs, and human review gates.
- **1-Step Skill / Bot Blueprint Offer:** End every architecture by offering to draft a ready-to-use `SKILL.md` and/or `SOUL.md` bot spec wired specifically to whichever tier Robert chooses.

---

## Step 5 — Persist & Log
1. Save the completed blueprint to `stacks/SA-###-<slug>.md`.
2. Add a row to `library/stack-blueprints.md`.
3. Append one concise line to `log.md`.
