#!/usr/bin/env python3
"""Render every MAP and TEXT shot as a Remotion animation, timed to the recorded narration.

For each MAP / TEXT shot in the shot list it computes the shot's real length (same plan as assemble.py),
works out the animation schedule (when each new node appears, each new line draws, each word lands),
renders 10-edit/motion/S###.mp4 with ../remotion, and writes 10-edit/motion/events.json: the same
moments as sound cues on the episode timeline (Real SFX typed-cue format), so sound lands on the exact frame.

  MAP state-NN          -> PowerMap (06-powermap.json)
  TEXT with Quote: ...  -> QuoteCard (Speaker: / Source: lines optional)
  TEXT with Text: ...   -> TextCard  (Kicker: line optional)
  LAYERED               -> Layered: Background: plate + Layer: cut-outs (transparent PNGs) moved by
                           Camera: (parallax by depth), with entrances, idle loops and FX: (dust, papers, flicker, vignette)

Usage: render_motion.py EPISODE_DIR [--shotlist 06-shotlist.md] [--timing 09-audio/timing.json]
         [--map 06-powermap.json] [--font bible/fonts/X.ttf] [--fps 24] [--width 1920 --height 1080]
         [--only S014,S020] [--force] [--dry-run] [--bg HEX --fg HEX --accent HEX] [--out-dir 10-edit/motion]
Vertical versions for Shorts: --map 06-powermap-vertical.json --width 1080 --height 1920 --out-dir 12-shorts/motion-vertical
(render_short.py --vertical does this for the shots inside a Short).
Renders only shots whose props changed since the last run (unless --force).
Needs Node 18+ and `npm install` once in edit-and-finish/remotion. Exit 1 if any render failed.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from assemble import build_plan, find_media, parse_shots  # noqa: E402

REMOTION = os.path.normpath(os.path.join(HERE, "..", "remotion"))
# Line type -> (sound kind, gain, where in the draw it lands: 0 = as the line starts, 1 = as it arrives)
EDGE_SOUND = {"ownership": ("whoosh", 0.7, 0.0), "board": ("paper", 0.6, 0.5), "money": ("coins", 0.6, 0.9),
              "control": ("thump", 0.7, 1.0)}
LAND = 0.1  # a spring-in element is visibly "there" ~2-3 frames after it starts; impacts sit on that frame


def edge_key(e):
    return f"{e['from']}>{e['to']}:{e['type']}"


def map_schedule(mp, state_id, d):
    ids = [s["id"] for s in mp["states"]]
    if state_id not in ids:
        sys.exit(f"error: {state_id} is not in the power map")
    i = ids.index(state_id)
    cur, prev = mp["states"][i], (mp["states"][i - 1] if i else None)
    prev_show = set(prev["show"]) if prev else set()
    prev_edges = {edge_key(e): e for e in (prev["edges"] if prev else [])}
    new_nodes = [n for n in cur["show"] if n not in prev_show]
    new_edges = [e for e in cur["edges"]
                 if edge_key(e) not in prev_edges or prev_edges[edge_key(e)].get("label", "") != e.get("label", "")]
    removed = bool(prev) and (any(n not in cur["show"] for n in prev["show"])
                              or any(k not in {edge_key(e) for e in cur["edges"]} for k in prev_edges))
    t0, ngap, egap, draw = (0.35 if removed else 0.15), 0.18, 0.6, 0.5
    e0 = t0 + len(new_nodes) * ngap + (0.25 if new_nodes else 0)
    need = e0 + max(0, len(new_edges) - 1) * egap + draw
    k = min(1.0, 0.65 * d / need) if need > 0 else 1.0  # everything has landed by 65% of the shot
    sched = {"nodes": {n: round((t0 + j * ngap) * k, 3) for j, n in enumerate(new_nodes)},
             "edges": {edge_key(e): round((e0 + j * egap) * k, 3) for j, e in enumerate(new_edges)},
             "draw": round(max(0.25, draw * k), 3), "fadeOut": 0.35, "highlight": 0.2}
    events = [{"t": round(t + LAND, 3), "type": "pop", "g": 0.5, "label": f"node {n}"} for n, t in sched["nodes"].items()]
    for e in new_edges:
        kind, g, at = EDGE_SOUND.get(e["type"], ("whoosh", 0.6, 0.0))
        ev = {"t": round(sched["edges"][edge_key(e)] + at * sched["draw"], 3), "type": kind, "g": g, "label": f"line {edge_key(e)}"}
        if kind == "whoosh":
            ev["len"] = sched["draw"]
        events.append(ev)
        if not e.get("fact"):
            print(f"WARN {state_id}: line {edge_key(e)} has no fact ID (QA will fail it)")
    return sched, events


def word_schedule(words, first, step, d, finish=0.5):
    if not words:
        return []
    step = min(step, max(0.03, (finish * d - first) / max(1, len(words))))
    return [round(first + i * step, 3) for i in range(len(words))]


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--shotlist", default="06-shotlist.md")
    ap.add_argument("--timing", default="09-audio/timing.json")
    ap.add_argument("--audio", default="09-audio/mix.wav")
    ap.add_argument("--map", default="06-powermap.json")
    ap.add_argument("--font", default="", help="bible font file (ttf/otf); copied into the render's public folder")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--only", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="write props, jobs and events; render nothing")
    ap.add_argument("--bg"); ap.add_argument("--fg"); ap.add_argument("--accent")
    ap.add_argument("--out-dir", default="10-edit/motion")
    a = ap.parse_args()
    E = lambda p: os.path.join(a.episode, p)

    shots = parse_shots(E(a.shotlist))
    plan, _ = build_plan(a.episode, shots, a.timing, a.audio)
    mp = json.load(open(E(a.map), encoding="utf-8")) if os.path.exists(E(a.map)) else None
    palette = dict((mp or {}).get("palette", {}))
    for key, val in (("background", a.bg), ("ink", a.fg), ("accent", a.accent)):
        if val:
            palette[key] = val

    out_dir = E(a.out_dir)
    pub = os.path.join(out_dir, "public")
    os.makedirs(os.path.join(pub, "icons"), exist_ok=True)
    font = ""
    font_src = a.font or ((mp or {}).get("font") or "")
    if font_src:
        cand = [font_src, os.path.join(a.episode, font_src), os.path.join(a.episode, "..", "..", font_src)]
        found = next((c for c in cand if os.path.exists(c)), None)
        if not found:
            sys.exit(f"error: font {font_src} not found")
        font = "font" + os.path.splitext(found)[1].lower()
        shutil.copy(found, os.path.join(pub, font))
    if mp:  # icons into the public folder, referenced by file name
        mp = json.loads(json.dumps(mp))
        for n in mp["nodes"]:
            if n.get("icon"):
                cand = [n["icon"], os.path.join(a.episode, n["icon"]), os.path.join(a.episode, "..", "..", n["icon"])]
                found = next((c for c in cand if os.path.exists(c)), None)
                if found:
                    shutil.copy(found, os.path.join(pub, "icons", os.path.basename(found)))
                    n["icon"] = "icons/" + os.path.basename(found)
                else:
                    print(f"WARN icon not found for {n['id']}: {n['icon']} (node drawn without it)")
                    n.pop("icon")

    only = {x.strip() for x in a.only.split(",") if x.strip()}
    frame = {"fps": a.fps, "width": a.width, "height": a.height}
    jobs, events, skipped = [], [], 0
    for s, start, d in plan:
        if s["kind"] not in ("MAP", "TEXT", "LAYERED") or d <= 0.04:
            continue
        local = []
        if s["kind"] == "MAP":
            if not (mp and s.get("state")):
                print(f"WARN {s['id']}: MAP shot without a power map or state; skipped")
                continue
            sched, local = map_schedule(mp, s["state"], d)
            comp, props = "PowerMap", {"map": mp, "state": s["state"], "schedule": sched}
        elif s["kind"] == "LAYERED":
            def stage(rel, tag):
                found = find_media(a.episode, rel)
                if not found:
                    print(f"WARN {s['id']}: {tag} not found: {rel}")
                    return None
                name = f"layers/{s['id']}_{tag}_{os.path.basename(found)}"
                os.makedirs(os.path.join(pub, "layers"), exist_ok=True)
                shutil.copy(found, os.path.join(pub, name))
                return name
            bg = stage(s.get("background"), "bg") if s.get("background") else None
            layers = []
            for i, L in enumerate(s.get("layers", [])):
                name = stage(L["src"], f"l{i}")
                if name:
                    layers.append(dict(L, src=name))
            if not bg and not layers:
                print(f"WARN {s['id']}: LAYERED shot with no background or layers found; skipped")
                continue
            cam = (s.get("camera") or "push-in").strip().lower().replace(" ", "-")
            if cam not in ("none", "push-in", "push-out", "pan-left", "pan-right", "drift", "shake"):
                cam = "push-in"
            fx = [f.strip().lower() for f in (s.get("fx") or "").split(",") if f.strip()]
            comp = "Layered"
            props = {"background": bg, "layers": layers, "camera": cam, "fx": fx, "palette": palette, "seed": s["id"]}
            for L in layers:
                if L.get("enter") in ("left", "right", "bottom", "top"):
                    local.append({"t": L.get("delay", 0.0), "type": "whoosh", "g": 0.5, "len": 0.6, "label": "layer enters"})
                elif L.get("enter") == "pop":
                    local.append({"t": L.get("delay", 0.0) + LAND, "type": "pop", "g": 0.5, "label": "layer pops in"})
            if "papers" in fx:
                local.append({"t": 0.2, "type": "paper", "g": 0.4, "label": "papers"})
        elif s.get("quote"):
            words = s["quote"].split()
            sched = {"words": word_schedule(words, 0.3, 0.12, d)}
            comp = "QuoteCard"
            props = {"quote": s["quote"], "speaker": s.get("speaker"), "source": s.get("source"),
                     "palette": palette, "schedule": sched}
            local = [{"t": 0.25, "type": "paper", "g": 0.5, "label": "quote card"}]
        elif s.get("text"):
            words = s["text"].split()
            sched = {"words": word_schedule(words, 0.12, 0.07, d)}
            comp = "TextCard"
            props = {"text": s["text"], "kicker": s.get("kicker"), "palette": palette, "schedule": sched}
            num = next((i for i, w in enumerate(words) if re.search(r"[0-9$€£¥%]", w)), None)
            # one sound as the card appears (its first visible change): a hit for a number card, else a pop
            local = [{"t": sched["words"][0], "type": "hit" if num is not None else "pop",
                      "g": 0.6 if num is not None else 0.5, "label": "number card" if num is not None else "card"}]
        else:
            print(f"WARN {s['id']}: TEXT shot with no Text:/Quote: line; skipped")
            continue
        props.update(frame, duration=round(d + 1.0 / a.fps, 3), font=font)
        for ev in local:
            ev = dict(ev, t=round(start + ev["t"], 3), label=f"{s['id']} {ev.get('label', '')}".strip())
            events.append(ev)
        out = os.path.join(out_dir, f"{s['id']}.mp4")
        h = digest({"c": comp, "p": props})
        stamp = out + ".sha"
        if only and s["id"] not in only:
            continue  # cues still cover every shot; only the render is limited
        if not a.force and os.path.exists(out) and os.path.exists(stamp) and open(stamp).read().strip() == h:
            skipped += 1
            continue
        before = os.path.getmtime(out) if os.path.exists(out) else None
        jobs.append({"id": s["id"], "composition": comp, "props": props, "out": os.path.abspath(out), "sha": h, "before": before})

    events.sort(key=lambda e: e["t"])
    with open(os.path.join(out_dir, "events.json"), "w", encoding="utf-8") as f:
        json.dump(events, f, ensure_ascii=False, indent=1)
    spec = {"publicDir": os.path.abspath(pub), "concurrency": None, "jobs": jobs}
    jobs_file = os.path.join(out_dir, "jobs.json")
    with open(jobs_file, "w", encoding="utf-8") as f:
        json.dump(spec, f, ensure_ascii=False, indent=1)
    print(f"{len(jobs)} to render, {skipped} unchanged, {len(events)} sound cues -> {os.path.join(out_dir, 'events.json')}")
    if a.dry_run or not jobs:
        return
    if not os.path.isdir(os.path.join(REMOTION, "node_modules")):
        sys.exit(f"error: run `npm install` once in {REMOTION}")
    r = subprocess.run(["node", "render.mjs", os.path.abspath(jobs_file)], cwd=REMOTION)
    for j in jobs:  # stamp only files this run actually wrote
        if os.path.exists(j["out"]) and os.path.getmtime(j["out"]) != j["before"]:
            with open(j["out"] + ".sha", "w") as f:
                f.write(j["sha"])
    if r.returncode:
        sys.exit(1)


if __name__ == "__main__":
    main()
