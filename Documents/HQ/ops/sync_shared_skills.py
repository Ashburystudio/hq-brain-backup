#!/usr/bin/env python3
"""1-Master Skills Library manager for HQ.

Maintains canonical copies of shared and global skills inside HQ/04_Skills_Master/
and propagates updates safely to Antigravity plugins and venture .claude/skills/ folders.

Usage:
  py ops/sync_shared_skills.py --seed
  py ops/sync_shared_skills.py --check
  py ops/sync_shared_skills.py --apply [--prune]
  py ops/sync_shared_skills.py --add <skill_name> --targets <path1> [<path2> ...]
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import shutil
import sys
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = HQ_ROOT / "04_Skills_Master"
MANIFEST_PATH = SKILLS_ROOT / "skills_manifest.json"
TRASH_ROOT = HQ_ROOT / "_trash"
SKIP_PARTS = {"__pycache__", ".git", ".pytest_cache"}
SKIP_SUFFIXES = {".pyc", ".pyo"}


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def save_manifest(data: dict) -> None:
    MANIFEST_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def iter_skill_entries(manifest: dict):
    """Yield (group, skill_name, entry_dict) across shared and global skills."""
    for group in ("shared_skills", "global_skills"):
        for name, entry in manifest.get(group, {}).items():
            yield group, name, entry


def file_map(root: Path) -> dict[str, Path]:
    """Return relative POSIX path -> absolute Path for all tracked files under root."""
    if not root.exists():
        return {}
    result: dict[str, Path] = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if any(part in SKIP_PARTS for part in p.relative_to(root).parts):
            continue
        if p.suffix.lower() in SKIP_SUFFIXES:
            continue
        result[p.relative_to(root).as_posix()] = p
    return result


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def target_label(path: Path) -> str:
    s = str(path)
    if "Ashbury Studios" in s:
        return "ashbury"
    if "AI Faceless Youtube" in s:
        return "youtube"
    if ".gemini\\config\\plugins" in s:
        return "gemini_plugins"
    if ".claude\\skills" in s:
        return "claude_global"
    return path.parent.name or "target"


def trash_backup(file_path: Path, skill_name: str, t_label: str, rel: str, stamp: str) -> None:
    dest = TRASH_ROOT / f"skill-sync-{stamp}" / skill_name / t_label / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(file_path, dest)


def cmd_seed(manifest: dict) -> int:
    stamp = datetime.date.today().isoformat()
    seeded = 0
    for _group, name, entry in iter_skill_entries(manifest):
        src = Path(entry["seed_source"])
        dst = SKILLS_ROOT / name
        if not src.exists():
            print(f"[WARN] Seed source missing for {name}: {src}")
            continue
        src_files = file_map(src)
        dst_files = file_map(dst)
        for rel, src_file in src_files.items():
            out_file = dst / rel
            if out_file.exists() and sha256(out_file) == sha256(src_file):
                continue
            if out_file.exists():
                trash_backup(out_file, name, "master", rel, stamp)
            out_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, out_file)
        for rel, old_file in dst_files.items():
            if rel not in src_files:
                trash_backup(old_file, name, "master-extra", rel, stamp)
                old_file.unlink()
        seeded += 1
        print(f"[SEEDED] {name} ({len(src_files)} files)")
    print(f"\nSeeded {seeded} skills into {SKILLS_ROOT}")
    return 0


def compare_skill(name: str, master_dir: Path, targets: list[str]) -> list[dict]:
    master_files = file_map(master_dir)
    master_hashes = {rel: sha256(p) for rel, p in master_files.items()}
    reports = []
    for t_str in targets:
        t_path = Path(t_str)
        t_files = file_map(t_path)
        drifted = []
        missing = []
        extra = []
        for rel, m_hash in master_hashes.items():
            if rel not in t_files:
                missing.append(rel)
            elif sha256(t_files[rel]) != m_hash:
                drifted.append(rel)
        for rel in t_files:
            if rel not in master_hashes:
                extra.append(rel)
        status = "IN_SYNC"
        if not t_path.exists():
            status = "MISSING_TARGET_DIR"
        elif drifted or missing:
            status = "DRIFTED"
        elif extra:
            status = "EXTRA_ONLY"
        reports.append({
            "skill": name,
            "target": t_str,
            "label": target_label(t_path),
            "status": status,
            "drifted": drifted,
            "missing": missing,
            "extra": extra,
        })
    return reports


def cmd_check(manifest: dict, json_out: bool = False) -> int:
    all_reports = []
    drifted_count = 0
    for _group, name, entry in iter_skill_entries(manifest):
        master_dir = SKILLS_ROOT / name
        if not master_dir.exists():
            print(f"[MISSING_MASTER] {name}: run --seed first")
            drifted_count += 1
            continue
        reps = compare_skill(name, master_dir, entry.get("targets", []))
        all_reports.extend(reps)
        for r in reps:
            if r["status"] in ("DRIFTED", "MISSING_TARGET_DIR"):
                drifted_count += 1
    if json_out:
        print(json.dumps({"drifted_targets": drifted_count, "reports": all_reports}, indent=2))
        return 0 if drifted_count == 0 else 1

    for r in all_reports:
        st = r["status"]
        if st == "IN_SYNC":
            continue
        print(f"[{st}] {r['skill']} -> {r['label']} ({r['target']})")
        if r["drifted"]:
            print(f"  drifted: {', '.join(r['drifted'])}")
        if r["missing"]:
            print(f"  missing_in_target: {', '.join(r['missing'])}")
        if r["extra"]:
            print(f"  extra_in_target: {', '.join(r['extra'])}")

    in_sync = sum(1 for r in all_reports if r["status"] == "IN_SYNC")
    extra_only = sum(1 for r in all_reports if r["status"] == "EXTRA_ONLY")
    print(
        f"\nSummary: {len(all_reports)} target bindings checked | "
        f"{in_sync} in sync | {extra_only} extra-files-only | {drifted_count} drifted/missing"
    )
    return 0 if drifted_count == 0 else 1


def cmd_apply(manifest: dict, prune: bool = False) -> int:
    stamp = datetime.date.today().isoformat()
    updated_files = 0
    pruned_files = 0
    for _group, name, entry in iter_skill_entries(manifest):
        master_dir = SKILLS_ROOT / name
        if not master_dir.exists():
            print(f"[SKIP] Master folder missing for {name}")
            continue
        master_files = file_map(master_dir)
        master_hashes = {rel: sha256(p) for rel, p in master_files.items()}
        for t_str in entry.get("targets", []):
            t_path = Path(t_str)
            t_label = target_label(t_path)
            t_files = file_map(t_path)
            for rel, m_file in master_files.items():
                dst = t_path / rel
                if rel in t_files and sha256(t_files[rel]) == master_hashes[rel]:
                    continue
                if dst.exists():
                    trash_backup(dst, name, t_label, rel, stamp)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(m_file, dst)
                updated_files += 1
                print(f"[SYNC] {name}/{rel} -> {t_label}")
            if prune:
                for rel, old_file in t_files.items():
                    if rel not in master_hashes:
                        trash_backup(old_file, name, t_label, rel, stamp)
                        old_file.unlink()
                        pruned_files += 1
                        print(f"[PRUNE->TRASH] {name}/{rel} ({t_label})")
    print(f"\nApply complete: {updated_files} files synced, {pruned_files} extra files moved to _trash.")
    return 0


def cmd_add(manifest: dict, skill_name: str, targets: list[str], group: str) -> int:
    master_dir = SKILLS_ROOT / skill_name
    if not (master_dir / "SKILL.md").exists():
        print(f"[ERROR] Place {skill_name}/SKILL.md inside {SKILLS_ROOT} before registering.", file=sys.stderr)
        return 2
    bucket = "shared_skills" if len(targets) > 1 or group == "shared" else "global_skills"
    manifest.setdefault(bucket, {})[skill_name] = {
        "seed_source": str(master_dir),
        "targets": targets,
    }
    save_manifest(manifest)
    print(f"[ADDED] Registered '{skill_name}' under {bucket} with {len(targets)} target(s).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="HQ 1-Master Skills Sync")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--seed", action="store_true", help="Seed 04_Skills_Master from manifest seed_source paths")
    mode.add_argument("--check", action="store_true", help="Check drift between master and targets")
    mode.add_argument("--apply", action="store_true", help="Propagate master skills to all targets")
    mode.add_argument("--add", metavar="SKILL_NAME", help="Register a new skill from 04_Skills_Master")
    parser.add_argument("--targets", nargs="+", default=[], help="Target directories for --add")
    parser.add_argument("--group", choices=["shared", "global"], default="shared", help="Manifest group for --add")
    parser.add_argument("--prune", action="store_true", help="Move target-only extra files to _trash during --apply")
    parser.add_argument("--json", action="store_true", help="JSON output for --check")
    args = parser.parse_args()

    manifest = load_manifest()
    if args.seed:
        return cmd_seed(manifest)
    if args.check:
        return cmd_check(manifest, json_out=args.json)
    if args.apply:
        return cmd_apply(manifest, prune=args.prune)
    if args.add:
        return cmd_add(manifest, args.add, args.targets, args.group)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
