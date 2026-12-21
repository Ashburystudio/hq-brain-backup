---
name: reality-check
description: >-
  Two-stage real-world logic, physics, lighting, and story-continuity auditor for AI filmmaking.
  Use before image/video generation to review scripts and shot lists for physical/logical
  impossibilities and flag shots needing blender-previs; and after rendering to scan stills,
  AI video clips, and rough cuts via dense timestamped frame strips, cut-pair sheets, and
  corner-luminance audits (catching clipping, wrong-way traffic/lights, backwards driving,
  daylight leaking into night scenes, and continuity breaks before the director sees them).
---

# reality-check

Two-gate sanity & physics auditor for AI filmmaking. Catches impossible blocking in scripts **before** spending credits, and scans generated stills, video clips, and cuts **before** handing anything to the user/director.

All scripts live alongside this skill (`scripts/reality_scan.py`). First check: `py <skill-dir>/scripts/reality_scan.py doctor`.

## Two Mandatory Gates

### Gate R1 — Pre-Production Script & Shotlist Logic Audit
*Run **after** script/shot specs are written, **before** `blender-previs` or any AI image/video generation.*

1. Run `py <skill-dir>/scripts/reality_scan.py preflight-script <script_or_shotlist>`.
2. Audit the full script/shotlist against [references/script-logic-checklist.md](./references/script-logic-checklist.md):
   - Spatial geography, vehicle/traffic mechanics, solid-boundary interactions (windows/windshields/doors), time-of-day consistency, object permanence, cause-and-effect.
3. For any shot flagged `recommend_blender_previs: true` (vehicles, reaching through windows/doors, mirrors, multi-person blocking), require a `blender-previs` anchor **before** AI generation.
4. **Block (`P0`)** any internal contradiction (e.g., night scene with daylight cues, character using a lost object, impossible geography) and fix the script first.

### Gate R2 — Post-Render Visual & Motion Reality Scan
*Run **after** generating keyframes (`still`), AI video clips (`clip`), or rough/final edits (`cut`), **before** presenting to the user.*

1. **Stills / Keyframes:**
   `py <skill-dir>/scripts/reality_scan.py extract-stills <img1> [img2 ...] --out <dir>/stills_sheet.png`
2. **Individual AI Video Clips (motion & physics scan):**
   `py <skill-dir>/scripts/reality_scan.py extract-video <clip.mp4> --out-dir <dir>/scan --frames 12 --overwrite`
3. **Edited Multi-Shot Cuts (shot-to-shot continuity scan):**
   `py <skill-dir>/scripts/reality_scan.py extract-cuts <cut.mp4> --out-dir <dir>/cuts --overwrite`
   *(If `cuts_detected: 0`, scan with `extract-video` instead.)*
4. **Night / Dark Interior Daylight-Leak Audit:**
   `py <skill-dir>/scripts/reality_scan.py lighting-audit <media> --expected-tod night|day|interior_dark`
5. **Stationary Interior / Parked-Vehicle Parallax Gate:**
   `py <skill-dir>/scripts/reality_scan.py parked-roi-check <clip.mp4> --roi x0,y0,x1,y1 [--threshold 4.5]`
   *(Blocks with `P0_FAIL_PARALLAX` if exterior window/horizon drift exceeds `4.5` mean `absdiff`.)*
6. **Zoomed UV VFX Placement Probe:**
   `py <skill-dir>/scripts/reality_scan.py uv-zoom-probe <media> --crop u0,v0,u1,v1 --out <dir>/probe.png`
   *(Required before placing any overlaid blinker, screen, or lamp glow; verify zoomed ON/OFF frames in the final render.)*
7. **MANDATORY VISUAL INSPECTION & Defect Regression Memory:** Never rely solely on tiny 6-up thumbnails for stills sign-off. Open **large 2-up sheets or individual stills** (`stills_sheet.png`, `strip.png`, `cuts_sheet.png`) with `read_file` and walk **tile by tile** against ALL automotive, intersection/traffic-engineering, signal-spacing/phase, prop-authorization, and directional-light `P0` rules in [references/visual-physics-checklist.md](./references/visual-physics-checklist.md) before presenting to the director. Whenever the director rejects an image or clip for a defect, log it per shot and explicitly verify **0 recurrence** of that defect (plus no new regressions) before showing any re-roll.
8. **Impact Flash Frames & Reference-Sheet Leaks:** On fast action or impact beats, inspect frame-by-frame for unwanted bright single-frame flashes added by video models (flag to trim in EDL). Whenever an unintended prop, texture, or detail recurs across takes, inspect the input reference sheet for **sheet leakage** and route a panel cleanup before re-rolling.

## Motion-Direction Rule (Catching Backwards Cars & Moonwalking)

From `strip.png`, never guess motion from one frame. Track **consecutive numbered tiles (`F01 -> F02 -> F03 ...`)**:
1. Identify the vehicle's front (hood, headlights, windshield angle) vs. rear (trunk, red taillights).
2. Compare the vehicle's position against a static background landmark (pole, lane dashed line, building edge).
3. If the vehicle moves toward its **rear/taillights** (unless the shot explicitly calls for reversing), flag **`P0-BROKEN-REALITY (backwards driving)`**. Same check for people walking/running relative to torso/foot facing.

## Severity & Auto-Fix Protocol

| Severity | Meaning | Action |
|---|---|---|
| **`P0-BROKEN-REALITY`** | Solid clipping (arm through closed windshield/door), wrong-way traffic or traffic light facing wrong direction, backwards-driving car, daylight in night corners, impossible physics/anatomy, broken plot logic | **BLOCK.** Do not show as finished. Route automatically via [references/fix-routing.md](./references/fix-routing.md) (max 2 auto-fix retries per shot, then escalate to user). |
| **`P1-CONTINUITY`** | 180° screen-direction flip across cut, prop switches hands, lighting/color jump across cut, missing injury/wetness state | **FIX** before advancing to edit/export. |
| **`P2-MINOR`** | Minor background imperfection that does not break physics or story | **NOTE** in report. |

## Honesty & Inspection Rules

- **Never** mark Gate R2 `PASS` unless you actually opened and visually walked the generated sheet(s) via `read_file`.
- State clearly in **Limits** what frame-sampling could not verify (e.g., 1-frame flicker or audio lip-sync micro-jitter between sampled timestamps, which warrants a quick final human watch).

## Report Format

```text
REALITY CHECK: PASS | FIX_ROUTED | BLOCKED
Gate: R1 (Pre-Production) | R2 (Post-Render)
Scanned: <file(s) + sheets inspected via read_file + lighting-audit verdict>
P0 Blocks: <none, or shot/timestamp + exact physical/logic flaw>
P1 Continuity: <none, or cut/shot + mismatch>
P2 Notes: <none, or brief note>
Auto-Fix Routing: <exact action taken or required — e.g. blocked shot 04 in blender-previs, trimmed 0.6s off tail>
Limits: <what sampled frames could not verify>
```
