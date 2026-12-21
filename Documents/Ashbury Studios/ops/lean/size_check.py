#!/usr/bin/env python3
"""Disk check for one film. Usage: py ops/lean/size_check.py films/<film> [--limit-mb 1000]
Counts the film folder plus files in the studio _trash/ whose names contain the film's slug.
FAIL (exit 1) over the limit. WARN on the usual causes: frame folders, .npy/.npz dumps, big videos.
Reads only."""
import argparse, sys
from collections import Counter
from pathlib import Path

FRAME_EXT = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".exr"}
VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("film")
    p.add_argument("--limit-mb", type=float, default=1000)
    a = p.parse_args()
    film = Path(a.film).resolve()
    if not film.is_dir():
        sys.exit(f"STOP: {film} is not a folder")
    slug = film.name
    trash = film.parent.parent / "_trash"
    files = [f for f in film.rglob("*") if f.is_file()]
    if trash.is_dir():
        files += [f for f in trash.iterdir() if f.is_file() and slug.split("-", 1)[-1] in f.name]
    size = {f: f.stat().st_size for f in files}
    total = sum(size.values()) / 1e6
    warns = []
    frames = Counter(f.parent for f in files if f.suffix.lower() in FRAME_EXT)
    for folder, n in frames.items():
        if n > 60:
            mb = sum(size[f] for f in files if f.parent == folder) / 1e6
            warns.append(f"frame folder: {folder.relative_to(film.parent)} has {n} images ({mb:.0f} MB); use check_cut sheets instead")
    for f in files:
        if f.suffix.lower() in {".npy", ".npz"}:
            warns.append(f"data dump: {f.name} ({size[f]/1e6:.0f} MB); don't keep measurement arrays")
        if f.suffix.lower() in VIDEO_EXT and size[f] > 80e6:
            warns.append(f"big video: {f.name} ({size[f]/1e6:.0f} MB); export with assemble.py (about 1-2 MB per second)")
    print(f"{slug}: {total:.0f} MB of {a.limit_mb:.0f} MB in {len(files)} files")
    for f in sorted(files, key=size.get, reverse=True)[:8]:
        print(f"  {size[f]/1e6:8.1f} MB  {f.relative_to(film.parent.parent) if trash in f.parents else f.relative_to(film.parent)}")
    for w in warns[:12]:
        print("WARN", w)
    if total > a.limit_mb:
        print(f"size_check: FAIL ({total:.0f} MB over the {a.limit_mb:.0f} MB limit)")
        sys.exit(1)
    print("size_check: PASS")

if __name__ == "__main__":
    main()
