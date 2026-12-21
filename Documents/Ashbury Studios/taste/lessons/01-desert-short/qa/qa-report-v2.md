# QA: 01-desert-short ("The Seam")   v2 (delta)   2026-12-01   Reviewer: 13 (Claude Sonnet 5)

**Result:** PASS (picture) · **Score:** 84/100 (advisory, +1 from v1's 83 — personal hands-off piece, no pass mark) · **Hard fails:** none

**Scope — delta only, per Studio Director's brief.** `edit/01-desert-short-9x16-25s-v4.mp4` replaces v3. Only shot 5 changed (frames 487–599): new wider take `takes/c5/s5-t03.mp4`, built from a Nano Banana Pro edit of frame 486 plus local fixes (start frame `takes/c5/frames/start-end/s5-start-v4.png`), cut at frame 486. This report checks only: rights/risk on the new shot 5, disclosure and licences, and `export_check` on v4. Everything else in `qa-report-v1.md` (Story 27, Consistency 12, Look/words/sound 8, Technical 8) stands and was not re-walked.

## 1. Rights and risk — new shot 5 only
Reviewed directly: `takes/c5/s5-t03-contact.jpg` (master-486 vs. new-frame side by side, plus the f12–f129 strip) and a 4x crop on the walker (`qa/v2-evidence/walker-crop-v4.png`).

| Item | Finding |
|---|---|
| Creature | None. No sandworm, nothing under the sand, nothing moving or hovering. |
| Insignia / carving / writing on the wall | None. Coarse stone courses and the one ledge only, same as the master. |
| Hood / cape | None. Bare head; the coat is a plain knee-length drop with no flare or billow — reads as a coat, not a cape. |
| Weapon | None visible, no held or carried object. |
| Face | None visible — strict back view, no three-quarter turn, no profile. |
| **Named item — back-on walker, ~x 41, still, ~3% of frame height** | **Clear.** Walker sits left of the wall's centre line, legs together and feet planted (not mid-stride), matching `shot5-wide-card.md`'s "figure still" spec. Checked the contact sheet's f12→f129 strip: screen position doesn't shift before the haze covers the figure around f53–60 — camera-locked and static, not a figure in motion. Per the ruling in `plan.md` ("What separates shot 5 from the centred walking-away cliché... stillness does most of the work, and the offset does the rest"), both conditions hold here: the figure is stationary and sits off the gap's centre axis, not dead-centre. **Does not read as the banned "centred walking away" image.** |
| Foreground rock | **Improved over v3/master 486.** The old master frame carried a small rock at bottom-left, banned from shot 5 by the blueprint and flagged by 18 in K4-r1 as a carried-over defect. The new wide frame has empty dark ground there — rock is gone. |

No film/book names, logos, or real-brand material anywhere in shot 5 or its filenames/prompts (unchanged from v1's grep). Dune-resemblance verdict from v1 (register only — scale, stillness, a small figure against a vast world; nothing lifted) still holds; nothing in the new wider framing moves that judgment — if anything, pulling back from the walker and dropping the foreground rock reduces resemblance further, since the frame now reads as even more tightly in register ("a small figure before monumental stone"), not as a specific recreated shot.

## 2. Disclosure and licences — unaffected
- `sound/licenses.csv`: still 7 rows, all in-house placeholder synthesis, "not for release" — unchanged since v1. No new audio touched this film between v1 and v4 (log.md: 08's only entry since v1 is a failed ElevenLabs key re-check, 0 credits, no new stems).
- `bible/decisions.md`: no entry for this film — AI tool commercial-use terms are still unlogged (same open item as v1, fix #4 below, unaffected by the shot 5 change).
- Disclosure: nothing posted (confirmed in log.md through 2026-12-01); no personal-account post exists yet, so no `brand_check.py --surface personal` is due yet.

## 3. export_check — v4
```
PASS frame 1080x1920 (ratio 0.562, target 0.562)
PASS frame rate 24.000
PASS video codec h264
INFO duration 25.00s
FAIL no audio track
```
One line only, and it's the expected one (silent picture; real sound still blocked — see below). Matches v1's result exactly.

## Sound — still blocked
Unchanged since v1: real sound is blocked on Robert's ElevenLabs key (`sound/mix-sheet-v1.md`, log.md 2026-12-01 07:22 — key re-check failed, 400 `api_key_id_used_as_api_key`, a key ID was saved instead of the `sk_` secret key). Placeholders are timing-only, not for release. Robert needs to replace the key before 08 can generate real cues and real rows land in `licenses.csv`.

## Score delta from 83
| Area | v1 | v2 | Why |
|---|---|---|---|
| Story | 27/30 | 27/30 | Out of scope this pass — carried from v1. |
| Craft | 19/25 | **20/25** | 18's K4-r1 craft finding (487 near-match jump cut + banned foreground rock in shot 5) is fixed by the new wider take: different, clearly wider camera beside master 486, rock gone, no visible seam at the 486→487 cut. +1. |
| Consistency | 12/15 | 12/15 | Out of scope — carried from v1. |
| Look, words, sound | 8/10 | 8/10 | Out of scope — carried from v1. |
| Technical | 8/10 | 8/10 | export_check result identical to v1 — carried. |
| Rights and risk | 9/10 | 9/10 | Same open administrative note as v1 (AI tool terms unlogged); the three hard blocks stay clear. Carried. |
| **Total** | **83** | **84** | |

## Fixes (open, carried from v1 unless marked new)
| # | Where | Problem | Fix | Owner |
|---|---|---|---|---|
| 1 | `edit/01-desert-short-9x16-25s-v4.mp4`, shot 5 | **New** — dark soft patch, lower-left ground (09's own note in log.md, from the v4 take) | Grade/texture pass if cheap, or accept as a known carried flaw | 09 |
| 2 | `edit/...v3/v4.mp4`, ~f237–f325 | Top of the sand fall still reads as a smooth liquid sheet | Grade/texture pass, or accept | 09 |
| 3 | `script/blueprint.md` | Written y-geometry locks not re-based after the ledge/notch moved | Update the five affected locks | 05 |
| 4 | `bible/decisions.md` | No recorded commercial-use confirmation + date for Magi-2, Soul 2.0/Nano Banana Pro, ElevenLabs | Log plan + date checked, once per generator | 15 |
| 5 | delivery | No cover frame chosen | Pick one still before this goes anywhere | 15/09 |
| 6 | `sound/` | Real sound blocked on an ElevenLabs key | Robert replaces the key; 08 generates real cues | Robert → 08 |

## Checks run
export_check (v4, vertical) — above. brand_check: still not applicable, nothing posted. Direct frame review of `takes/c5/s5-t03-contact.jpg` and a 4x crop of the walker (`qa/v2-evidence/walker-crop-v4.png`); grepped film folder again for film/book/brand names — no new hits since v1.

---
HANDOFF
From: 13   To: Studio Director (Robert via G3)
Item: 01-desert-short
Done: Delta QA on `edit/01-desert-short-9x16-25s-v4.mp4` (shot 5 only). **PASS, no hard fails, 84/100 advisory (+1 from 83.)** New shot 5 clears rights/risk in full (no creature/insignia/hood/cape/weapon/face; the named back-on walker at x~41, still, reads as the offset-plus-stillness design, not the banned centred-walking-away image); the foreground rock 18 flagged in K4-r1 is also gone. Disclosure and licences unaffected — nothing posted, sound licensing unchanged. export_check on v4: same single expected FAIL (no audio track).
Needs: real sound pass once Robert replaces the ElevenLabs key; a cover frame chosen before delivery; AI tool commercial-use terms logged in `bible/decisions.md`; the two small grade/texture notes above (new lower-left patch, sand-fall texture) are optional polish, not blockers.
Open questions: none from this pass. (Note, not a block: a `k4r2-evidence/` folder exists in `critic/` with frames up to f575 but no `K4-r2.md` has been written yet — if 18 is running a second K4 round on this same v4 cut, its result should be checked once filed, though nothing in it changes this report's rights/risk clearance.)
