#!/usr/bin/env python3
"""Analyze a cinema reference clip or AI test cut: opening frames, scene cuts, shot-length pacing distribution,
contact sheets, and FFmpeg ebur128 audio dynamics (Integrated LUFS, Loudness Range LRA, True Peak dBTP).

Usage (from the Cinema Lab folder):
  python ops/clip_analyze.py drop/<video> [--slug name]
  python ops/clip_analyze.py --self-test

Writes teardowns/<slug>/: hook/ (0.5s frames for first 5s), scenes/ (cut frames with timestamps),
hook-sheet.jpg, scenes-sheet.jpg, and facts.md. Moves source video + optional .txt note to done/.
Needs ffmpeg, ffprobe, and Pillow on PATH. Never deletes anything. Exit 0 = ok.
"""
import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCENE = 0.3


def probe(v):
    r = subprocess.run(
        [
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration:stream=codec_type,width,height,r_frame_rate",
            "-of", "json", str(v)
        ],
        capture_output=True, text=True
    )
    d = json.loads(r.stdout or "{}")
    vs = [s for s in d.get("streams", []) if s.get("codec_type") == "video"]
    return (
        float(d.get("format", {}).get("duration", 0) or 0),
        vs[0] if vs else {},
        any(s.get("codec_type") == "audio" for s in d.get("streams", []))
    )


def ff(*args):
    return subprocess.run(["ffmpeg", "-v", "info", "-y", *args], capture_output=True, text=True)


def parse_fps(rate_str):
    if not rate_str or "/" not in rate_str:
        return rate_str or "?"
    num, den = rate_str.split("/", 1)
    try:
        val = float(num) / float(den)
        return f"{val:.2f}".rstrip("0").rstrip(".")
    except (ValueError, ZeroDivisionError):
        return rate_str


def analyze_ebur128(video):
    r = subprocess.run(
        [
            "ffmpeg", "-nostats", "-i", str(video),
            "-filter_complex", "ebur128=peak=true", "-f", "null", "-"
        ],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        raise SystemExit(f"FAIL: ffmpeg ebur128 failed: {r.stderr}")
    text = r.stderr
    # Grab Summary block values cleanly
    summary_idx = text.rfind("Summary:")
    tail = text[summary_idx:] if summary_idx != -1 else text
    m_i = re.search(r"I:\s*([-\d.]+)\s*LUFS", tail)
    m_lra = re.search(r"LRA:\s*([-\d.]+)\s*LU", tail)
    m_tp = re.search(r"Peak:\s*([-\d.]+)\s*dBFS", tail)
    return {
        "lufs": m_i.group(1) if m_i else "unknown",
        "lra": m_lra.group(1) if m_lra else "unknown",
        "true_peak": m_tp.group(1) if m_tp else "unknown",
    }


def analyze(video, out):
    dur, vs, has_audio = probe(video)
    if dur <= 0:
        raise SystemExit("FAIL: could not read the video (is ffmpeg/ffprobe installed?)")
    (out / "hook").mkdir(parents=True, exist_ok=True)
    (out / "scenes").mkdir(exist_ok=True)

    rh = ff("-i", str(video), "-t", "5", "-vf", "fps=2,scale=720:-2", str(out / "hook" / "h%02d.jpg"))
    if rh.returncode != 0:
        raise SystemExit(f"FAIL: ffmpeg hook extraction failed: {rh.stderr}")

    r = ff(
        "-i", str(video), "-vf", f"select='gt(scene,{SCENE})',showinfo,scale=720:-2",
        "-fps_mode", "vfr", "-frames:v", "36", str(out / "scenes" / "s%02d.jpg")
    )
    if r.returncode != 0:
        raise SystemExit(f"FAIL: ffmpeg scene extraction failed: {r.stderr}")

    cuts = [float(t) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    for i, t in enumerate(cuts, 1):
        f = out / "scenes" / f"s{i:02d}.jpg"
        if f.exists():
            f.rename(out / "scenes" / f"s{i:02d}_t{t:06.2f}s.jpg")

    for name in ("hook", "scenes"):
        if any((out / name).iterdir()):
            res = subprocess.run(
                [sys.executable, str(ROOT / "ops" / "contact_sheet.py"), str(out / name), "--out", str(out / f"{name}-sheet.jpg")],
                capture_output=True, text=True
            )
            if res.returncode != 0:
                raise SystemExit(f"FAIL: contact_sheet.py failed on {name}: {res.stderr or res.stdout}")

    boundaries = [0.0] + cuts + [dur]
    shot_lengths = [max(0.0, boundaries[i + 1] - boundaries[i]) for i in range(len(boundaries) - 1)]
    min_shot = min(shot_lengths)
    med_shot = statistics.median(shot_lengths)
    avg_shot = sum(shot_lengths) / len(shot_lengths)
    max_shot = max(shot_lengths)

    w, h = vs.get("width", 0), vs.get("height", 0)
    fps = parse_fps(vs.get("r_frame_rate", ""))
    orient = "vertical" if h > w else "horizontal" if w > h else "square"

    if has_audio:
        eb = analyze_ebur128(video)
        audio_line = f"yes · Integrated {eb['lufs']} LUFS · LRA {eb['lra']} LU · True Peak {eb['true_peak']} dBFS"
    else:
        audio_line = "none (no audio track)"

    note = video.with_suffix(".txt")
    (out / "facts.md").write_text(
        f"# Cinema Clip Facts: {video.name}\n"
        f"- **Format:** {dur:.2f} s · {w}x{h} ({orient}) · {fps} fps\n"
        f"- **Shot Pacing:** {len(cuts)} cuts ({len(shot_lengths)} shots) · {len(cuts) / dur:.2f} cuts/sec\n"
        f"- **Shot Length Distribution:** min {min_shot:.2f} s · median {med_shot:.2f} s · avg {avg_shot:.2f} s · max {max_shot:.2f} s\n"
        f"- **Cut Times (s):** {', '.join(f'{t:.2f}' for t in cuts) or 'none'}\n"
        f"- **Audio Dynamics (ebur128):** {audio_line}\n"
        f"- **Robert's Note:** {note.read_text(encoding='utf-8', errors='replace').strip() if note.exists() else 'none'}\n"
        f"- **Inspect:** `hook-sheet.jpg` (first 5 s every 0.5 s) then `scenes-sheet.jpg`. Open full frames only when a tile is unclear.\n",
        encoding="utf-8"
    )
    return len(cuts)


def move_done(video):
    done = ROOT / "done"
    done.mkdir(parents=True, exist_ok=True)
    for f in (video, video.with_suffix(".txt")):
        if f.exists():
            dst = done / f.name
            if dst.exists():
                n = 2
                while (done / f"{f.stem}-{n}{f.suffix}").exists():
                    n += 1
                dst = done / f"{f.stem}-{n}{f.suffix}"
            shutil.move(str(f), dst)


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        v = Path(tmp) / "cinema_test.mp4"
        r = ff(
            "-f", "lavfi", "-i", "color=red:s=640x360:d=3",
            "-f", "lavfi", "-i", "color=blue:s=640x360:d=3",
            "-f", "lavfi", "-i", "color=green:s=640x360:d=2",
            "-f", "lavfi", "-i", "sine=frequency=440:d=8",
            "-filter_complex", "[0][1][2]concat=n=3:v=1:a=0[v]",
            "-map", "[v]", "-map", "3", "-shortest", str(v)
        )
        if r.returncode != 0 or not v.exists():
            raise SystemExit(f"FAIL: ffmpeg could not create self-test clip: {r.stderr}")
        out = Path(tmp) / "out"
        n = analyze(v, out)
        assert n == 2, f"expected 2 cuts, got {n}"
        assert (out / "hook-sheet.jpg").is_file(), "hook-sheet.jpg missing"
        assert (out / "scenes-sheet.jpg").is_file(), "scenes-sheet.jpg missing"
        facts = (out / "facts.md").read_text(encoding="utf-8")
        assert "Shot Length Distribution:" in facts, "pacing distribution missing"
        assert "LUFS" in facts and "LRA" in facts and "True Peak" in facts, f"ebur128 metrics missing in:\n{facts}"
        assert "LUFS ·" not in facts or "unknown LUFS" not in facts, f"ebur128 returned unknown:\n{facts}"
        print("clip_analyze self-test: OK (2 cuts, sheets, pacing distribution, ebur128 LUFS/LRA/True Peak)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?", help="Path to dropped video (e.g. drop/clip.mp4)")
    ap.add_argument("--slug", default="", help="Output folder name under teardowns/")
    ap.add_argument("--self-test", action="store_true", help="Run synthetic clip analysis test")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.video:
        ap.error("pass a video path or --self-test")
    v = Path(a.video)
    if not v.is_absolute():
        v = ROOT / v
    if not v.is_file():
        raise SystemExit(f"FAIL: not found: {v}")
    slug = re.sub(r"[^a-z0-9-]+", "-", (a.slug or v.stem).lower()).strip("-") or "clip"
    out = ROOT / "teardowns" / slug
    n = analyze(v, out)
    move_done(v)
    print(f"clip_analyze: {n} cuts -> teardowns/{slug}/ (video moved to done/)")


if __name__ == "__main__":
    main()
