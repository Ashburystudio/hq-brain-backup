# Code-Rendered 3D Previs & Credit Benchmarks

- **Tags:** `#ai-film` `#blender-previs` `#3d-code` `#credits` `#serialized-ip`
- **Source:** Jad M.H (`https://www.youtube.com/watch?v=6DOYYY76xL4`) (`2026-12-18`)
- **Ventures:** `Content Factory`, `Ashbury Studios`, `Cinema Lab`, `AI Faceless Youtube`

## Core Insight
Writing 3D animations as code renders locally for `\$0` and keeps every camera move editable without re-rolling video models—making Blender cheapest in LLM tokens for full stylized shorts, and C++/Three.js fastest in local render time for zero-credit shot drafting before video generation.

## Actionable Workflow / Rule
- **Local Render Benchmarks (30s 3D scene):** Local render is `\$0`; LLM cost tracks lines of code written:
  - **Blender:** `~19m` AI prep / `~16m` render (`~\$13.20` API / `\$0` on sub) — built-in lighting/shadows/smoke → best for zero-credit stylized/faceless shorts.
  - **C++:** `~25m` prep / `~1m` render (`~\$15.63` API) → best for rapid `0`-credit shot & camera drafting before video models.
  - **Three.js:** `~24m` prep / `~1m` render (`~\$17.69` API) → heaviest code burden for AI; fast web preview.
- **Asset Reuse & Draft-First Credit Floor:** Generate key character/world images once → convert to reusable 3D assets/worlds for serialized multi-episode arcs (`NS-FILM`). Draft and lock all camera paths in code at `\$0` video credits, then generate locked shots at `480p` (`HappyWan`, `1 credit/sec` = 30 credits per 30s) and upscale only winning takes to `1080p`.
- **Skill Safety:** Stick with vetted `04_Skills_Master/blender-previs` rather than importing unvetted external `.zip` skills.

## Connected Concepts
- `concepts/ai-video-slop-triage-and-blocking.md` — Quantifies time and token trade-offs inside the Three.js / Blender blocking ladder.
- `concepts/ai-video-model-routing-and-credits.md` — Confirms `480p` HappyWan draft generation before `1080p` upscales.
- `concepts/ai-filmmaking-asset-first-pipeline.md` — Extends one-time asset creation into reusable 3D worlds for serialized IP.
- `concepts/director-loop-review-board-and-edl.md` — Pairs code-editable camera blocking with surgical EDL iteration.
