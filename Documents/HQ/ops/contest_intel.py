#!/usr/bin/env python3
"""Constant-token (O(1)) Contest Intelligence & Idea Deduplication CLI.

LLMs should NEVER read seen_entries_registry.csv directly.
All collision checking runs deterministically here in zero AI tokens.

Usage:
  py ops/contest_intel.py init
  py ops/contest_intel.py add --source higgsfield --contest "Prompt Contest" --title "..." ...
  py ops/contest_intel.py import-json <path_to_json>
  py ops/contest_intel.py rebuild-index
  py ops/contest_intel.py check "<idea text>" [--top 5]
  py ops/contest_intel.py check-batch --ideas "idea 1" "idea 2" ...
  py ops/contest_intel.py check-batch --file <json_or_txt>
  py ops/contest_intel.py stats
"""
from __future__ import annotations

import argparse
import csv
import datetime
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HQ_ROOT = Path(__file__).resolve().parent.parent
INTEL_DIR = HQ_ROOT / "01_Knowledge" / "contest_intel"
REGISTRY_CSV = INTEL_DIR / "seen_entries_registry.csv"
TROPES_INDEX = INTEL_DIR / "saturated_tropes_index.md"
PLAYBOOK_MD = INTEL_DIR / "contest_winning_playbook.md"
TEARDOWNS_DIR = INTEL_DIR / "winners_teardowns"

CSV_FIELDS = [
    "id",
    "source",
    "contest",
    "contest_type",
    "date",
    "placement",
    "title",
    "creator",
    "premise",
    "setting",
    "visual_tropes",
    "turn_type",
    "url",
    "notes",
]

VALID_TYPES = {
    "prompt_spectacle",
    "narrative_short",
    "commercial_spec",
    "viral_community",
    "other",
}

WINNER_PLACEMENTS = {"1st", "2nd", "3rd", "winner"}
MAX_INDEX_LINES = 50

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "else", "when", "at",
    "by", "for", "with", "about", "against", "between", "into", "through",
    "during", "before", "after", "above", "below", "to", "from", "up", "down",
    "in", "out", "on", "off", "over", "under", "again", "further", "once",
    "here", "there", "where", "why", "how", "all", "any", "both", "each",
    "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only",
    "own", "same", "so", "than", "too", "very", "can", "will", "just", "should",
    "now", "is", "are", "was", "were", "be", "been", "being", "have", "has",
    "had", "do", "does", "did", "who", "whom", "this", "that", "these", "those",
    "it", "its", "his", "her", "their", "our", "your", "he", "she", "they",
    "we", "you", "one", "two", "three", "film", "short", "story", "video",
    "scene", "shot", "piece", "idea", "ai", "entry", "contest",
}

SYNONYMS = {
    "wyvern": "dragon",
    "drake": "dragon",
    "paladin": "knight",
    "warrior": "knight",
    "swordfighter": "knight",
    "soldier": "knight",
    "android": "robot",
    "cyborg": "robot",
    "automaton": "robot",
    "humanoid": "robot",
    "mech": "robot",
    "spaceman": "astronaut",
    "cosmonaut": "astronaut",
    "underwater": "ocean",
    "deepsea": "ocean",
    "sea": "ocean",
    "diver": "ocean",
    "submersible": "ocean",
    "submarine": "ocean",
    "beacon": "lighthouse",
    "supercar": "car",
    "vehicle": "car",
    "sedan": "car",
    "coupe": "car",
    "phantom": "ghost",
    "spirit": "ghost",
    "apparition": "ghost",
    "dystopia": "cyberpunk",
    "dystopian": "cyberpunk",
    "futuristic": "scifi",
    "sci-fi": "scifi",
    "samurai": "ronin",
    "flame": "fire",
    "blaze": "fire",
    "inferno": "fire",
    "fiery": "fire",
    "burning": "fire",
    "neon-lit": "neon",
    "glowing": "neon",
    "deceit": "lie",
    "dishonest": "lie",
    "dishonesty": "lie",
    "lying": "lie",
    "lies": "lie",
    "deform": "deform",
    "deforms": "deform",
    "deformed": "deform",
    "deforming": "deform",
    "deformation": "deform",
    "distort": "deform",
    "warp": "deform",
    "warped": "deform",
    "visibly": "visible",
    "creature": "monster",
    "leviathan": "monster",
}


def light_stem(word: str) -> str:
    if len(word) <= 4:
        return word
    for suffix in ("ingly", "edly", "ness", "ment", "tion", "sion", "ing", "ies", "ied", "ers", "est", "ful", "ous", "ive", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            base = word[: -len(suffix)]
            if suffix in ("ies", "ied"):
                return base + "y"
            return base
    return word


def tokenize(text: str) -> list[str]:
    if not text:
        return []
    raw = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)?", text.lower())
    out: list[str] = []
    for tok in raw:
        if tok in SYNONYMS:
            tok = SYNONYMS[tok]
        if tok in STOPWORDS or len(tok) <= 2:
            continue
        stemmed = light_stem(tok)
        stemmed = SYNONYMS.get(stemmed, stemmed)
        if stemmed in STOPWORDS or len(stemmed) <= 2:
            continue
        out.append(stemmed)
    return out


def bigrams(tokens: list[str]) -> set[str]:
    return {f"{tokens[i]}_{tokens[i+1]}" for i in range(len(tokens) - 1)}


def ensure_dirs() -> None:
    INTEL_DIR.mkdir(parents=True, exist_ok=True)
    TEARDOWNS_DIR.mkdir(parents=True, exist_ok=True)


def load_rows() -> list[dict[str, str]]:
    if not REGISTRY_CSV.exists():
        return []
    with REGISTRY_CSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        rows = []
        for r in reader:
            row = {k: (r.get(k) or "").strip() for k in CSV_FIELDS}
            rows.append(row)
        return rows


def save_rows(rows: list[dict[str, str]]) -> None:
    ensure_dirs()
    with REGISTRY_CSV.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: (r.get(k) or "").strip() for k in CSV_FIELDS})


def norm_key(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def next_id(rows: list[dict[str, str]]) -> str:
    max_num = 0
    for r in rows:
        m = re.match(r"CI-(\d+)$", r.get("id", ""))
        if m:
            max_num = max(max_num, int(m.group(1)))
    return f"CI-{max_num + 1:04d}"


ITEM_URL_HINTS = ("at=", "/submission", "/entry", "/film/", "/video/", "/project/", "/projects/", "/watch", "?id=", "&id=", "/p/", "/clip/")


def is_item_specific_url(url: str) -> bool:
    u = (url or "").strip().lower()
    if not u:
        return False
    return any(h in u for h in ITEM_URL_HINTS)


def entry_dedup_key(entry: dict[str, str]) -> str:
    url = norm_key(entry.get("url", ""))
    if is_item_specific_url(url):
        return f"url:{url}"
    contest = norm_key(entry.get("contest", ""))
    creator = norm_key(entry.get("creator", ""))
    title = norm_key(entry.get("title", ""))
    premise_sig = norm_key(entry.get("premise", ""))[:80]
    notes = entry.get("notes", "")
    rank_m = re.search(r"rank\s*#?(\d+)", notes, re.I)
    rank_sig = f"r{rank_m.group(1)}" if rank_m else ""
    return f"sig:{contest}|{creator}|{title}|{premise_sig}|{rank_sig}"


def build_dedup_keys(rows: list[dict[str, str]]) -> set[str]:
    return {entry_dedup_key(r) for r in rows}


def normalize_entry(raw: dict) -> dict[str, str]:
    ctype = norm_key(str(raw.get("contest_type") or "other")) or "other"
    if ctype not in VALID_TYPES:
        ctype = "other"
    placement = norm_key(str(raw.get("placement") or "entry")) or "entry"
    tropes_val = raw.get("visual_tropes") or ""
    if isinstance(tropes_val, list):
        tropes_str = ";".join(str(x).strip().lower() for x in tropes_val if str(x).strip())
    else:
        tropes_str = ";".join(
            t.strip().lower() for t in re.split(r"[;,]", str(tropes_val)) if t.strip()
        )
    notes_str = re.sub(r"\s+", " ", str(raw.get("notes") or "")).strip()
    media_url = str(raw.get("media_url") or "").strip()
    if media_url and media_url not in notes_str:
        notes_str = f"{notes_str}; media: {media_url}".strip("; ")
    return {
        "id": str(raw.get("id") or "").strip(),
        "source": str(raw.get("source") or "").strip(),
        "contest": str(raw.get("contest") or "").strip(),
        "contest_type": ctype,
        "date": str(raw.get("date") or "").strip(),
        "placement": placement,
        "title": str(raw.get("title") or "").strip(),
        "creator": str(raw.get("creator") or "").strip(),
        "premise": re.sub(r"\s+", " ", str(raw.get("premise") or "")).strip(),
        "setting": str(raw.get("setting") or "").strip(),
        "visual_tropes": tropes_str,
        "turn_type": str(raw.get("turn_type") or "").strip(),
        "url": str(raw.get("url") or "").strip(),
        "notes": notes_str,
    }


def rebuild_index(rows: list[dict[str, str]] | None = None) -> int:
    if rows is None:
        rows = load_rows()
    ensure_dirs()
    today = datetime.date.today().isoformat()
    total = len(rows)
    winners = sum(1 for r in rows if r.get("placement", "").lower() in WINNER_PLACEMENTS)
    contests = Counter(r["contest"] for r in rows if r.get("contest"))
    tropes = Counter()
    settings = Counter()
    for r in rows:
        for t in re.split(r"[;,]", r.get("visual_tropes", "")):
            t = t.strip().lower()
            if t:
                tropes[t] += 1
        s = r.get("setting", "").strip().lower()
        if s:
            settings[s] += 1

    lines: list[str] = [
        "# Saturated Tropes & Seen Entries Index",
        "",
        f"> **Stats:** `{total}` entries | `{winners}` winners (1st-3rd/winner) | `{len(contests)}` contests | Updated `{today}`",
        "> **O(1) Rule:** NEVER read `seen_entries_registry.csv`. Run `py ops/contest_intel.py check-batch --ideas \"...\"`",
        "",
        "## Top Saturated Visual Tropes",
    ]
    if tropes:
        items = [f"`{k}` ({v})" for k, v in tropes.most_common(20)]
        for i in range(0, len(items), 10):
            lines.append("- " + ", ".join(items[i : i + 10]))
    else:
        lines.append("- *(none logged yet)*")

    lines.extend(["", "## Top Saturated Settings"])
    if settings:
        items = [f"`{k}` ({v})" for k, v in settings.most_common(12)]
        for i in range(0, len(items), 6):
            lines.append("- " + ", ".join(items[i : i + 6]))
    else:
        lines.append("- *(none logged yet)*")

    lines.extend(["", "## Tracked Contests"])
    if contests:
        items = [f"{k} (`{v}`)" for k, v in contests.most_common(15)]
        for i in range(0, len(items), 5):
            lines.append("- " + " | ".join(items[i : i + 5]))
    else:
        lines.append("- *(none logged yet)*")

    lines.extend(["", "## Notable Winning / Overdone Premises (Max 15)"])
    winner_rows = [
        r for r in rows if r.get("placement", "").lower() in {"1st", "2nd", "3rd"}
    ]
    order_map = {"1st": 0, "2nd": 1, "3rd": 2}
    winner_rows.sort(key=lambda r: (order_map.get(r.get("placement", "").lower(), 9), r.get("contest", "")))

    remaining = MAX_INDEX_LINES - len(lines)
    pick_limit = min(15, max(0, remaining))
    shown = 0
    for r in winner_rows[:pick_limit]:
        p = r.get("placement", "")
        c = r.get("contest", "")[:26]
        t = r.get("title", "")[:32]
        pr = (r.get("premise") or r.get("visual_tropes") or "")[:90]
        lines.append(f"- [{p}] {c} — **{t}**: {pr}")
        shown += 1

    if shown == 0:
        if rows:
            for r in rows[: min(pick_limit, 10)]:
                t = r.get("title", "")[:36]
                pr = (r.get("premise") or r.get("visual_tropes") or "")[:90]
                lines.append(f"- [{r.get('placement','entry')}] **{t}**: {pr}")
        else:
            lines.append("- *(none logged yet — run `import-json` or `add` after scanning contests)*")

    if len(lines) > MAX_INDEX_LINES:
        lines = lines[:MAX_INDEX_LINES]

    TROPES_INDEX.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


def build_index_structs(rows: list[dict[str, str]]):
    doc_tf: list[dict[str, float]] = []
    doc_tokens: list[set[str]] = []
    doc_strong: list[set[str]] = []
    doc_bg: list[set[str]] = []
    df: Counter[str] = Counter()

    for r in rows:
        tf: dict[str, float] = defaultdict(float)
        tropes_toks = tokenize(r.get("visual_tropes", "").replace(";", " "))
        setting_toks = tokenize(r.get("setting", ""))
        premise_toks = tokenize(r.get("premise", ""))
        title_toks = tokenize(r.get("title", ""))
        turn_toks = tokenize(r.get("turn_type", ""))

        for t in tropes_toks:
            tf[t] += 1.8
        for t in setting_toks:
            tf[t] += 1.8
        for t in premise_toks:
            tf[t] += 1.5
        for t in title_toks:
            tf[t] += 1.2
        for t in turn_toks:
            tf[t] += 0.8

        tset = set(tf.keys())
        strong = set(tropes_toks) | set(setting_toks) | set(title_toks)
        bg = bigrams(premise_toks) | bigrams(title_toks) | bigrams(tropes_toks)

        for t in tset:
            df[t] += 1

        doc_tf.append(tf)
        doc_tokens.append(tset)
        doc_strong.append(strong)
        doc_bg.append(bg)

    n = max(1, len(rows))
    idf = {t: math.log((n + 1.0) / (c + 1.0)) + 1.0 for t, c in df.items()}
    return doc_tf, doc_tokens, doc_strong, doc_bg, idf


def score_idea(
    idea_text: str,
    rows: list[dict[str, str]],
    idx_data,
    top: int = 5,
) -> tuple[str, list[dict]]:
    if not rows:
        return "CLEAR", []
    doc_tf, doc_tokens, doc_strong, doc_bg, idf = idx_data
    q_toks = tokenize(idea_text)
    if not q_toks:
        return "CLEAR", []
    q_counts = Counter(q_toks)
    q_set = set(q_toks)
    q_bg = bigrams(q_toks)
    default_idf = math.log(len(rows) + 1.0) + 1.0

    q_vec = {t: c * idf.get(t, default_idf) for t, c in q_counts.items()}
    q_norm = math.sqrt(sum(v * v for v in q_vec.values())) or 1.0

    # High-IDF threshold (tokens not ultra-ubiquitous)
    min_high_idf = 1.25 if len(rows) >= 5 else 1.0

    hits: list[dict] = []
    for i, r in enumerate(rows):
        overlap = q_set & doc_tokens[i]
        if not overlap:
            continue
        strong_overlap = q_set & doc_strong[i]
        high_idf_overlap = [t for t in overlap if idf.get(t, default_idf) >= min_high_idf]

        d_tf = doc_tf[i]
        dot = sum(q_vec[t] * (d_tf[t] * idf.get(t, default_idf)) for t in overlap)
        d_norm = math.sqrt(sum((w * idf.get(t, default_idf)) ** 2 for t, w in d_tf.items())) or 1.0
        cos = dot / (q_norm * d_norm)

        union_len = len(q_set | doc_tokens[i]) or 1
        jacc = len(overlap) / union_len
        bg_hits = len(q_bg & doc_bg[i])
        bg_boost = min(0.18, 0.09 * bg_hits)

        combined = 0.72 * cos + 0.28 * jacc + bg_boost

        status = "CLEAR"
        if combined >= 0.42 or (len(high_idf_overlap) >= 3 and len(strong_overlap) >= 2):
            status = "COLLISION"
        elif combined >= 0.24 or len(strong_overlap) >= 2:
            status = "NEAR-DUP"

        if status != "CLEAR":
            hits.append(
                {
                    "status": status,
                    "score": round(combined, 3),
                    "id": r.get("id", ""),
                    "placement": r.get("placement", "entry"),
                    "contest": r.get("contest", ""),
                    "title": r.get("title", ""),
                    "premise": r.get("premise", "") or r.get("visual_tropes", ""),
                    "matched": sorted(overlap)[:5],
                }
            )

    hits.sort(key=lambda h: (0 if h["status"] == "COLLISION" else 1, -h["score"]))
    hits = hits[:top]
    overall = "CLEAR"
    if any(h["status"] == "COLLISION" for h in hits):
        overall = "COLLISION"
    elif hits:
        overall = "NEAR-DUP"
    return overall, hits


def fmt_hit(h: dict) -> str:
    title = (h["title"] or "untitled")[:28]
    contest = (h["contest"] or "")[:20]
    tags = ",".join(h["matched"][:4])
    line = f"  [{h['status']} {h['score']:.2f}] {h['id']} ({h['placement']}) {title} | {contest} | hit:{tags}"
    return line[:120]


def cmd_init(_args: argparse.Namespace) -> int:
    ensure_dirs()
    if not REGISTRY_CSV.exists():
        save_rows([])
    line_count = rebuild_index()
    print(f"OK init | csv={REGISTRY_CSV.name} | index={TROPES_INDEX.name} ({line_count} lines)")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    rows = load_rows()
    keys = build_dedup_keys(rows)
    entry = normalize_entry(vars(args))
    key = entry_dedup_key(entry)
    if key in keys:
        print(f"SKIP duplicate | {entry['contest']} — {entry['title'] or entry['creator']}")
        return 0
    entry["id"] = next_id(rows)
    rows.append(entry)
    save_rows(rows)
    line_count = rebuild_index(rows)
    print(f"ADDED {entry['id']} | total={len(rows)} | index_lines={line_count}")
    return 0


def cmd_import_json(args: argparse.Namespace) -> int:
    src = Path(args.path)
    if not src.exists():
        print(f"ERROR file not found: {src}", file=sys.stderr)
        return 1
    data = json.loads(src.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "entries" in data:
        data = data["entries"]
    if not isinstance(data, list):
        print("ERROR JSON must be a list of entry objects", file=sys.stderr)
        return 1

    rows = load_rows()
    keys = build_dedup_keys(rows)
    added = 0
    skipped = 0
    for raw in data:
        if not isinstance(raw, dict):
            skipped += 1
            continue
        entry = normalize_entry(raw)
        if not entry["title"] and not entry["premise"] and not entry["url"]:
            skipped += 1
            continue
        key = entry_dedup_key(entry)
        if key in keys:
            skipped += 1
            continue
        entry["id"] = next_id(rows)
        rows.append(entry)
        keys.add(key)
        added += 1

    save_rows(rows)
    line_count = rebuild_index(rows)
    print(f"IMPORT OK | added={added} skipped={skipped} total={len(rows)} index_lines={line_count}")
    return 0


def cmd_rebuild_index(_args: argparse.Namespace) -> int:
    rows = load_rows()
    line_count = rebuild_index(rows)
    print(f"INDEX OK | entries={len(rows)} lines={line_count} (cap={MAX_INDEX_LINES})")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    rows = load_rows()
    idx_data = build_index_structs(rows)
    overall, hits = score_idea(args.idea, rows, idx_data, top=args.top)
    if not hits:
        print(f"CLEAR (0 hits / {len(rows)} entries)")
        return 0
    print(f"{overall} ({len(hits)} hits / {len(rows)} entries)")
    for h in hits:
        print(fmt_hit(h))
    return 0


def cmd_check_batch(args: argparse.Namespace) -> int:
    ideas: list[str] = []
    if args.ideas:
        ideas.extend(args.ideas)
    if args.file:
        p = Path(args.file)
        if not p.exists():
            print(f"ERROR file not found: {p}", file=sys.stderr)
            return 1
        text = p.read_text(encoding="utf-8")
        if p.suffix.lower() == ".json":
            parsed = json.loads(text)
            if isinstance(parsed, list):
                ideas.extend(str(x) for x in parsed if str(x).strip())
        else:
            ideas.extend(line.strip() for line in text.splitlines() if line.strip())

    if not ideas:
        print("ERROR provide --ideas or --file", file=sys.stderr)
        return 1

    rows = load_rows()
    idx_data = build_index_structs(rows)
    for idx, idea in enumerate(ideas, start=1):
        snippet = re.sub(r"\s+", " ", idea).strip()[:48]
        overall, hits = score_idea(idea, rows, idx_data, top=args.top)
        if not hits:
            print(f"#{idx} CLEAR ({len(rows)} entries) | {snippet}")
        else:
            print(f"#{idx} {overall} | {snippet}")
            for h in hits:
                print(fmt_hit(h))
    return 0


def cmd_stats(_args: argparse.Namespace) -> int:
    rows = load_rows()
    contests = Counter(r["contest"] for r in rows if r.get("contest"))
    types = Counter(r["contest_type"] for r in rows if r.get("contest_type"))
    placements = Counter(r["placement"] for r in rows if r.get("placement"))
    idx_lines = len(TROPES_INDEX.read_text(encoding="utf-8").splitlines()) if TROPES_INDEX.exists() else 0
    pb_lines = len(PLAYBOOK_MD.read_text(encoding="utf-8").splitlines()) if PLAYBOOK_MD.exists() else 0
    print(f"Entries: {len(rows)} | Contests: {len(contests)}")
    print(f"Placements: {dict(placements)}")
    print(f"Types: {dict(types)}")
    print(f"Index lines: {idx_lines}/{MAX_INDEX_LINES} | Playbook lines: {pb_lines}/75")
    if contests:
        top_c = ", ".join(f"{k}:{v}" for k, v in contests.most_common(6))
        print(f"Top contests: {top_c}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="O(1)-token Contest Intelligence & Idea Dedup CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="Initialize CSV and tropes index")

    pa = sub.add_parser("add", help="Add one entry idempotently")
    for field in CSV_FIELDS:
        if field == "id":
            continue
        pa.add_argument(f"--{field.replace('_', '-')}", dest=field, default="")

    pi = sub.add_parser("import-json", help="Bulk import entries from JSON")
    pi.add_argument("path", help="Path to JSON file")

    sub.add_parser("rebuild-index", help="Rebuild saturated_tropes_index.md (<=50 lines)")

    pc = sub.add_parser("check", help="Check one idea for collisions")
    pc.add_argument("idea", help="Idea summary text")
    pc.add_argument("--top", type=int, default=5)

    pb = sub.add_parser("check-batch", help="Check multiple ideas compactly")
    pb.add_argument("--ideas", nargs="*", help="Idea strings")
    pb.add_argument("--file", help="Path to .json list or .txt (1 idea per line)")
    pb.add_argument("--top", type=int, default=2)

    sub.add_parser("stats", help="Compact registry statistics")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    dispatch = {
        "init": cmd_init,
        "add": cmd_add,
        "import-json": cmd_import_json,
        "rebuild-index": cmd_rebuild_index,
        "check": cmd_check,
        "check-batch": cmd_check_batch,
        "stats": cmd_stats,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
