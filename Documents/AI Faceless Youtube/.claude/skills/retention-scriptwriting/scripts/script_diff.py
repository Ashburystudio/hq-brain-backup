#!/usr/bin/env python3
"""What the owner changed in a script session, as evidence for bible/owner-style.md.

Usage:
  python .claude/skills/retention-scriptwriting/scripts/script_diff.py BEFORE.md AFTER.md [--out FILE.md]

BEFORE = the version the Script Critic passed (the session's starting point).
AFTER  = the version the owner approved (04-script-final.md).
Compares NARRATION and QUOTE lines block by block (B01, B02 ...) and prints:
  - overall numbers before -> after (words, sentences, average and longest sentence, questions, dashes)
  - every changed block with its before/after lines and a word-level diff (-removed- +added+)
  - added and removed blocks
It never decides what the owner "prefers"; the Writer reads this and writes the observations.
Standard library only. Exit 0 ok, 1 file problem.
"""
import argparse, difflib, re, sys

HEADER = re.compile(r"^##\s+(B\d+)\s+\[[^\]]*\]\s*(.*?)\s*(?:\|\s*tags:.*)?$")
FIELD = re.compile(r"^(NARRATION|QUOTE):\s*(.*)$")


def parse(path):
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        sys.exit(f"cannot read {path}: {e}")
    blocks, order, cur = {}, [], None
    for line in text.splitlines():
        s = line.strip()
        m = HEADER.match(s)
        if m:
            cur = m.group(1)
            blocks[cur] = {"title": m.group(2), "lines": []}
            order.append(cur)
            continue
        f = FIELD.match(s)
        if f and cur:
            blocks[cur]["lines"].append(f"{f.group(1)}: {f.group(2)}")
    return blocks, order


def sents(t):
    return [x for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x]


def stats(blocks):
    narr = " ".join(l[len("NARRATION: "):] for b in blocks.values() for l in b["lines"] if l.startswith("NARRATION: "))
    ss = sents(narr)
    lens = [len(x.split()) for x in ss] or [0]
    return {
        "words": len(narr.split()),
        "sentences": len(ss),
        "avg sentence (words)": round(sum(lens) / max(len(ss), 1), 1),
        "longest sentence": max(lens),
        "questions": narr.count("?"),
        "dashes": narr.count("—") + narr.count(" - "),
    }


def word_diff(a, b):
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a.split(), b.split()).get_opcodes():
        if op == "equal":
            out.append(" ".join(a.split()[i1:i2]))
        if op in ("delete", "replace"):
            out.append("-" + " ".join(a.split()[i1:i2]) + "-")
        if op in ("insert", "replace"):
            out.append("+" + " ".join(b.split()[j1:j2]) + "+")
    return " ".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("before"); ap.add_argument("after"); ap.add_argument("--out", default="")
    a = ap.parse_args()
    A, ao = parse(a.before)
    B, bo = parse(a.after)
    o = [f"# Script session diff\n\nBefore: `{a.before}`  \nAfter: `{a.after}`\n", "## Overall", "| | Before | After |", "|---|---|---|"]
    sa, sb = stats(A), stats(B)
    for k in sa:
        o.append(f"| {k} | {sa[k]} | {sb[k]} |")
    changed = 0
    o.append("\n## Changed blocks")
    for bid in bo:
        if bid in A and A[bid]["lines"] != B[bid]["lines"]:
            changed += 1
            o.append(f"\n### {bid} {B[bid]['title']}")
            x, y = A[bid]["lines"], B[bid]["lines"]
            for i in range(max(len(x), len(y))):
                l1 = x[i] if i < len(x) else ""
                l2 = y[i] if i < len(y) else ""
                if l1 != l2:
                    o.append(f"- BEFORE: {l1 or '(none)'}\n- AFTER:  {l2 or '(none)'}\n- DIFF:   {word_diff(l1, l2)}")
    added = [b for b in bo if b not in A]
    removed = [b for b in ao if b not in B]
    if added:
        o.append("\n## Added blocks")
        o += [f"- {b} {B[b]['title']}: " + " / ".join(B[b]["lines"]) for b in added]
    if removed:
        o.append("\n## Removed blocks")
        o += [f"- {b} {A[b]['title']}: " + " / ".join(A[b]["lines"]) for b in removed]
    o.append(f"\n{changed} changed, {len(added)} added, {len(removed)} removed of {len(ao)} blocks.")
    text = "\n".join(o) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
        print(f"wrote {a.out}")
    print(text)


if __name__ == "__main__":
    main()
