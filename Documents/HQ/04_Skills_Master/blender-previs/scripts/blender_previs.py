#!/usr/bin/env python3
"""Headless Blender 5.3+ pre-visualization CLI for AI filmmaking workflows."""

from __future__ import annotations

import argparse
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

VALID_PASSES = {
    "outline",
    "canny",
    "clay",
    "depth",
    "silhouette",
    "keyframes",
    "animatic",
}

ASPECT_PRESETS: dict[str, tuple[int, int]] = {
    "16:9": (1920, 1080),
    "9:16": (1080, 1920),
    "2.39:1": (1920, 804),
    "4:5": (1080, 1350),
    "1:1": (1080, 1080),
}

VALID_OBJECT_TYPES = {
    "mannequin",
    "bottle",
    "watch",
    "ring",
    "pedestal",
    "table",
    "chair",
    "box",
    "cube",
    "cylinder",
    "sphere",
    "plane",
    "floor",
    "room",
    "wall",
    "doorway",
    "window_wall",
    "arch",
    "pillar",
    "stairs",
    "car",
    "import_glb",
    "import_obj",
    "import_fbx",
}

VALID_CAMERA_MOVES = {
    "static",
    "dolly_in",
    "dolly_out",
    "truck_left",
    "truck_right",
    "pan_left",
    "pan_right",
    "tilt_up",
    "tilt_down",
    "orbit",
    "crane_up",
    "crane_down",
    "custom_keyframes",
}

SCRIPT_DIR = Path(__file__).resolve().parent
SCENE_BUILDER_PATH = SCRIPT_DIR / "scene_builder.py"


def _emit_json(payload: dict[str, Any], exit_code: int = 0) -> int:
    print(json.dumps(payload, indent=2))
    return exit_code


def _version_tuple(path_str: str) -> tuple[int, ...]:
    nums = [int(n) for n in re.findall(r"\d+", path_str)]
    return tuple(nums)


def find_blender() -> str | None:
    """Locate the newest installed Blender binary."""
    env_bin = os.environ.get("BLENDER_BIN")
    if env_bin and Path(env_bin).is_file():
        return str(Path(env_bin).resolve())

    on_path = shutil.which("blender")
    if on_path:
        return on_path

    candidates: list[str] = []
    if os.name == "nt":
        for root in (
            os.environ.get("ProgramFiles", r"C:\Program Files"),
            os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
        ):
            pattern = os.path.join(root, "Blender Foundation", "Blender *", "blender.exe")
            candidates.extend(glob.glob(pattern))
    else:
        for cand in (
            "/Applications/Blender.app/Contents/MacOS/Blender",
            "/usr/bin/blender",
            "/usr/local/bin/blender",
        ):
            if Path(cand).is_file():
                candidates.append(cand)

    if not candidates:
        return None
    candidates.sort(key=_version_tuple, reverse=True)
    return candidates[0]


def find_binary(name: str, env_var: str) -> str | None:
    """Locate an executable such as ffmpeg or ffprobe."""
    env_val = os.environ.get(env_var)
    if env_val and Path(env_val).is_file():
        return str(Path(env_val).resolve())
    return shutil.which(name)


def get_version_line(binary_path: str, flag: str = "--version") -> str | None:
    """Run `<binary> --version` and return its first non-empty line."""
    try:
        res = subprocess.run(
            [binary_path, flag],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        for line in (res.stdout or "").splitlines():
            line = line.strip()
            if line:
                return line
    except Exception:
        return None
    return None


def resolve_resolution(aspect: Any, draft: bool) -> tuple[int, int]:
    """Resolve render pixel dimensions from aspect preset or [w, h] pair."""
    if isinstance(aspect, str):
        if aspect not in ASPECT_PRESETS:
            raise ValueError(
                f"Invalid aspect '{aspect}'. Expected one of {sorted(ASPECT_PRESETS)} or [w, h]."
            )
        w, h = ASPECT_PRESETS[aspect]
    elif isinstance(aspect, list) and len(aspect) == 2:
        w, h = int(aspect[0]), int(aspect[1])
        if w < 64 or h < 64 or w > 8192 or h > 8192:
            raise ValueError("Custom resolution [w, h] must be between 64 and 8192.")
    else:
        raise ValueError("Field 'aspect' must be a preset string or [width, height].")

    if draft:
        w = max(64, (w // 2) & ~1)
        h = max(64, (h // 2) & ~1)
    else:
        w = w & ~1
        h = h & ~1
    return w, h


def validate_spec(spec: Any, spec_dir: Path, passes_override: list[str] | None) -> list[str]:
    """Validate scene spec JSON and return resolved passes list."""
    if not isinstance(spec, dict):
        raise ValueError("Scene spec root must be a JSON object.")

    aspect = spec.get("aspect", "16:9")
    resolve_resolution(aspect, draft=False)

    passes = passes_override if passes_override is not None else spec.get("passes", ["outline", "clay"])
    if not isinstance(passes, list) or not passes:
        raise ValueError("'passes' must be a non-empty list of pass names.")
    unknown_passes = [p for p in passes if p not in VALID_PASSES]
    if unknown_passes:
        raise ValueError(
            f"Unknown pass(es): {unknown_passes}. Valid passes: {sorted(VALID_PASSES)}"
        )

    fps = spec.get("fps", 24)
    if not isinstance(fps, (int, float)) or fps <= 0 or fps > 120:
        raise ValueError("'fps' must be a number between 1 and 120.")

    duration_s = spec.get("duration_s", 3.0)
    if not isinstance(duration_s, (int, float)) or duration_s <= 0 or duration_s > 60:
        raise ValueError("'duration_s' must be between 0 and 60 seconds.")

    camera = spec.get("camera", {})
    if not isinstance(camera, dict):
        raise ValueError("'camera' must be an object.")
    move = camera.get("move", "static")
    if move not in VALID_CAMERA_MOVES:
        raise ValueError(f"Unknown camera.move '{move}'. Valid moves: {sorted(VALID_CAMERA_MOVES)}")
    if move == "custom_keyframes":
        kfs = camera.get("keyframes", [])
        if not isinstance(kfs, list) or len(kfs) < 2:
            raise ValueError("camera.move='custom_keyframes' requires at least 2 entries in camera.keyframes.")

    objects = spec.get("objects", [])
    if not isinstance(objects, list):
        raise ValueError("'objects' must be a list.")
    for idx, obj in enumerate(objects):
        if not isinstance(obj, dict):
            raise ValueError(f"objects[{idx}] must be an object.")
        otype = obj.get("type")
        if otype not in VALID_OBJECT_TYPES:
            raise ValueError(
                f"objects[{idx}].type='{otype}' is unknown. Valid types: {sorted(VALID_OBJECT_TYPES)}"
            )
        if otype.startswith("import_"):
            raw_path = obj.get("path")
            if not raw_path or not isinstance(raw_path, str):
                raise ValueError(f"objects[{idx}] ({otype}) requires a string 'path'.")
            resolved = Path(raw_path)
            if not resolved.is_absolute():
                resolved = (spec_dir / resolved).resolve()
            if not resolved.is_file():
                raise ValueError(f"objects[{idx}] import asset not found: {resolved}")

    # Deduplicate passes while preserving order
    deduped: list[str] = []
    for p in passes:
        if p not in deduped:
            deduped.append(p)
    return deduped


def expected_output_names(passes: list[str], include_sheet: bool) -> list[str]:
    """Return relative output filenames produced for the given passes."""
    names: list[str] = []
    single_image_map = {
        "outline": "outline.png",
        "canny": "canny.png",
        "clay": "clay.png",
        "depth": "depth.png",
        "silhouette": "silhouette.png",
    }
    for p in passes:
        if p in single_image_map:
            names.append(single_image_map[p])
        elif p == "keyframes":
            names.extend(
                ["keyframe_01_start.png", "keyframe_02_mid.png", "keyframe_03_end.png"]
            )
        elif p == "animatic":
            names.append("animatic.mp4")
    if include_sheet:
        names.append("contact_sheet.png")
    return names


def build_contact_sheet(
    images: list[Path],
    out_path: Path,
    ffmpeg_bin: str,
    cols: int | None = None,
    target_width: int = 1920,
) -> Path:
    """Arrange rendered still passes into a clean grid contact sheet using FFmpeg."""
    if not images:
        raise ValueError("No input images provided for contact sheet.")
    for img in images:
        if not img.is_file():
            raise FileNotFoundError(f"Missing image for contact sheet: {img}")

    n = len(images)
    if cols is None:
        if n <= 3:
            cols = n
        elif n == 4:
            cols = 2
        elif n <= 6:
            cols = 3
        else:
            cols = 4
    cols = max(1, min(cols, n))
    rows = math.ceil(n / cols)

    # Probe first image aspect via ffprobe or assume uniform tile box derived from target_width
    tile_w = max(240, (target_width // cols) & ~1)
    # Use ffprobe on first image to preserve its natural aspect for clean tile height
    tile_h = tile_w
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    if ffprobe_bin:
        try:
            probe = subprocess.run(
                [
                    ffprobe_bin,
                    "-v",
                    "error",
                    "-select_streams",
                    "v:0",
                    "-show_entries",
                    "stream=width,height",
                    "-of",
                    "json",
                    str(images[0]),
                ],
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
            pdata = json.loads(probe.stdout or "{}")
            streams = pdata.get("streams") or []
            if streams:
                iw = int(streams[0]["width"])
                ih = int(streams[0]["height"])
                if iw > 0 and ih > 0:
                    tile_h = max(180, int(round(tile_w * (ih / iw))) & ~1)
        except Exception:
            pass

    cmd: list[str] = [ffmpeg_bin, "-y"]
    for img in images:
        cmd.extend(["-i", str(img)])

    filter_parts: list[str] = []
    stream_labels: list[str] = []
    for idx in range(n):
        lbl = f"v{idx}"
        filter_parts.append(
            f"[{idx}:v]scale={tile_w}:{tile_h}:force_original_aspect_ratio=decrease,"
            f"pad={tile_w}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=0x161616,setsar=1[{lbl}]"
        )
        stream_labels.append(f"[{lbl}]")

    if n == 1:
        filter_complex = filter_parts[0].replace("[v0]", "[out]")
    else:
        concat_part = f"{''.join(stream_labels)}concat=n={n}:v=1:a=0[stacked]"
        tile_part = (
            f"[stacked]tile={cols}x{rows}:padding=8:margin=8:color=0x111111[out]"
        )
        filter_complex = ";".join(filter_parts + [concat_part, tile_part])

    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd.extend(
        [
            "-filter_complex",
            filter_complex,
            "-map",
            "[out]",
            "-frames:v",
            "1",
            str(out_path),
        ]
    )
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=False)
    if res.returncode != 0 or not out_path.is_file():
        raise RuntimeError(
            f"FFmpeg contact sheet failed (exit {res.returncode}): {(res.stderr or '')[-500:]}"
        )
    return out_path


def cmd_doctor(_args: argparse.Namespace) -> int:
    blender_bin = find_blender()
    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")

    blender_ver = get_version_line(blender_bin) if blender_bin else None
    ffmpeg_ver = get_version_line(ffmpeg_bin, "-version") if ffmpeg_bin else None

    ok = bool(blender_bin and ffmpeg_bin and SCENE_BUILDER_PATH.is_file())
    payload = {
        "ok": ok,
        "blender": {"path": blender_bin, "version": blender_ver},
        "ffmpeg": {"path": ffmpeg_bin, "version": ffmpeg_ver},
        "ffprobe": {"path": ffprobe_bin},
        "scene_builder": str(SCENE_BUILDER_PATH),
    }
    return _emit_json(payload, 0 if ok else 1)


def cmd_render(args: argparse.Namespace) -> int:
    spec_path = Path(args.spec).resolve()
    if not spec_path.is_file():
        return _emit_json(
            {"status": "error", "kind": "missing_spec", "message": f"Spec not found: {spec_path}"},
            1,
        )

    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return _emit_json(
            {"status": "error", "kind": "invalid_json", "message": f"Failed to parse JSON: {exc}"},
            1,
        )

    passes_override = None
    if args.passes:
        passes_override = [p.strip() for p in args.passes.split(",") if p.strip()]

    try:
        passes = validate_spec(spec, spec_path.parent, passes_override)
        width, height = resolve_resolution(spec.get("aspect", "16:9"), args.draft)
    except ValueError as exc:
        return _emit_json({"status": "error", "kind": "invalid_spec", "message": str(exc)}, 1)

    blender_bin = find_blender()
    if not blender_bin:
        return _emit_json(
            {
                "status": "error",
                "kind": "missing_tool",
                "message": "Blender executable not found. Install Blender 5.3+ or set BLENDER_BIN.",
            },
            1,
        )

    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    if args.contact_sheet and not ffmpeg_bin:
        return _emit_json(
            {
                "status": "error",
                "kind": "missing_tool",
                "message": "FFmpeg not found (required for --contact-sheet).",
            },
            1,
        )

    out_dir = Path(args.out_dir).resolve()
    planned = expected_output_names(passes, args.contact_sheet)

    if args.dry_run:
        return _emit_json(
            {
                "status": "dry_run",
                "spec": str(spec_path),
                "out_dir": str(out_dir),
                "blender": blender_bin,
                "resolution": [width, height],
                "draft": bool(args.draft),
                "passes": passes,
                "planned_outputs": [str(out_dir / name) for name in planned],
            },
            0,
        )

    if not args.overwrite and out_dir.exists():
        conflicts = [str(out_dir / name) for name in planned if (out_dir / name).exists()]
        if conflicts:
            return _emit_json(
                {
                    "status": "error",
                    "kind": "output_exists",
                    "message": "Output files already exist; pass --overwrite or use a new --out-dir.",
                    "existing_files": conflicts,
                },
                2,
            )

    out_dir.mkdir(parents=True, exist_ok=True)
    options = {
        "passes": passes,
        "draft": bool(args.draft),
        "spec_dir": str(spec_path.parent),
    }

    cmd = [
        blender_bin,
        "--background",
        "--factory-startup",
        "--python-exit-code",
        "1",
        "--python",
        str(SCENE_BUILDER_PATH),
        "--",
        str(spec_path),
        str(out_dir),
        json.dumps(options),
    ]

    t0 = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=args.timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return _emit_json(
            {
                "status": "error",
                "kind": "timeout",
                "message": f"Blender render timed out after {args.timeout}s.",
            },
            1,
        )
    elapsed = round(time.monotonic() - t0, 2)

    builder_report: dict[str, Any] | None = None
    for line in (proc.stdout or "").splitlines():
        if line.startswith("PREVIS_JSON:"):
            try:
                builder_report = json.loads(line[len("PREVIS_JSON:") :])
            except Exception:
                pass

    if proc.returncode != 0 or not builder_report or builder_report.get("status") != "ok":
        return _emit_json(
            {
                "status": "error",
                "kind": "blender_failed",
                "exit_code": proc.returncode,
                "elapsed_seconds": elapsed,
                "builder_report": builder_report,
                "stdout_tail": (proc.stdout or "").splitlines()[-20:],
                "stderr_tail": (proc.stderr or "").splitlines()[-20:],
            },
            1,
        )

    outputs: dict[str, str] = builder_report.get("outputs", {})
    missing = [p for p in outputs.values() if not Path(p).is_file() or Path(p).stat().st_size == 0]
    if missing:
        return _emit_json(
            {
                "status": "error",
                "kind": "missing_outputs",
                "message": "Blender exited 0 but expected output files are missing or empty.",
                "missing": missing,
            },
            1,
        )

    contact_sheet_path: str | None = None
    if args.contact_sheet:
        pngs = [
            Path(path_str)
            for key, path_str in outputs.items()
            if path_str.lower().endswith(".png") and key != "contact_sheet"
        ]
        if pngs:
            sheet_file = out_dir / "contact_sheet.png"
            build_contact_sheet(pngs, sheet_file, ffmpeg_bin)  # type: ignore[arg-type]
            contact_sheet_path = str(sheet_file)

    return _emit_json(
        {
            "status": "ok",
            "blender_version": builder_report.get("blender_version"),
            "resolution": builder_report.get("resolution"),
            "frames": builder_report.get("frames"),
            "fps": builder_report.get("fps"),
            "out_dir": str(out_dir),
            "outputs": outputs,
            "contact_sheet": contact_sheet_path,
            "warnings": builder_report.get("warnings", []),
            "elapsed_seconds": elapsed,
        },
        0,
    )


def cmd_run(args: argparse.Namespace) -> int:
    script_path = Path(args.script).resolve()
    if not script_path.is_file():
        return _emit_json(
            {"status": "error", "kind": "missing_script", "message": f"Script not found: {script_path}"},
            1,
        )

    blender_bin = find_blender()
    if not blender_bin:
        return _emit_json(
            {"status": "error", "kind": "missing_tool", "message": "Blender executable not found."},
            1,
        )

    cmd = [blender_bin, "--background", "--factory-startup", "--disable-autoexec"]
    if args.blend:
        blend_path = Path(args.blend).resolve()
        if not blend_path.is_file():
            return _emit_json(
                {"status": "error", "kind": "missing_blend", "message": f"Blend file not found: {blend_path}"},
                1,
            )
        cmd.append(str(blend_path))
    if args.out_dir:
        Path(args.out_dir).resolve().mkdir(parents=True, exist_ok=True)

    cmd.extend(["--python-exit-code", "1", "--python", str(script_path)])
    extra = list(args.extra or [])
    if extra and extra[0] == "--":
        extra = extra[1:]
    if extra:
        cmd.append("--")
        cmd.extend(extra)

    t0 = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=args.timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return _emit_json(
            {"status": "error", "kind": "timeout", "message": f"Script timed out after {args.timeout}s."},
            1,
        )
    elapsed = round(time.monotonic() - t0, 2)
    ok = proc.returncode == 0
    return _emit_json(
        {
            "status": "ok" if ok else "error",
            "exit_code": proc.returncode,
            "elapsed_seconds": elapsed,
            "stdout_tail": (proc.stdout or "").splitlines()[-25:],
            "stderr_tail": (proc.stderr or "").splitlines()[-25:],
        },
        0 if ok else 1,
    )


def cmd_sheet(args: argparse.Namespace) -> int:
    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    if not ffmpeg_bin:
        return _emit_json(
            {"status": "error", "kind": "missing_tool", "message": "FFmpeg not found."},
            1,
        )
    imgs = [Path(p).resolve() for p in args.images]
    out = Path(args.out).resolve()
    try:
        sheet = build_contact_sheet(imgs, out, ffmpeg_bin, cols=args.cols, target_width=args.width)
    except Exception as exc:
        return _emit_json({"status": "error", "kind": "sheet_failed", "message": str(exc)}, 1)
    return _emit_json({"status": "ok", "contact_sheet": str(sheet), "tile_count": len(imgs)}, 0)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="blender_previs.py",
        description="Headless Blender 5.3+ pre-visualization tool for AI filmmaking.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_doc = sub.add_parser("doctor", help="Check Blender and FFmpeg installation.")
    p_doc.set_defaults(func=cmd_doctor)

    p_ren = sub.add_parser("render", help="Render pre-vis passes from a JSON shot spec.")
    p_ren.add_argument("spec", help="Path to shot spec JSON file.")
    p_ren.add_argument("--out-dir", required=True, help="Output directory for rendered assets.")
    p_ren.add_argument("--passes", help="Comma-separated passes override.")
    p_ren.add_argument("--draft", action="store_true", help="Render at 50%% resolution.")
    p_ren.add_argument("--contact-sheet", action="store_true", help="Generate contact_sheet.png.")
    p_ren.add_argument("--dry-run", action="store_true", help="Validate spec and print plan only.")
    p_ren.add_argument("--overwrite", action="store_true", help="Overwrite existing files.")
    p_ren.add_argument("--timeout", type=int, default=300, help="Render timeout in seconds.")
    p_ren.set_defaults(func=cmd_render)

    p_run = sub.add_parser("run", help="Execute a custom bpy script safely in headless Blender.")
    p_run.add_argument("script", help="Path to Python bpy script.")
    p_run.add_argument("--blend", help="Optional .blend file to open (--disable-autoexec).")
    p_run.add_argument("--out-dir", help="Optional output directory to pre-create.")
    p_run.add_argument("--timeout", type=int, default=300, help="Execution timeout in seconds.")
    p_run.add_argument("extra", nargs=argparse.REMAINDER, help="Extra arguments passed after --.")
    p_run.set_defaults(func=cmd_run)

    p_sht = sub.add_parser("sheet", help="Stitch PNG passes into a single contact sheet.")
    p_sht.add_argument("images", nargs="+", help="Input image paths.")
    p_sht.add_argument("--out", required=True, help="Output contact sheet PNG path.")
    p_sht.add_argument("--cols", type=int, default=None, help="Grid columns.")
    p_sht.add_argument("--width", type=int, default=1920, help="Target sheet width in pixels.")
    p_sht.set_defaults(func=cmd_sheet)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
