#!/usr/bin/env python3
"""Zero-token daily catch-up gate for HQ Morning Goal Advisor.

Checks whether today's dated brief (00_Cockpit/morning_briefs/YYYY-MM-DD.md)
already exists. If it does (or before 07:00 local time), exits 0 silently so the
scheduled sidecar costs 0 tokens. Otherwise acquires a lightweight daily lock
(max 2 launch attempts/day, 45-min in-flight grace) and forwards the wrapped
command (e.g., agentapi new-conversation ...).

Use leading `--force` strictly for manual smoke testing (bypasses gate/lock).
"""
from __future__ import annotations

import datetime
import shutil
import subprocess
import sys
import time
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
BRIEFS_DIR = HQ_ROOT / "00_Cockpit" / "morning_briefs"
LOCK_FILE = HQ_ROOT / "ops" / ".morning_advisor_lock"
INFLIGHT_GRACE_SEC = 2700  # 45 min
MAX_ATTEMPTS_PER_DAY = 2


def run_forwarded(cmd: list[str]) -> int:
    if not cmd:
        return 0
    resolved = shutil.which(cmd[0]) or cmd[0]
    proc = subprocess.run([resolved, *cmd[1:]])
    return proc.returncode


def read_lock(today_str: str) -> tuple[int, int]:
    if not LOCK_FILE.exists():
        return 0, 0
    try:
        raw = LOCK_FILE.read_text(encoding="utf-8").strip()
        parts = raw.split("|")
        if len(parts) == 3 and parts[0] == today_str:
            return int(parts[1]), int(parts[2])
    except (OSError, ValueError):
        pass
    return 0, 0


def main() -> int:
    args = sys.argv[1:]
    if not args:
        return 0

    if args[0] == "--force":
        return run_forwarded(args[1:])

    now = datetime.datetime.now()
    if now.hour < 7:
        return 0

    today_str = now.strftime("%Y-%m-%d")
    if (BRIEFS_DIR / f"{today_str}.md").exists():
        return 0

    last_ts, attempts = read_lock(today_str)
    now_ts = int(time.time())
    if attempts > 0:
        if (now_ts - last_ts) < INFLIGHT_GRACE_SEC or attempts >= MAX_ATTEMPTS_PER_DAY:
            return 0
        next_attempts = attempts + 1
    else:
        next_attempts = 1

    LOCK_FILE.write_text(f"{today_str}|{now_ts}|{next_attempts}\n", encoding="utf-8")
    return run_forwarded(args)


if __name__ == "__main__":
    raise SystemExit(main())
