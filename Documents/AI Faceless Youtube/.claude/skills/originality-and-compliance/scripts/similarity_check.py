#!/usr/bin/env python3
"""Compare an episode with the last N published episodes for repetition.

Checks: structure / hook type / thumbnail style vs the previous episode; title pattern vs
the last N; shared 5-word sequences in narration (latest script version of each episode);
identical generated keyframes or clips reused across episodes (file hash).

Usage: similarity_check.py EPISODE_DIR [--last 5] [--episodes-root episodes] [--max-shared 0.02] [--json]
Episodes count as published when 00-status.json has a "url" or stage in published/postmortem/done.
Exit 1 if any FAIL.
"""
import argparse, glob, hashlib, json, os, re, sys

SEGMENT_WORDS = {"cold open", "the board", "the move", "your turn"}
PATTERNS = [("how-x", r"^how\b"), ("why-x", r"^why\b"), ("the-x-that", r"^the\s+\w+(\s+\w+)?\s+that\b"),
            ("x-vs-y", r"\bvs\.?\b|\bversus\b"), ("the-day", r"^the day\b"), ("what-really", r"^what (really|actually)\b")]


def status(d):
    p = os.path.join(d, "00-status.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def latest_script(d):
    files = glob.glob(os.path.join(d, "04-script-v*.md"))
    if not files:
        return ""
    f = max(files, key=lambda x: int(re.search(r"v(\d+)", os.path.basename(x)).group(1)))
    text, on = [], False
    for line in open(f, encoding="utf-8"):
        s = line.strip()
        if s.startswith("NARRATION:"):
            on = True
            text.append(s[10:])
        elif re.match(r"^(VISUAL|MAP|QUOTE|SOURCES):|^#", s):
            on = False
        elif on and s:
            text.append(s)
    return " ".join(text)


def grams(text, n=5):
    w = re.findall(r"[a-z0-9']+", text.lower())
    g = {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
    return {x for x in g if not any(s in x for s in SEGMENT_WORDS)}, max(1, len(w) - n + 1)


def pattern(title):
    t = (title or "").lower().strip()
    for name, rx in PATTERNS:
        if re.search(rx, t):
            return name
    return "other:" + " ".join(t.split()[:2])


def hashes(d):
    out = {}
    for f in glob.glob(os.path.join(d, "07-keyframes", "S*_final.*")) + glob.glob(os.path.join(d, "08-clips", "S*_final.*")):
        h = hashlib.sha256(open(f, "rb").read()).hexdigest()
        out[h] = os.path.relpath(f, d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--last", type=int, default=5)
    ap.add_argument("--episodes-root")
    ap.add_argument("--max-shared", type=float, default=0.02)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ep = os.path.normpath(a.episode)
    root = a.episodes_root or os.path.dirname(ep)
    me = status(ep)
    past = []
    for d in sorted(glob.glob(os.path.join(root, "*"))):
        if os.path.normpath(d) == ep or not os.path.isdir(d):
            continue
        st = status(d)
        if st and (st.get("url") or st.get("stage") in {"published", "postmortem", "done"}):
            past.append((d, st))
    past = past[-a.last:]
    res = []
    add = lambda l, c, m: res.append({"level": l, "check": c, "msg": m})
    if not past:
        add("PASS", "history", "no published episodes to compare yet")
    else:
        prev_d, prev = past[-1]
        for key in ("structure", "hook_type", "thumbnail_style"):
            if not me.get(key):
                add("WARN", key, f"{key} not set in this episode's status (episode.py set …)")
            elif me.get(key) == prev.get(key):
                add("FAIL", key, f"same {key} '{me[key]}' as previous episode {os.path.basename(prev_d)}")
            else:
                add("PASS", key, f"{me[key]} (previous: {prev.get(key)})")
        mp = pattern(me.get("title"))
        clash = [os.path.basename(d) for d, st in past if pattern(st.get("title")) == mp]
        if not me.get("title"):
            add("WARN", "title", "title not set in status")
        elif clash:
            add("FAIL", "title", f"title pattern '{mp}' also used by {', '.join(clash)}")
        else:
            add("PASS", "title", f"pattern '{mp}' not in last {len(past)}")
        mine, n = grams(latest_script(ep))
        for d, st in past:
            g, _ = grams(latest_script(d))
            shared = mine & g
            frac = len(shared) / max(1, len(mine))
            lvl = "FAIL" if frac > a.max_shared else "PASS"
            ex = "; ".join(sorted(shared)[:5])
            add(lvl, "phrases", f"{os.path.basename(d)}: {len(shared)} shared 5-word sequences ({frac:.1%})" + (f" e.g. {ex}" if shared else ""))
        mh = hashes(ep)
        for d, st in past:
            dup = set(mh) & set(hashes(d))
            if dup:
                add("FAIL", "shots", f"reused generated media from {os.path.basename(d)}: " + ", ".join(mh[h] for h in dup))
        if not any(r["check"] == "shots" for r in res):
            add("PASS", "shots", f"no generated shots reused ({len(mh)} files hashed)")
    verdict = "FAIL" if any(r["level"] == "FAIL" for r in res) else "PASS"
    if a.json:
        print(json.dumps({"verdict": verdict, "compared": [os.path.basename(d) for d, _ in past], "results": res}, indent=2))
    else:
        print(f"# similarity_check: {verdict} — compared with {', '.join(os.path.basename(d) for d, _ in past) or 'none'}")
        for lvl in ("FAIL", "WARN", "PASS"):
            for r in res:
                if r["level"] == lvl:
                    print(f"- {lvl} [{r['check']}] {r['msg']}")
    sys.exit(1 if verdict == "FAIL" else 0)


if __name__ == "__main__":
    main()
