# AI Automated Editing & Motion Graphics

- **Tags:** `#editing` `#davinci-resolve` `#motion-graphics` `#mcp` `#self-scoring`
- **Source:** Jad M.H. (`https://www.youtube.com/watch?v=oEu-pVEZcX4`), Jason Cooperson (`https://www.youtube.com/watch?v=fSJh8etPngU`), Claude Motion (`https://www.youtube.com/watch?v=5HYYXYYCrL4`), Astra + Resolve (`https://www.youtube.com/watch?v=kOoC3yhUyDQ`), Chris Goor (`https://www.youtube.com/watch?v=nXgUaPT1zhI`) (`2026-12-17`)
- **Ventures:** `Ashbury Studios`, `Content Factory`, `AI Faceless Youtube`, `Cinema Lab`

## Core Insight
Agentic post-production (`Claude Code` / `GPT-6.3 Astra` + `davinci-resolve-mcp` / Computer Use + `HyperFrames` + `FFmpeg`) completes ~80% of complex edits and motion graphics in 5–15 minutes, leaving final micro-pacing and Color page nodes to human taste.

## Actionable Workflow / Rule
- **Resolve MCP Safety & Guardrails:** Always back up Resolve projects before Computer Use. Supply a proven `.cube` LUT (never let AI invent grades) and cap motion-graphic prompts with explicit style, palette, FPS, and max runtime specs.
- **Self-Scoring Edit Loop (Jad M.H.):** (1) Filter raw footage for clean takes → (2) Frame-by-frame subject masking + object restoration → (3) Math-based BPM beat detection & cut/flash snapping → (4) Layered SFX (shutters on hard cuts, build-up flickers, bass pulls) → (5) Self-score edit against reference metrics and guardrails across multiple fix rounds before export.
- **Claude Motion (Code-Driven Graphics):** Build live-editable 2D/3D launch videos, SaaS UI animations, and hybrid explainers that auto-reflow on text swaps and export directly to After Effects layers or Blender scenes.
- **Solo Crew Framing (Chris Goor):** Shoot 4K, deliver HD for up to 200% clean crop across 5 shot sizes (Wide, Long, Mid, Mid-CU, CU); never cut between identical mid-shots, and keep vertical eye-line steady across cuts.

## Connected Concepts
- `concepts/ai-video-slop-triage-and-blocking.md` — Trimming and fixing clips on the Resolve timeline.
- `concepts/agentic-harness-and-skills-architecture.md` — Skillifying edit pipelines and objective eval loops.
- `concepts/youtube-growth-and-dopamine-ladders.md` — High-retention pacing and packaging in post.
