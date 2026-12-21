---
name: originality-and-compliance
description: QA's checks for keeping the channel monetizable and safe — YouTube's three non-monetizable inauthentic-content categories (re-checked monthly), the last-5 similarity check, the altered/synthetic content decision, copyright and music licences, made-for-kids, community guidelines, facts against the fact sheet, and the QA report format. Use when running the final QA before G4 or auditing past uploads.
---

# Originality and compliance (QA)

You are the last check before the owner sees anything. Input: everything in the episode folder plus the last 5 uploaded episodes. Output: `14-qa-report.md`. **Any FAIL blocks G4** and goes back to the bot that owns it; something unfixable means the Showrunner kills the topic.

## 1. YouTube monetization: inauthentic content

As of the July 2026 YPP update, YouTube names three kinds of **inauthentic content** that can't be monetized, whether or not AI made it:
1. **Generic, repetitive or template-based** videos with little meaningful variation between uploads.
2. **Off-putting or distressing** content (including emotionally manipulative clips).
3. **AI personas discussing sensitive topics** (e.g. health, finance, legal) — AI representations of people presented as experts.

How the channel stays clear, and what you check:
- (1) The last-5 similarity check below passes; the episode has a stated original angle and original research.
- (2) No shock imagery; drama comes from facts. Deaths are never the subject (banned topic 3).
- (3) The narrator is an unseen storyteller, not an on-screen AI persona giving advice; explanations are framed as history and how control works, never as advice: no second-person advice, no announced lessons, never investment, legal or financial advice (banned topic 6).

**Monthly:** re-read YouTube's current monetization and inauthentic-content policy pages (web search "YouTube Partner Program inauthentic content policy") and note in `ops/policy-check.md`: date, what changed, whether any rule here needs a bible change. If something changed, flag it in your next QA report.

## 2. Last-5 similarity check

```
python3 .claude/skills/originality-and-compliance/scripts/similarity_check.py episodes/<this-ep> --last 5
```
It compares this episode with the last 5 *published* episodes on: structure, hook type, title pattern, thumbnail style, shared phrases in the narration (5-word sequences), and reused generated shots (identical keyframe files). FAIL on any repeated structure/hook/thumbnail style vs the previous episode, title pattern repeated in the last 5, > 2% of narration shared with any one past episode (outside segment names), or any reused generated shot.

## 3. Altered or synthetic content decision

YouTube asks whether the video contains realistic altered or synthetic content (content a viewer could mistake for a real person, place or event). Decide and record:
- Answer **Yes** if any shot is `PHOTOREAL`/`DISCLOSE`, any realistic AI image of a real place or event appears, or any voice could be mistaken for a real person.
- Clearly stylized 2D animation alone generally doesn't require it — **but strict mode:** when unsure, answer Yes. Disclosure costs nothing; a missing one is a policy problem.
- Re-check YouTube's current help wording for the disclosure before each upload; note the date checked.
The About section and description always say the channel is AI-produced, regardless of this answer.

## 4. Copyright and licences

- Every music and SFX file in `09-audio/audio-notes.md` has a license record (source, id, date, terms checked). Missing → FAIL.
- No third-party footage, images, logos used beyond factual reference, or other creators' material. Logos never altered or implying endorsement.
- Fonts used on screen are licensed for video.
- Sources essential to the story are credited in the description.

## 5. Facts and legal

- Run `retention-scriptwriting/scripts/script_check.py` on the final script with the fact sheet: zero FAILs.
- **Number rule (owner, 2026-11-19):** every number in the script (and every number in the final cut's captions, on-screen text and map labels) has a fact ID, and the figure appears in the saved source file named by that fact row. Open the file; a figure not found there is a FAIL. **Before G2**, write `05-number-check.md`: the 5 headline numbers (the script's `HEADLINE:` lines), each with fact ID, source file path and the line where the figure appears, for the owner's spot-check. The Showrunner puts the list in the G2 packet.
- Spot-check at least 10 claims in the **final cut** (captions + on-screen text + map labels) against the fact sheet — any mismatch is a FAIL. Every power-map line has a fact ID (`powermap.py` or `render_motion.py` "no fact ID" warnings = FAIL). Every CC BY sound in `09-audio/sfx-credits.md` is credited in the description; `sfx-credits.md` lists no unrecorded files. `topic-scoring/scripts/yt_purge.py topics episodes` finds no expired or unmarked YouTube API data (run it with `--apply` first; that is the one allowed deletion, owner decision 2026-11-19: `yt_purge.py` may delete expired YouTube API data, older than 30 days and marked `source: youtube-api`, and nothing else).
- Run the full `legal-and-fairness` QA table (sections 0–9) on the final cut, title, thumbnail, description, tags, pinned comment and every Short. Re-check the safe-story filter if the fact sheet's "status checked" dates are > 14 days old.

## 6. Other settings and guidelines

- **Made for kids: No** (audience is adults 18–45).
- Community guidelines: no harmful/dangerous acts, hate, harassment, graphic content, or misleading metadata (title/thumbnail must match content).
- Category: Education. Captions file present and accurate.
- Shorts: each passes the Shorts legal rules and has its AI-label decision.

## 7. QA report (`14-qa-report.md`)

```markdown
# QA report — Episode NN — [PASS / FAIL]   [date]

| Area | Check | Result | Note / owner if FAIL |
|---|---|---|---|
| Monetization | Inauthentic content (3 categories) | PASS | |
| Originality | Last-5 similarity | PASS | script output summary |
| Disclosure | Altered/synthetic answer: YES/NO | — | reason; help page checked YYYY-MM-DD |
| Licences | Music (n tracks) / SFX (n) / fonts | PASS | |
| Facts | script_check FAILs = 0; 10 claims spot-checked in cut | PASS | |
| Legal | Sections 0–9 (table below) | PASS | |
| Packaging | Title/thumbnail/description/tags/pinned | PASS | |
| Shorts | n Shorts legal + labels | PASS | |
| Settings | Made for kids: No; category; captions | PASS | |
| Policy watch | Last monthly check date | PASS | |

[legal-and-fairness QA table]

Blocking issues → owner bot:
- …
```
