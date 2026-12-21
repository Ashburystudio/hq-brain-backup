#!/usr/bin/env python3
"""Cut one vertical Short (1080x1920) from a finished episode, with Whisper-timed burned-in captions.

For the range IN..OUT of the episode it:
  1. finds the shots in that range (from the cut's EDL);
  2. with --vertical, renders 9:16 versions of the MAP/TEXT shots in range (render_motion.py into
     12-shorts/motion-vertical, using 06-powermap-vertical.json for maps) and shows them full-frame;
     every other shot is shown as 16:9 footage over a blurred fill (stack) or cropped (--mode crop);
  3. burns captions from words.json (whisper_words.py: Whisper timing, script spelling), 1-3 words at a
     time, active word in the accent colour, inside the safe box; plus the hook line for the first seconds;
  4. adds audio (--audio: the Short's own re-mix; otherwise the episode mix for the range) and writes
     12-shorts/NAME.mp4 and NAME.srt.

Usage: render_short.py EPISODE_DIR --in 312.0 --out 355.5 --name short1_slug --hook "He bought 74% in secret"
         [--vertical] [--mode stack|crop] [--focus 0.5] [--fps 30] [--audio 12-shorts/short1_mix.wav]
         [--source 10-edit/final.mp4] [--edl 10-edit/rough-vN_edl.csv] [--words 10-edit/words.json]
         [--font bible/fonts/X.ttf] [--accent HEX]
Needs ffmpeg, Node 18+ and `npm install` once in edit-and-finish/remotion.
"""
import argparse, csv, glob, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EDIT = os.path.normpath(os.path.join(HERE, "..", "..", "edit-and-finish"))
REMOTION = os.path.join(EDIT, "remotion")
sys.path.insert(0, os.path.join(EDIT, "scripts"))
from make_srt import cues_from_words, ts  # noqa: E402


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit("command failed:\n" + " ".join(cmd) + "\n" + (r.stderr or r.stdout)[-1500:])
    return r


def latest(pattern):
    files = sorted(glob.glob(pattern), key=lambda p: [int(x) for x in re.findall(r"\d+", os.path.basename(p))] or [0])
    return files[-1] if files else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--in", dest="t_in", type=float, required=True)
    ap.add_argument("--out", dest="t_out", type=float, required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--hook", default="")
    ap.add_argument("--hook-until", type=float, default=2.5)
    ap.add_argument("--vertical", action="store_true")
    ap.add_argument("--mode", default="stack", choices=["stack", "crop"])
    ap.add_argument("--focus", type=float, default=0.5)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--audio")
    ap.add_argument("--source")
    ap.add_argument("--edl")
    ap.add_argument("--words", default="10-edit/words.json")
    ap.add_argument("--font", default="")
    ap.add_argument("--accent")
    a = ap.parse_args()
    E = lambda p: os.path.join(a.episode, p)
    t0, t1 = a.t_in, a.t_out
    length = t1 - t0
    if length <= 0:
        sys.exit("error: --out must be after --in")
    if not 20 <= length <= 60:
        print(f"WARN Short is {length:.1f} s; target is 20-60 s")
    if a.hook and len(a.hook.split()) > 7:
        print("WARN hook line is longer than 7 words")

    source = E(a.source) if a.source else (E("10-edit/final.mp4") if os.path.exists(E("10-edit/final.mp4")) else latest(E("10-edit/rough-v*.mp4")))
    edl = E(a.edl) if a.edl else latest(E("10-edit/rough-v*_edl.csv"))
    if not source or not os.path.exists(source):
        sys.exit("error: no source video (10-edit/final.mp4 or a rough cut)")
    if not os.path.exists(E(a.words)):
        sys.exit(f"error: {a.words} missing; run edit-and-finish/scripts/whisper_words.py first")
    shots = list(csv.DictReader(open(edl, encoding="utf-8"))) if edl and os.path.exists(edl) else []
    for s in shots:
        s["start"], s["duration"] = float(s["start"]), float(s["duration"])
    inside = [s for s in shots if s["start"] < t1 and s["start"] + s["duration"] > t0]

    work = E(f"12-shorts/work/{a.name}")
    pub = os.path.join(work, "public")
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(pub, exist_ok=True)
    vdir = E("12-shorts/motion-vertical")

    if a.vertical:
        want = [s["shot"] for s in inside if s["kind"] in ("motion", "map", "text")]
        if want:
            cmd = [sys.executable, os.path.join(EDIT, "scripts", "render_motion.py"), a.episode, "--out-dir", "12-shorts/motion-vertical",
                   "--width", "1080", "--height", "1920", "--fps", str(a.fps), "--only", ",".join(want)]
            if os.path.exists(E("06-powermap-vertical.json")):
                cmd += ["--map", "06-powermap-vertical.json"]
            else:
                print("WARN no 06-powermap-vertical.json: map shots stay 16:9 (stacked); text cards go vertical")
                cmd += ["--map", "06-powermap-vertical.json"]
            if a.font:
                cmd += ["--font", a.font]
            r = subprocess.run(cmd, text=True)
            if r.returncode:
                print("WARN some vertical renders failed; those shots stay stacked")

    # segments on the Short's own timeline
    segs = []
    if inside:
        for s in inside:
            a0, a1 = max(t0, s["start"]), min(t1, s["start"] + s["duration"])
            vert = os.path.join(vdir, f"{s['shot']}.mp4")
            if a.vertical and os.path.exists(vert):
                segs.append({"src": vert, "offset": a0 - s["start"], "from": a0 - t0, "to": a1 - t0, "fit": "full"})
            elif segs and segs[-1]["fit"] == a.mode and segs[-1]["src"] == source:
                segs[-1]["to"] = a1 - t0
            else:
                segs.append({"src": source, "offset": a0, "from": a0 - t0, "to": a1 - t0, "fit": a.mode})
    else:
        segs = [{"src": source, "offset": t0, "from": 0.0, "to": length, "fit": a.mode}]
    segments = []
    for i, sg in enumerate(segs):
        name = f"seg{i:02d}.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{sg['offset']:.3f}", "-i", sg["src"], "-t", f"{sg['to'] - sg['from']:.3f}",
             "-an", "-r", str(a.fps), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", os.path.join(pub, name)])
        segments.append({"video": name, "from": round(sg["from"], 3), "to": round(sg["to"], 3), "fit": sg["fit"]})

    words = [dict(w, start=round(w["start"] - t0, 3), end=round(w["end"] - t0, 3))
             for w in json.load(open(E(a.words), encoding="utf-8"))["words"] if w["start"] >= t0 - 0.05 and w["end"] <= t1 + 0.05]
    if not words:
        print("WARN no narration words in this range: the Short has no captions")

    palette, font = {}, ""
    mp = E("06-powermap.json")
    if os.path.exists(mp):
        palette = json.load(open(mp, encoding="utf-8")).get("palette", {})
    if a.accent:
        palette["accent"] = a.accent
    if a.font:
        font = "font" + os.path.splitext(a.font)[1].lower()
        shutil.copy(a.font if os.path.exists(a.font) else E(a.font), os.path.join(pub, font))

    props = {"duration": round(length, 3), "fps": a.fps, "width": 1080, "height": 1920, "segments": segments,
             "words": [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in words],
             "hook": a.hook or None, "hookUntil": a.hook_until, "mode": a.mode, "focus": a.focus, "palette": palette, "font": font}
    video = os.path.abspath(os.path.join(work, "video.mp4"))
    jobs = os.path.join(work, "jobs.json")
    json.dump({"publicDir": os.path.abspath(pub), "jobs": [{"id": a.name, "composition": "ShortFrame", "props": props, "out": video}]},
              open(jobs, "w", encoding="utf-8"), ensure_ascii=False)
    if not os.path.isdir(os.path.join(REMOTION, "node_modules")):
        sys.exit(f"error: run `npm install` once in {REMOTION}")
    r = subprocess.run(["node", "render.mjs", os.path.abspath(jobs)], cwd=REMOTION)
    if r.returncode or not os.path.exists(video):
        sys.exit("error: Short render failed")

    out = E(f"12-shorts/{a.name}.mp4")
    if a.audio:
        audio_in = ["-i", E(a.audio) if not os.path.exists(a.audio) else a.audio]
    else:
        print("NOTE using the episode mix for this range; sound-recipe section 6 re-mixes Shorts (music from frame one)")
        audio_in = ["-ss", f"{t0:.3f}", "-t", f"{length:.3f}", "-i", source]
    run(["ffmpeg", "-y", "-v", "error", "-i", video] + audio_in +
        ["-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-af", "afade=t=in:d=0.02", "-shortest", "-movflags", "+faststart", out])
    cues = cues_from_words(words, 21, 3.0) if words else []
    with open(E(f"12-shorts/{a.name}.srt"), "w", encoding="utf-8") as f:
        for i, (st, en, tx) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(st)} --> {ts(en - 0.001)}\n{tx}\n\n")
    full = sum(1 for s in segments if s["fit"] == "full")
    print(f"wrote {out} ({length:.1f} s, {len(segments)} segments, {full} vertical) and {a.name}.srt ({len(cues)} cues)")


if __name__ == "__main__":
    main()
