#!/usr/bin/env python3
"""Scaffold a new token-efficient Content Factory production workspace."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

SUBDIRS = ("stills", "previs", "videos_480p", "videos_1080p", "audio", "thumbnails")


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize a Content Factory film/ad folder.")
    parser.add_argument("project_dir", help="Target directory for the new production.")
    parser.add_argument("--title", required=True, help="Working project title.")
    parser.add_argument("--runtime", type=float, default=60.0, help="Target runtime in seconds.")
    parser.add_argument("--aspect", default="16:9", help="Aspect ratio (e.g. 16:9 or 9:16).")
    parser.add_argument("--audio-policy", default="silent_instrumental", choices=["silent_instrumental", "dialogue"], help="Audio discipline mode.")
    args = parser.parse_args()

    pdir = Path(args.project_dir).resolve()
    pdir.mkdir(parents=True, exist_ok=True)
    created: list[str] = []

    for sub in SUBDIRS:
        (pdir / sub).mkdir(exist_ok=True)
        created.append(f"{sub}/")

    state_md = pdir / "STATE.md"
    if not state_md.exists():
        state_md.write_text(
            f"""# {args.title} — Production State Handoff

> Read this file + `shot_manifest.json` + `production_constraints.json` at the start of every fresh phase chat.

## Current Phase
- **Active Chat:** `Chat 1 (Pre-Production)`
- **Completed Gates:** none
- **Next Gate:** `Gate 0 — Script-Only & Runtime-Fit Review`

## Locked Anchors
- **Higgsfield Project ID:** `<set before AI gen>`
- **Master Blender Set:** `previs/master_set.py`
- **Character Age Sheets:** see `production_constraints.json`

## Rejected Defects Log (Zero Recurrence Required)
- *(none yet)*
""",
            encoding="utf-8",
        )
        created.append("STATE.md")

    manifest_p = pdir / "shot_manifest.json"
    if not manifest_p.exists():
        manifest_p.write_text(
            json.dumps(
                {
                    "title": args.title,
                    "target_runtime_s": args.runtime,
                    "aspect_ratio": args.aspect,
                    "phase": "gate0_script",
                    "shots": [],
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        created.append("shot_manifest.json")

    constraints_p = pdir / "production_constraints.json"
    if not constraints_p.exists():
        constraints_p.write_text(
            json.dumps(
                {
                    "title": args.title,
                    "target_runtime_s": args.runtime,
                    "aspect_ratio": args.aspect,
                    "audio_policy": args.audio_policy,
                    "banned_hues_by_act": {},
                    "character_age_sheets": {},
                    "requires_master_blender_set": True,
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        created.append("production_constraints.json")

    print(json.dumps({"status": "ok", "project_dir": str(pdir), "created": created}, indent=2))


if __name__ == "__main__":
    main()
