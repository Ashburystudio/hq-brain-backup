#!/usr/bin/env python3
"""Automated, secret-safe GitHub backup & version-control mirror for HQ + all ventures.

Mirrors uncompressed text/Markdown/code/skills/configs into a standalone git repo at
C:\\Users\\Bots\\.hq-github-mirror (outside OneDrive so .git never corrupts under sync,
and outside Documents\\ so sibling venture folders remain untouched).

Matches ops/backup_brain.py security firewalls and adds a Layer-2 content regex scanner
plus a 2 MB per-file cap so secrets and heavy binaries can never reach GitHub.

Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import fnmatch
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = Path(r"C:\Users\Bots\Documents")
MIRROR_ROOT = Path(r"C:\Users\Bots\.hq-github-mirror")
TRASH_DIR = HQ_ROOT / "_trash"

MAX_BYTES = 2 * 1024 * 1024  # 2 MB cap per file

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
OMB_FILES = (
    "bots.json",
    "routines.json",
    "owner-routines.json",
    "section-contexts.json",
    "groups.json",
)

SECRET_PATTERNS = [
    ("openai_or_sk", re.compile(r"sk-[A-Za-z0-9_-]{20,}")),
    ("github_ghp", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("github_pat", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("google_api", re.compile(r"AIza[0-9A-Za-z\-_]{30,}")),
    ("google_oauth_client_id", re.compile(r"[0-9]{8,}-[a-z0-9]+\.apps\.googleusercontent\.com")),
    ("google_oauth_client_secret", re.compile(r"GOCSPX-[A-Za-z0-9_-]{20,}")),
    ("private_key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("slack_token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{15,}")),
]

MIRROR_GITIGNORE = """\
# Safety net inside mirror repo
*.mp4
*.mov
*.wav
*.mp3
*.png
*.jpg
*.jpeg
*.webp
*.zip
*.7z
*.rar
*.blend
*.psd
*.db
.env*
*secret*
*credential*
*oauth*
*.pem
*.key
__pycache__/
"""

MIRROR_README = """\
# HQ Brain, Skills & Workflow Version Mirror

Automated, secret-safe text/code/skills mirror covering:
- `Documents/HQ/` — HQ Cockpit, Knowledge Brain, Registry, Handoffs, `04_Skills_Master`, `ops/`
- `Documents/<Venture>/` — All 8 sibling venture folders (Markdown, scripts, JSON configs only; excludes `clients/`, `pipeline/`, `clone/`)
- `dot_gemini/config/plugins/` — Antigravity plugin skills
- `dot_claude/skills/` — Global Claude skills
- `dot_openmausbot/` — Non-secret structural JSONs

Strictly excludes heavy media, caches, private client/clone folders, files > 2 MB, and any file matching secret filename globs or content API-key patterns.

## Quick Revert / Restore Commands
```powershell
# View recent snapshots (or filter to one skill/file)
py C:\\Users\\Bots\\Documents\\HQ\\ops\\github_sync.py --history
py C:\\Users\\Bots\\Documents\\HQ\\ops\\github_sync.py --history Documents/HQ/04_Skills_Master/video-prompter-2/SKILL.md

# Safely extract an older version into HQ/_trash/restored-YYYY-MM-DD/ without clobbering live files
py C:\\Users\\Bots\\Documents\\HQ\\ops\\github_sync.py --restore <commit> Documents/HQ/04_Skills_Master/video-prompter-2/SKILL.md
```
"""


def is_secret_name(name: str) -> bool:
    low = name.lower()
    return any(fnmatch.fnmatch(low, pat) for pat in SECRET_GLOBS)


def should_skip_dir(part: str) -> bool:
    return part in SKIP_DIRS or part.lower() in SKIP_DIRS


def detect_content_secret(src: Path) -> str | None:
    try:
        text = src.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None
    for label, pat in SECRET_PATTERNS:
        if pat.search(text):
            return label
    return None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def files_match(src: Path, dst: Path) -> bool:
    if not dst.exists() or not dst.is_file():
        return False
    ss = src.stat()
    ds = dst.stat()
    if ss.st_size != ds.st_size:
        return False
    if int(ss.st_mtime) == int(ds.st_mtime):
        return True
    return sha256_file(src) == sha256_file(dst)


def collect_sources() -> tuple[dict[str, Path], list[str], int]:
    """Return (rel_posix -> src_path, secret_skip_reports, skipped_oversize_count)."""
    mapping: dict[str, Path] = {}
    secret_skips: list[str] = []
    oversize_skips = 0

    def add_tree(src_root: Path, dst_prefix: str) -> None:
        nonlocal oversize_skips
        if not src_root.exists():
            return
        for p in src_root.rglob("*"):
            if not p.is_file():
                continue
            rel = p.relative_to(src_root)
            if any(should_skip_dir(part) for part in rel.parts[:-1]):
                continue
            if p.suffix.lower() in MEDIA_EXTS:
                continue
            if is_secret_name(p.name):
                continue
            try:
                size = p.stat().st_size
            except OSError:
                continue
            if size > MAX_BYTES:
                oversize_skips += 1
                continue
            rel_posix = f"{dst_prefix}/{rel.as_posix()}"
            hit = detect_content_secret(p)
            if hit:
                secret_skips.append(f"{rel_posix} (matched {hit})")
                continue
            mapping[rel_posix] = p

    def add_single(src: Path, rel_posix: str) -> None:
        nonlocal oversize_skips
        if not src.exists() or not src.is_file() or is_secret_name(src.name):
            return
        try:
            if src.stat().st_size > MAX_BYTES:
                oversize_skips += 1
                return
        except OSError:
            return
        hit = detect_content_secret(src)
        if hit:
            secret_skips.append(f"{rel_posix} (matched {hit})")
            return
        mapping[rel_posix] = src

    # 1. HQ itself
    add_tree(HQ_ROOT, "Documents/HQ")
    # 2. All 8 sibling Documents folders
    for folder in SIBLING_FOLDERS:
        add_tree(DOCS_ROOT / folder, f"Documents/{folder}")
    # 3. Antigravity plugins & global config.json
    gemini_cfg = Path(r"C:\Users\Bots\.gemini\config")
    add_tree(gemini_cfg / "plugins", "dot_gemini/config/plugins")
    add_single(gemini_cfg / "config.json", "dot_gemini/config/config.json")
    # 4. Global Claude skills
    add_tree(Path(r"C:\Users\Bots\.claude\skills"), "dot_claude/skills")
    # 5. Non-secret OpenMausBot structural files
    omb = Path(r"C:\Users\Bots\.openmausbot")
    for fname in OMB_FILES:
        add_single(omb / fname, f"dot_openmausbot/{fname}")

    return mapping, secret_skips, oversize_skips


def run_git(args: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    kwargs: dict = {
        "cwd": str(MIRROR_ROOT),
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "timeout": timeout,
    }
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    return subprocess.run(["git", *args], **kwargs)


def ensure_repo() -> None:
    MIRROR_ROOT.mkdir(parents=True, exist_ok=True)
    if not (MIRROR_ROOT / ".git").exists():
        res = run_git(["init", "-b", "main"])
        if res.returncode != 0:
            # Fallback for older git without -b
            res2 = run_git(["init"])
            if res2.returncode != 0:
                raise RuntimeError(f"git init failed: {res2.stderr.strip()}")
            run_git(["checkout", "-b", "main"])
    run_git(["config", "user.name", "Robert"])
    run_git(["config", "user.email", "robert@hq.local"])
    run_git(["config", "core.longpaths", "true"])
    run_git(["config", "core.autocrlf", "false"])


def sync_tree(mapping: dict[str, Path]) -> tuple[int, int]:
    copied = 0
    removed = 0
    keep_rel = set(mapping.keys()) | {".gitignore", "README.md"}

    # Write mirror meta files
    gi_path = MIRROR_ROOT / ".gitignore"
    if not gi_path.exists() or gi_path.read_text(encoding="utf-8", errors="ignore") != MIRROR_GITIGNORE:
        gi_path.write_text(MIRROR_GITIGNORE, encoding="utf-8")
        copied += 1
    rd_path = MIRROR_ROOT / "README.md"
    if not rd_path.exists() or rd_path.read_text(encoding="utf-8", errors="ignore") != MIRROR_README:
        rd_path.write_text(MIRROR_README, encoding="utf-8")
        copied += 1

    # Copy new/modified files
    for rel_posix, src in mapping.items():
        dst = MIRROR_ROOT / Path(rel_posix)
        if not files_match(src, dst):
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied += 1

    # Remove stale files no longer in source (git history keeps them forever)
    for existing in list(MIRROR_ROOT.rglob("*")):
        if not existing.is_file():
            continue
        rel = existing.relative_to(MIRROR_ROOT)
        if rel.parts and rel.parts[0] == ".git":
            continue
        rel_posix = rel.as_posix()
        if rel_posix not in keep_rel:
            existing.unlink()
            removed += 1

    # Clean empty directories (excluding .git)
    for d in sorted((p for p in MIRROR_ROOT.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
        rel = d.relative_to(MIRROR_ROOT)
        if rel.parts and rel.parts[0] == ".git":
            continue
        try:
            if not any(d.iterdir()):
                d.rmdir()
        except OSError:
            pass

    return copied, removed


def show_history(subpath: str | None) -> int:
    if not (MIRROR_ROOT / ".git").exists():
        print("[ERROR] Mirror repo does not exist yet. Run `py ops/github_sync.py` first.")
        return 1
    cmd = ["log", "-n", "20", "--oneline"]
    if subpath:
        cmd.extend(["--", subpath.replace("\\", "/")])
    res = run_git(cmd)
    if res.stdout:
        print(res.stdout.rstrip())
    if res.stderr:
        print(res.stderr.rstrip(), file=sys.stderr)
    return res.returncode


def restore_file(commit: str, relpath: str, out_dir: str | None) -> int:
    if not (MIRROR_ROOT / ".git").exists():
        print("[ERROR] Mirror repo does not exist yet.")
        return 1
    rel_posix = relpath.replace("\\", "/").lstrip("/")
    res = run_git(["show", f"{commit}:{rel_posix}"])
    if res.returncode != 0:
        print(f"[ERROR] Could not read {commit}:{rel_posix}: {res.stderr.strip()}", file=sys.stderr)
        return res.returncode
    stamp = datetime.date.today().isoformat()
    base = Path(out_dir) if out_dir else (TRASH_DIR / f"restored-{stamp}")
    dest = base / Path(rel_posix)
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Write raw bytes via git show binary-safely
    raw = subprocess.run(
        ["git", "show", f"{commit}:{rel_posix}"],
        cwd=str(MIRROR_ROOT),
        capture_output=True,
        timeout=60,
    )
    if raw.returncode != 0:
        print(f"[ERROR] Binary extract failed: {raw.stderr.decode('utf-8', 'replace').strip()}", file=sys.stderr)
        return raw.returncode
    dest.write_bytes(raw.stdout)
    print(f"[OK] Restored {commit}:{rel_posix} -> {dest}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Secret-safe GitHub backup mirror for HQ & ventures")
    ap.add_argument("--message", "-m", help="Custom git commit message")
    ap.add_argument("--remote", help="Set or update origin remote URL (e.g. https://github.com/user/repo.git)")
    ap.add_argument("--dry-run", action="store_true", help="Scan & report without modifying mirror or committing")
    ap.add_argument("--history", nargs="?", const="", help="Show recent commit log (optional subpath filter)")
    ap.add_argument("--restore", nargs=2, metavar=("COMMIT", "RELPATH"), help="Extract old version safely into HQ/_trash/")
    ap.add_argument("--out", help="Optional destination directory for --restore")
    args = ap.parse_args()

    if args.history is not None:
        return show_history(args.history or None)

    if args.restore:
        return restore_file(args.restore[0], args.restore[1], args.out)

    mapping, secret_skips, oversize_skips = collect_sources()
    print(f"[SCAN] {len(mapping)} files eligible | {len(secret_skips)} secret-skipped | {oversize_skips} oversize-skipped (>2 MB)")
    for s in secret_skips:
        print(f"[SECRET-SKIP] {s}")

    if args.dry_run:
        print("[DRY-RUN] No mirror writes or git commits performed.")
        return 0

    ensure_repo()

    if args.remote:
        cur = run_git(["remote", "get-url", "origin"])
        if cur.returncode == 0:
            r = run_git(["remote", "set-url", "origin", args.remote])
        else:
            r = run_git(["remote", "add", "origin", args.remote])
        if r.returncode != 0:
            print(f"[ERROR] Failed setting origin remote: {r.stderr.strip()}", file=sys.stderr)
            return 1
        print(f"[REMOTE] origin -> {args.remote}")

    copied, removed = sync_tree(mapping)
    print(f"[SYNC] {copied} updated | {removed} removed in {MIRROR_ROOT}")

    st_add = run_git(["add", "-A"])
    if st_add.returncode != 0:
        print(f"[ERROR] git add failed: {st_add.stderr.strip()}", file=sys.stderr)
        return 1

    st = run_git(["status", "--porcelain"])
    if st.stdout.strip():
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        msg = args.message or f"Auto-backup {stamp} ({len(mapping)} files)"
        c = run_git(["commit", "-m", msg])
        if c.returncode != 0:
            print(f"[ERROR] git commit failed: {c.stderr.strip()}", file=sys.stderr)
            return 1
        first_line = c.stdout.strip().splitlines()[0] if c.stdout.strip() else msg
        print(f"[COMMIT] {first_line}")
    else:
        print("[COMMIT] No changes since last snapshot.")

    rem = run_git(["remote", "get-url", "origin"])
    if rem.returncode == 0 and rem.stdout.strip():
        push = run_git(["push", "-u", "origin", "main"], timeout=60)
        if push.returncode == 0:
            print(f"[PUSH] Pushed main -> {rem.stdout.strip()}")
            return 0
        print(f"[WARN] git push failed: {push.stderr.strip()}", file=sys.stderr)
        return 1

    print("[OK] Local git commit saved (no GitHub remote configured yet — run: py ops/github_sync.py --remote <PRIVATE_REPO_URL>)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
