#!/usr/bin/env python3
"""Blender 5.3+ headless scene builder & multi-pass pre-vis renderer."""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
from typing import Any

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

ASPECT_PRESETS: dict[str, tuple[int, int]] = {
    "16:9": (1920, 1080),
    "9:16": (1080, 1920),
    "2.39:1": (1920, 804),
    "4:5": (1080, 1350),
    "1:1": (1080, 1080),
}

ROLE_SILHOUETTE_GRAY = {
    "hero": 0.05,
    "prop": 0.42,
    "set": 0.80,
}

ROLE_CLAY_COLOR = {
    "hero": (0.64, 0.61, 0.58, 1.0),
    "prop": (0.50, 0.49, 0.48, 1.0),
    "set": (0.35, 0.36, 0.38, 1.0),
}


def parse_cli_args() -> tuple[Path, Path, dict[str, Any]]:
    argv = sys.argv
    if "--" not in argv:
        raise ValueError("Expected '-- <spec_path> <out_dir> <options_json>'")
    idx = argv.index("--")
    rest = argv[idx + 1 :]
    if len(rest) < 3:
        raise ValueError("Expected 3 arguments after '--': spec_path, out_dir, options_json")
    return Path(rest[0]), Path(rest[1]), json.loads(rest[2])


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


def ensure_world(scene: bpy.types.Scene) -> bpy.types.World:
    if scene.world is None:
        scene.world = bpy.data.worlds.new("PrevisWorld")
    world = scene.world
    world.use_nodes = True
    return world


def set_world_color(scene: bpy.types.Scene, rgb: tuple[float, float, float], strength: float = 1.0) -> None:
    world = ensure_world(scene)
    nt = world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])


def make_emission_material(name: str, rgb: tuple[float, float, float]) -> bpy.types.Material:
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    em.inputs["Strength"].default_value = 1.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return mat


def make_clay_material(name: str, rgba: tuple[float, float, float, float], roughness: float) -> bpy.types.Material:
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


def assign_material(obj: bpy.types.Object, mat: bpy.types.Material) -> None:
    if obj.type != "MESH" or obj.data is None:
        return
    obj.data.materials.clear()
    obj.data.materials.append(mat)


def create_empty(scene: bpy.types.Scene, name: str, location: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> bpy.types.Object:
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = "PLAIN_AXES"
    empty.empty_display_size = 0.2
    empty.location = location
    scene.collection.objects.link(empty)
    return empty


def create_mesh_object(
    scene: bpy.types.Scene,
    name: str,
    bm: bmesh.types.BMesh,
    location: tuple[float, float, float] = (0.0, 0.0, 0.0),
    rotation_deg: tuple[float, float, float] = (0.0, 0.0, 0.0),
    scale: tuple[float, float, float] = (1.0, 1.0, 1.0),
    parent: bpy.types.Object | None = None,
    smooth: bool = False,
    role: str = "prop",
    registry: list[tuple[bpy.types.Object, str]] | None = None,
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
    obj.scale = scale
    obj.color = ROLE_CLAY_COLOR.get(role, ROLE_CLAY_COLOR["prop"])
    scene.collection.objects.link(obj)
    if parent is not None:
        obj.parent = parent
    if registry is not None:
        registry.append((obj, role))
    return obj


def bm_box(sx: float, sy: float, sz: float, center_z: float = 0.0) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    if center_z != 0.0:
        bmesh.ops.translate(bm, vec=(0.0, 0.0, center_z), verts=bm.verts)
    return bm


def bm_cylinder(radius_bottom: float, radius_top: float, height: float, segments: int = 24, center_z: float = 0.0) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=segments,
        radius1=radius_bottom,
        radius2=radius_top,
        depth=height,
    )
    if center_z != 0.0:
        bmesh.ops.translate(bm, vec=(0.0, 0.0, center_z), verts=bm.verts)
    return bm


def bm_sphere(rx: float, ry: float, rz: float, u_seg: int = 24, v_seg: int = 14) -> bmesh.types.BMesh:
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=u_seg, v_segments=v_seg, radius=1.0)
    bmesh.ops.scale(bm, vec=(rx, ry, rz), verts=bm.verts)
    return bm


def bm_torus(major_r: float, minor_r: float, major_seg: int = 32, minor_seg: int = 12) -> bmesh.types.BMesh:
    bm = bmesh.new()
    verts_grid: list[list[bmesh.types.BMVert]] = []
    for i in range(major_seg):
        theta = 2.0 * math.pi * i / major_seg
        ct, st = math.cos(theta), math.sin(theta)
        ring_verts: list[bmesh.types.BMVert] = []
        for j in range(minor_seg):
            phi = 2.0 * math.pi * j / minor_seg
            cp, sp = math.cos(phi), math.sin(phi)
            r = major_r + minor_r * cp
            ring_verts.append(bm.verts.new((r * ct, r * st, minor_r * sp)))
        verts_grid.append(ring_verts)
    for i in range(major_seg):
        i_next = (i + 1) % major_seg
        for j in range(minor_seg):
            j_next = (j + 1) % minor_seg
            bm.faces.new(
                (
                    verts_grid[i][j],
                    verts_grid[i_next][j],
                    verts_grid[i_next][j_next],
                    verts_grid[i][j_next],
                )
            )
    return bm


def add_limb_chain(
    scene: bpy.types.Scene,
    prefix: str,
    root: bpy.types.Object,
    shoulder_pos: tuple[float, float, float],
    upper_rot: tuple[float, float, float],
    upper_len: float,
    upper_r: tuple[float, float],
    lower_rot: tuple[float, float, float],
    lower_len: float,
    lower_r: tuple[float, float],
    end_size: tuple[float, float, float],
    end_offset: tuple[float, float, float],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> None:
    joint_top = create_empty(scene, f"{prefix}_top", shoulder_pos)
    joint_top.parent = root
    joint_top.rotation_euler = tuple(math.radians(a) for a in upper_rot)

    create_mesh_object(
        scene,
        f"{prefix}_upper",
        bm_cylinder(upper_r[1], upper_r[0], upper_len, segments=16, center_z=-upper_len * 0.5),
        parent=joint_top,
        smooth=True,
        role=role,
        registry=registry,
    )

    joint_mid = create_empty(scene, f"{prefix}_mid", (0.0, 0.0, -upper_len))
    joint_mid.parent = joint_top
    joint_mid.rotation_euler = tuple(math.radians(a) for a in lower_rot)

    create_mesh_object(
        scene,
        f"{prefix}_lower",
        bm_cylinder(lower_r[1], lower_r[0], lower_len, segments=16, center_z=-lower_len * 0.5),
        parent=joint_mid,
        smooth=True,
        role=role,
        registry=registry,
    )

    create_mesh_object(
        scene,
        f"{prefix}_end",
        bm_sphere(end_size[0], end_size[1], end_size[2], u_seg=16, v_seg=10),
        location=(end_offset[0], end_offset[1], -lower_len + end_offset[2]),
        parent=joint_mid,
        smooth=True,
        role=role,
        registry=registry,
    )


def build_mannequin(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    """Build an articulated ~1.75m cinema mannequin with nose-direction cue."""
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = list(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    facing = float(obj_spec.get("facing", 0.0))
    pose = obj_spec.get("pose", "standing")
    height = float(obj_spec.get("height", 1.75))
    scale_factor = height / 1.75

    if pose == "facing_away":
        facing += 180.0
    elif pose == "over_shoulder":
        facing += 145.0

    root = create_empty(scene, name, loc)
    root.rotation_euler = (
        math.radians(rot[0]),
        math.radians(rot[1]),
        math.radians(rot[2] + facing),
    )
    root.scale = (scale_factor, scale_factor, scale_factor)

    # Pose joint defaults (Euler XYZ in degrees; local -Y is forward)
    hip_z = 0.92
    torso_pitch = 0.0
    head_yaw = float(obj_spec.get("head_yaw", 0.0))
    head_pitch = float(obj_spec.get("head_pitch", 0.0))

    l_thigh, l_shin = (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)
    r_thigh, r_shin = (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)
    l_arm, l_fore = (4.0, -8.0, 0.0), (8.0, 0.0, 0.0)
    r_arm, r_fore = (4.0, 8.0, 0.0), (8.0, 0.0, 0.0)

    if pose == "sitting":
        hip_z = 0.48
        torso_pitch = -4.0
        l_thigh, l_shin = (86.0, 0.0, -4.0), (-86.0, 0.0, 0.0)
        r_thigh, r_shin = (86.0, 0.0, 4.0), (-86.0, 0.0, 0.0)
        l_arm, l_fore = (25.0, -8.0, 0.0), (45.0, 0.0, 0.0)
        r_arm, r_fore = (25.0, 8.0, 0.0), (45.0, 0.0, 0.0)
    elif pose == "walking":
        hip_z = 0.90
        torso_pitch = 6.0
        l_thigh, l_shin = (28.0, 0.0, 0.0), (-15.0, 0.0, 0.0)
        r_thigh, r_shin = (-24.0, 0.0, 0.0), (-20.0, 0.0, 0.0)
        l_arm, l_fore = (-20.0, -8.0, 0.0), (22.0, 0.0, 0.0)
        r_arm, r_fore = (24.0, 8.0, 0.0), (32.0, 0.0, 0.0)
    elif pose == "reaching":
        torso_pitch = 10.0
        r_arm, r_fore = (78.0, 10.0, -10.0), (14.0, 0.0, 0.0)
        l_arm, l_fore = (-10.0, -12.0, 0.0), (18.0, 0.0, 0.0)
    elif pose == "over_shoulder":
        if "head_yaw" not in obj_spec:
            head_yaw = -125.0
        l_arm, l_fore = (5.0, -10.0, 0.0), (14.0, 0.0, 0.0)
        r_arm, r_fore = (5.0, 10.0, 0.0), (14.0, 0.0, 0.0)
    elif pose == "kneeling":
        hip_z = 0.56
        torso_pitch = 4.0
        l_thigh, l_shin = (82.0, 0.0, 0.0), (-82.0, 0.0, 0.0)
        r_thigh, r_shin = (5.0, 0.0, 0.0), (-92.0, 0.0, 0.0)
    elif pose == "hands_on_hips":
        l_arm, l_fore = (-10.0, -34.0, 0.0), (15.0, 58.0, 0.0)
        r_arm, r_fore = (-10.0, 34.0, 0.0), (15.0, -58.0, 0.0)

    pelvis = create_empty(scene, f"{name}_pelvis_ctrl", (0.0, 0.0, hip_z))
    pelvis.parent = root
    create_mesh_object(
        scene,
        f"{name}_pelvis",
        bm_cylinder(0.145, 0.135, 0.16, segments=18),
        parent=pelvis,
        smooth=True,
        role=role,
        registry=registry,
    )

    spine = create_empty(scene, f"{name}_spine", (0.0, 0.0, 0.08))
    spine.parent = pelvis
    spine.rotation_euler = (math.radians(torso_pitch), 0.0, 0.0)

    # Torso & chest
    create_mesh_object(
        scene,
        f"{name}_torso",
        bm_cylinder(0.13, 0.185, 0.44, segments=20, center_z=0.22),
        scale=(1.05, 0.72, 1.0),
        parent=spine,
        smooth=True,
        role=role,
        registry=registry,
    )
    # Neck
    create_mesh_object(
        scene,
        f"{name}_neck",
        bm_cylinder(0.055, 0.05, 0.11, segments=16, center_z=0.49),
        parent=spine,
        smooth=True,
        role=role,
        registry=registry,
    )

    head_ctrl = create_empty(scene, f"{name}_head_ctrl", (0.0, 0.0, 0.55))
    head_ctrl.parent = spine
    head_ctrl.rotation_euler = (
        math.radians(head_pitch),
        0.0,
        math.radians(head_yaw),
    )
    create_mesh_object(
        scene,
        f"{name}_head",
        bm_sphere(0.092, 0.108, 0.122, u_seg=20, v_seg=14),
        location=(0.0, 0.0, 0.105),
        parent=head_ctrl,
        smooth=True,
        role=role,
        registry=registry,
    )
    # Subtle nose/brow ridge facing -Y so head facing direction reads clearly in outlines
    create_mesh_object(
        scene,
        f"{name}_nose",
        bm_box(0.028, 0.036, 0.052),
        location=(0.0, -0.106, 0.095),
        rotation_deg=(-12.0, 0.0, 0.0),
        parent=head_ctrl,
        smooth=False,
        role=role,
        registry=registry,
    )

    # Arms
    add_limb_chain(
        scene, f"{name}_armL", spine, (-0.215, 0.0, 0.41),
        l_arm, 0.28, (0.052, 0.044), l_fore, 0.26, (0.042, 0.032),
        (0.035, 0.048, 0.055), (0.0, -0.01, -0.03), role, registry,
    )
    add_limb_chain(
        scene, f"{name}_armR", spine, (0.215, 0.0, 0.41),
        r_arm, 0.28, (0.052, 0.044), r_fore, 0.26, (0.042, 0.032),
        (0.035, 0.048, 0.055), (0.0, -0.01, -0.03), role, registry,
    )

    # Legs
    add_limb_chain(
        scene, f"{name}_legL", pelvis, (-0.095, 0.0, -0.04),
        l_thigh, 0.43, (0.078, 0.058), l_shin, 0.42, (0.056, 0.042),
        (0.046, 0.105, 0.035), (0.0, -0.045, -0.015), role, registry,
    )
    add_limb_chain(
        scene, f"{name}_legR", pelvis, (0.095, 0.0, -0.04),
        r_thigh, 0.43, (0.078, 0.058), r_shin, 0.42, (0.056, 0.042),
        (0.046, 0.105, 0.035), (0.0, -0.045, -0.015), role, registry,
    )
    return root


def build_bottle(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    scale = tuple(float(v) for v in obj_spec.get("scale", [1.0, 1.0, 1.0]))
    style = obj_spec.get("style", "faceted")

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = scale

    if style == "round":
        create_mesh_object(
            scene, f"{name}_body", bm_cylinder(0.046, 0.046, 0.105, segments=28, center_z=0.0525),
            parent=root, smooth=True, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_shoulder", bm_cylinder(0.046, 0.018, 0.022, segments=28, center_z=0.116),
            parent=root, smooth=True, role=role, registry=registry,
        )
    else:
        create_mesh_object(
            scene, f"{name}_body", bm_box(0.088, 0.052, 0.105, center_z=0.0525),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_shoulder", bm_box(0.068, 0.040, 0.012, center_z=0.111),
            parent=root, smooth=False, role=role, registry=registry,
        )

    create_mesh_object(
        scene, f"{name}_neck", bm_cylinder(0.016, 0.016, 0.018, segments=20, center_z=0.126),
        parent=root, smooth=True, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_cap", bm_cylinder(0.024, 0.022, 0.036, segments=32, center_z=0.153),
        parent=root, smooth=True, role=role, registry=registry,
    )
    return root


def build_watch(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    scale = tuple(float(v) for v in obj_spec.get("scale", [1.0, 1.0, 1.0]))

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = scale

    # Upright luxury watch presentation (dial facing -Y, resting on strap loop at Z=0)
    create_mesh_object(
        scene, f"{name}_strap", bm_torus(0.042, 0.008, major_seg=32, minor_seg=10),
        location=(0.0, 0.0, 0.05), rotation_deg=(0.0, 90.0, 0.0), scale=(1.0, 0.85, 1.0),
        parent=root, smooth=True, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_case", bm_cylinder(0.026, 0.026, 0.014, segments=32),
        location=(0.0, -0.036, 0.05), rotation_deg=(90.0, 0.0, 0.0),
        parent=root, smooth=True, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_bezel", bm_torus(0.023, 0.0035, major_seg=32, minor_seg=10),
        location=(0.0, -0.043, 0.05), rotation_deg=(90.0, 0.0, 0.0),
        parent=root, smooth=True, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_crown", bm_cylinder(0.004, 0.004, 0.007, segments=14),
        location=(0.029, -0.036, 0.05), rotation_deg=(0.0, 90.0, 0.0),
        parent=root, smooth=False, role=role, registry=registry,
    )
    return root


def build_ring(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    scale = tuple(float(v) for v in obj_spec.get("scale", [1.0, 1.0, 1.0]))

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = scale

    create_mesh_object(
        scene, f"{name}_band", bm_torus(0.022, 0.0032, major_seg=36, minor_seg=12),
        location=(0.0, 0.0, 0.025), rotation_deg=(90.0, 0.0, 0.0),
        parent=root, smooth=True, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_setting", bm_cylinder(0.0045, 0.0075, 0.007, segments=8),
        location=(0.0, 0.0, 0.050),
        parent=root, smooth=False, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_gem", bm_cylinder(0.0078, 0.0045, 0.005, segments=8),
        location=(0.0, 0.0, 0.056),
        parent=root, smooth=False, role=role, registry=registry,
    )
    return root


def build_room(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
    cam_loc: Vector,
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    w, d, h = [float(v) for v in obj_spec.get("size", [6.0, 6.0, 3.0])]
    t = 0.15
    open_side = obj_spec.get("open_side", "auto")
    if open_side == "auto":
        # Omit whichever wall is closest to the camera so sightlines are unobstructed
        dx, dy = cam_loc.x - loc[0], cam_loc.y - loc[1]
        if abs(dy) >= abs(dx):
            open_side = "south" if dy < 0 else "north"
        else:
            open_side = "west" if dx < 0 else "east"

    root = create_empty(scene, name, loc)
    if obj_spec.get("floor", True):
        create_mesh_object(
            scene, f"{name}_floor", bm_box(w, d, t, center_z=-t * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )
    if obj_spec.get("ceiling", True):
        create_mesh_object(
            scene, f"{name}_ceiling", bm_box(w, d, t, center_z=h + t * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )

    walls = {
        "north": ((0.0, d * 0.5 + t * 0.5, h * 0.5), (w + 2 * t, t, h)),
        "south": ((0.0, -d * 0.5 - t * 0.5, h * 0.5), (w + 2 * t, t, h)),
        "east": ((w * 0.5 + t * 0.5, 0.0, h * 0.5), (t, d, h)),
        "west": ((-w * 0.5 - t * 0.5, 0.0, h * 0.5), (t, d, h)),
    }
    for side, (w_loc, w_size) in walls.items():
        if side == open_side:
            continue
        create_mesh_object(
            scene, f"{name}_wall_{side}", bm_box(*w_size),
            location=w_loc, parent=root, smooth=False, role=role, registry=registry,
        )
    return root


def build_window_wall(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    w, t, h = [float(v) for v in obj_spec.get("size", [4.0, 0.2, 3.0])]
    win_w, win_h = [float(v) for v in obj_spec.get("opening", [1.6, 1.5])]
    sill_z = float(obj_spec.get("sill_height", 0.85))
    win_w = min(win_w, w * 0.8)
    win_h = min(win_h, h - sill_z - 0.15)
    pier_w = (w - win_w) * 0.5
    top_h = max(0.15, h - sill_z - win_h)

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)

    create_mesh_object(
        scene, f"{name}_pierL", bm_box(pier_w, t, h),
        location=(-(win_w * 0.5 + pier_w * 0.5), 0.0, h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_pierR", bm_box(pier_w, t, h),
        location=((win_w * 0.5 + pier_w * 0.5), 0.0, h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_sill", bm_box(win_w, t, sill_z),
        location=(0.0, 0.0, sill_z * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_lintel", bm_box(win_w, t, top_h),
        location=(0.0, 0.0, sill_z + win_h + top_h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    # Center vertical mullion for architectural detail
    create_mesh_object(
        scene, f"{name}_mullion", bm_box(0.05, t * 0.5, win_h),
        location=(0.0, 0.0, sill_z + win_h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    return root


def build_doorway(
    scene: bpy.types.Scene,
    name: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    w, t, h = [float(v) for v in obj_spec.get("size", [4.0, 0.2, 3.0])]
    door_w, door_h = [float(v) for v in obj_spec.get("opening", [1.1, 2.2])]
    pier_w = max(0.2, (w - door_w) * 0.5)
    top_h = max(0.15, h - door_h)

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)

    create_mesh_object(
        scene, f"{name}_pierL", bm_box(pier_w, t, h),
        location=(-(door_w * 0.5 + pier_w * 0.5), 0.0, h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_pierR", bm_box(pier_w, t, h),
        location=((door_w * 0.5 + pier_w * 0.5), 0.0, h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    create_mesh_object(
        scene, f"{name}_lintel", bm_box(door_w, t, top_h),
        location=(0.0, 0.0, door_h + top_h * 0.5),
        parent=root, smooth=False, role=role, registry=registry,
    )
    return root


def build_furniture_or_prop(
    scene: bpy.types.Scene,
    name: str,
    otype: str,
    obj_spec: dict[str, Any],
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    scale = tuple(float(v) for v in obj_spec.get("scale", [1.0, 1.0, 1.0]))
    size = [float(v) for v in obj_spec.get("size", [1.0, 1.0, 1.0])]

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = scale

    if otype == "pedestal":
        pw, pd, ph = [float(v) for v in obj_spec.get("size", [0.45, 0.45, 0.90])]
        create_mesh_object(
            scene, f"{name}_plinth", bm_box(pw, pd, ph, center_z=ph * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_cap", bm_box(pw * 1.08, pd * 1.08, 0.04, center_z=ph + 0.02),
            parent=root, smooth=False, role=role, registry=registry,
        )
    elif otype == "table":
        tw, td, th = [float(v) for v in obj_spec.get("size", [1.5, 0.85, 0.76])]
        create_mesh_object(
            scene, f"{name}_top", bm_box(tw, td, 0.05, center_z=th - 0.025),
            parent=root, smooth=False, role=role, registry=registry,
        )
        for sx in (-1, 1):
            for sy in (-1, 1):
                create_mesh_object(
                    scene, f"{name}_leg_{sx}_{sy}", bm_box(0.06, 0.06, th - 0.05),
                    location=(sx * (tw * 0.5 - 0.08), sy * (td * 0.5 - 0.08), (th - 0.05) * 0.5),
                    parent=root, smooth=False, role=role, registry=registry,
                )
    elif otype == "chair":
        cw, cd, sh = [float(v) for v in obj_spec.get("size", [0.46, 0.46, 0.46])]
        create_mesh_object(
            scene, f"{name}_seat", bm_box(cw, cd, 0.045, center_z=sh - 0.0225),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_back", bm_box(cw, 0.045, 0.46),
            location=(0.0, cd * 0.5 - 0.0225, sh + 0.23),
            parent=root, smooth=False, role=role, registry=registry,
        )
        for sx in (-1, 1):
            for sy in (-1, 1):
                create_mesh_object(
                    scene, f"{name}_leg_{sx}_{sy}", bm_box(0.04, 0.04, sh - 0.045),
                    location=(sx * (cw * 0.5 - 0.04), sy * (cd * 0.5 - 0.04), (sh - 0.045) * 0.5),
                    parent=root, smooth=False, role=role, registry=registry,
                )
    elif otype in ("box", "cube"):
        create_mesh_object(
            scene, f"{name}_mesh", bm_box(size[0], size[1], size[2], center_z=size[2] * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )
    elif otype == "wall":
        ww, wt, wh = [float(v) for v in obj_spec.get("size", [4.0, 0.2, 3.0])]
        create_mesh_object(
            scene, f"{name}_mesh", bm_box(ww, wt, wh, center_z=wh * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )
    elif otype in ("plane", "floor"):
        pw, pd = float(size[0]), float(size[1])
        bm = bmesh.new()
        bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
        bmesh.ops.scale(bm, vec=(pw, pd, 1.0), verts=bm.verts)
        create_mesh_object(
            scene, f"{name}_mesh", bm, parent=root, smooth=False, role=role, registry=registry,
        )
    elif otype == "cylinder":
        r = float(obj_spec.get("radius", size[0] * 0.5))
        h = float(obj_spec.get("height", size[2]))
        create_mesh_object(
            scene, f"{name}_mesh", bm_cylinder(r, r, h, segments=28, center_z=h * 0.5),
            parent=root, smooth=True, role=role, registry=registry,
        )
    elif otype == "pillar":
        r = float(obj_spec.get("radius", 0.25))
        h = float(obj_spec.get("height", 3.0))
        create_mesh_object(
            scene, f"{name}_shaft", bm_cylinder(r, r * 0.92, h - 0.3, segments=20, center_z=h * 0.5),
            parent=root, smooth=True, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_base", bm_box(r * 2.5, r * 2.5, 0.15, center_z=0.075),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_cap", bm_box(r * 2.5, r * 2.5, 0.15, center_z=h - 0.075),
            parent=root, smooth=False, role=role, registry=registry,
        )
    elif otype == "sphere":
        r = float(obj_spec.get("radius", size[0] * 0.5))
        create_mesh_object(
            scene, f"{name}_mesh", bm_sphere(r, r, r),
            location=(0.0, 0.0, r), parent=root, smooth=True, role=role, registry=registry,
        )
    elif otype == "arch":
        aw, at, ah = [float(v) for v in obj_spec.get("size", [2.4, 0.4, 3.0])]
        col_w = aw * 0.2
        clear_h = ah - col_w * 2.0
        create_mesh_object(
            scene, f"{name}_colL", bm_box(col_w, at, clear_h),
            location=(-aw * 0.5 + col_w * 0.5, 0.0, clear_h * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_colR", bm_box(col_w, at, clear_h),
            location=(aw * 0.5 - col_w * 0.5, 0.0, clear_h * 0.5),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_lintel", bm_box(aw, at, col_w * 1.4),
            location=(0.0, 0.0, ah - col_w * 0.7),
            parent=root, smooth=False, role=role, registry=registry,
        )
    elif otype == "stairs":
        steps = int(obj_spec.get("steps", 8))
        sw, sd, sh = [float(v) for v in obj_spec.get("size", [1.4, 2.4, 1.6])]
        step_d = sd / max(1, steps)
        step_h = sh / max(1, steps)
        for i in range(steps):
            h_i = step_h * (i + 1)
            create_mesh_object(
                scene, f"{name}_step_{i}", bm_box(sw, step_d, h_i),
                location=(0.0, -sd * 0.5 + step_d * (i + 0.5), h_i * 0.5),
                parent=root, smooth=False, role=role, registry=registry,
            )
    elif otype == "car":
        create_mesh_object(
            scene, f"{name}_chassis", bm_box(1.85, 4.4, 0.65, center_z=0.52),
            parent=root, smooth=False, role=role, registry=registry,
        )
        create_mesh_object(
            scene, f"{name}_cabin", bm_box(1.55, 2.1, 0.55, center_z=1.10),
            location=(0.0, 0.15, 0.0), parent=root, smooth=False, role=role, registry=registry,
        )
        for sx in (-0.88, 0.88):
            for sy in (-1.35, 1.35):
                create_mesh_object(
                    scene, f"{name}_wheel_{sx}_{sy}", bm_cylinder(0.34, 0.34, 0.24, segments=20),
                    location=(sx, sy, 0.34), rotation_deg=(0.0, 90.0, 0.0),
                    parent=root, smooth=True, role=role, registry=registry,
                )
    return root


def import_external_asset(
    scene: bpy.types.Scene,
    name: str,
    otype: str,
    obj_spec: dict[str, Any],
    spec_dir: Path,
    role: str,
    registry: list[tuple[bpy.types.Object, str]],
) -> bpy.types.Object:
    raw_path = Path(obj_spec["path"])
    asset_path = raw_path if raw_path.is_absolute() else (spec_dir / raw_path).resolve()
    before = set(bpy.data.objects)

    if otype == "import_glb":
        bpy.ops.wm.gltf_import(filepath=str(asset_path))
    elif otype == "import_obj":
        bpy.ops.wm.obj_import(filepath=str(asset_path))
    elif otype == "import_fbx":
        bpy.ops.import_scene.fbx(filepath=str(asset_path))

    imported = [o for o in bpy.data.objects if o not in before]
    loc = tuple(float(v) for v in obj_spec.get("location", [0.0, 0.0, 0.0]))
    rot = tuple(float(v) for v in obj_spec.get("rotation_deg", [0.0, 0.0, 0.0]))
    scale = tuple(float(v) for v in obj_spec.get("scale", [1.0, 1.0, 1.0]))

    root = create_empty(scene, name, loc)
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = scale

    for o in imported:
        if o.parent is None:
            o.parent = root
        if o.type == "MESH":
            o.color = ROLE_CLAY_COLOR.get(role, ROLE_CLAY_COLOR["prop"])
            registry.append((o, role))
    return root


def build_camera_and_rig(
    scene: bpy.types.Scene,
    cam_spec: dict[str, Any],
    frame_end: int,
) -> tuple[bpy.types.Object, bpy.types.Object]:
    cam_loc = Vector(cam_spec.get("location", [0.0, -4.0, 1.5]))
    look_at = Vector(cam_spec.get("look_at", [0.0, 0.0, 1.1]))

    target = create_empty(scene, "CamTarget", tuple(look_at))
    cam_data = bpy.data.cameras.new("PrevisCamera")
    cam_data.lens = float(cam_spec.get("lens_mm", 35.0))
    cam_data.sensor_width = float(cam_spec.get("sensor_width", 36.0))
    cam_data.clip_start = 0.05
    cam_data.clip_end = 250.0

    cam = bpy.data.objects.new("PrevisCamera", cam_data)
    cam.location = cam_loc
    scene.collection.objects.link(cam)
    scene.camera = cam

    track = cam.constraints.new(type="TRACK_TO")
    track.target = target
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    move = cam_spec.get("move", "static")
    dist = max(0.5, float(cam_spec.get("move_amount", 1.2)))

    if frame_end > 1 and move != "static":
        fwd = (look_at - cam_loc).normalized()
        right = fwd.cross(Vector((0.0, 0.0, 1.0)))
        right = right.normalized() if right.length > 1e-4 else Vector((1.0, 0.0, 0.0))

        def kf_cam(frame: int, loc_v: Vector, tgt_v: Vector | None = None, lens: float | None = None) -> None:
            cam.location = loc_v
            cam.keyframe_insert(data_path="location", frame=frame)
            if tgt_v is not None:
                target.location = tgt_v
                target.keyframe_insert(data_path="location", frame=frame)
            if lens is not None:
                cam_data.lens = lens
                cam_data.keyframe_insert(data_path="lens", frame=frame)

        if move == "dolly_in":
            kf_cam(1, cam_loc)
            kf_cam(frame_end, cam_loc + fwd * min(dist, (look_at - cam_loc).length * 0.65))
        elif move == "dolly_out":
            kf_cam(1, cam_loc)
            kf_cam(frame_end, cam_loc - fwd * dist)
        elif move == "truck_left":
            kf_cam(1, cam_loc, look_at)
            kf_cam(frame_end, cam_loc - right * dist, look_at - right * dist)
        elif move == "truck_right":
            kf_cam(1, cam_loc, look_at)
            kf_cam(frame_end, cam_loc + right * dist, look_at + right * dist)
        elif move == "pan_left":
            kf_cam(1, cam_loc, look_at)
            kf_cam(frame_end, cam_loc, look_at - right * dist)
        elif move == "pan_right":
            kf_cam(1, cam_loc, look_at)
            kf_cam(frame_end, cam_loc, look_at + right * dist)
        elif move == "tilt_up":
            kf_cam(1, cam_loc, look_at)
            kf_cam(frame_end, cam_loc, look_at + Vector((0.0, 0.0, dist)))
        elif move == "tilt_down":
            kf_cam(1, cam_loc, look_at)
            kf_cam(frame_end, cam_loc, look_at - Vector((0.0, 0.0, dist)))
        elif move == "crane_up":
            kf_cam(1, cam_loc)
            kf_cam(frame_end, cam_loc + Vector((0.0, 0.0, dist)))
        elif move == "crane_down":
            kf_cam(1, cam_loc)
            kf_cam(frame_end, cam_loc - Vector((0.0, 0.0, min(dist, max(0.2, cam_loc.z - 0.25)))))
        elif move == "orbit":
            angle_deg = float(cam_spec.get("orbit_deg", 35.0))
            steps = max(4, min(12, frame_end // 4))
            rel = cam_loc - look_at
            for s in range(steps + 1):
                t = s / steps
                fr = 1 + int(round(t * (frame_end - 1)))
                rot_m = Matrix.Rotation(math.radians(angle_deg * t), 4, "Z")
                kf_cam(fr, look_at + (rot_m @ rel))
        elif move == "custom_keyframes":
            for item in cam_spec.get("keyframes", []):
                fr = int(item.get("frame", 1))
                loc_i = Vector(item.get("location", list(cam_loc)))
                tgt_i = Vector(item.get("look_at", list(look_at)))
                lens_i = float(item["lens_mm"]) if "lens_mm" in item else None
                kf_cam(fr, loc_i, tgt_i, lens_i)

    return cam, target


def clamp_light_to_rooms(loc: Vector, rooms: list[tuple[Vector, Vector]]) -> Vector:
    """Keep preset lights inside enclosed room bounds so walls never block them."""
    out = loc.copy()
    for center, size in rooms:
        hx, hy, hz = size.x * 0.5 - 0.35, size.y * 0.5 - 0.35, size.z - 0.25
        if (
            abs(out.x - center.x) < size.x * 0.5 + 1.5
            and abs(out.y - center.y) < size.y * 0.5 + 1.5
        ):
            out.x = max(center.x - hx, min(center.x + hx, out.x))
            out.y = max(center.y - hy, min(center.y + hy, out.y))
            out.z = max(center.z + 0.35, min(center.z + hz, out.z))
    return out


def add_area_light(
    scene: bpy.types.Scene,
    name: str,
    location: Vector,
    target_pt: Vector,
    energy: float,
    size: float,
    color: tuple[float, float, float] = (1.0, 1.0, 1.0),
    rooms: list[tuple[Vector, Vector]] | None = None,
) -> bpy.types.Object:
    if rooms:
        location = clamp_light_to_rooms(location, rooms)
    ldata = bpy.data.lights.new(name, type="AREA")
    ldata.energy = energy
    ldata.size = size
    ldata.color = color
    lobj = bpy.data.objects.new(name, ldata)
    lobj.location = location
    direction = target_pt - location
    if direction.length > 1e-4:
        lobj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(lobj)
    return lobj


def build_lighting(
    scene: bpy.types.Scene,
    light_spec: dict[str, Any],
    cam_loc: Vector,
    look_at: Vector,
    rooms: list[tuple[Vector, Vector]] | None = None,
) -> None:
    explicit = light_spec.get("lights")
    if isinstance(explicit, list) and explicit:
        for i, item in enumerate(explicit):
            ltype = item.get("type", "AREA")
            ldata = bpy.data.lights.new(f"Light_{i}", type=ltype)
            ldata.energy = float(item.get("energy", 300.0))
            if hasattr(ldata, "size"):
                ldata.size = float(item.get("size", 1.2))
            ldata.color = tuple(float(c) for c in item.get("color", [1.0, 1.0, 1.0]))
            lobj = bpy.data.objects.new(f"Light_{i}", ldata)
            lobj.location = Vector(item.get("location", [2.0, -2.0, 3.0]))
            tgt = Vector(item.get("look_at", list(look_at)))
            d = tgt - lobj.location
            if d.length > 1e-4:
                lobj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
            scene.collection.objects.link(lobj)
        return

    preset = light_spec.get("preset", "three_point")
    fwd = (look_at - cam_loc).normalized()
    right = fwd.cross(Vector((0.0, 0.0, 1.0)))
    right = right.normalized() if right.length > 1e-4 else Vector((1.0, 0.0, 0.0))
    span = max(0.8, min(4.5, (look_at - cam_loc).length * 0.85))
    e_scale = max(0.20, (span / 2.5) ** 2)

    if preset == "dramatic_side":
        add_area_light(scene, "KeyLight", look_at + right * span + Vector((0, -0.4 * span, 0.8 * span)), look_at, 360.0 * e_scale, 0.9, rooms=rooms)
        add_area_light(scene, "RimLight", look_at - right * 0.7 * span + fwd * span + Vector((0, 0, 0.9 * span)), look_at, 220.0 * e_scale, 0.6, rooms=rooms)
        add_area_light(scene, "FillLight", look_at - right * span - fwd * span + Vector((0, 0, 0.4 * span)), look_at, 40.0 * e_scale, 2.0, rooms=rooms)
    elif preset == "backlit_rim":
        add_area_light(scene, "BackRim", look_at + fwd * span + Vector((0, 0, 0.8 * span)), look_at, 520.0 * e_scale, 1.2, rooms=rooms)
        add_area_light(scene, "SoftFill", cam_loc + Vector((0, 0, 0.6)), look_at, 75.0 * e_scale, 2.5, rooms=rooms)
    elif preset == "overhead_noir":
        add_area_light(scene, "TopSpot", look_at + Vector((0.2, -0.2, span * 1.1)), look_at, 420.0 * e_scale, 0.55, rooms=rooms)
        add_area_light(scene, "EdgeRim", look_at + fwd * span * 0.9 + right * 0.6 * span + Vector((0, 0, 0.5)), look_at, 160.0 * e_scale, 0.6, rooms=rooms)
    elif preset == "soft_daylight":
        add_area_light(scene, "WindowKey", look_at + right * span * 1.1 + Vector((0, 0, 0.9 * span)), look_at, 400.0 * e_scale, 2.4, rooms=rooms)
        add_area_light(scene, "BounceFill", look_at - right * span - fwd * 0.5 * span + Vector((0, 0, 0.3 * span)), look_at, 150.0 * e_scale, 2.8, rooms=rooms)
    else:  # three_point / luxury_studio
        add_area_light(scene, "KeyLight", look_at + right * span - fwd * 0.7 * span + Vector((0, 0, 0.8 * span)), look_at, 320.0 * e_scale, 1.2, rooms=rooms)
        add_area_light(scene, "FillLight", look_at - right * span - fwd * 0.8 * span + Vector((0, 0, 0.4 * span)), look_at, 120.0 * e_scale, 2.2, rooms=rooms)
        add_area_light(scene, "RimLight", look_at + fwd * span - right * 0.4 * span + Vector((0, 0, 0.9 * span)), look_at, 240.0 * e_scale, 0.8, rooms=rooms)


def clear_compositor_effects(scene: bpy.types.Scene) -> None:
    while len(scene.compositor_effects) > 0:
        scene.compositor_effects.remove(scene.compositor_effects[0])


def compute_depth_bounds(
    scene: bpy.types.Scene,
    cam: bpy.types.Object,
    registry: list[tuple[bpy.types.Object, str]],
) -> tuple[float, float]:
    cam_inv = cam.matrix_world.inverted()
    hero_dists: list[float] = []
    all_dists: list[float] = []
    for obj, role in registry:
        if obj.type != "MESH" or obj.hide_render:
            continue
        mw = obj.matrix_world
        for corner in obj.bound_box:
            local_pt = cam_inv @ (mw @ Vector(corner))
            z_dist = -local_pt.z
            if z_dist > 0.05:
                all_dists.append(z_dist)
                if role in ("hero", "prop"):
                    hero_dists.append(z_dist)
    if not all_dists:
        return 0.5, 12.0
    near_raw = min(hero_dists) if hero_dists else min(all_dists)
    far_raw = max(all_dists)
    if hero_dists:
        hero_far = max(hero_dists)
        far_raw = min(far_raw, hero_far * 2.15 + 0.35)
    near = max(0.05, near_raw * 0.92)
    far = max(near + 0.5, far_raw * 1.05)
    return near, far


def configure_freestyle(
    scene: bpy.types.Scene,
    line_rgb: tuple[float, float, float],
    thickness: float,
    crease_deg: float,
) -> None:
    scene.render.use_freestyle = True
    vl = scene.view_layers[0]
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    fs.crease_angle = math.radians(crease_deg)
    while len(fs.linesets) > 0:
        fs.linesets.remove(fs.linesets[0])
    ls = fs.linesets.new("PrevisLines")
    ls.select_by_visibility = True
    ls.select_by_edge_types = True
    ls.select_silhouette = True
    ls.select_contour = True
    ls.select_external_contour = True
    ls.select_border = True
    ls.select_crease = True
    ls.select_material_boundary = True
    ls.linestyle.color = line_rgb
    ls.linestyle.thickness = thickness


def setup_pass_state(
    scene: bpy.types.Scene,
    pass_name: str,
    spec: dict[str, Any],
    cam: bpy.types.Object,
    registry: list[tuple[bpy.types.Object, str]],
    mats: dict[str, bpy.types.Material],
) -> None:
    clear_compositor_effects(scene)
    vl = scene.view_layers[0]
    vl.use_pass_mist = False
    ensure_world(scene).mist_settings.use_mist = False
    scene.render.use_freestyle = False
    scene.render.image_settings.media_type = "IMAGE"
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"

    res_scale = scene.render.resolution_y * (scene.render.resolution_percentage / 100.0) / 1080.0
    base_thick = float(spec.get("line_thickness", 2.5))
    thickness = max(2.0, base_thick * max(0.85, res_scale))
    crease_deg = float(spec.get("crease_angle_deg", 134.0))

    if pass_name == "outline":
        scene.render.engine = "BLENDER_EEVEE"
        scene.eevee.taa_render_samples = 4
        set_view_transform(scene, "Standard")
        set_world_color(scene, (1.0, 1.0, 1.0), 1.0)
        for obj, _role in registry:
            assign_material(obj, mats["white_em"])
        configure_freestyle(scene, (0.0, 0.0, 0.0), thickness, crease_deg)

    elif pass_name == "canny":
        scene.render.engine = "BLENDER_EEVEE"
        scene.eevee.taa_render_samples = 4
        set_view_transform(scene, "Standard")
        set_world_color(scene, (0.0, 0.0, 0.0), 1.0)
        for obj, _role in registry:
            assign_material(obj, mats["black_em"])
        configure_freestyle(scene, (1.0, 1.0, 1.0), thickness, crease_deg)

    elif pass_name == "clay":
        scene.render.engine = "BLENDER_EEVEE"
        scene.eevee.use_raytracing = False
        scene.eevee.taa_render_samples = 32
        if hasattr(scene.eevee, "shadow_ray_count"):
            scene.eevee.shadow_ray_count = 3
        set_view_transform(scene, "AgX")
        set_world_color(scene, (0.05, 0.05, 0.06), 0.7)
        for obj, role in registry:
            assign_material(obj, mats[f"clay_{role}"])

    elif pass_name == "silhouette":
        scene.render.engine = "BLENDER_EEVEE"
        scene.eevee.taa_render_samples = 4
        set_view_transform(scene, "Standard")
        set_world_color(scene, (0.94, 0.94, 0.94), 1.0)
        for obj, role in registry:
            assign_material(obj, mats[f"sil_{role}"])

    elif pass_name == "depth":
        scene.render.engine = "BLENDER_EEVEE"
        scene.eevee.taa_render_samples = 1
        set_view_transform(scene, "Standard")
        set_world_color(scene, (0.0, 0.0, 0.0), 1.0)
        for obj, _role in registry:
            assign_material(obj, mats["clay_prop"])

        near, far = compute_depth_bounds(scene, cam, registry)
        if "depth_near" in spec:
            near = float(spec["depth_near"])
        if "depth_far" in spec:
            far = max(near + 0.2, float(spec["depth_far"]))

        world = ensure_world(scene)
        world.mist_settings.use_mist = True
        world.mist_settings.start = near
        world.mist_settings.depth = far - near
        world.mist_settings.falloff = "LINEAR"
        vl.use_pass_mist = True

        nt = bpy.data.node_groups.get("PrevisDepthTree") or bpy.data.node_groups.new(
            "PrevisDepthTree", "CompositorNodeTree"
        )
        nt.nodes.clear()
        if len(nt.interface.items_tree) == 0:
            nt.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = nt.nodes.new("CompositorNodeRLayers")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.clamp = True
        mr.inputs["From Min"].default_value = 0.0
        mr.inputs["From Max"].default_value = 1.0
        mr.inputs["To Min"].default_value = 1.0
        mr.inputs["To Max"].default_value = 0.0
        pw = nt.nodes.new("ShaderNodeMath")
        pw.operation = "POWER"
        pw.use_clamp = True
        pw.inputs[1].default_value = 2.2
        out = nt.nodes.new("NodeGroupOutput")
        nt.links.new(rl.outputs["Mist"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], pw.inputs[0])
        nt.links.new(pw.outputs["Value"], out.inputs["Image"])

        fx = scene.compositor_effects.new("DepthPass")
        fx.node_group = nt
        fx.enable_for_render = True


def render_single_frame(scene: bpy.types.Scene, frame: int, out_path: Path) -> str:
    scene.frame_set(frame)
    scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)
    return str(out_path)


def main() -> None:
    spec_path, out_dir, options = parse_cli_args()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    spec_dir = Path(options.get("spec_dir", spec_path.parent))
    passes: list[str] = options["passes"]
    draft: bool = bool(options.get("draft", False))

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    aspect = spec.get("aspect", "16:9")
    if isinstance(aspect, str):
        w, h = ASPECT_PRESETS[aspect]
    else:
        w, h = int(aspect[0]), int(aspect[1])

    scene.render.resolution_x = w & ~1
    scene.render.resolution_y = h & ~1
    scene.render.resolution_percentage = 50 if draft else 100

    fps = int(round(float(spec.get("fps", 24))))
    duration_s = float(spec.get("duration_s", 3.0))
    frame_end = max(1, int(round(fps * duration_s))) if ("keyframes" in passes or "animatic" in passes or spec.get("camera", {}).get("move", "static") != "static") else 1
    still_frame = max(1, min(frame_end, int(spec.get("still_frame", 1))))

    scene.render.fps = fps
    scene.frame_start = 1
    scene.frame_end = frame_end

    cam_spec = spec.get("camera", {})
    cam_loc = Vector(cam_spec.get("location", [0.0, -4.0, 1.5]))
    look_at = Vector(cam_spec.get("look_at", [0.0, 0.0, 1.1]))
    cam, _target = build_camera_and_rig(scene, cam_spec, frame_end)

    registry: list[tuple[bpy.types.Object, str]] = []
    rooms: list[tuple[Vector, Vector]] = []
    warnings: list[str] = []

    for idx, obj_spec in enumerate(spec.get("objects", [])):
        otype = obj_spec["type"]
        name = obj_spec.get("name", f"{otype}_{idx:02d}")
        default_role = "set" if otype in ("room", "wall", "doorway", "window_wall", "plane", "floor", "arch", "pillar", "stairs") else "prop"
        role = obj_spec.get("role", default_role)
        if role not in ("hero", "prop", "set"):
            role = "prop"

        if otype == "mannequin":
            root = build_mannequin(scene, name, obj_spec, role, registry)
        elif otype == "bottle":
            root = build_bottle(scene, name, obj_spec, role, registry)
        elif otype == "watch":
            root = build_watch(scene, name, obj_spec, role, registry)
        elif otype == "ring":
            root = build_ring(scene, name, obj_spec, role, registry)
        elif otype == "room":
            root = build_room(scene, name, obj_spec, role, registry, cam_loc)
            rooms.append((
                Vector(obj_spec.get("location", [0.0, 0.0, 0.0])),
                Vector(obj_spec.get("size", [6.0, 6.0, 3.0])),
            ))
        elif otype == "window_wall":
            root = build_window_wall(scene, name, obj_spec, role, registry)
        elif otype == "doorway":
            root = build_doorway(scene, name, obj_spec, role, registry)
        elif otype.startswith("import_"):
            root = import_external_asset(scene, name, otype, obj_spec, spec_dir, role, registry)
        else:
            root = build_furniture_or_prop(scene, name, otype, obj_spec, role, registry)

        anim = obj_spec.get("animate")
        if isinstance(anim, dict) and frame_end > 1:
            root.keyframe_insert(data_path="location", frame=1)
            root.keyframe_insert(data_path="rotation_euler", frame=1)
            if "end_location" in anim:
                root.location = tuple(float(v) for v in anim["end_location"])
            if "end_rotation_deg" in anim:
                root.rotation_euler = tuple(math.radians(float(v)) for v in anim["end_rotation_deg"])
            root.keyframe_insert(data_path="location", frame=frame_end)
            root.keyframe_insert(data_path="rotation_euler", frame=frame_end)

    if not registry:
        warnings.append("Scene has no mesh objects; added default reference cube.")
        build_furniture_or_prop(scene, "DefaultCube", "cube", {"location": [0, 0, 0]}, "hero", registry)

    build_lighting(scene, spec.get("lighting", {}), cam_loc, look_at, rooms=rooms)

    mats = {
        "white_em": make_emission_material("PrevisWhiteEm", (1.0, 1.0, 1.0)),
        "black_em": make_emission_material("PrevisBlackEm", (0.0, 0.0, 0.0)),
        "clay_hero": make_clay_material("PrevisClayHero", ROLE_CLAY_COLOR["hero"], 0.65),
        "clay_prop": make_clay_material("PrevisClayProp", ROLE_CLAY_COLOR["prop"], 0.72),
        "clay_set": make_clay_material("PrevisClaySet", ROLE_CLAY_COLOR["set"], 0.86),
        "sil_hero": make_emission_material("PrevisSilHero", (ROLE_SILHOUETTE_GRAY["hero"],) * 3),
        "sil_prop": make_emission_material("PrevisSilProp", (ROLE_SILHOUETTE_GRAY["prop"],) * 3),
        "sil_set": make_emission_material("PrevisSilSet", (ROLE_SILHOUETTE_GRAY["set"],) * 3),
    }

    outputs: dict[str, str] = {}
    out_dir.mkdir(parents=True, exist_ok=True)

    for p in passes:
        if p in ("outline", "canny", "clay", "depth", "silhouette"):
            setup_pass_state(scene, p, spec, cam, registry, mats)
            outputs[p] = render_single_frame(scene, still_frame, out_dir / f"{p}.png")
        elif p == "keyframes":
            kf_style = spec.get("keyframe_style", "outline")
            if kf_style not in ("outline", "canny", "clay", "depth", "silhouette"):
                kf_style = "outline"
            setup_pass_state(scene, kf_style, spec, cam, registry, mats)
            mid = max(1, (1 + frame_end) // 2)
            triplets = [
                ("keyframe_start", 1, out_dir / "keyframe_01_start.png"),
                ("keyframe_mid", mid, out_dir / "keyframe_02_mid.png"),
                ("keyframe_end", frame_end, out_dir / "keyframe_03_end.png"),
            ]
            for key, fr, path in triplets:
                outputs[key] = render_single_frame(scene, fr, path)
        elif p == "animatic":
            anim_style = spec.get("animatic_style", "workbench")
            clear_compositor_effects(scene)
            ensure_world(scene).mist_settings.use_mist = False
            scene.view_layers[0].use_pass_mist = False
            if anim_style == "outline":
                setup_pass_state(scene, "outline", spec, cam, registry, mats)
            elif anim_style == "clay":
                setup_pass_state(scene, "clay", spec, cam, registry, mats)
                scene.eevee.taa_render_samples = 4
            else:
                scene.render.use_freestyle = False
                scene.render.engine = "BLENDER_WORKBENCH"
                scene.display.shading.light = "STUDIO"
                scene.display.shading.color_type = "OBJECT"
                scene.display.shading.show_cavity = True
                scene.display.shading.show_shadows = True
                set_view_transform(scene, "Standard")

            mp4_path = out_dir / "animatic.mp4"
            scene.render.image_settings.media_type = "VIDEO"
            scene.render.image_settings.file_format = "FFMPEG"
            scene.render.ffmpeg.format = "MPEG4"
            scene.render.ffmpeg.codec = "H264"
            scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
            scene.render.filepath = str(mp4_path)
            bpy.ops.render.render(animation=True)
            outputs["animatic"] = str(mp4_path)

    report = {
        "status": "ok",
        "blender_version": bpy.app.version_string,
        "resolution": [
            int(scene.render.resolution_x * scene.render.resolution_percentage / 100),
            int(scene.render.resolution_y * scene.render.resolution_percentage / 100),
        ],
        "frames": frame_end,
        "fps": fps,
        "outputs": outputs,
        "warnings": warnings,
    }
    print("PREVIS_JSON:" + json.dumps(report))


if __name__ == "__main__":
    main()
