#!/usr/bin/env python3
"""Plain-text EDL renderer and deterministic timecode-to-frame mapper.

Uses Python 3.10+ stdlib + local ffmpeg/ffprobe only. Keeps every cut as a
human- and agent-editable JSON edit decision list (`review/edl.json`) and
maps director review-board timecodes back to exact source takes and frames.

Usage:
  py ops/edl_render.py init <project_dir> [--title "..."] [--fps 24]
  py ops/edl_render.py render <project_dir> --cut v01 [--note "..."] [--unchecked "..."]
  py ops/edl_render.py map <project_dir> --cut v01 --timecode 1:55.8
  py ops/edl_render.py map-notes <project_dir> [--cut v01] [--unresolved-only] [--markdown]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def atomic_write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def format_timecode(seconds: float) -> str:
    s = max(0.0, float(seconds))
    mins = int(s // 60)
    rem = s - (mins * 60)
    return f"{mins}:{rem:04.1f}"


def parse_timecode(raw: str, fps: float) -> tuple[float, int]:
    """Parse 'm:ss.s', 'hh:mm:ss.s', seconds float, or 'f:N' into (seconds, frame)."""
    val = raw.strip()
    if val.lower().startswith("f:"):
        frame = int(val[2:].strip())
        if frame < 0:
            raise ValueError(f"Frame index must be >= 0: {raw}")
        return frame / fps, frame

    if ":" in val:
        parts = val.split(":")
        if len(parts) == 2:
            mins, secs = int(parts[0]), float(parts[1])
            time_s = mins * 60.0 + secs
        elif len(parts) == 3:
            hrs, mins, secs = int(parts[0]), int(parts[1]), float(parts[2])
            time_s = hrs * 3600.0 + mins * 60.0 + secs
        else:
            raise ValueError(f"Unsupported timecode format: {raw}")
    else:
        time_s = float(val)

    if time_s < 0:
        raise ValueError(f"Timecode must be >= 0: {raw}")
    frame = int(round(time_s * fps))
    return time_s, frame


def parse_fraction(rate_str: str | None, default: float = 24.0) -> float:
    if not rate_str or rate_str == "0/0":
        return default
    if "/" in rate_str:
        num_s, den_s = rate_str.split("/", 1)
        den = float(den_s)
        return float(num_s) / den if den else default
    return float(rate_str)


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr.strip()}"
        )
    return proc


def probe_media(path: Path) -> dict[str, Any]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_streams",
        "-show_format",
        str(path),
    ]
    proc = run_cmd(cmd)
    info = json.loads(proc.stdout)
    streams = info.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    if not v_stream:
        raise RuntimeError(f"No video stream found in: {path}")
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    fps = parse_fraction(v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate"), 24.0)
    nb_frames_raw = v_stream.get("nb_frames")
    nb_frames = int(nb_frames_raw) if nb_frames_raw and str(nb_frames_raw).isdigit() else None
    dur_raw = v_stream.get("duration") or info.get("format", {}).get("duration")
    duration_s = float(dur_raw) if dur_raw else (nb_frames / fps if nb_frames else 0.0)
    if nb_frames is None and duration_s > 0:
        nb_frames = int(round(duration_s * fps))

    return {
        "fps": fps,
        "nb_frames": nb_frames,
        "duration_s": duration_s,
        "has_audio": a_stream is not None,
        "width": int(v_stream.get("width", 0) or 0),
        "height": int(v_stream.get("height", 0) or 0),
    }


def resolve_take_path(project_dir: Path, take: str) -> Path:
    p = Path(take)
    return p if p.is_absolute() else (project_dir / p).resolve()


def sanitize_cut_id(cut_id: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]", "_", cut_id.strip())
    if not cleaned:
        raise ValueError("Cut ID cannot be empty.")
    return cleaned


def ensure_notes_structure(notes_path: Path, title: str) -> dict[str, Any]:
    if notes_path.exists():
        data = load_json(notes_path)
        data.setdefault("title", title)
        data.setdefault("cuts", {})
        data.setdefault("comments", [])
        return data
    return {"title": title, "cuts": {}, "comments": []}


def cmd_init(args: argparse.Namespace) -> None:
    pdir = Path(args.project_dir).resolve()
    review_dir = pdir / "review"
    cuts_dir = review_dir / "cuts"
    cuts_dir.mkdir(parents=True, exist_ok=True)

    title = args.title or pdir.name
    edl_path = review_dir / "edl.json"
    notes_path = review_dir / "notes.json"
    created: list[str] = []

    if not edl_path.exists():
        atomic_write_json(
            edl_path,
            {
                "title": title,
                "fps": args.fps,
                "width": args.width,
                "height": args.height,
                "segments": [],
            },
        )
        created.append("review/edl.json")

    if not notes_path.exists():
        atomic_write_json(notes_path, {"title": title, "cuts": {}, "comments": []})
        created.append("review/notes.json")

    print(
        json.dumps(
            {
                "status": "ok",
                "project_dir": str(pdir),
                "review_dir": str(review_dir),
                "created": created,
            },
            indent=2,
        )
    )


def render_segment(
    src_path: Path,
    probe: dict[str, Any],
    start_frame: int,
    end_frame: int,
    target_fps: float,
    width: int,
    height: int,
    out_seg: Path,
) -> dict[str, Any]:
    """Trim, scale/pad, normalize audio/silence, and encode one EDL segment."""
    src_fps = probe["fps"]
    start_s = start_frame / src_fps
    end_s = end_frame / src_fps
    target_dur = max(1.0 / target_fps, end_s - start_s)

    vf = (
        f"[0:v]trim=start_frame={start_frame}:end_frame={end_frame},"
        f"setpts=PTS-STARTPTS,fps={target_fps},"
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:black,"
        f"setsar=1,format=yuv420p[v]"
    )

    cmd = ["ffmpeg", "-y", "-i", str(src_path)]
    if probe["has_audio"]:
        af = (
            f"[0:a]atrim=start={start_s:.6f}:end={end_s:.6f},"
            f"asetpts=PTS-STARTPTS,aresample=48000:async=1,"
            f"aformat=channel_layouts=stereo,apad=whole_dur={target_dur:.6f},"
            f"atrim=0:{target_dur:.6f}[a]"
        )
    else:
        cmd.extend(["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"])
        af = f"[1:a]atrim=0:{target_dur:.6f},asetpts=PTS-STARTPTS[a]"

    cmd.extend(
        [
            "-filter_complex",
            f"{vf};{af}",
            "-map",
            "[v]",
            "-map",
            "[a]",
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-g",
            "6",
            "-bf",
            "0",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            str(out_seg),
        ]
    )
    run_cmd(cmd)
    return probe_media(out_seg)


def cmd_render(args: argparse.Namespace) -> None:
    pdir = Path(args.project_dir).resolve()
    edl_path = Path(args.edl)
    if not edl_path.is_absolute():
        edl_path = (pdir / edl_path).resolve()
    if not edl_path.exists():
        raise FileNotFoundError(f"EDL file not found: {edl_path}")

    edl = load_json(edl_path)
    segments = edl.get("segments", [])
    if not segments:
        raise ValueError(f"EDL contains no segments: {edl_path}")

    cut_id = sanitize_cut_id(args.cut)
    fps = float(edl.get("fps", 24))
    width = int(edl.get("width", 1920))
    height = int(edl.get("height", 1080))
    title = str(edl.get("title") or pdir.name)

    cuts_dir = pdir / "review" / "cuts"
    cuts_dir.mkdir(parents=True, exist_ok=True)
    out_mp4 = cuts_dir / f"cut_{cut_id}.mp4"
    out_manifest = cuts_dir / f"cut_{cut_id}.manifest.json"
    if out_mp4.exists() and not args.overwrite:
        raise FileExistsError(
            f"Cut already exists (pass --overwrite to replace): {out_mp4}"
        )

    validated: list[tuple[dict[str, Any], Path, dict[str, Any], int, int]] = []
    for idx, seg in enumerate(segments):
        seg_id = str(seg.get("id") or f"S{idx + 1:02d}")
        take = seg.get("take")
        if not take:
            raise ValueError(f"Segment {seg_id} missing 'take' path.")
        src_path = resolve_take_path(pdir, str(take))
        if not src_path.exists():
            raise FileNotFoundError(f"Segment {seg_id} source not found: {src_path}")

        sf = int(seg["start_frame"])
        ef = int(seg["end_frame"])
        if sf < 0 or ef <= sf:
            raise ValueError(f"Segment {seg_id} invalid frame range {sf}..{ef}.")

        info = probe_media(src_path)
        if info["nb_frames"] and ef > info["nb_frames"] + 1:
            raise ValueError(
                f"Segment {seg_id} end_frame={ef} exceeds source frames ({info['nb_frames']}) in {src_path}"
            )
        validated.append((seg, src_path, info, sf, ef))

    tmp_dir = cuts_dir / f"_tmp_{cut_id}"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True, exist_ok=True)

    timeline_map: list[dict[str, Any]] = []
    concat_files: list[Path] = []
    cursor_frame = 0

    try:
        for idx, (seg, src_path, info, sf, ef) in enumerate(validated):
            seg_id = str(seg.get("id") or f"S{idx + 1:02d}")
            seg_out = tmp_dir / f"seg_{idx:04d}.mp4"
            seg_probe = render_segment(src_path, info, sf, ef, fps, width, height, seg_out)
            rendered_frames = seg_probe["nb_frames"] or int(round((ef - sf) * (fps / info["fps"])))
            concat_files.append(seg_out)

            rel_take = str(seg["take"])
            tl_start = cursor_frame
            tl_end = cursor_frame + rendered_frames
            timeline_map.append(
                {
                    "id": seg_id,
                    "label": str(seg.get("label") or seg_id),
                    "note": str(seg.get("note") or ""),
                    "source_take": rel_take,
                    "source_abs_path": str(src_path),
                    "source_fps": round(info["fps"], 4),
                    "source_start_frame": sf,
                    "source_end_frame": ef,
                    "timeline_start_frame": tl_start,
                    "timeline_end_frame": tl_end,
                    "timeline_start_s": round(tl_start / fps, 4),
                    "timeline_end_s": round(tl_end / fps, 4),
                }
            )
            cursor_frame = tl_end

        list_file = tmp_dir / "concat_list.txt"
        list_lines = [f"file '{p.as_posix()}'" for p in concat_files]
        list_file.write_text("\n".join(list_lines) + "\n", encoding="utf-8")

        raw_concat = tmp_dir / f"concat_{cut_id}.mp4"
        run_cmd(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(list_file),
                "-c:v",
                "libx264",
                "-preset",
                "fast",
                "-crf",
                "20",
                "-pix_fmt",
                "yuv420p",
                "-g",
                "6",
                "-bf",
                "0",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(raw_concat),
            ]
        )

        if args.audio:
            ext_audio = resolve_take_path(pdir, args.audio)
            if not ext_audio.exists():
                raise FileNotFoundError(f"External audio not found: {ext_audio}")
            run_cmd(
                [
                    "ffmpeg",
                    "-y",
                    "-i",
                    str(raw_concat),
                    "-i",
                    str(ext_audio),
                    "-map",
                    "0:v:0",
                    "-map",
                    "1:a:0",
                    "-c:v",
                    "copy",
                    "-c:a",
                    "aac",
                    "-b:a",
                    "192k",
                    "-shortest",
                    "-movflags",
                    "+faststart",
                    str(out_mp4),
                ]
            )
        else:
            shutil.move(str(raw_concat), str(out_mp4))
    finally:
        if tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)

    final_probe = probe_media(out_mp4)
    total_frames = final_probe["nb_frames"] or cursor_frame
    total_duration_s = round(final_probe["duration_s"] or (total_frames / fps), 4)

    manifest = {
        "cut_id": cut_id,
        "title": title,
        "created_at": utc_now_iso(),
        "fps": fps,
        "width": width,
        "height": height,
        "total_frames": total_frames,
        "total_duration_s": total_duration_s,
        "video_rel": f"review/cuts/cut_{cut_id}.mp4",
        "segments": timeline_map,
    }
    atomic_write_json(out_manifest, manifest)

    notes_path = pdir / "review" / "notes.json"
    notes = ensure_notes_structure(notes_path, title)
    prev_verdict = notes["cuts"].get(cut_id, {}).get("verdict", "")
    notes["cuts"][cut_id] = {
        "cut_id": cut_id,
        "created_at": manifest["created_at"],
        "video": f"cut_{cut_id}.mp4",
        "manifest": f"cut_{cut_id}.manifest.json",
        "fps": fps,
        "total_frames": total_frames,
        "total_duration_s": total_duration_s,
        "note": args.note or "",
        "unchecked": args.unchecked or "",
        "verdict": prev_verdict,
    }
    atomic_write_json(notes_path, notes)

    print(
        json.dumps(
            {
                "status": "ok",
                "cut_id": cut_id,
                "output": str(out_mp4),
                "manifest": str(out_manifest),
                "total_frames": total_frames,
                "total_duration_s": total_duration_s,
                "segments": len(timeline_map),
            },
            indent=2,
        )
    )


def map_frame_in_manifest(manifest: dict[str, Any], timeline_frame: int) -> dict[str, Any]:
    fps = float(manifest.get("fps", 24))
    total_frames = int(manifest.get("total_frames", 0))
    segments = manifest.get("segments", [])
    if not segments:
        raise ValueError("Manifest contains no segments.")

    clamped = min(max(0, timeline_frame), max(0, total_frames - 1))
    matched = segments[-1]
    for seg in segments:
        if seg["timeline_start_frame"] <= clamped < seg["timeline_end_frame"]:
            matched = seg
            break

    offset = max(0, clamped - int(matched["timeline_start_frame"]))
    src_fps = float(matched.get("source_fps", fps))
    src_offset = offset if abs(src_fps - fps) < 0.05 else int(round(offset * (src_fps / fps)))
    src_frame = int(matched["source_start_frame"]) + src_offset
    return {
        "timeline_frame": clamped,
        "time_s": round(clamped / fps, 3),
        "timecode": format_timecode(clamped / fps),
        "segment_id": matched["id"],
        "label": matched["label"],
        "source_take": matched["source_take"],
        "source_frame": src_frame,
        "source_time_s": round(src_frame / src_fps, 3),
    }


def cmd_map(args: argparse.Namespace) -> None:
    pdir = Path(args.project_dir).resolve()
    cut_id = sanitize_cut_id(args.cut)
    manifest_path = pdir / "review" / "cuts" / f"cut_{cut_id}.manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Manifest not found: {manifest_path}")

    manifest = load_json(manifest_path)
    fps = float(manifest.get("fps", 24))
    _, tl_frame = parse_timecode(args.timecode, fps)
    mapped = map_frame_in_manifest(manifest, tl_frame)
    mapped["cut_id"] = cut_id
    print(json.dumps(mapped, indent=2))


def cmd_map_notes(args: argparse.Namespace) -> None:
    pdir = Path(args.project_dir).resolve()
    notes_path = pdir / "review" / "notes.json"
    if not notes_path.exists():
        raise FileNotFoundError(f"Notes file not found: {notes_path}")

    notes = load_json(notes_path)
    target_cut = sanitize_cut_id(args.cut) if args.cut else None
    manifest_cache: dict[str, dict[str, Any]] = {}
    mapped_rows: list[dict[str, Any]] = []

    for c in notes.get("comments", []):
        cid = c.get("cut_id", "")
        if target_cut and cid != target_cut:
            continue
        if args.unresolved_only and c.get("resolved"):
            continue
        if cid not in manifest_cache:
            mpath = pdir / "review" / "cuts" / f"cut_{cid}.manifest.json"
            if not mpath.exists():
                continue
            manifest_cache[cid] = load_json(mpath)

        manifest = manifest_cache[cid]
        fps = float(manifest.get("fps", 24))
        tl_frame = c.get("frame")
        if tl_frame is None:
            tl_frame = int(round(float(c.get("time_s", 0.0)) * fps))
        loc = map_frame_in_manifest(manifest, int(tl_frame))
        mapped_rows.append(
            {
                "comment_id": c.get("id"),
                "cut_id": cid,
                "timecode": c.get("timecode") or loc["timecode"],
                "timeline_frame": loc["timeline_frame"],
                "segment_id": loc["segment_id"],
                "label": loc["label"],
                "source_take": loc["source_take"],
                "source_frame": loc["source_frame"],
                "source_time_s": loc["source_time_s"],
                "text": c.get("text", ""),
                "resolved": bool(c.get("resolved", False)),
            }
        )

    if args.markdown:
        if not mapped_rows:
            print("*(No matching review notes.)*")
            return
        print("| ID | Cut | Time | Shot | Source Take | Src Frame | Resolved | Note |")
        print("|---|---|---|---|---|---:|---|---|")
        for r in mapped_rows:
            note = str(r["text"]).replace("|", "\\|").replace("\n", " ")
            print(
                f"| {r['comment_id']} | {r['cut_id']} | {r['timecode']} | "
                f"{r['segment_id']} ({r['label']}) | `{r['source_take']}` | "
                f"{r['source_frame']} | {'yes' if r['resolved'] else 'no'} | {note} |"
            )
    else:
        print(json.dumps({"status": "ok", "count": len(mapped_rows), "notes": mapped_rows}, indent=2))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Plain-text EDL renderer & timecode mapper.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize review/ folder, edl.json, and notes.json.")
    p_init.add_argument("project_dir")
    p_init.add_argument("--title", default="")
    p_init.add_argument("--fps", type=float, default=24.0)
    p_init.add_argument("--width", type=int, default=1920)
    p_init.add_argument("--height", type=int, default=1080)
    p_init.set_defaults(func=cmd_init)

    p_ren = sub.add_parser("render", help="Render an EDL cut to review/cuts/cut_<id>.mp4.")
    p_ren.add_argument("project_dir")
    p_ren.add_argument("--cut", required=True, help="Cut identifier (e.g. v01).")
    p_ren.add_argument("--edl", default="review/edl.json", help="Path to EDL JSON.")
    p_ren.add_argument("--note", default="", help="Director changelog for this cut.")
    p_ren.add_argument("--unchecked", default="", help="What the agent did not check.")
    p_ren.add_argument("--audio", default="", help="Optional master audio mix to mux.")
    p_ren.add_argument("--overwrite", action="store_true")
    p_ren.set_defaults(func=cmd_render)

    p_map = sub.add_parser("map", help="Map a cut timecode back to source take and frame.")
    p_map.add_argument("project_dir")
    p_map.add_argument("--cut", required=True)
    p_map.add_argument("--timecode", required=True, help="m:ss.s, seconds, or f:<frame>.")
    p_map.set_defaults(func=cmd_map)

    p_notes = sub.add_parser("map-notes", help="Map review notes to source takes and frames.")
    p_notes.add_argument("project_dir")
    p_notes.add_argument("--cut", default="")
    p_notes.add_argument("--unresolved-only", action="store_true")
    p_notes.add_argument("--markdown", action="store_true")
    p_notes.set_defaults(func=cmd_map_notes)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
        return 0
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"status": "error", "error": str(exc)}, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
