#!/usr/bin/env python3
"""Blender 5.3.1 headless pre-visualization builder for RED (Checkpoint 2).

Generates verified outline, clay, depth, and keyframe passes for:
  - shot_11b_20: Hal OTS -> June across ~22m junction under Hal's signal
  - shot_13:     Tight low-angle telephoto of both cars' front amber lamps
  - shot_19b:    June 48 OTS -> Hal across junction under June's signal (+ start/end keyframes)
  - shot_25:     Charcoal compact at OtherCrossroads dusk w/ left blinker, no sign (+ start/end keyframes)
"""

from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Euler, Vector


def parse_args() -> argparse.Namespace:
    argv = sys.argv
    idx = len(argv) - 1 - argv[::-1].index("--") if "--" in argv else 0
    extra = argv[idx + 1 :] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--draft", action="store_true")
    parser.add_argument("--shots", default="11b_20,13,19b,25")
    args, _unknown = parser.parse_known_args(extra)
    return args


# ---------------------------------------------------------------------------
# Blender 5.3.1 Scene / Material / Compositor Helpers
# ---------------------------------------------------------------------------

def clear_scene() -> bpy.types.Scene:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    if scene.world is None:
        scene.world = bpy.data.worlds.new("World")
    scene.world.use_nodes = True
    return scene


def set_resolution(scene: bpy.types.Scene, draft: bool) -> tuple[int, int]:
    w, h = (960, 540) if draft else (1920, 1080)
    scene.render.resolution_x = w
    scene.render.resolution_y = h
    scene.render.resolution_percentage = 100
    return w, h


def set_view_transform(scene: bpy.types.Scene, name: str) -> None:
    try:
        scene.view_settings.view_transform = name
    except Exception:
        scene.view_settings.view_transform = "Standard"
    try:
        scene.view_settings.look = "None"
    except Exception:
        pass
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0


def set_world_bg(scene: bpy.types.Scene, rgb: tuple[float, float, float], strength: float = 1.0) -> None:
    nt = scene.world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])


def make_principled_mat(
    name: str,
    rgba: tuple[float, float, float, float],
    roughness: float = 0.72,
) -> bpy.types.Material:
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = rgba
    bsdf.inputs["Roughness"].default_value = roughness
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_emission_mat(
    name: str,
    rgb: tuple[float, float, float],
    strength: float = 1.0,
) -> bpy.types.Material:
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    em.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return mat


def create_mesh_obj(
    scene: bpy.types.Scene,
    name: str,
    bm: bmesh.types.BMesh,
    location: tuple[float, float, float] = (0.0, 0.0, 0.0),
    rotation_deg: tuple[float, float, float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
    smooth: bool = False,
    mat: bpy.types.Material | None = None,
    role: str = "set",
    registry: list[tuple[bpy.types.Object, bpy.types.Material]] | None = None,
) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    if smooth and len(mesh.polygons) > 0:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    obj.rotation_euler = tuple(math.radians(a) for a in rotation_deg)
    scene.collection.objects.link(obj)
    if parent is not None:
        obj.parent = parent
    if mat is not None:
        obj.data.materials.append(mat)
    if registry is not None and mat is not None:
        registry.append((obj, mat))
    obj["role"] = role
    return obj


def bm_box(sx: float, sy: float, sz: float, center: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if center != (0.0, 0.0, 0.0):
        bmesh.ops.translate(bm, vec=center, verts=bm.verts)
    return bm


def bm_cyl(r1: float, r2: float, h: float, segs: int = 20, center: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=h
    )
    if center != (0.0, 0.0, 0.0):
        bmesh.ops.translate(bm, vec=center, verts=bm.verts)
    return bm


def bm_sphere(rx: float, ry: float, rz: float, u_seg: int = 20, v_seg: int = 12) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=u_seg, v_segments=v_seg, radius=1.0)
    bmesh.ops.scale(bm, vec=(rx, ry, rz), verts=bm.verts)
    return bm


def make_empty(scene: bpy.types.Scene, name: str, location: tuple[float, float, float] = (0.0, 0.0, 0.0), rotation_deg: tuple[float, float, float] = (0.0, 0.0, 0.0), parent: bpy.types.Object | None = None) -> bpy.types.Object:
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "PLAIN_AXES"
    e.empty_display_size = 0.25
    e.location = location
    e.rotation_euler = tuple(math.radians(a) for a in rotation_deg)
    scene.collection.objects.link(e)
    if parent is not None:
        e.parent = parent
    return e


def aim_camera(cam_obj: bpy.types.Object, location: tuple[float, float, float], look_at: tuple[float, float, float], lens_mm: float) -> None:
    cam_obj.location = location
    direction = Vector(look_at) - Vector(location)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam_obj.data.lens = lens_mm
    cam_obj.data.sensor_width = 36.0
    cam_obj.data.clip_start = 0.05
    cam_obj.data.clip_end = 500.0


def add_sun_light(scene: bpy.types.Scene, name: str, direction_from: tuple[float, float, float], energy: float, angle_deg: float = 3.0) -> bpy.types.Object:
    ldata = bpy.data.lights.new(name, type="SUN")
    ldata.energy = energy
    ldata.angle = math.radians(angle_deg)
    lobj = bpy.data.objects.new(name, ldata)
    scene.collection.objects.link(lobj)
    # Sun shines along local -Z
    vec = Vector((0.0, 0.0, 0.0)) - Vector(direction_from)
    lobj.rotation_euler = vec.to_track_quat("-Z", "Y").to_euler()
    return lobj


def add_area_light(scene: bpy.types.Scene, name: str, loc: tuple[float, float, float], look_at: tuple[float, float, float], energy: float, size: float = 2.0, color: tuple[float, float, float] = (1.0, 1.0, 1.0)) -> bpy.types.Object:
    ldata = bpy.data.lights.new(name, type="AREA")
    ldata.energy = energy
    ldata.size = size
    ldata.color = color
    lobj = bpy.data.objects.new(name, ldata)
    lobj.location = loc
    lobj.rotation_euler = (Vector(look_at) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(lobj)
    return lobj


def add_point_light(scene: bpy.types.Scene, name: str, loc: tuple[float, float, float], energy: float, color: tuple[float, float, float], radius: float = 0.12) -> bpy.types.Object:
    ldata = bpy.data.lights.new(name, type="POINT")
    ldata.energy = energy
    ldata.color = color
    ldata.shadow_soft_size = radius
    lobj = bpy.data.objects.new(name, ldata)
    lobj.location = loc
    scene.collection.objects.link(lobj)
    return lobj


# ---------------------------------------------------------------------------
# Modular Prop Builders (Cars, Mannequins, Signals)
# ---------------------------------------------------------------------------

def build_signal_assembly(
    scene: bpy.types.Scene,
    name_prefix: str,
    pole_xy: tuple[float, float],
    arm_dir: tuple[float, float],  # unit vector e.g. (-1, 0) for West
    arm_len: float,
    head_yaw_deg: float,  # 0 = faces -Y (South); 180 = faces +Y (North)
    lit_mode: str,  # "red", "green_arrow", "none"
    mats: dict[str, bpy.types.Material],
    reg: list[tuple[bpy.types.Object, bpy.types.Material]],
) -> bpy.types.Object:
    root = make_empty(scene, f"{name_prefix}_Root", (pole_xy[0], pole_xy[1], 0.0))
    pole_h = 5.0
    arm_z = 4.55
    head_z = 3.70

    # Pole
    create_mesh_obj(
        scene, f"{name_prefix}_Pole",
        bm_cyl(0.11, 0.08, pole_h, 14, (0, 0, pole_h * 0.5)),
        parent=root, smooth=True, mat=mats["metal"], role="set", registry=reg,
    )
    # Horizontal mast arm
    arm_cx = arm_dir[0] * (arm_len * 0.5)
    arm_cy = arm_dir[1] * (arm_len * 0.5)
    arm_rot_y = 90.0 if abs(arm_dir[0]) > 0.5 else 0.0
    arm_rot_x = -90.0 if abs(arm_dir[1]) > 0.5 else 0.0
    # Easier: build arm aligned along X or Y directly
    if abs(arm_dir[0]) > 0.5:
        bm_arm = bm_box(arm_len, 0.11, 0.11, (arm_cx, arm_cy, arm_z))
    else:
        bm_arm = bm_box(0.11, arm_len, 0.11, (arm_cx, arm_cy, arm_z))
    create_mesh_obj(scene, f"{name_prefix}_Arm", bm_arm, parent=root, mat=mats["metal"], role="set", registry=reg)

    # Head assembly at arm tip
    tip_x = arm_dir[0] * arm_len
    tip_y = arm_dir[1] * arm_len
    head_root = make_empty(scene, f"{name_prefix}_Head", (tip_x, tip_y, head_z), (0.0, 0.0, head_yaw_deg), parent=root)

    # Vertical hanger strut
    create_mesh_obj(
        scene, f"{name_prefix}_Hanger",
        bm_box(0.08, 0.08, 0.35, (0, 0, 0.72)),
        parent=head_root, mat=mats["metal"], role="set", registry=reg,
    )
    # Backplate + Housing (faces -Y in local coords)
    create_mesh_obj(
        scene, f"{name_prefix}_Backplate",
        bm_box(0.54, 0.04, 1.38, (0, 0.08, 0)),
        parent=head_root, mat=mats["dark"], role="prop", registry=reg,
    )
    create_mesh_obj(
        scene, f"{name_prefix}_Housing",
        bm_box(0.36, 0.28, 1.24, (0, -0.04, 0)),
        parent=head_root, mat=mats["dark"], role="prop", registry=reg,
    )

    # 4 vertical lenses + visors (top=red, mid1=yellow, mid2=green, bot=green arrow)
    z_offsets = [0.44, 0.15, -0.14, -0.43]
    for idx, lz in enumerate(z_offsets):
        # Visor hood above lens
        create_mesh_obj(
            scene, f"{name_prefix}_Visor_{idx}",
            bm_box(0.30, 0.18, 0.04, (0, -0.25, lz + 0.11)),
            parent=head_root, mat=mats["dark"], role="prop", registry=reg,
        )
        lens_mat = mats["lens_off"]
        if idx == 0 and lit_mode == "red":
            lens_mat = mats["red_on"]
        elif idx == 3 and lit_mode == "green_arrow":
            lens_mat = mats["green_on"]
        # Lens disc on -Y face
        bm_lens = bm_cyl(0.11, 0.11, 0.04, 18)
        bmesh.ops.rotate(bm_lens, cent=(0, 0, 0), matrix=Euler((math.radians(90), 0, 0)).to_matrix(), verts=bm_lens.verts)
        create_mesh_obj(
            scene, f"{name_prefix}_Lens_{idx}", bm_lens,
            location=(0.0, -0.18, lz), parent=head_root, smooth=True, mat=lens_mat, role="hero", registry=reg,
        )
    return root


def build_car_with_driver(
    scene: bpy.types.Scene,
    name: str,
    location: tuple[float, float, float],
    facing_deg: float,  # 0 = faces +Y (North), 180 = faces -Y (South)
    style: str,         # "hal_hatch" | "june_wagon" | "charcoal_compact"
    mats: dict[str, bpy.types.Material],
    reg: list[tuple[bpy.types.Object, bpy.types.Material]],
    amber_front_left: bool = False,
    amber_rear_left: bool = False,
    amber_rear_right: bool = False,
    head_yaw_deg: float = 0.0,
    include_driver: bool = True,
) -> tuple[bpy.types.Object, bpy.types.Object | None]:
    """Local car coordinates: +Y = forward, -Y = rear, -X = driver left, +X = passenger right."""
    root = make_empty(scene, f"{name}_Root", location, (0.0, 0.0, facing_deg))
    body_mat = mats["hero"] if style != "charcoal_compact" else mats["hero_dark"]

    if style == "june_wagon":
        body_len, body_w, belt_z, roof_z = 4.25, 1.78, 0.88, 1.54
        cabin_y0, cabin_y1 = -1.75, 0.72
    elif style == "charcoal_compact":
        body_len, body_w, belt_z, roof_z = 3.90, 1.72, 0.86, 1.44
        cabin_y0, cabin_y1 = -1.45, 0.55
    else:  # hal_hatch
        body_len, body_w, belt_z, roof_z = 4.00, 1.74, 0.84, 1.48
        cabin_y0, cabin_y1 = -1.35, 0.58

    # Lower body tub (from Z=0.24 up to belt_z)
    tub_h = belt_z - 0.24
    create_mesh_obj(
        scene, f"{name}_Tub",
        bm_box(body_w, body_len, tub_h, (0.0, 0.0, 0.24 + tub_h * 0.5)),
        parent=root, mat=body_mat, role="hero", registry=reg,
    )
    # Front bumper & Rear bumper
    create_mesh_obj(
        scene, f"{name}_BumperF",
        bm_box(body_w + 0.06, 0.16, 0.18, (0.0, body_len * 0.5 + 0.04, 0.36)),
        parent=root, mat=mats["metal"], role="prop", registry=reg,
    )
    create_mesh_obj(
        scene, f"{name}_BumperR",
        bm_box(body_w + 0.06, 0.16, 0.18, (0.0, -body_len * 0.5 - 0.04, 0.36)),
        parent=root, mat=mats["metal"], role="prop", registry=reg,
    )

    # 4 Wheels
    for wx in (-body_w * 0.5 + 0.05, body_w * 0.5 - 0.05):
        for wy in (-body_len * 0.32, body_len * 0.32):
            bm_w = bm_cyl(0.31, 0.31, 0.22, 18)
            bmesh.ops.rotate(bm_w, cent=(0, 0, 0), matrix=Euler((0, math.radians(90), 0)).to_matrix(), verts=bm_w.verts)
            create_mesh_obj(
                scene, f"{name}_Wheel_{wx:.1f}_{wy:.1f}", bm_w,
                location=(wx, wy, 0.31), parent=root, smooth=True, mat=mats["dark"], role="prop", registry=reg,
            )

    # Open-glasshouse Cabin Pillars + Roof (critical so OTS camera sees cleanly through windshield!)
    cabin_w = body_w - 0.18
    pillar_h = roof_z - belt_z
    # Roof panel
    cabin_len = cabin_y1 - cabin_y0
    cabin_cy = (cabin_y0 + cabin_y1) * 0.5
    create_mesh_obj(
        scene, f"{name}_Roof",
        bm_box(cabin_w, cabin_len, 0.07, (0.0, cabin_cy, roof_z)),
        parent=root, mat=body_mat, role="hero", registry=reg,
    )
    # A-pillars (thin angled posts at front windshield corners)
    for sx in (-cabin_w * 0.5 + 0.04, cabin_w * 0.5 - 0.04):
        create_mesh_obj(
            scene, f"{name}_APillar_{sx:.2f}",
            bm_box(0.06, 0.07, pillar_h + 0.05, (0, 0, 0)),
            location=(sx, cabin_y1 + 0.12, belt_z + pillar_h * 0.5),
            rotation_deg=(-22.0, 0.0, 0.0),
            parent=root, mat=body_mat, role="hero", registry=reg,
        )
        # B/C-pillars behind camera
        create_mesh_obj(
            scene, f"{name}_CPillar_{sx:.2f}",
            bm_box(0.08, 0.10, pillar_h, (0, 0, 0)),
            location=(sx, cabin_y0 + 0.06, belt_z + pillar_h * 0.5),
            parent=root, mat=body_mat, role="hero", registry=reg,
        )

    # Dashboard & Steering Wheel (driver at -X = -0.45)
    create_mesh_obj(
        scene, f"{name}_Dash",
        bm_box(cabin_w - 0.10, 0.32, 0.16, (0.0, cabin_y1 + 0.05, belt_z + 0.04)),
        parent=root, mat=mats["dark"], role="prop", registry=reg,
    )
    bm_sw = bm_cyl(0.18, 0.18, 0.04, 18)
    bmesh.ops.rotate(bm_sw, cent=(0, 0, 0), matrix=Euler((math.radians(65), 0, 0)).to_matrix(), verts=bm_sw.verts)
    create_mesh_obj(
        scene, f"{name}_Wheel", bm_sw,
        location=(-0.45, cabin_y1 - 0.20, belt_z + 0.12), parent=root, smooth=True, mat=mats["dark"], role="prop", registry=reg,
    )

    # Headlights + Front Amber Turn Lamps (below headlights, prominent for Shot 13!)
    front_y = body_len * 0.5 + 0.01
    rear_y = -body_len * 0.5 - 0.01
    for side, hx in (("L", -body_w * 0.36), ("R", body_w * 0.36)):
        # Round headlight
        bm_hl = bm_cyl(0.10, 0.10, 0.04, 16)
        bmesh.ops.rotate(bm_hl, cent=(0, 0, 0), matrix=Euler((math.radians(90), 0, 0)).to_matrix(), verts=bm_hl.verts)
        create_mesh_obj(
            scene, f"{name}_Headlight_{side}", bm_hl,
            location=(hx, front_y, 0.68), parent=root, smooth=True, mat=mats["light_lamp"], role="prop", registry=reg,
        )
        # Front amber turn signal below headlight
        is_lit = amber_front_left and side == "L"
        create_mesh_obj(
            scene, f"{name}_AmberF_{side}",
            bm_box(0.18, 0.06, 0.09, (0, 0, 0)),
            location=(hx, front_y + 0.01, 0.51), parent=root,
            mat=mats["amber_on"] if is_lit else mats["lens_off"], role="hero", registry=reg,
        )
        # Rear amber turn signal
        r_lit = (amber_rear_left and side == "L") or (amber_rear_right and side == "R")
        create_mesh_obj(
            scene, f"{name}_AmberR_{side}",
            bm_box(0.20, 0.06, 0.10, (0, 0, 0)),
            location=(hx, rear_y - 0.01, 0.62), parent=root,
            mat=mats["amber_on"] if r_lit else mats["lens_off"], role="hero", registry=reg,
        )

    # Seated Driver Mannequin (left-hand drive: X = -0.45, Y = -0.15)
    head_pivot = None
    if include_driver:
        driver_root = make_empty(scene, f"{name}_Driver", (-0.45, -0.15, 0.54), parent=root)
        # Torso + Shoulders + Neck
        create_mesh_obj(
            scene, f"{name}_Torso",
            bm_box(0.42, 0.24, 0.48, (0, 0, 0.24)),
            parent=driver_root, mat=mats["hero"], role="hero", registry=reg,
        )
        create_mesh_obj(
            scene, f"{name}_Shoulders",
            bm_sphere(0.27, 0.14, 0.09),
            location=(0, 0, 0.45), parent=driver_root, smooth=True, mat=mats["hero"], role="hero", registry=reg,
        )
        create_mesh_obj(
            scene, f"{name}_Neck",
            bm_cyl(0.052, 0.048, 0.11, 12, (0, 0, 0.53)),
            parent=driver_root, smooth=True, mat=mats["hero"], role="hero", registry=reg,
        )
        # Head pivot (rotates around Z for head turns!)
        head_pivot = make_empty(scene, f"{name}_HeadPivot", (0, 0, 0.57), (0.0, 0.0, head_yaw_deg), parent=driver_root)
        create_mesh_obj(
            scene, f"{name}_Head",
            bm_sphere(0.10, 0.115, 0.125),
            location=(0, 0, 0.11), parent=head_pivot, smooth=True, mat=mats["hero"], role="hero", registry=reg,
        )
        # Nose & jaw ridge on +Y front face so head turn direction reads cleanly!
        create_mesh_obj(
            scene, f"{name}_Nose",
            bm_box(0.032, 0.065, 0.055, (0, 0.125, 0.10)),
            parent=head_pivot, mat=mats["hero"], role="hero", registry=reg,
        )
        # Low bun + silk scarf silhouette on -Y back of June's head
        if style == "june_wagon":
            create_mesh_obj(
                scene, f"{name}_LowBun",
                bm_sphere(0.068, 0.068, 0.065),
                location=(0.0, -0.125, 0.075), parent=head_pivot, smooth=True, mat=mats["prop"], role="hero", registry=reg,
            )
            create_mesh_obj(
                scene, f"{name}_ScarfTail",
                bm_box(0.055, 0.03, 0.10, (0.025, -0.145, 0.01)),
                rotation_deg=(12.0, 0.0, -10.0),
                parent=head_pivot, mat=mats["prop"], role="hero", registry=reg,
            )
        # Arms reaching to wheel
        for ax in (-0.19, 0.19):
            create_mesh_obj(
                scene, f"{name}_Arm_{ax:.2f}",
                bm_cyl(0.048, 0.040, 0.48, 12),
                location=(ax, 0.22, 0.36), rotation_deg=(72.0, 0.0, 0.0),
                parent=driver_root, smooth=True, mat=mats["hero"], role="hero", registry=reg,
            )

    return root, head_pivot


# ---------------------------------------------------------------------------
# Worlds
# ---------------------------------------------------------------------------

def create_materials() -> dict[str, bpy.types.Material]:
    return {
        "ground": make_principled_mat("M_Ground", (0.58, 0.55, 0.50, 1.0), 0.90),
        "asphalt": make_principled_mat("M_Asphalt", (0.34, 0.35, 0.36, 1.0), 0.88),
        "paint": make_principled_mat("M_Paint", (0.82, 0.80, 0.76, 1.0), 0.75),
        "curb": make_principled_mat("M_Curb", (0.68, 0.66, 0.62, 1.0), 0.82),
        "set": make_principled_mat("M_Set", (0.52, 0.50, 0.48, 1.0), 0.80),
        "metal": make_principled_mat("M_Metal", (0.48, 0.50, 0.53, 1.0), 0.45),
        "dark": make_principled_mat("M_Dark", (0.14, 0.14, 0.15, 1.0), 0.60),
        "hero": make_principled_mat("M_Hero", (0.72, 0.71, 0.70, 1.0), 0.62),
        "hero_dark": make_principled_mat("M_HeroDark", (0.32, 0.33, 0.35, 1.0), 0.55),
        "prop": make_principled_mat("M_Prop", (0.62, 0.60, 0.56, 1.0), 0.70),
        "lens_off": make_principled_mat("M_LensOff", (0.06, 0.06, 0.06, 1.0), 0.30),
        "light_lamp": make_emission_mat("M_Headlight", (0.95, 0.94, 0.88), 1.8),
        "red_on": make_emission_mat("M_RedOn", (0.95, 0.12, 0.08), 5.0),
        "green_on": make_emission_mat("M_GreenOn", (0.12, 0.95, 0.42), 5.0),
        "amber_on": make_emission_mat("M_AmberOn", (1.0, 0.55, 0.08), 6.0),
        "white_flat": make_emission_mat("M_WhiteFlat", (1.0, 1.0, 1.0), 1.0),
    }


def build_mojave_world(
    scene: bpy.types.Scene,
    mats: dict[str, bpy.types.Material],
    signal_mode: str = "red",
    include_house: bool = False,
) -> dict[str, object]:
    reg: list[tuple[bpy.types.Object, bpy.types.Material]] = []

    # Desert floor & asphalt cross
    create_mesh_obj(scene, "DesertFloor", bm_box(220.0, 220.0, 0.10, (0, 0, -0.06)), mat=mats["ground"], role="set", registry=reg)
    create_mesh_obj(scene, "RoadNS", bm_box(7.6, 200.0, 0.02, (0, 0, -0.01)), mat=mats["asphalt"], role="set", registry=reg)
    create_mesh_obj(scene, "RoadEW", bm_box(200.0, 7.6, 0.02, (0, 0, -0.01)), mat=mats["asphalt"], role="set", registry=reg)

    # Stop lines at Y = -8.5 (Northbound Hal) and Y = +8.5 (Southbound June)
    create_mesh_obj(scene, "StopLine_Hal", bm_box(3.5, 0.36, 0.012, (1.85, -8.5, 0.004)), mat=mats["paint"], role="set", registry=reg)
    create_mesh_obj(scene, "StopLine_June", bm_box(3.5, 0.36, 0.012, (-1.85, 8.5, 0.004)), mat=mats["paint"], role="set", registry=reg)

    # Dashed centerlines stopping at stop lines
    for y_dash in (-12, -16, -20, -24, 12, 16, 20, 24):
        create_mesh_obj(scene, f"DashNS_{y_dash}", bm_box(0.14, 2.2, 0.01, (0.0, float(y_dash), 0.004)), mat=mats["paint"], role="set", registry=reg)

    # 4 Corner concrete curb pads
    for cx in (-6.2, 6.2):
        for cy in (-6.2, 6.2):
            create_mesh_obj(scene, f"Curb_{cx:.0f}_{cy:.0f}", bm_box(4.6, 4.6, 0.14, (cx, cy, 0.07)), mat=mats["curb"], role="set", registry=reg)

    # NW Hydrant & SE House / Low Picket Fence (for 19b/20)
    create_mesh_obj(scene, "Hydrant_NW", bm_cyl(0.14, 0.12, 0.78, 12, (-4.7, 4.7, 0.53)), smooth=True, mat=mats["prop"], role="prop", registry=reg)
    if include_house:
        create_mesh_obj(scene, "House_SE", bm_box(5.0, 4.5, 3.0, (10.5, -10.5, 1.5)), mat=mats["set"], role="set", registry=reg)
        # Low white picket fence on NW corner (June's yard, behind her wagon, never blocking camera)
        create_mesh_obj(scene, "Fence_NW_Side", bm_box(0.10, 6.0, 0.72, (-4.4, 11.2, 0.36)), mat=mats["paint"], role="set", registry=reg)

    # Ghost billboard far up north road west side
    create_mesh_obj(scene, "Billboard", bm_box(5.0, 0.25, 2.8, (-7.5, 75.0, 3.4)), mat=mats["set"], role="set", registry=reg)

    # Hal's Signal (NE corner pole at (+4.8, +4.8), arm West to +1.8, head faces South -Y)
    build_signal_assembly(
        scene, "Signal_Hal", pole_xy=(4.8, 4.8), arm_dir=(-1.0, 0.0), arm_len=3.0,
        head_yaw_deg=0.0, lit_mode=signal_mode, mats=mats, reg=reg,
    )
    # June's Signal (SW corner pole at (-4.8, -4.8), arm East to -1.8, head faces North +Y)
    build_signal_assembly(
        scene, "Signal_June", pole_xy=(-4.8, -4.8), arm_dir=(1.0, 0.0), arm_len=3.0,
        head_yaw_deg=180.0, lit_mode=signal_mode, mats=mats, reg=reg,
    )

    # Hal's car at (+1.8, -10.8, 0), facing North (0 deg) -> driver at (+1.35, -10.95)
    hal_car, hal_head = build_car_with_driver(
        scene, "HalCar", location=(1.8, -10.8, 0.0), facing_deg=0.0, style="hal_hatch",
        mats=mats, reg=reg, amber_front_left=True, amber_rear_left=True,
    )
    # June's car at (-1.8, +10.8, 0), facing South (180 deg) -> driver at (-1.35, +10.95)
    june_car, june_head = build_car_with_driver(
        scene, "JuneCar", location=(-1.8, 10.8, 0.0), facing_deg=180.0, style="june_wagon",
        mats=mats, reg=reg, amber_front_left=True, amber_rear_left=True,
    )

    return {"reg": reg, "hal_car": hal_car, "hal_head": hal_head, "june_car": june_car, "june_head": june_head}


def build_other_crossroads_world(
    scene: bpy.types.Scene,
    mats: dict[str, bpy.types.Material],
) -> dict[str, object]:
    reg: list[tuple[bpy.types.Object, bpy.types.Material]] = []

    # Flat dry playa + 2-lane highway (NS) + dirt ranch crossroad (EW)
    create_mesh_obj(scene, "PlayaFloor", bm_box(240.0, 240.0, 0.10, (0, 0, -0.06)), mat=mats["ground"], role="set", registry=reg)
    create_mesh_obj(scene, "HighwayNS", bm_box(7.2, 220.0, 0.02, (0, 0, -0.01)), mat=mats["asphalt"], role="set", registry=reg)
    create_mesh_obj(scene, "RanchRoadEW", bm_box(220.0, 5.2, 0.015, (0, 0, -0.015)), mat=mats["prop"], role="set", registry=reg)
    create_mesh_obj(scene, "StopLine", bm_box(3.3, 0.34, 0.012, (1.75, -5.2, 0.004)), mat=mats["paint"], role="set", registry=reg)
    for y_dash in (-9, -13, 6, 10, 14, 18):
        create_mesh_obj(scene, f"Dash_{y_dash}", bm_box(0.14, 2.0, 0.01, (0.0, float(y_dash), 0.004)), mat=mats["paint"], role="set", registry=reg)

    # Rusty mast-arm pole at (+4.8, -1.5, 0), arm reaches West over centerline
    build_signal_assembly(
        scene, "OtherSignal", pole_xy=(4.8, -1.5), arm_dir=(-1.0, 0.0), arm_len=4.6,
        head_yaw_deg=0.0, lit_mode="red", mats=mats, reg=reg,
    )

    # Far-right steel windmill silhouette (open lattice + 6 spokes instead of solid disc)
    create_mesh_obj(scene, "WindmillTower", bm_cyl(0.85, 0.18, 7.5, 4, (22.0, 52.0, 3.75)), mat=mats["set"], role="set", registry=reg)
    for bi in range(6):
        ang = bi * 60.0
        create_mesh_obj(
            scene, f"WindmillBlade_{bi}",
            bm_box(0.24, 0.05, 3.1, (0, 0, 0)),
            location=(22.0, 51.6, 7.6), rotation_deg=(0.0, ang, 0.0),
            mat=mats["set"], role="set", registry=reg,
        )
    create_mesh_obj(scene, "WindmillHub", bm_cyl(0.22, 0.22, 0.30, 12), location=(22.0, 51.6, 7.6), rotation_deg=(90.0, 0.0, 0.0), mat=mats["set"], role="set", registry=reg)

    # Charcoal compact in northbound lane (+1.75, -7.4, 0), rear-left amber lit
    charcoal_car, _ = build_car_with_driver(
        scene, "CharcoalCar", location=(1.75, -7.4, 0.0), facing_deg=0.0, style="charcoal_compact",
        mats=mats, reg=reg, amber_rear_left=True, include_driver=True,
    )

    return {"reg": reg, "charcoal_car": charcoal_car}


# ---------------------------------------------------------------------------
# Pass Renderers (Outline, Clay, Depth)
# ---------------------------------------------------------------------------

def render_outline_pass(
    scene: bpy.types.Scene,
    out_path: Path,
    reg: list[tuple[bpy.types.Object, bpy.types.Material]],
    white_flat: bpy.types.Material,
    draft: bool,
) -> None:
    set_view_transform(scene, "Standard")
    set_world_bg(scene, (1.0, 1.0, 1.0), 1.0)
    scene.eevee.taa_render_samples = 1
    for fx in scene.compositor_effects:
        fx.enable_for_render = False

    for obj, _orig in reg:
        obj.data.materials.clear()
        obj.data.materials.append(white_flat)

    scene.render.use_freestyle = True
    vl = scene.view_layers[0]
    vl.use_freestyle = True
    vl.freestyle_settings.crease_angle = math.radians(134.0)
    while len(vl.freestyle_settings.linesets) > 0:
        vl.freestyle_settings.linesets.remove(vl.freestyle_settings.linesets[0])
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
    ls.linestyle.thickness = 1.6 if draft else 2.2

    scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)


def render_clay_pass(
    scene: bpy.types.Scene,
    out_path: Path,
    reg: list[tuple[bpy.types.Object, bpy.types.Material]],
    draft: bool,
    bg_rgb: tuple[float, float, float] = (0.28, 0.31, 0.36),
) -> None:
    set_view_transform(scene, "AgX")
    set_world_bg(scene, bg_rgb, 0.75)
    scene.eevee.taa_render_samples = 6 if draft else 16
    scene.render.use_freestyle = False
    for fx in scene.compositor_effects:
        fx.enable_for_render = False

    for obj, orig_mat in reg:
        obj.data.materials.clear()
        obj.data.materials.append(orig_mat)

    scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)


def render_depth_pass(
    scene: bpy.types.Scene,
    out_path: Path,
    near_m: float,
    far_m: float,
) -> None:
    set_view_transform(scene, "Standard")
    scene.eevee.taa_render_samples = 1
    scene.render.use_freestyle = False

    vl = scene.view_layers[0]
    vl.use_pass_mist = True
    scene.world.mist_settings.use_mist = True
    scene.world.mist_settings.start = near_m
    scene.world.mist_settings.depth = max(0.5, far_m - near_m)
    scene.world.mist_settings.falloff = "LINEAR"

    fx = scene.compositor_effects.get("DepthPass")
    if fx is None:
        nt = bpy.data.node_groups.new("DepthTree", "CompositorNodeTree")
        nt.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = nt.nodes.new("CompositorNodeRLayers")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.clamp = True
        mr.inputs["From Min"].default_value = 0.0
        mr.inputs["From Max"].default_value = 1.0
        mr.inputs["To Min"].default_value = 1.0
        mr.inputs["To Max"].default_value = 0.0
        out = nt.nodes.new("NodeGroupOutput")
        nt.links.new(rl.outputs["Mist"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], out.inputs["Image"])
        fx = scene.compositor_effects.new("DepthPass")
        fx.node_group = nt
    fx.enable_for_render = True

    scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)
    fx.enable_for_render = False


def add_camera(scene: bpy.types.Scene, name: str) -> bpy.types.Object:
    cdata = bpy.data.cameras.new(name)
    cobj = bpy.data.objects.new(name, cdata)
    scene.collection.objects.link(cobj)
    scene.camera = cobj
    return cobj


# ---------------------------------------------------------------------------
# Shot Runners
# ---------------------------------------------------------------------------

def run_shot_11b_20(out_root: Path, draft: bool) -> None:
    shot_dir = out_root / "shot_11b_20"
    shot_dir.mkdir(parents=True, exist_ok=True)
    scene = clear_scene()
    set_resolution(scene, draft)
    mats = create_materials()
    world = build_mojave_world(scene, mats, signal_mode="green_arrow", include_house=True)
    reg = world["reg"]

    cam = add_camera(scene, "Cam_11b_20")
    # Over Hal's right shoulder inside cabin looking north-northwest across ~22m junction
    aim_camera(cam, location=(2.12, -11.95, 1.13), look_at=(-1.05, 10.8, 2.02), lens_mm=45.0)

    # Late-afternoon / dusk West sun + subtle fill
    add_sun_light(scene, "WestSun", (-1.0, 0.15, 0.35), energy=3.5)
    add_area_light(scene, "SkyFill", (0.0, -5.0, 12.0), (0.0, 4.0, 1.0), energy=120.0, size=10.0)

    render_outline_pass(scene, shot_dir / "outline.png", reg, mats["white_flat"], draft)
    render_clay_pass(scene, shot_dir / "clay.png", reg, draft, bg_rgb=(0.30, 0.33, 0.38))
    render_depth_pass(scene, shot_dir / "depth.png", near_m=0.4, far_m=36.0)


def run_shot_13(out_root: Path, draft: bool) -> None:
    shot_dir = out_root / "shot_13"
    shot_dir.mkdir(parents=True, exist_ok=True)
    scene = clear_scene()
    set_resolution(scene, draft)
    mats = create_materials()
    world = build_mojave_world(scene, mats, signal_mode="red", include_house=False)
    reg = world["reg"]

    cam = add_camera(scene, "Cam_13")
    # Tight low Camera E 58mm telephoto from east shoulder (X=+38, Y=0, Z=0.56) looking due West:
    # Hal's nose on left facing right, June's nose on right facing left, both front amber turn lamps large and readable.
    aim_camera(cam, location=(38.0, 0.0, 0.56), look_at=(0.0, 0.0, 0.62), lens_mm=58.0)

    # Night moonlight + warm amber pools at both front-left amber lamps
    add_sun_light(scene, "Moon", (-0.4, 0.5, 1.2), energy=1.1, angle_deg=6.0)
    add_point_light(scene, "AmberPool_Hal", (1.20, -8.60, 0.48), energy=85.0, color=(1.0, 0.55, 0.08))
    add_point_light(scene, "AmberPool_June", (-1.20, 8.60, 0.48), energy=85.0, color=(1.0, 0.55, 0.08))

    render_outline_pass(scene, shot_dir / "outline.png", reg, mats["white_flat"], draft)
    render_clay_pass(scene, shot_dir / "clay.png", reg, draft, bg_rgb=(0.07, 0.09, 0.14))
    render_depth_pass(scene, shot_dir / "depth.png", near_m=10.0, far_m=46.0)


def run_shot_13_wide(out_root: Path, draft: bool) -> None:
    """Elevated wide 3D control pass for 13_start with bare desert shoulders, both-side dashes, and elevated N/S mast arms."""
    shot_dir = out_root / "shot_13_wide"
    shot_dir.mkdir(parents=True, exist_ok=True)
    scene = clear_scene()
    set_resolution(scene, draft)
    mats = create_materials()
    world = build_mojave_world(scene, mats, signal_mode="red", include_house=False)
    reg = world["reg"]

    # Remove placeholder square sidewalk islands & hydrant so bare asphalt meets Mojave desert dirt directly (matching 11b_start/20_start)
    reg = [(o, m) for (o, m) in reg if not o.name.startswith(("Curb_", "Hydrant_"))]
    for obj in list(bpy.data.objects):
        if obj.name.startswith(("Curb_", "Hydrant_")):
            bpy.data.objects.remove(obj, do_unlink=True)

    # Add dashed centerlines on BOTH far horizon straightaway AND near foreground straightaway (bare center intersection)
    for x_dash in (-10.0, -14.0, -18.0, -22.0, -26.0, -30.0, 10.0, 14.0, 18.0, 22.0):
        name = f"DashW_{abs(int(x_dash))}" if x_dash < 0 else f"DashE_{int(x_dash)}"
        create_mesh_obj(scene, name, bm_box(2.2, 0.14, 0.01, (x_dash, 0.0, 0.004)), mat=mats["paint"], role="set", registry=reg)

    cam = add_camera(scene, "Cam_13_Wide")
    # Elevated 3D view well above 5m pole tops so BOTH foreshortened N/S mast arms show clear 3D depth over their lanes
    aim_camera(cam, location=(24.0, 0.0, 7.4), look_at=(0.0, 0.0, 1.2), lens_mm=26.0)

    add_sun_light(scene, "Moon", (-0.4, 0.5, 1.2), energy=0.9, angle_deg=6.0)
    add_point_light(scene, "AmberPool_Hal", (1.20, -8.60, 0.48), energy=75.0, color=(1.0, 0.55, 0.08))
    add_point_light(scene, "AmberPool_June", (-1.20, 8.60, 0.48), energy=75.0, color=(1.0, 0.55, 0.08))

    render_outline_pass(scene, shot_dir / "outline.png", reg, mats["white_flat"], draft)
    render_clay_pass(scene, shot_dir / "clay.png", reg, draft, bg_rgb=(0.07, 0.09, 0.14))


def run_shot_19b(out_root: Path, draft: bool) -> None:
    shot_dir = out_root / "shot_19b"
    shot_dir.mkdir(parents=True, exist_ok=True)
    scene = clear_scene()
    set_resolution(scene, draft)
    mats = create_materials()
    world = build_mojave_world(scene, mats, signal_mode="green_arrow", include_house=True)
    reg = world["reg"]
    june_head = world["june_head"]

    cam = add_camera(scene, "Cam_19b")
    # Over June's right shoulder inside boxy wagon looking South-Southeast (+X is screen left!)
    aim_camera(cam, location=(-2.12, 12.02, 1.15), look_at=(1.05, -10.8, 2.00), lens_mm=45.0)

    # Low dusk sunset from West (-X, screen right) + green glow from her signal ahead
    add_sun_light(scene, "DuskWest", (-1.0, -0.1, 0.22), energy=3.8)
    add_area_light(scene, "GreenSignalFill", (-1.8, -4.5, 3.8), (-1.35, 10.95, 1.2), energy=80.0, size=1.5, color=(0.2, 1.0, 0.5))

    # Start frame: June looking straight ahead (0 deg)
    june_head.rotation_euler = (0.0, 0.0, 0.0)
    render_outline_pass(scene, shot_dir / "outline.png", reg, mats["white_flat"], draft)
    render_clay_pass(scene, shot_dir / "clay.png", reg, draft, bg_rgb=(0.24, 0.25, 0.34))
    render_depth_pass(scene, shot_dir / "depth.png", near_m=0.4, far_m=36.0)

    # Keyframe 01 Start (clay) & Keyframe 02 End (June turns +55 deg toward East / screen left!)
    render_clay_pass(scene, shot_dir / "keyframe_01_start.png", reg, draft, bg_rgb=(0.24, 0.25, 0.34))
    june_head.rotation_euler = (0.0, 0.0, math.radians(55.0))
    render_clay_pass(scene, shot_dir / "keyframe_02_end.png", reg, draft, bg_rgb=(0.24, 0.25, 0.34))


def run_shot_25(out_root: Path, draft: bool) -> None:
    shot_dir = out_root / "shot_25"
    shot_dir.mkdir(parents=True, exist_ok=True)
    scene = clear_scene()
    set_resolution(scene, draft)
    mats = create_materials()
    world = build_other_crossroads_world(scene, mats)
    reg = world["reg"]
    car = world["charcoal_car"]

    cam = add_camera(scene, "Cam_25")
    # Echo of Shot 02: 24mm wide behind charcoal car, car in lower-left third, signal upper-left/center, no sign
    aim_camera(cam, location=(2.85, -13.2, 1.48), look_at=(1.2, 4.0, 1.80), lens_mm=24.0)

    # Dusk low horizon light
    add_sun_light(scene, "DuskSun", (-0.8, 1.0, 0.18), energy=2.8)
    add_area_light(scene, "SkyFill", (0.0, -6.0, 10.0), (1.5, 0.0, 1.0), energy=90.0, size=12.0)

    # Start frame: car stopped behind stop line
    car.location = (1.75, -7.8, 0.0)
    render_outline_pass(scene, shot_dir / "outline.png", reg, mats["white_flat"], draft)
    render_clay_pass(scene, shot_dir / "clay.png", reg, draft, bg_rgb=(0.22, 0.23, 0.32))
    render_depth_pass(scene, shot_dir / "depth.png", near_m=3.5, far_m=28.0)
    render_clay_pass(scene, shot_dir / "keyframe_01_start.png", reg, draft, bg_rgb=(0.22, 0.23, 0.32))

    # End frame: impatient creep forward +0.75m toward stop line and jerk to a stop
    car.location = (1.75, -7.05, 0.0)
    render_clay_pass(scene, shot_dir / "keyframe_02_end.png", reg, draft, bg_rgb=(0.22, 0.23, 0.32))


def main() -> int:
    args = parse_args()
    out_root = Path(args.out_dir).resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    wanted = {s.strip() for s in args.shots.split(",") if s.strip()}

    if "11b_20" in wanted:
        run_shot_11b_20(out_root, args.draft)
    if "13" in wanted:
        run_shot_13(out_root, args.draft)
    if "13_wide" in wanted:
        run_shot_13_wide(out_root, args.draft)
    if "19b" in wanted:
        run_shot_19b(out_root, args.draft)
    if "25" in wanted:
        run_shot_25(out_root, args.draft)

    print("RED_PREVIS_DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
