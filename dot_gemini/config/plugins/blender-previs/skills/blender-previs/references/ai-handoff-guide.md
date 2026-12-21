# AI Filmmaking Handoff Guide (Eliminating "Gambling Roll" Prompts)

Pure text prompts force image and video models to guess camera height, focal length, scale, pose, and lighting simultaneously. Use `blender-previs` outputs as structural anchors so the AI model renders texture, wardrobe, and emotion on top of locked geometry.

## 1. Still Image Conditioning (Nano Banana / Higgsfield / Flux / ControlNet)

- **Start with `outline.png` + `clay.png` (or `canny.png` + `depth.png`)**:
  - Pass `outline.png` (or `canny.png`) as structural / line-art guidance so silhouettes, horizon line, product proportions, and framing never drift.
  - Pass `clay.png` when lighting direction and cast shadows matter (e.g., dramatic side-lit watch or bottle, chiaroscuro window light in drama).
  - Pass `depth.png` (near = white, far = black) when foreground/midground/background layering is critical (e.g., over-the-shoulder two-shots).
- **Prompt discipline**: Write your `still-design` or `frame-composer` prompt to describe **materials, atmosphere, wardrobe, skin, and film stock** while explicitly telling the model to preserve the exact framing, subject placement, and lighting angle of the reference frame. Do **not** describe conflicting camera angles (e.g., asking for "low-angle wide" on an 85mm eye-level outline).

## 2. Video Conditioning (Higgsfield / Seedance / Kling / Veo)

1. **Single-Shot I2V (Image-to-Video)**:
   - Turn `outline.png` + `clay.png` into a finished hero keyframe first (via `image-generator` / Nano Banana or Higgsfield still), inspect it, then drive `motion-design` / `cinematic-video-director` from that locked start frame.
   - Use `animatic.mp4` to verify exact camera speed (`duration_s` and `move_amount`) before writing the I2V motion prompt.
2. **Start + End Frame I2V (Zero-Drift Camera Moves)**:
   - Render `passes: ["keyframes"]` with `keyframe_style: "outline"` (or `"clay"`).
   - Generate styled start & end stills conditioned on `keyframe_01_start.png` and `keyframe_03_end.png` (using the same character/wardrobe seed or reference).
   - Feed both locked stills into Start-Frame / End-Frame I2V so the model interpolates a clean dolly, orbit, or crane instead of hallucinating warped backgrounds.
3. **Multi-Shot Continuity**:
   - Keep one shared `room` / set layout in JSON and only move `camera` and character `pose` between shots (`shot_01_wide.json`, `shot_02_ots.json`, `shot_03_cu.json`). That guarantees consistent room geometry, window placement, and shadow direction across cuts before a single AI credit is spent.

## 3. Recommended Skill Chain

`blender-previs` (3D blocking & control frames)
→ `frame-composer` / `still-design` (craft keyframe prompt anchored to `outline` + `clay`)
→ `image-generator` or Higgsfield (stylized keyframe)
→ `cinematic-video-director` / `motion-design` (I2V motion anchored to `keyframes` / `animatic`)
→ `ffmpeg-skill` (cut, sync ElevenLabs audio, loudness normalize, export)
