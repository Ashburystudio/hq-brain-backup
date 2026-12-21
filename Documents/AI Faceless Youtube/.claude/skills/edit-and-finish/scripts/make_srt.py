#!/usr/bin/env python3
"""Captions (.srt) from the script's narration and the recorded block timings.

Each block's narration is split into caption chunks (≤ 2 lines × 42 chars, ≤ 6 s, broken at
sentence/clause boundaries); the block's recorded duration is shared between chunks by
character count. Text is the script text exactly — names spelled as in the fact sheet.

With --words words.json (from whisper_words.py) each cue starts and ends on the words Whisper heard,
instead of sharing the block's time by character count. Text is still the script's.

Usage: make_srt.py SCRIPT.md TIMING.json --out captions.srt [--words words.json] [--offset 0] [--max-chars 42]
       make_srt.py ... --range 312.0 355.5 --out short1.srt    (sub-range, re-timed to start at 0)
"""
import argparse, json, re, sys

HEADER = re.compile(r"^##\s+(B\d+)\s+\[")
FIELD = re.compile(r"^(NARRATION|VISUAL|MAP|QUOTE|SOURCES):\s*(.*)$")


def narration(script):
    out, cur, field = {}, None, None
    for line in open(script, encoding="utf-8"):
        s = line.strip()
        m = HEADER.match(s)
        if m:
            cur, field = m.group(1), None
            out[cur] = ""
            continue
        f = FIELD.match(s)
        if f:
            field = f.group(1)
            if field == "NARRATION" and cur:
                out[cur] = f.group(2).strip()
            continue
        if field == "NARRATION" and cur and s and not s.startswith("#"):
            out[cur] += " " + s
    return out


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= n:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def chunks(text, n):
    pieces = re.split(r"(?<=[.!?;:—])\s+|(?<=,)\s+(?=\S{4,})", text.strip())
    out, cur = [], ""
    for p in pieces:
        cand = (cur + " " + p).strip()
        if len(wrap(cand, n)) <= 2:
            cur = cand
        else:
            if cur:
                out.append(cur)
            # a single piece longer than two lines: cut by words
            ws = p.split()
            cur = ""
            for w in ws:
                c2 = (cur + " " + w).strip()
                if len(wrap(c2, n)) <= 2:
                    cur = c2
                else:
                    out.append(cur)
                    cur = w
    if cur:
        out.append(cur)
    return out


def ts(t):
    t = max(0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"


def cues_from_words(words, max_chars, max_secs):
    """Group timed words into cues of up to 2 lines x max_chars, max_secs long, breaking after sentence ends."""
    cues, cur = [], []
    for i, w in enumerate(words):
        cand = " ".join(x["text"] for x in cur + [w])
        if cur and (len(cand) > max_chars * 2 or w["end"] - cur[0]["start"] > max_secs or w["block"] != cur[-1]["block"]):
            cues.append(cur); cur = []
        cur.append(w)
        text = " ".join(x["text"] for x in cur)
        if re.search(r"[.!?]$", w["text"]) and len(text) > max_chars * 0.6:
            cues.append(cur); cur = []
    if cur:
        cues.append(cur)
    out = []
    for k, c in enumerate(cues):
        st, en = c[0]["start"], c[-1]["end"]
        nxt = cues[k + 1][0]["start"] if k + 1 < len(cues) else None
        if nxt is not None and 0 < nxt - en < 0.4:
            en = nxt  # close small gaps so captions don't flicker
        out.append([st, max(en, st + 0.4), "\n".join(wrap(" ".join(x["text"] for x in c), max_chars))])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("timing")
    ap.add_argument("--out", required=True)
    ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--max-chars", type=int, default=42)
    ap.add_argument("--max-secs", type=float, default=6.0)
    ap.add_argument("--range", nargs=2, type=float, metavar=("START", "END"))
    ap.add_argument("--words", help="words.json from whisper_words.py (word-accurate timing)")
    a = ap.parse_args()
    narr = narration(a.script)
    tm = json.load(open(a.timing, encoding="utf-8"))
    cues = []
    if a.words:
        cues = cues_from_words(json.load(open(a.words, encoding="utf-8"))["words"], a.max_chars, a.max_secs)
    for b in ([] if a.words else tm["blocks"]):
        text = narr.get(b["block"], "").strip()
        if not text:
            continue
        parts = []
        for c in chunks(text, a.max_chars):
            parts.append(c)
        total_chars = sum(len(p) for p in parts) or 1
        span = b["end"] - b["start"]
        t = b["start"]
        for p in parts:
            d = span * len(p) / total_chars
            # split over-long cues in time only (same text can't be split further sensibly)
            cues.append([t, t + d, "\n".join(wrap(p, a.max_chars))])
            t += d
    if a.range:
        s0, s1 = a.range
        cues = [[max(c[0], s0) - s0, min(c[1], s1) - s0, c[2]] for c in cues if c[1] > s0 and c[0] < s1]
    long = [c for c in cues if c[1] - c[0] > a.max_secs]
    with open(a.out, "w", encoding="utf-8") as f:
        for i, (st, en, tx) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(st + a.offset)} --> {ts(en + a.offset - 0.001)}\n{tx}\n\n")
    print(f"wrote {a.out} ({len(cues)} cues)" + (f"; WARN {len(long)} cues longer than {a.max_secs}s" if long else ""))


if __name__ == "__main__":
    main()
