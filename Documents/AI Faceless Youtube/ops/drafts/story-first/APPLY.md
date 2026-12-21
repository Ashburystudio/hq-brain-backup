# Story-first upgrade — DRAFT, not applied

Nothing live has changed. Each file here replaces the file at the same path from the project root; `_originals/` holds the current live versions for rollback. `CHANGES.diff` is the exact difference.

What it does:
- `retention-scriptwriting`: new "Story first" section (protagonist + want + opposition in a `Story:` header line, scenes at the key moments, "but/so" links, stakes, question before answer, fewer "said" chains, plant and pay off, end on the story). Last block is now `ending`, not `your-turn`.
- `script_check.py`: FAIL without a `Story:` header line; FAIL on a `your-turn` block or an ending that ends on a question.
- `script-review-rubric`: Story is now 20 of 100 points (Clarity, Educational clarity, Visual potential and Packaging delivery drop to 5 each); new automatic fail "Reads as a briefing"; pass also needs Story ≥ 15/20.
- Bible v1.3 → v1.4: "Story first" rule; segment "Your turn" replaced by "The last beat". Same change in the bible template, `retention-playbook`, `cut-review-rubric`, `packaging` (pinned comment question now written by the Packaging Lead), `monetization`, `pipeline-ops`, `sound-recipe` + `build_narration.py`.
- `bible/owner-style.md`: two confirmed rules (story first; no closing question).
- `bots/05-writer.md`, `bots/06-script-critic.md`: one line each.

After applying: re-paste `bots/05-writer.md` and `bots/06-script-critic.md` into MausBot, run `py ops/graphify_refresh.py`.
