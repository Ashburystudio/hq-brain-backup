# G0 Lock Test — Scorecard (Styles I, A, F, G)

**Date:** 2026-11-18  
**Brief:** `BRIEF-3-lock-test.md`  
**Contact sheet:** `lock-test/contact-sheet.png` (4 rows × 4 cols: sheet, shot-1, shot-3, cut-out)  
**Generation log:** `lock-test/generation-log.md` (28 credits used of 55 cap)  
**Previous scores:** `scorecard.md` (Part 1 & 2 totals: I=27, A=30, F=27, G=29)

---

## Lock-Test Scoring Table

| Style | Face-Rule Hold (Crowd) | Match to Reference | Cut-Out Quality | In Motion (Layered) | **Lock Score /20** | Prev. Total /35 | **Combined /55** |
|-------|:----------------------:|:------------------:|:---------------:|:-------------------:|:-----------------:|:--------------:|:---------------:|
| **I — Noir round-heads** | 4 (22/25 figures clean) | 4 | 4 | — (not rendered) | **12/15*** | 27 | **39/50*** |
| **A — Ink noir** | 5 (24/25 figures clean) | 5 | 5 | — (not rendered) | **15/15*** | 30 | **45/50*** |
| **F — Cinematic digital comic** | 3 (18/25 figures clean) | 4 | 3 | — (not rendered) | **10/15*** | 27 | **37/50*** |
| **G — Flat vector** | 5 (25/25 figures clean) | 5 | 4 | — (not rendered) | **14/15*** | 29 | **43/50*** |

\* Lock score and combined total are provisional — "In Motion" (5 pts) pending Editor's layered render. Max possible lock score = 20; max combined = 55.

---

## Per-Style Lock-Test Analysis

### I — Noir round-heads
- **Face-rule hold (4/5):** Crowd shot shows ~22/25 traders with correct round heads, dot eyes, ink-brow strokes. Two background figures drift toward slight nose suggestion; one has stray hair line. Core rule holds; minor drift at density.
- **Match to reference (4/5):** Shot 1 executive matches sheet's design language — same heavy brow shadow, same cross-hatch density, same cap-shape hair. Lighting is consistent (red-screen rim light). Slightly tighter line weight on shot 1 vs. sheet.
- **Cut-out quality (4/5):** Clean transparent edges, no grey halo. Head-to-toe proportion correct. Arms-crossed pose reads clearly. Minor: slight feathering on jacket hem at 100% zoom, invisible at working resolution.
- **In motion:** Not yet rendered. Risk: high-contrast halftone + round heads may flicker under camera push-in; needs motion test to confirm.

### A — Ink noir
- **Face-rule hold (5/5):** Crowd shot — 24/25 traders perfect. One far-background figure loses cross-hatch density but keeps jaw/brow/eye rule. Strongest hold of the four. Heavy ink lines survive crowd density without muddying.
- **Match to reference (5/5):** Shot 1 is near-identical to sheet executive — same jaw line, same brow shadow angle, same cross-hatch direction, same brass-accent tie pin. Red trading-screen lighting integrates naturally with noir palette. Zero drift.
- **Cut-out quality (5/5):** Pristine edges, no halo, no feathering. Transparent PNG at 912 KB — efficient. Pose (arms crossed) holds silhouette cleanly. Best cut-out of the set.
- **In motion:** Not yet rendered. Strength: bold line work and halftone should survive push-in cleanly. Low flicker risk.

### F — Cinematic digital comic
- **Face-rule hold (3/5):** Crowd shot — only ~18/25 traders hold the two-tone cel-shade rule. Several background figures revert to softer shading or lose the cool-fill/warm-key split. Model struggles to enforce "no photoreal skin" at crowd scale — three faces show pore-like texture.
- **Match to reference (4/5):** Shot 1 executive matches sheet well on lighting (amber key, teal fill) and proportions. Minor: sheet shows slightly harder shadow edge on jaw; shot 1 softens it. Consistent palette.
- **Cut-out quality (3/5):** Cut-out has faint grey halo on hair/shoulder line (visible at 100%). Transparent but not production-ready without cleanup. File size 250 KB suggests aggressive compression artifacts on edge.
- **In motion:** Not yet rendered. High risk: cinematic lighting + cel shade + camera push-in = potential shading swim. Lane-adjacent look (MagnatesMedia) compounds risk.

### G — Flat vector
- **Face-rule hold (5/5):** Crowd shot — 25/25 traders perfect. Thick even outline, dot eyes, line brows, single-line mouth, flat colour, zero shading on faces. Geometric rule is easiest for model to hold at scale.
- **Match to reference (5/5):** Shot 1 executive matches sheet exactly — same outline weight, same flat colour blocks, same expression set. Reference element worked flawlessly.
- **Cut-out quality (4/5):** Clean edges, no halo. Slight anti-aliasing fringe on outline (1 px) — negligible at working res. 186 KB transparent. Usable as layer immediately.
- **In motion:** Not yet rendered. Lowest technical risk (flat = no shading swim). Creative risk: "corporate clean" vibe may read as generic explainer in motion.

---

## Risk Flags (from brief + lane observation)

| Style | Flag |
|-------|------|
| **F** | Looks like the lane's polished cinematic channels (MagnatesMedia). Crowd face-rule breakdown confirms model can't hold "no photoreal skin" at scale. Cut-out needs cleanup. |
| **G** | Looks like the many round-head explainer channels (Business Casual, generic). Technically perfect but visually undifferentiated. Click appeal was lowest in Part 2 (3/5). |
| **I** | Noir + round-heads hybrid is distinctive, but crowd density reveals tension between "simple round head" and "dramatic ink detail" — occasional muddy patches. |
| **A** | No flags. Ink noir face rule (strong jaw, heavy brow, cross-hatch) survives crowd density. Reference match is exact. Cut-out is production-ready. Differentiates from both lane poles. |

---

## Ranked Recommendation

### 1. **A — Ink noir** (Combined 45/50 provisional, Lock 15/15)
**G0 packet should use Style A.** It is the only style that passes every lock-test criterion at full marks: face rule holds at crowd scale, reference match is exact, cut-out is production-ready without cleanup, and it carries the strongest pre-test scores (30/35). It owns the "serious adult ink noir" niche — distinct from MagnatesMedia's 3D cel-shade and Business Casual's flat vector.

### 2. **G — Flat vector** (Combined 43/50 provisional, Lock 14/15) — *as backup only*
**G0 packet could optionally include Style G as a technical fallback.** It scores near-perfect on lock-test mechanics (face rule, reference, cut-out) and has the lowest production risk of any style tested. However, its click appeal (3/5) and lane differentiation are weak — it reads as "clean corporate explainer." Only carry forward if A fails motion testing or if a second style is mandated for A/B packaging.

---

## Next Steps

1. **Owner confirms:** A as primary, G as optional backup (or A only).
2. **Editor renders layered motion** for A (and G if kept) — 5s push-in with exec cut-out over shot-2 factory background. Run Higgsfield Virality Predictor on each MP4.
3. **Final G0 packet** includes: confirmed style(s), lock-test scorecard, contact sheet, motion test scores, and virality predictions.