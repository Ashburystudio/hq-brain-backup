#!/usr/bin/env python3
"""Build a rough cut from the shot list, the narration timing and the generated media.

Each script block's time span (from 09-audio/timing.json: block start → next block start)
is shared between that block's shots in proportion to their planned durations.
  ANIMATED / WOW / PHOTOREAL with a clip → 08-clips/S###_final.mp4, trimmed (last frame held if short)
  STILL (or any shot with only a keyframe) → 07-keyframes/S###_final.png with a slow push-in
  LIBRARY → the reusable clip named on its  Clip:  line (library/clips/...), looped if the line ends "| loop"
  LAYERED → 10-edit/motion/S###.mp4 (Remotion: background + moving cut-out layers); until rendered, its background with a push-in
  MAP / TEXT → 10-edit/motion/S###.mp4 when render_motion.py has rendered it (Remotion animation);
               otherwise MAP uses 07-keyframes/map/state-NN.png with a gentle push-in and TEXT a plain card
               with the shot's  Text: "..."  line, palette from --bg/--fg
Missing media becomes a labelled grey slate, so the cut always builds and gaps are visible.

Usage: assemble.py EPISODE_DIR [--shotlist 06-shotlist.md] [--timing 09-audio/timing.json]
                   [--audio 09-audio/mix.wav] [--out 10-edit/rough-v1.mp4] [--fps 24]
                   [--bg "#F4EFE6"] [--fg "#1E1E24"] [--font PATH] [--keep-segments]
Writes OUT and OUT_edl.csv (shot, block, start, duration, source, kind). Needs ffmpeg/ffprobe.
"""
import argparse, csv, json, os, re, shutil, subprocess, sys, tempfile

SHOT = re.compile(r"^###\s+(S\d+)\s+·\s+(B\d+)\s+·\s+[\d:.]+[–-][\d:.]+\s+·\s+([\d.]+)\s*s\s+·\s+(.+)$")
W, H = 1920, 1080


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffmpeg failed:\n" + " ".join(cmd) + "\n" + r.stderr[-2000:])


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def parse_shots(path):
    shots, cur = [], None
    for line in open(path, encoding="utf-8"):
        m = SHOT.match(line.strip())
        if m:
            kind = m.group(4).strip()
            cur = {"id": m.group(1), "block": m.group(2), "planned": float(m.group(3)), "kind": kind.split()[0].upper(),
                   "state": (re.search(r"state-\d+", kind) or [None])[0], "text": None}
            shots.append(cur)
        elif cur:
            low = line.strip().lower()
            for field in ("text", "quote", "speaker", "source", "kicker", "background", "camera", "fx", "clip"):
                if low.startswith(field + ":"):
                    cur[field] = line.split(":", 1)[1].strip().strip('"“”')
            if low.startswith("layer:"):
                cur.setdefault("layers", []).append(parse_layer(line.split(":", 1)[1]))
    return shots


def parse_layer(spec):
    """'07-keyframes/S020_exec.png | depth 0.8 | x 0.35 | y 0.95 | h 0.7 | enter left | idle sway | delay 0.4 | flip'"""
    parts = [p.strip() for p in spec.split("|")]
    L = {"src": parts[0].strip('"“”')}
    for p in parts[1:]:
        k, _, v = p.partition(" ")
        k, v = k.lower(), v.strip()
        if k in ("depth", "x", "y", "h", "delay"):
            try:
                L[k] = float(v)
            except ValueError:
                print(f"WARN layer {L['src']}: bad number for {k}: {v}")
        elif k in ("enter", "idle"):
            L[k] = v.lower()
        elif k == "flip":
            L["flip"] = True
    return L


def find_media(episode, rel):
    """A path in the shot list: relative to the episode folder, or to the channel folder (library/...)."""
    if not rel:
        return None
    rel = rel.split("|")[0].strip()
    for c in (rel, os.path.join(episode, rel), os.path.join(episode, "..", "..", rel)):
        if os.path.exists(c):
            return os.path.normpath(c)
    return None


def textfile(tmp, name, text):
    """drawtext reads the text from a file with expansion off, so %, :, ' and quotes are safe."""
    p = os.path.join(tmp, name + ".txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p.replace("\\", "/").replace(":", "\\:")


def build_plan(episode, shots, timing_rel="09-audio/timing.json", audio_rel="09-audio/mix.wav"):
    """[(shot, start, duration)] on the narration timeline, plus the audio path. Shared with render_motion.py."""
    E = lambda p: os.path.join(episode, p)
    timing = json.load(open(E(timing_rel), encoding="utf-8"))
    blocks = timing["blocks"]
    total = timing["duration"]
    audio = E(audio_rel) if os.path.exists(E(audio_rel)) else E(os.path.join(os.path.dirname(timing_rel), timing["narration"]))
    if os.path.exists(audio):
        total = max(total, dur(audio))
    spans = {}
    for i, b in enumerate(blocks):
        start = 0.0 if i == 0 else b["start"]
        end = blocks[i + 1]["start"] if i + 1 < len(blocks) else total
        spans[b["block"]] = (start, end)
    by_block = {}
    for s in shots:
        by_block.setdefault(s["block"], []).append(s)
    unknown = [b for b in by_block if b not in spans]
    if unknown:
        print("WARN shots reference blocks not in timing.json: " + ", ".join(unknown))
    no_shots = [b for b in spans if b not in by_block]
    if no_shots:
        print("WARN blocks with no shots (screen will show the previous segment's gap as slate): " + ", ".join(no_shots))
    plan = []
    for b in [x["block"] for x in blocks]:
        st, en = spans[b]
        lst = by_block.get(b) or [{"id": f"GAP-{b}", "block": b, "planned": 1, "kind": "GAP", "state": None, "text": None}]
        tot = sum(s["planned"] for s in lst) or 1
        t = st
        for j, s in enumerate(lst):
            d = (en - st) * s["planned"] / tot
            if j == len(lst) - 1:
                d = en - t
            plan.append((s, round(t, 3), round(d, 3)))
            t += d
    return plan, audio


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--shotlist", default="06-shotlist.md")
    ap.add_argument("--timing", default="09-audio/timing.json")
    ap.add_argument("--audio", default="09-audio/mix.wav")
    ap.add_argument("--out", default="10-edit/rough-v1.mp4")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--bg", default="#F4EFE6")
    ap.add_argument("--fg", default="#1E1E24")
    ap.add_argument("--font", default="")
    ap.add_argument("--keep-segments", action="store_true")
    a = ap.parse_args()
    E = lambda p: os.path.join(a.episode, p)
    shots = parse_shots(E(a.shotlist))
    if not shots:
        sys.exit("error: no shots parsed — headers must look like '### S001 · B01 · 00:00.0–00:03.5 · 3.5 s · ANIMATED'")
    plan, audio = build_plan(a.episode, shots, a.timing, a.audio)
    tmp = tempfile.mkdtemp(prefix="assemble_")
    fontopt = f":fontfile='{a.font}'" if a.font else ""
    segs, edl = [], []
    base = f"fps={a.fps},format=yuv420p,setsar=1"
    for i, (s, start, d) in enumerate(plan):
        if d <= 0.04:
            continue
        seg = os.path.join(tmp, f"{i:04d}.mp4")
        clip = E(f"08-clips/{s['id']}_final.mp4")
        key = E(f"07-keyframes/{s['id']}_final.png")
        mapimg = E(f"07-keyframes/map/{s['state']}.png") if s["state"] else None
        frames = max(1, round(d * a.fps))
        common = ["-t", f"{d:.3f}", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", str(a.fps), seg]
        motion = E(f"10-edit/motion/{s['id']}.mp4")
        if s["kind"] in ("MAP", "TEXT", "LAYERED") and os.path.exists(motion):
            clip = motion
        lib = find_media(a.episode, s.get("clip")) if s["kind"] == "LIBRARY" else None
        if lib:
            src, kind = lib, "library"
            loop = "loop" in (s.get("clip") or "").lower()
            pad = 0.0 if loop else max(0.0, d - dur(lib)) + 0.1
            vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},tpad=stop_mode=clone:stop_duration={pad:.3f},{base}"
            run(["ffmpeg", "-y"] + (["-stream_loop", "-1"] if loop else []) + ["-i", lib, "-vf", vf] + common)
        elif (s["kind"] in ("ANIMATED", "WOW", "PHOTOREAL") or clip == motion) and os.path.exists(clip):
            src, kind = clip, ("motion" if clip == motion else "clip")
            pad = max(0.0, d - dur(clip)) + 0.1
            vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},tpad=stop_mode=clone:stop_duration={pad:.3f},{base}"
            run(["ffmpeg", "-y", "-i", clip, "-vf", vf] + common)
        elif s["kind"] == "MAP" and mapimg and os.path.exists(mapimg):
            src, kind = mapimg, "map"
            vf = (f"scale={W*2}:{H*2},zoompan=z='1+0.04*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d={frames}:s={W}x{H}:fps={a.fps},{base}")
            run(["ffmpeg", "-y", "-loop", "1", "-i", mapimg, "-vf", vf] + common)
        elif s["kind"] == "TEXT" and (s.get("text") or s.get("quote")):
            src, kind = "text", "text"
            vf = (f"drawtext=textfile='{textfile(tmp, s['id'], s.get('text') or s.get('quote'))}':expansion=none{fontopt}:fontcolor={a.fg}:fontsize=84:x=(w-text_w)/2:y=(h-text_h)/2,{base}")
            run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c={a.bg}:s={W}x{H}:r={a.fps}", "-vf", vf] + common)
        elif os.path.exists(key) or (s["kind"] == "LAYERED" and find_media(a.episode, s.get("background"))):
            if not os.path.exists(key):
                key = find_media(a.episode, s.get("background"))
                print(f"WARN {s['id']}: LAYERED shot not rendered yet; using its background with a push-in (run render_motion.py)")
            src, kind = key, "still"
            vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                  f"zoompan=z='1+0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d={frames}:s={W}x{H}:fps={a.fps},{base}")
            run(["ffmpeg", "-y", "-loop", "1", "-i", key, "-vf", vf] + common)
        else:
            src, kind = "MISSING", "slate"
            vf = f"drawtext=textfile='{textfile(tmp, s['id'], s['id'] + ' ' + s['kind'] + ' - missing media')}':expansion=none{fontopt}:fontcolor=white:fontsize=56:x=(w-text_w)/2:y=(h-text_h)/2,{base}"
            run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x555555:s={W}x{H}:r={a.fps}", "-vf", vf] + common)
        segs.append(seg)
        edl.append([s["id"], s["block"], f"{start:.3f}", f"{d:.3f}", os.path.relpath(src, a.episode) if os.path.exists(src) else src, kind])
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        for sp in segs:
            f.write(f"file '{sp}'\n")
    out = E(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    video_only = os.path.join(tmp, "video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video_only])
    if os.path.exists(audio):
        run(["ffmpeg", "-y", "-i", video_only, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out])
    else:
        print("WARN no audio found; rough cut is silent")
        shutil.copy(video_only, out)
    with open(out.rsplit(".", 1)[0] + "_edl.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["shot", "block", "start", "duration", "source", "kind"])
        w.writerows(edl)
    if not a.keep_segments:
        shutil.rmtree(tmp, ignore_errors=True)
    missing = [r[0] for r in edl if r[5] == "slate"]
    print(f"wrote {out} ({dur(out):.2f} s, {len(edl)} shots)" + (f"; MISSING media: {', '.join(missing)}" if missing else ""))


if __name__ == "__main__":
    main()
