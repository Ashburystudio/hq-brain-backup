"""
THE FIFTH GEAR — Route 2 Flirty/Feminine 3-Move K-Pop Dance Animatic (Blender 5.3.1)
Clean Object-Hierarchy Pivot Rig in standard World XYZ (+Z UP, -Y facing camera, +X char Left).
Zero bone-axis distortion, seamless sphere-capped joints, upright world-Z 360° spin!

Generates dance_3move_132bpm.mp4 (1280x720, 24fps, 174 frames = 7.25s = exact 4 bars @ 132 BPM):
  F001–F012 (0.00–0.50s): Rigid upright mechanic ready stance
  Move 1 (F013–F066, 0.50–2.75s): Flirty double hip-pop RIGHT -> LEFT -> double bounce + cheek finger-heart
  Move 2 (F067–F120, 2.75–5.00s): 4-beat alternating shoulder-shimmy + upright 360° idol pivot spin + hair-flip S-curve
  Move 3 (F121–F174, 5.00–7.25s): Two-handed chest heart-hands + cute toe-point -> palm-up blown kiss hold
"""
import math
import os
import sys
import bpy
import bmesh
from mathutils import Vector

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dance_animatic")
if "--" in sys.argv:
    args = sys.argv[sys.argv.index("--") + 1:]
    for i, a in enumerate(args):
        if a == "--out-dir" and i + 1 < len(args):
            OUT_DIR = args[i + 1]
os.makedirs(OUT_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_mat(name, rgba):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgba
    return mat


def make_pivot(name, parent=None, loc=(0, 0, 0)):
    p = bpy.data.objects.new(name, None)
    p.location = loc
    p.rotation_mode = "XYZ"
    if parent:
        p.parent = parent
    bpy.context.scene.collection.objects.link(p)
    return p


def add_part(name, shape, scale, loc, parent, color_rgba, smooth=True, segs=20):
    bm = bmesh.new()
    if shape == "box":
        bmesh.ops.create_cube(bm, size=1.0)
    elif shape == "cyl":
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                              radius1=0.5, radius2=0.5, depth=1.0)
    elif shape == "taper":
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                              radius1=0.40, radius2=0.56, depth=1.0)
    elif shape == "sphere":
        bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=12, radius=0.5)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    obj = bpy.data.objects.new(name, mesh)
    obj.scale = scale
    obj.location = loc
    obj.color = color_rgba
    obj.parent = parent
    bpy.context.scene.collection.objects.link(obj)
    return obj


def build_dancer():
    # High-contrast readable colors for Workbench OBJECT shading (Genjutsu tracks limbs clearly)
    C_TANK = (0.90, 0.88, 0.84, 1.0)
    C_SHIRT = (0.24, 0.27, 0.32, 1.0)
    C_PANTS = (0.19, 0.21, 0.26, 1.0)
    C_SKIN = (0.86, 0.70, 0.58, 1.0)
    C_BOOT = (0.09, 0.10, 0.12, 1.0)
    C_HAIR = (0.08, 0.08, 0.10, 1.0)
    C_PINK = (0.98, 0.28, 0.68, 1.0)  # subtle belt/facing orientation cue
    C_BLUE = (0.22, 0.68, 1.00, 1.0)  # chest-pocket lightstick cue

    # Character faces -Y (toward camera at Y = -4.2m). +X = char Left, -X = char Right, +Z = UP
    j = {}
    j["pelvis"] = make_pivot("pelvis", None, (0.0, 0.0, 0.94))
    j["spine"] = make_pivot("spine", j["pelvis"], (0.0, 0.0, 0.11))      # Z=1.05
    j["chest"] = make_pivot("chest", j["spine"], (0.0, 0.0, 0.20))       # Z=1.25
    j["neck"] = make_pivot("neck", j["chest"], (0.0, 0.0, 0.24))         # Z=1.49
    j["head"] = make_pivot("head", j["neck"], (0.0, 0.0, 0.09))          # Z=1.58

    # Pelvis & Torso meshes
    add_part("Pelvis", "box", (0.31, 0.19, 0.16), (0, 0, 0.03), j["pelvis"], C_PANTS, smooth=False)
    add_part("BeltFront", "box", (0.10, 0.04, 0.055), (0, -0.095, 0.08), j["pelvis"], C_PINK, smooth=False)
    add_part("Waist", "taper", (0.28, 0.17, 0.22), (0, 0, 0.10), j["spine"], C_TANK)
    add_part("ChestTank", "box", (0.32, 0.20, 0.26), (0, 0, 0.11), j["chest"], C_TANK, smooth=False)
    add_part("ShirtL", "box", (0.09, 0.22, 0.30), (0.145, 0.01, 0.08), j["chest"], C_SHIRT, smooth=False)
    add_part("ShirtR", "box", (0.09, 0.22, 0.30), (-0.145, 0.01, 0.08), j["chest"], C_SHIRT, smooth=False)
    add_part("Lightstick", "cyl", (0.03, 0.03, 0.16), (0.11, -0.12, 0.12), j["chest"], C_BLUE)

    # Neck & Head (clear nose/brow facing -Y)
    add_part("Neck", "cyl", (0.105, 0.105, 0.12), (0, 0, 0.04), j["neck"], C_SKIN)
    add_part("Head", "sphere", (0.19, 0.21, 0.25), (0, 0, 0.11), j["head"], C_SKIN)
    add_part("Hair", "sphere", (0.205, 0.225, 0.16), (0, 0.015, 0.17), j["head"], C_HAIR)
    add_part("Nose", "box", (0.032, 0.05, 0.045), (0, -0.11, 0.10), j["head"], C_SKIN, smooth=False)
    add_part("Brow", "box", (0.125, 0.025, 0.022), (0, -0.095, 0.14), j["head"], C_HAIR, smooth=False)

    # Arms (hanging straight DOWN -Z in neutral pose!)
    for side, s in (("L", 1.0), ("R", -1.0)):
        j[f"sh.{side}"] = make_pivot(f"sh.{side}", j["chest"], (0.22 * s, 0.0, 0.19))
        add_part(f"ShCap.{side}", "sphere", (0.13, 0.13, 0.13), (0, 0, 0), j[f"sh.{side}"], C_SHIRT)
        add_part(f"UpperArm.{side}", "cyl", (0.105, 0.105, 0.28), (0, 0, -0.14), j[f"sh.{side}"], C_SHIRT)

        j[f"el.{side}"] = make_pivot(f"el.{side}", j[f"sh.{side}"], (0.0, 0.0, -0.28))
        add_part(f"ElCap.{side}", "sphere", (0.095, 0.095, 0.095), (0, 0, 0), j[f"el.{side}"], C_SKIN)
        add_part(f"Forearm.{side}", "cyl", (0.088, 0.088, 0.25), (0, 0, -0.125), j[f"el.{side}"], C_SKIN)

        j[f"wr.{side}"] = make_pivot(f"wr.{side}", j[f"el.{side}"], (0.0, 0.0, -0.25))
        add_part(f"Hand.{side}", "box", (0.075, 0.042, 0.125), (0, 0, -0.065), j[f"wr.{side}"], C_SKIN, smooth=False)

    # Legs (hanging straight DOWN -Z in neutral pose!)
    for side, s in (("L", 1.0), ("R", -1.0)):
        j[f"hip.{side}"] = make_pivot(f"hip.{side}", j["pelvis"], (0.105 * s, 0.0, -0.02))
        add_part(f"HipCap.{side}", "sphere", (0.145, 0.145, 0.145), (0, 0, 0), j[f"hip.{side}"], C_PANTS)
        add_part(f"Thigh.{side}", "cyl", (0.145, 0.145, 0.42), (0, 0, -0.21), j[f"hip.{side}"], C_PANTS)

        j[f"kn.{side}"] = make_pivot(f"kn.{side}", j[f"hip.{side}"], (0.0, 0.0, -0.42))
        add_part(f"KnCap.{side}", "sphere", (0.122, 0.122, 0.122), (0, 0, 0), j[f"kn.{side}"], C_PANTS)
        add_part(f"Shin.{side}", "cyl", (0.120, 0.120, 0.41), (0, 0, -0.205), j[f"kn.{side}"], C_PANTS)

        j[f"an.{side}"] = make_pivot(f"an.{side}", j[f"kn.{side}"], (0.0, 0.0, -0.41))
        add_part(f"Boot.{side}", "box", (0.105, 0.24, 0.095), (0, -0.055, -0.042), j[f"an.{side}"], C_BOOT, smooth=False)

    return j


def kf(j, frame, pelvis_offset=(0, 0, 0), rots_deg=None):
    """
    Standard World XYZ rotation conventions (character faces -Y, +X=Left, +Z=UP):
      rx > 0: swings -Z limb FORWARD (-Y)!Wait: Right-hand rule around +X: +Z -> -Y, so -Z -> +Y (backward).
              Therefore:
                rx < 0 => swings hanging arm/thigh FORWARD (-Y) toward camera!
                rx > 0 => bends knee shin BACKWARD (+Y)!
                rx > 0 on torso/head => pitches forward? Around +X, +Z rotates toward -Y (forward nod)!
      ry > 0: swings +Z (torso) toward +X (char LEFT), swings -Z (hanging leg/arm) toward -X (char RIGHT).
      rz > 0: spins counter-clockwise seen from above (nose -Y turns toward +X char LEFT).
    """
    base_pelvis = Vector((0.0, 0.0, 0.94))
    j["pelvis"].location = base_pelvis + Vector(pelvis_offset)
    j["pelvis"].keyframe_insert(data_path="location", frame=frame)
    rots_deg = rots_deg or {}
    for name, obj in j.items():
        deg = rots_deg.get(name, (0.0, 0.0, 0.0))
        obj.rotation_euler = tuple(math.radians(v) for v in deg)
        obj.keyframe_insert(data_path="rotation_euler", frame=frame)


def animate_dance(j):
    # F001-F012: Stiff upright mechanic ready stance
    kf(j, 1, (0, 0, 0), {
        "sh.L": (0, -6, 0), "sh.R": (0, 6, 0),
        "el.L": (-10, 0, 0), "el.R": (-10, 0, 0),
    })
    kf(j, 12, (0, -0.02, -0.02), {
        "sh.L": (-12, -10, 0), "sh.R": (-12, 10, 0),
        "el.L": (-28, 0, 0), "el.R": (-28, 0, 0),
        "hip.L": (-8, 0, 0), "kn.L": (14, 0, 0), "an.L": (-6, 0, 0),
        "hip.R": (-8, 0, 0), "kn.R": (14, 0, 0), "an.R": (-6, 0, 0),
    })

    # === MOVE 1 (F013-F066): Double Hip-Pop RIGHT -> LEFT -> Bounce + Cheek Finger-Heart ===
    # Hip pop RIGHT (-X): pelvis shifts -0.16, tilts ry=-14 (right hip pops UP), torso counter-tilts ry=+12
    kf(j, 23, (-0.16, 0.0, -0.03), {
        "pelvis": (4, -14, -10), "spine": (-3, 10, 8), "chest": (-3, 10, 8),
        "head": (5, -12, -8),
        # Left hand sassy on hip
        "sh.L": (-6, -42, 0), "el.L": (-82, 0, -48), "wr.L": (0, 0, 0),
        # Right hand cute finger-heart near cheek
        "sh.R": (-68, 28, 12), "el.R": (-98, -22, 30), "wr.R": (-12, 0, 15),
        # Planted left leg straight-under-hip, right knee bent cute forward-inward (zero crossed ankles!)
        "hip.L": (-8, -14, -6), "kn.L": (12, 0, 0), "an.L": (-4, 14, 0),
        "hip.R": (-28, 12, -14), "kn.R": (46, 0, 0), "an.R": (-18, 0, 0),
    })
    # Bounce center (F034)
    kf(j, 34, (0.0, 0.0, -0.09), {
        "pelvis": (6, 0, 0), "spine": (-4, 0, 0), "chest": (-4, 0, 0), "head": (6, 0, 0),
        "sh.L": (-10, -46, 0), "el.L": (-86, 0, -42),
        "sh.R": (-72, 24, 10), "el.R": (-104, -18, 26),
        "hip.L": (-26, -6, 0), "kn.L": (48, 0, 0), "an.L": (-22, 0, 0),
        "hip.R": (-26, 6, 0), "kn.R": (48, 0, 0), "an.R": (-22, 0, 0),
    })
    # Hip pop LEFT (+X) — mirror swap!
    kf(j, 45, (0.16, 0.0, -0.03), {
        "pelvis": (4, 14, 10), "spine": (-3, -10, -8), "chest": (-3, -10, -8),
        "head": (5, 12, 8),
        "sh.R": (-6, 42, 0), "el.R": (-82, 0, 48),
        "sh.L": (-68, -28, -12), "el.L": (-98, 22, -30), "wr.L": (-12, 0, -15),
        "hip.R": (-8, 14, 6), "kn.R": (12, 0, 0), "an.R": (-4, -14, 0),
        "hip.L": (-28, -12, 14), "kn.L": (46, 0, 0), "an.L": (-18, 0, 0),
    })
    # Double hip-pop accent RIGHT (F056) -> transition center (F066)
    kf(j, 56, (-0.17, 0.0, -0.04), {
        "pelvis": (5, -16, -12), "spine": (-3, 12, 8), "chest": (-3, 12, 10),
        "head": (6, -14, -8),
        "sh.L": (-8, -44, 0), "el.L": (-84, 0, -45),
        "sh.R": (-74, 30, 12), "el.R": (-104, -22, 32),
        "hip.L": (-8, -14, -6), "kn.L": (12, 0, 0), "an.L": (-4, 14, 0),
        "hip.R": (-30, 14, -16), "kn.R": (50, 0, 0), "an.R": (-20, 0, 0),
    })
    kf(j, 66, (0.04, 0.0, -0.05), {
        "pelvis": (3, 6, 4), "spine": (-2, -4, -3), "chest": (-2, -4, -4),
        "sh.L": (-42, -26, 0), "el.L": (-95, 10, -24),
        "sh.R": (-42, 26, 0), "el.R": (-95, -10, 24),
        "hip.L": (-18, -5, 0), "kn.L": (32, 0, 0), "an.L": (-14, 0, 0),
        "hip.R": (-18, 5, 0), "kn.R": (32, 0, 0), "an.R": (-14, 0, 0),
    })

    # === MOVE 2 (F067-F120): 4-Beat Alternating Shoulder-Shimmy + Upright 360° Spin + Hair-Flip S-Curve ===
    for fr, d in ((71, 1), (76, -1), (81, 1), (86, -1)):
        kf(j, fr, (0.05 * d, 0.0, -0.06), {
            "pelvis": (4, -8 * d, -10 * d),
            "spine": (-2, 8 * d, 12 * d),
            "chest": (-4, 12 * d, 18 * d),
            "head": (4, -10 * d, -14 * d),
            # High elbows + bouncy fluttering wrists near chest
            "sh.L": (-55 - 12 * d, -32, 0), "el.L": (-96, 12, -24), "wr.L": (18 * d, 0, 0),
            "sh.R": (-55 + 12 * d, 32, 0), "el.R": (-96, -12, 24), "wr.R": (-18 * d, 0, 0),
            "hip.L": (-20, -6, 0), "kn.L": (36, 0, 0), "an.L": (-16, 0, 0),
            "hip.R": (-20, 6, 0), "kn.R": (36, 0, 0), "an.R": (-16, 0, 0),
        })

    # Upright 360° Idol Pivot Spin around world Z (pelvis.rotation_euler.z: 90 -> 180 -> 270 -> 360!)
    for fr, yaw in ((93, 90.0), (99, 180.0), (105, 270.0), (111, 360.0)):
        kf(j, fr, (0.0, 0.0, 0.02), {
            "pelvis": (0, 0, yaw),
            "spine": (-4, 0, 6), "chest": (-6, 0, 8), "head": (0, 0, 10),
            # Graceful arms sweeping overhead!
            "sh.L": (-145, -24, 0), "el.L": (-34, 0, -18),
            "sh.R": (-135, 24, 0), "el.R": (-38, 0, 18),
            # Left pivot leg straight, right knee tucked cute behind/side
            "hip.L": (-4, 0, 0), "kn.L": (8, 0, 0), "an.L": (12, 0, 0),
            "hip.R": (-36, -10, 18), "kn.R": (66, 0, 0), "an.R": (22, 0, 0),
        })

    # Hair-Flip S-Curve Pose Hold (F119)
    kf(j, 119, (-0.15, 0.0, -0.03), {
        "pelvis": (5, -15, 348), "spine": (-4, 12, 8), "chest": (-6, 12, 12),
        "head": (-6, 12, -16),
        "sh.R": (-128, 28, 12), "el.R": (-76, -18, 24),
        "sh.L": (-8, -44, 0), "el.L": (-84, 0, -45),
        "hip.L": (-6, -14, 0), "kn.L": (10, 0, 0), "an.L": (-4, 14, 0),
        "hip.R": (-26, 12, -14), "kn.R": (46, 0, 0), "an.R": (-20, 0, 0),
    })

    # === MOVE 3 (F121-F174): Two-Handed Chest Heart-Hands -> Blown Kiss Hold ===
    for fr, shift_x in ((132, 0.08), (140, 0.10)):
        kf(j, fr, (shift_x, -0.02, -0.03), {
            "pelvis": (4, 12, 360), "spine": (-2, -8, -4), "chest": (4, -8, -4),
            "head": (5, 12, 6),
            # Both elbows wide, forearms angled inward forming crisp two-handed heart at chest!
            "sh.L": (-62, -26, 22), "el.L": (-98, 28, -56), "wr.L": (-24, 0, -18),
            "sh.R": (-62, 26, -22), "el.R": (-98, -28, 56), "wr.R": (-24, 0, 18),
            "hip.L": (-6, 10, 0), "kn.L": (10, 0, 0), "an.L": (-4, -10, 0),
            "hip.R": (-24, 12, -12), "kn.R": (40, 0, 0), "an.R": (32, 0, 0),
        })

    # Right fingertips to lips (blown kiss wind-up, F149)
    kf(j, 149, (-0.11, 0.0, -0.03), {
        "pelvis": (4, -13, 355), "spine": (-2, 10, 6), "chest": (2, 8, 8),
        "head": (5, -10, -8),
        "sh.L": (-8, -44, 0), "el.L": (-84, 0, -45),
        "sh.R": (-98, 20, 10), "el.R": (-118, -22, 34), "wr.R": (-24, 0, 12),
        "hip.L": (-6, -12, 0), "kn.L": (10, 0, 0), "an.L": (-4, 12, 0),
        "hip.R": (-22, 10, -14), "kn.R": (40, 0, 0), "an.R": (24, 0, 0),
    })

    # Dramatic palm-up blown kiss swept FORWARD toward camera (F160 -> F174 hold)
    for fr in (160, 174):
        kf(j, fr, (-0.14, -0.04, -0.03), {
            "pelvis": (5, -15, 352), "spine": (4, 12, 8), "chest": (6, 10, 8),
            "head": (6, -14, -8),
            "sh.L": (-8, -46, 0), "el.L": (-86, 0, -46),
            "sh.R": (-104, 14, -4), "el.R": (-10, 0, 0), "wr.R": (38, 0, 0),
            "hip.L": (-6, -14, 0), "kn.L": (10, 0, 0), "an.L": (-4, 14, 0),
            "hip.R": (-26, 12, -16), "kn.R": (46, 0, 0), "an.R": (28, 0, 0),
        })

    # Smooth BEZIER easing across all animated objects
    for obj in j.values():
        if obj.animation_data and obj.animation_data.action:
            act = obj.animation_data.action
            for layer in getattr(act, "layers", []):
                for strip in getattr(layer, "strips", []):
                    for cb in getattr(strip, "channelbags", []):
                        for fc in cb.fcurves:
                            for kp in fc.keyframe_points:
                                kp.interpolation = "BEZIER"
                                kp.handle_left_type = "AUTO_CLAMPED"
                                kp.handle_right_type = "AUTO_CLAMPED"


def setup_stage_and_render():
    scene = bpy.context.scene
    coll = scene.collection

    # Studio floor + glowing floor ring
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=8, y_segments=8, size=6.0)
    fm = bpy.data.meshes.new("StudioFloor")
    bm.to_mesh(fm)
    bm.free()
    fo = bpy.data.objects.new("StudioFloor", fm)
    fo.color = (0.30, 0.32, 0.36, 1.0)
    coll.objects.link(fo)

    bm = bmesh.new()
    segs = 48
    for i in range(segs):
        a0 = 2 * math.pi * i / segs
        a1 = 2 * math.pi * (i + 1) / segs
        v0 = bm.verts.new((1.05 * math.cos(a0), 1.05 * math.sin(a0), 0.008))
        v1 = bm.verts.new((1.12 * math.cos(a0), 1.12 * math.sin(a0), 0.008))
        v2 = bm.verts.new((1.12 * math.cos(a1), 1.12 * math.sin(a1), 0.008))
        v3 = bm.verts.new((1.05 * math.cos(a1), 1.05 * math.sin(a1), 0.008))
        bm.faces.new((v0, v1, v2, v3))
    rm = bpy.data.meshes.new("DanceRing")
    bm.to_mesh(rm)
    bm.free()
    ro = bpy.data.objects.new("DanceRing", rm)
    ro.color = (0.98, 0.30, 0.72, 1.0)
    coll.objects.link(ro)

    # Dark-mid neutral backdrop for clean silhouette separation
    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.color = (0.14, 0.16, 0.20)

    # Static locked wide camera (head-to-toe with headroom & footroom)
    cd = bpy.data.cameras.new("CamDance")
    cd.lens = 34.0
    co = bpy.data.objects.new("CamDance", cd)
    co.location = (-0.75, -4.35, 1.08)
    co.rotation_euler = (Vector((0.0, 0.0, 0.96)) - co.location).to_track_quat("-Z", "Y").to_euler()
    coll.objects.link(co)
    scene.camera = co

    scene.frame_start = 1
    scene.frame_end = 174
    scene.render.fps = 24
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "OBJECT"
    scene.display.shading.show_cavity = True
    scene.display.shading.show_shadows = True

    scene.render.image_settings.media_type = "VIDEO"
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "MEDIUM"

    out_mp4 = os.path.join(OUT_DIR, "dance_3move_132bpm.mp4")
    scene.render.filepath = out_mp4
    bpy.ops.render.render(animation=True)
    print("DANCE_ANIMATIC_DONE:", out_mp4)


clear_scene()
joints = build_dancer()
animate_dance(joints)
setup_stage_and_render()
