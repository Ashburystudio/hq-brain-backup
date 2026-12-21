# Thumbnail upgrade + Writer self-check — APPLIED 2026-11-21 (owner said "confirmed")

These changes are now live. This folder keeps the drafts and `_originals/` (the files as they were before) so anything can be rolled back by copying `_originals/<path>` back over `<path>`. Delete the folder when you no longer need it.

| Draft file | Replaces / adds | What changes |
|---|---|---|
| `.claude/skills/packaging/SKILL.md` | replaces | New Thumbnails section (five answers, variants differ in idea, 6-step procedure, score sheet); G1 concept row, final package and QA checks updated |
| `.claude/skills/packaging/templates/thumbnail-brief.md` | adds | Brief the Packaging Lead gives Production for each concept |
| `bots/13-packaging-lead.md` | replaces | Jobs, Never list, skills and tools for the new procedure |
| `bots/08-production.md` | replaces | Job 4: batch of options, no reused frames, one batch = one loop try |
| `.claude/skills/approval-packet/SKILL.md` | replaces | G1 shows click reason + benchmarks; G3 shows the thumbnail finalists |
| `.claude/skills/retention-scriptwriting/SKILL.md` | replaces | New step 6, claim-vs-row pass (renumbers the old 6 to 7) |
| `bots/05-writer.md` | replaces | Adds `script-review-rubric` to the Writer's skills; job 3 gains the self-check |

After applying: (1) re-paste `bots/13-packaging-lead.md`, `bots/08-production.md` and `bots/05-writer.md` into the live bots in MausBot, (2) run `py ops/graphify_refresh.py` (skills and bots are in the graph), (3) delete this drafts folder.

`CHANGES.diff` is the exact difference against the live files.

**Loop counter note (Episode 1):** `00-status.json` already shows THUMB-S1/S2/S3 at 1 try from the old thumbnails. Under the new procedure a 4–6 option batch is one try, so the Showrunner should reset those three counters once (the existing "counter resets once" rule after a rewrite) before the new batches start.

**Timing:** concept work (click reason, benchmarks, wording) can start now. Briefs and image batches wait until script v2 passes the Critic and the hook is locked.
