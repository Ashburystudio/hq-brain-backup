# Script review — v3 — PASS   Round 3 of 3
Score: 85/100 · Hook: 8/10 · Automatic fails: none. (#2 B02 cleared; #8 reads-as-AI checked, not triggered; owner number rule: every figure has a cited row.)
script_check (170 wpm, run 2026-11-22 19:10, `PYTHONIOENCODING=utf-8`, log `ops/logs/script-critic-check-v3.txt`): `PASS (0 fail, 0 warn)` · 2,160 words · ≈ 12:42 · 43 blocks · promise at 0:50 · turns at 2:38 / 5:46 / 8:32 · 27 fact IDs, all present. As before, the checker does not read claim wording against the row; I did that by hand (below).

v3 fixes the automatic fail, settles the central 75-vs-four-fifths question in one place, and gives the 2022 reveal its surprise back. The voice tics are down to a level that reads as a narrator, not a template. It passes. The fixes below are polish for the Writer to make before lock. None of them reopens the review, and none needs a new round.

## Round-2 priorities — were they fixed?
| v2 priority | Status in v3 |
|---|---|
| 1. B02 "the buyer that had driven the price there" (auto fail #2) | **Fixed.** B02 now says short sellers' buying back took the price up, and attributes the Porsche link to CNBC ("bought up nearly all of Volkswagen's remaining free float… triggered the squeeze"), checked against `03-sources/2008-10-28_cnbc-vw-exxon.txt` and the F028 row. B17 adds Porsche SE's own 29 Oct statement that it was not active in the market, attributed as the company's claim. B01's order (short sellers scrambled, after a buying spree by Porsche) is Reuters' order. No line left hands the spike to Porsche. |
| 2. 75 vs more than four fifths (B09/B13) | **Fixed, answered once.** B09 attributes 75 to Porsche's stated aim and to the Act; B10 gives the Act's test; B13 turns it: at Volkswagen the bar sat above three quarters (F030). B39 "the same test Porsche aimed at" stays true because it says *aimed at*. One leftover: B14's last sentence half-unsays B13 (fix 1 below). |
| 3. 2022 reveal spoiled / contradictory (B33–B37) | **Fixed.** The 19.5bn and dividend loop moved to B37, after the buyer is revealed. B35 now says "none of those shares went to the public" instead of "none of it was for sale", so it no longer contradicts B36's "Volkswagen was the seller". B35 cites F022 for the 29th. |
| Voice (7 not-X-but-Y, ~8 staged openers) | **Fixed enough.** My count is 5 not-X-but-Y lines, 2 of them needed for accuracy (see Voice). Of the 8 staged openers, 6 are gone, and the 2 left are the board segments, which the bible requires. |

## Top 3 priorities (polish before lock, not blocking)
1. **B14 undercuts B13.** B13 says that at Volkswagen in 2008 the bar "sat above the Act's three quarters". B14 then says "what the section required in 2008 cannot be read off the page we have." A careful viewer hears the answer and then hears it taken back. F016 already holds the fact that settles this: the CJEU release says Germany's Dec 2008 law repealed the vote cap and board seats and *maintained* the lower-blocking-minority provision, so it was in force before December 2008. What good looks like: B14 says the provision predates the 2009 wording and survived the 2013 case, with a source, or keeps a shorter caution that only applies to the exact wording, not to whether the bar existed. Keep the word count the same or lower (see the runtime note on B28).
2. **B28/B35 "float … in two halves".** The Porsche SE purchase was a private sale, not part of the float. F022 calls them "two blocks" of one sale. B28 should say Volkswagen *sold* the carmaker's shares in two halves (or blocks), so B35's "the other half" refers to something B28 actually set up. This is a change of one or two words.
3. **B37 "The second tranche was settled against its share of that dividend."** The viewer was never told there was a first tranche, so the line will be lost at narration speed. F021 supports saying that part of the price (EUR 3.0bn of it) was paid by offsetting Porsche SE's share of the special dividend. Say it that way. Then the next sentence ("part of what Volkswagen collected came back to the buyer") lands as the payoff it is meant to be.

## Scores
| Criterion | Score | Why (one line) |
|---|---|---|
| Hook /15 | 13 | Spike, "most valuable" verbatim, short sellers and Porsche in 22 s, and the mechanism by 0:35; line 1 still opens on a bare price |
| Clarity /10 | 8 | 75/80 resolved; share classes clear; B14 caution, B28 "float", B37 "second tranche" and the duplicated March-2008 line (B04/B21) cost a point each at the margin |
| Momentum /15 | 12 | B33 no longer drains the reveal; B10–B16 is still about 2:10 of law and arithmetic in a row, which carries the middle |
| Re-engagements /10 | 9 | Real turns at 2:38, 3:48 (B13), 5:03, 5:46, 7:47, 8:32, 10:02/10:11; B28 is only 2 s inside the 9:00 window |
| Educational clarity /10 | 9 | Thresholds, share classes, the blocking minority and the 2008/2022 mirror can all be redrawn from memory |
| Ending /10 | 8 | B42 answers 2008 in one clause, then today; one maxim; B43 asks one specific question and cuts fast |
| Voice /10 | 8 | Dry, short, no banned phrases, no advice, no announced lessons; three rhetorical contrasts and three maxims are at the ceiling |
| Visual potential /10 | 9 | The map moves at every control shift, one wow (B36), "smug" figure gone; B39 bar mismatch (see fixes) |
| Packaging delivery /10 | 9 | It is the video the title sells; the "how" pays off 5:03–5:28 and the title phrase is said verbatim twice |
| **Total** | **85** | Threshold 80 and hook ≥ 8: both met, no automatic fail → PASS |

Hook /10 = 8: specific, true, matches the thumbnail, and names Porsche and the mechanism inside B01–B02 in Reuters' and CNBC's own order. Same deduction as round 2: line 1 is a price with no stakes until line 2. Not a blocker.

## Line-level fixes
Direction only; the Writer owns the words. Do not add net words before B28 (see Runtime).
- **B04:** "In March 2008 it said it had decided to acquire a majority…" F017 carries the decision date (3 Mar 2008) from Porsche's 2016 account, and the March-2008 statement as "not seeking 75%". Safer: "In March 2008 it decided to acquire a majority…; it said then it was not seeking 75 percent…"
- **B11:** still two sentences that repeat B08 and B02 (HSBC's squeeze line, Porsche's domination-agreement aim). Optional: fold the HSBC line into B08 and drop the block. That saves about 9 s, but it would move B28 out of the 9:00 window, so only do it if the cut is balanced after B28 or B28 is re-checked.
- **B13:** "Lower Saxony's stake decides the rest of this story" is a mild signpost. Fine as is.
- **B14:** priority 1.
- **B21, last sentence:** "Porsche had said that in March 2008 there was no intention to raise its stake to 75 percent of the votes." B04 already says this, and here it reads as an extra defence argument after the acquittal. It is correctly attributed and dated, so it's legal either way. Cutting it saves about 5 s after B28's window starts; it doesn't affect B28. "Of the votes" isn't in F017 ("75%" of the holding); if the sentence stays, drop "of the votes".
- **B28:** priority 2.
- **B34:** the Writer flagged "the Volkswagen Law covers Volkswagen" as an absence claim. It is acceptable as written: it is tagged ANALYSIS, says "that reading is ours", and claims only "the bar we can point to", which fits F025's open note (Porsche AG's articles and shareholder agreement were not read). Don't strengthen it.
- **B37:** priority 3.
- **B39 (visual/map):** state-15 shows the 2008 gauge "against a three-quarters bar", but B13's map moved the Volkswagen bar to more than 80%. Narration is right (it compares Porsche's 2008 *aim*), but the picture would undo B13. Show the 2008 gauge with the 75% aim line and the >80% statute bar both visible, or label the 2008 bar "PORSCHE'S AIM: 75%". This is for the Visual Director; flag it in the cue.
- **B40:** good; the wedge caveat to the Visual Director is right.
- **B42/B43:** good. Keep.

### Voice / humanizer pass
I ran `humanizer` on all narration. There are no banned phrases, no second-person advice, no announced lessons, no stock AI words, no forced triads and no dash habit.
- **Not-X-but-Y, 5 (my count):** B09 "74.1 is not 75", B14 "That is not a golden share. It is a line in a statute", B15 "A share count means nothing by itself. It means something next to a threshold", B20 "a limit, not money already borrowed", B42 "Owning isn't controlling". B14 and B20 are needed for accuracy, which leaves three rhetorical ones (B09, B15, B42). The other "not" lines (B04, B17, B21, B22, B25, B30, B33) are plain factual negations. They are not contrasts.
- **Staged openers:** only the two board segments (B12, B40), which the bible requires.
- **Maxims:** three (B15, B23, B42), at the ceiling. Don't add a fourth in the polish.
Automatic fail #8 is not triggered.

## Owner constraints (rechecked by hand)
| Constraint | Result |
|---|---|
| "at its intraday peak, by market value" verbatim | ✓ B01 and B18 |
| No VW closing price | ✓ B17 gives a percentage change only; B01/B18 give Exxon's close, which is allowed |
| F006 / F027 / F034 absent | ✓ none cited, no size ratio (B02 uses NYT's "much larger", F031) |
| 53.3% and 74.1% never in one narration block | ✓ 74.1 in B03/B06–B10; 53.3 in B40/B42; B42 says "the 2008 holding" with no number |
| Diess once (F026 wording) | ✓ B29 only, "gave no reason", Blume kept both jobs |
| B21 criminal acquittal only, no civil suits, no "final" | ✓ suspicion → court → date → both names only in the acquittal sentences → judge's words; no civil cases, no "final" |
| B07 disclosure on 26 Oct 2008, no concealment framing | ✓ "Porsche disclosed both pieces itself, on the 26th of October 2008" |
| 2008 buyer is Porsche SE | ✓ B04 names Porsche Automobil Holding SE |
| Every figure has a cited row | ✓ including B21's 75 (F017 now in SOURCES) |

## Fact checks
14 claims checked against `03-factsheet.md`. ✓src = also checked against a saved source file.
| Block | Claim | Cited | Verdict |
|---|---|---|---|
| B01 | short sellers scrambled, after a buying spree by Porsche | F028 | OK (Reuters wording) |
| B02 | CNBC: Porsche bought nearly all remaining free float, which triggered the squeeze | F028 | OK, attributed ✓src (CNBC 28 Oct 2008) |
| B08 | published because of "by far more short positions than expected", settle "without rush" | F032 | OK, attributed as Porsche's statement |
| B09 | 75 = Porsche's stated aim, paving the way to a domination agreement; 75 in the Act | F032, F017 | OK, now attributed |
| B13 | VW Law: >4/5 where the Act asks 3/4; 20 blocks vs 25 | F030, F016 | OK; see priority 1 on B14 |
| B17 | Porsche SE: not active in the market during the price movements | F028 | OK, company claim, attributed and dated in the visual |
| B21 | acquittal 18 Mar 2016; same charges rejected vs Haerter; judge's words | F029, F010, F017 | OK |
| B29 | Diess leaves end Aug; Blume from 1 Sep; no reason given | F026 | OK |
| B32 | EUR 82.50 top of range; trading 29 Sep; EUR 9.4bn; 12.5% sold, no votes | F022, F023 | OK |
| B35 | signed eleven days earlier (18 → 29 Sep) | F019, F022 | OK |
| B36 | 25% + 1 ordinary share; VW seller; +7.5%; EUR 10.1bn "Porsche SE said" | F019, F020 | OK |
| B37 | 19.5bn from both blocks, 49% special dividend; ~7.1bn debt; part of the price offset against dividend | F022, F021 | OK on content; wording, see priority 3 |
| B38 | VW remains majority shareholder; kept 75% of votes less one share (ours) | F019, F023 | OK (AP "will remain the majority shareholder"; arithmetic labelled) |
| B39 | Reuters: blocking minority in the untraded voting shares; link to the threshold is ours | F025, F017, F019 | OK, labelled |

## Runtime
12:42 at 170 wpm. The stated visual holds (B12 4 s, B20 4 s, B23 2 s, B38 2 s, B39 3 s, B40 4 s, B41, B35's beat) add about 20 s if they sit on top of narration, which puts the cut near 13:00. Two consequences for the Writer and the Editor:
- **B28 window:** B28 is at 8:32, 2 s inside the 8:30–9:30 window. Any net cut before it (B11 fold, B14 trim) pulls it out unless the same time is added back before B28. Holds placed before B28 in the cut push it later, which is safe.
- **13:00 line:** if the finished cut runs past 13:00, the checker wants a turn near 12:00. B41/B42 (11:48/12:04) are tagged as lesson/close, not reengage. If that happens, the Edit Critic should judge whether the B42 return of the 2008 gauge works as that turn.

## What's working (keep it)
- B01–B02 is now the cleanest cold open across all three versions: verbatim title claim, Exxon in one currency, then the mechanism in Reuters' and CNBC's order, all attributed.
- B09→B10→B13 is a real three-step build: Porsche's number, the Act's number, then Volkswagen's higher number. That is the episode's lesson, and it lands as a turn.
- B17 carries Porsche SE's own statement next to the squeeze, which is fair and strict-mode correct.
- B21 is still a model allegation-with-outcome block.
- B35 → B36 → B37 → B38 → B39 is now in the right order, and the wow (one share across the line) has its surprise back.
- Labelling discipline (B07, B10, B16, B31, B34, B38, B39) and the change log are accurate. The change log maps every round-2 item and is easy to audit.
