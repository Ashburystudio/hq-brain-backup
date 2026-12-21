#!/usr/bin/env python3
"""Find retention dips and spikes and map them to the exact narration line and shot.

Input retention CSV: two columns — time and audience retention %. Time may be seconds,
mm:ss, or a fraction/percent of the video (0–1 or 0–100, give --length). Header row optional.
YouTube Studio retention data can be exported or transcribed from the graph by hand.

Usage: retention_dips.py RETENTION.csv --srt 10-edit/captions.srt [--edl 10-edit/rough-vN_edl.csv]
                         [--length SECONDS] [--window 10] [--json]
"""
import argparse, csv, json, re, statistics, sys


def to_sec(v, length):
    v = v.strip()
    if ":" in v:
        parts = [float(p) for p in v.split(":")]
        s = 0
        for p in parts:
            s = s * 60 + p
        return s
    x = float(v.rstrip("%"))
    return x


def load(path, length):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.reader(f):
            if len(r) < 2:
                continue
            try:
                t, p = to_sec(r[0], length), float(r[1].strip().rstrip("%"))
            except ValueError:
                continue  # header
            rows.append([t, p])
    if not rows:
        sys.exit("error: no numeric rows in retention CSV")
    mx = max(t for t, _ in rows)
    if length and mx <= 1.0001:
        rows = [[t * length, p] for t, p in rows]
    elif length and mx <= 100.0001 and mx < length * 0.5:
        rows = [[t / 100 * length, p] for t, p in rows]
    rows.sort()
    return rows


def srt(path):
    cues, block = [], []
    for line in open(path, encoding="utf-8-sig").read().splitlines() + [""]:
        if line.strip():
            block.append(line)
            continue
        if len(block) >= 3 and "-->" in block[1]:
            a, b = [x.strip() for x in block[1].split("-->")]
            ts = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
            cues.append((ts(a), ts(b), " ".join(block[2:])))
        block = []
    return cues


def edl(path):
    out = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            st, d = float(r["start"]), float(r["duration"])
            out.append((st, st + d, r["shot"], r.get("kind", "")))
    return out


def at(items, t):
    for s, e, *rest in items:
        if s <= t < e:
            return rest
    best = min(items, key=lambda x: min(abs(x[0] - t), abs(x[1] - t)), default=None)
    return best[2:] if best else None


def interp(rows, t):
    for (t0, p0), (t1, p1) in zip(rows, rows[1:]):
        if t0 <= t <= t1:
            return p0 + (p1 - p0) * ((t - t0) / (t1 - t0) if t1 > t0 else 0)
    return rows[-1][1] if t > rows[-1][0] else rows[0][1]


def fmt(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("retention")
    ap.add_argument("--srt", required=True)
    ap.add_argument("--edl")
    ap.add_argument("--length", type=float)
    ap.add_argument("--window", type=float, default=10)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rows = load(a.retention, a.length)
    cues = srt(a.srt)
    shots = edl(a.edl) if a.edl else []
    end = rows[-1][0]
    W = a.window
    drops = []
    t = 30.0
    while t + W <= end:
        drops.append((t, interp(rows, t) - interp(rows, t + W)))
        t += W / 2
    base = statistics.median([d for _, d in drops]) if drops else 0
    events = []
    for t0, d in drops:
        if d > max(1.5, 2 * base):
            events.append({"type": "dip", "start": t0, "end": t0 + W, "drop_pp": round(d, 1)})
        elif d < -0.5:
            events.append({"type": "spike", "start": t0, "end": t0 + W, "drop_pp": round(d, 1)})
    merged = []
    for e in events:
        if merged and merged[-1]["type"] == e["type"] and e["start"] <= merged[-1]["end"]:
            merged[-1]["end"] = e["end"]
            merged[-1]["drop_pp"] = round(interp(rows, merged[-1]["start"]) - interp(rows, merged[-1]["end"]), 1)
        else:
            merged.append(dict(e))
    for e in merged:
        mid = (e["start"] + e["end"]) / 2
        c = at(cues, e["start"] + 1)
        e["line"] = c[0] if c else ""
        s = at(shots, mid) if shots else None
        e["shot"] = f"{s[0]} ({s[1]})" if s else ""
    marks = {m: round(interp(rows, m), 1) for m in (30, 60, 180, 360, 540, 720) if m <= end}
    marks["end"] = round(rows[-1][1], 1)
    out = {"baseline_drop_per_window_pp": round(base, 2), "window_s": W, "checkpoints": marks, "events": merged}
    if a.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return
    print("Checkpoints: " + " · ".join(f"{fmt(k) if isinstance(k, int) else k} {v}%" for k, v in marks.items()))
    print(f"Baseline decay: {base:.2f} pp per {W:.0f} s\n")
    print("| Type | Window | Change (pp) | Narration at start | Shot |\n|---|---|---|---|---|")
    for e in merged:
        print(f"| {e['type']} | {fmt(e['start'])}–{fmt(e['end'])} | {-e['drop_pp']:+} | {e['line'][:80]} | {e['shot']} |")
    if not merged:
        print("| — | no dips beyond baseline | | | |")


if __name__ == "__main__":
    main()
