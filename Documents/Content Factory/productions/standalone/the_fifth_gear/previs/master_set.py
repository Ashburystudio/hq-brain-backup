"""
THE FIFTH GEAR — Lean @angar Elevated Blast-Glass Calibration Bay Master Set (Blender 5.3.1)
Renders clay, outline (Freestyle), and depth (Mist compositor) for 4 locked cameras:
  1. cam_bay_wide_front     (Cole unobstructed head-to-toe inside pad + blast glass + @haru_mech)
  2. cam_bay_over_shoulder  (Cole OTS through panoramic blast glass toward @haru_mech reactor)
  3. cam_bay_cu             (Tight chest/head Kuleshov CU axis for Cole expression keyframes)
  4. cam_hangar_wide        (Wide hangar establishing @haru_mech + Elevated Calibration Bay)
Also composites master_set_contact_sheet.png if PIL is available.
"""
import math
import os
import sys
import bpy
import bmesh
from mathutils import Vector, Euler

# Parse --out-dir from blender_previs.py runner (after "--")
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "master_set")
if "--" in sys.argv:
    args = sys.argv[sys.argv.index("--") + 1:]
    for i, a in enumerate(args):
        if a == "--out-dir" and i + 1 < len(args):
            OUT_DIR = args[i + 1]
os.makedirs(OUT_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_mat(name, base_color=(0.35, 0.36, 0.38, 1.0), metallic=0.1, roughness=0.65,
             emission=None, emission_strength=0.0, alpha=1.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = base_color
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
        if emission is not None and emission_strength > 0:
            bsdf.inputs["Emission Color"].default_value = (*emission[:3], 1.0)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
        if alpha < 1.0 and "Alpha" in bsdf.inputs:
            bsdf.inputs["Alpha"].default_value = alpha
    if alpha < 1.0:
        mat.blend_method = "BLEND" if hasattr(mat, "blend_method") else "HASHED"
    return mat


def add_box(name, size, loc, rot=(0, 0, 0), mat=None, smooth=False, coll=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    obj = bpy.data.objects.new(name, mesh)
    obj.location = loc
    obj.rotation_euler = rot
    obj.scale = size
    if mat:
        obj.data.materials.append(mat)
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj


def add_cyl(name, radius, depth, loc, rot=(0, 0, 0), segs=24, mat=None, smooth=True, coll=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                          radius1=radius, radius2=radius, depth=depth)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    obj = bpy.data.objects.new(name, mesh)
    obj.location = loc
    obj.rotation_euler = rot
    if mat:
        obj.data.materials.append(mat)
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj


def add_sphere(name, radius, loc, scale=(1, 1, 1), mat=None, smooth=True, coll=None):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=radius)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    obj = bpy.data.objects.new(name, mesh)
    obj.location = loc
    obj.scale = scale
    if mat:
        obj.data.materials.append(mat)
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj


def point_camera(cam_obj, target):
    direction = Vector(target) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def build_humanoid_standin(prefix, base_loc, height=1.80, yaw_deg=0.0, mat_body=None, mat_dark=None,
                           mat_head=None, mat_accent=None, coll=None):
    """Simple crisp mannequin with distinct face nose cue & separated limbs."""
    root = bpy.data.objects.new(f"{prefix}_Root", None)
    root.location = base_loc
    root.rotation_euler = (0, 0, math.radians(yaw_deg))
    (coll or bpy.context.scene.collection).objects.link(root)

    s = height / 1.80

    def p(obj):
        obj.parent = root
        return obj

    # Feet / boots
    for side, sx in (("L", 0.115), ("R", -0.115)):
        p(add_box(f"{prefix}_Boot_{side}", (0.10 * s, 0.24 * s, 0.10 * s),
                  (sx * s, -0.04 * s, 0.05 * s), mat=mat_dark, coll=coll))
        p(add_cyl(f"{prefix}_Shin_{side}", 0.058 * s, 0.42 * s,
                  (sx * s, 0.0, 0.30 * s), mat=mat_dark, coll=coll))
        p(add_cyl(f"{prefix}_Thigh_{side}", 0.075 * s, 0.44 * s,
                  (sx * s, 0.0, 0.72 * s), mat=mat_dark, coll=coll))

    # Pelvis / waist
    p(add_box(f"{prefix}_Pelvis", (0.31 * s, 0.19 * s, 0.15 * s),
              (0.0, 0.0, 0.96 * s), mat=mat_dark, coll=coll))
    # Torso (white tank center + open shirt sides)
    p(add_box(f"{prefix}_Torso", (0.33 * s, 0.21 * s, 0.42 * s),
              (0.0, 0.0, 1.24 * s), mat=mat_body, coll=coll))
    if mat_accent:
        # Open charcoal shirt panels flanking tank
        for sx in (0.155, -0.155):
            p(add_box(f"{prefix}_Jacket_{'L' if sx > 0 else 'R'}", (0.09 * s, 0.23 * s, 0.46 * s),
                      (sx * s, 0.01 * s, 1.22 * s), mat=mat_accent, coll=coll))
        # Collarbone dog-tag marker / chest pocket lightstick hint
        p(add_cyl(f"{prefix}_LightstickHint", 0.018 * s, 0.18 * s,
                  (0.11 * s, -0.115 * s, 1.33 * s), rot=(0.15, 0.12, 0),
                  mat=make_mat(f"{prefix}_BlueGlow", (0.2, 0.65, 1.0, 1.0),
                               emission=(0.25, 0.7, 1.0), emission_strength=6.0), coll=coll))

    # Shoulders & arms (slightly away from torso so silhouette reads cleanly)
    for side, sx in (("L", 0.24), ("R", -0.24)):
        ang = math.radians(-10 if sx > 0 else 10)
        p(add_cyl(f"{prefix}_UpperArm_{side}", 0.055 * s, 0.30 * s,
                  (sx * s, 0.0, 1.30 * s), rot=(0, ang, 0), mat=mat_accent or mat_body, coll=coll))
        p(add_cyl(f"{prefix}_Forearm_{side}", 0.044 * s, 0.28 * s,
                  ((sx + (0.04 if sx > 0 else -0.04)) * s, -0.02 * s, 1.05 * s),
                  rot=(0.08, ang * 0.4, 0), mat=mat_head, coll=coll))
        p(add_sphere(f"{prefix}_Hand_{side}", 0.042 * s,
                     ((sx + (0.05 if sx > 0 else -0.05)) * s, -0.04 * s, 0.90 * s),
                     scale=(0.8, 1.0, 1.2), mat=mat_head, coll=coll))

    # Neck & head with nose orientation cue facing -Y
    p(add_cyl(f"{prefix}_Neck", 0.055 * s, 0.11 * s, (0, 0, 1.50 * s), mat=mat_head, coll=coll))
    p(add_sphere(f"{prefix}_Head", 0.115 * s, (0, 0, 1.66 * s), scale=(0.88, 1.02, 1.12),
                 mat=mat_head, coll=coll))
    # Nose / brow facing -Y (toward cam_bay_wide_front)
    p(add_box(f"{prefix}_Nose", (0.028 * s, 0.055 * s, 0.042 * s),
              (0.0, -0.115 * s, 1.65 * s), mat=mat_head, coll=coll))
    p(add_box(f"{prefix}_Brow", (0.14 * s, 0.03 * s, 0.025 * s),
              (0.0, -0.102 * s, 1.70 * s), mat=mat_dark, coll=coll))
    return root


def build_haru_mech_proxy(base_loc, coll):
    """Single-state closed @haru_mech proxy (17.5m tall, pearl-white / charcoal / safety-orange)."""
    mat_white = make_mat("MechWhite", (0.82, 0.84, 0.86, 1.0), metallic=0.25, roughness=0.38)
    mat_char = make_mat("MechCharcoal", (0.14, 0.15, 0.17, 1.0), metallic=0.65, roughness=0.45)
    mat_orange = make_mat("MechOrange", (0.90, 0.34, 0.08, 1.0), metallic=0.2, roughness=0.35)
    mat_core = make_mat("MechCore", (1.0, 0.28, 0.08, 1.0), emission=(1.0, 0.32, 0.10), emission_strength=4.5)

    root = bpy.data.objects.new("HaruMech_Root", None)
    root.location = base_loc
    root.rotation_euler = (0, 0, math.radians(-18.0))  # slight angle toward bay
    coll.objects.link(root)

    def p(obj):
        obj.parent = root
        return obj

    # Legs (wide heroic mecha stance)
    for side, sx in (("L", 2.0), ("R", -2.0)):
        p(add_box(f"Mech_Foot_{side}", (1.8, 3.2, 1.1), (sx, -0.4, 0.55), mat=mat_char, coll=coll))
        p(add_box(f"Mech_Shin_{side}", (1.7, 2.0, 5.2), (sx, 0.1, 3.6),
                  rot=(math.radians(-6), 0, 0), mat=mat_white, coll=coll))
        p(add_box(f"Mech_Knee_{side}", (1.9, 1.1, 1.4), (sx, -0.9, 6.2), mat=mat_orange, coll=coll))
        p(add_box(f"Mech_Thigh_{side}", (1.8, 2.0, 3.4), (sx, 0.0, 7.9), mat=mat_char, coll=coll))

    # Pelvis & torso
    p(add_box("Mech_Pelvis", (4.8, 2.9, 1.8), (0, 0, 9.6), mat=mat_char, coll=coll))
    p(add_box("Mech_Chest", (6.0, 4.0, 4.2), (0, -0.1, 12.6), mat=mat_white, coll=coll))
    # Closed chest reactor core (recessed glow @mob claws from OUTSIDE)
    p(add_cyl("Mech_ChestCore", 0.95, 0.65, (0, -2.15, 12.4), rot=(math.radians(90), 0, 0),
              mat=mat_core, coll=coll))
    p(add_box("Mech_CollarAccent", (4.4, 2.5, 0.8), (0, -0.8, 14.9), mat=mat_orange, coll=coll))

    # Head
    p(add_box("Mech_Head", (2.0, 2.2, 1.9), (0, -0.4, 16.0), mat=mat_white, coll=coll))
    p(add_box("Mech_Visor", (1.6, 0.3, 0.55), (0, -1.5, 16.05), mat=mat_char, coll=coll))

    # Shoulders & arms (folded single-state blade housings on forearms)
    for side, sx in (("L", 4.4), ("R", -4.4)):
        p(add_box(f"Mech_Shoulder_{side}", (2.6, 3.2, 2.4), (sx, 0.0, 14.1), mat=mat_white, coll=coll))
        p(add_box(f"Mech_ShoulderTrim_{side}", (2.8, 1.1, 0.7), (sx, -1.0, 14.9), mat=mat_orange, coll=coll))
        p(add_box(f"Mech_UpperArm_{side}", (1.5, 1.6, 3.2), (sx + (0.2 if sx > 0 else -0.2), 0.1, 11.4),
                  mat=mat_char, coll=coll))
        p(add_box(f"Mech_Forearm_{side}", (1.7, 2.2, 3.6), (sx + (0.3 if sx > 0 else -0.3), -0.6, 8.2),
                  rot=(math.radians(15), 0, 0), mat=mat_white, coll=coll))
        p(add_box(f"Mech_BladeHousing_{side}", (0.45, 0.9, 3.2), (sx + (1.05 if sx > 0 else -1.05), -0.9, 8.2),
                  rot=(math.radians(15), 0, 0), mat=mat_char, coll=coll))
    return root


def build_mob_proxy(base_loc, coll):
    """Armored stowaway alien (@mob) clinging to outside of closed mech chest reactor."""
    mat_mob = make_mat("MobChitin", (0.10, 0.09, 0.12, 1.0), metallic=0.35, roughness=0.35)
    root = bpy.data.objects.new("Mob_Root", None)
    root.location = base_loc
    coll.objects.link(root)

    def p(obj):
        obj.parent = root
        return obj

    p(add_sphere("Mob_Torso", 1.15, (0, 0, 0), scale=(1.0, 0.75, 1.5), mat=mat_mob, coll=coll))
    p(add_sphere("Mob_Head", 0.55, (0, 0.5, 1.45), scale=(0.8, 1.3, 0.8), mat=mat_mob, coll=coll))
    for side, sx in (("L", 1.3), ("R", -1.3)):
        # Bone scythe claws reaching onto reactor core
        p(add_box(f"Mob_ClawArm_{side}", (0.38, 1.9, 0.35), (sx * 0.7, 0.9, 0.7),
                  rot=(0.3, 0, -0.35 if sx > 0 else 0.35), mat=mat_mob, coll=coll))
        p(add_box(f"Mob_Leg_{side}", (0.42, 0.65, 2.2), (sx * 0.75, -0.1, -1.5),
                  rot=(0.35, 0, -0.2 if sx > 0 else 0.2), mat=mat_mob, coll=coll))
    return root


def build_scene():
    clear_scene()
    scene = bpy.context.scene
    coll = scene.collection

    # Materials
    mat_floor = make_mat("HangarFloor", (0.10, 0.11, 0.13, 1.0), metallic=0.35, roughness=0.45)
    mat_steel = make_mat("SteelDark", (0.16, 0.17, 0.19, 1.0), metallic=0.75, roughness=0.42)
    mat_bay_floor = make_mat("BayFloor", (0.14, 0.14, 0.17, 1.0), metallic=0.45, roughness=0.38)
    mat_wall = make_mat("HangarWall", (0.11, 0.12, 0.14, 1.0), metallic=0.3, roughness=0.65)
    mat_strip_warm = make_mat("WarmShaftLight", (1.0, 0.88, 0.74, 1.0),
                              emission=(1.0, 0.86, 0.70), emission_strength=5.5)
    mat_pad_ring = make_mat("PadRingMagenta", (1.0, 0.25, 0.72, 1.0),
                            emission=(1.0, 0.22, 0.70), emission_strength=6.5)
    mat_crimson = make_mat("CrimsonStrobe", (1.0, 0.08, 0.12, 1.0),
                           emission=(1.0, 0.06, 0.10), emission_strength=8.0)
    mat_glass = make_mat("BlastGlass", (0.55, 0.72, 0.85, 1.0), metallic=0.05, roughness=0.06, alpha=0.06)

    # 1. Hangar Shell & Floor (Z=0)
    add_box("HangarFloor", (48, 65, 0.4), (0, 14, -0.2), mat=mat_floor, coll=coll)
    add_box("HangarBackWall", (48, 0.6, 28), (0, 44, 14), mat=mat_wall, coll=coll)
    add_box("HangarLeftWall", (0.6, 65, 28), (-24, 14, 14), mat=mat_wall, coll=coll)
    add_box("HangarRightWall", (0.6, 65, 28), (22, 14, 14), mat=mat_wall, coll=coll)
    add_box("HangarCeiling", (48, 65, 0.6), (0, 14, 28), mat=mat_wall, coll=coll)

    # Floor guide light strips matching ref_angar.png
    for x_s in (-6.5, 6.5):
        for y_s in range(-4, 34, 4):
            add_box(f"FloorLight_{x_s}_{y_s}", (0.35, 1.4, 0.04), (x_s, y_s, 0.02),
                    mat=mat_strip_warm, coll=coll)

    # Right-wall multi-tier catwalks + volumetric light bays
    for y_col in range(-2, 34, 7):
        add_box(f"RightCol_{y_col}", (1.1, 1.1, 27), (16.5, y_col, 13.5), mat=mat_steel, coll=coll)
    for tier_z in (7.5, 13.5, 19.5):
        add_box(f"RightCatwalk_{tier_z}", (4.5, 42, 0.4), (17.5, 16, tier_z), mat=mat_steel, coll=coll)
        for y_lt in range(0, 32, 5):
            add_box(f"RightLightBay_{tier_z}_{y_lt}", (0.3, 2.6, 1.6), (20.8, y_lt, tier_z + 2.2),
                    mat=mat_strip_warm, coll=coll)

    # Left background personnel door (X=-14, Y=28)
    add_box("PersonnelDoorFrame", (3.2, 0.8, 3.8), (-14, 43.3, 1.9), mat=mat_steel, coll=coll)
    add_box("PersonnelDoor", (2.4, 0.5, 3.1), (-14, 43.0, 1.55),
            mat=make_mat("DoorSurface", (0.28, 0.30, 0.32, 1.0), metallic=0.5, roughness=0.5), coll=coll)

    # Steel gantry scaffolding flanking @haru_mech
    for sx in (-3.8, 8.8):
        for sy in (14.5, 21.5):
            add_box(f"GantryPost_{sx}_{sy}", (0.55, 0.55, 19), (sx, sy, 9.5), mat=mat_steel, coll=coll)
        add_box(f"GantryBeamMid_{sx}", (0.45, 7.6, 0.45), (sx, 18.0, 9.5), mat=mat_steel, coll=coll)
        add_box(f"GantryBeamTop_{sx}", (0.45, 7.6, 0.45), (sx, 18.0, 16.5), mat=mat_steel, coll=coll)

    # 2. @haru_mech + @mob outside closed chest reactor core (positioned so upper torso/core/head frame cleanly through bay glass)
    mech_root = build_haru_mech_proxy((1.8, 25.0, -1.2), coll)
    mech_root.scale = (0.78, 0.78, 0.78)
    mob_root = build_mob_proxy((1.2, 22.8, 8.2), coll)
    mob_root.scale = (0.78, 0.78, 0.78)

    # 3. Elevated Blast-Glass Calibration Bay (Z=6.0 floor, 6.5m x 5.5m)
    bay_z = 6.0
    add_box("BayFloor", (6.8, 5.8, 0.45), (0.0, 0.0, bay_z - 0.225), mat=mat_bay_floor, coll=coll)
    add_box("BayCeiling", (6.8, 5.8, 0.35), (0.0, 0.0, bay_z + 4.35), mat=mat_steel, coll=coll)
    # Structural support legs below bay down to hangar floor
    for sx in (-3.1, 3.1):
        for sy in (-2.6, 2.6):
            add_box(f"BaySupport_{sx}_{sy}", (0.45, 0.45, bay_z), (sx, sy, bay_z / 2), mat=mat_steel, coll=coll)

    # Rear bulkhead wall (with door on screen-left, Y=-2.8)
    add_box("BayRearWall", (6.8, 0.25, 4.4), (0.0, -2.85, bay_z + 2.2), mat=mat_wall, coll=coll)
    add_box("BayBulkheadDoor", (1.35, 0.32, 2.45), (-2.1, -2.72, bay_z + 1.225), mat=mat_steel, coll=coll)
    # Left wall & low console out of Cole's full-body line
    add_box("BayLeftWall", (0.25, 5.8, 4.4), (-3.35, 0.0, bay_z + 2.2), mat=mat_wall, coll=coll)
    add_box("BayConsole", (0.85, 0.65, 1.05), (-2.55, 1.95, bay_z + 0.525), mat=mat_steel, coll=coll)
    # Panoramic blast-glass front wall (Y=+2.8) — low knee sill + OUTER edge mullions ONLY (ZERO center mullions!)
    add_box("BayFrontSill", (6.8, 0.30, 0.48), (0.0, 2.8, bay_z + 0.24), mat=mat_steel, coll=coll)
    add_box("BayFrontHeader", (6.8, 0.35, 0.42), (0.0, 2.8, bay_z + 4.08), mat=mat_steel, coll=coll)
    for sx in (-3.25, 3.25):
        add_box(f"BayOuterMullion_{sx}", (0.26, 0.32, 4.2), (sx, 2.8, bay_z + 2.1), mat=mat_steel, coll=coll)
    add_box("BayBlastGlass", (6.24, 0.08, 3.4), (0.0, 2.8, bay_z + 2.18), mat=mat_glass, coll=coll)

    # Right-side panoramic bay glass or low rail so hangar shafts enter naturally
    add_box("BayRightSill", (0.28, 5.8, 0.48), (3.35, 0.0, bay_z + 0.24), mat=mat_steel, coll=coll)
    add_box("BayRightGlass", (0.06, 5.4, 3.4), (3.35, 0.0, bay_z + 2.18), mat=mat_glass, coll=coll)

    # Circular floor telemetry dance ring (radius 1.45m)
    bm = bmesh.new()
    segs = 48
    r_in, r_out = 1.32, 1.46
    for i in range(segs):
        a0 = 2 * math.pi * i / segs
        a1 = 2 * math.pi * (i + 1) / segs
        v0 = bm.verts.new((r_in * math.cos(a0), r_in * math.sin(a0), 0.0))
        v1 = bm.verts.new((r_out * math.cos(a0), r_out * math.sin(a0), 0.0))
        v2 = bm.verts.new((r_out * math.cos(a1), r_out * math.sin(a1), 0.0))
        v3 = bm.verts.new((r_in * math.cos(a1), r_in * math.sin(a1), 0.0))
        bm.faces.new((v0, v1, v2, v3))
    ring_mesh = bpy.data.meshes.new("PadRing")
    bm.to_mesh(ring_mesh)
    bm.free()
    ring_obj = bpy.data.objects.new("PadRing", ring_mesh)
    ring_obj.location = (0.0, 0.0, bay_z + 0.015)
    ring_obj.data.materials.append(mat_pad_ring)
    coll.objects.link(ring_obj)

    # Emergency crimson strobe beacon on bay left header
    add_box("BayCrimsonBeacon", (0.45, 0.22, 0.18), (-2.6, 2.55, bay_z + 3.8), mat=mat_crimson, coll=coll)

    # 4. Character Stand-Ins: Cole G2 (center pad) + Hologram Haru marker (screen-right)
    mat_cole_tank = make_mat("ColeTank", (0.76, 0.75, 0.72, 1.0), roughness=0.75)
    mat_cole_dark = make_mat("ColePants", (0.16, 0.17, 0.18, 1.0), roughness=0.8)
    mat_cole_skin = make_mat("ColeSkin", (0.78, 0.60, 0.48, 1.0), roughness=0.55)
    mat_cole_shirt = make_mat("ColeShirt", (0.19, 0.21, 0.24, 1.0), roughness=0.78)
    build_humanoid_standin("Cole", (0.0, 0.0, bay_z), height=1.80, yaw_deg=-26.0,
                           mat_body=mat_cole_tank, mat_dark=mat_cole_dark,
                           mat_head=mat_cole_skin, mat_accent=mat_cole_shirt, coll=coll)

    mat_holo = make_mat("HoloHaru", (1.0, 0.36, 0.78, 1.0),
                        emission=(1.0, 0.30, 0.75), emission_strength=2.2, alpha=0.55)
    build_humanoid_standin("HoloHaru", (1.55, 0.35, bay_z), height=1.64, yaw_deg=-25.0,
                           mat_body=mat_holo, mat_dark=mat_holo, mat_head=mat_holo, coll=coll)

    # 5. Lighting — Dark chiaroscuro hangar + crimson left rim + magenta pad fill + warm right shafts
    world = bpy.data.worlds.new("HangarWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.015, 0.018, 0.025, 1.0)
        bg.inputs["Strength"].default_value = 0.4

    def add_area(name, loc, target, energy, color, size=2.0):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy = energy
        ld.color = color
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        coll.objects.link(lo)
        return lo

    # Crimson emergency strobe rim from upper left
    add_area("Key_CrimsonStrobe", (-2.7, 1.4, bay_z + 3.5), (0.0, 0.0, bay_z + 1.1),
             180.0, (1.0, 0.12, 0.18), size=1.1)
    # Bubblegum magenta fill from Hologram Haru / dance ring
    add_area("Fill_MagentaPad", (1.7, -0.8, bay_z + 1.3), (0.0, 0.0, bay_z + 1.1),
             140.0, (1.0, 0.30, 0.78), size=1.6)
    # Soft front readability fill on Cole (subtle cool steel)
    add_area("Rim_SteelFront", (-1.8, -2.1, bay_z + 2.2), (0.0, 0.0, bay_z + 1.1),
             90.0, (0.68, 0.78, 1.0), size=2.0)
    # Warm right-wall hangar light shafts illuminating @haru_mech
    add_area("Hangar_WarmShaft1", (15.5, 19.0, 16.0), (1.8, 25.0, 7.5),
             16000.0, (1.0, 0.86, 0.68), size=6.0)
    add_area("Hangar_CrimsonMech", (-6.5, 18.0, 11.0), (1.8, 25.0, 8.0),
             6000.0, (1.0, 0.14, 0.20), size=4.0)

    # 6. Four Locked Cameras
    cam_specs = [
        ("cam_bay_wide_front", (-1.65, -2.45, bay_z + 1.25), (0.40, 0.65, bay_z + 1.02), 23.0, 1.5, 42.0),
        ("cam_bay_over_shoulder", (-0.85, -1.55, bay_z + 1.62), (1.8, 24.0, 8.4), 32.0, 1.5, 42.0),
        ("cam_bay_cu", (-0.52, -1.25, bay_z + 1.58), (0.0, 0.0, bay_z + 1.53), 50.0, 0.5, 18.0),
        ("cam_hangar_wide", (-11.5, -9.5, 3.6), (1.8, 18.0, 7.0), 26.0, 4.0, 52.0),
    ]

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.media_type = "IMAGE"
    scene.render.image_settings.file_format = "PNG"

    rendered_paths = []
    for cname, loc, tgt, lens_mm, mist_near, mist_far in cam_specs:
        cd = bpy.data.cameras.new(cname)
        cd.lens = lens_mm
        co = bpy.data.objects.new(cname, cd)
        co.location = loc
        point_camera(co, tgt)
        coll.objects.link(co)
        scene.camera = co

        # Pass A: CLAY (EEVEE 16 samples, AgX)
        scene.render.engine = "BLENDER_EEVEE"
        scene.eevee.taa_render_samples = 16
        scene.render.use_freestyle = False
        scene.view_layers[0].use_pass_mist = False
        scene.compositor_effects.clear() if hasattr(scene.compositor_effects, "clear") else None
        for fx in list(scene.compositor_effects):
            fx.enable_for_render = False
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "None"
        clay_path = os.path.join(OUT_DIR, f"{cname}_clay.png")
        scene.render.filepath = clay_path
        bpy.ops.render.render(write_still=True)
        rendered_paths.append(clay_path)

        # Pass B: OUTLINE (EEVEE 1 sample + Freestyle black lines on white flat world)
        scene.eevee.taa_render_samples = 1
        scene.view_settings.view_transform = "Standard"
        scene.render.use_freestyle = True
        vl = scene.view_layers[0]
        vl.use_freestyle = True
        vl.freestyle_settings.crease_angle = math.radians(134.0)
        if not vl.freestyle_settings.linesets:
            ls = vl.freestyle_settings.linesets.new("PrevisLines")
        else:
            ls = vl.freestyle_settings.linesets[0]
        if ls.linestyle is None:
            ls.linestyle = bpy.data.linestyles.new("PrevisLineStyle")
        ls.select_by_visibility = True
        ls.select_by_edge_types = True
        ls.select_silhouette = True
        ls.select_contour = True
        ls.select_external_contour = True
        ls.select_border = True
        ls.select_crease = True
        ls.select_material_boundary = True
        ls.linestyle.color = (0.0, 0.0, 0.0)
        ls.linestyle.thickness = 2.0

        # Hide transparent glass only for outline readability? Keep glass silhouette, hide alpha flat fill via white override
        white_mat = bpy.data.materials.get("OutlineWhite") or make_mat(
            "OutlineWhite", (1.0, 1.0, 1.0, 1.0), metallic=0.0, roughness=1.0,
            emission=(1.0, 1.0, 1.0), emission_strength=1.0
        )
        vl.material_override = white_mat
        glass_obj = bpy.data.objects.get("BayBlastGlass")
        rglass_obj = bpy.data.objects.get("BayRightGlass")
        if glass_obj:
            glass_obj.hide_render = True
        if rglass_obj:
            rglass_obj.hide_render = True
        outline_path = os.path.join(OUT_DIR, f"{cname}_outline.png")
        scene.render.filepath = outline_path
        bpy.ops.render.render(write_still=True)
        vl.material_override = None
        if glass_obj:
            glass_obj.hide_render = False
        if rglass_obj:
            rglass_obj.hide_render = False
        rendered_paths.append(outline_path)

        # Pass C: DEPTH (Mist compositor pass, Blender 5.3.1 verified API)
        scene.render.use_freestyle = False
        vl.use_freestyle = False
        vl.use_pass_mist = True
        scene.world.mist_settings.use_mist = True
        scene.world.mist_settings.start = mist_near
        scene.world.mist_settings.depth = max(0.5, mist_far - mist_near)
        scene.world.mist_settings.falloff = "LINEAR"

        fx_name = f"DepthPass_{cname}"
        nt = bpy.data.node_groups.new(f"DepthTree_{cname}", "CompositorNodeTree")
        nt.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = nt.nodes.new("CompositorNodeRLayers")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.clamp = True
        mr.inputs["From Min"].default_value = 0.0
        mr.inputs["From Max"].default_value = 1.0
        mr.inputs["To Min"].default_value = 1.0  # near = white
        mr.inputs["To Max"].default_value = 0.0  # far = black
        out = nt.nodes.new("NodeGroupOutput")
        nt.links.new(rl.outputs["Mist"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], out.inputs["Image"])

        fx = scene.compositor_effects.new(fx_name)
        fx.node_group = nt
        fx.enable_for_render = True
        if glass_obj:
            glass_obj.hide_render = True
        if rglass_obj:
            rglass_obj.hide_render = True
        depth_path = os.path.join(OUT_DIR, f"{cname}_depth.png")
        scene.render.filepath = depth_path
        bpy.ops.render.render(write_still=True)
        fx.enable_for_render = False
        if glass_obj:
            glass_obj.hide_render = False
        if rglass_obj:
            rglass_obj.hide_render = False
        rendered_paths.append(depth_path)

    print("MASTER_SET_DONE:", len(rendered_paths), "files in", OUT_DIR)


build_scene()
