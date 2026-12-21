#!/usr/bin/env python3
"""Join per-block narration files (B01.wav, B02.wav …) into narration.wav with exact pauses,
and write timing.json with each block's start/end in the joined file.

Usage: build_narration.py SCRIPT.md NARRATION_DIR --out AUDIO_DIR [--gap 0.35] [--beat-gap 0.7] [--lead 0.0]
Block order and beat tags come from the script headers ('## B01 [00:00] NAME | tags: ...').
Block audio may be .wav, .mp3, .m4a or .flac. Needs ffmpeg + ffprobe. Exit 1 if a block is missing.
"""
import argparse, json, os, re, subprocess, sys

HEADER = re.compile(r"^##\s+(B\d+)\s+\[(\d+):(\d{2})\]\s+(.*?)\s*(?:\|\s*tags:\s*(.*))?$")
BEAT_TAGS = {"reengage", "board", "move", "ending", "your-turn", "wow"}
EXTS = (".wav", ".mp3", ".m4a", ".flac")


def blocks_from(script):
    out = []
    with open(script, encoding="utf-8") as f:
        for line in f:
            m = HEADER.match(line.strip())
            if m:
                tags = {t.strip().lower() for t in (m.group(5) or "").split(",") if t.strip()}
                out.append({"id": m.group(1), "name": m.group(4), "tags": sorted(tags)})
    return out


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("narration_dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--gap", type=float, default=0.35)
    ap.add_argument("--beat-gap", type=float, default=0.7)
    ap.add_argument("--lead", type=float, default=0.0, help="silence before the first block")
    a = ap.parse_args()
    blocks = blocks_from(a.script)
    if not blocks:
        sys.exit("error: no blocks found in script")
    files, missing = [], []
    for b in blocks:
        f = next((os.path.join(a.narration_dir, b["id"] + e) for e in EXTS
                  if os.path.exists(os.path.join(a.narration_dir, b["id"] + e))), None)
        (files.append(f) if f else missing.append(b["id"]))
    if missing:
        print("error: missing narration for " + ", ".join(missing))
        sys.exit(1)
    os.makedirs(a.out, exist_ok=True)
    inputs, filters, labels, timing = [], [], [], []
    t = a.lead
    n = 0
    if a.lead > 0:
        filters.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={a.lead}[s{n}]"); labels.append(f"[s{n}]"); n += 1
    for i, (b, f) in enumerate(zip(blocks, files)):
        if i > 0:
            g = a.beat_gap if set(b["tags"]) & BEAT_TAGS else a.gap
            filters.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={g}[s{n}]"); labels.append(f"[s{n}]"); n += 1
            t += g
        d = duration(f)
        inputs += ["-i", f]
        filters.append(f"[{i}:a]aresample=48000,aformat=sample_fmts=s32:channel_layouts=stereo[a{i}]")
        labels.append(f"[a{i}]")
        timing.append({"block": b["id"], "name": b["name"], "tags": b["tags"], "start": round(t, 3),
                       "end": round(t + d, 3), "file": os.path.relpath(f, a.out)})
        t += d
    # silence segments get the same sample format as the speech before concat
    filt = ";".join(x.replace(",atrim", ",aformat=sample_fmts=s32:channel_layouts=stereo,atrim")
                    if x.startswith("anullsrc") else x for x in filters)
    filt += ";" + "".join(labels) + f"concat=n={len(labels)}:v=0:a=1[out]"
    out_wav = os.path.join(a.out, "narration.wav")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + ["-filter_complex", filt, "-map", "[out]",
                                                                              "-c:a", "pcm_s24le", out_wav]
    subprocess.run(cmd, check=True)
    total = duration(out_wav)
    with open(os.path.join(a.out, "timing.json"), "w", encoding="utf-8") as f:
        json.dump({"narration": "narration.wav", "duration": round(total, 3), "blocks": timing}, f, indent=2, ensure_ascii=False)
    print(f"wrote {out_wav} ({total:.2f} s, {len(timing)} blocks) and timing.json")
    drift = abs(total - t)
    if drift > 0.25:
        print(f"WARN joined length {total:.2f}s differs from planned {t:.2f}s by {drift:.2f}s")


if __name__ == "__main__":
    main()
