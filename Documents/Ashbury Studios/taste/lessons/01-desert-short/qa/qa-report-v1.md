# QA: 01-desert-short ("The Seam")   v3   2026-11-30   Reviewer: 13 (Claude Sonnet 5)

**Result:** PASS (picture) · **Score:** 83/100 (advisory — personal hands-off piece, no pass mark) · **Hard fails:** none

Scope: `edit/01-desert-short-9x16-25s-v3.mp4` — 9:16, 1080×1920, 24 fps, 25.00 s, picture only (no audio track; real sound is blocked on an ElevenLabs key Robert must replace). Scored against the brief's own Look-and-sound line and `script/idea-card.md`, `blueprint.md`, `shot-cards.md` (shorts-and-series table, `quality-and-rights`), not the Ashbury-look table — this is Robert's own personal, non-commissioned piece.

Checked against 18 Critic's K1-r1, K1-r2, K2-r1 (stills, pre-motion). **No K3/K4 critic pass exists yet in `critic/`** for the finished v3 cut — see Open questions.

| Area | Score | Notes |
|---|---|---|
| Story | 27/30 | Idea card's single reveal (thin line of light → wall) holds end to end; the fall-from-nothing hook and the scale turn both land on the actual frames, matching K1/K2. Ends on the built image (wall + fade), as designed. Not higher: K1/K2 both note the scale-reveal is a known move, and course scale reads ~30% short of its own lock, so the wall is less overwhelming than the Shot Cards spec. |
| Craft | 19/25 | Stone texture is genuinely strong (course variety, pitting, no AI-glossy look). Two carried flaws visible in the final cut: the top third of the sand fall still reads as a smooth liquid sheet rather than dry sand (§7c risk, never fixed — frames ~f237–f325 on the contact sheet), and the sand cone at the wall's base is very regular/unbroken, one of the more "rendered" elements in frame. Continuity cut at 487 (shot 5 reroll) matches the held wall frame exactly — no visible seam. |
| Consistency | 12/15 | Wall, rock, walker scale (8.5% of frame) and horizon hold across the cut. One unresolved item: `blueprint.md`'s written y-geometry locks were never re-based after the ledge/notch moved, so five locks on paper now describe an abandoned frame — a documentation gap for 05, not something visible in the picture. |
| Look, words, sound | 8/10 | Two-colour palette holds in the final grade: warm/orange pixels ≤0.01% of frame, no title/caption needed (none in this piece). Grain and halation are deliberate approximations of the brief's spec, by the finisher's own note, not exact matches. Sound is entirely absent by design — see "What only sound can close" below; not scored down further since it's a known, flagged block. |
| Technical | 8/10 | `export_check` PASS on frame size (1080×1920), frame rate (24.000), codec (h264), duration (25.00s); FAIL only on "no audio track," expected and already logged by 09 as the one open line. Filename follows convention. No cover frame has been chosen yet — needed before this can go out. |
| Rights and risk | 9/10 | Pass 2 clear on all three things that actually block (below). Two administrative notes, not blocks: sound licenses are placeholder-only (expected — real audio is blocked on the key), and the AI tool commercial-use terms for this film's generators are not yet recorded in `bible/decisions.md`. |

## Rights and risk checklist (the three that block on Robert's own work)
- **Direct copying of a protected work:** none found. No lyrics, text, art, music or footage reused; no licensed clip.
- **Real person without consent:** none. The walker is an anonymous back-view silhouette — bare head, plain dark knee-length coat, no face, no markings. No real person's likeness or voice anywhere in the piece. Not Robert's clone.
- **Lifting from a movie, show or game (the Dune question — judged on the frames themselves):** **clear.** Reviewed the full contact sheet (`edit/01-desert-short-9x16-25s-v3-contact.jpg`) and the 4K master frame (`takes/c4-4k/f5-master-4k-t02.png`) directly. Found:
  - No sandworm or any creature, nothing moving under the sand, nothing hovering or flying.
  - Walker: bare head, plain dark coat, no hood, cape, robe, face wrap, tubing, armour or weapon — nothing that reads as a stillsuit or Fremen/Harkonnen dress.
  - Wall: flat coarse stone courses and one gap only — no insignia, carving, statue, doorway or writing.
  - Palette is monochrome grey/sand with a single pale cool-green line; no orange, amber, or orange-teal grading anywhere, which is the opposite of Dune's own visual signature.
  - Grepped every script, take-log and filename in the film folder for "Dune," "Arrakis," "Fremen," "Harkonnen," "Atreides," "stillsuit," "sandworm" etc. — the only hits are in the Critic's own discussion notes (meta-commentary), none in prompts, filenames, or captions.
  - **Verdict: what's borrowed is the register only — desert scale, monumental stillness, a small figure against a vast world — exactly what "inspired by" was scoped to cover. Nothing in the actual frames reads as a lifted shot, character, creature, or design.** This matches K1-r2's own read before motion was generated.
- **Trademarks:** no real brand name, logo, or packaging anywhere. N/A otherwise (no invented brand name is used in this piece at all).
- **Sound and music:** `sound/licenses.csv` has 7 rows, all in-house synthesized placeholders explicitly marked "not for release." No real sound is in the cut yet (see below).
- **Fonts:** none used — no titles or captions in this piece.
- **AI tool terms:** not yet recorded. Flagging once per film as the skill requires: `bible/decisions.md` has no entry confirming commercial-use terms and a checked date for Magi-2 (Higgsfield), Soul 2.0 / Nano Banana Pro (Higgsfield), or the ElevenLabs plan used on this film. Someone should confirm and log this before release.
- **Disclosure:** nothing has been posted (confirmed throughout `log.md`); no disclosure question yet. When this does go out on the personal account, it needs `brand_check.py --surface personal` on the caption/post copy only (never the picture or dialogue), and no clone disclosure applies since the clone isn't used here.
- **Client/confidential:** n/a — personal, non-commissioned, no client material in the folder.

## What only a sound pass can close
The picture alone cannot verify:
- R-003 cuts on sound, R-004's 16-frame fade read against audio, and the specific footfall placement 15 set at frame 232 (log, 2026-11-30) — these are picture/sound sync items that need the real mix to check.
- R-007 natural-presence-only rule: the cue sheet (`script/sound-cue-sheet.md`) and six placeholder beds are in-house synthesis, but no real licensed sound exists yet, so Pass 2's "every file has a row in licenses.csv" is only true for placeholders, not the delivered mix.
- The 18.3–19.5 s silence beat (built in the edit, brief says "costs nothing") still needs to be heard against real sound to confirm it reads as a held breath rather than a dropped track.
- Overall sync feel, pacing against sound, and whether the craft/consistency scores above move once real audio is in.

## Fixes
| # | Where | Problem | Fix | Owner |
|---|---|---|---|---|
| 1 | `edit/01-desert-short-9x16-25s-v3.mp4`, ~f237–f325 | Top of the sand fall reads as a smooth liquid sheet, not dry sand (§7c) | Grade/texture pass on the fall's upper third, or accept as a known carried flaw | 09 |
| 2 | Same file, wall base, f350+ | Sand cone at the base is very regular/smooth — reads rendered | Light texture break-up in the grade if cheap; otherwise accept | 09 |
| 3 | `script/blueprint.md` | Written y-geometry locks were never re-based after the ledge/notch moved | Update the five affected locks to match the settled frame (paperwork only, no re-render) | 05 |
| 4 | `bible/decisions.md` | No recorded commercial-use confirmation + date for Magi-2, Soul 2.0/Nano Banana Pro, ElevenLabs on this film | Log the plan and the date checked, once per generator | 15 |
| 5 | delivery | No cover frame chosen | Pick one still from the picture before this goes anywhere | 15/09 |
| 6 | `sound/` | Real sound still blocked on an ElevenLabs key | Robert replaces the key; 08 then generates the real cues and licenses.csv gets real rows | Robert → 08 |

## Checks run
export_check (v3, vertical): `PASS 1080x1920 · PASS 24.000fps · PASS h264 · PASS duration 25.00s · FAIL no audio track` (expected, logged by 09). brand_check: not applicable yet — nothing posted; caption/post copy will need `--surface personal` once a post exists.

---
HANDOFF
From: 13   To: Studio Director (Robert via G3)
Item: 01-desert-short
Done: QA pass on `edit/01-desert-short-9x16-25s-v3.mp4` — 83/100 advisory score, **no hard fails**, Dune-resemblance check on the actual frames clears (register only, nothing lifted), full rights and risk checklist in `qa/qa-report-v1.md`.
Needs: (1) real sound pass once Robert replaces the ElevenLabs key — several checks above can't close until then; (2) a cover frame chosen before delivery; (3) the two small grade/texture fixes and the blueprint paperwork fix above are optional polish, not blockers; (4) AI tool commercial-use terms logged in `bible/decisions.md`.
Open questions: no K3/K4 Critic review of the finished v3 cut exists yet in `critic/` (only K1/K2 on pre-motion stills) — brief.md's own gate line reads "G3 = 18's K4 pass + 13's QA with no block," so confirm whether 18 still owes a final pass on this cut, or whether Robert's "lean finish" note (2026-11-30, one 18 review + one 13 review at the end) already counts K2 as that review.
