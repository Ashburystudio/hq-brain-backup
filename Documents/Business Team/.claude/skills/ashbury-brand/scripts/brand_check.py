#!/usr/bin/env python3
"""Ashbury brand checker for copy (Markdown or plain text).

Usage:
  python brand_check.py FILE [FILE ...] [--surface ashbury|personal|client|internal] [--allow-ai]

Checks wording only (banned words, "AI" count, emoji, tool tags, award wording,
off-palette hex colors, shouting). Prints one line per finding:
  path:line: FAIL|WARN rule: text
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = bad arguments / unreadable file.
Standard library only. Reads files; writes nothing.
"""
import argparse
import re
import sys
from pathlib import Path

BANNED = ["stunning", "elevate", "elevates", "elevated", "elevating", "unleash",
          "unleashes", "unleashed", "next-level", "next level", "game-changing",
          "game changing", "game-changer", "ai-powered", "ai powered",
          "revolutionary", "revolutionize", "cutting-edge", "cutting edge"]
SOFT = ["leverage", "leverages", "leveraging", "seamless", "seamlessly",
        "breathtaking", "captivating", "unparalleled", "world-class", "immersive"]
TOOLS = ["higgsfield", "elevenlabs", "eleven labs", "midjourney", "kling", "veo",
         "sora", "runway", "seedance", "nano banana", "davinci",
         "chatgpt", "claude", "hailuo", "pika", "luma"]
PALETTE = {"000000", "0f1f19", "1e3a30", "6b9a8b", "e4e6df", "8cf0a6",
           "d5d9d0", "b9c2b8", "070b09", "3e6658", "256b3c",
           "5ce6d8", "1f6f66", "15111c", "2a2233", "e8e6ec", "8e879a", "a66bff"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF⭐⬆↔-↪✅❌✨]")
AI_WORD = re.compile(r"(?<![A-Za-z0-9_-])AI(?![A-Za-z0-9_])")
HEX = re.compile(r"#([0-9a-fA-F]{6})\b")


def words_re(words):
    return re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in words) + r")(?![\w-])", re.I)


BANNED_RE, SOFT_RE, TOOLS_RE = words_re(BANNED), words_re(SOFT), words_re(TOOLS)


def check(path, surface, allow_ai):
    findings = []
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as e:
        print(f"{path}: ERROR cannot read: {e}")
        return None
    in_code = False
    ai_lines = []
    made_with = 0

    def add(n, level, rule, text):
        findings.append((n, level, rule, text.strip()[:120]))

    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for m in BANNED_RE.finditer(line):
            add(n, "FAIL", f"banned word '{m.group(1)}'", line)
        if (re.search(r"first\s+place", line, re.I) and re.search(r"higgsfield|halloween|contest", line, re.I)
                and not re.search(r"winner", line, re.I)):
            add(n, "FAIL", "say 'winner', not 'first place'", line)
        if surface == "internal":
            continue
        for m in SOFT_RE.finditer(line):
            add(n, "WARN", f"generic marketing word '{m.group(1)}'", line)
        if EMOJI.search(line):
            add(n, "FAIL", "emoji", line)
        if surface in ("ashbury", "client") and re.search(r"\bour AI\b", line, re.I):
            add(n, "FAIL", "'our AI' (say AI once, plainly, then talk about the work)", line)
        if AI_WORD.search(line):
            ai_lines.append(n)
        is_made_with = re.search(r"\bmade (with|using|in)\b", line, re.I) and TOOLS_RE.search(line)
        if is_made_with:
            made_with += 1
        if surface in ("ashbury", "client"):
            if is_made_with:
                add(n, "FAIL", "tool tag on an Ashbury/client surface", line)
            elif TOOLS_RE.search(line) and not re.search(r"contest|winner", line, re.I):
                add(n, "WARN", "tool name on an Ashbury/client surface (OK only on a process page)", line)
        for m in HEX.finditer(line):
            if m.group(1).lower() not in PALETTE:
                add(n, "WARN", f"color #{m.group(1)} is not in the Ashbury palette", line)
        tags = [t for t in re.findall(r"(?<![\w&])#([A-Za-z]\w*)", line) if not re.fullmatch(r"[0-9a-fA-F]{6}", t)]
        if len(tags) > 3 and not line.lstrip().startswith("#"):
            add(n, "WARN", "more than 3 hashtags", line)
        if "!" in re.sub(r"!\[", "", line):
            add(n, "WARN", "exclamation mark (keep it declarative)", line)
        letters = re.sub(r"[^A-Za-z ]", "", line).split()
        if len(letters) >= 5 and all(w.isupper() for w in letters) and not line.lstrip().startswith("#"):
            add(n, "WARN", "uppercase sentence (labels only, never body copy)", line)
        if re.search(r"\b(comment|type|drop)\b.{0,20}\b(below|to get|for the)\b", line, re.I):
            add(n, "WARN", "engagement bait", line)

    if surface in ("ashbury", "client") and not allow_ai and len(ai_lines) > 1:
        for n in ai_lines[1:]:
            add(n, "FAIL", "'AI' said more than once on this surface (use --allow-ai for a process page)", lines[n - 1])
    if surface == "personal" and made_with > 1:
        add(0, "WARN", "more than one 'Made with' line; use one stack line", "")
    return sorted(findings)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--surface", default="ashbury", choices=["ashbury", "personal", "client", "internal"])
    ap.add_argument("--allow-ai", action="store_true")
    a = ap.parse_args()
    fails = warns = 0
    unreadable = False
    for f in a.files:
        res = check(f, a.surface, a.allow_ai)
        if res is None:
            unreadable = True
            continue
        for n, level, rule, text in res:
            print(f"{f}:{n}: {level} {rule}: {text}")
            fails += level == "FAIL"
            warns += level == "WARN"
    status = "ERROR" if unreadable else ("FAIL" if fails else "PASS")
    print(f"brand_check: {status} ({fails} fail, {warns} warn, surface={a.surface})")
    sys.exit(2 if unreadable else (1 if fails else 0))


if __name__ == "__main__":
    main()
