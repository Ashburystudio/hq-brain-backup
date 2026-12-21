import glob
S = '.claude/skills/'


def rep(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert a in s, (path, a[:50])
        s = s.replace(a, b, 1)
    open(path, 'w', encoding='utf-8').write(s)


BIBLE_LINE9 = (
    "- **Every episode also carries a defence lesson for smaller businesses** (how a smaller player spots or blocks the move shown), delivered in the lesson beat before \"Your turn\".",
    "- **Every episode is educational throughout** (owner tone rule, 2026-11-19): it explains how control actually works (ownership thresholds, voting vs. non-voting shares, blocking minorities, who holds what). Short observations (\"Owning isn't controlling.\") are encouraged right after the numbers that prove them. Never announce a lesson (\"here's what you can learn\", \"lesson time\", \"what this means for your business\"), no takeaway lists, no second-person advice. This replaces the earlier \"defence lesson for smaller businesses\" rule.\n- **Number rule (owner, 2026-11-19):** every number in a script carries a fact ID, and QA confirms each figure appears in its saved source file; before G2 the 5 headline numbers are listed with their source files for the owner's spot-check.")
rep('bible/show-bible.md', [
    BIBLE_LINE9,
    ("one true story told well, one clear strategic lesson, and a power map",
     "one true story told well, a clear understanding of how control worked in it, and a power map"),
    ("  - Second person for lessons only (\"If you've ever negotiated a raise, you've used this move.\").\n  - Signal analysis: \"Here's what this teaches\", \"My read\", \"The lesson\".",
     "  - No second-person advice (never \"you should\", \"if you run a business\"). Short observations right after the numbers that prove them are encouraged (\"Owning isn't controlling.\").\n  - Never announce a lesson: no \"here's what you can learn\", \"lesson time\", \"what this means for your business\", \"the lesson\", \"here's what this teaches\"; no takeaway lists."),
    ("| **Lesson** | Defence lesson and \"Your turn\" |",
     "| **Lesson** | Closing observations and \"Your turn\" |"),
    ("Version: 1.2 ·", "Version: 1.3 ·"),
])
s = open('bible/show-bible.md', encoding='utf-8').read()
row = ("| 2026-11-19 | Header, 1, 2, 12 | v1.2 → v1.3: \"defence lesson for smaller businesses\" rule replaced by the educational tone rule (explains how control works; short observations after proving numbers; no announced lessons, no takeaway lists, no second-person advice); number rule added (fact ID on every number, QA checks saved source files, 5 headline numbers listed before G2); voice rules and music row reworded | Owner stated decision 2026-11-19 | Owner statement via Showrunner (assignment 356a7254); packet `bible/approval-change-2026-11-19.md` |\n")
i = s.index("\n---\n\n## Open risks")
s = s[:i].rstrip("\n") + "\n" + row + s[i:]
open('bible/show-bible.md', 'w', encoding='utf-8').write(s)

rep(S + 'retention-scriptwriting/SKILL.md', [
    ("- **Lessons:** taught inside the story at the moment they happen (\"Here's what this teaches…\"), not in a lecture at the end. One main lesson, at most two minor ones. Lesson blocks are tagged `lesson` and `analysis`.",
     "- **Educational throughout (owner tone rule 2026-11-19):** the script explains how control actually works (ownership thresholds, voting vs. non-voting shares, blocking minorities). A short observation (\"Owning isn't controlling.\") goes right after the numbers that prove it, in the same or next block. **Never** announce a lesson (\"here's what you can learn\", \"lesson time\", \"what this means for your business\"), no takeaway lists, no second-person advice. Observation blocks keep the tag `lesson` (script_check.py needs at least one) plus `analysis`; the tag is a label, not a licence to announce.\n- **Numbers:** every number in the script, in narration or in an `analysis` block, carries a fact ID. A number with no fact ID is a FAIL. Mark the 5 headline numbers in a `HEADLINE:` line under the block so QA can list them with their source files before G2."),
])
rep(S + 'script-review-rubric/SKILL.md', [
    ("6. **Reads as AI-written**",
     "6. **Announced lesson, second-person advice or takeaway list** (owner tone rule 2026-11-19): any \"here's what you can learn\", \"lesson time\", \"what this means for your business\", \"you should…\" advice to the viewer, or a list of takeaways. Short observations right after the numbers that prove them are required, not a fail.\n7. **Number without a fact ID** (owner rule 2026-11-19): any figure in narration or analysis that lacks a fact ID.\n8. **Reads as AI-written**"),
    ("stakes or lesson;", "stakes or understanding;"),
    ("| **Lesson quality** | 10 | One transferable lesson, taught at the moment it happens, signalled as analysis, earned by the story |",
     "| **Educational clarity** | 10 | Explains how control actually works (thresholds, voting vs. non-voting, blocking minorities) so a non-specialist could redraw it; short observations land right after the numbers that prove them; nothing announced, no takeaway list, no second-person advice |"),
    ("Main loop paid off; lesson in one line;", "Main loop paid off; at most one short closing observation;"),
])
rep(S + 'monetization/SKILL.md', [
    ("near the end of the defence lesson, the narrator", "in the closing beat before \"Your turn\", the narrator"),
    ("Don't assume the defense-lesson audience is the buying audience",
     "Don't assume the viewing audience is the small-business buying audience"),
])
rep(S + 'originality-and-compliance/SKILL.md', [
    ("lessons are framed as history and strategy, never as investment, legal or financial advice (banned topic 6).",
     "explanations are framed as history and how control works, never as advice: no second-person advice, no announced lessons, never investment, legal or financial advice (banned topic 6)."),
    ("- Run `retention-scriptwriting/scripts/script_check.py` on the final script with the fact sheet: zero FAILs.",
     "- Run `retention-scriptwriting/scripts/script_check.py` on the final script with the fact sheet: zero FAILs.\n- **Number rule (owner, 2026-11-19):** every number in the script (and every number in the final cut's captions, on-screen text and map labels) has a fact ID, and the figure appears in the saved source file named by that fact row. Open the file; a figure not found there is a FAIL. **Before G2**, write `05-number-check.md`: the 5 headline numbers (the script's `HEADLINE:` lines), each with fact ID, source file path and the line where the figure appears, for the owner's spot-check. The Showrunner puts the list in the G2 packet."),
])
rep(S + 'approval-packet/SKILL.md', [
    ("| **G2** | Final script + shot list | The opening 60 seconds",
     "| **G2** | Final script + shot list | The 5 headline numbers with fact IDs and source files (`05-number-check.md`) for the owner's spot-check; the opening 60 seconds"),
])
rep(S + 'competitor-watch/SKILL.md', [("a defense lesson for smaller businesses", "an explanation of how control actually works")])
rep(S + 'retention-playbook/SKILL.md', [("→ one-sentence lesson →", "→ at most one short observation →")])
rep(S + 'topic-scoring/SKILL.md', [("one transferable strategic lesson a viewer could use",
                                    "how control worked in this story can be explained clearly with real mechanisms (thresholds, share classes, blocking stakes)")])
rep(S + 'show-bible/templates/show-bible.md', [
    ("one clear strategic lesson, and", "a clear understanding of how control worked in it, and"),
    ("  - Second person for lessons only (\"If you've ever negotiated a raise, you've used this move.\").\n  - Signal analysis: \"Here's what this teaches\", \"My read\", \"The lesson\".",
     "  - No second-person advice. Short observations right after the numbers that prove them (\"Owning isn't controlling.\").\n  - Never announce a lesson (\"here's what you can learn\", \"lesson time\", \"what this means for your business\"); no takeaway lists."),
])
for f in glob.glob('bots/*.md'):
    s = open(f, encoding='utf-8').read()
    s2 = s.replace("a defense lesson for smaller businesses in every episode",
                   "an educational explanation of how control actually works in every episode")
    s2 = s2.replace("lessons where they happen, the defense lesson for smaller businesses, visual",
                    "short observations right after the numbers that prove them (never an announced lesson, no takeaway list, no second-person advice), a fact ID on every number, visual")
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2)
        print('bot', f)
