#!/usr/bin/env python3
"""Episode status tool for the Showrunner. Stdlib only.

Run from the project root (the folder that contains episodes/, bible/, ops/).
Exit codes: 0 ok, 1 usage/error, 2 credit cap would be exceeded, 3 loop limit reached.
"""
import argparse, csv, datetime as dt, json, os, sys

STAGES = ["topic", "packaging-concepts", "G1", "research", "script", "GS", "shotlist", "G2",
          "keyframes", "audio", "G3", "clips", "edit", "shorts", "package", "qa", "G4",
          "upload-kit", "published", "postmortem", "done", "killed", "paused"]
LIMITS = {"script": 3, "cut": 3, "shot": 3}
SUBDIRS = ["07-keyframes", "08-clips", "09-audio/narration", "09-audio/stems", "10-edit", "12-shorts", "13-package"]
TOP = ["bible/characters", "bible/voice-auditions", "topics", "analytics", "ops", "episodes"]


def now():
    return dt.datetime.now().isoformat(timespec="minutes")


def root(a):
    return os.path.abspath(a.root)


def ep_dir(a, ep):
    d = os.path.join(root(a), "episodes", ep)
    if not os.path.isdir(d):
        sys.exit(f"error: no episode folder {d}")
    return d


def load(a, ep):
    p = os.path.join(ep_dir(a, ep), "00-status.json")
    with open(p, encoding="utf-8") as f:
        return json.load(f), p


def save(st, p):
    st["updated"] = now()
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(st, f, indent=2, ensure_ascii=False)
    os.replace(tmp, p)


def config(a):
    p = os.path.join(root(a), "ops", "config.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


def log(st, msg):
    st.setdefault("history", []).append(f"{now()} {msg}")


def cmd_init(a):
    r = root(a)
    for t in TOP:
        os.makedirs(os.path.join(r, t), exist_ok=True)
    cfg = os.path.join(r, "ops", "config.json")
    if not os.path.exists(cfg):
        with open(cfg, "w") as f:
            json.dump({"credit_cap": None, "loop_limits": LIMITS}, f, indent=2)
    for name, header in [("topics/killed-topics.md", "# Killed topics\n\n| Date | Episode | Stage | Reason |\n|---|---|---|---|\n"),
                         ("analytics/lessons-log.md", "# Lessons log\n\n| Date | Episode | Finding | Evidence | Rule change | Bot |\n|---|---|---|---|---|---|\n"),
                         ("ops/credit-log.csv", "date,episode,credits,note,episode_total\n")]:
        p = os.path.join(r, name)
        if not os.path.exists(p):
            with open(p, "w", encoding="utf-8") as f:
                f.write(header)
    slug = f"{int(a.number):02d}-{a.slug}"
    d = os.path.join(r, "episodes", slug)
    if os.path.exists(os.path.join(d, "00-status.json")):
        sys.exit(f"error: {slug} already exists")
    for s in SUBDIRS:
        os.makedirs(os.path.join(d, s), exist_ok=True)
    st = {"episode": slug, "stage": "topic", "structure": a.structure, "type": a.type,
          "hook_type": None, "title": None, "thumbnail_style": None, "url": None,
          "gates": {}, "loops": {"script": 0, "cut": 0, "shots": {}},
          "credits": {"spent": 0, "cap": config(a).get("credit_cap")},
          "kills": [], "created": now(), "history": []}
    log(st, "init")
    save(st, os.path.join(d, "00-status.json"))
    print(f"created episodes/{slug}")


def cmd_show(a):
    st, _ = load(a, a.ep)
    c = st["credits"]
    print(f"{st['episode']}  stage={st['stage']}  structure={st.get('structure')}  type={st.get('type')}")
    print(f"gates: " + (", ".join(f"{g}={v['result']}" for g, v in st["gates"].items()) or "none"))
    shots = st["loops"]["shots"]
    hot = {k: v for k, v in shots.items() if v >= 2}
    print(f"loops: script={st['loops']['script']}/3 cut={st['loops']['cut']}/3 shots_retried={len(shots)} at_2+={hot or 'none'}")
    print(f"credits: {c['spent']} / {c.get('cap') or 'no cap set'}")
    if st["kills"]:
        print("killed: " + "; ".join(k["reason"] for k in st["kills"]))
    for h in st["history"][-5:]:
        print("  " + h)


def cmd_list(a):
    base = os.path.join(root(a), "episodes")
    for name in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        p = os.path.join(base, name, "00-status.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                st = json.load(f)
            print(f"{name:32} {st['stage']:18} {st.get('structure') or '-':8} credits={st['credits']['spent']}")


def cmd_stage(a):
    if a.stage not in STAGES:
        sys.exit(f"error: stage must be one of {', '.join(STAGES)}")
    st, p = load(a, a.ep)
    old = st["stage"]
    st["stage"] = a.stage
    log(st, f"stage {old} -> {a.stage}")
    save(st, p)
    print(f"{a.ep}: {old} -> {a.stage}")


def cmd_set(a):
    allowed = {"structure", "type", "hook_type", "title", "thumbnail_style", "url", "publish_at"}
    if a.key not in allowed:
        sys.exit(f"error: key must be one of {sorted(allowed)}")
    st, p = load(a, a.ep)
    st[a.key] = a.value
    log(st, f"set {a.key}={a.value}")
    save(st, p)
    print(f"{a.ep}: {a.key}={a.value}")


def cmd_loop(a):
    st, p = load(a, a.ep)
    if a.kind == "shot":
        if not a.shot:
            sys.exit("error: loop shot needs a shot id")
        n = st["loops"]["shots"].get(a.shot, 0) + 1
        st["loops"]["shots"][a.shot] = n
        label = f"shot {a.shot}"
    else:
        n = st["loops"][a.kind] + 1
        st["loops"][a.kind] = n
        label = a.kind
    lim = LIMITS[a.kind]
    log(st, f"loop {label} -> {n}/{lim}")
    save(st, p)
    if n > lim:
        print(f"LIMIT REACHED: {label} is at try {n} of {lim}. Escalate per pipeline-ops loop limits.")
        sys.exit(3)
    print(f"{label}: round {n} of {lim}")


def cmd_reset_shot(a):
    st, p = load(a, a.ep)
    st["loops"]["shots"][a.shot] = 0
    log(st, f"shot {a.shot} rewritten by Visual Director, counter reset")
    save(st, p)
    print(f"shot {a.shot} counter reset")


def cmd_reset_loop(a):
    st, p = load(a, a.ep)
    st["loops"][a.kind] = 0
    log(st, f"loop {a.kind} reset to 0 by owner override: {a.note or 'no note'}")
    save(st, p)
    print(f"{a.kind} loop counter reset to 0")


def cmd_gate(a):
    res = a.result.upper()
    if a.gate not in {"G0", "G1", "GS", "G2", "G3", "G4"} or res not in {"APPROVE", "CHANGE", "KILL"}:
        sys.exit("error: gate G0, G1, GS, G2, G3 or G4, result APPROVE|CHANGE|KILL")
    st, p = load(a, a.ep)
    st["gates"][a.gate] = {"result": res, "note": a.note or "", "at": now()}
    log(st, f"{a.gate} {res} {a.note or ''}".strip())
    if res == "KILL":
        st["stage"] = "killed"
        st["kills"].append({"at": now(), "stage": a.gate, "reason": f"owner KILL at {a.gate}: {a.note or ''}"})
        _killed_line(a, st, a.gate, f"owner KILL: {a.note or ''}")
    save(st, p)
    print(f"{a.ep}: {a.gate} {res}")


def _killed_line(a, st, stage, reason):
    path = os.path.join(root(a), "topics", "killed-topics.md")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"| {dt.date.today()} | {st['episode']} | {stage} | {reason} |\n")


def cmd_kill(a):
    st, p = load(a, a.ep)
    stage = st["stage"]
    st["kills"].append({"at": now(), "stage": stage, "reason": a.reason})
    st["stage"] = "killed"
    log(st, f"KILLED at {stage}: {a.reason}")
    save(st, p)
    _killed_line(a, st, stage, a.reason)
    print(f"{a.ep} killed at {stage}: {a.reason}")


def cmd_credits(a):
    st, p = load(a, a.ep)
    cap = config(a).get("credit_cap") or st["credits"].get("cap")
    st["credits"]["cap"] = cap
    spent = st["credits"]["spent"]
    if a.check is not None:
        total = spent + a.check
        if cap and total > cap:
            print(f"OVER CAP: spent {spent} + estimate {a.check} = {total} > cap {cap}. Pause and ask the owner.")
            sys.exit(2)
        print(f"ok: spent {spent} + estimate {a.check} = {total} / cap {cap or 'none set'}")
        return
    if a.add is None:
        print(f"spent {spent} / cap {cap or 'none set'}")
        return
    st["credits"]["spent"] = spent + a.add
    log(st, f"credits +{a.add} ({a.note or ''}) total {st['credits']['spent']}")
    save(st, p)
    with open(os.path.join(root(a), "ops", "credit-log.csv"), "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([dt.date.today(), st["episode"], a.add, a.note or "", st["credits"]["spent"]])
    print(f"credits now {st['credits']['spent']} / cap {cap or 'none set'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".", help="project root (default: current folder)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init"); s.add_argument("number"); s.add_argument("slug")
    s.add_argument("--structure", choices=["heist", "rivalry", "dynasty", "autopsy"])
    s.add_argument("--type", choices=["evergreen", "what-actually-happened", "what-if"])
    s.set_defaults(f=cmd_init)
    s = sub.add_parser("show"); s.add_argument("ep"); s.set_defaults(f=cmd_show)
    s = sub.add_parser("list"); s.set_defaults(f=cmd_list)
    s = sub.add_parser("stage"); s.add_argument("ep"); s.add_argument("stage"); s.set_defaults(f=cmd_stage)
    s = sub.add_parser("set"); s.add_argument("ep"); s.add_argument("key"); s.add_argument("value"); s.set_defaults(f=cmd_set)
    s = sub.add_parser("loop"); s.add_argument("ep"); s.add_argument("kind", choices=["script", "cut", "shot"])
    s.add_argument("shot", nargs="?"); s.set_defaults(f=cmd_loop)
    s = sub.add_parser("reset-shot"); s.add_argument("ep"); s.add_argument("shot"); s.set_defaults(f=cmd_reset_shot)
    s = sub.add_parser("reset-loop"); s.add_argument("ep"); s.add_argument("kind", choices=["script", "cut"])
    s.add_argument("note", nargs="?"); s.set_defaults(f=cmd_reset_loop)
    s = sub.add_parser("gate"); s.add_argument("ep"); s.add_argument("gate"); s.add_argument("result")
    s.add_argument("note", nargs="?"); s.set_defaults(f=cmd_gate)
    s = sub.add_parser("kill"); s.add_argument("ep"); s.add_argument("reason"); s.set_defaults(f=cmd_kill)
    s = sub.add_parser("credits"); s.add_argument("ep"); s.add_argument("--add", type=float)
    s.add_argument("--check", type=float, help="estimated credits for the next batch")
    s.add_argument("--note"); s.set_defaults(f=cmd_credits)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
