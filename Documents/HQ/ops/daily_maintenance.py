#!/usr/bin/env python3
"""Silent daily HQ maintenance runner (0 AI tokens).

Runs in order:
  1. ops/backup_brain.py    (creates lightweight disaster-recovery zip in 99_Backups/)
  2. ops/github_sync.py     (updates secret-safe git mirror & pushes if remote configured)
  3. ops/hq_digest.py       (refreshes daily_snapshot.md & dashboard_data.js)
  4. ops/graphify_refresh.py (updates graphify-out/ local index)

Writes execution summary to ops/maintenance-last.log.
Designed to be run silently via Windows Scheduled Task using pyw.exe.
"""
from __future__ import annotations

import datetime
import os
import re
import subprocess
import sys
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
OPS_DIR = HQ_ROOT / "ops"
BRIEFS_DIR = HQ_ROOT / "00_Cockpit" / "morning_briefs"
LOG_PATH = OPS_DIR / "maintenance-last.log"

SCRIPTS = [
    "backup_brain.py",
    "github_sync.py",
    "hq_digest.py",
    "graphify_refresh.py",
]


def prune_old_morning_briefs(keep_days: int = 7) -> list[str]:
    """Keep only the past `keep_days` of YYYY-MM-DD.md briefs and delete older ones."""
    if not BRIEFS_DIR.exists():
        return []
    today = datetime.date.today()
    cutoff = today - datetime.timedelta(days=keep_days)
    dated: list[tuple[datetime.date, Path]] = []
    for p in BRIEFS_DIR.iterdir():
        if not p.is_file():
            continue
        m = re.fullmatch(r"(\d{4}-\d{2}-\d{2})\.md", p.name)
        if not m:
            continue
        try:
            d = datetime.date.fromisoformat(m.group(1))
        except ValueError:
            continue
        dated.append((d, p))

    dated.sort(key=lambda item: item[0], reverse=True)
    deleted: list[str] = []
    for idx, (d, p) in enumerate(dated):
        if d < cutoff or idx >= keep_days:
            p.unlink()
            deleted.append(p.name)
    return deleted


def run_step(script_name: str) -> tuple[int, str]:
    script_path = OPS_DIR / script_name
    if not script_path.exists():
        return 1, f"Missing script: {script_path}"
    exe = sys.executable
    if exe.lower().endswith("pythonw.exe"):
        cand = Path(exe).with_name("python.exe")
        if cand.exists():
            exe = str(cand)
    kwargs: dict = {
        "cwd": str(HQ_ROOT),
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "timeout": 300,
    }
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    proc = subprocess.run([exe, str(script_path)], **kwargs)
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    combined = "\n".join(x for x in (out, err) if x)
    return proc.returncode, combined


def main() -> int:
    started = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [f"=== HQ Daily Maintenance @ {started} ==="]
    overall_rc = 0

    pruned = prune_old_morning_briefs(keep_days=7)
    lines.append(f"[prune_old_morning_briefs] deleted={len(pruned)} ({', '.join(pruned) if pruned else 'none'})")

    for name in SCRIPTS:
        rc, output = run_step(name)
        lines.append(f"[{name}] exit={rc}")
        if output:
            for line in output.splitlines()[-6:]:
                lines.append(f"  {line}")
        if rc != 0 and overall_rc == 0:
            overall_rc = rc

    finished = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines.append(f"=== Finished @ {finished} (overall_exit={overall_rc}) ===")
    LOG_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return overall_rc


if __name__ == "__main__":
    raise SystemExit(main())
