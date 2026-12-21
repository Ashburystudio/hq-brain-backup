#!/usr/bin/env python3
"""Pre-production logic scanner & post-render visual reality auditor for AI filmmaking."""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

VALID_TOD = {"night", "day", "interior_dark"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}

RISK_PATTERNS: dict[str, re.Pattern[str]] = {
    "vehicle_traffic": re.compile(
        r"\b(car|cars|vehicle|truck|sedan|suv|windshield|windscreen|steering wheel|dashboard|"
        r"traffic light|stoplight|intersection|crosswalk|lane|highway|freeway|driving|drives|"
        r"reverse|reversing|backwards|rearview|headlight|taillight|brake light|tire|wheel)\b",
        re.IGNORECASE,
    ),
    "solid_clipping": re.compile(
        r"\b(reach(?:es|ing)? through|lean(?:s|ing)? out|stick(?:s|ing)? .* out|windshield|"
        r"closed window|rolled[- ]up|doorway|opens? (?:the )?door|hands on (?:the )?wheel|"
        r"passes? .* across|grabs? (?:the )?(?:wheel|handle|door))\b",
        re.IGNORECASE,
    ),
    "reflection_mirror": re.compile(
        r"\b(mirror|rearview|side mirror|reflection|reflects|reflected|puddle reflection|window reflection)\b",
        re.IGNORECASE,
    ),
    "anatomy_gravity": re.compile(
        r"\b(climb(?:s|ing)?|stairs|staircase|running|sprinting|leaps?|jumps?|falling|"
        r"floating|hovering|crowd|typing|writing|holding (?:a )?(?:cup|mug|glass|phone|gun|knife|bottle))\b",
        re.IGNORECASE,
    ),
    "continuity_markers": re.compile(
        r"\b(blood|bleeding|scar|bruise|wound|wet|soaked|dry|dropped|drops|picks up|picked up|"
        r"puts down|pocket|left hand|right hand|left side|right side|screen left|screen right|"
        r"damaged|shattered|cracked|broken|missing)\b",
        re.IGNORECASE,
    ),
}

SCENE_HEADER_RE = re.compile(
    r"^\s*(?:#{1,4}\s*.*|(?:INT\.|EXT\.|INT\./EXT\.|SCENE\s+\d+|SHOT\s+\d+|BEAT\s+\d+).*)$",
    re.IGNORECASE,
)
NIGHT_WORDS_RE = re.compile(
    r"\b(night|midnight|late night|nighttime|nocturnal|3\s*a\.?m\.?|2\s*a\.?m\.?|pitch black|moonlit)\b",
    re.IGNORECASE,
)
DAY_WORDS_RE = re.compile(
    r"\b(day|daylight|daytime|noon|midday|morning sun|afternoon sun|broad daylight|bright sky)\b",
    re.IGNORECASE,
)
DAYLIGHT_LEAK_WORDS_RE = re.compile(
    r"\b(sunlight|sunbeam|midday sun|bright daylight|blue sky|afternoon sun|broad daylight|harsh sun)\b",
    re.IGNORECASE,
)
DARK_CONFLICT_WORDS_RE = re.compile(
    r"\b(moonlight|starlight|pitch black|midnight sky|neon-lit night)\b",
    re.IGNORECASE,
)


def _emit(payload: dict[str, Any], code: int = 0) -> int:
    print(json.dumps(payload, indent=2))
    return code


def find_binary(name: str, env_var: str) -> str | None:
    val = os.environ.get(env_var)
    if val and Path(val).is_file():
        return str(Path(val).resolve())
    return shutil.which(name)


def find_font() -> str | None:
    candidates = [
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ]
    for p in candidates:
        if Path(p).is_file():
            return p
    return None


def _escape_drawtext_path(path_str: str) -> str:
    return path_str.replace("\\", "/").replace(":", r"\:")


def _escape_drawtext_text(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(":", r"\:")
        .replace("'", r"\'")
        .replace("%", r"\%")
    )


def get_version(binary: str | None) -> str | None:
    if not binary:
        return None
    try:
        res = subprocess.run([binary, "-version"], capture_output=True, text=True, timeout=10, check=False)
        for line in (res.stdout or "").splitlines():
            if line.strip():
                return line.strip()
    except Exception:
        return None
    return None


def probe_media(ffprobe_bin: str, media_path: Path) -> dict[str, Any]:
    res = subprocess.run(
        [
            ffprobe_bin,
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration",
            "-show_entries",
            "format=duration",
            "-of",
            "json",
            str(media_path),
        ],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    if res.returncode != 0:
        raise RuntimeError(f"ffprobe failed on {media_path}: {(res.stderr or '').strip()}")
    data = json.loads(res.stdout or "{}")
    streams = data.get("streams") or []
    if not streams:
        raise RuntimeError(f"No video/image stream found in {media_path}")
    st = streams[0]
    fmt = data.get("format") or {}
    dur_raw = st.get("duration") or fmt.get("duration")
    duration = float(dur_raw) if dur_raw not in (None, "N/A") else 0.0

    fps_str = st.get("avg_frame_rate") or st.get("r_frame_rate") or "0/1"
    fps = 0.0
    if "/" in str(fps_str):
        num, den = str(fps_str).split("/", 1)
        if float(den) > 0:
            fps = round(float(num) / float(den), 3)
    return {
        "codec": st.get("codec_name"),
        "width": int(st.get("width", 0)),
        "height": int(st.get("height", 0)),
        "fps": fps,
        "duration": round(duration, 4),
        "nb_frames": int(st["nb_frames"]) if str(st.get("nb_frames", "")).isdigit() else None,
    }


def tile_images(
    items: list[tuple[Path, str | None]],
    out_path: Path,
    ffmpeg_bin: str,
    ffprobe_bin: str,
    cols: int | None = None,
    target_width: int = 1920,
    font_path: str | None = None,
) -> Path:
    """Scale, badge-label, and tile images into a single inspection contact sheet."""
    if not items:
        raise ValueError("No images to tile.")
    n = len(items)
    if cols is None:
        if n <= 3:
            cols = n
        elif n == 4:
            cols = 2
        elif n <= 9:
            cols = 3
        else:
            cols = 4
    cols = max(1, min(cols, n))
    rows = math.ceil(n / cols)

    first_info = probe_media(ffprobe_bin, items[0][0])
    iw, ih = max(1, first_info["width"]), max(1, first_info["height"])
    tile_w = max(240, (target_width // cols) & ~1)
    tile_h = max(160, int(round(tile_w * (ih / iw))) & ~1)
    font_size = max(14, min(26, int(round(tile_w * 0.042))))

    cmd: list[str] = [ffmpeg_bin, "-y"]
    for img_path, _label in items:
        cmd.extend(["-i", str(img_path)])

    filters: list[str] = []
    labels_out: list[str] = []
    escaped_font = _escape_drawtext_path(font_path) if font_path else None

    for idx, (_img_path, badge) in enumerate(items):
        tag = f"v{idx}"
        chain = (
            f"[{idx}:v]scale={tile_w}:{tile_h}:force_original_aspect_ratio=decrease,"
            f"pad={tile_w}:{tile_h}:(ow-iw)/2:(oh-ih)/2:color=0x161616,setsar=1"
        )
        if badge and escaped_font:
            esc_txt = _escape_drawtext_text(badge)
            chain += (
                f",drawtext=fontfile='{escaped_font}':text='{esc_txt}':"
                f"x=8:y=8:fontsize={font_size}:fontcolor=white:"
                f"box=1:boxcolor=black@0.75:boxborderw=5"
            )
        filters.append(f"{chain}[{tag}]")
        labels_out.append(f"[{tag}]")

    if n == 1:
        filter_complex = filters[0].replace("[v0]", "[out]")
    else:
        concat_s = f"{''.join(labels_out)}concat=n={n}:v=1:a=0[stacked]"
        tile_s = f"[stacked]tile={cols}x{rows}:padding=8:margin=8:color=0x101010[out]"
        filter_complex = ";".join(filters + [concat_s, tile_s])

    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd.extend(["-filter_complex", filter_complex, "-map", "[out]", "-frames:v", "1", str(out_path)])
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=90, check=False)
    if res.returncode != 0 or not out_path.is_file():
        raise RuntimeError(f"FFmpeg tile failed (exit {res.returncode}): {(res.stderr or '')[-500:]}")
    return out_path


def cmd_doctor(_args: argparse.Namespace) -> int:
    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    font = find_font()
    ok = bool(ffmpeg_bin and ffprobe_bin)
    return _emit(
        {
            "ok": ok,
            "ffmpeg": {"path": ffmpeg_bin, "version": get_version(ffmpeg_bin)},
            "ffprobe": {"path": ffprobe_bin, "version": get_version(ffprobe_bin)},
            "font": font,
        },
        0 if ok else 1,
    )


def cmd_preflight_script(args: argparse.Namespace) -> int:
    path = Path(args.file).resolve()
    if not path.is_file():
        return _emit({"status": "error", "kind": "missing_file", "message": f"File not found: {path}"}, 1)

    raw = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".json":
        try:
            raw = json.dumps(json.loads(raw), indent=2)
        except Exception:
            pass

    lines = raw.splitlines()
    risk_counts: dict[str, int] = {k: 0 for k in RISK_PATTERNS}
    flagged_lines: list[dict[str, Any]] = []
    tod_conflicts: list[dict[str, Any]] = []

    current_scene = "Top / Document"
    scene_tod = "unknown"

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        if SCENE_HEADER_RE.match(stripped):
            current_scene = stripped[:100]
            if NIGHT_WORDS_RE.search(stripped):
                scene_tod = "night"
            elif DAY_WORDS_RE.search(stripped):
                scene_tod = "day"

        # Check line-level TOD conflict against current scene TOD
        if scene_tod == "night" and DAYLIGHT_LEAK_WORDS_RE.search(stripped):
            m = DAYLIGHT_LEAK_WORDS_RE.search(stripped)
            tod_conflicts.append(
                {
                    "line": idx,
                    "scene": current_scene,
                    "expected_tod": "night",
                    "conflict_term": m.group(0) if m else "daylight",
                    "excerpt": stripped[:140],
                }
            )
        elif scene_tod == "day" and DARK_CONFLICT_WORDS_RE.search(stripped):
            m = DARK_CONFLICT_WORDS_RE.search(stripped)
            tod_conflicts.append(
                {
                    "line": idx,
                    "scene": current_scene,
                    "expected_tod": "day",
                    "conflict_term": m.group(0) if m else "night",
                    "excerpt": stripped[:140],
                }
            )

        line_hits: dict[str, list[str]] = {}
        for cat, pat in RISK_PATTERNS.items():
            matches = sorted({m.group(0).lower() for m in pat.finditer(stripped)})
            if matches:
                risk_counts[cat] += 1
                line_hits[cat] = matches

        if line_hits and len(flagged_lines) < 60:
            flagged_lines.append(
                {
                    "line": idx,
                    "scene": current_scene,
                    "categories": line_hits,
                    "excerpt": stripped[:150],
                }
            )

    previs_reasons: list[str] = []
    if risk_counts["vehicle_traffic"] > 0:
        previs_reasons.append(f"vehicle/traffic geometry ({risk_counts['vehicle_traffic']} lines)")
    if risk_counts["solid_clipping"] > 0:
        previs_reasons.append(f"solid-boundary interaction/clipping risk ({risk_counts['solid_clipping']} lines)")
    if risk_counts["reflection_mirror"] > 0:
        previs_reasons.append(f"mirror/reflection geometry ({risk_counts['reflection_mirror']} lines)")
    if risk_counts["anatomy_gravity"] >= 2:
        previs_reasons.append(f"complex anatomy/gravity poses ({risk_counts['anatomy_gravity']} lines)")

    return _emit(
        {
            "status": "ok",
            "file": str(path),
            "line_count": len(lines),
            "risk_summary": risk_counts,
            "tod_conflicts": tod_conflicts,
            "recommend_blender_previs": bool(previs_reasons),
            "previs_reasons": previs_reasons,
            "flagged_lines": flagged_lines,
        },
        0,
    )


def extract_frame_at(ffmpeg_bin: str, video_path: Path, timestamp_s: float, out_png: Path) -> None:
    for offset in (0.0, -0.10, -0.25):
        t = max(0.0, timestamp_s + offset)
        pre_seek = max(0.0, t - 1.5)
        fine_seek = t - pre_seek
        cmd = [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-ss",
            f"{pre_seek:.4f}",
            "-i",
            str(video_path),
            "-ss",
            f"{fine_seek:.4f}",
            "-frames:v",
            "1",
            str(out_png),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30, check=False)
        if res.returncode == 0 and out_png.is_file() and out_png.stat().st_size > 0:
            return
    raise RuntimeError(f"Failed to extract frame near {timestamp_s:.2f}s: {(res.stderr or '').strip()}")


def cmd_extract_video(args: argparse.Namespace) -> int:
    video_path = Path(args.video).resolve()
    if not video_path.is_file():
        return _emit({"status": "error", "kind": "missing_file", "message": f"Video not found: {video_path}"}, 1)

    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    if not ffmpeg_bin or not ffprobe_bin:
        return _emit({"status": "error", "kind": "missing_tool", "message": "FFmpeg/ffprobe required."}, 1)

    out_dir = Path(args.out_dir).resolve()
    strip_out = out_dir / "strip.png"
    manifest_out = out_dir / "manifest.json"
    if not args.overwrite and strip_out.exists():
        return _emit(
            {
                "status": "error",
                "kind": "output_exists",
                "message": "strip.png already exists; pass --overwrite or use a new --out-dir.",
            },
            2,
        )

    t0 = time.monotonic()
    info = probe_media(ffprobe_bin, video_path)
    dur = max(0.05, info["duration"])

    if args.fps is not None:
        count = max(1, min(36, int(math.ceil(dur * args.fps))))
    else:
        count = max(1, min(36, int(args.frames)))

    if count == 1:
        timestamps = [0.0]
    else:
        fps_val = max(1.0, float(info.get("fps") or 24.0))
        end_pad = max(0.05, 1.15 / fps_val)
        end_t = max(0.02, dur - end_pad)
        timestamps = [round(end_t * (i / (count - 1)), 3) for i in range(count)]

    out_dir.mkdir(parents=True, exist_ok=True)
    font = None if args.no_labels else find_font()

    def _run_extract(frames_dir: Path) -> None:
        items: list[tuple[Path, str | None]] = []
        for idx, ts in enumerate(timestamps, start=1):
            png_p = frames_dir / f"frame_{idx:02d}_{ts:.2f}s.png"
            extract_frame_at(ffmpeg_bin, video_path, ts, png_p)
            badge = None if args.no_labels else f"F{idx:02d} {ts:.2f}s"
            items.append((png_p, badge))
        tile_images(
            items,
            strip_out,
            ffmpeg_bin,
            ffprobe_bin,
            cols=args.cols,
            target_width=args.width,
            font_path=font,
        )

    if args.keep_frames:
        fdir = out_dir / "frames"
        fdir.mkdir(parents=True, exist_ok=True)
        _run_extract(fdir)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            _run_extract(Path(tmp))

    manifest = {
        "video": str(video_path),
        "video_probe": info,
        "sampled_frames": len(timestamps),
        "timestamps_s": timestamps,
        "strip_png": str(strip_out),
    }
    manifest_out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    return _emit(
        {
            "status": "ok",
            **manifest,
            "elapsed_seconds": round(time.monotonic() - t0, 2),
        },
        0,
    )


def cmd_extract_cuts(args: argparse.Namespace) -> int:
    video_path = Path(args.video).resolve()
    if not video_path.is_file():
        return _emit({"status": "error", "kind": "missing_file", "message": f"Video not found: {video_path}"}, 1)

    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    if not ffmpeg_bin or not ffprobe_bin:
        return _emit({"status": "error", "kind": "missing_tool", "message": "FFmpeg/ffprobe required."}, 1)

    out_dir = Path(args.out_dir).resolve()
    sheet_out = out_dir / "cuts_sheet.png"
    if not args.overwrite and sheet_out.exists():
        return _emit(
            {
                "status": "error",
                "kind": "output_exists",
                "message": "cuts_sheet.png already exists; pass --overwrite or use a new --out-dir.",
            },
            2,
        )

    t0 = time.monotonic()
    info = probe_media(ffprobe_bin, video_path)
    dur = max(0.1, info["duration"])

    res = subprocess.run(
        [
            ffmpeg_bin,
            "-i",
            str(video_path),
            "-vf",
            f"select='gt(scene,{args.threshold})',showinfo",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    cut_times: list[float] = []
    for m in re.finditer(r"pts_time:([0-9]+(?:\.[0-9]+)?)", res.stderr or ""):
        t_val = round(float(m.group(1)), 3)
        if not cut_times or (t_val - cut_times[-1]) > 0.2:
            cut_times.append(t_val)

    if not cut_times:
        return _emit(
            {
                "status": "ok",
                "video": str(video_path),
                "cuts_detected": 0,
                "cut_times_s": [],
                "cuts_sheet": None,
                "recommendation": "Single continuous shot; run extract-video to inspect motion direction and frames.",
                "elapsed_seconds": round(time.monotonic() - t0, 2),
            },
            0,
        )

    cut_times = cut_times[:16]
    out_dir.mkdir(parents=True, exist_ok=True)
    font = find_font()

    fps_val = max(1.0, float(info.get("fps") or 24.0))
    pre_step = max(0.08, 1.5 / fps_val)
    post_step = max(0.04, 0.5 / fps_val)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        items: list[tuple[Path, str | None]] = []
        for idx, tc in enumerate(cut_times, start=1):
            t_pre = max(0.0, round(tc - pre_step, 3))
            t_post = min(max(0.04, dur - pre_step), round(tc + post_step, 3))
            pre_p = tmp_dir / f"cut_{idx:02d}_a_pre.png"
            post_p = tmp_dir / f"cut_{idx:02d}_b_post.png"
            extract_frame_at(ffmpeg_bin, video_path, t_pre, pre_p)
            extract_frame_at(ffmpeg_bin, video_path, t_post, post_p)
            items.append((pre_p, f"CUT{idx:02d} BEFORE {t_pre:.2f}s"))
            items.append((post_p, f"CUT{idx:02d} AFTER {t_post:.2f}s"))

        tile_images(
            items,
            sheet_out,
            ffmpeg_bin,
            ffprobe_bin,
            cols=2,
            target_width=args.width,
            font_path=font,
        )

    return _emit(
        {
            "status": "ok",
            "video": str(video_path),
            "cuts_detected": len(cut_times),
            "cut_times_s": cut_times,
            "cuts_sheet": str(sheet_out),
            "elapsed_seconds": round(time.monotonic() - t0, 2),
        },
        0,
    )


def _measure_zone_luma(
    ffmpeg_bin: str,
    media_path: Path,
    crop_expr: str,
    vf_prefix: str,
) -> list[dict[str, float]]:
    vf = f"{vf_prefix},{crop_expr},signalstats,metadata=mode=print:file=-" if vf_prefix else f"{crop_expr},signalstats,metadata=mode=print:file=-"
    res = subprocess.run(
        [ffmpeg_bin, "-v", "error", "-i", str(media_path), "-vf", vf, "-f", "null", "-"],
        capture_output=True,
        text=True,
        timeout=45,
        check=False,
    )
    if res.returncode != 0:
        raise RuntimeError(f"signalstats failed: {(res.stderr or '').strip()}")

    frames: list[dict[str, float]] = []
    cur: dict[str, float] = {}
    for line in (res.stdout or "").splitlines():
        line = line.strip()
        if line.startswith("frame:"):
            if cur:
                frames.append(cur)
            cur = {}
            m = re.search(r"pts_time:([0-9]+(?:\.[0-9]+)?)", line)
            if m:
                cur["t"] = round(float(m.group(1)), 3)
        elif line.startswith("lavfi.signalstats.YAVG="):
            cur["yavg"] = round(float(line.split("=", 1)[1]), 2)
        elif line.startswith("lavfi.signalstats.YMAX="):
            cur["ymax"] = round(float(line.split("=", 1)[1]), 2)
    if cur:
        frames.append(cur)
    return frames


def cmd_lighting_audit(args: argparse.Namespace) -> int:
    media_path = Path(args.media).resolve()
    if not media_path.is_file():
        return _emit({"status": "error", "kind": "missing_file", "message": f"Media not found: {media_path}"}, 1)

    if args.expected_tod not in VALID_TOD:
        return _emit(
            {
                "status": "error",
                "kind": "invalid_arg",
                "message": f"Invalid --expected-tod '{args.expected_tod}'. Valid: {sorted(VALID_TOD)}",
            },
            1,
        )

    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    if not ffmpeg_bin or not ffprobe_bin:
        return _emit({"status": "error", "kind": "missing_tool", "message": "FFmpeg/ffprobe required."}, 1)

    info = probe_media(ffprobe_bin, media_path)
    is_image = media_path.suffix.lower() in IMAGE_EXTS or info["duration"] <= 0.05

    vf_prefix = ""
    if not is_image:
        samples = max(2, min(16, int(args.samples)))
        rate = samples / max(0.1, info["duration"])
        vf_prefix = f"fps={rate:.4f}"

    zones = {
        "top_left": "crop=iw*0.25:ih*0.25:0:0",
        "top_right": "crop=iw*0.25:ih*0.25:iw*0.75:0",
        "bottom_left": "crop=iw*0.25:ih*0.25:0:ih*0.75",
        "bottom_right": "crop=iw*0.25:ih*0.25:iw*0.75:ih*0.75",
        "center": "crop=iw*0.40:ih*0.40:iw*0.30:ih*0.30",
    }

    zone_stats: dict[str, Any] = {}
    flags: list[dict[str, Any]] = []
    corner_thresh = float(args.corner_luma_threshold)

    for zname, crop_expr in zones.items():
        rows = _measure_zone_luma(ffmpeg_bin, media_path, crop_expr, vf_prefix)
        yavgs = [r.get("yavg", 0.0) for r in rows]
        ymaxs = [r.get("ymax", 0.0) for r in rows]
        max_yavg = round(max(yavgs), 2) if yavgs else 0.0
        min_yavg = round(min(yavgs), 2) if yavgs else 0.0
        mean_yavg = round(sum(yavgs) / len(yavgs), 2) if yavgs else 0.0
        zone_stats[zname] = {
            "samples": len(rows),
            "mean_yavg": mean_yavg,
            "max_yavg": max_yavg,
            "min_yavg": min_yavg,
            "peak_ymax": round(max(ymaxs), 2) if ymaxs else 0.0,
        }

        if args.expected_tod in ("night", "interior_dark") and zname != "center":
            if max_yavg >= corner_thresh:
                flags.append(
                    {
                        "code": "SUSPECT_DAYLIGHT_LEAK",
                        "zone": zname,
                        "measured_max_yavg": max_yavg,
                        "threshold": corner_thresh,
                        "detail": f"Corner '{zname}' hit YAVG={max_yavg} in expected '{args.expected_tod}' scene.",
                    }
                )

        if len(yavgs) >= 2:
            max_jump = max(abs(yavgs[i] - yavgs[i - 1]) for i in range(1, len(yavgs)))
            if max_jump >= 35.0:
                flags.append(
                    {
                        "code": "SUSPECT_LIGHTING_FLICKER_OR_SHIFT",
                        "zone": zname,
                        "delta_yavg": round(max_jump, 2),
                        "detail": f"Abrupt luminance jump ({max_jump:.1f}) in '{zname}' across sampled frames.",
                    }
                )

    if args.expected_tod == "day":
        brightest = max((z["max_yavg"] for z in zone_stats.values()), default=0.0)
        if brightest < 45.0:
            flags.append(
                {
                    "code": "SUSPECT_UNDEREXPOSED_DAY",
                    "measured_max_yavg": brightest,
                    "detail": "Expected daylight scene has very low luminance across all zones.",
                }
            )

    verdict = "REVIEW_REQUIRED" if flags else "CLEAN"
    return _emit(
        {
            "status": "ok",
            "media": str(media_path),
            "expected_tod": args.expected_tod,
            "verdict": verdict,
            "flags": flags,
            "zones": zone_stats,
        },
        0,
    )


def cmd_extract_stills(args: argparse.Namespace) -> int:
    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    if not ffmpeg_bin or not ffprobe_bin:
        return _emit({"status": "error", "kind": "missing_tool", "message": "FFmpeg/ffprobe required."}, 1)

    paths = [Path(p).resolve() for p in args.images]
    for p in paths:
        if not p.is_file():
            return _emit({"status": "error", "kind": "missing_file", "message": f"Image not found: {p}"}, 1)

    out_path = Path(args.out).resolve()
    font = None if args.no_labels else find_font()
    items = [(p, None if args.no_labels else f"{i:02d} {p.stem[:24]}") for i, p in enumerate(paths, start=1)]
    tile_images(items, out_path, ffmpeg_bin, ffprobe_bin, cols=args.cols, target_width=args.width, font_path=font)
    return _emit({"status": "ok", "sheet": str(out_path), "tile_count": len(items)}, 0)


def _parse_box(box_str: str) -> tuple[float, float, float, float]:
    parts = [float(x.strip()) for x in box_str.split(",")]
    if len(parts) != 4:
        raise ValueError(f"Expected x0,y0,x1,y1 got: {box_str}")
    x0, y0, x1, y1 = parts
    if not (0.0 <= x0 < x1 <= 1.0 and 0.0 <= y0 < y1 <= 1.0):
        raise ValueError(f"ROI coords must satisfy 0<=x0<x1<=1 and 0<=y0<y1<=1: {box_str}")
    return x0, y0, x1, y1


def cmd_parked_roi_check(args: argparse.Namespace) -> int:
    try:
        import numpy as np
        from PIL import Image
    except ImportError as exc:
        return _emit({"status": "error", "kind": "missing_dep", "message": f"Pillow and NumPy required: {exc}"}, 1)

    video_path = Path(args.video).resolve()
    if not video_path.is_file():
        return _emit({"status": "error", "kind": "missing_file", "message": f"Video not found: {video_path}"}, 1)

    ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
    ffprobe_bin = find_binary("ffprobe", "FFPROBE_BIN")
    if not ffmpeg_bin or not ffprobe_bin:
        return _emit({"status": "error", "kind": "missing_tool", "message": "FFmpeg/ffprobe required."}, 1)

    raw_rois = args.roi or ["0.05,0.15,0.30,0.50", "0.70,0.15,0.95,0.50"]
    rois = [_parse_box(r) for r in raw_rois]
    info = probe_media(ffprobe_bin, video_path)
    dur = max(0.2, float(info["duration"]))
    n_samples = max(2, min(12, int(args.samples)))
    end_t = max(0.15, dur - 0.15)
    times = [round(0.10 + (end_t - 0.10) * (i / (n_samples - 1)), 3) for i in range(n_samples)]

    frames_rgb: list[np.ndarray] = []
    with tempfile.TemporaryDirectory() as td:
        for i, ts in enumerate(times):
            png_p = Path(td) / f"roi_{i:02d}.png"
            extract_frame_at(ffmpeg_bin, video_path, ts, png_p)
            frames_rgb.append(np.asarray(Image.open(png_p).convert("RGB"), dtype=np.float32))

    h, w, _ = frames_rgb[0].shape
    roi_results: list[dict[str, Any]] = []
    overall_max = 0.0
    for idx, (u0, v0, u1, v1) in enumerate(rois):
        x0, y0, x1, y1 = int(u0 * w), int(v0 * h), int(u1 * w), int(v1 * h)
        base = frames_rgb[0][y0:y1, x0:x1]
        diffs = [round(float(np.mean(np.abs(base - f[y0:y1, x0:x1]))), 2) for f in frames_rgb[1:]]
        rmax = max(diffs) if diffs else 0.0
        overall_max = max(overall_max, rmax)
        roi_results.append({"index": idx, "box": [u0, v0, u1, v1], "diffs_vs_t0": diffs, "max_absdiff": rmax})

    verdict = "PASS" if overall_max < args.threshold else "P0_FAIL_PARALLAX"
    return _emit(
        {
            "status": "ok",
            "video": str(video_path),
            "times": times,
            "threshold": args.threshold,
            "max_absdiff": overall_max,
            "verdict": verdict,
            "rois": roi_results,
        },
        0 if verdict == "PASS" else 3,
    )


def cmd_uv_zoom_probe(args: argparse.Namespace) -> int:
    try:
        from PIL import Image, ImageDraw
    except ImportError as exc:
        return _emit({"status": "error", "kind": "missing_dep", "message": f"Pillow required: {exc}"}, 1)

    media_path = Path(args.media).resolve()
    if not media_path.is_file():
        return _emit({"status": "error", "kind": "missing_file", "message": f"Media not found: {media_path}"}, 1)

    u0, v0, u1, v1 = _parse_box(args.crop)
    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        if media_path.suffix.lower() in IMAGE_EXTS:
            src_png = media_path
        else:
            ffmpeg_bin = find_binary("ffmpeg", "FFMPEG_BIN")
            if not ffmpeg_bin:
                return _emit({"status": "error", "kind": "missing_tool", "message": "FFmpeg required for video."}, 1)
            src_png = Path(td) / "probe_src.png"
            extract_frame_at(ffmpeg_bin, media_path, args.time, src_png)

        im = Image.open(src_png).convert("RGB")
        W, H = im.size
        pw, ph = args.width, args.height
        crop = im.crop((int(u0 * W), int(v0 * H), int(u1 * W), int(v1 * H))).resize((pw, ph), Image.NEAREST)
        draw = ImageDraw.Draw(crop)
        step_milli = max(1, int(round(args.step * 1000)))
        for ui in range(int(round(u0 * 1000)), int(round(u1 * 1000)) + 1, step_milli):
            u = ui / 1000.0
            x = int((u - u0) / (u1 - u0) * pw)
            if 0 <= x < pw:
                major = (ui % (step_milli * 2) == 0)
                draw.line([(x, 0), (x, ph)], fill=(0, 255, 255) if major else (60, 150, 150), width=1)
                if ui % (step_milli * 4) == 0:
                    draw.text((x + 2, 18), f"{u:.2f}", fill=(255, 255, 0))
        for vi in range(int(round(v0 * 1000)), int(round(v1 * 1000)) + 1, step_milli):
            v = vi / 1000.0
            y = int((v - v0) / (v1 - v0) * ph)
            if 0 <= y < ph:
                major = (vi % (step_milli * 2) == 0)
                draw.line([(0, y), (pw, y)], fill=(0, 255, 255) if major else (60, 150, 150), width=1)
                if vi % (step_milli * 4) == 0:
                    draw.text((4, y + 2), f"{v:.2f}", fill=(255, 255, 0))
        crop.save(out_path)

    return _emit({"status": "ok", "out": str(out_path), "media": str(media_path), "crop": [u0, v0, u1, v1], "step": args.step}, 0)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="reality_scan.py",
        description="Pre-production logic & post-render visual reality auditor.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    p_doc = sub.add_parser("doctor", help="Check FFmpeg, ffprobe, and label font availability.")
    p_doc.set_defaults(func=cmd_doctor)

    p_pre = sub.add_parser("preflight-script", help="Scan script/shotlist for AI-physics traps & TOD conflicts.")
    p_pre.add_argument("file", help="Path to script, treatment, or shot list (.md, .txt, .json).")
    p_pre.set_defaults(func=cmd_preflight_script)

    p_vid = sub.add_parser("extract-video", help="Sample a video chronologically into a timestamped strip.")
    p_vid.add_argument("video", help="Input video file.")
    p_vid.add_argument("--out-dir", required=True, help="Output directory for strip.png & manifest.json.")
    p_vid.add_argument("--frames", type=int, default=12, help="Number of frames to sample (1..36).")
    p_vid.add_argument("--fps", type=float, default=None, help="Sample rate in fps (overrides --frames).")
    p_vid.add_argument("--cols", type=int, default=4, help="Grid columns (default 4).")
    p_vid.add_argument("--width", type=int, default=1920, help="Sheet width in pixels.")
    p_vid.add_argument("--keep-frames", action="store_true", help="Keep individual PNG frames in frames/.")
    p_vid.add_argument("--no-labels", action="store_true", help="Omit timestamp corner badges.")
    p_vid.add_argument("--overwrite", action="store_true", help="Overwrite existing strip.png.")
    p_vid.set_defaults(func=cmd_extract_video)

    p_cut = sub.add_parser("extract-cuts", help="Detect shot cuts and tile Before/After cut-boundary pairs.")
    p_cut.add_argument("video", help="Input video file.")
    p_cut.add_argument("--out-dir", required=True, help="Output directory for cuts_sheet.png.")
    p_cut.add_argument("--threshold", type=float, default=0.30, help="FFmpeg scene-cut threshold (0.1..0.9).")
    p_cut.add_argument("--width", type=int, default=1920, help="Sheet width in pixels.")
    p_cut.add_argument("--overwrite", action="store_true", help="Overwrite existing cuts_sheet.png.")
    p_cut.set_defaults(func=cmd_extract_cuts)

    p_lit = sub.add_parser("lighting-audit", help="Audit 5 image/video zones for daylight leaks or luma shifts.")
    p_lit.add_argument("media", help="Image or video file.")
    p_lit.add_argument("--expected-tod", required=True, help="Expected lighting: night | day | interior_dark.")
    p_lit.add_argument("--samples", type=int, default=6, help="Frames to sample for videos.")
    p_lit.add_argument("--corner-luma-threshold", type=float, default=125.0, help="Corner YAVG alert threshold (0..255).")
    p_lit.set_defaults(func=cmd_lighting_audit)

    p_stl = sub.add_parser("extract-stills", help="Tile still images with numbered badges into one sheet.")
    p_stl.add_argument("images", nargs="+", help="Input still image paths.")
    p_stl.add_argument("--out", required=True, help="Output sheet PNG path.")
    p_stl.add_argument("--cols", type=int, default=None, help="Grid columns.")
    p_stl.add_argument("--width", type=int, default=1920, help="Sheet width in pixels.")
    p_stl.add_argument("--no-labels", action="store_true", help="Omit filename badges.")
    p_stl.set_defaults(func=cmd_extract_stills)

    p_prk = sub.add_parser("parked-roi-check", help="Detect exterior parallax/driving background in stationary cabin videos.")
    p_prk.add_argument("video", help="Input video file.")
    p_prk.add_argument("--roi", action="append", default=None, help="Normalized crop x0,y0,x1,y1 (repeatable).")
    p_prk.add_argument("--samples", type=int, default=5, help="Number of frames across duration (default 5).")
    p_prk.add_argument("--threshold", type=float, default=4.5, help="Max allowed mean absdiff (default 4.5).")
    p_prk.set_defaults(func=cmd_parked_roi_check)

    p_uvp = sub.add_parser("uv-zoom-probe", help="Generate zoomed fine UV-gridded crop for pixel-exact VFX compositing.")
    p_uvp.add_argument("media", help="Input image or video file.")
    p_uvp.add_argument("--crop", required=True, help="Normalized crop u0,v0,u1,v1.")
    p_uvp.add_argument("--out", required=True, help="Output PNG path.")
    p_uvp.add_argument("--time", type=float, default=1.5, help="Timestamp (s) if input is video.")
    p_uvp.add_argument("--step", type=float, default=0.005, help="UV grid spacing (default 0.005).")
    p_uvp.add_argument("--width", type=int, default=640, help="Output crop width.")
    p_uvp.add_argument("--height", type=int, default=420, help="Output crop height.")
    p_uvp.set_defaults(func=cmd_uv_zoom_probe)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
