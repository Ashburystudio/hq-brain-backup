#!/usr/bin/env python3
"""Deterministic AI Film Dissection Engine (zero AI tokens).

Extracts full-film cut telemetry, quartile pacing curves, peak-action 15s windows,
FFmpeg ebur128 + silencedetect audio dynamics, labeled contact sheets (hook, full-film
beats, and 2fps action strips), and deduplicated VTT/SRT or faster-whisper transcripts.

Usage:
  py ops/film_study.py analyze <video_path> --slug <slug> --out-dir <dir> [--meta <info.json>] [--subs <vtt>] [--whisper] [--action-strip]
  py ops/film_study.py batch-analyze <manifest_json> --out-dir <dir> [--whisper]
"""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DEFAULT_SCENE_THRESH = 0.28
TILE_W = 384
BANNER_H = 22
FONT_PATH_CANDIDATES = [
    r"C:\Windows\Fonts\consola.ttf",
    r"C:\Windows\Fonts\arial.ttf",
    r"C:\Windows\Fonts\seguisb.ttf",
]


def load_font(size: int = 14) -> ImageFont.ImageFont:
    for p in FONT_PATH_CANDIDATES:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def fmt_ts(sec: float) -> str:
    sec = max(0.0, float(sec))
    m = int(sec // 60)
    s = sec - m * 60
    return f"{m:02d}:{s:04.1f}"


def parse_fps(rate_str: str) -> float:
    if not rate_str or "/" not in rate_str:
        try:
            return float(rate_str)
        except Exception:
            return 0.0
    num, den = rate_str.split("/", 1)
    try:
        d = float(den)
        return round(float(num) / d, 2) if d else 0.0
    except Exception:
        return 0.0


def probe_video(video: Path) -> dict:
    r = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration,size:stream=codec_type,width,height,r_frame_rate,avg_frame_rate",
            "-of", "json", str(video),
        ],
        capture_output=True, text=True,
    )
    d = json.loads(r.stdout or "{}")
    fmt = d.get("format") or {}
    streams = d.get("streams") or []
    vs = [s for s in streams if s.get("codec_type") == "video"]
    v = vs[0] if vs else {}
    w = int(v.get("width") or 0)
    h = int(v.get("height") or 0)
    fps = parse_fps(v.get("avg_frame_rate") or v.get("r_frame_rate") or "")
    ar = f"{w}:{h}"
    if w and h:
        g = math.gcd(w, h)
        rw, rh = w // g, h // g
        if rw <= 24 and rh <= 24:
            ar = f"{rw}:{rh}"
        else:
            ratio = w / h
            if abs(ratio - 16 / 9) < 0.08:
                ar = "16:9"
            elif abs(ratio - 9 / 16) < 0.08:
                ar = "9:16"
            elif abs(ratio - 2.39) < 0.12:
                ar = "2.39:1"
            elif abs(ratio - 1.85) < 0.08:
                ar = "1.85:1"
            elif abs(ratio - 1.0) < 0.05:
                ar = "1:1"
            else:
                ar = f"{ratio:.2f}:1"
    return {
        "duration_s": round(float(fmt.get("duration") or 0.0), 2),
        "size_mb": round(int(fmt.get("size") or 0) / (1024 * 1024), 2),
        "width": w,
        "height": h,
        "aspect_ratio": ar,
        "fps": fps,
        "has_audio": any(s.get("codec_type") == "audio" for s in streams),
    }


def detect_all_cuts(video: Path, thresh: float = DEFAULT_SCENE_THRESH) -> list[float]:
    r = subprocess.run(
        [
            "ffmpeg", "-nostats", "-v", "info", "-i", str(video),
            "-vf", f"select='gt(scene,{thresh})',showinfo",
            "-an", "-f", "null", "-",
        ],
        capture_output=True, text=True, errors="replace",
    )
    cuts = [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    # Deduplicate cuts closer than 0.15s (flash transitions)
    cleaned: list[float] = []
    for t in cuts:
        if t <= 0.05:
            continue
        if not cleaned or (t - cleaned[-1]) >= 0.15:
            cleaned.append(t)
    return cleaned


def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    k = (len(s) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return round(s[int(k)], 2)
    return round(s[f] * (c - k) + s[c] * (k - f), 2)


def compute_pacing(cuts: list[float], dur: float) -> dict:
    boundaries = [0.0] + [t for t in cuts if 0 < t < dur] + [dur]
    shot_lengths = [round(max(0.01, boundaries[i + 1] - boundaries[i]), 2) for i in range(len(boundaries) - 1)]
    total_cuts = len(boundaries) - 2
    dur_min = max(dur / 60.0, 1e-6)

    # Quartile pacing curve
    quartiles = []
    for qi in range(4):
        qs = dur * (qi / 4.0)
        qe = dur * ((qi + 1) / 4.0)
        q_cuts = [t for t in cuts if qs <= t < qe]
        q_bounds = [qs] + q_cuts + [qe]
        q_shots = [max(0.01, q_bounds[j + 1] - q_bounds[j]) for j in range(len(q_bounds) - 1)]
        q_min = max((qe - qs) / 60.0, 1e-6)
        quartiles.append({
            "quartile": f"Q{qi + 1}",
            "range": f"{fmt_ts(qs)}-{fmt_ts(qe)}",
            "cuts": len(q_cuts),
            "cuts_per_min": round(len(q_cuts) / q_min, 1),
            "median_shot_s": round(statistics.median(q_shots), 2) if q_shots else 0.0,
        })

    # Sliding 15s peak-action window
    win = min(15.0, max(1.0, dur))
    best_start = 0.0
    best_count = 0
    if cuts:
        # Evaluate starts aligned with each cut and 0
        for t in [0.0] + cuts:
            s = min(t, max(0.0, dur - win))
            e = s + win
            cnt = sum(1 for c in cuts if s <= c <= e)
            if cnt > best_count:
                best_count = cnt
                best_start = s

    return {
        "total_cuts": total_cuts,
        "total_shots": len(shot_lengths),
        "cuts_per_min": round(total_cuts / dur_min, 1),
        "min_shot_s": round(min(shot_lengths), 2),
        "median_shot_s": round(statistics.median(shot_lengths), 2),
        "mean_shot_s": round(statistics.mean(shot_lengths), 2),
        "p90_shot_s": percentile(shot_lengths, 0.9),
        "max_shot_s": round(max(shot_lengths), 2),
        "quartiles": quartiles,
        "peak_15s_window": {
            "start_s": round(best_start, 2),
            "end_s": round(min(dur, best_start + win), 2),
            "cuts": best_count,
        },
    }


def analyze_audio(video: Path, dur: float, has_audio: bool) -> dict:
    if not has_audio or dur <= 0:
        return {"lufs": None, "lra": None, "true_peak_dbtp": None, "silence_s": None, "silence_pct": None}
    r1 = subprocess.run(
        ["ffmpeg", "-nostats", "-i", str(video), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, errors="replace",
    )
    tail = r1.stderr[r1.stderr.rfind("Summary:"):] if "Summary:" in r1.stderr else r1.stderr
    m_i = re.search(r"I:\s*([-\d.]+)\s*LUFS", tail)
    m_lra = re.search(r"LRA:\s*([-\d.]+)\s*LU", tail)
    m_tp = re.search(r"Peak:\s*([-\d.]+)\s*dBFS", tail)

    r2 = subprocess.run(
        ["ffmpeg", "-nostats", "-i", str(video), "-af", "silencedetect=noise=-35dB:d=0.6", "-f", "null", "-"],
        capture_output=True, text=True, errors="replace",
    )
    sil_durs = [float(x) for x in re.findall(r"silence_duration:\s*([\d.]+)", r2.stderr)]
    sil_total = round(sum(sil_durs), 2)
    return {
        "lufs": float(m_i.group(1)) if m_i else None,
        "lra": float(m_lra.group(1)) if m_lra else None,
        "true_peak_dbtp": float(m_tp.group(1)) if m_tp else None,
        "silence_s": sil_total,
        "silence_pct": round(100.0 * sil_total / max(dur, 1e-6), 1),
        "silence_segments": len(sil_durs),
    }


def extract_frame(video: Path, ts: float, out_jpg: Path, width: int = TILE_W) -> bool:
    r = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y", "-ss", f"{max(0.0, ts):.3f}",
            "-i", str(video), "-frames:v", "1",
            "-vf", f"scale={width}:-2", "-q:v", "4", str(out_jpg),
        ],
        capture_output=True, text=True,
    )
    return r.returncode == 0 and out_jpg.exists() and out_jpg.stat().st_size > 0


def build_labeled_sheet(items: list[tuple[float, Path]], out_path: Path, cols: int, title: str) -> bool:
    if not items:
        return False
    font = load_font(13)
    title_font = load_font(16)
    loaded: list[tuple[float, Image.Image]] = []
    for ts, fp in items:
        try:
            im = Image.open(fp).convert("RGB")
            loaded.append((ts, im))
        except Exception:
            continue
    if not loaded:
        return False

    tw = TILE_W
    # Keep consistent tile height from first image scaled to TILE_W
    th = max(120, int(round(loaded[0][1].height * (tw / loaded[0][1].width))))
    rows = math.ceil(len(loaded) / cols)
    header_h = 30
    pad = 4
    canvas_w = cols * (tw + pad) + pad
    canvas_h = header_h + rows * (th + BANNER_H + pad) + pad
    canvas = Image.new("RGB", (canvas_w, canvas_h), (18, 18, 22))
    draw = ImageDraw.Draw(canvas)
    draw.text((8, 6), title, fill=(240, 240, 245), font=title_font)

    for idx, (ts, im) in enumerate(loaded):
        r = idx // cols
        c = idx % cols
        x = pad + c * (tw + pad)
        y = header_h + pad + r * (th + BANNER_H + pad)
        # Fit frame neatly inside tw x th
        if im.size != (tw, th):
            im = im.resize((tw, th), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, y + BANNER_H))
        draw.rectangle([x, y, x + tw, y + BANNER_H], fill=(8, 8, 10))
        draw.text((x + 6, y + 4), f"t={fmt_ts(ts)}", fill=(255, 220, 120), font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, "JPEG", quality=82, optimize=True)
    return True


def make_contact_sheets(
    video: Path,
    out_dir: Path,
    dur: float,
    cuts: list[float],
    peak_win: dict,
    slug: str,
    force_action_strip: bool = False,
) -> list[str]:
    created: list[str] = []
    tmp_dir = out_dir / "_tiles"
    tmp_dir.mkdir(parents=True, exist_ok=True)

    # 1. Hook sheet: first 15s at 1fps (15 tiles, 5x3)
    hook_end = min(15.0, max(1.0, dur))
    hook_ts = [round(t, 2) for t in [i * 1.0 for i in range(int(math.ceil(hook_end)))] if t < dur - 0.05][:15]
    if not hook_ts:
        hook_ts = [0.0]
    hook_items = []
    for i, ts in enumerate(hook_ts):
        fp = tmp_dir / f"hook_{i:02d}.jpg"
        if extract_frame(video, ts, fp):
            hook_items.append((ts, fp))
    if build_labeled_sheet(hook_items, out_dir / "hook_sheet.jpg", cols=5, title=f"{slug} | HOOK 0-{hook_end:.0f}s (1 fps)"):
        created.append("hook_sheet.jpg")

    # 2. Full-film beats sheet: up to 36 evenly spaced frames across 0% -> 100%
    if len(cuts) >= 12:
        # Sample cut midpoints / cut+0.25s evenly across all cuts + opening & ending
        idxs = [min(len(cuts) - 1, int(round(i * (len(cuts) - 1) / 33))) for i in range(34)]
        raw_ts = [0.2] + [min(dur - 0.2, cuts[idx] + 0.2) for idx in idxs] + [max(0.2, dur - 1.0)]
    else:
        n_tiles = min(36, max(6, int(math.ceil(dur))))
        raw_ts = [round(i * (max(0.1, dur - 0.3) / max(1, n_tiles - 1)), 2) for i in range(n_tiles)]
    # Dedupe while preserving order
    beat_ts: list[float] = []
    for t in raw_ts:
        t = round(max(0.0, min(dur - 0.1, t)), 2)
        if not beat_ts or abs(t - beat_ts[-1]) >= 0.2:
            beat_ts.append(t)
    beat_ts = beat_ts[:36]
    beat_items = []
    for i, ts in enumerate(beat_ts):
        fp = tmp_dir / f"beat_{i:02d}.jpg"
        if extract_frame(video, ts, fp):
            beat_items.append((ts, fp))
    if build_labeled_sheet(beat_items, out_dir / "beats_sheet.jpg", cols=6, title=f"{slug} | FULL FILM BEATS ({len(beat_items)} tiles, 0:00-{fmt_ts(dur)})"):
        created.append("beats_sheet.jpg")

    # 3. Action strip: 2fps (30 tiles, 6x5) over peak 15s window if dense or requested
    if force_action_strip or peak_win.get("cuts", 0) >= 8:
        ws = float(peak_win.get("start_s", 0.0))
        we = float(peak_win.get("end_s", min(dur, 15.0)))
        span = max(1.0, we - ws)
        step = max(0.35, span / 30.0)
        act_ts = [round(ws + i * step, 2) for i in range(30) if ws + i * step < dur - 0.05]
        act_items = []
        for i, ts in enumerate(act_ts):
            fp = tmp_dir / f"act_{i:02d}.jpg"
            if extract_frame(video, ts, fp):
                act_items.append((ts, fp))
        title = f"{slug} | PEAK ACTION {fmt_ts(ws)}-{fmt_ts(we)} ({peak_win.get('cuts',0)} cuts, ~2fps)"
        if build_labeled_sheet(act_items, out_dir / "action_sheet.jpg", cols=6, title=title):
            created.append("action_sheet.jpg")

    # Clean up individual tile JPEGs (scratch intermediates) to keep folders compact
    for fp in tmp_dir.glob("*.jpg"):
        try:
            fp.unlink()
        except Exception:
            pass
    try:
        tmp_dir.rmdir()
    except Exception:
        pass
    return created


def parse_vtt_or_srt(sub_path: Path) -> str:
    raw = sub_path.read_text(encoding="utf-8", errors="replace")
    lines_out: list[str] = []
    cur_ts = ""
    seen_recent: list[str] = []
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("WEBVTT") or s.startswith("Kind:") or s.startswith("Language:") or s.isdigit():
            continue
        tm = re.match(r"(\d{2}:\d{2}:\d{2}[.,]\d+|\d{2}:\d{2}[.,]\d+)\s*-->", s)
        if tm:
            ts_raw = tm.group(1).replace(",", ".").split(".")[0]
            if ts_raw.startswith("00:"):
                ts_raw = ts_raw[3:]
            cur_ts = ts_raw
            continue
        # Strip HTML/VTT inline cue tags
        clean = re.sub(r"<[^>]+>", "", s)
        clean = re.sub(r"\s+", " ", clean).strip()
        if not clean:
            continue
        # Deduplicate rolling YouTube auto-caption duplicates
        if clean in seen_recent[-4:]:
            continue
        seen_recent.append(clean)
        if len(seen_recent) > 10:
            seen_recent.pop(0)
        lines_out.append(f"[{cur_ts}] {clean}" if cur_ts else clean)
    return "\n".join(lines_out[:400])


def run_whisper(video: Path, out_txt: Path) -> str:
    try:
        from faster_whisper import WhisperModel
    except Exception as exc:
        return f"[whisper unavailable: {exc}]"
    try:
        model = WhisperModel("tiny", device="cpu", compute_type="int8")
        segments, _info = model.transcribe(str(video), beam_size=1, vad_filter=True)
        lines = []
        for seg in segments:
            txt = seg.text.strip()
            if txt:
                lines.append(f"[{fmt_ts(seg.start)}] {txt}")
            if len(lines) >= 350:
                break
        result = "\n".join(lines)
        out_txt.write_text(result + "\n", encoding="utf-8")
        return result
    except Exception as exc:
        short_err = re.sub(r"\s+", " ", str(exc))[:140]
        return f"[whisper unavailable: {short_err}]"


def load_meta(meta_path: Path | None) -> dict:
    if not meta_path or not meta_path.exists():
        return {}
    try:
        d = json.loads(meta_path.read_text(encoding="utf-8", errors="replace"))
        return {
            "title": d.get("title") or "",
            "uploader": d.get("uploader") or d.get("channel") or "",
            "channel_url": d.get("channel_url") or "",
            "webpage_url": d.get("webpage_url") or "",
            "upload_date": d.get("upload_date") or "",
            "view_count": d.get("view_count"),
            "like_count": d.get("like_count"),
            "description": (d.get("description") or "")[:1800],
        }
    except Exception:
        return {}


def analyze_one(
    video: Path,
    slug: str,
    out_root: Path,
    meta_path: Path | None = None,
    subs_path: Path | None = None,
    use_whisper: bool = False,
    force_action_strip: bool = False,
    scene_thresh: float = DEFAULT_SCENE_THRESH,
) -> dict:
    out_dir = out_root / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    probe = probe_video(video)
    dur = probe["duration_s"]
    if dur <= 0:
        raise RuntimeError(f"Could not read duration for {video}")

    cuts = detect_all_cuts(video, thresh=scene_thresh)
    pacing = compute_pacing(cuts, dur)
    audio = analyze_audio(video, dur, probe["has_audio"])
    sheets = make_contact_sheets(
        video, out_dir, dur, cuts, pacing["peak_15s_window"], slug, force_action_strip=force_action_strip
    )

    # Transcript handling
    transcript_source = "none"
    transcript_lines = 0
    tr_file = out_dir / "transcript.txt"
    if subs_path and subs_path.exists():
        txt = parse_vtt_or_srt(subs_path)
        if txt.strip():
            tr_file.write_text(txt + "\n", encoding="utf-8")
            transcript_source = subs_path.name
            transcript_lines = len(txt.splitlines())
    if transcript_source == "none" and use_whisper and probe["has_audio"] and dur <= 1500:
        txt = run_whisper(video, tr_file)
        if txt and not txt.startswith("[whisper"):
            transcript_source = "faster-whisper:tiny"
            transcript_lines = len(txt.splitlines())
        else:
            transcript_source = txt

    meta = load_meta(meta_path)
    facts = {
        "slug": slug,
        "video_file": str(video),
        "meta": meta,
        "probe": probe,
        "pacing": pacing,
        "audio": audio,
        "sheets": sheets,
        "transcript_source": transcript_source,
        "transcript_lines": transcript_lines,
        "cuts_sample_first_20": cuts[:20],
    }
    (out_dir / "facts.json").write_text(json.dumps(facts, indent=2, ensure_ascii=False), encoding="utf-8")

    q_str = " | ".join(
        f"{q['quartile']}({q['range']}): {q['cuts']}c/{q['cuts_per_min']}cpm/med {q['median_shot_s']}s"
        for q in pacing["quartiles"]
    )
    pw = pacing["peak_15s_window"]
    md_lines = [
        f"# Film Telemetry — `{slug}`",
        "",
        f"- **Title:** {meta.get('title') or slug}",
        f"- **Creator:** {meta.get('uploader') or 'unknown'} | **Upload:** {meta.get('upload_date') or 'unknown'}",
        f"- **URL:** {meta.get('webpage_url') or 'local'}",
        f"- **Views / Likes:** {meta.get('view_count')} / {meta.get('like_count')}",
        f"- **Spec:** `{fmt_ts(dur)}` ({dur}s) | `{probe['width']}x{probe['height']}` (`{probe['aspect_ratio']}`) | `{probe['fps']} fps` | `{probe['size_mb']} MB`",
        f"- **Cuts:** `{pacing['total_cuts']}` cuts (`{pacing['total_shots']}` shots) | `{pacing['cuts_per_min']}` cuts/min",
        f"- **Shot Lengths:** min `{pacing['min_shot_s']}s` · median `{pacing['median_shot_s']}s` · mean `{pacing['mean_shot_s']}s` · p90 `{pacing['p90_shot_s']}s` · max `{pacing['max_shot_s']}s`",
        f"- **Quartiles:** {q_str}",
        f"- **Peak 15s Window:** `{fmt_ts(pw['start_s'])}-{fmt_ts(pw['end_s'])}` (`{pw['cuts']}` cuts)",
        f"- **Audio:** `{audio['lufs']}` LUFS | LRA `{audio['lra']}` LU | Peak `{audio['true_peak_dbtp']}` dBTP | Silence `{audio['silence_s']}s` (`{audio['silence_pct']}%`, {audio.get('silence_segments', 0)} gaps)",
        f"- **Sheets:** {', '.join(f'`{s}`' for s in sheets)}",
        f"- **Transcript:** `{transcript_source}` ({transcript_lines} lines)",
    ]
    if meta.get("description"):
        desc_one = re.sub(r"\s+", " ", meta["description"])[:600]
        md_lines.extend(["", "## Video Description (Excerpt)", desc_one])
    (out_dir / "facts.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return facts


def cmd_analyze(args: argparse.Namespace) -> int:
    facts = analyze_one(
        video=Path(args.video),
        slug=args.slug,
        out_root=Path(args.out_dir),
        meta_path=Path(args.meta) if args.meta else None,
        subs_path=Path(args.subs) if args.subs else None,
        use_whisper=args.whisper,
        force_action_strip=args.action_strip,
        scene_thresh=args.thresh,
    )
    p = facts["pacing"]
    a = facts["audio"]
    print(f"OK {args.slug} | dur={facts['probe']['duration_s']}s | cuts={p['total_cuts']} ({p['cuts_per_min']}/m) | med={p['median_shot_s']}s | LUFS={a['lufs']} | sheets={facts['sheets']}")
    return 0


def cmd_batch(args: argparse.Namespace) -> int:
    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    items = manifest.get("items", manifest) if isinstance(manifest, dict) else manifest
    out_root = Path(args.out_dir)
    ok = 0
    fail = 0
    for it in items:
        slug = it.get("slug") or "unknown"
        vpath = it.get("video_path")
        if not vpath or not Path(vpath).exists():
            print(f"SKIP {slug} | missing video")
            fail += 1
            continue
        try:
            facts = analyze_one(
                video=Path(vpath),
                slug=slug,
                out_root=out_root,
                meta_path=Path(it["meta_path"]) if it.get("meta_path") else None,
                subs_path=Path(it["subs_path"]) if it.get("subs_path") else None,
                use_whisper=args.whisper,
                force_action_strip=bool(it.get("action_strip")),
            )
            p = facts["pacing"]
            a = facts["audio"]
            print(f"OK   {slug:30s} | {fmt_ts(facts['probe']['duration_s'])} | {p['total_cuts']:3d}c ({p['cuts_per_min']:4.1f}/m) | med {p['median_shot_s']:4.2f}s | {str(a['lufs']):>5s} LUFS | {','.join(facts['sheets'])}")
            ok += 1
        except Exception as exc:
            print(f"FAIL {slug} | {exc}")
            fail += 1
    print(f"BATCH DONE | ok={ok} fail={fail}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Deterministic AI Film Dissection CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    pa = sub.add_parser("analyze", help="Analyze one video file")
    pa.add_argument("video")
    pa.add_argument("--slug", required=True)
    pa.add_argument("--out-dir", required=True)
    pa.add_argument("--meta", default="")
    pa.add_argument("--subs", default="")
    pa.add_argument("--whisper", action="store_true")
    pa.add_argument("--action-strip", action="store_true")
    pa.add_argument("--thresh", type=float, default=DEFAULT_SCENE_THRESH)

    pb = sub.add_parser("batch-analyze", help="Analyze all videos in a manifest JSON")
    pb.add_argument("manifest")
    pb.add_argument("--out-dir", required=True)
    pb.add_argument("--whisper", action="store_true")
    return p


def main() -> int:
    args = build_parser().parse_args()
    if args.cmd == "analyze":
        return cmd_analyze(args)
    return cmd_batch(args)


if __name__ == "__main__":
    raise SystemExit(main())
