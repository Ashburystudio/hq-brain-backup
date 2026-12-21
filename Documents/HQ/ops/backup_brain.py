#!/usr/bin/env python3
"""Disaster-recovery Brain Backup for Robert's entire AI workspace.

Creates a lightweight compressed zip snapshot at HQ/99_Backups/brain-backup-YYYY-MM-DD.zip
containing all Markdown, Python ops scripts, skills, bot definitions, ledgers, and
non-secret configs across HQ + all 8 Documents folders + Antigravity/Claude plugins.

Strictly skips heavy media/caches, confidential client/clone folders, and ALL secrets/tokens.
Standard library only.
"""
from __future__ import annotations

import datetime
import fnmatch
import shutil
import zipfile
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = Path(r"C:\Users\Bots\Documents")
BACKUPS_DIR = HQ_ROOT / "99_Backups"
TRASH_DIR = HQ_ROOT / "_trash"

MEDIA_EXTS = {
    ".mp4", ".mov", ".mkv", ".avi", ".webm", ".wav", ".mp3", ".m4a", ".flac",
    ".png", ".jpg", ".jpeg", ".webp", ".gif", ".psd", ".blend", ".zip", ".7z",
    ".rar", ".pdf", ".exe", ".dll", ".db", ".db-wal", ".db-shm",
}
SKIP_DIRS = {
    "node_modules", ".git", "__pycache__", ".venv", "venv", "_scratch",
    "exports", "cache", "graphify-out", "_trash", "99_Backups",
    "clients", "pipeline", "clone", "hook-tokens", ".mcp-auth",
    "mcp-results", "backups",
}
SECRET_GLOBS = (
    "*oauth*", "*credential*", "*token*", "*secret*", ".env*",
    "*auth*.json", "*auth*.yaml", "*auth*.yml",
    "*-key", "*.key", "*.pem", "*.p12", "*always-allow*",
    "mcp_config.json", "attachment-names.key", "browser-engine-key",
)

SIBLING_FOLDERS = [
    "AI Faceless Youtube",
    "AI Radar",
    "Ashbury Studios",
    "Business Team",
    "Cinema Lab",
    "Content Factory",
    "Game Theory",
    "Viral Lab",
]


def is_secret(name: str) -> bool:
    low = name.lower()
    return any(fnmatch.fnmatch(low, pat) for pat in SECRET_GLOBS)


def should_skip_dir(part: str) -> bool:
    return part in SKIP_DIRS or part.lower() in SKIP_DIRS


def add_tree(zf: zipfile.ZipFile, src_root: Path, arc_prefix: str) -> tuple[int, int]:
    files_added = 0
    bytes_raw = 0
    if not src_root.exists():
        return 0, 0
    for p in src_root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(src_root)
        if any(should_skip_dir(part) for part in rel.parts[:-1]):
            continue
        if p.suffix.lower() in MEDIA_EXTS:
            continue
        if is_secret(p.name):
            continue
        arc_name = f"{arc_prefix}/{rel.as_posix()}"
        zf.write(p, arcname=arc_name)
        files_added += 1
        bytes_raw += p.stat().st_size
    return files_added, bytes_raw


def add_single_file(zf: zipfile.ZipFile, src: Path, arc_name: str) -> tuple[int, int]:
    if not src.exists() or not src.is_file() or is_secret(src.name):
        return 0, 0
    zf.write(src, arcname=arc_name)
    return 1, src.stat().st_size


def rotate_old_backups(keep: int = 3) -> None:
    zips = sorted(BACKUPS_DIR.glob("brain-backup-*.zip"), key=lambda p: p.stat().st_mtime, reverse=True)
    if len(zips) <= keep:
        return
    stamp = datetime.date.today().isoformat()
    archive_dir = TRASH_DIR / f"backups-{stamp}"
    archive_dir.mkdir(parents=True, exist_ok=True)
    for old_zip in zips[keep:]:
        shutil.move(str(old_zip), str(archive_dir / old_zip.name))
        print(f"[ROTATE] Moved old backup {old_zip.name} -> _trash/backups-{stamp}/")


def main() -> int:
    BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.date.today().isoformat()
    out_zip = BACKUPS_DIR / f"brain-backup-{stamp}.zip"

    total_files = 0
    total_raw = 0

    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        # 1. HQ itself (excluding 99_Backups, graphify-out, _trash, .git)
        c, b = add_tree(zf, HQ_ROOT, "Documents/HQ")
        total_files += c
        total_raw += b

        # 2. All 8 sibling Documents folders (text/code/skills/ledgers only)
        for folder in SIBLING_FOLDERS:
            c, b = add_tree(zf, DOCS_ROOT / folder, f"Documents/{folder}")
            total_files += c
            total_raw += b

        # 3. Antigravity plugins & global config.json
        gemini_cfg = Path(r"C:\Users\Bots\.gemini\config")
        c, b = add_tree(zf, gemini_cfg / "plugins", "dot_gemini/config/plugins")
        total_files += c
        total_raw += b
        c, b = add_single_file(zf, gemini_cfg / "config.json", "dot_gemini/config/config.json")
        total_files += c
        total_raw += b

        # 4. Global Claude skills
        c, b = add_tree(zf, Path(r"C:\Users\Bots\.claude\skills"), "dot_claude/skills")
        total_files += c
        total_raw += b

        # 5. Non-secret OpenMausBot structural files
        omb = Path(r"C:\Users\Bots\.openmausbot")
        for fname in ("bots.json", "routines.json", "owner-routines.json", "section-contexts.json", "groups.json"):
            c, b = add_single_file(zf, omb / fname, f"dot_openmausbot/{fname}")
            total_files += c
            total_raw += b

    rotate_old_backups(keep=3)
    zip_mb = out_zip.stat().st_size / (1024 * 1024)
    raw_mb = total_raw / (1024 * 1024)
    print(f"[OK] Created {out_zip.name}: {total_files} files | {raw_mb:.2f} MB raw -> {zip_mb:.2f} MB zipped")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
