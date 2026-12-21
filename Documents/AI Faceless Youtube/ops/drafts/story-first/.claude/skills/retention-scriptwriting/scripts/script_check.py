#!/usr/bin/env python3
"""Mechanical checks on a narration script (04-script-vN.md). Stdlib only.

Checks length, computed beat timings (150 wpm), promise by 0:60, re-engagements near
3:00/6:00 (and 9:00/12:00 recommended), one wow moment, segments, open/close loops,
source coverage against the fact sheet, allegation→outcome pairing, quotes, banned
phrases, sentence length and what-if labelling.

Usage: script_check.py SCRIPT [--factsheet F] [--bible B] [--type evergreen|what-actually-happened|what-if]
                      [--wpm 150] [--json]
Exit 1 if any FAIL. Used by the Writer (self-check), Script Critic and QA.
"""
import argparse, json, re, sys

DEFAULT_BANNED = ["in a world where", "little did they know", "but here's the thing", "buckle up",
                  "let that sink in", "welcome back to the channel", "like and subscribe", "smash that",
                  "shocking", "insane", "mind-blowing", "you won't believe", "secretly controls",
                  "pulling the strings", "puppet master", "the elite", "cabal", "globalist",
                  "in this video, we will", "before we begin", "without further ado",
                  "the rest is history", "game-changer", "changed everything forever"]
HEADER = re.compile(r"^##\s+(B\d+)\s+\[(\d+):(\d{2})\]\s+(.*?)\s*(?:\|\s*tags:\s*(.*))?$")
FIELD = re.compile(r"^(NARRATION|VISUAL|MAP|QUOTE|SOURCES):\s*(.*)$")
FID = re.compile(r"\bF\d{3,4}\b")


def fmt(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def parse_script(text):
    blocks, cur, field = [], None, None
    meta = {}
    for line in text.splitlines():
        m = HEADER.match(line.strip())
        if m:
            cur = {"id": m.group(1), "stated": int(m.group(2)) * 60 + int(m.group(3)), "name": m.group(4),
                   "tags": [t.strip().lower() for t in (m.group(5) or "").split(",") if t.strip()],
                   "narration": "", "visual": [], "map": [], "quote": [], "sources": []}
            blocks.append(cur)
            field = None
            continue
        if cur is None:
            mm = re.match(r"^(Title|Thumbnail promise|Story)\s*:\s*(.*)$", line.strip())
            if mm:
                meta[mm.group(1).lower()] = mm.group(2).strip()
                continue
            for part in line.split("·"):
                kv = part.split(":", 1)
                if len(kv) == 2 and kv[0].strip().lower() in {"structure", "type", "hook type"}:
                    meta[kv[0].strip().lower()] = kv[1].strip().lower()
            continue
        f = FIELD.match(line.strip())
        if f:
            field, val = f.group(1).lower(), f.group(2).strip()
            if field == "narration":
                cur["narration"] = val
            elif field == "sources":
                cur["sources"] = FID.findall(val)
            else:
                cur[field].append(val)
            continue
        if field == "narration" and line.strip() and not line.startswith("#"):
            cur["narration"] += " " + line.strip()
    return meta, blocks


def parse_factsheet(text):
    facts = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 7 and re.fullmatch(r"F\d{3,4}", cells[0]):
            links = cells[6]
            facts[cells[0]] = {"label": cells[1].upper(), "claim": cells[2], "links": links,
                               "outcome": (re.search(r"outcome:(F\d{3,4})", links) or [None, None])[1],
                               "quote": bool(re.search(r"\bquote\b", links))}
    return facts


def banned_from_bible(text):
    out, on = [], False
    for line in text.splitlines():
        if line.startswith("#"):
            on = "banned phrases" in line.lower()
            continue
        if on and line.strip().startswith("-"):
            for q in re.findall(r'"([^"]+)"', line):
                out.append(q.lower())
    return out


def words(s):
    return re.findall(r"[A-Za-z0-9À-ÿ'’%$€£.,-]+", s)


def wc(s):
    return len([w for w in words(s) if re.search(r"[A-Za-z0-9À-ÿ]", w)])


def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--factsheet")
    ap.add_argument("--bible")
    ap.add_argument("--type", choices=["evergreen", "what-actually-happened", "what-if"])
    ap.add_argument("--wpm", type=float, default=150)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    meta, blocks = parse_script(open(a.script, encoding="utf-8").read())
    res = []

    def add(level, check, msg):
        res.append({"level": level, "check": check, "msg": msg})

    if not blocks:
        add("FAIL", "format", "no blocks found — headers must look like '## B01 [00:00] NAME | tags: hook'")
        return report(a, res, {}, [])

    t = 0.0
    for b in blocks:
        b["words"] = wc(b["narration"])
        b["start"] = t
        t += b["words"] / a.wpm * 60
        b["end"] = t
    total_words = sum(b["words"] for b in blocks)
    runtime = t
    stats = {"words": total_words, "runtime": fmt(runtime), "runtime_s": round(runtime), "blocks": len(blocks)}

    # length
    if total_words < 1700 or total_words > 2200:
        add("FAIL", "length", f"{total_words} words ({fmt(runtime)}); target 1,700–2,200 (11–15 min)")
    else:
        add("PASS", "length", f"{total_words} words ≈ {fmt(runtime)}")

    def tagged(tag):
        return [b for b in blocks if tag in b["tags"]]

    # hook
    if "hook" not in blocks[0]["tags"]:
        add("FAIL", "hook", "first block must be tagged 'hook'")
    if not meta.get("hook type"):
        add("WARN", "hook", "header has no 'Hook type:'")
    # story (owner rule 2026-11-22)
    if not meta.get("story"):
        add("FAIL", "story", "header has no 'Story:' line (who wants what; what stands in the way; how it ends)")
    # promise
    pr = tagged("promise")
    if not pr:
        add("FAIL", "promise", "no block tagged 'promise' (thumbnail promise must land by 0:60)")
    elif pr[0]["start"] > 60:
        add("FAIL", "promise", f"promise starts at {fmt(pr[0]['start'])} — must be ≤ 0:60")
    else:
        add("PASS", "promise", f"promise at {fmt(pr[0]['start'])}")
    # re-engagements
    re_starts = [b["start"] for b in tagged("reengage")]
    for target, req in [(180, True), (360, True), (540, False), (720, False)]:
        if runtime < target + 60:
            continue
        hit = [s for s in re_starts if abs(s - target) <= 30]
        if hit:
            add("PASS", "reengage", f"turn near {fmt(target)} at {fmt(hit[0])}")
        else:
            near = min(re_starts, key=lambda s: abs(s - target)) if re_starts else None
            where = f"nearest at {fmt(near)}" if near is not None else "none tagged"
            add("FAIL" if req else "WARN", "reengage",
                f"no 'reengage' block within ±0:30 of {fmt(target)} ({where})" + ("" if req else " — recommended"))
    # wow
    wow = tagged("wow")
    if len(wow) != 1:
        add("FAIL", "wow", f"{len(wow)} blocks tagged 'wow' — need exactly 1")
    else:
        w = wow[0]
        if w["start"] < runtime / 2:
            add("WARN", "wow", f"wow at {fmt(w['start'])} is in the first half")
        if runtime - w["start"] < 30:
            add("FAIL", "wow", "wow is in the last 30 seconds")
    # segments
    bd = tagged("board")
    if not bd:
        add("FAIL", "segments", "no 'board' block")
    elif bd[0]["start"] > runtime / 2:
        add("WARN", "segments", f"board at {fmt(bd[0]['start'])} — should be before halfway")
    if not tagged("move"):
        add("FAIL", "segments", "no 'move' block")
    if tagged("your-turn"):
        add("FAIL", "segments", "no 'your-turn' block: the video ends on the story, not a question (owner rule 2026-11-22)")
    if "ending" not in blocks[-1]["tags"]:
        add("FAIL", "segments", "last block must be tagged 'ending' (the story's final turn or final image)")
    elif blocks[-1]["narration"].rstrip().endswith("?"):
        add("FAIL", "segments", "the ending block ends on a question; end on the story")
    # ending
    payoff = [b for b in blocks if any(x.startswith("close:l1") for x in b["tags"])]
    if payoff and runtime - payoff[-1]["end"] > 25:
        add("WARN", "ending", f"{runtime - payoff[-1]['end']:.0f}s between main payoff and the end (≤ 20 s)")
    if not tagged("lesson"):
        add("FAIL", "lesson", "no block tagged 'lesson'")
    # loops
    opened = {}
    for b in blocks:
        for tg in b["tags"]:
            if tg.startswith("open:"):
                opened[tg[5:]] = b
            if tg.startswith("close:") and tg[6:] not in opened:
                add("FAIL", "loops", f"{b['id']} closes {tg[6:].upper()} before it is opened")
    for lp, b in opened.items():
        if not any(f"close:{lp}" in x["tags"] for x in blocks if x["start"] >= b["start"]):
            add("FAIL", "loops", f"loop {lp.upper()} opened in {b['id']} never closed")
    if "l1" not in opened:
        add("FAIL", "loops", "main loop L1 never opened")
    elif opened["l1"]["start"] > 60:
        add("WARN", "loops", f"main loop opens at {fmt(opened['l1']['start'])} (target ≤ 0:60)")
    # visual density
    for b in blocks:
        limit = 12 if b["start"] < 60 else 20
        need = max(1, round(b["words"] / limit))
        if len(b["visual"]) < need:
            add("WARN", "visuals", f"{b['id']}: {len(b['visual'])} VISUAL cue(s) for {b['words']} words (want ≥ {need})")
        if b["words"] > 90:
            add("WARN", "format", f"{b['id']}: {b['words']} words — split blocks over 90")
    # banned phrases + sentence length
    banned = DEFAULT_BANNED[:]
    if a.bible:
        banned = sorted(set(banned + banned_from_bible(open(a.bible, encoding="utf-8").read())))
    lens = []
    for b in blocks:
        low = b["narration"].lower()
        for ph in banned:
            if re.search(r"(?<![a-z])" + re.escape(ph) + r"(?![a-z])", low):
                add("FAIL", "banned", f"{b['id']}: banned phrase \"{ph}\"")
        for s in sentences(b["narration"]):
            n = wc(s)
            lens.append(n)
            if n > 30:
                add("WARN", "voice", f"{b['id']}: {n}-word sentence: \"{s[:60]}…\"")
    if lens and sum(lens) / len(lens) > 16:
        add("WARN", "voice", f"average sentence {sum(lens)/len(lens):.1f} words (target < 16)")
    # what-if
    ep_type = a.type or meta.get("type")
    wi = tagged("whatif")
    if ep_type == "what-if" and not wi:
        add("FAIL", "whatif", "episode type is what-if but no block is tagged 'whatif'")
    if wi and not wi[0]["narration"].strip().lower().startswith("none of what follows happened"):
        add("FAIL", "whatif", f"{wi[0]['id']}: first what-if block must start \"None of what follows happened.\"")
    # sources
    facts = {}
    if a.factsheet:
        facts = parse_factsheet(open(a.factsheet, encoding="utf-8").read())
        if not facts:
            add("FAIL", "factsheet", "no fact rows parsed (rows must look like '| F001 | FACT | … | Links |' with 7 columns)")
    cited = [s for b in blocks for s in b["sources"]]
    for i, b in enumerate(blocks):
        exempt = "analysis" in b["tags"] or "your-turn" in b["tags"] or "whatif" in b["tags"]
        if b["words"] and not b["sources"] and not exempt:
            add("FAIL", "sources", f"{b['id']}: narration with no SOURCES (tag 'analysis' only if it states no facts)")
        for q in b["quote"]:
            qid = FID.search(q)
            if not qid:
                add("FAIL", "quotes", f"{b['id']}: QUOTE without a fact ID")
            elif facts and (qid.group(0) not in facts or not facts[qid.group(0)]["quote"]):
                add("FAIL", "quotes", f"{b['id']}: {qid.group(0)} is not a documented quote row (Links must include 'quote')")
        if not facts:
            continue
        for sid in b["sources"]:
            f = facts.get(sid)
            if not f:
                add("FAIL", "sources", f"{b['id']}: {sid} not in fact sheet")
                continue
            if f["label"] == "ALLEGATION":
                oc = f["outcome"]
                if not oc:
                    add("FAIL", "legal", f"{b['id']}: {sid} is an ALLEGATION with no outcome link in the fact sheet")
                elif oc not in cited:
                    add("FAIL", "legal", f"{b['id']}: allegation {sid} cited but its outcome {oc} is never cited")
                else:
                    window = [s for x in blocks[i:i + 3] for s in x["sources"]]
                    if oc not in window:
                        add("WARN", "legal", f"{b['id']}: outcome {oc} of {sid} is cited, but not in this or the next 2 blocks")
    if facts and not any(r["check"] == "sources" and r["level"] == "FAIL" for r in res):
        add("PASS", "sources", f"{len(set(cited))} fact IDs cited, all present")
    timeline = [{"id": b["id"], "name": b["name"], "stated": fmt(b["stated"]), "computed": fmt(b["start"]),
                 "words": b["words"], "tags": b["tags"]} for b in blocks]
    for b in blocks:
        if abs(b["stated"] - b["start"]) > 20:
            add("WARN", "timing", f"{b['id']}: stated [{fmt(b['stated'])}] vs computed {fmt(b['start'])}")
    return report(a, res, stats, timeline)


def report(a, res, stats, timeline):
    fails = [r for r in res if r["level"] == "FAIL"]
    warns = [r for r in res if r["level"] == "WARN"]
    verdict = "FAIL" if fails else "PASS"
    if a.json:
        print(json.dumps({"verdict": verdict, "stats": stats, "results": res, "timeline": timeline}, indent=2, ensure_ascii=False))
    else:
        print(f"# script_check: {verdict}  ({len(fails)} fail, {len(warns)} warn)")
        if stats:
            print(f"{stats['words']} words · ≈ {stats['runtime']} · {stats['blocks']} blocks\n")
        for lvl in ("FAIL", "WARN", "PASS"):
            for r in res:
                if r["level"] == lvl:
                    print(f"- {lvl} [{r['check']}] {r['msg']}")
        if timeline:
            print("\n| Block | Section | Stated | Computed | Words | Tags |\n|---|---|---|---|---|---|")
            for t in timeline:
                print(f"| {t['id']} | {t['name']} | {t['stated']} | {t['computed']} | {t['words']} | {', '.join(t['tags'])} |")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
