# Blender 5.3.1 Verified Python (`bpy`) API Reference

Every pattern below was executed and verified against **Blender 5.3.1**. Do **not** use deprecated Blender 3.x/4.x patterns when writing custom `bpy` scripts.

## 1. Removed / Deprecated vs. Blender 5.3.1 Replacement

| Old 3.x / 4.x Pattern | Status in Blender 5.3.1 | Verified 5.3.1 Replacement |
|---|---|---|
| `scene.use_nodes` / `scene.node_tree` | `node_tree` removed; `use_nodes` deprecated | `fx = scene.compositor_effects.new("Name"); fx.node_group = nt; fx.enable_for_render = True` |
| `scene.compositing_node_group = nt` | Deprecated (removal in 6.0) | Use `scene.compositor_effects.new(...)` |
| `CompositorNodeComposite` | Not used in node-group outputs | `nt.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")` + `NodeGroupOutput` |
| `CompositorNodeMath` / `CompositorNodeMapRange` / `CompositorNodeValToRGB` | Undefined in 5.3 | Use `ShaderNodeMath`, `ShaderNodeMapRange`, `ShaderNodeValToRGB` inside `CompositorNodeTree` |
| `bpy.data.grease_pencils` + `GPENCIL` type | `GPENCIL` object type is now `GREASEPENCIL`; modifier is `LINEART` / `GREASE_PENCIL_OUTLINE` | `gp = bpy.data.grease_pencils.new("G"); obj = bpy.data.objects.new("G", gp)` |
| `CompositorNodeInvert` `.inputs["Invert"]` | Renamed | Inputs are `Color`, `Factor`, `Invert Color`, `Invert Alpha` |
| `bpy.ops.import_scene.gltf` / `bpy.ops.import_scene.obj` | Replaced by `wm` operators | `bpy.ops.wm.gltf_import(filepath=...)`, `bpy.ops.wm.obj_import(filepath=...)` |

## 2. Headless Engines in 5.3.1

Valid render engines verified in headless `--factory-startup`:
- `BLENDER_EEVEE` (EEVEE Next; `scene.eevee.taa_render_samples` controls samples — `1` for flat/Freestyle passes, `16` for crisp clay lighting)
- `BLENDER_WORKBENCH` (`scene.display.shading.light = 'STUDIO'`, `color_type = 'OBJECT'`, `show_cavity = True`, `show_shadows = True`)
- `CYCLES` (`scene.cycles.samples = ...`)

## 3. Verified Depth (Mist) Compositor Setup

```python
vl = scene.view_layers[0]
vl.use_pass_mist = True
scene.world.mist_settings.use_mist = True
scene.world.mist_settings.start = near_m
scene.world.mist_settings.depth = max(0.5, far_m - near_m)
scene.world.mist_settings.falloff = "LINEAR"

nt = bpy.data.node_groups.new("DepthTree", "CompositorNodeTree")
nt.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
rl = nt.nodes.new("CompositorNodeRLayers")
mr = nt.nodes.new("ShaderNodeMapRange")
mr.clamp = True
mr.inputs["From Min"].default_value = 0.0
mr.inputs["From Max"].default_value = 1.0
mr.inputs["To Min"].default_value = 1.0   # near = white
mr.inputs["To Max"].default_value = 0.0   # far = black
out = nt.nodes.new("NodeGroupOutput")
nt.links.new(rl.outputs["Mist"], mr.inputs["Value"])
nt.links.new(mr.outputs["Result"], out.inputs["Image"])

fx = scene.compositor_effects.new("DepthPass")
fx.node_group = nt
fx.enable_for_render = True
```

Always set `scene.view_settings.view_transform = "Standard"` and `look = "None"` for `outline`, `canny`, `depth`, and `silhouette` so linear/pure values are not curve-shifted by `AgX`.

## 4. Verified Freestyle Outline Setup

```python
scene.render.use_freestyle = True
vl = scene.view_layers[0]
vl.use_freestyle = True
vl.freestyle_settings.crease_angle = math.radians(134.0)
ls = vl.freestyle_settings.linesets.new("PrevisLines")
ls.select_by_visibility = True
ls.select_by_edge_types = True
ls.select_silhouette = True
ls.select_contour = True
ls.select_external_contour = True
ls.select_border = True
ls.select_crease = True
ls.select_material_boundary = True
ls.linestyle.color = (0.0, 0.0, 0.0)
ls.linestyle.thickness = 2.2
```

Tip: Mark curved/organic meshes smooth (`mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))`) so Freestyle draws clean outer contours without internal triangle/quad grid lines, and keep architectural meshes flat-shaded so `select_crease` draws crisp corners.

## 5. Verified Headless Geometry & MP4 Export

- Prefer `bmesh` (`bmesh.ops.create_cube`, `create_cone`, `create_uvsphere`, `create_grid`) over `bpy.ops.mesh.primitive_*` in headless scripts to avoid active-context poll issues.
- MP4 export:
  ```python
  scene.render.image_settings.media_type = "VIDEO"
  scene.render.image_settings.file_format = "FFMPEG"
  scene.render.ffmpeg.format = "MPEG4"
  scene.render.ffmpeg.codec = "H264"
  scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
  ```
