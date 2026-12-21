# Script review — v1 — FAIL   Round 1 of 3
Score: 70/100 · Hook: 7/10 · Automatic fails: #2 unsourced claim (beyond the cited row), #1 legal (motive stated as fact; named executives without their acquittal; "any of this" overclaim). Not counted: #8 reads-as-AI (borderline, see Voice).
script_check (170 wpm, run 2026-11-19): `PASS (0 fail, 0 warn)` · 2,176 words · ≈ 12:47 · 43 blocks · promise at 0:36 · turns at 2:37 / 5:40 / 9:03 · 22 fact IDs, all present. The checker does not read claim wording against the row, does not check allegation→outcome or quotes (column order differs), and cannot see the missing fact IDs below. Its PASS is not a content pass.

This is a strong draft with a real spine (thresholds, share classes, the 2008/2022 mirror). It fails on a short list of claims that go further than the fact sheet, and on one legal-wording cluster. Every item is fixable in one round; none needs a rebuild.

## Owner constraints (brief items 1)
| Constraint | Result |
|---|---|
| "at its intraday peak, by market value" verbatim | PASS, B01 and B18 (grep: 2 hits) |
| No VW closing price | PASS as a figure. **But** B02/B18 state "did not hold the title to the close" — see priority 2 |
| F006 and F027 absent | PASS as IDs (grep 0/0). F006's substance returns visually in B02, see fix B02-c |
| 53.3% (2025) and 74.1% (2008) never mixed | PASS in narration (no block has both). Caution on B42 visual 2, see fix B42-b |
| 2008 Porsche SE is the buyer | PASS (B04, B06, B25, B27) |
| Diess named only in the single F026 line | PASS (B29; 1 occurrence). Wording matches F026, no reason, no "ousted" |
| No 2020 / 2023–25 act | PASS. 2020 only inside the F011 clause (B22); 2023 only as closing date (B37); 2025 only in the requested closer |
| €10.1bn / €7.1bn attributed to Porsche SE | PASS (B36 "Porsche SE said the total came to", B37 "Porsche SE said it raised"). |
| Packaging "a fraction of its size" | Not in narration (PASS). **Reappears as a visual** in B02 ("911 silhouette … small, parked beside a vast factory silhouette"), unsourced per F006 |

## Top 3 priorities (fix these first)
1. **Claims that go beyond their fact row (automatic fail #2), mostly in act 1 and the squeeze.** Blocks B02, B10, B16, B17, B18, B24, B34 (plus short-seller claims in B12/B16/B17 with no fact ID at all). Good looks like: every causal or "could/could not" sentence says only what the row says, or carries "our reading" the way B11 and B39 already do. List under Line-level fixes; the most serious are:
   - "did not hold [the title] to the close" (B02, B18): F004 shows only that the close was below the peak. By our arithmetic, 945 EUR × 295,089,818 ordinary shares ≈ 279bn EUR, or ≈ $348bn at CNBC's implied 1.248 rate, which is above Exxon's $343bn Monday close; Exxon's Tuesday close is not in the fact sheet. So the claim is unpinned and may be wrong. Reuters' own word is "briefly". Use that.
   - "It was not a government and not a hedge fund that put it there" (B02): Reuters' headline and lede say short sellers (hedge funds were among them) buying to cover is what lifted the price. This reads as contradicting the source.
   - "At 74.1 it could not [put one to a vote]" (B10): F017 labels this ANALYSIS and its statute quote is "three quarters of the capital **represented** at the vote", which the script itself repeats one sentence earlier. Anyone can put a motion to a vote; and 74.1% of total shares is more than 75% of a lower attendance. Also the 31.5% was cash-settled and carried no votes. State what the statute requires and label the rest "our reading".
   - "They no longer controlled it on their own" (B24): Qatar bought 10% of the ordinary shares, so the families kept 90% of them. F012 pins only the 10%. Nothing in the sheet says control was shared.
2. **Legal wording (automatic fail #1), cluster at B07, B16, B20, B21.** Per `legal-and-fairness` s.2 and F010 ("name only with the acquittal"):
   - B16 "did something Porsche had not set out to announce" states Porsche's intent as fact (the intent question is what the criminal case was about). Cut or attribute.
   - B20 names Wiedeking and Haerter in a sentence about leaving, with no acquittal in the sentence; the allegation arrives next block and the juxtaposition invites "they left because". F010: reasons not pinned. Fold the acquittal into the same breath, or drop the names in B20 and name them once in B21.
   - B21 "No court has found wrongdoing by either man in any of this" is wider than the source. Reuters 2016 notes pending civil suits, and F027 (not in the script, correctly) says a $5.3bn civil case was dismissed at first instance with appeal status unknown. "In any of this" is not pinned. Narrow it to what is saved: the Stuttgart court acquitted them on the manipulation charge, and add the denial the sources have (Reuters: judge said "The board had no secret plan"; Porsche said it had not intended 75% early). Also: the saved Reuters passage names only Wiedeking as acquitted; Haerter's acquittal needs a saved passage (see Researcher asks).
   - B07 "without a name anywhere on the register" plus the visual "one line conspicuously blank" insinuates concealment, which is the allegation the court rejected, and the script never says Porsche disclosed the options on the 26th. Owner stance on legal questions is "ask, don't silently cut": see NEEDS OWNER below.
3. **The squeeze, the thing the title sells, has no fact ID and lands at 5:05.** Blocks B12, B16, B17. The title is "How Porsche Briefly Made VW the World's Most Valuable Company", but the mechanism (short sellers had borrowed shares, free float under 6%, they had to buy) is carried only by F007/F015 and the writer's reading, and the explanation arrives five minutes after the promise (after share classes, options, domination agreement). Good looks like: the Researcher adds a sourced row for the squeeze (Reuters 28 Oct 2008: "short sellers … scrambled to find shares", "less than 6 percent of VW voting stock still floating"; CNBC: 12.9% of shares on loan per Data Explorers/FT), and the Writer moves one or two sentences of the mechanism up to B03 or B04 so the "how" starts before 2:00, then B17 pays it off. Trim B05–B07 to make room (see runtime).

## Scores
| Criterion | Score | Why (one line) |
|---|---|---|
| Hook /15 | 10 | Specific and true, matches the thumbnail, but sentence 1 is a bare number and Porsche is not named until 0:36 |
| Clarity /10 | 6 | B05 counts are 2024 numbers in a 2008 setting; B10 "represented" vs total; cash-settled options carry no votes, never said; two different 80% rules (VW Law B13, 2009 articles B22) not distinguished |
| Momentum /15 | 10 | Squeeze payoff at 5:05; B05–B07 are three explainers in a row (1:24–2:18); act 3 is dense but moves |
| Re-engagements /10 | 8 | 2:37, 5:40, 7:30, 10:10 are real turns; 9:03 (B31) is an explanation, not a turn |
| Educational clarity /10 | 7 | Thresholds and share classes are redrawable; B15 recap list and three maxims; accuracy gaps above |
| Ending /10 | 7 | B03 question answered by B09–B16 (2008) and B40–B42 (today), but B42 answers with 53.3/20 numbers, not the 74.1 question; payoff block starts 34 s before the end |
| Voice /10 | 7 | Avg sentence 11.6 words, none over 30, no banned phrases, no second person; but ~9 "not X, Y" contrasts (see line fixes) |
| Visual potential /10 | 8 | Concrete, drawable, map state at every shift, one wow (B36); currency-bar bug in B18, F006 visual in B02 |
| Packaging delivery /10 | 7 | Spike and "most valuable" by 0:15; Porsche's role not shown until 0:36; "how" at 5:05 |
| **Total** | **70** | Threshold 80 and hook ≥ 8: not met |

Hook /10 = 7: the first line is accurate and ties to the thumbnail's spike, but "touched 1,005 euros" means nothing until line 2 (about 0:08), and the Porsche link in the title is missing from the first 35 seconds. A hook that names Porsche and the spike together by 0:15 would reach 8. (Writer's rejected hook #2 gives away act two; hook #4 ties better to Exxon but not to Porsche. A single clause naming Porsche inside B01/B02 is the smaller fix.)

## Line-level fixes
Direction only; the Writer owns the words.
- **B01/B02-a:** "It held the title for part of one morning" — "morning" has no source (NYT "11:10 a.m." is for a different datapoint; CNBC "early in the morning" is the price, not the title). Use Reuters' "briefly".
- **B02-b:** "not a government and not a hedge fund that put it there" — see priority 1; also the first of the not-X contrasts. Drop the sentence, or say what Reuters says (short sellers forced to buy after Porsche's buying), with a fact ID.
- **B02-c:** visual "911 silhouette … small … beside a vast factory silhouette" re-creates the F006 size claim. Note for the Researcher: the saved NYT 2012 piece says Porsche attempted to acquire "Volkswagen, a much larger company" (`2012-07-05_nyt-dealbook-vw-buys-porsche.txt`, line 10), a tier-1 line F006 missed. Either get that into the sheet as a row and keep the visual, or equalise the silhouettes.
- **B02:** "owned by two families" — F-sheet supports "the Porsche and Piëch families"; say that, as B04 does. Also "a holding company … built around a sports-car maker" has no fact ID on it (cite F007/F018).
- **B03:** "they are still running Volkswagen today" — "running" overclaims; B41 shows a veto and a controlling holder, which is not "running". Say "still decide who controls Volkswagen" or similar, only if the closer supports it.
- **B03/B09:** "owning most of Volkswagen" (B09) — Porsche held 42.6% outright; "rights to most" is accurate.
- **B05-a:** "295 million ordinary and 206 million preferred" is VW AR 2024 (F014). In an act-one 2008 context the viewer will read it as 2008; the preferred count rose after 2008. Add "today" or "at the end of 2024" and move it to the B40 setup if it can wait.
- **B05-b:** "Preferred shares … carry a claim on the dividend instead" — definitional, not in any fact row; ordinary shares also receive dividends. Soften to "no vote" (F023) or get a row (AktG s.139) from the Researcher.
- **B05-c:** "Every percentage in this story belongs to one class or the other" — B40's 31.9% is all shares combined, so it belongs to neither. Reword.
- **B07:** see priority 2. Also "A cash-settled option is a bet" and "holder … paid the difference in cash if the price rises" are definitions with no row; either add a row or keep to F007's "cash-settled options over a further 31.5 percent". The missing explanation viewers need is the one the sheet does support: cash-settled options carry no votes, so Porsche would have had to turn them into shares to vote them. Without that, "74.1" vs "42.6" reads as a contradiction later (B10).
- **B08/B03:** keep "rights to"; good. State once that the 74.1 is the channel's sum (F007 note) — B03 or B08 does it by implication only ("Add the two together") which is fine.
- **B10:** see priority 1. Also reconcile with B13/B15: B15 says "75 to direct the company. More than four fifths for the big resolutions", but B13 does not say which resolutions the VW Law's four-fifths covers, and B22 says the 2009 articles raised 75% resolutions to 80%. A viewer cannot tell whether a domination agreement at VW needed 75% or 80% in 2008. The sheet cannot settle it (F017 notes only that the state's veto on "those resolutions" held to 80%). Ask the Researcher to pin the full text of VW-Gesetz s.4(3) (which resolutions) before the Writer re-explains.
- **B11:** good, correctly labelled. Keep.
- **B14:** last sentence ("In October 2008, Lower Saxony held 20.1 percent") duplicates B12 and is stranded after the 2013 date. Cut or move up.
- **B15:** "75 to direct the company. More than four fifths … Twenty percent to block them." reads as a three-item recap, close to a takeaway list (owner tone rule). Fold into one observation after the numbers or cut; B42 repeats the same three bars.
- **B16-a:** "did something Porsche had not set out to announce" — priority 2 (motive as fact).
- **B16-b:** "not for sale at any price" — characterises Lower Saxony's and Porsche's intentions; no row. Use the sourced framing: free float under 6% (Reuters), once a row exists.
- **B16-c:** "a great many investors had sold Volkswagen shares short" and "than the market had assumed" — no fact ID (sources cite F007, F015, which don't carry it). Needs the squeeze row.
- **B17:** "most of the ordinary shares were locked up" — arithmetic is 62.7% (ours); say so or cite the row. "93 percent in a single day" matches F001 (NYT).
- **B18-a:** visual "296 BN EUR beside 343 BN USD" with the brass bar taller mixes currencies; 296 is smaller than 343. Compare 370 BN USD beside 343 BN USD (F002/F003), or show the euro figure alone.
- **B18-b:** "did not hold the title to the close" — priority 1.
- **B19:** "Then the attempt stopped." gives no cause. Reuters (F007): the financial crisis "caused creditors to close in on its mounting debts". Add that clause; and say the debt came from the takeover (NYT: "The botched takeover left Porsche with around 10 billion euros of debt").
- **B20:** chronology jumps back (Nov 2009 credit line, then 23 Jul 2009 departures). Reorder, and see priority 2 for the naming.
- **B21:** priority 2. Tone note: no dry wit anywhere near court outcomes (bible s.2); the block is clean.
- **B22:** "the two companies approved" — F011 is Porsche SE's release (SINGLE-SOURCE). Attribute: "Porsche SE said its board approved…".
- **B23:** "Volkswagen survived the approach and raised the bar" — judgment of outcome; and the 80% is in force today per AR 2024 Art. 25(2), so cite F016 beside F011. Fine otherwise.
- **B24:** priority 1. Also "THE NEXT DAY" is correct (13→14 Aug).
- **B29:** correctly neutral. It sits oddly in the middle of the IPO setup; if the owner wants it, one beat of connection (the dual role at Porsche) would make it read as part of the control story. Not a fix required.
- **B33:** the 49% / 19.5bn loop is one of the lowest-value blocks in act 3 (see runtime); keep only if it earns the "money came back to the buyer" observation, which is good.
- **B34-a:** "never listed" — Reuters says "untraded" (F025). Use that.
- **B34-b:** "Whoever holds them decides what happens at the carmaker" — overclaims and contradicts B39 ("It is not control"). F025: do not list vetoes. Cut or say "can vote on".
- **B36:** six figures in 23 s (18 Sep, 25%+1, 7.5%, 88.69, 10.1bn). Keep 25%+1, 10.1bn, the date; the per-share arithmetic can sit on screen only.
- **B38 visual:** "stack of three hundred" is a number without a fact ID; show an unlabelled stack.
- **B39:** "It is not control. It is the power to stop." — not-X-Y contrast; also true and good. Keep one of the two sentences.
- **B40:** note for Visual Director: 53.3% × (295.09M / 501.30M ordinary share of all shares) ≈ 31.4%, not 31.9%. The 0.5-point difference is Porsche SE's preferred shares (it holds some). The narration ("The gap … is the preferred shares") is fine; do not build a wedge that implies the two numbers reconcile exactly.
- **B42-a:** "can still stop the resolutions that matter" — F016 says "key shareholder resolutions" or "important resolutions" (CJEU); "that matter" is looser. Keep close to the row.
- **B42-b:** visual 2 puts the 2008 74.1 gauge into the same block as the 53.3 gauge. F017 forbids putting them side by side as a trend. Keep the inset dated and clear 53.3 from frame before it comes in.
- **B43:** "a veto that nobody can buy out" — "a veto" is wider than F016's blocking minority on key resolutions; "nobody can buy out" has no row. Keep to F016. Visual says "six words"; the question is not six words.

### Voice / humanizer pass
Checked narration with `humanizer`. No banned phrases, no second-person advice, no announced lessons, no stock AI words, average sentence 11.6 words, nothing over 30. The one pattern: **not-X-but-Y contrasts**, at least nine in 2,176 words — B02 ("not a government and not a hedge fund"), B06 ("not shares at all"), B07 ("a bet, not a purchase"), B09 ("75 is not a number anybody at Porsche chose"), B14 ("not a golden share. Nobody handed…"), B20 ("a limit, not money already borrowed"), B30 ("could buy earnings … could not buy a say"), B34, B39. Each is individually defensible (B14 and B20 are needed for accuracy). Together they are a tic and, with the staged one-line turns ("Then the attempt stopped.", "And it has held up.", B35's teaser), they are the closest thing here to reading as AI-written. Not scored as automatic fail #8 in round 1; vary half of them. If round 2 still reads this way it will be.

### Tone rule (owner, bible v1.3)
No second-person advice (grep: "you/your" only in the section label). No announced lesson. Maxims: B15 ("A share count means nothing by itself."), B23, B42 ("Owning isn't controlling."), each after its numbers, which the bible encourages. Three is the ceiling: the B15 recap list should go (see above) and B42 should not restate it.

## Fact checks
Brief item 2: at least 10 spot-checked against `03-factsheet.md` and, where saved, the source file.
| Block | Claim | Cited | Verdict |
|---|---|---|---|
| B01 | 1,005 euros on 28 Oct 2008 | F001 | OK (NYT 1,005.01; Reuters "as much as 1,005") |
| B01/B18 | Exxon $343bn, closed the day before | F003 | OK (Monday 27 Oct close, three sources) |
| B02/B18 | 296bn EUR, about $370bn, Bloomberg's figures | F002 | OK. Arithmetic check: 1,005.01 × 295,089,818 ordinary shares = 296.6bn EUR, so "voting stock" basis is right |
| B01/B02/B18 | "did not hold the title to the close" | F004 | **NOT SUPPORTED as stated** (F004 pins a lower close, not loss of the title; our arithmetic says the close may still have exceeded Exxon's Monday value) |
| B03/B08 | 74.1% = 42.6 held + 31.5 options, needed 75 | F007, F017 | OK (our sum, Reuters "74 percent"); correct to say "rights" |
| B04 | March 2008: decided on majority, not seeking 75%, Lower Saxony 20% | F017 | OK (Reuters 2008 and 2016) |
| B10 | "At 74.1 it could not" | F017 | **BEYOND ROW** (statute says capital represented; ANALYSIS label) |
| B13/B14 | VW Law >4/5, 25% standard, ECJ 22 Oct 2013 | F016 | OK (VW-Gesetz s.4(3); CJEU PR 138/13) |
| B13 vs B22 | which resolutions the 80% covers | F016, F011 | **UNCLEAR** — needs Researcher |
| B19 | ~10bn euros of debt; loss before tax 4.4bn, FY 2008/09 | F009 | OK (NYT 2012; Porsche SE release) |
| B20 | credit line 10.75bn, Nov 2009; 23 Jul 2009 departures | F009, F010 | OK on facts; chronology and naming per priority 2 |
| B21 | alleged manipulation; tried in Stuttgart; acquitted 18 Mar 2016 | F007, F010 | OK for Wiedeking (saved Reuters); **Haerter's acquittal not in a saved passage**; "any of this" beyond row |
| B22 | 13 Aug 2009, no domination agreement until 2020, >80% | F011 | OK content; single-source (Porsche SE release); attribute |
| B24 | Qatar Holding 10% on 14 Aug 2009; second agreement on options | F012 | OK; "no longer controlled on their own" **BEYOND ROW** |
| B25/B26 | 4 Jul 2012; 50.1%; 4.46bn + 1 share; 49.9% valued 3.88bn; closed 1 Aug 2012; 32.2%; 2bn paydown; "virtually free of debt" by end Oct 2012 | F013 | OK (NYT + Porsche SE; script correctly avoids VW's first-stake date) |
| B29 | Diess to leave end Aug; Blume succeeds 1 Sep; no reason; Blume kept Porsche | F026 | OK (CNBC full text; AP) |
| B32 | 82.50 (top of range), 29 Sep, 9.4bn, 12.5%, Qatar/Norway/Abu Dhabi/T. Rowe Price | F022–F024 | OK (AP; F024 single-source, no percentages given: good) |
| B33 | 19.5bn; 49% special dividend; Porsche SE a shareholder | F022, F021 | OK (9.4 + 10.1 = 19.5 checks) |
| B36 | 18 Sep, 25% plus one ordinary share, 7.5% premium, 88.69, 10.1bn "Porsche SE said" | F019, F020 | OK (82.50 × 1.075 = 88.69) |
| B37 | ~7.1bn debt capital, syndicate, second tranche offset, closed 9 Jan 2023 | F021 | OK, attributed to Porsche SE |
| B40/B41 | 31.9% capital, 53.3% votes at 31 Dec 2025; 20.0 / 17.0 / 9.7 | F014, F015 | OK (53.3+20.0+17.0+9.7 = 100.0); never mixed with 74.1 in narration |
| B12/B16/B17 | short sellers, squeeze mechanics | F007, F015 | **NO FACT ID** carries it; source exists in `03-sources` (Reuters, CNBC) but not as a row |

### Hand checks the script_check cannot do (brief item 3)
- **Allegation→outcome:** one allegation in the script, B21. The outcome (acquittal, 18 Mar 2016) is in the same block. PASS on pairing. The outcome clause after it ("No court has found wrongdoing … in any of this") is the overclaim, see priority 2. No other block contains alleg*/charge*/convict*; B11's "told the New York Times" is attributed reported speech.
- **Quotes:** zero `QUOTE:` lines; every spoken line is the narrator. PASS. Confirmed by reading all 43 blocks: no invented dialogue; B11/B39 paraphrase a named source and say so.
- **Allegation in packaging:** none in title or visuals of B01–B03. PASS.

## Runtime (brief item 4)
- 12:47 at 170 wpm is inside the 12–13 min target with 13 s of headroom. The stated timestamps are computed from word counts, so they agree with the checker by construction.
- **Not counted in 12:47:** stated visual holds (B12 4 s, B23 2 s, B33 2 s, B38 2 s, B39 3 s, B40 4 s, B41 hold) and B35's silent beat. Roughly 17–20 s if they run on top of narration rather than over it, which puts the cut near 13:05–13:10. Anything the fixes add (the squeeze row, B19 cause, B20 reorder) must be paid for by cuts.
- **Act 3 (B28–B39, 8:21–11:38; 557 words, 3:17):** the pace (170 wpm) is uniform by construction; the issue is density: about 16 figures from B29 to B37 (≈ 2:25), with six in B36 alone. Not too fast to follow, but the viewer is asked to hold 82.50 / 9.4bn / 12.5% / 19.5bn / 49% / 88.69 / 7.5% / 10.1bn / 7.1bn before reaching the point at B39. Recommended cuts to make room: B33 (19.5bn / 49% loop) to one sentence, the per-share 88.69 and 82.50 arithmetic off-voice, and drop the IPO buyer list (B32 last sentence) unless the Visual Director needs the four nodes. That frees 25–35 s for the squeeze mechanics in act 1.
- Acts 1–2 are in good shape: B05 to B07 can be trimmed by about 20 s by cutting the dividend definition and the share-count line.

## NEEDS OWNER (via Showrunner; per the owner's legal stance — ask, do not silently cut)
1. **Open civil suits.** The script says "No court has found wrongdoing by either man in any of this" (B21). The safe-story filter requires every proceeding to be resolved and dated. F027 (Bloomberg headline only, 30 Sep 2022) says a $5.3bn hedge-fund claim linked to 2008 was dismissed at first instance; appeal status unknown; Reuters 2016 says civil suits were pending. Decision for the owner: (a) narrow B21 to the criminal acquittal only (recommended default, no new research), or (b) hold the episode until QA confirms the civil-suit status.
2. **B07 "without a name anywhere on the register" and the "one line conspicuously blank" visual.** It implies the options were concealed. Recommended default: keep the explanation of what a cash-settled option is, cut the concealment framing, and say Porsche disclosed them on the 26th (F007/F017).

## Asks for the Researcher (route through the Showrunner; I do not edit the fact sheet)
1. New row: the squeeze mechanism, with tier-1 quotes (Reuters 28 Oct 2008: short sellers with borrowed stock scrambled after Porsche's buying; "less than 6 percent of VW voting stock still floating"; CNBC: 12.9% of shares on loan per Data Explorers via FT; VW +146.6% on Monday 27 Oct, from CNBC, needed if the Writer mentions Monday).
2. Pin Haerter's acquittal in a saved passage, and the judge's "The board had no secret plan" (Reuters 2016) as a quote row, since the safe-story rules say to include the subject's denial.
3. Pin VW-Gesetz s.4(3): which resolutions need more than four-fifths, and whether a domination agreement is one of them in 2008, since B10, B13, B15 and B22 depend on it.
4. Row for the F006 substitute: NYT 2012 "Volkswagen, a much larger company" (already saved).
5. Optional: does VW's close at 945/901 exceed Exxon's Tuesday value, to decide if "did not hold the title to the close" can be said at all. If it cannot be pinned, the script says only "briefly".

## What's working (keep it)
- The spine. The thresholds-and-share-classes angle is visibly driving the script, not just announced in the title. Original against the audited top 10 (angle statement in the fact sheet; competitor claim is title-level only, as the Researcher flagged).
- The 2008/2022 mirror (B38–B39), correctly labelled "our reading", is the best idea in the script and the right wow. B36's vote line drawn against the 75% bar is a clear, drawable payoff.
- Labelling discipline: B11, B16 (arithmetic), B31, B38, B39 each flag analysis as the channel's reading. Keep that.
- Attribution: €10.1bn, €7.1bn, and the 9 Jan 2023 close are attributed to Porsche SE; Diess is one neutral line; "golden share" is only ruled out; the allegation and outcome are paired.
- Re-engagement spacing (2:37, 5:40, 7:30, 10:10) and the closer ending quickly after B43; the single "your-turn" question is specific.
- Visual cues are concrete, and the power map changes at every control shift (17 states).
- Writer's hand-verification (progress/writer.md, Step 7) matched my own checks on: F006/F027 absent, single Diess line, verbatim phrase twice, no 2008/2025 mixing in narration, one allegation with its outcome. It missed the items above because they sit in what the cited rows do not say, not in whether IDs exist.
