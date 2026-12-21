#!/usr/bin/env python3
"""Read-only HQ Digest collector.

Safely reads HQ files and non-confidential status/scout surfaces across all 8
sibling folders in C:\\Users\\Bots\\Documents, outputting:
  - HQ/00_Cockpit/daily_snapshot.md
  - HQ/00_Cockpit/dashboard_data.js

Never reads Business Team/clients/, Business Team/pipeline/, or Ashbury Studios/clone/.
Standard library only.
"""
from __future__ import annotations

import csv
import datetime
import json
import re
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = Path(r"C:\Users\Bots\Documents")
COCKPIT = HQ_ROOT / "00_Cockpit"
KNOWLEDGE = HQ_ROOT / "01_Knowledge"
HANDOFFS = HQ_ROOT / "03_Handoffs"
SKILLS_MANIFEST = HQ_ROOT / "04_Skills_Master" / "skills_manifest.json"
BACKUPS_DIR = HQ_ROOT / "99_Backups"

FORBIDDEN_PARTS = {"clients", "pipeline", "clone"}


def is_safe_path(path: Path) -> bool:
    return not any(p.lower() in FORBIDDEN_PARTS for p in path.parts)


def read_text_safe(path: Path, max_lines: int | None = None) -> str:
    if not path.exists() or not path.is_file() or not is_safe_path(path):
        return ""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if max_lines is not None:
        lines = lines[:max_lines]
    return "\n".join(lines)


def first_non_empty(path: Path, limit: int = 12) -> list[str]:
    if not path.exists() or not is_safe_path(path):
        return []
    out = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if s:
            out.append(s)
        if len(out) >= limit:
            break
    return out


def latest_md_files(folder: Path, limit: int = 3) -> list[dict]:
    if not folder.exists() or not is_safe_path(folder):
        return []
    files = [
        p for p in folder.glob("*.md")
        if p.is_file() and not p.name.startswith("_") and p.name.upper() != "README.MD"
    ]
    files.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    items = []
    for p in files[:limit]:
        mtime = datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        preview = first_non_empty(p, 10)
        title = p.stem
        for line in preview:
            if line.startswith("#"):
                title = line.lstrip("# ").strip()
                break
        items.append({
            "name": p.name,
            "title": title,
            "path": str(p),
            "updated": mtime,
            "preview": preview,
        })
    return items


def parse_goals_csv() -> list[dict]:
    csv_path = COCKPIT / "goals_tracker.csv"
    if not csv_path.exists():
        return []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def parse_proposals() -> dict[str, list[dict]]:
    md_path = COCKPIT / "inbox_proposals.md"
    if not md_path.exists():
        return {"pending": [], "approved": [], "rejected": []}
    text = md_path.read_text(encoding="utf-8", errors="replace")
    sections = {"pending": [], "approved": [], "rejected": []}
    bucket = None
    cur: dict | None = None

    def flush():
        nonlocal cur
        if cur and bucket:
            cur["body"] = "\n".join(cur["lines"]).strip()
            del cur["lines"]
            sections[bucket].append(cur)
        cur = None

    for line in text.splitlines():
        low = line.strip().lower()
        if low.startswith("## pending"):
            flush()
            bucket = "pending"
            continue
        if low.startswith("## approved"):
            flush()
            bucket = "approved"
            continue
        if low.startswith("## archived") or low.startswith("## rejected"):
            flush()
            bucket = "rejected"
            continue
        m = re.match(r"^###\s+(P-\d+)\s+[—-]\s+(.+)$", line.strip())
        if m and bucket:
            flush()
            cur = {"id": m.group(1), "title": m.group(2).strip(), "lines": []}
        elif cur is not None:
            cur["lines"].append(line)
    flush()
    return sections


def parse_post_mortems() -> list[dict]:
    pm_dir = COCKPIT / "post_mortems"
    if not pm_dir.exists():
        return []
    items = []
    for p in sorted(pm_dir.glob("*.md"), reverse=True):
        if p.name.startswith("_"):
            continue
        items.append({
            "name": p.name,
            "path": str(p),
            "preview": first_non_empty(p, 12),
        })
    return items


def collect_knowledge() -> dict:
    inbox_dir = KNOWLEDGE / "00_inbox"
    inbox_files = []
    if inbox_dir.exists():
        for p in sorted(inbox_dir.iterdir()):
            if p.is_file() and p.name.upper() != "README.MD":
                inbox_files.append({
                    "name": p.name,
                    "path": str(p),
                    "updated": datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M"),
                    "preview": first_non_empty(p, 6) if p.suffix.lower() in {".md", ".txt"} else [],
                })

    concepts_dir = KNOWLEDGE / "concepts"
    concepts = []
    if concepts_dir.exists():
        for p in sorted(concepts_dir.glob("*.md")):
            if p.name.startswith("_"):
                continue
            prev = first_non_empty(p, 8)
            title = prev[0].lstrip("# ").strip() if prev else p.stem
            concepts.append({
                "name": p.name,
                "title": title,
                "path": str(p),
                "preview": prev,
            })

    lessons = []
    ll_path = KNOWLEDGE / "lessons_learned.md"
    if ll_path.exists():
        for line in ll_path.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.strip().startswith("- "):
                lessons.append(line.strip()[2:])

    return {
        "inbox_count": len(inbox_files),
        "inbox": inbox_files,
        "concepts_count": len(concepts),
        "concepts": concepts,
        "lessons": lessons,
    }


def collect_handoffs() -> list[dict]:
    batons = []
    cf_prod = DOCS_ROOT / "Content Factory" / "productions"
    if cf_prod.exists():
        for hp in sorted(cf_prod.rglob("HANDOFF.md")):
            if not is_safe_path(hp):
                continue
            rel = hp.relative_to(DOCS_ROOT)
            batons.append({
                "project": hp.parent.name,
                "venture": "Content Factory",
                "path": str(hp),
                "rel_path": str(rel),
                "updated": datetime.datetime.fromtimestamp(hp.stat().st_mtime).strftime("%Y-%m-%d %H:%M"),
                "preview": first_non_empty(hp, 12),
            })
    return batons


def collect_skills_summary() -> dict:
    if not SKILLS_MANIFEST.exists():
        return {"shared_count": 0, "global_count": 0, "skills": []}
    manifest = json.loads(SKILLS_MANIFEST.read_text(encoding="utf-8"))
    skills = []
    for bucket in ("shared_skills", "global_skills"):
        for name, entry in manifest.get(bucket, {}).items():
            master_exists = (HQ_ROOT / "04_Skills_Master" / name / "SKILL.md").exists()
            skills.append({
                "name": name,
                "tier": "Shared" if bucket == "shared_skills" else "Global",
                "targets_count": len(entry.get("targets", [])),
                "targets": entry.get("targets", []),
                "master_ready": master_exists,
            })
    return {
        "shared_count": len(manifest.get("shared_skills", {})),
        "global_count": len(manifest.get("global_skills", {})),
        "excluded_relay": manifest.get("excluded_relay_managed", []),
        "excluded_collisions": manifest.get("excluded_venture_specific_collisions", []),
        "skills": skills,
    }


def collect_game_theory() -> dict:
    pred_csv = DOCS_ROOT / "Game Theory" / "ledger" / "predictions.csv"
    if not pred_csv.exists():
        return {"count": 0, "rows": []}
    with pred_csv.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return {"count": len(rows), "rows": rows[-5:]}


def collect_ashbury_contests() -> dict:
    opp_path = DOCS_ROOT / "Ashbury Studios" / "lab" / "opportunities.md"
    if not opp_path.exists() or not is_safe_path(opp_path):
        return {"path": str(opp_path), "updated": "", "preview": []}
    mtime = datetime.datetime.fromtimestamp(opp_path.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
    return {
        "path": str(opp_path),
        "updated": mtime,
        "preview": first_non_empty(opp_path, 30),
    }


def collect_training_summary() -> dict:
    """Safely summarize Cinematography & Memory PAO training progress."""
    state_path = KNOWLEDGE / "training" / "training_state.json"
    curr_path = KNOWLEDGE / "training" / "cinematography_curriculum.json"
    if not state_path.exists():
        return {}
    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
        today_str = datetime.date.today().isoformat()
        c_state = state.get("cinematography", {})
        cur_lvl = int(c_state.get("current_level", 1))
        c_items = c_state.get("items", {})
        lvl_ids: set[str] = set()
        if curr_path.exists():
            curr = json.loads(curr_path.read_text(encoding="utf-8"))
            lvl_ids = {str(x["id"]) for x in curr if int(x.get("level", 0)) == cur_lvl}
        lvl_total = len(lvl_ids) or 50
        c_seen = sum(1 for k in c_items if not lvl_ids or k in lvl_ids)
        c_strong = sum(1 for k, v in c_items.items() if (not lvl_ids or k in lvl_ids) and int(v.get("stage", 0)) >= 4)
        c_due = sum(1 for v in c_items.values() if v.get("next_due") and v["next_due"] <= today_str)

        m_state = state.get("memory", {})
        ph_items = m_state.get("phonetics_items", {})
        pao_items = m_state.get("pao_items", {})
        ph_mastered = sum(1 for v in ph_items.values() if int(v.get("stage", 0)) >= 2)
        pao_strong = sum(1 for v in pao_items.values() if int(v.get("stage", 0)) >= 4)
        m_due = sum(
            1 for v in list(ph_items.values()) + list(pao_items.values())
            if v.get("next_due") and v["next_due"] <= today_str
        )
        return {
            "cinema": {
                "level": cur_lvl,
                "seen": c_seen,
                "level_total": lvl_total,
                "strong": c_strong,
                "due_today": c_due,
            },
            "memory": {
                "phase": m_state.get("phase", "phase0_phonetics"),
                "phonetics_mastered": ph_mastered,
                "pao_seen": len(pao_items),
                "pao_strong": pao_strong,
                "palaces_mastered": len(m_state.get("palaces_mastered", [])),
                "cards_stage": int(m_state.get("cards_stage", 0)),
                "due_today": m_due,
            },
        }
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def collect_ventures() -> list[dict]:
    yt_eps_dir = DOCS_ROOT / "AI Faceless Youtube" / "episodes"
    yt_eps = [d.name for d in sorted(yt_eps_dir.iterdir()) if d.is_dir()] if yt_eps_dir.exists() else []

    cf_prods_dir = DOCS_ROOT / "Content Factory" / "productions"
    cf_items = []
    if cf_prods_dir.exists():
        for cat in sorted(cf_prods_dir.iterdir()):
            if cat.is_dir():
                subs = [s.name for s in sorted(cat.iterdir()) if s.is_dir()]
                cf_items.append(f"{cat.name}: {', '.join(subs) if subs else '(empty)'}")

    return [
        {
            "name": "Business Team",
            "path": str(DOCS_ROOT / "Business Team"),
            "bots": 7,
            "role": "Clients, sales, pricing, G4 release & master shared files",
            "status_preview": first_non_empty(DOCS_ROOT / "Business Team" / "status-board.md", 15),
        },
        {
            "name": "Ashbury Studios",
            "path": str(DOCS_ROOT / "Ashbury Studios"),
            "bots": 12,
            "role": "Luxury commercial & client cinema (G1–G3)",
            "status_preview": first_non_empty(DOCS_ROOT / "Ashbury Studios" / "status-board.md", 15),
        },
        {
            "name": "Content Factory",
            "path": str(DOCS_ROOT / "Content Factory"),
            "bots": 0,
            "role": "Unaffiliated AI films, dramas & contest shorts",
            "status_preview": cf_items or ["(no productions yet)"],
        },
        {
            "name": "AI Faceless Youtube",
            "path": str(DOCS_ROOT / "AI Faceless Youtube"),
            "bots": 16,
            "role": "Faceless business-history documentary channel",
            "status_preview": [f"Episodes ({len(yt_eps)}): {', '.join(yt_eps[:8])}" if yt_eps else "No episodes yet"],
        },
    ]


def collect_backups() -> list[dict]:
    if not BACKUPS_DIR.exists():
        return []
    zips = sorted(BACKUPS_DIR.glob("*.zip"), key=lambda p: p.stat().st_mtime, reverse=True)
    return [
        {
            "name": z.name,
            "size_mb": round(z.stat().st_size / (1024 * 1024), 2),
            "updated": datetime.datetime.fromtimestamp(z.stat().st_mtime).strftime("%Y-%m-%d %H:%M"),
        }
        for z in zips
    ]


def build_snapshot_md(data: dict) -> str:
    lines = [
        f"# HQ Daily Snapshot",
        f"- **Generated:** `{data['generated_at']}`",
        f"- **Workspace:** `{HQ_ROOT}` (junction: `C:\\Users\\Bots\\Documents\\HQ`)",
        f"- **Today's Brief:** `00_Cockpit/TODAY.md` ({len(data.get('morning_brief', {}).get('history', []))} archived brief(s))",
        "",
        "## 1. Active Goals",
    ]
    active = [g for g in data["goals"] if g.get("status", "").lower() != "completed"]
    for g in active:
        lines.append(
            f"- **{g['id']}** [{g['venture']}] ({g['priority']}, {g['progress_pct']}%, due {g['target_date']}): {g['title']}"
        )
    if not active:
        lines.append("- *(No active goals in `goals_tracker.csv`)*")

    lines += ["", f"## 2. Pending Proposals ({len(data['proposals']['pending'])})"]
    for p in data["proposals"]["pending"]:
        lines.append(f"- **{p['id']}** — {p['title']}")

    k = data["knowledge"]
    lines += [
        "",
        f"## 3. Knowledge Inbox ({k['inbox_count']} items) & Concepts ({k['concepts_count']} cards)",
    ]
    for item in k["inbox"]:
        lines.append(f"- Inbox: `{item['name']}` ({item['updated']})")
    if not k["inbox"]:
        lines.append("- Inbox is clear.")

    lines += ["", "## 4. Active Project Batons (`HANDOFF.md`)"]
    for b in data["handoffs"]:
        lines.append(f"- **{b['project']}** ({b['venture']}, updated {b['updated']}): `{b['path']}`")

    lines += ["", "## 5. Latest Scout Outputs"]
    for scout, key in [
        ("AI Radar (Digests)", "ai_radar_digests"),
        ("AI Radar (Audits)", "ai_radar_audits"),
        ("Cinema Lab (Digests)", "cinema_digests"),
        ("Cinema Lab (Blueprints)", "cinema_blueprints"),
        ("Viral Lab (Hunts)", "viral_hunts"),
        ("Viral Lab (Skeletons)", "viral_skeletons"),
    ]:
        items = data["scouts"][key]
        if items:
            top = items[0]
            lines.append(f"- **{scout}:** `{top['name']}` ({top['updated']}) — {top['title']}")
        else:
            lines.append(f"- **{scout}:** *(none yet)*")
    gt = data["scouts"]["game_theory"]
    lines.append(f"- **Game Theory Ledger:** {gt['count']} prediction(s) logged")
    ac = data["scouts"].get("ashbury_contests", {})
    lines.append(
        f"- **Technique Scout #16 (Contests & AI-Film Jobs):** `{ac.get('path', '')}` (updated {ac.get('updated', 'n/a')})"
    )

    lines += ["", "## 6. Ventures Status"]
    for v in data["ventures"]:
        preview = v["status_preview"][0] if v["status_preview"] else "(no status preview)"
        lines.append(f"- **{v['name']}** ({v['bots']} bots): {preview}")

    tr = data.get("training") or {}
    if tr:
        tc = tr.get("cinema", {})
        tm = tr.get("memory", {})
        lines += [
            "",
            "## 7. Daily Mastery Training (Cinematography & Memory PAO)",
            f"- **Cinematography (Chiron):** Level {tc.get('level', 1)} — {tc.get('seen', 0)}/{tc.get('level_total', 50)} seen, {tc.get('strong', 0)} strong (14d+), {tc.get('due_today', 0)} due today",
            f"- **Memory ({tm.get('phase', 'phase0_phonetics')}):** Phonetics {tm.get('phonetics_mastered', 0)}/10 mastered | PAO {tm.get('pao_seen', 0)}/100 seen ({tm.get('pao_strong', 0)} strong) | Palaces {tm.get('palaces_mastered', 0)}/5 | Cards Stage {tm.get('cards_stage', 0)}/4 | {tm.get('due_today', 0)} due today",
        ]

    return "\n".join(lines) + "\n"


def main() -> int:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data = {
        "generated_at": now,
        "hq_path": str(HQ_ROOT),
        "hq_junction": r"C:\Users\Bots\Documents\HQ",
        "goals": parse_goals_csv(),
        "goals_active_md": read_text_safe(COCKPIT / "goals_active.md"),
        "goals_completed_md": read_text_safe(COCKPIT / "goals_completed.md"),
        "post_mortems": parse_post_mortems(),
        "proposals": parse_proposals(),
        "knowledge": collect_knowledge(),
        "handoffs": collect_handoffs(),
        "skills": collect_skills_summary(),
        "ventures": collect_ventures(),
        "scouts": {
            "ai_radar_digests": latest_md_files(DOCS_ROOT / "AI Radar" / "digests", 3),
            "ai_radar_audits": latest_md_files(DOCS_ROOT / "AI Radar" / "audits", 3),
            "cinema_digests": latest_md_files(DOCS_ROOT / "Cinema Lab" / "digests", 3),
            "cinema_blueprints": latest_md_files(DOCS_ROOT / "Cinema Lab" / "blueprints", 3),
            "viral_hunts": latest_md_files(DOCS_ROOT / "Viral Lab" / "hunts", 3),
            "viral_skeletons": latest_md_files(DOCS_ROOT / "Viral Lab" / "skeletons", 3),
            "game_theory": collect_game_theory(),
            "ashbury_contests": collect_ashbury_contests(),
        },
        "backups": collect_backups(),
        "training": collect_training_summary(),
        "morning_brief": {
            "today_md": read_text_safe(COCKPIT / "TODAY.md"),
            "history": latest_md_files(COCKPIT / "morning_briefs", 7),
        },
    }

    (COCKPIT / "daily_snapshot.md").write_text(build_snapshot_md(data), encoding="utf-8")
    js_payload = "window.HQ_DATA = " + json.dumps(data, indent=2, ensure_ascii=False) + ";\n"
    (COCKPIT / "dashboard_data.js").write_text(js_payload, encoding="utf-8")
    print(f"[OK] Refreshed daily_snapshot.md and dashboard_data.js at {now}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
