# Bible change: tone rule + number rule   ·   2026-11-19

**Recommend: APPROVE (already applied on the owner's stated decision) — replaces the "defence lesson for smaller businesses" mandate with an educational tone rule and adds the QA number rule.**

**Decision:** Bible v1.2 → v1.3, 2 changes. Owner's words: "The episode is educational throughout: it explains how control actually works (the 75% threshold, Lower Saxony's 20%, voting vs. non-voting shares, blocking minorities). Short observations like 'Owning isn't controlling' are encouraged right after the numbers that prove them. Never announce a lesson, no takeaway lists, no second-person advice." Plus: every script number carries a fact ID, QA confirms each figure in its saved source file, 5 headline numbers listed before G2.

**Edits, before → after**
1. `bible/show-bible.md` header lines: "Every episode also carries a defence lesson for smaller businesses (how a smaller player spots or blocks the move shown), delivered in the lesson beat before 'Your turn'." → "Every episode is educational throughout… (explains how control works; short observations after the numbers that prove them; never announce a lesson, no takeaway lists, no second-person advice)" + the number rule line.
2. Section 1: "one clear strategic lesson" → "a clear understanding of how control worked in it".
3. Section 2 voice rules: "Second person for lessons only…" and "Signal analysis: 'Here's what this teaches', 'My read', 'The lesson'" → "No second-person advice…" and "Never announce a lesson… no takeaway lists".
4. Section 12 music row "Defence lesson and 'Your turn'" → "Closing observations and 'Your turn'". Version 1.3 and change-log line added.
5. Skills: `retention-scriptwriting` (Lessons bullet → educational rule; numbers need fact IDs; `HEADLINE:` marker; `lesson` tag kept as a label because script_check.py needs it); `script-review-rubric` (new automatic fails 6 and 7: announced lesson/advice/takeaway list, number without fact ID; "Lesson quality" → "Educational clarity" 10 pts; ending and momentum wording); `originality-and-compliance` (number rule in section 5, `05-number-check.md` before G2; no second-person advice in the AI-persona check); `approval-packet` (G2 shows the 5 headline numbers); `monetization` (2 mentions); `competitor-watch`, `retention-playbook`, `topic-scoring`, `show-bible` template (one line each).
6. `bots/01–15 *.md`: header phrase "a defense lesson for smaller businesses in every episode" → "an educational explanation of how control actually works in every episode"; Writer line 10 reworded.

**Risks**
- Bots' live instructions in the app are not changed by editing `bots/*.md`; each bot needs its standing instructions updated (Showrunner to route).
- Existing outputs still carry the old rule: episode 1 topic card and fact sheet (`episodes/01-porsche-vw/01-topic.md`, `03-factsheet.md`), `bible/style-test/G0-packet.md`, trend report and teardowns. Left as history; Writer must not follow them on tone.
- `script_check.py` still demands one block tagged `lesson`; not edited (code).
- `pipeline-ops` stage table does not yet schedule the pre-G2 number check; Showrunner to have QA run it.

**Kills since last packet:** none

Reply: APPROVE · CHANGE: <notes> · KILL
