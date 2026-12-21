#!/usr/bin/env python3
"""Zero-token spaced-repetition & daily drill engine for HQ.

Tracks two mastery tracks inside 01_Knowledge/training/:
  1. Cinematography (Chiron L1->L5 + Guide 12 AI Cinema): 162 concepts + 315 guide entries
  2. Memory System: Major System Phonetics (0-9), PAO (00-99),
     5 Memory Palaces (50 stations), and 52-Card Deck

Standard library only. UTF-8 safe.
"""
from __future__ import annotations

import argparse
import datetime
import json
import random
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HQ_ROOT = Path(__file__).resolve().parent.parent
TRAINING_DIR = HQ_ROOT / "01_Knowledge" / "training"
CURRICULUM_PATH = TRAINING_DIR / "cinematography_curriculum.json"
GUIDES_PATH = TRAINING_DIR / "cinematography_guides.json"
MEMORY_PATH = TRAINING_DIR / "memory_pao_system.json"
STATE_PATH = TRAINING_DIR / "training_state.json"

SRS_INTERVALS = {1: 1, 2: 3, 3: 7, 4: 14, 5: 30, 6: 60}
MEMORY_PHASES = [
    "phase0_phonetics",
    "phase1_pao",
    "phase2_palaces",
    "phase3_cards",
    "maintenance",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(state: dict[str, Any], today_str: str) -> None:
    state["updated_at"] = today_str
    STATE_PATH.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def parse_date(date_str: str | None) -> datetime.date:
    if not date_str:
        return datetime.date.today()
    return datetime.date.fromisoformat(date_str)


def normalize_tokens(text: str) -> set[str]:
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    stop = {
        "and", "or", "the", "of", "in", "to", "a", "vs", "when", "for",
        "as", "your", "with", "into", "from", "on", "by", "break", "it",
    }
    return {t for t in cleaned.split() if t and t not in stop}


def match_guides(concept_name: str, guides: list[dict[str, Any]], limit: int = 2) -> list[dict[str, Any]]:
    """Find best matching Guide entries for a Knowledge Bank concept."""
    c_lower = concept_name.lower()
    c_base = re.sub(r"\s*\([^)]*\)", "", c_lower).split("—")[0].strip()
    c_tokens = normalize_tokens(concept_name)

    scored: list[tuple[int, dict[str, Any]]] = []
    for g in guides:
        t_lower = g["term"].lower()
        t_base = re.sub(r"\s*\([^)]*\)", "", t_lower).strip()
        if not g.get("viewer_effect") and not g.get("use_when"):
            continue
        score = 0
        if c_base == t_base or c_base == t_lower:
            score += 100
        elif c_base in t_lower or t_base in c_lower:
            score += 60
        else:
            t_tokens = normalize_tokens(g["term"])
            overlap = c_tokens & t_tokens
            if overlap:
                score += len(overlap) * 15
                if len(overlap) == len(c_tokens) and c_tokens:
                    score += 20
        if score >= 15:
            scored.append((score, g))

    scored.sort(key=lambda x: (-x[0], x[1].get("level", 9)))
    return [g for _, g in scored[:limit]]


def is_due(item_state: dict[str, Any], today_str: str) -> bool:
    next_due = item_state.get("next_due", "")
    return bool(next_due and next_due <= today_str)


def get_cinema_summary(curriculum: list[dict[str, Any]], state: dict[str, Any], today_str: str) -> dict[str, Any]:
    c_state = state["cinematography"]
    cur_lvl = int(c_state.get("current_level", 1))
    items = c_state.get("items", {})
    lvl_concepts = [c for c in curriculum if c["level"] == cur_lvl]
    seen = [c for c in lvl_concepts if str(c["id"]) in items]
    strong = [c for c in lvl_concepts if items.get(str(c["id"]), {}).get("stage", 0) >= 4]
    due = [
        c for c in curriculum
        if str(c["id"]) in items and is_due(items[str(c["id"])], today_str)
    ]
    retrain = [
        c for c in due if items[str(c["id"])].get("needs_retrain")
    ]
    unseen = [c for c in lvl_concepts if str(c["id"]) not in items]
    pct_strong = round((len(strong) / len(lvl_concepts)) * 100, 1) if lvl_concepts else 0.0
    gate_target = int(c_state.get("gate_threshold_pct", 85))
    return {
        "current_level": cur_lvl,
        "level_total": len(lvl_concepts),
        "level_seen": len(seen),
        "level_strong": len(strong),
        "level_strong_pct": pct_strong,
        "gate_ready": pct_strong >= gate_target,
        "due_items": due,
        "retrain_items": retrain,
        "unseen_items": unseen,
        "total_seen_all_levels": len(items),
        "total_all_levels": len(curriculum),
    }


def get_memory_summary(mem_data: dict[str, Any], state: dict[str, Any], today_str: str) -> dict[str, Any]:
    m_state = state["memory"]
    phase = m_state.get("phase", "phase0_phonetics")
    ph_items = m_state.get("phonetics_items", {})
    pao_items = m_state.get("pao_items", {})
    palaces_mastered = m_state.get("palaces_mastered", [])
    cards_stage = int(m_state.get("cards_stage", 0))

    ph_digits = mem_data["phonetics"]["digits"]
    ph_seen = [d for d in ph_digits if d["digit"] in ph_items]
    ph_mastered = [d for d in ph_digits if ph_items.get(d["digit"], {}).get("stage", 0) >= 2]
    ph_due = [d for d in ph_digits if d["digit"] in ph_items and is_due(ph_items[d["digit"]], today_str)]
    ph_unseen = [d for d in ph_digits if d["digit"] not in ph_items]

    pao_list = mem_data["pao"]
    pao_seen = [p for p in pao_list if p["num"] in pao_items]
    pao_strong = [p for p in pao_list if pao_items.get(p["num"], {}).get("stage", 0) >= 4]
    pao_due = [p for p in pao_list if p["num"] in pao_items and is_due(pao_items[p["num"]], today_str)]
    pao_retrain = [p for p in pao_due if pao_items[p["num"]].get("needs_retrain")]
    pao_unseen = [p for p in pao_list if p["num"] not in pao_items]

    return {
        "phase": phase,
        "phonetics_seen": len(ph_seen),
        "phonetics_mastered": len(ph_mastered),
        "phonetics_due": ph_due,
        "phonetics_unseen": ph_unseen,
        "pao_seen": len(pao_seen),
        "pao_strong": len(pao_strong),
        "pao_due": pao_due,
        "pao_retrain": pao_retrain,
        "pao_unseen": pao_unseen,
        "palaces_mastered": palaces_mastered,
        "palaces_total": len(mem_data["palaces"]),
        "cards_stage": cards_stage,
    }


def apply_today_prompt(new_concepts: list[dict[str, Any]], due_concepts: list[dict[str, Any]]) -> str:
    target = new_concepts[0] if new_concepts else (due_concepts[0] if due_concepts else None)
    if not target:
        return "Review your strongest recent shot and score it 1-10 on Composition, Lens, Light, and Sound."
    return (
        f"In today's Sakuga / Ashbury work or a 1-frame study, intentionally apply "
        f"**#{target['id']} {target['concept']}** ({target['category']}) and write a 1-line note on why it works."
    )


def pick_six_digit_challenge(
    mem_data: dict[str, Any],
    state: dict[str, Any],
    use_all: bool = False,
    seed: int | None = None,
) -> dict[str, Any]:
    rng = random.Random(seed)
    pao_map = {p["num"]: p for p in mem_data["pao"]}
    learned_nums = sorted(state["memory"].get("pao_items", {}).keys())
    pool = sorted(pao_map.keys()) if (use_all or len(learned_nums) < 3) else learned_nums
    chosen = [rng.choice(pool) for _ in range(3)]
    p1, p2, p3 = pao_map[chosen[0]], pao_map[chosen[1]], pao_map[chosen[2]]
    return {
        "digits": "".join(chosen),
        "pairs": chosen,
        "pool_size": len(pool),
        "from_learned_only": not use_all and len(learned_nums) >= 3,
        "person": p1["person"],
        "action": p2["action"],
        "object": p3["object"],
        "scene": f"{p1['person']} — {p2['action']} — with {p3['object']}",
    }


def pick_cards_challenge(mem_data: dict[str, Any], seed: int | None = None) -> dict[str, Any]:
    rng = random.Random(seed)
    pao_map = {p["num"]: p for p in mem_data["pao"]}
    cards = rng.sample(mem_data["deck_of_cards"]["cards"], 3)
    p1 = pao_map[cards[0]["num"]]
    p2 = pao_map[cards[1]["num"]]
    p3 = pao_map[cards[2]["num"]]
    return {
        "cards": [c["card"] for c in cards],
        "numbers": [c["num"] for c in cards],
        "person": p1["person"],
        "action": p2["action"],
        "object": p3["object"],
        "scene": f"{p1['person']} — {p2['action']} — with {p3['object']}",
    }


def cmd_status(args: argparse.Namespace) -> int:
    today_str = parse_date(args.date).isoformat()
    curriculum = load_json(CURRICULUM_PATH)
    mem_data = load_json(MEMORY_PATH)
    state = load_json(STATE_PATH)

    cs = get_cinema_summary(curriculum, state, today_str)
    ms = get_memory_summary(mem_data, state, today_str)

    payload = {
        "date": today_str,
        "cinematography": {
            "current_level": cs["current_level"],
            "level_seen": cs["level_seen"],
            "level_total": cs["level_total"],
            "level_strong": cs["level_strong"],
            "level_strong_pct": cs["level_strong_pct"],
            "gate_ready": cs["gate_ready"],
            "due_today": len(cs["due_items"]),
            "needs_retrain": len(cs["retrain_items"]),
            "total_seen_all_levels": cs["total_seen_all_levels"],
            "total_all_levels": cs["total_all_levels"],
        },
        "memory": {
            "phase": ms["phase"],
            "phonetics_seen": ms["phonetics_seen"],
            "phonetics_mastered": ms["phonetics_mastered"],
            "phonetics_due": len(ms["phonetics_due"]),
            "pao_seen": ms["pao_seen"],
            "pao_strong": ms["pao_strong"],
            "pao_due": len(ms["pao_due"]),
            "pao_needs_retrain": len(ms["pao_retrain"]),
            "palaces_mastered": len(ms["palaces_mastered"]),
            "palaces_total": ms["palaces_total"],
            "cards_stage": ms["cards_stage"],
        },
    }

    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    c = payload["cinematography"]
    m = payload["memory"]
    print(f"HQ Training Status ({today_str})")
    print(
        f"- Cinematography: Level {c['current_level']} "
        f"({c['level_seen']}/{c['level_total']} seen, {c['level_strong']} strong [{c['level_strong_pct']}%], "
        f"{c['due_today']} due, {c['needs_retrain']} retrain) | All: {c['total_seen_all_levels']}/{c['total_all_levels']}"
    )
    print(
        f"- Memory ({m['phase']}): Phonetics {m['phonetics_mastered']}/10 mastered ({m['phonetics_due']} due) | "
        f"PAO {m['pao_seen']}/100 seen, {m['pao_strong']}/100 strong ({m['pao_due']} due) | "
        f"Palaces {m['palaces_mastered']}/{m['palaces_total']} | Cards Stage {m['cards_stage']}/4"
    )
    return 0


def cmd_brief(args: argparse.Namespace) -> int:
    today_str = parse_date(args.date).isoformat()
    curriculum = load_json(CURRICULUM_PATH)
    guides = load_json(GUIDES_PATH)
    mem_data = load_json(MEMORY_PATH)
    state = load_json(STATE_PATH)

    cs = get_cinema_summary(curriculum, state, today_str)
    ms = get_memory_summary(mem_data, state, today_str)
    c_cfg = state["cinematography"]
    m_cfg = state["memory"]

    lines = [f"## Daily Mastery Drills ({today_str})", ""]

    # --- Track 1: Cinematography ---
    lines.append(
        f"### 1. Cinematography (Level {cs['current_level']} · "
        f"{cs['level_seen']}/{cs['level_total']} seen · {cs['level_strong_pct']}% strong)"
    )
    if cs["due_items"]:
        due_labels = []
        for item in cs["due_items"][:8]:
            flag = " [RETRAIN]" if item in cs["retrain_items"] else ""
            due_labels.append(f"`#{item['id']}` {item['concept']} ({item['category']}){flag}")
        lines.append(f"- **Reviews Due ({len(cs['due_items'])}):** " + "; ".join(due_labels))
    else:
        lines.append("- **Reviews Due:** 0")

    max_due_c = int(c_cfg.get("max_due_before_pause_new", 6))
    new_count_c = 0 if len(cs["due_items"]) > max_due_c else int(c_cfg.get("daily_new_target", 3))
    new_cinema = cs["unseen_items"][:new_count_c]
    if new_cinema:
        lines.append(f"- **New Today ({len(new_cinema)}):**")
        for c in new_cinema:
            matches = match_guides(c["concept"], guides, limit=1)
            lines.append(f"  - **`#{c['id']}` {c['concept']}** *({c['category']})*")
            if matches:
                g = matches[0]
                if g.get("viewer_effect"):
                    lines.append(f"    - *Viewer effect:* {g['viewer_effect']}")
                if g.get("avoid_or_break") and g["avoid_or_break"] != "—":
                    lines.append(f"    - *Avoid / break:* {g['avoid_or_break']}")
                if g.get("prompt_language") and g["prompt_language"] != "—":
                    lines.append(f"    - *Prompt cue:* `{g['prompt_language']}`")
    elif len(cs["due_items"]) > max_due_c:
        lines.append(f"- **New Today:** 0 (paused automatically because {len(cs['due_items'])} reviews are due > {max_due_c})")
    else:
        lines.append("- **New Today:** All concepts in current level seen — focus on Gate readiness.")

    if cs["gate_ready"]:
        lines.append(f"- **GATE READY:** Level {cs['current_level']} is at {cs['level_strong_pct']}% strong! Ask for your 5-scenario Level Gate Quiz.")
    lines.append(f"- **Apply Today:** {apply_today_prompt(new_cinema, cs['due_items'])}")
    lines.append("")

    # --- Track 2: Memory System ---
    phase = ms["phase"]
    lines.append(f"### 2. Memory System (`{phase}`)")
    if phase == "phase0_phonetics":
        if ms["phonetics_due"]:
            due_d = ", ".join(f"`{d['digit']}`" for d in ms["phonetics_due"])
            lines.append(f"- **Phonetic Digits Due ({len(ms['phonetics_due'])}):** {due_d} *(recall sounds + letters + hook)*")
        new_d = ms["phonetics_unseen"][:5]
        if new_d:
            lines.append(f"- **New Phonetic Digits Today ({len(new_d)}):**")
            for d in new_d:
                lines.append(f"  - **`{d['digit']}` -> {d['sounds']}** (`{d['letters']}`) — e.g. *{d['examples']}* | Hook: *{d['hook']}*")
            lines.append("- **Core Rules:** Ignore vowels & `W, H, Y`; sound beats spelling (`Phone = F,N = 82`); `X = K+S = 70`; `ng = 2`.")
        else:
            lines.append("- **All 10 digits (0–9) seen!** Pass quick recall to unlock `phase1_pao` (3 PAO numbers/day).")
    elif phase == "phase1_pao":
        if ms["pao_due"]:
            due_nums = ", ".join(
                f"`{p['num']}`{'[R]' if p in ms['pao_retrain'] else ''}" for p in ms["pao_due"][:9]
            )
            lines.append(f"- **PAO Reviews Due ({len(ms['pao_due'])}):** {due_nums}")
        else:
            lines.append("- **PAO Reviews Due:** 0")
        max_due_m = int(m_cfg.get("max_due_before_pause_new", 6))
        new_count_m = 0 if len(ms["pao_due"]) > max_due_m else int(m_cfg.get("daily_new_pao", 3))
        new_pao = ms["pao_unseen"][:new_count_m]
        if new_pao:
            lines.append(f"- **New PAO Today ({len(new_pao)}):**")
            for p in new_pao:
                lines.append(f"  - **`{p['num']}` ({p['sounds']})** — **P:** {p['person']} | **A:** {p['action']} | **O:** {p['object']}")
        elif len(ms["pao_due"]) > max_due_m:
            lines.append(f"- **New PAO Today:** 0 (paused because {len(ms['pao_due'])} PAO reviews are due)")
        if ms["pao_seen"] >= 10:
            ch = pick_six_digit_challenge(mem_data, state, use_all=False)
            lines.append(f"- **Daily 6-Digit Scene Drill (from learned pool of {ch['pool_size']}):** Build the mental movie for **`{ch['digits']}`** (`{ch['pairs'][0]}-{ch['pairs'][1]}-{ch['pairs'][2]}`)")
    elif phase == "phase2_palaces":
        if ms["pao_due"]:
            lines.append("- **PAO Spot Reviews Due:** " + ", ".join(f"`{p['num']}`" for p in ms["pao_due"][:6]))
        unmastered = [p for p in mem_data["palaces"] if p["name"] not in ms["palaces_mastered"]]
        target_palace = unmastered[0] if unmastered else mem_data["palaces"][1]
        lines.append(f"- **Palace Walk Today:** Walk all 10 stations of **{target_palace['name']}** (*{target_palace['planned_use']}*):")
        for st in target_palace["stations"]:
            lines.append(f"  - Station {st['station_num']}: {st['location']}")
        ch1 = pick_six_digit_challenge(mem_data, state, use_all=True)
        ch2 = pick_six_digit_challenge(mem_data, state, use_all=True)
        lines.append(f"- **12-Digit Palace Drill (`Brengle Terrace Park`):** Station 1 = `{ch1['digits']}` | Station 2 = `{ch2['digits']}` (recall after 15+ min)")
    else:  # phase3_cards or maintenance
        if ms["pao_due"]:
            lines.append("- **PAO Spot Reviews Due:** " + ", ".join(f"`{p['num']}`" for p in ms["pao_due"][:6]))
        ch6 = pick_six_digit_challenge(mem_data, state, use_all=True)
        chc = pick_cards_challenge(mem_data)
        lines.append(f"- **Daily 6-Digit Scene:** **`{ch6['digits']}`**")
        lines.append(f"- **Daily 3-Card Scene:** **`{' '.join(chc['cards'])}`** *(place in Brengle or Madison Station 1)*")
        if phase == "phase3_cards":
            lines.append(f"- **Card Ladder (Current Stage {ms['cards_stage']}/4):** Suits `♠=0, ♦=1, ♥=4, ♣=7` | Faces `J=6, Q=3, K=5` | Route: Madison 1–10 + Lake 1–8")

    print("\n".join(lines))
    return 0


def build_quiz_items(
    curriculum: list[dict[str, Any]],
    mem_data: dict[str, Any],
    state: dict[str, Any],
    today_str: str,
) -> dict[str, Any]:
    cs = get_cinema_summary(curriculum, state, today_str)
    ms = get_memory_summary(mem_data, state, today_str)
    c_items = state["cinematography"]["items"]
    m_state = state["memory"]

    # Cinema quiz set: due items first, else recent seen, else first 3 of level
    cinema_pool = cs["due_items"][:5]
    if not cinema_pool:
        seen_ids = [c for c in curriculum if str(c["id"]) in c_items]
        cinema_pool = seen_ids[-3:] if seen_ids else cs["unseen_items"][:3]

    # Memory quiz set
    phase = ms["phase"]
    mem_questions: list[dict[str, Any]] = []
    if phase == "phase0_phonetics":
        ph_pool = ms["phonetics_due"] or [
            d for d in mem_data["phonetics"]["digits"] if d["digit"] in m_state["phonetics_items"]
        ] or mem_data["phonetics"]["digits"][:5]
        for d in ph_pool[:5]:
            mem_questions.append({"track": "phonetics", "id": d["digit"], "mode": "digit_to_sound", "data": d})
    else:
        pao_map = {p["num"]: p for p in mem_data["pao"]}
        pao_pool = ms["pao_due"][:6]
        if not pao_pool:
            seen_p = [p for p in mem_data["pao"] if p["num"] in m_state["pao_items"]]
            pao_pool = seen_p[-3:] if seen_p else mem_data["pao"][:3]
        for idx, p in enumerate(pao_pool):
            mode = ["num_to_pao", "person_to_num", "object_to_num"][idx % 3]
            mem_questions.append({"track": "pao", "id": p["num"], "mode": mode, "data": p})
        if ms["pao_seen"] >= 10:
            ch = pick_six_digit_challenge(mem_data, state, use_all=(phase != "phase1_pao"), seed=int(today_str.replace("-", "")))
            mem_questions.append({"track": "challenge6", "id": ch["digits"], "mode": "six_digit", "data": ch})
        if phase in {"phase3_cards", "maintenance"}:
            chc = pick_cards_challenge(mem_data, seed=int(today_str.replace("-", "")))
            mem_questions.append({"track": "challenge_cards", "id": "-".join(chc["cards"]), "mode": "cards", "data": chc})

    return {"cinema": cinema_pool, "memory": mem_questions}


def cmd_quiz(args: argparse.Namespace) -> int:
    today_str = parse_date(args.date).isoformat()
    curriculum = load_json(CURRICULUM_PATH)
    mem_data = load_json(MEMORY_PATH)
    state = load_json(STATE_PATH)

    q = build_quiz_items(curriculum, mem_data, state, today_str)
    lines = [f"## Active-Recall Quiz ({today_str}) — Answer Without Looking", ""]
    lines.append("### Cinematography (3-Part Test: Viewer Effect · Break/Avoid · Prompt/Execute)")
    for i, c in enumerate(q["cinema"], 1):
        lines.append(f"{i}. **`#{c['id']}` {c['concept']}** ({c['category']})")

    lines.append("")
    lines.append("### Memory System")
    for i, mq in enumerate(q["memory"], 1):
        d = mq["data"]
        if mq["mode"] == "digit_to_sound":
            lines.append(f"{i}. Digit **`{d['digit']}`** -> Name the consonant sound(s), letters, and hook.")
        elif mq["mode"] == "num_to_pao":
            lines.append(f"{i}. Number **`{d['num']}`** -> Give Person, Action, and Object.")
        elif mq["mode"] == "person_to_num":
            lines.append(f"{i}. Reverse: **{d['person']}** -> What is the 2-digit number and Object?")
        elif mq["mode"] == "object_to_num":
            lines.append(f"{i}. Reverse: **{d['object']}** -> What is the 2-digit number and Person?")
        elif mq["mode"] == "six_digit":
            lines.append(f"{i}. 6-Digit Movie: **`{d['digits']}`** -> Describe the full P-A-O scene.")
        elif mq["mode"] == "cards":
            lines.append(f"{i}. 3-Card Movie: **`{' '.join(d['cards'])}`** -> Decode the 3 numbers and full P-A-O scene.")

    print("\n".join(lines))
    return 0


def cmd_answer_key(args: argparse.Namespace) -> int:
    today_str = parse_date(args.date).isoformat()
    curriculum = load_json(CURRICULUM_PATH)
    guides = load_json(GUIDES_PATH)
    mem_data = load_json(MEMORY_PATH)
    state = load_json(STATE_PATH)

    q = build_quiz_items(curriculum, mem_data, state, today_str)
    lines = [f"## Answer Key ({today_str})", ""]
    lines.append("### Cinematography")
    for i, c in enumerate(q["cinema"], 1):
        matches = match_guides(c["concept"], guides, limit=1)
        if matches:
            g = matches[0]
            lines.append(
                f"{i}. `#{c['id']}` {c['concept']} -> Effect: {g.get('viewer_effect', '')} | "
                f"Break/Avoid: {g.get('avoid_or_break', '—')} | Prompt: {g.get('prompt_language', '—')}"
            )
        else:
            lines.append(f"{i}. `#{c['id']}` {c['concept']} ({c['category']}) -> Grade on viewer effect, rule/break, and AI/Resolve execution.")

    lines.append("")
    lines.append("### Memory System")
    for i, mq in enumerate(q["memory"], 1):
        d = mq["data"]
        if mq["mode"] == "digit_to_sound":
            lines.append(f"{i}. `{d['digit']}` = {d['sounds']} ({d['letters']}) | Hook: {d['hook']}")
        elif mq["mode"] in {"num_to_pao", "person_to_num", "object_to_num"}:
            lines.append(f"{i}. `{d['num']}` ({d['sounds']}) = {d['person']} | {d['action']} | {d['object']}")
        elif mq["mode"] == "six_digit":
            lines.append(f"{i}. `{d['digits']}` = {d['scene']}")
        elif mq["mode"] == "cards":
            lines.append(f"{i}. `{' '.join(d['cards'])}` ({'-'.join(d['numbers'])}) = {d['scene']}")

    print("\n".join(lines))
    return 0


def update_srs_item(items: dict[str, Any], item_id: str, result: str, today: datetime.date, note: str | None) -> dict[str, Any]:
    cur = items.get(item_id, {"stage": 0, "streak": 0, "needs_retrain": False})
    stage = int(cur.get("stage", 0))
    streak = int(cur.get("streak", 0))

    if result == "pass":
        stage = min(6, stage + 1)
        streak += 1
        needs_retrain = False
        delta = SRS_INTERVALS[stage]
    elif result == "hard":
        stage = max(1, stage)
        needs_retrain = False
        delta = 2
    else:  # fail
        stage = 1
        streak = 0
        needs_retrain = True
        delta = 1

    next_due = (today + datetime.timedelta(days=delta)).isoformat()
    entry = {
        "stage": stage,
        "streak": streak,
        "needs_retrain": needs_retrain,
        "last_reviewed": today.isoformat(),
        "next_due": next_due,
        "last_result": result,
    }
    if note:
        entry["note"] = note
    items[item_id] = entry
    return entry


def cmd_record(args: argparse.Namespace) -> int:
    today = parse_date(args.date)
    today_str = today.isoformat()
    state = load_json(STATE_PATH)
    curriculum = load_json(CURRICULUM_PATH)
    mem_data = load_json(MEMORY_PATH)

    track = args.track
    item_id = args.id.strip()
    result = args.result

    if track == "cinema":
        valid_ids = {str(c["id"]) for c in curriculum}
        if item_id not in valid_ids:
            print(f"[ERROR] Unknown cinema concept id: {item_id}", file=sys.stderr)
            return 1
        entry = update_srs_item(state["cinematography"]["items"], item_id, result, today, args.note)
        state["cinematography"]["history"].append(
            {"date": today_str, "id": item_id, "result": result, "stage": entry["stage"]}
        )
        cs = get_cinema_summary(curriculum, state, today_str)
        save_state(state, today_str)
        print(
            f"[OK] cinema #{item_id} -> {result} (stage {entry['stage']}, next_due {entry['next_due']}, "
            f"retrain={entry['needs_retrain']}). L{cs['current_level']} strong: {cs['level_strong']}/{cs['level_total']} ({cs['level_strong_pct']}%)"
        )
        if cs["gate_ready"]:
            print(f"[GATE] Level {cs['current_level']} reached {cs['level_strong_pct']}% strong! Ready for Gate Quiz.")
        return 0

    if track == "phonetics":
        valid_digits = {d["digit"] for d in mem_data["phonetics"]["digits"]}
        if item_id not in valid_digits:
            print(f"[ERROR] Unknown phonetic digit: {item_id}", file=sys.stderr)
            return 1
        entry = update_srs_item(state["memory"]["phonetics_items"], item_id, result, today, args.note)
        state["memory"]["history"].append(
            {"date": today_str, "track": "phonetics", "id": item_id, "result": result, "stage": entry["stage"]}
        )
        ms = get_memory_summary(mem_data, state, today_str)
        save_state(state, today_str)
        print(
            f"[OK] phonetics {item_id} -> {result} (stage {entry['stage']}, next_due {entry['next_due']}). "
            f"Mastered: {ms['phonetics_mastered']}/10"
        )
        if ms["phonetics_mastered"] == 10 and state["memory"]["phase"] == "phase0_phonetics":
            print("[GATE] All 10 phonetic digits >= stage 2! Run `set-phase phase1_pao` to unlock PAO.")
        return 0

    if track == "pao":
        if len(item_id) == 1 and item_id.isdigit():
            item_id = f"0{item_id}"
        valid_nums = {p["num"] for p in mem_data["pao"]}
        if item_id not in valid_nums:
            print(f"[ERROR] Unknown PAO number: {item_id}", file=sys.stderr)
            return 1
        entry = update_srs_item(state["memory"]["pao_items"], item_id, result, today, args.note)
        state["memory"]["history"].append(
            {"date": today_str, "track": "pao", "id": item_id, "result": result, "stage": entry["stage"]}
        )
        ms = get_memory_summary(mem_data, state, today_str)
        save_state(state, today_str)
        print(
            f"[OK] pao {item_id} -> {result} (stage {entry['stage']}, next_due {entry['next_due']}). "
            f"Seen: {ms['pao_seen']}/100 | Strong: {ms['pao_strong']}/100"
        )
        return 0

    if track == "palace":
        valid_palaces = [p["name"] for p in mem_data["palaces"]]
        if item_id not in valid_palaces:
            print(f"[ERROR] Unknown palace name: {item_id}. Valid: {valid_palaces}", file=sys.stderr)
            return 1
        mastered = state["memory"].setdefault("palaces_mastered", [])
        if result == "pass" and item_id not in mastered:
            mastered.append(item_id)
        elif result == "fail" and item_id in mastered:
            mastered.remove(item_id)
        state["memory"]["history"].append(
            {"date": today_str, "track": "palace", "id": item_id, "result": result}
        )
        save_state(state, today_str)
        print(f"[OK] palace '{item_id}' -> {result}. Mastered: {len(mastered)}/{len(valid_palaces)}")
        return 0

    if track == "cards":
        try:
            stage_val = int(item_id)
        except ValueError:
            print("[ERROR] For --track cards, --id must be stage 1..4", file=sys.stderr)
            return 1
        if result == "pass":
            state["memory"]["cards_stage"] = max(int(state["memory"].get("cards_stage", 0)), stage_val)
        state["memory"]["history"].append(
            {"date": today_str, "track": "cards", "id": item_id, "result": result}
        )
        save_state(state, today_str)
        print(f"[OK] cards stage {stage_val} -> {result}. Current cards_stage: {state['memory']['cards_stage']}/4")
        return 0

    return 1


def cmd_set_phase(args: argparse.Namespace) -> int:
    today_str = parse_date(args.date).isoformat()
    state = load_json(STATE_PATH)
    state["memory"]["phase"] = args.phase
    save_state(state, today_str)
    print(f"[OK] Memory phase set to {args.phase}")
    return 0


def cmd_set_level(args: argparse.Namespace) -> int:
    today_str = parse_date(args.date).isoformat()
    state = load_json(STATE_PATH)
    state["cinematography"]["current_level"] = args.level
    save_state(state, today_str)
    print(f"[OK] Cinematography level set to {args.level}")
    return 0


def cmd_challenge6(args: argparse.Namespace) -> int:
    mem_data = load_json(MEMORY_PATH)
    state = load_json(STATE_PATH)
    ch = pick_six_digit_challenge(mem_data, state, use_all=args.all, seed=args.seed)
    source = "learned PAO pool" if ch["from_learned_only"] else "full 00-99 PAO pool"
    print(f"6-Digit Challenge ({source}, {ch['pool_size']} items): {ch['digits']} ({ch['pairs'][0]}-{ch['pairs'][1]}-{ch['pairs'][2]})")
    if args.reveal:
        print(f"Scene: {ch['scene']}")
    return 0


def cmd_challenge_cards(args: argparse.Namespace) -> int:
    mem_data = load_json(MEMORY_PATH)
    ch = pick_cards_challenge(mem_data, seed=args.seed)
    print(f"3-Card Challenge: {' '.join(ch['cards'])}")
    if args.reveal:
        print(f"Numbers: {'-'.join(ch['numbers'])}")
        print(f"Scene: {ch['scene']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="HQ Cinematography & Memory PAO Training Engine")
    sub = p.add_subparsers(dest="cmd", required=True)

    s_status = sub.add_parser("status", help="Show current training status")
    s_status.add_argument("--json", action="store_true")
    s_status.add_argument("--date", help="Override YYYY-MM-DD")
    s_status.set_defaults(func=cmd_status)

    s_brief = sub.add_parser("brief", help="Generate today's Daily Mastery Drills markdown")
    s_brief.add_argument("--date", help="Override YYYY-MM-DD")
    s_brief.set_defaults(func=cmd_brief)

    s_quiz = sub.add_parser("quiz", help="Generate blind active-recall quiz prompts")
    s_quiz.add_argument("--date", help="Override YYYY-MM-DD")
    s_quiz.set_defaults(func=cmd_quiz)

    s_key = sub.add_parser("answer-key", help="Show answer key for today's quiz")
    s_key.add_argument("--date", help="Override YYYY-MM-DD")
    s_key.set_defaults(func=cmd_answer_key)

    s_rec = sub.add_parser("record", help="Record an SRS review or learned item")
    s_rec.add_argument("--track", required=True, choices=["cinema", "phonetics", "pao", "palace", "cards"])
    s_rec.add_argument("--id", required=True, help="Concept id, digit, PAO 00-99, palace name, or cards stage 1-4")
    s_rec.add_argument("--result", required=True, choices=["pass", "hard", "fail"])
    s_rec.add_argument("--note", help="Optional note")
    s_rec.add_argument("--date", help="Override YYYY-MM-DD")
    s_rec.set_defaults(func=cmd_record)

    s_phase = sub.add_parser("set-phase", help="Advance memory training phase")
    s_phase.add_argument("phase", choices=MEMORY_PHASES)
    s_phase.add_argument("--date", help="Override YYYY-MM-DD")
    s_phase.set_defaults(func=cmd_set_phase)

    s_lvl = sub.add_parser("set-level", help="Advance cinematography level (1-5)")
    s_lvl.add_argument("level", type=int, choices=[1, 2, 3, 4, 5])
    s_lvl.add_argument("--date", help="Override YYYY-MM-DD")
    s_lvl.set_defaults(func=cmd_set_level)

    s_c6 = sub.add_parser("challenge6", help="Generate a random 6-digit PAO challenge")
    s_c6.add_argument("--all", action="store_true", help="Draw from full 00-99 instead of learned-only pool")
    s_c6.add_argument("--seed", type=int)
    s_c6.add_argument("--reveal", action="store_true")
    s_c6.set_defaults(func=cmd_challenge6)

    s_cc = sub.add_parser("challenge-cards", help="Generate a random 3-card PAO challenge")
    s_cc.add_argument("--seed", type=int)
    s_cc.add_argument("--reveal", action="store_true")
    s_cc.set_defaults(func=cmd_challenge_cards)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
