---
name: blender-previs
description: >-
  Headless Blender 5.3+ pre-visualization and blocking for AI filmmaking: generates crisp outlines,
  Canny line art, clay lighting guides, depth maps, silhouettes, start/end keyframes, and camera
  animatics from shot specs or custom bpy scripts. Use whenever the user asks for Blender blocking,
  3D outlines/skeletons, control frames for Higgsfield/Nano Banana/Seedance/Kling/Veo, camera path
  pre-vis, or headless Blender renders.
---

# blender-previs

Headless Blender 5.3+ spatial blocking & control-frame generator for AI filmmaking. Turn a camera angle, character pose, product setup, or room layout into exact structural anchors (`outline`, `canny`, `clay`, `depth`, `silhouette`, `keyframes`, `animatic`) so image/video models stop guessing composition, perspective, and motion.

All scripts live alongside this skill (`scripts/blender_previs.py` and `scripts/scene_builder.py`).

## Quick Start

1. **First-run or failure check:**
   `py <skill-dir>/scripts/blender_previs.py doctor`
2. **Render pre-vis passes from a shot JSON spec:**
   `py <skill-dir>/scripts/blender_previs.py render shot.json --out-dir ./previs/shot01 --passes outline,clay,depth --draft --contact-sheet`
3. **Final full-res render (after draft check passes):**
   `py <skill-dir>/scripts/blender_previs.py render shot.json --out-dir ./previs/shot01 --passes outline,canny,clay,depth,keyframes --contact-sheet --overwrite`
4. **Run a custom `bpy` script safely (with `--disable-autoexec`):**
   `py <skill-dir>/scripts/blender_previs.py run my_script.py --out-dir ./previs/custom`

Every CLI command prints a compact JSON summary (`status`, `outputs`, `contact_sheet`, `warnings`, `elapsed_seconds`).

## Master 3D Location Sets & Animated Video Blocking (Multi-Shot Standard)

- **Master 3D Location Sets (`>= 3` shots at same location):** Never prompt recurring multi-angle environments from prose alone. Build **one** reusable Blender master scene script (`master_set.py`) containing the full ground/roads/sidewalks/poles/structures/vehicles and a multi-camera rig (`cam_A`, `cam_B`, `cam_OTS`, etc.) so every angle shares exact 3D coordinates, scale, sightlines, and lighting before generating AI stills.
- **Animated Clay Blocking (`animatic.mp4`) Before Video Gen:** For shots with complex vehicle paths, camera pushes, or character-object choreography (e.g., passing traffic, horn/stalk gestures, intersections), render an animated Blender clay pass (`animatic.mp4` or dense `keyframes`) first and inspect timing before spending AI video credits — never ask the video generator to invent spatial choreography blind.
- *When to skip Blender:* For simple single-angle beats or minor choreography drift, try a **2-second throwaway wide contact shot** (trimmed in post) or a **self-filmed `@video1` motion reference** first. Reserve `blender-previs` for `>= 3`-angle master sets, vehicles/traffic, complex physics, and commercial product locks.

## Pass Selection Guide

Choose the smallest set of passes needed for the downstream AI tool:

| Goal / Target Model | Recommended `--passes` | Why |
|---|---|---|
| **Higgsfield / Nano Banana still keyframe** | `outline,clay,depth` | `outline` locks edges/silhouettes, `clay` locks lighting & shadows, `depth` locks spatial separation |
| **ControlNet / Sketch-to-Image** | `canny,depth` | White-on-black `canny` lines + near-to-far `depth` map |
| **Start + End frame I2V (Higgsfield / Kling / Seedance / Veo)** | `keyframes,clay` | `keyframe_01_start.png` .. `keyframe_03_end.png` lock exact camera move without morphing |
| **Composition & readability check** | `outline,silhouette` | 3-value `silhouette` catches merged limbs or bad figure-ground separation |
| **Motion timing / edit rhythm review** | `animatic` | Fast Workbench `animatic.mp4` (`H264`) for timeline blocking before spending AI credits |

## Workflow (Follow in Order)

1. **Draft first (`--draft --contact-sheet`)**: Always test new shot specs at 50% resolution (`--draft`) with `--contact-sheet` before full-res or multi-pass runs.
2. **Mandatory Visual QA Checkpoint**: Open `contact_sheet.png` using `read_file` and verify:
   - **Framing & headroom**: Subject is not cropped awkwardly or colliding with frame edges (respect 9:16 safe zones if social/vertical).
   - **Sightline unobstructed**: No wall, pillar, or ceiling blocks the camera (`room` defaults to `open_side: "auto"`).
   - **Pose & facing clarity**: Character nose/brow cue and limbs separate cleanly (no merged torso/arm silhouettes).
   - **Depth contrast**: `depth.png` spans near-white to far-black cleanly (not blown out white or crushed black).
   - **Lighting direction**: `clay.png` shows clear key/shadow direction matching the brief.
3. **Iterate or promote**: If framing/pose is off, tweak `shot.json` and re-run with `--overwrite`; once clean, drop `--draft` for final 100% control frames (`1080p` / `9:16` / `2.39:1`).
4. **Hand off cleanly**: Pair the rendered frames with `frame-composer`, `still-design`, `motion-design`, or `cinematic-video-director` (see `references/ai-handoff-guide.md`), and assemble finished clips with `ffmpeg-skill`.

## Authoring Custom `bpy` Scripts

If a shot needs bespoke geometry beyond `references/scene-spec-schema.md`, write a custom script and run it via `blender_previs.py run`. **MUST read `references/blender53-api.md` first** — Blender 5.3 removed/deprecated older 3.x/4.x APIs (`scene.node_tree`, `scene.compositing_node_group`, `GPENCIL`, `CompositorNodeComposite`, `ShaderNodeMixRGB`).

## Security & Workspace Hygiene

- **Untrusted `.blend` or `.py` files**: `blender_previs.py run` always passes `--factory-startup --disable-autoexec` so embedded scripts/drivers in `.blend` files never execute automatically. Never run raw `blender` without `--disable-autoexec` on external `.blend` files.
- **No silent overwrites**: `render` refuses to overwrite existing files unless `--overwrite` is explicitly passed.
- **Keep workspaces clean**: Write drafts/temp renders inside a dedicated shot folder (`previs/<shot>/`) and remove unused scratch takes once final AI assets are locked.

## Report Format

After rendering and visually inspecting `contact_sheet.png`, report concisely:

```text
Rendered: <out_dir> (<width>x<height>, <elapsed>s)
Passes: outline, clay, depth (contact_sheet.png verified)
Visual Check: <1-line note on framing, silhouette separation, lighting, depth>
Next: <handoff target — e.g. Nano Banana / Higgsfield Start+End I2V / FFmpeg>
```
