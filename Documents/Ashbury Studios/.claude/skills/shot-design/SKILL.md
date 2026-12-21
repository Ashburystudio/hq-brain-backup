---
name: shot-design
description: One-light lighting plans, shot lists, motifs, ratio composition, style-frame briefs, select review.
---

# Shot design

## Lighting plan — `shots/lighting-plan-v1.md` (`templates/lighting-plan.md`)
- **One motivated source per shot.** Name it (window slit, desk lamp, match, car headlight, lighthouse sweep, sun through blinds) and say where it sits relative to camera (for example "hard side light from camera left, 90°, slightly above").
- **Key to fill at least 4:1.** Nothing flat. Fill comes only from bounce of that source.
- **Blacks** sit at the ground; never crushed to zero. Shadows lean cool green. Metal, skin, and product stay neutral.
- **Highlights** roll off softly with slight halation.
- **Depth:** fog, water, dust, or particulate between lens and object, so the dark has volume.
- Keep color temperature and light direction continuous across shots unless the story changes the light.

## Shot list — `shots/shot-list-v1.csv`
Columns (`templates/shot-list.csv`):
`shot,beat,in,out,seconds,ratio,subject,purpose,light_source,light_direction,move,lens_mm,depth_element,motif,texture,notes`
- `ratio`: `2.39`, `9x16`, or `4x5`. **Each ratio has its own rows.** A vertical is recomposed (subject placed for the format), never planned as a crop.
- `move`: push-in, slide, orbit, static, or light-move (the light travels, camera holds). Default: no handheld, whip pans, crash zooms or speed ramps; use any move the brief's Look and sound line names (a client's ask or a viral skeleton).
- `purpose`: why the shot exists, in five words or fewer. If you can't say, cut it.
- Shot count: about one shot per 2.5–3 s for a 30 s film (the brief's example: eleven shots).

## Recurring motifs (place at least two per film)
1. A single point of light entering a dark frame.
2. Depth: fog, water, or particulate.
3. A slow reveal where the light travels, not the camera.
4. Macro texture that implies touch: brushed steel, condensation, a facet's edge.
5. One beat of complete stillness before the final cut.

## Style-frame brief (for G2)
Pick 2–4 shots that carry the film: the opening point, the macro texture, the reveal, the final still. For each: shot ID, what must be true in the frame, what must not appear. 07 generates them.

## Reviewing selects from 07
Review the contact sheet 07 sends (`ops/contact_sheet.py`) first; open full frames only for the finalists.
For each take: **pass** (matches the plan) · **retake** (one concrete fix: "light is from camera right; move it left") · **cut** (the shot isn't needed). Check: one light? continuity? product accurate (crown, hands, logo position for fictional brands)? no artifacts on the hero object? ratio composed?
