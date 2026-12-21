#!/usr/bin/env python3
"""Measure a cut for the Edit Critic: export spec, loudness, pacing (visual-change gaps),
frozen stretches, dead air, and contact sheets for viewing (frames every 2 s in the first
minute, every 10 s after) — sheets instead of single frames keep image tokens low.

Usage: cut_check.py VIDEO --out DIR [--timing 09-audio/timing.json] [--scene 0.10]
                   [--min-len 660] [--max-len 900] [--fps 24] [--json]
Writes DIR/cut_check.json, DIR/report.md, DIR/sheet-first-minute.png, DIR/sheet-rest-NN.png.
Exit 1 if any FAIL. Needs ffmpeg/ffprobe.
"""
import argparse, json, math, os, re, subprocess, sys

SPEC = {"width": 1920, "height": 1080, "vcodec": "h264", "pix_fmt": "yuv420p", "acodec": "aac", "sample_rate": 48000}


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def fmt(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def probe(v):
    r = sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v])
    return json.loads(r.stdout)


def scene_cuts(v, thr):
    # scdet gives scores per frame; lavfi 'select' with scene is slow but robust — use scdet
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", v, "-vf", f"scale=480:-1,scdet=threshold={thr*100:.1f}", "-an", "-f", "null", "-"])
    times = [float(m) for m in re.findall(r"lavfi\.scd\.time:\s*([\d.]+)", r.stderr)]
    return sorted(set(round(t, 2) for t in times))


def motion_changes(v):
    """Times where the picture starts or stops changing (freezedetect), used as 'visual change' too."""
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", v, "-vf", "scale=480:-1,freezedetect=n=0.003:d=1.0", "-an", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"freeze_start:\s*([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"freeze_end:\s*([\d.]+)", r.stderr)]
    durs = [float(x) for x in re.findall(r"freeze_duration:\s*([\d.]+)", r.stderr)]
    frozen = list(zip(starts, [s + d for s, d in zip(starts, durs)])) + ([(starts[-1], None)] if len(starts) > len(durs) else [])
    return frozen


def loudness(v):
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", v, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"])
    s = r.stderr[r.stderr.rfind("Summary:"):]
    get = lambda pat: float(m.group(1)) if (m := re.search(pat, s)) else None
    return {"integrated": get(r"I:\s*(-?[\d.]+) LUFS"), "lra": get(r"LRA:\s*(-?[\d.]+) LU"), "true_peak": get(r"Peak:\s*(-?[\d.]+) dBFS")}


def silences(v, db=-45, d=1.2):
    r = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", v, "-vn", "-af", f"silencedetect=noise={db}dB:d={d}", "-f", "null", "-"])
    st = [float(x) for x in re.findall(r"silence_start:\s*(-?[\d.]+)", r.stderr)]
    du = [float(x) for x in re.findall(r"silence_duration:\s*([\d.]+)", r.stderr)]
    return [(s, s + x) for s, x in zip(st, du)]


def sheets(v, out, duration):
    made = []
    fm = os.path.join(out, "sheet-first-minute.png")
    n1 = min(30, math.ceil(min(60, duration) / 2))
    sh(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", v, "-t", "60", "-vf",
        f"fps=1/2,scale=320:-1,drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5",
        "-frames:v", "1", fm])
    if os.path.exists(fm):
        made.append(fm)
    if duration > 60:
        rest = os.path.join(out, "sheet-rest-%02d.png")
        sh(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "60", "-i", v, "-vf",
            f"fps=1/10,scale=320:-1,drawtext=text='%{{eif\\:t+60\\:d}}s':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5",
            rest])
        i = 1
        while os.path.exists(rest % i):
            made.append(rest % i)
            i += 1
    return made


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--timing")
    ap.add_argument("--scene", type=float, default=0.10, help="scene-change threshold 0..1 (lower = more sensitive)")
    ap.add_argument("--min-len", type=float, default=660)
    ap.add_argument("--max-len", type=float, default=900)
    ap.add_argument("--fps", type=float, default=24)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    res = []
    add = lambda lvl, chk, msg: res.append({"level": lvl, "check": chk, "msg": msg})
    p = probe(a.video)
    v = next((s for s in p["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    duration = float(p["format"]["duration"])
    # spec
    if not v:
        add("FAIL", "spec", "no video stream")
    else:
        fr = v.get("avg_frame_rate", "0/1").split("/")
        fps = float(fr[0]) / float(fr[1]) if float(fr[1]) else 0
        for k, want, got in [("resolution", f"{SPEC['width']}x{SPEC['height']}", f"{v.get('width')}x{v.get('height')}"),
                             ("video codec", SPEC["vcodec"], v.get("codec_name")), ("pixel format", SPEC["pix_fmt"], v.get("pix_fmt"))]:
            add("PASS" if want == got else "FAIL", "spec", f"{k} {got}" + ("" if want == got else f" (want {want})"))
        add("PASS" if abs(fps - a.fps) < 0.05 else "FAIL", "spec", f"fps {fps:.3f}" + ("" if abs(fps - a.fps) < 0.05 else f" (want {a.fps})"))
    if not au:
        add("FAIL", "spec", "no audio stream")
    else:
        ok = au.get("codec_name") == SPEC["acodec"] and int(au.get("sample_rate", 0)) == SPEC["sample_rate"]
        add("PASS" if ok else "FAIL", "spec", f"audio {au.get('codec_name')} {au.get('sample_rate')} Hz {au.get('channels')} ch")
    fast = sh(["ffprobe", "-v", "trace", "-i", a.video]).stderr
    moov, mdat = fast.find("type:'moov'"), fast.find("type:'mdat'")
    if moov != -1 and mdat != -1:
        add("PASS" if moov < mdat else "WARN", "spec", "faststart" if moov < mdat else "moov atom after mdat (no +faststart)")
    lenok = a.min_len <= duration <= a.max_len
    add("PASS" if lenok else "FAIL", "length", f"{fmt(duration)}" + ("" if lenok else f" (want {fmt(a.min_len)}–{fmt(a.max_len)})"))
    # loudness
    L = loudness(a.video) if au else {}
    if L.get("integrated") is not None:
        i_ok = abs(L["integrated"] + 14) <= 1.0
        add("PASS" if i_ok else "FAIL", "loudness", f"integrated {L['integrated']} LUFS (target -14 ±1)")
        tp_ok = L["true_peak"] is not None and L["true_peak"] <= -1.0
        add("PASS" if tp_ok else "FAIL", "loudness", f"true peak {L['true_peak']} dBTP (≤ -1.0)")
    # pacing
    cuts = scene_cuts(a.video, a.scene)
    frozen = motion_changes(a.video)
    changes = sorted(set([0.0] + cuts + [round(s, 2) for s, e in frozen] + [round(e, 2) for s, e in frozen if e]))
    changes.append(duration)
    gaps = []
    for s, e in zip(changes, changes[1:]):
        limit = 5.0 if s < 60 else 8.0
        if e - s > limit + 0.25:
            # a moving (not frozen) stretch with no hard cut is a candidate, frozen is a definite fail
            fz = any(fs <= s + 0.5 and (fe is None or fe >= e - 0.5) for fs, fe in frozen)
            gaps.append({"start": s, "end": e, "len": round(e - s, 2), "limit": limit, "frozen": fz})
    for g in gaps:
        lvl = "FAIL" if g["frozen"] or g["start"] < 60 else "WARN"
        add(lvl, "pacing", f"{fmt(g['start'])}–{fmt(g['end'])}: {g['len']} s without a detected visual change (limit {g['limit']:.0f} s)"
            + (" — frozen picture" if g["frozen"] else " — check the sheet: a camera move may count"))
    if not gaps:
        add("PASS", "pacing", f"{len(cuts)} cuts; no gap over the limit")
    first_min = [c for c in cuts if c < 60]
    # dead air
    sil = silences(a.video) if au else []
    for s, e in sil:
        if s > 0.5 and e < duration - 0.5:
            add("WARN" if e - s < 2.5 else "FAIL", "dead air", f"{fmt(s)}–{fmt(e)} ({e - s:.1f} s silence)")
    # timing landmarks
    marks = {}
    if a.timing and os.path.exists(a.timing):
        tm = json.load(open(a.timing, encoding="utf-8"))
        for b in tm["blocks"]:
            for t in b.get("tags", []):
                marks.setdefault(t, []).append(round(b["start"], 1))
        pr = marks.get("promise", [])
        add("PASS" if pr and pr[0] <= 60 else "FAIL", "promise", f"promise block starts at {fmt(pr[0])}" if pr else "no promise block in timing.json")
        for target in (180, 360):
            if duration < target + 60:
                continue
            hit = [t for t in marks.get("reengage", []) if abs(t - target) <= 30]
            add("PASS" if hit else "FAIL", "reengage", f"turn near {fmt(target)}" + (f" at {fmt(hit[0])}" if hit else " missing"))
        ad = abs(tm["duration"] - duration)
        if ad > 1.0:
            add("WARN", "sync", f"video {duration:.1f}s vs narration {tm['duration']:.1f}s — check timing.json is current")
    sh_files = sheets(a.video, a.out, duration)
    out = {"video": a.video, "duration": round(duration, 2), "loudness": L, "cuts": len(cuts), "cuts_first_minute": len(first_min),
           "gaps": gaps, "silences": sil, "landmarks": marks, "sheets": sh_files, "results": res,
           "verdict": "FAIL" if any(r["level"] == "FAIL" for r in res) else "PASS"}
    json.dump(out, open(os.path.join(a.out, "cut_check.json"), "w"), indent=2)
    lines = [f"# cut_check: {out['verdict']} — {fmt(duration)}, {len(cuts)} cuts ({len(first_min)} in the first minute)", ""]
    for lvl in ("FAIL", "WARN", "PASS"):
        lines += [f"- {lvl} [{r['check']}] {r['msg']}" for r in res if r["level"] == lvl]
    lines += ["", "Contact sheets: " + ", ".join(os.path.basename(s) for s in sh_files)]
    open(os.path.join(a.out, "report.md"), "w").write("\n".join(lines) + "\n")
    print(json.dumps(out, indent=2) if a.json else "\n".join(lines))
    sys.exit(1 if out["verdict"] == "FAIL" else 0)


if __name__ == "__main__":
    main()
