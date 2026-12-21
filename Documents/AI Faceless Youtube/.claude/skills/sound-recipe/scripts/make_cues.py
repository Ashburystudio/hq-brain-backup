#!/usr/bin/env python3
"""One sound-cue list for the whole episode, in Real SFX's typed-cue format.

Sources, merged on the episode timeline:
  10-edit/motion/events.json  - from render_motion.py: nodes appearing, lines drawing, cards landing
  09-audio/timing.json tags   - reengage -> hit at the block start; wow -> riser into the block + hit; move -> whoosh
  --extra FILE                - hand-written cues [{"t": 12.3, "type": "camera"}], e.g. from the shot list

Then thins it: no two cues closer than --min-gap (the stronger one wins), so sounds never stack.
Writes 09-audio/sfx-events.json for Real SFX:  from_cues.py EP/09-audio/sfx-events.json --video ROUGH.mp4 ...

Usage: make_cues.py EPISODE_DIR [--min-gap 0.15] [--extra cues.json] [--out 09-audio/sfx-events.json]
"""
import argparse, json, os

PRIORITY = {"hit": 5, "thump": 5, "riser": 5, "drop": 5, "whoosh": 4, "wipe": 4, "coins": 3, "camera": 3,
            "paper": 3, "chime": 3, "key": 2, "tick": 2, "click": 2, "pop": 1}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--timing", default="09-audio/timing.json")
    ap.add_argument("--motion", default="10-edit/motion/events.json")
    ap.add_argument("--extra")
    ap.add_argument("--min-gap", type=float, default=0.15)
    ap.add_argument("--out", default="09-audio/sfx-events.json")
    a = ap.parse_args()
    E = lambda p: os.path.join(a.episode, p)

    cues = []
    if os.path.exists(E(a.motion)):
        cues += json.load(open(E(a.motion), encoding="utf-8"))
    else:
        print(f"WARN no {a.motion} (run render_motion.py first); using script beats only")
    tm = json.load(open(E(a.timing), encoding="utf-8"))
    for b in tm["blocks"]:
        tags, t0 = set(b.get("tags", [])), float(b["start"])
        if "wow" in tags:
            cues.append({"t": round(max(0.0, t0 - 1.6), 3), "type": "riser", "len": 1.6, "g": 0.8, "label": f"{b['block']} wow build"})
            cues.append({"t": round(t0, 3), "type": "hit", "g": 1.0, "label": f"{b['block']} wow"})
        elif "reengage" in tags:
            cues.append({"t": round(t0, 3), "type": "hit", "g": 0.8, "label": f"{b['block']} re-engagement"})
        elif "move" in tags:
            cues.append({"t": round(t0, 3), "type": "whoosh", "len": 0.7, "g": 0.8, "label": f"{b['block']} the move"})
    if a.extra:
        cues += json.load(open(a.extra, encoding="utf-8"))

    cues.sort(key=lambda c: c["t"])
    kept, dropped = [], 0
    for c in cues:
        if kept and c["t"] - kept[-1]["t"] < a.min_gap:
            dropped += 1
            if PRIORITY.get(c["type"], 2) > PRIORITY.get(kept[-1]["type"], 2):
                kept[-1] = c
            continue
        kept.append(c)
    os.makedirs(os.path.dirname(E(a.out)), exist_ok=True)
    with open(E(a.out), "w", encoding="utf-8") as f:
        json.dump(kept, f, ensure_ascii=False, indent=1)
    dur = float(tm.get("duration") or (kept[-1]["t"] if kept else 0)) or 1
    kinds = {}
    for c in kept:
        kinds[c["type"]] = kinds.get(c["type"], 0) + 1
    print(f"wrote {E(a.out)}: {len(kept)} cues ({dropped} merged), {len(kept) / dur * 60:.0f} per minute; "
          + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))


if __name__ == "__main__":
    main()
