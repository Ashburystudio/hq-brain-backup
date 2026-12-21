#!/usr/bin/env python3
"""Create a new film folder from the Ashbury template.

Usage (from the project folder):
  python ops/new_film.py <slug> --type spec|client|original [--category watch] [--client <name>] [--order inbox/<order-file>]
  python ops/new_film.py <slug> --type drama|short --idea <board-id> [--series <series-slug>]
      (short dramas and 20-30 s shorts; the idea must be `approved` on ideas/board.md with Robert's words filled in)
  Any type also takes --idea <board-id> to link the film to its idea.

Creates films/NN-<slug>/ with brief.md, log.md, take-log.csv, licenses.csv and the stage folders,
numbering NN after the highest existing film. With --order, the order message is copied into brief.md
(and the order file is moved to inbox/done/). Every film gets a robert-notes.md. With --idea, the board row becomes `made`.
With --series, series/<series-slug>/ gets a bible, cast and locations file if it
has none. Refuses to overwrite. Prints the new path.
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBDIRS = ["research", "script", "shots/style-frames", "takes/prompts", "sound/stems", "edit", "exports", "qa",
           "release", "packets", "critic"]
TAKE_COLS = "date,film,shot,take,tool,model,type,prompt_file,ref_ids,credits,result_path,status,notes\n"
LIC_COLS = "file,source,creator,license,commercial_ok,url_or_id,date\n"

BRIEF = """# Brief: {name}

Type: {type} · Category: {category} · Client: {client} · Created: {date}
Stage: S0 brief · Credit cap (G1): [not set]

## Object
[exact product: name, materials, finish, details. Fictional brand for public specs (AGENTS.md section 3)]

## Purpose
[portfolio / outreach to <brand> / client delivery / Original]

## Length and ratios
Hero: [30] s, 2.39:1 · Social: 9:16 [ ] s, 4:5 [ ] s

## Look and sound
Default: the Ashbury look and sound (brief sections 3 and 5). To explore, name what this piece drops and why: [ ]

## Deadline
[date]

## Notes from Robert
-
"""

CREATOR_BRIEF = """# Brief: {name}

Type: {type} · Series: {series} · Idea: {idea} · Created: {date}
Stage: brief · Credit cap (G1): [not set]
Account: personal · Target model: [name it; its profile lives in lab/model-profiles/]

## Idea
Pitch card copied to script/idea-card.md (workflows/short-form.md)

## Format
Length: [1-3 min / 20-30 s] · Aspect: 9:16 · Episode: [n] of [ ]

## Look and sound
Default: the Ashbury look and sound (brief sections 3 and 5). To explore, name what this piece drops and why: [ ] (Robert approved it with the idea at G1)

## Deadline
[date]

## Notes from Robert
-
"""

NOTES = "# Notes from Robert: {name}\n\nAnything Robert tells any bot about this job goes here, dated, in the session he says it. Every bot reads this file before each task and each handoff. HOLD or STOP means no new generation, edit or handoff until Robert lifts it.\n\n"


def board_row(idea):
    """Find the idea's row on ideas/board.md. Returns (lines, index, header, cells) or None."""
    p = ROOT / "ideas" / "board.md"
    if not p.is_file():
        return None
    lines = p.read_text(encoding="utf-8").split("\n")
    header = None
    for i, ln in enumerate(lines):
        if not ln.strip().startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if cells and cells[0] == "ID":
            header = cells
        elif header and cells and cells[0] == idea and len(cells) == len(header):
            return lines, i, header, cells
    return None


SERIES_FILES = {
    "bible.md": "# Series bible: {slug}\n\n[05 fills this at the first episode: premise, world, rules, arcs, grade recipe, voice notes]\n",
    "cast.md": "# Cast and looks: {slug}\n\n[06 fills this: each character's outfit, consistency locks, roster]\n",
    "locations.md": "# Locations: {slug}\n\n[06 fills this: each place and its anchors]\n",
}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--type", required=True, choices=["spec", "client", "original", "drama", "short"])
    ap.add_argument("--category", default="")
    ap.add_argument("--client", default="")
    ap.add_argument("--order", default="")
    ap.add_argument("--series", default="")
    ap.add_argument("--idea", default="")
    a = ap.parse_args()

    slug = re.sub(r"[^a-z0-9-]+", "-", a.slug.lower()).strip("-")
    if not slug:
        sys.exit("ERROR: slug must contain letters or numbers")
    creator = a.type in ("drama", "short")
    if a.series and not creator:
        sys.exit("ERROR: --series is only for --type drama or short")
    if creator and (a.client or a.order):
        sys.exit("ERROR: shorts and series come from the idea board (--idea): no --client or --order")
    series = re.sub(r"[^a-z0-9-]+", "-", a.series.lower()).strip("-")
    if creator and not a.idea:
        sys.exit("ERROR: drama and short films need --idea <board-id>: the idea is approved at G1 before anything starts")
    found = None
    if a.idea:
        found = board_row(a.idea)
        if not found:
            sys.exit(f"ERROR: idea {a.idea} not found on ideas/board.md")
        _, _, head, cells = found
        row = dict(zip(head, cells))
        if row.get("Status", "").lower() != "approved" or not row.get("Robert's words", "").strip(" -"):
            sys.exit(f"ERROR: idea {a.idea} is not approved: set Status to approved and fill Robert's words (his G1 reply) on ideas/board.md first")
    if a.type == "client" and not (a.client and a.order):
        sys.exit("ERROR: client films need --client <name> and --order <the order file with the client brief>")
    order = (ROOT / a.order) if a.order else None
    if order and not order.is_file():
        sys.exit(f"ERROR: order file not found: {a.order}")

    films = ROOT / "films"
    films.mkdir(exist_ok=True)
    existing = [p for p in films.iterdir() if p.is_dir() and re.match(r"\d{2}-", p.name)]
    if any(p.name[3:] == slug for p in existing):
        sys.exit(f"ERROR: a film named '{slug}' already exists")
    nn = max((int(p.name[:2]) for p in existing), default=0) + 1
    folder = films / f"{nn:02d}-{slug}"
    folder.mkdir()
    for d in SUBDIRS:
        (folder / d).mkdir(parents=True)
    today = datetime.date.today().isoformat()
    if creator:
        (folder / "brief.md").write_text(CREATOR_BRIEF.format(name=folder.name, type=a.type, series=series or "none",
                                                              idea=a.idea, date=today), encoding="utf-8")
        if series:
            sdir = ROOT / "series" / series
            sdir.mkdir(parents=True, exist_ok=True)
            for fname, body in SERIES_FILES.items():
                if not (sdir / fname).exists():
                    (sdir / fname).write_text(body.format(slug=series), encoding="utf-8")
    else:
        (folder / "brief.md").write_text(BRIEF.format(name=folder.name, type=a.type, category=a.category or "[ ]",
                                                      client=a.client or "none", date=today), encoding="utf-8")
    if order:
        with (folder / "brief.md").open("a", encoding="utf-8") as f:
            f.write("\n## The order (as received)\n\n" + order.read_text(encoding="utf-8"))
        done = ROOT / "inbox" / "done"
        done.mkdir(parents=True, exist_ok=True)
        order.replace(done / order.name)
    (folder / "log.md").write_text(f"# Log: {folder.name}\n\n- {today} 15 Studio Director: film created ({a.type})"
                                   f"{' from ' + order.name if order else ''}.\n",
                                   encoding="utf-8")
    (folder / "robert-notes.md").write_text(NOTES.format(name=folder.name), encoding="utf-8")
    if found:
        lines, idx, head, cells = found
        cells[head.index("Status")] = "made"
        if "Film" in head:
            cells[head.index("Film")] = folder.name
        lines[idx] = "| " + " | ".join(cells) + " |"
        (ROOT / "ideas" / "board.md").write_text("\n".join(lines), encoding="utf-8")
        card = ROOT / "ideas" / "pitches" / f"{a.idea}.md"
        if card.is_file():
            (folder / "script" / "idea-card.md").write_text(card.read_text(encoding="utf-8"), encoding="utf-8")
    (folder / "takes" / "take-log.csv").write_text(TAKE_COLS, encoding="utf-8")
    (folder / "sound" / "licenses.csv").write_text(LIC_COLS, encoding="utf-8")
    print(folder.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
