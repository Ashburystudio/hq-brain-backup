# Shot Spec JSON Schema (`scene_builder.py`)

Coordinate system: **Right-handed, Z-up**, meters (`Z = 0` is ground floor). Default camera at `[0, -4, 1.5]` looks toward `+Y`. For objects, `facing: 0` faces `-Y` (toward default camera), `90` faces `+X`, `180` faces `+Y` (away from default camera).

## Top-Level Fields

```json
{
  "aspect": "16:9",
  "passes": ["outline", "clay", "depth"],
  "fps": 24,
  "duration_s": 3.0,
  "still_frame": 1,
  "line_thickness": 2.2,
  "crease_angle_deg": 134,
  "keyframe_style": "outline",
  "animatic_style": "workbench",
  "camera": { ... },
  "lighting": { ... },
  "objects": [ ... ]
}
```

- `aspect`: `"16:9"` (1920x1080), `"9:16"` (1080x1920), `"2.39:1"` (1920x804), `"4:5"` (1080x1350), `"1:1"` (1080x1080), or `[width, height]`.
- `passes`: subset of `["outline", "canny", "clay", "depth", "silhouette", "keyframes", "animatic"]`.
- `keyframe_style`: `"outline"` (default), `"canny"`, `"clay"`, `"depth"`, or `"silhouette"`.
- `animatic_style`: `"workbench"` (default, fastest), `"clay"` (EEVEE 4 samples with scene lighting), or `"outline"`.
- Optional depth override: `depth_near` and `depth_far` (in meters); if omitted, auto-computed from camera-to-scene bounding boxes.

## `camera` Object

```json
{
  "location": [0.0, -3.5, 1.45],
  "look_at": [0.0, 0.0, 1.25],
  "lens_mm": 35,
  "sensor_width": 36,
  "move": "dolly_in",
  "move_amount": 1.2
}
```

Supported `move` values:
`static`, `dolly_in`, `dolly_out`, `truck_left`, `truck_right`, `pan_left`, `pan_right`, `tilt_up`, `tilt_down`, `orbit` (`orbit_deg`, default `35`), `crane_up`, `crane_down`, `custom_keyframes` (array `keyframes: [{"frame": 1, "location": [...], "look_at": [...], "lens_mm": 35}]`).

## `lighting` Object

- Preset mode: `{"preset": "dramatic_side"}` — presets: `"three_point"` (default), `"dramatic_side"`, `"backlit_rim"`, `"overhead_noir"`, `"soft_daylight"`.
- Explicit mode: `{"lights": [{"type": "AREA", "location": [2, -1, 3], "look_at": [0, 0, 1], "energy": 450, "size": 1.0, "color": [1, 1, 1]}]}`.

## `objects` Entries

Common fields on any object:
- `type` (required)
- `name` (optional)
- `role`: `"hero"` | `"prop"` | `"set"` (controls `silhouette` value & `clay` brightness; defaults to `"set"` for architectural types, `"prop"` otherwise — set `"role": "hero"` on main subjects/products!)
- `location`: `[x, y, z]` (meters, base sits at `z`)
- `rotation_deg`: `[rx, ry, rz]`
- `scale`: `[sx, sy, sz]`
- `animate` (optional): `{"end_location": [x, y, z], "end_rotation_deg": [rx, ry, rz]}`

Supported `type` values:
- **Characters**: `"mannequin"` — `height` (default `1.75`), `facing` (deg, `0` = faces `-Y`), `pose` (`"standing"`, `"sitting"`, `"walking"`, `"reaching"`, `"over_shoulder"`, `"facing_away"`, `"kneeling"`, `"hands_on_hips"`), `head_yaw` (deg), `head_pitch` (deg).
- **Luxury Products**: `"bottle"` (`style`: `"faceted"` or `"round"`), `"watch"`, `"ring"`.
- **Furniture & Props**: `"pedestal"`, `"table"`, `"chair"`, `"box"` / `"cube"`, `"cylinder"`, `"sphere"`, `"car"`. All accept `size: [w, d, h]` (or `radius`, `height`).
- **Architecture & Sets**: `"room"` (`size: [w, d, h]`, `open_side`: `"auto"` | `"south"` | `"north"` | `"east"` | `"west"` | `"none"`, `floor: true`, `ceiling: true`), `"window_wall"` (`size`, `opening: [win_w, win_h]`, `sill_height`), `"doorway"` (`size`, `opening: [door_w, door_h]`), `"wall"`, `"plane"` / `"floor"`, `"arch"`, `"pillar"`, `"stairs"` (`steps`).
- **External 3D Imports**: `"import_glb"`, `"import_obj"`, `"import_fbx"` — requires `"path"` (absolute or relative to the spec JSON file).

---

## Ready-to-Use Example Specs

### 1. Luxury Perfume Bottle 9:16 Hero Still
```json
{
  "aspect": "9:16",
  "passes": ["outline", "canny", "clay", "depth", "silhouette"],
  "camera": {"location": [0.22, -0.75, 1.06], "look_at": [0.0, 0.0, 0.99], "lens_mm": 85},
  "lighting": {"preset": "dramatic_side"},
  "objects": [
    {"type": "room", "role": "set", "location": [0, 0, 0], "size": [4.0, 4.0, 3.0], "open_side": "auto"},
    {"type": "pedestal", "role": "prop", "location": [0, 0, 0], "size": [0.42, 0.42, 0.90]},
    {"type": "bottle", "role": "hero", "style": "faceted", "location": [0, 0, 0.94]},
    {"type": "pillar", "role": "set", "location": [-0.65, 1.2, 0], "radius": 0.16, "height": 3.0}
  ]
}
```

### 2. Two-Character Drama OTS Dolly-In (16:9)
```json
{
  "aspect": "16:9",
  "passes": ["outline", "clay", "keyframes", "animatic"],
  "fps": 24,
  "duration_s": 2.5,
  "camera": {"location": [-0.55, -2.55, 1.56], "look_at": [0.25, 0.8, 1.48], "lens_mm": 50, "move": "dolly_in", "move_amount": 0.75},
  "lighting": {"preset": "soft_daylight"},
  "objects": [
    {"type": "room", "role": "set", "location": [0, 0, 0], "size": [6.5, 6.5, 3.0], "open_side": "south"},
    {"type": "window_wall", "role": "set", "location": [2.9, 0.5, 0], "rotation_deg": [0, 0, 90], "size": [4.0, 0.2, 3.0]},
    {"type": "mannequin", "role": "prop", "name": "FG_Listener", "pose": "facing_away", "facing": -15, "location": [-0.32, -1.35, 0]},
    {"type": "mannequin", "role": "hero", "name": "BG_Speaker", "pose": "standing", "facing": 12, "head_yaw": -10, "location": [0.35, 0.95, 0]},
    {"type": "table", "role": "prop", "location": [0.1, -0.1, 0], "size": [1.3, 0.75, 0.76]}
  ]
}
```

### 3. Architectural Corridor Silhouette (9:16)
```json
{
  "aspect": "9:16",
  "passes": ["outline", "clay", "depth", "silhouette"],
  "camera": {"location": [0.0, -4.8, 1.2], "look_at": [0.0, 1.0, 1.1], "lens_mm": 28},
  "lighting": {"preset": "backlit_rim"},
  "objects": [
    {"type": "floor", "role": "set", "location": [0, 0, 0], "size": [6.0, 12.0, 1.0]},
    {"type": "arch", "role": "set", "location": [0, -1.5, 0], "size": [2.6, 0.4, 3.2]},
    {"type": "arch", "role": "set", "location": [0, 1.5, 0], "size": [2.6, 0.4, 3.2]},
    {"type": "mannequin", "role": "hero", "pose": "walking", "facing": 180, "location": [0.0, 0.2, 0.0]}
  ]
}
```
