#!/usr/bin/env python3
"""Blender 5.3.1 pre-vis for RED Shot 14 (Wedding at Hal's SE corner facing West)."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import bmesh
import bpy

PREVIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PREVIS_DIR))
import build_red_previs as bp


def add_cone_pillar(scene, name, loc_xy, mats, reg):
    px, py = loc_xy
    bp.create_mesh_obj(
        scene, f"{name}_Base", bp.bm_box(0.54, 0.54, 0.06, (0, 0, 0.03)),
        location=(px, py, 0.14), mat=mats["prop"], role="prop", registry=reg,
    )
    bp.create_mesh_obj(
        scene, f"{name}_Cone", bp.bm_cyl(0.24, 0.08, 1.55, 16, (0, 0, 0.84)),
        location=(px, py, 0.14), smooth=True, mat=mats["prop"], role="prop", registry=reg,
    )


def add_arch_tube(scene, name, y_left, y_right, x_pos, z_base, height, mats, reg):
    bm = bmesh.new()
    segs = 28
    ring_n = 10
    r_tube = 0.065
    yc = 0.5 * (y_left + y_right)
    ry = 0.5 * abs(y_right - y_left)
    rings = []
    for i in range(segs + 1):
        t = math.pi * (i / segs)
        cy = yc - ry * math.cos(t)
        cz = z_base + height * math.sin(t)
        ny = -math.cos(t)
        nz = math.sin(t)
        ring = []
        for j in range(ring_n):
            a = 2.0 * math.pi * (j / ring_n)
            vx = x_pos + r_tube * math.cos(a)
            vy = cy + r_tube * math.sin(a) * ny
            vz = cz + r_tube * math.sin(a) * nz
            ring.append(bm.verts.new((vx, vy, vz)))
        rings.append(ring)
    for i in range(segs):
        r0, r1 = rings[i], rings[i + 1]
        for j in range(ring_n):
            jn = (j + 1) % ring_n
            bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))
    bp.create_mesh_obj(scene, name, bm, smooth=True, mat=mats["paint"], role="prop", registry=reg)


def add_standing_person(scene, name, loc, yaw_deg, height, mat_body, mats, reg, veil=False, helmet=False):
    root = bp.make_empty(scene, f"{name}_Root", loc, (0.0, 0.0, yaw_deg))
    s = height / 1.75
    for sx in (-0.10 * s, 0.10 * s):
        bp.create_mesh_obj(
            scene, f"{name}_Leg_{sx:.2f}", bp.bm_cyl(0.065 * s, 0.055 * s, 0.84 * s, 10, (sx, 0, 0.42 * s)),
            parent=root, smooth=True, mat=mat_body, role="hero", registry=reg,
        )
    bp.create_mesh_obj(
        scene, f"{name}_Torso", bp.bm_box(0.38 * s, 0.22 * s, 0.52 * s, (0, 0, 1.10 * s)),
        parent=root, mat=mat_body, role="hero", registry=reg,
    )
    bp.create_mesh_obj(
        scene, f"{name}_Head", bp.bm_sphere(0.11 * s, 0.125 * s, 0.13 * s),
        location=(0, 0, 1.55 * s), parent=root, smooth=True, mat=mats["hero"], role="hero", registry=reg,
    )
    bp.create_mesh_obj(
        scene, f"{name}_Nose", bp.bm_box(0.03 * s, 0.06 * s, 0.05 * s, (0, 0.13 * s, 1.54 * s)),
        parent=root, mat=mats["hero"], role="hero", registry=reg,
    )
    if helmet:
        bp.create_mesh_obj(
            scene, f"{name}_Helmet", bp.bm_sphere(0.14 * s, 0.15 * s, 0.15 * s),
            location=(0, 0, 1.57 * s), parent=root, smooth=True, mat=mats["paint"], role="hero", registry=reg,
        )
    if veil:
        bp.create_mesh_obj(
            scene, f"{name}_Veil", bp.bm_box(0.12 * s, 0.42 * s, 0.12 * s, (0.0, -0.24 * s, 1.54 * s)),
            rotation_deg=(-12.0, 0.0, 0.0), parent=root, mat=mats["paint"], role="prop", registry=reg,
        )


def build_continuous_sidewalks(scene, mats, reg):
    reg[:] = [(o, m) for (o, m) in reg if not o.name.startswith("Curb_")]
    for o in list(bpy.data.objects):
        if o.name.startswith("Curb_"):
            bpy.data.objects.remove(o, do_unlink=True)

    bp.create_mesh_obj(scene, "SW_SE_NS", bp.bm_box(3.4, 30.0, 0.14, (5.5, -18.8, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_SE_EW", bp.bm_box(18.0, 3.4, 0.14, (12.8, -5.5, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_SW_NS", bp.bm_box(3.4, 30.0, 0.14, (-5.5, -18.8, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_SW_EW", bp.bm_box(18.0, 3.4, 0.14, (-12.8, -5.5, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_NW_NS", bp.bm_box(3.4, 30.0, 0.14, (-5.5, 18.8, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_NW_EW", bp.bm_box(18.0, 3.4, 0.14, (-12.8, 5.5, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_NE_NS", bp.bm_box(3.4, 30.0, 0.14, (5.5, 18.8, 0.07)), mat=mats["curb"], role="set", registry=reg)
    bp.create_mesh_obj(scene, "SW_NE_EW", bp.bm_box(18.0, 3.4, 0.14, (12.8, 5.5, 0.07)), mat=mats["curb"], role="set", registry=reg)


def main() -> int:
    argv = sys.argv
    idx = len(argv) - 1 - argv[::-1].index("--") if "--" in argv else 0
    extra = argv[idx + 1:] if "--" in argv else []
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", required=True)
    p.add_argument("--draft", action="store_true")
    args, _ = p.parse_known_args(extra)

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    scene = bp.clear_scene()
    bp.set_resolution(scene, args.draft)
    mats = bp.create_materials()
    world = bp.build_mojave_world(scene, mats, signal_mode="red", include_house=False)
    reg = world["reg"]
    build_continuous_sidewalks(scene, mats, reg)

    reg[:] = [(o, m) for (o, m) in reg if not o.name.startswith(("HalCar_Driver", "JuneCar_Driver"))]
    for o in list(bpy.data.objects):
        if o.name.startswith(("HalCar_Driver", "JuneCar_Driver")):
            bpy.data.objects.remove(o, do_unlink=True)

    # Park HalCar cleanly along SE sidewalk edge ahead/right of wedding arch behind StopLine_Hal (Y=-8.5)
    world["hal_car"].location = (2.15, -10.55, 0.0)
    world["hal_car"].rotation_euler = (0.0, 0.0, 0.0)

    # Wedding arch & 3 figures on SE concrete sidewalk cleanly LEFT of HalCar (separated cleanly!)
    arch_x = 5.45
    y_l, y_r = -15.30, -12.60
    add_cone_pillar(scene, "ArchConeL", (arch_x, y_l), mats, reg)
    add_cone_pillar(scene, "ArchConeR", (arch_x, y_r), mats, reg)
    add_arch_tube(scene, "ArchTube", y_l, y_r, arch_x, 1.65, 1.15, mats, reg)

    add_standing_person(scene, "HalGroom", (arch_x, -14.55, 0.14), 0.0, 1.78, mats["hero"], mats, reg)
    add_standing_person(scene, "Officiant", (arch_x - 0.55, -13.95, 0.14), -90.0, 1.72, mats["prop"], mats, reg, helmet=True)
    add_standing_person(scene, "JuneBride", (arch_x, -13.35, 0.14), 180.0, 1.66, mats["hero_dark"], mats, reg, veil=True)

    # Main Wedding Camera: Couple & arch cleanly in LEFT half, Hal's Fiat + stop line cleanly in RIGHT mid-ground, SW Signal_June upper-right!
    cam = bp.add_camera(scene, "Cam_14_Wedding")
    bp.aim_camera(cam, location=(12.2, -14.2, 1.65), look_at=(0.2, -10.3, 1.50), lens_mm=30.0)

    bp.add_sun_light(scene, "GoldenSun", (-0.9, -0.3, 0.25), energy=3.8)
    bp.add_area_light(scene, "SkyFill", (8.0, -10.0, 8.0), (2.0, -10.0, 1.2), energy=180.0, size=10.0)

    bp.render_outline_pass(scene, out_dir / "outline.png", reg, mats["white_flat"], args.draft)
    bp.render_clay_pass(scene, out_dir / "clay.png", reg, args.draft, bg_rgb=(0.30, 0.33, 0.38))

    bp.aim_camera(cam, location=(0.0, -5.0, 38.0), look_at=(0.0, -5.0, 0.0), lens_mm=32.0)
    bp.render_clay_pass(scene, out_dir / "top_down.png", reg, args.draft, bg_rgb=(0.24, 0.26, 0.30))

    print("SHOT14_BLENDER_DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
