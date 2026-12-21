#!/usr/bin/env python3
"""Check an Ashbury export against the delivery specs.

Usage:
  python export_check.py FILE --format hero|vertical|portrait|loop [--seconds N] [--no-loudness]

Needs ffprobe and ffmpeg on PATH. Reads the file; writes nothing.
Prints PASS/WARN/FAIL lines. Exit 0 = no FAIL, 1 = FAIL, 2 = could not read the file.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys

SPECS = {
    "hero": {"ratio": 2.39, "min_w": 1920, "audio": True},
    "vertical": {"ratio": 9 / 16, "min_w": 1080, "audio": True},
    "portrait": {"ratio": 4 / 5, "min_w": 1080, "audio": True},
    "loop": {"ratio": 2.39, "min_w": 1920, "audio": False},
}
OK_FPS = (23.976, 24.0)
LUFS_TARGET, LUFS_TOL, TP_MAX = -14.0, 1.5, -1.0


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def fps_of(s):
    try:
        num, den = s.split("/")
        return float(num) / float(den) if float(den) else 0.0
    except (ValueError, AttributeError):
        return 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--format", required=True, choices=SPECS)
    ap.add_argument("--seconds", type=float)
    ap.add_argument("--no-loudness", action="store_true")
    a = ap.parse_args()
    for tool in ("ffprobe", "ffmpeg"):
        if not shutil.which(tool):
            print(f"ERROR {tool} not found on PATH")
            sys.exit(2)

    p = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", a.file])
    if p.returncode:
        print(f"ERROR ffprobe could not read the file: {p.stderr.strip()[:200]}")
        sys.exit(2)
    info = json.loads(p.stdout)
    streams = info.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    spec = SPECS[a.format]
    results = []

    def r(level, msg):
        results.append((level, msg))

    if not video:
        r("FAIL", "no video stream")
    else:
        w, h = int(video.get("width", 0)), int(video.get("height", 0))
        sar = video.get("sample_aspect_ratio", "1:1")
        ratio = w / h if h else 0
        tol = 0.02 * spec["ratio"]
        if abs(ratio - spec["ratio"]) <= tol:
            r("PASS", f"frame {w}x{h} (ratio {ratio:.3f}, target {spec['ratio']:.3f})")
        else:
            r("FAIL", f"frame {w}x{h} has ratio {ratio:.3f}; {a.format} needs {spec['ratio']:.3f}")
        if sar not in ("1:1", "0:1", "N/A"):
            r("WARN", f"non-square pixels (SAR {sar})")
        if w < spec["min_w"]:
            r("FAIL", f"width {w} is below {spec['min_w']}")
        fps = fps_of(video.get("avg_frame_rate") or video.get("r_frame_rate"))
        if any(abs(fps - f) < 0.01 for f in OK_FPS):
            r("PASS", f"frame rate {fps:.3f}")
        else:
            r("WARN", f"frame rate {fps:.3f}; Ashbury default is 24 (23.976 accepted)")
        codec = video.get("codec_name", "?")
        if codec in ("h264", "prores", "hevc"):
            r("PASS", f"video codec {codec}")
        else:
            r("WARN", f"video codec {codec}; expected h264 or prores")

    dur = float(info.get("format", {}).get("duration", 0) or 0)
    if a.seconds:
        if abs(dur - a.seconds) <= 0.5:
            r("PASS", f"duration {dur:.2f}s")
        else:
            r("FAIL", f"duration {dur:.2f}s; expected {a.seconds:.2f}s (±0.5)")
    else:
        r("INFO", f"duration {dur:.2f}s")

    if spec["audio"] and not audio:
        r("FAIL", "no audio track")
    elif not spec["audio"] and audio:
        r("WARN", "website loop has an audio track; the site plays no audio")
    elif audio:
        sr = audio.get("sample_rate", "?")
        r("PASS" if sr == "48000" else "WARN", f"audio {audio.get('codec_name')} {sr} Hz")
        if not a.no_loudness:
            q = run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.file, "-map", "0:a:0",
                     "-filter:a", "ebur128=peak=true", "-f", "null", "-"])
            summary = q.stderr[q.stderr.rfind("Summary:"):] if "Summary:" in q.stderr else ""
            mi = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", summary)
            mp = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
            if mi and mi.group(1) != "-inf":
                lufs = float(mi.group(1))
                lvl = "PASS" if abs(lufs - LUFS_TARGET) <= LUFS_TOL else "WARN"
                r(lvl, f"loudness {lufs:.1f} LUFS integrated (social target {LUFS_TARGET:.0f} ±{LUFS_TOL})")
            else:
                r("WARN", "loudness could not be measured (silent track?)")
            if mp and mp.group(1) != "-inf":
                tp = float(mp.group(1))
                r("PASS" if tp <= TP_MAX else "WARN", f"true peak {tp:.1f} dBTP (max {TP_MAX:.0f})")

    for level, msg in results:
        print(f"{level} {msg}")
    fails = sum(1 for lv, _ in results if lv == "FAIL")
    print(f"export_check: {'FAIL' if fails else 'PASS'} ({a.format}, {a.file})")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
