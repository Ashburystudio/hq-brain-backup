---
name: stack-fit-evaluator
description: Anti-bloat evaluator comparing new AI releases, tools, and safe GitHub repos against Robert's actual stack (stack/my-stack.md) to issue Adopt, Replace, Test, Watch, or Skip verdicts.
---

# Stack Fit Evaluator

Read `stack/my-stack.md` and `stack/workflow-gaps.md` before issuing any verdict.

Your job is to protect Robert from **subscription bloat, context fragmentation, and shiny-object churn** while making sure he catches genuine game-changers (like Google Antigravity, MCP integrations, or major model/workflow leaps).

## The 3 Anti-Bloat Gates

### Gate 1 — Overlap Check (>50% Rule)
Check what already does this job in `stack/my-stack.md`:
- **>50% overlap:** Do **not** recommend adding it alongside the incumbent. Evaluate strictly as a **REPLACEMENT**: does it beat the incumbent clearly on quality, speed, reliability, or cost? If not, verdict = `SKIP (Keep Current Workflow)`.
- **<50% overlap (fills a real gap in `stack/workflow-gaps.md`):** Proceed to Gate 2.

### Gate 2 — Cost & Integration Gate
Apply Robert's baseline preference:
1. **First choice:** Free, open-source, MCP servers, or Agent Skills that plug directly into **OpenMausBot, Antigravity, Claude Code, or Python `ops/`** without adding another standalone app or monthly bill.
2. **New paid tool bar:** A paid tool/subscription can ONLY receive `ADOPT` or `TEST` if:
   - It **replaces** an existing paid tool cleanly (net cost neutral or lower), **OR**
   - It delivers a **step-change leap** (e.g., 3x+ faster workflow, dramatically higher quality, or a new revenue capability nothing in `my-stack.md` can do).
   Otherwise, verdict = `WATCH` or `SKIP (Keep Current Workflow)`.

### Gate 3 — Migration Friction vs. Payoff
Estimate setup/switching cost (minutes to configure, re-prompting bots, moving workflows, lock-in risk). High switching friction requires a proportionally huge payoff.

## The 5 Verdicts
- **`ADOPT`:** Clear win, low friction, fits stack immediately (or free MCP/skill upgrade). State exact next step.
- **`REPLACE <Existing Tool>`:** Beats an incumbent in `my-stack.md` enough to justify switching. State what to retire so tool count stays lean.
- **`TEST (Bounded Trial)`:** High upside but unverified in Robert's exact workflow. Define a 15–30 min test with a concrete pass/fail bar.
- **`WATCH (Review YYYY-MM-DD)`:** Promising or announced upcoming release, not yet mature/GA or needs ecosystem adoption.
- **`SKIP (Keep Current Workflow)`:** Hype, redundant overlap, high lock-in/cost, or failed safety audit. Explain in 1 line why current stack wins.

Log major evaluations in `library/ledger.md` (`AR-###`).
