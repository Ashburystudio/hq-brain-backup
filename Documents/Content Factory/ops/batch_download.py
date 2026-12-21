#!/usr/bin/env python3
"""Parallel batch downloader + optional ffprobe verifier for Higgsfield assets."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

PROBE_EXTS = {".mp4", ".mov", ".webm", ".mp3", ".wav", ".m4a"}


def _find_ffprobe() -> str | None:
    env = os.environ.get("FFPROBE_BIN")
    if env and Path(env).is_file():
        return env
    found = shutil.which("ffprobe")
    if found:
        return found
    winget = Path(r"C:\Program Files\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffprobe.EXE")
    return str(winget) if winget.is_file() else None


def _download_one(url: str, dest: Path, ffprobe_bin: str | None) -> dict[str, Any]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    res = subprocess.run(["curl.exe", "-sSf", "-L", "-o", str(dest), url], capture_output=True, text=True, timeout=180)
    if res.returncode != 0 or not dest.is_file() or dest.stat().st_size == 0:
        return {"out": str(dest), "ok": False, "error": (res.stderr or f"exit {res.returncode}").strip()}

    info: dict[str, Any] = {"out": str(dest), "ok": True, "bytes": dest.stat().st_size}
    if ffprobe_bin and dest.suffix.lower() in PROBE_EXTS:
        p = subprocess.run(
            [ffprobe_bin, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-show_entries", "format=duration", "-of", "csv=p=0", str(dest)],
            capture_output=True, text=True, timeout=15,
        )
        if p.returncode == 0 and p.stdout.strip():
            info["probe"] = p.stdout.strip().replace("\n", " | ")
    return info


def main() -> None:
    parser = argparse.ArgumentParser(description="Download a batch of asset URLs in parallel.")
    parser.add_argument("manifest", help="JSON file mapping filename->url OR list of {url, out} objects.")
    parser.add_argument("--out-dir", default=None, help="Base folder for relative filenames or filename->url dicts.")
    parser.add_argument("--workers", type=int, default=4, help="Parallel download threads (default 4).")
    parser.add_argument("--probe", action="store_true", help="Run ffprobe on downloaded media.")
    args = parser.parse_args()

    raw = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    base = Path(args.out_dir).resolve() if args.out_dir else Path.cwd()
    jobs: list[tuple[str, Path]] = []
    if isinstance(raw, dict):
        for fname, url in raw.items():
            jobs.append((str(url), (base / fname).resolve()))
    elif isinstance(raw, list):
        for item in raw:
            p = Path(item["out"])
            dest = p.resolve() if p.is_absolute() else (base / p).resolve()
            jobs.append((str(item["url"]), dest))
    else:
        raise ValueError("Manifest JSON must be a dict {name: url} or list [{url, out}].")

    ffprobe_bin = _find_ffprobe() if args.probe else None
    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = [ex.submit(_download_one, u, d, ffprobe_bin) for u, d in jobs]
        for f in as_completed(futs):
            results.append(f.result())

    ok_count = sum(1 for r in results if r["ok"])
    fail_count = len(results) - ok_count
    print(json.dumps({"status": "ok" if fail_count == 0 else "partial", "total": len(results), "succeeded": ok_count, "failed": fail_count, "items": results}, indent=2))
    if fail_count:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
