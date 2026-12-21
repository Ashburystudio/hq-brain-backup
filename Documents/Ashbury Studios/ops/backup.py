#!/usr/bin/env python3
"""Weekly backup of this team folder's setup (MausBot has no team export, so each folder is the master copy of its team).

Usage (from the team folder):  python ops/backup.py

Works in both the Business Team and Ashbury Studios folders. Zips the rules (AGENTS.md, TEAMS.md, TEAM.md), bible/,
plans/, skills, bots, workflows, and the team's knowledge folders (market/ for Business; taste/ and clone/ for the
Studio), text files only, plus ops scripts, into ops/backups/weekly-YYYY-MM-DD.zip. Keeps the newest 8 weekly zips and
moves older ones to _trash/ (never deletes). Films, media, client folders and the pipeline are not included.
"""
import datetime
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["AGENTS.md", "TEAMS.md", "TEAM.md", "README.md", "GRAPHIFY.md", ".graphifyignore", "CLAUDE.md", "GEMINI.md"]
DIRS = ["bible", "plans", ".claude/skills", "bots", "workflows", "market", "taste", "clone", "lab", "series", "ideas", "results"]  # missing ones are skipped
TEXT = {".md", ".csv", ".py", ".txt", ".json", ".cmd", ".ps1", ".yaml", ".yml"}  # text only: no media
KEEP = 8


def main():
    dest = ROOT / "ops" / "backups"
    dest.mkdir(parents=True, exist_ok=True)
    zpath = dest / f"weekly-{datetime.date.today().isoformat()}.zip"
    n = 0
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        paths = [ROOT / f for f in FILES]
        for d in DIRS:
            if (ROOT / d).is_dir():
                paths += [p for p in (ROOT / d).rglob("*") if p.is_file() and p.suffix.lower() in TEXT and "__pycache__" not in p.parts]
        paths += [p for p in (ROOT / "ops").glob("*") if p.suffix in (".py", ".cmd", ".ps1", ".txt")]
        for p in paths:
            if p.is_file():
                z.write(p, p.relative_to(ROOT).as_posix())
                n += 1
    old = sorted(dest.glob("weekly-*.zip"))[:-KEEP]
    trash = ROOT / "_trash"
    trash.mkdir(exist_ok=True)
    for o in old:
        shutil.move(str(o), str(trash / o.name))
    print(f"backup: {n} files -> {zpath.relative_to(ROOT).as_posix()} ({len(old)} old backups moved to _trash/)")


if __name__ == "__main__":
    main()
