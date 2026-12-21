# AI Filmmaking Asset-First Pipeline

- **Tags:** `#ai-film` `#assets` `#consistency` `#workflow`
- **Source:** Higgsfield 6-Hr Workshop (`https://www.youtube.com/watch?v=38f14vHSCFo`), 30-Min Tutorial (`https://www.youtube.com/watch?v=9OCjtX42iVs`), Perfect Realism (`https://www.youtube.com/watch?v=1BzzdY-nK9A`), Seedance 2.5 Guide (`https://www.youtube.com/watch?v=wFbgrPmVXb0`), 60M Drama (`https://www.youtube.com/watch?v=cBxKZcalwkM`) (`2026-12-17`)
- **Ventures:** `Ashbury Studios`, `Content Factory`, `Cinema Lab`

## Core Insight
Reference-to-video using locked assets has replaced "animate a start frame." Roughly **70% of final video quality comes from input images**—especially locations—because video models carry lighting and texture flaws straight into motion.

## Actionable Workflow / Rule
1. **Batch-Cast Separately:** Generate 10–20 face close-ups on neutral gray in Soul 2 (natural imperfections, no thin stripes or blown highlights), then 10–20 separate outfits.
2. **Headless 3-Panel Sheets (4K):** Assemble in Seedream 5.5 on gray: 1 facial close-up + front/back full-body views with full-body heads cropped/erased so wide shots never pull low-res faces.
3. **Style Workflow Split:** Use **Reference-to-Video + 2-panel Video IDs** (speaking CU + silent turnaround with baked vocal ref) + versioned `@Elements` for photoreal dialogue films; use **Locked Sheet → Keyframe Stills → Short I2V** for narration-only stylized 3D cartoon films.
4. **2-Step Locations & Props:** Use Blender `master_set.py` for `>= 3` camera angles; use Seedream gray-clay 3/4 layouts + Soul 2 texture swatches only for single-angle commercial backdrops.
5. **One-Pass Edit Rule:** Never chain 4–5 edits on one image (causes AI mush)—revert to base and re-edit in one pass.
6. **8-Second Stress Test:** Run an 8s CU-to-walking test combining locked Character + Location Elements before full scenes.
7. **Blank-Base → Wrapped Geometry Lock:** For transforming vehicles or branded products, generate a plain white/neutral base sheet first, then wrap livery/branding/damage onto that exact geometry in one pass so silhouettes never morph.

## Connected Concepts
- `concepts/ai-video-model-routing-and-credits.md` — Two-speed credit strategy and model selection per stage.
- `concepts/ai-video-slop-triage-and-blocking.md` — Bottom-up slop audit and blocking escalations.
- `concepts/short-drama-monetization-and-formula.md` — Applying state elements across multi-episode arcs.
