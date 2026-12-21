#!/usr/bin/env python3
"""Relay: the only bridge between the Business Team folder and the Ashbury Studios folder.

Usage:  py ops/relay.py            run it from either folder (the task "Ashbury relay" runs it every 5 minutes)
        py ops/relay.py --check    show what would happen, change nothing

1) Messages: each file or folder in a team's outbox/ is copied into the other team's inbox/, then moved to
   outbox/sent/. Business outbox -> Studio inbox. Studio outbox -> Business inbox.
2) Shared files: the Business Team folder holds the master copy of the files in MIRROR_FILES and MIRROR_DIRS
   (rules, brand brief, decision log, content plan, four shared skills, shared scripts). The Studio folder keeps
   read-only copies. A changed copy is refreshed and the old Studio copy goes to _trash/relay-<date>/.

Never deletes. Log: Business Team/ops/logs/relay-last.txt (events only) and relay-heartbeat.txt (last run).
Standard library only. Exit 0 = fine, 1 = a problem (see the log).
"""
import argparse
import datetime
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SETTLE_SECONDS = 5          # a message is picked up only after it has stopped changing for this long
MIRROR_FILES = [
    "AGENTS.md", "TEAMS.md",
    "bible/ashbury-brief.md", "bible/decisions.md", "plans/content-plan.md",
    "ops/relay.py", "ops/backup.py", "ops/build_claude_agents.py", "ops/check_setup.py",
    "ops/graphify_refresh.py", "ops/token_report.py",
]
MIRROR_DIRS = [
    ".claude/skills/ashbury-brand", ".claude/skills/studio-ops",
    ".claude/skills/research-and-sources", ".claude/skills/social-content",
]
SKIP_PARTS = {"__pycache__"}


def find(name, arg, env):
    if arg:
        return Path(arg)
    if os.environ.get(env):
        return Path(os.environ[env])
    return HERE if HERE.name == name else HERE.parent / name


class Run:
    def __init__(self, business, studio, check):
        self.b, self.s, self.check = business, studio, check
        self.events, self.problems = [], []

    def say(self, msg):
        self.events.append(msg)

    def problem(self, msg):
        self.problems.append(msg)
        self.events.append("PROBLEM " + msg)


def unique(path):
    if not path.exists():
        return path
    i = 2
    while True:
        cand = path.with_name(f"{path.stem}-{i}{path.suffix}") if path.is_file() else path.with_name(f"{path.name}-{i}")
        if not cand.exists():
            return cand
        i += 1


def newest_mtime(p):
    if p.is_file():
        return p.stat().st_mtime
    times = [q.stat().st_mtime for q in p.rglob("*") if q.is_file()]
    return max(times) if times else p.stat().st_mtime


def size_of(p):
    return p.stat().st_size if p.is_file() else sum(q.stat().st_size for q in p.rglob("*") if q.is_file())


def deliver(run, src_root, dst_root, label):
    outbox, inbox = src_root / "outbox", dst_root / "inbox"
    for d in (outbox / "sent", inbox / "done"):
        if not run.check:
            d.mkdir(parents=True, exist_ok=True)
    if not outbox.is_dir():
        return
    for item in sorted(outbox.iterdir()):
        if item.name in ("sent", "held") or item.name.startswith((".", "~")) or item.suffix in (".tmp", ".part"):
            continue
        if time.time() - newest_mtime(item) < SETTLE_SECONDS:
            continue
        if item.is_file() and item.suffix == ".md":
            first = item.read_text(encoding="utf-8", errors="replace").lstrip().splitlines()[:1]
            if not first or not first[0].startswith("TYPE:"):
                run.say(f"WARN {label}: {item.name} has no 'TYPE:' header line (delivered anyway)")
        dst = unique(inbox / item.name)
        if run.check:
            run.say(f"would deliver {label}: {item.name} -> {dst.relative_to(dst_root).as_posix()}")
            continue
        try:
            if item.is_dir():
                shutil.copytree(item, dst)
            else:
                shutil.copy2(item, dst)
            if size_of(dst) != size_of(item):
                raise OSError("size mismatch after copy")
            shutil.move(str(item), str(unique(outbox / "sent" / item.name)))
            run.say(f"delivered {label}: {item.name} -> {dst.relative_to(dst_root).as_posix()}")
        except Exception as e:  # leave the message in the outbox; the next run retries
            run.problem(f"{label}: could not deliver {item.name}: {e}")


def retire(path, root, stamp):
    """Move a replaced or stale file to _trash/relay-<date>/ inside its own folder (never delete)."""
    dest = unique(root / "_trash" / f"relay-{stamp}" / path.relative_to(root))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(dest))


def sync_file(run, rel, stamp):
    src, dst = run.b / rel, run.s / rel
    if not src.is_file():
        run.problem(f"shared file missing in Business Team: {rel}")
        return
    if dst.is_file() and dst.read_bytes() == src.read_bytes():
        return
    if run.check:
        run.say(f"would refresh Studio copy: {rel}")
        return
    try:
        if dst.exists():
            retire(dst, run.s, stamp)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        run.say(f"refreshed Studio copy: {rel}")
    except Exception as e:
        run.problem(f"could not refresh {rel}: {e}")


def sync_dir(run, rel, stamp):
    src, dst = run.b / rel, run.s / rel
    if not src.is_dir():
        run.problem(f"shared folder missing in Business Team: {rel}")
        return
    for f in sorted(src.rglob("*")):
        if f.is_file() and not (SKIP_PARTS & set(f.parts)):
            sync_file(run, f.relative_to(run.b).as_posix(), stamp)
    if dst.is_dir():
        for f in sorted(dst.rglob("*")):
            if f.is_file() and not (SKIP_PARTS & set(f.parts)) and not (src / f.relative_to(dst)).exists():
                if run.check:
                    run.say(f"would retire stale Studio file: {f.relative_to(run.s).as_posix()}")
                else:
                    retire(f, run.s, stamp)
                    run.say(f"retired stale Studio file: {f.relative_to(run.s).as_posix()}")


def write_log(run):
    logs = run.b / "ops" / "logs"
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        logs.mkdir(parents=True, exist_ok=True)
        (logs / "relay-heartbeat.txt").write_text(
            f"{stamp}  {'check' if run.check else 'run'}  {'PROBLEM' if run.problems else 'ok'}\n", encoding="utf-8")
        if run.events and not run.check:
            log = logs / "relay-last.txt"
            old = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
            new = [f"{stamp}  {e}" for e in run.events]
            log.write_text("\n".join((old + new)[-300:]) + "\n", encoding="utf-8")
    except OSError as e:
        print("could not write log:", e, file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="show what would happen; change nothing")
    ap.add_argument("--business", help="path to the Business Team folder")
    ap.add_argument("--studio", help="path to the Ashbury Studios folder")
    a = ap.parse_args()
    business = find("Business Team", a.business, "ASHBURY_BUSINESS")
    studio = find("Ashbury Studios", a.studio, "ASHBURY_STUDIO")
    run = Run(business, studio, a.check)
    for name, p in (("Business Team", business), ("Ashbury Studios", studio)):
        if not p.is_dir():
            run.problem(f"folder not found: {name} ({p})")
    if not run.problems:
        stamp = datetime.date.today().isoformat()
        deliver(run, business, studio, "Business -> Studio")
        deliver(run, studio, business, "Studio -> Business")
        for rel in MIRROR_FILES:
            sync_file(run, rel, stamp)
        for rel in MIRROR_DIRS:
            sync_dir(run, rel, stamp)
    if business.is_dir():
        write_log(run)
    for e in run.events:
        print(e)
    print(f"relay: {'PROBLEM' if run.problems else 'OK'} ({len(run.events)} events)")
    return 1 if run.problems else 0


if __name__ == "__main__":
    sys.exit(main())
