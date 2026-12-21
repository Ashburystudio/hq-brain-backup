#!/usr/bin/env python3
"""Post-render cleanup utility for finished Content Factory productions.

Safely prunes disposable roughcuts, scan sheets, temp renders, preview MP4s,
and Python caches while strictly protecting final masters, thumbnails, audio,
previs scripts, and clean 1080p/reference source assets.
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import List


def collect_prunable(project_dir: Path) -> List[Path]:
    targets: List[Path] = []
    if not project_dir.is_dir():
        raise FileNotFoundError(f"Project directory not found: {project_dir}")

    # Root temporary videos/files & obsolete roughcuts
    for p in project_dir.iterdir():
        if p.is_file():
            if p.name.startswith("_tmp_") or "_roughcut_" in p.name:
                targets.append(p)
        elif p.is_dir() and p.name.startswith("scan_cp"):
            targets.append(p)

    # Preview MP4s & scratch PNGs inside videos_draft/
    vd = project_dir / "videos_draft"
    if vd.is_dir():
        for p in vd.iterdir():
            if p.is_file():
                if p.name.startswith("red_cp4_preview_") or p.suffix.lower() == ".png":
                    targets.append(p)

    # Python bytecode caches anywhere inside project_dir
    for p in project_dir.rglob("__pycache__"):
        if p.is_dir():
            targets.append(p)
    for p in project_dir.rglob("*.pyc"):
        if p.is_file() and "__pycache__" not in p.parts:
            targets.append(p)

    # Deduplicate preserving deterministic order
    seen = set()
    unique: List[Path] = []
    for t in sorted(targets):
        r = t.resolve()
        if r not in seen:
            seen.add(r)
            unique.append(r)
    return unique


def path_size(p: Path) -> int:
    if p.is_file():
        return p.stat().st_size
    return sum(f.stat().st_size for f in p.rglob("*") if f.is_file())


def total_footprint(project_dir: Path) -> int:
    return sum(f.stat().st_size for f in project_dir.rglob("*") if f.is_file())


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean up disposable post-production clutter.")
    parser.add_argument("project_dir", help="Path to production folder (e.g. productions/standalone/red)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="List prunable targets without deleting (default).")
    mode.add_argument("--execute", action="store_true", help="Delete identified disposable targets.")
    args = parser.parse_args()

    pdir = Path(args.project_dir).resolve()
    before_bytes = total_footprint(pdir)
    targets = collect_prunable(pdir)
    reclaim_bytes = sum(path_size(t) for t in targets)

    deleted_count = 0
    if args.execute:
        for t in targets:
            if t.is_dir():
                shutil.rmtree(t)
            elif t.is_file():
                t.unlink()
            deleted_count += 1

    after_bytes = total_footprint(pdir) if args.execute else before_bytes
    summary = {
        "mode": "execute" if args.execute else "dry-run",
        "project_dir": str(pdir),
        "before_mb": round(before_bytes / (1024 * 1024), 2),
        "reclaim_mb": round(reclaim_bytes / (1024 * 1024), 2),
        "after_mb": round(after_bytes / (1024 * 1024), 2),
        "target_count": len(targets),
        "deleted_count": deleted_count,
        "targets": [str(t.relative_to(pdir)) for t in targets],
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
