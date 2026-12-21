# `inbox_drop/` — Zero-Friction Film Dissection Drop Folder

Drop any reference video or link list here (syncs automatically via OneDrive from phone or desktop — no need to attach huge files in chat!):

- **Local videos:** drop `.mp4` / `.mov` / `.mkv` files directly into this folder.
- **URL lists:** drop a `.txt` file (e.g., `watch_list.txt`) with one YouTube or public link per line (optional note after `|`, e.g. `https://youtube.com/watch?v=... | best fight scene`).

Every Monday at **8:00 AM PT** (once **`Weekly AI Film Contests & Auto-Dissector`** is enabled), the automation:
1. Runs deterministic FFmpeg/PIL telemetry (`ops/film_study.py`) + 7-lens autopsy (`ai-film-dissector`) on everything here **plus** up to 3 newly announced major AI contest winners online.
2. Imports entries into `seen_entries_registry.csv` (`saturated_tropes_index.md` stays `<= 50` lines) and updates playbooks within strict line caps.
3. Saves a **"What Was Added & Learned"** report in `../weekly_reports/YYYY-MM-DD.md` and posts any new skill-upgrade ideas to `../../../00_Cockpit/inbox_proposals.md` (proposal-only).
4. Moves processed drops to `../../../_trash/dissected-YYYY-MM-DD/` so this folder stays clean without deleting anything.
