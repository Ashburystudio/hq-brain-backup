#!/usr/bin/env python3
"""Check that this team folder's setup is consistent (works in both the Business Team and Ashbury Studios folders).

Usage (from the team folder):  python ops/check_setup.py

Checks: every bot file in bots/ has its required lines; every skill a bot names exists (or is a known optional
skill); every skill has SKILL.md with name/description front matter matching its folder; the roster lists all the
bots; every backticked project path in the rule files, bots, workflows, plans and skills exists (paths that belong
to the other team's folder are skipped); in the Business folder, also whether the Studio folder's read-only copies
are up to date. Reads only. Exit 0 = PASS, 1 = FAIL.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))


def team_of(root):
    f = root / "ops" / "team.txt"
    if f.is_file():
        return f.read_text(encoding="utf-8").strip().lower()
    return "business" if "business" in root.name.lower() else "studio"


TEAM = team_of(ROOT)
REQUIRED = ["Use for:", "Engine:", "Skills to load:", "## Mission", "## You never", "## Success"]
OPTIONAL_SKILLS = {"image-prompter-20", "cinematic-video-director", "still-design", "motion-design",
                   "jewelry-photoshoot-prompts", "ffmpeg-skill", "image-prompter-2", "video-prompter-2",
                   "short-drama-idea-bank", "short-drama-screenwriter", "cinematic-shorts", "outfit-designer",
                   "location-prompter", "creative-pipeline", "content-learning"}
COMMON = ("AGENTS.md", "TEAMS.md", "TEAM.md", "README.md", "GRAPHIFY.md", "bible/", "plans/", "ops/", "bots/",
          "workflows/", "inbox/", "outbox/", "status-board.md", "log.md", ".claude/")  # packets/ left out: workflows mean film-relative packets/G1.md
OWN = {"business": ("analytics/", "clients/", "market/", "memos/", "pipeline/"),
       "studio": ("films/", "content/", "clone/", "taste/", "lab/", "series/", "ideas/", "results/")}
OTHER = {"business": ("films/", "content/", "clone/", "taste/", "lab/", "series/", "ideas/", "results/", "ops/contact_sheet.py", "ops/new_film.py"),
         "studio": ("analytics/", "clients/", "market/", "memos/", "pipeline/")}
TOP = COMMON + OWN[TEAM]
CREATED_LATER = {".claude/agents/", "bible/sound/the-light-v1.wav"}  # made by a script or a bot later
PLACEHOLDER = re.compile(r"[<\[\]*]|YYYY|NN-|N\.md|vN|\.\.\.|#")

fails, warns = [], []
skills_dir = ROOT / ".claude" / "skills"
skills = {p.name for p in skills_dir.iterdir() if p.is_dir()} if skills_dir.is_dir() else set()

for s in sorted(skills):
    md = skills_dir / s / "SKILL.md"
    if not md.is_file():
        fails.append(f"skill {s}: no SKILL.md")
        continue
    head = md.read_text(encoding="utf-8")[:600]
    m = re.search(r"^name:\s*(\S+)", head, re.M)
    if not head.startswith("---") or not m or "description:" not in head:
        fails.append(f"skill {s}: SKILL.md front matter needs name and description")
    elif m.group(1) != s:
        fails.append(f"skill {s}: front-matter name '{m.group(1)}' doesn't match the folder")

bots = sorted((ROOT / "bots").glob("[0-9][0-9]-*.md"))
if not (ROOT / "TEAM.md").is_file():
    fails.append("TEAM.md missing")
for d in ("inbox", "outbox"):
    if not (ROOT / d).is_dir():
        fails.append(f"{d}/ missing (the relay needs it)")
for b in bots:
    text = b.read_text(encoding="utf-8")
    name = f"bots/{b.name}"
    for r in REQUIRED:
        if r not in text:
            fails.append(f"{name}: missing '{r}'")
    m = re.search(r"^Skills to load:\s*(.+)$", text, re.M)
    if m:
        for sk in [x.strip() for x in m.group(1).split(",") if x.strip()]:
            if sk not in skills:
                fails.append(f"{name}: skill '{sk}' not found in .claude/skills/")
    for opt in re.findall(r"^Optional[^:]*:\s*(.+)$", text, re.M):
        for sk in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+", opt):
            if sk not in skills and sk not in OPTIONAL_SKILLS:
                warns.append(f"{name}: optional skill '{sk}' is unknown")
roster_p = ROOT / "bots" / "README.md"
roster = roster_p.read_text(encoding="utf-8") if roster_p.is_file() else ""
m = re.search(r"(\d+) bots in", roster)
if not m or int(m.group(1)) != len(bots):
    fails.append(f"bots/README.md roster count doesn't match {len(bots)} bot files")
for b in bots:
    if f"| {b.name[:2]} |" not in roster:
        fails.append(f"bots/README.md: no roster row for {b.name[:2]}")
nums = [b.name[:2] for b in bots]
for n in set(nums):
    if nums.count(n) > 1:
        fails.append(f"bot number {n} is used twice")

docs = [ROOT / f for f in ("AGENTS.md", "TEAMS.md", "TEAM.md", "README.md") if (ROOT / f).is_file()]
docs += list((ROOT / "bots").glob("*.md")) + list((ROOT / "workflows").glob("*.md"))
docs += list((ROOT / "plans").glob("*.md")) + list(skills_dir.glob("*/SKILL.md"))
for d in docs:
    text = d.read_text(encoding="utf-8")
    for ref in re.findall(r"`([^`\s]+)`", text):
        ref = ref.rstrip(".,")
        if not ref.startswith(TOP) or ref.startswith(OTHER[TEAM]) or PLACEHOLDER.search(ref):
            continue
        if ref in CREATED_LATER or ref.startswith("ops/logs/"):
            continue
        if not (ROOT / ref).exists():
            fails.append(f"{d.relative_to(ROOT).as_posix()}: path `{ref}` does not exist")
    if d.name == "SKILL.md":
        for ref in re.findall(r"`(templates/[^`\s]+|scripts/[^`\s]+)`", text):
            if not (d.parent / ref).exists():
                fails.append(f"{d.relative_to(ROOT).as_posix()}: `{ref}` does not exist")

if TEAM == "business":  # are the Studio folder's read-only copies up to date?
    studio = ROOT.parent / "Ashbury Studios"
    if studio.is_dir():
        try:
            import relay
            r = relay.Run(ROOT, studio, True)
            for rel in relay.MIRROR_FILES:
                relay.sync_file(r, rel, "x")
            for rel in relay.MIRROR_DIRS:
                relay.sync_dir(r, rel, "x")
            for e in r.events:
                warns.append(f"Studio copy out of date ({e}); run: py ops/relay.py")
        except Exception as e:
            warns.append(f"could not compare with the Studio folder: {e}")
    else:
        warns.append("Ashbury Studios folder not found next to this one; the relay can't deliver")

for w in warns:
    print("WARN", w)
for f in fails:
    print("FAIL", f)
print(f"check_setup [{TEAM}]: {'FAIL' if fails else 'PASS'} ({len(bots)} bots, {len(skills)} skills, "
      f"{len(fails)} fail, {len(warns)} warn)")
sys.exit(1 if fails else 0)
