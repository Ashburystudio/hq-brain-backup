#!/usr/bin/env python3
"""Pull evenly spaced frames out of a video so a reviewer can look at the cut without watching it.

Usage (from the Ashbury Studios folder):
  python ops/frame_grab.py <video> [--n 12] [--out <folder>]
  python ops/contact_sheet.py <folder>          # then review ONE sheet; its legend gives each frame's time

Frames are named f01_t0002.0s.jpg (frame number, time in seconds). Default folder: frames-<video name>/ next to the video.
Needs ffmpeg and ffprobe on PATH. Writes only the frames. Exit 0 = ok. A reviewer sees stills only: motion and sound are not judged from these.
"""
import argparse
import subprocess
import sys
from pathlib import Path


def duration(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                        "default=nw=1:nk=1", str(video)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--n", type=int, default=12, help="how many frames (default 12, max 36)")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    v = Path(a.video)
    if not v.is_file():
        print(f"FAIL: {v} not found")
        return 1
    dur = duration(v)
    if dur <= 0:
        print("FAIL: could not read the video length (is ffmpeg/ffprobe installed?)")
        return 1
    n = max(1, min(a.n, 36))
    out = Path(a.out) if a.out else v.with_name(f"frames-{v.stem}")
    out.mkdir(parents=True, exist_ok=True)
    made = 0
    for i in range(n):
        t = dur * (i + 0.5) / n          # the middle of each of n equal slices
        dest = out / f"f{i + 1:02d}_t{t:06.1f}s.jpg"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(v), "-frames:v", "1",
                            "-q:v", "3", str(dest)], capture_output=True, text=True)
        if r.returncode == 0 and dest.is_file():
            made += 1
        else:
            print(f"WARN: no frame at {t:.1f}s")
    print(f"frame_grab: {made}/{n} frames from {v.name} ({dur:.1f}s) -> {out}")
    return 0 if made else 1


if __name__ == "__main__":
    sys.exit(main())
