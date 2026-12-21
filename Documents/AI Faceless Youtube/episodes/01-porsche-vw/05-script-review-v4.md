# Script review — v4 — FAIL   Round 1 of 3 (loop counter reset by the owner)
Score: 76/100 · Hook: 8/10 · Story: 15/20 · Automatic fails: **#2 unsourced claim** (B03 "That buying had come from one company", B15 "The rights to 74.1 percent of Volkswagen's votes were still on the page")
script_check (170 wpm, run 2026-11-24 14:34, log `ops/logs/script-critic-check-v4.txt`): `PASS (0 fail, 0 warn)` · 2,044 words · ≈ 12:01 · 32 blocks · promise at 0:38 · turns at 2:56 / 5:55 / 8:59 · 35 fact IDs, all present. The checker does not read wording against rows; I did that by hand (below).

**Script Critic · 2026-11-24.** Checked against: the new `script-review-rubric` (story criterion, automatic fail #9), `story-craft`, bible v1.4 (s.3 banned phrases, s.9 last beat), `bible/owner-style.md` (2 rules), `05-outline-check.md` Check 2 watch items, `05-script-review-v3.md`, `03-factsheet.md` F001–F047, and the saved source files for the 15 percent board-seat rule, the 2012 common-stock share and the quotes. `analytics/lessons-log.md` has no rows yet.

v4 is a real step forward. It reads as a story, not a briefing. Porsche SE wants something and acts in most scenes. The release, the July 2012 deal and the courtroom are written as present-tense scenes. The retell passes, and the 2022 mirror lands as the peak. It fails for two reasons. First, one line repeats the v2 automatic fail: it hands Tuesday's buying to Porsche. A second line says the 74.1 percent was still held, and still carried votes, in late 2009, which no row supports. Second, the score is under 80: the 2009 stretch runs backwards, the main question closes at 7:25 with four and a half minutes still to go, and the ending's biggest number (53.3 percent of the votes) arrives with no setup. All of it can be fixed in round 2 without rebuilding the shape.

## Top 3 priorities (fix these first)
1. **Two claims beyond their rows (automatic fail #2). Legal-adjacent, so it comes first.**
   - **B03:** "That buying had come from one company: Porsche Automobil Holding SE." B02 has just described the short sellers buying back, so "that buying" hands Tuesday's buying to Porsche. No row says that. Porsche SE said it was not active in the market during the price movements (F039), and the court found no secret plan (F040). It is the same problem as the v2 automatic fail. B03 also doesn't cite F028. What good looks like: the shares were scarce because of Porsche's earlier buying, told in the order Reuters or CNBC used and attributed ("after a buying spree by Porsche", Reuters; "bought up nearly all the remaining free float", CNBC; F028). Porsche is linked only through the scarcity, never through Tuesday's purchases.
   - **B15:** "The rights to 74.1 percent of Volkswagen's votes were still on the page." There are two problems. (a) B07 told the viewer that the options "carried no votes". "Votes" here undoes the episode's own lesson. (b) The block is dated November 2009, and no row says the 74.1 position still stood then. F012 says Qatar's August 2009 agreement covered cash-settled VW options, and F033 says Qatar held 17 percent after exercising options. Say only what F009 and F031 support, or ask the Researcher for a row on what happened to the options in 2009. The B14 visual "gauge still at 74.1" has the same problem.
   - **Related, same family (not counted as a fail, but fix it now):** B03 "rights to 74.1 percent of Volkswagen's ordinary shares", B03 "nearly three quarters of a company", B07 "an option over a third of a company" and B29 "three quarters of Volkswagen" all blur shares, votes and the company. B04 teaches the viewer to keep those apart. Use the release's own frame: 74.1 percent of the ordinary shares, 42.6 held and 31.5 through cash-settled options (F032). Drop "rights" unless you say what the right is. The MAP state-01 label "74.1% (rights)" changes with it.

2. **2009 runs backwards, and the reversal is told three times (Story, Momentum).** B14 (5:08) already gives the table-turn in Reuters' 2016 words ("seek a rescue from Volkswagen") and in the NYT's 2012 words. B15 jumps to November 2009. B16 (5:55) then says "But 2009 was not finished" and goes back to 23 July and 13 August, so the "but" isn't true in time order. B16's closer then tells the reversal a second time, and B20 tells it a third. The engine's turn is "the hunter becomes the hunted", and here it is carried by journalists looking back (Reuters 2016, NYT 2012, NYT 2012: three attributions in two blocks, against rule 6). What good looks like: tell 2009 in date order, as events. The bill and the abandonment come first, then 23 July, then the 13 August agreement as the scene where the table turns, then Qatar and the new credit line. Use one retrospective attribution at most. The 5:55 turn should be the first time the viewer hears that Porsche SE agreed to be merged into Volkswagen. Keep B16 at or near 5:55; the window is tight.

3. **The main question closes at 7:25, and the ending's biggest fact has no setup (Story, Ending).** B03's question ("how does a shareholder … end up selling that company its own carmaker?") is fully answered by B20/B21 at 7:25–8:17. After that the viewer is carried by B24's new question. B32 is tagged `close:L1`, but it closes nothing from B03. Then B32 reveals that Porsche SE holds 53.3 percent of Volkswagen's votes. After B21 ("The ownership moved to Volkswagen"), a viewer who thinks Porsche SE lost will hear that as an unexplained twist. F013 already has what's needed: after the 2012 deal Porsche SE stayed a separate holding with 32.2 percent of the capital, and the NYT says 50.7 percent of the common stock. What good looks like: set up in B21 that the holding lost the carmaker but kept the majority of Volkswagen's votes (F013, NYT, attributed). Then aim the main question so the ending answers it: what the families' holding ended up controlling, on each side of the threshold. B32 then closes that question with the 2025 map. Never set 74.1 beside 53.3 (F017). The 2012 50.7 and the 2025 53.3 are different dates of one holding, so that pair is allowed with dates.

## Scores
| Criterion | Score | Why (one line) |
|---|---|---|
| Story /20 | 15 | Clear protagonist, want and opposition; 3 real scenes (B06, B20, B22) plus the 2022 mirror; retell passes. Lost points for 2009 told through retrospective quotes and out of order, the main question closing at 7:25, and Porsche SE absent from 9:15 to 10:16 (B25–B27) |
| Hook /15 | 12 | Verbatim title claim in sentence 2, matches the thumbnail; B01 carries four figures (1,005.01, 370, 343, 296), and the last sentence (296bn euros, after "It held the title briefly") ends the hook on a flat restatement |
| Momentum /15 | 11 | B06→B11 drives well; B12–B13 is about a minute with no event; the 2009 jump-back; B29 and B30 are two analysis blocks in a row |
| Re-engagements /10 | 8 | 2:56 (consequence) and 8:59 (threshold returns) are real turns; 5:55 is a real event, but B14 has already told it |
| Ending /10 | 7 | Within 20 s, no question, one observation, final image. But it is five numbers in a row, closes no question opened at 0:38, and 53.3 has no setup |
| Voice /10 | 8 | Dry, short, no banned phrases, no advice; two quotes read in the narrator's own voice (B09, B11); several punchline block-closers (B10, B14, B15, B16, B21) |
| Clarity /5 | 3 | "Rights"/"votes"/"of a company" blur (P1); B25's "the sale was agreed on the 18th" points at the wrong sale; Volkswagen's 49.9 percent appears from nowhere in B20 |
| Educational clarity /5 | 4 | Votes vs capital, cash-settled options, three quarters, more than four fifths and 25 plus one can all be redrawn from memory; B12 then says 75 would have been enough, and B18 contradicts it |
| Visual potential /5 | 4 | Concrete, drawable cues; the map moves at every control shift; one clear wow (B29). B14 gauge and state-01 label carry the P1 problem |
| Packaging delivery /5 | 4 | The video the title sells, delivered by 0:38; the "how" leans on B03's broken line |
| **Total** | **76** | Below 80, plus automatic fail #2 → FAIL |

**Hook /10 = 8:** specific, true, ties to the thumbnail, and states "most valuable company in the world" by 0:08. To reach 9, cut B01 to one number per sentence and end it on the title claim or on the forced buying, not on 296 billion euros.

## Writer flags — rulings
1. **Diess (zero mentions): leave him out, don't restore.** The owner allowed one line; he didn't require it. F026 gives no reason and no link to the 2022 deal, so the line would add a name and about 8 s of non-story time between the turn at 8:59 and the peak. The passed card said "Diess once" (outline check), so v4 departs from the card. That is a scope note for the Showrunner to mention to the owner, not a mark-down.
2. **B12 labelled reading (F017 ANALYSIS): the label is right, but the claim needs narrowing.** "Our reading" is the correct form, and "the right to instruct Volkswagen's management" can stay as labelled analysis. The problem is "at 75 percent Porsche SE could have signed one". At Volkswagen a domination agreement needed more than four fifths of the capital represented (F030), and F017's own note says the state kept a veto up to 80. B18 tells the viewer this 2.5 minutes later without saying B12 was wrong, the same fault as v3's B13/B14. Keep 75 as Porsche SE's *stated* route and as the Act's *general* rule. B17/B18 then become the turn, and the 75-vs-80 point is answered once, as the outline check required.
3. **B13 "It may appoint two members of the supervisory board while it holds at least 15 percent": cut it from B13.** It isn't only a tense problem. The 15 percent rule comes from Volkswagen's current articles (VW AR 2024, sources digest line 10). In October 2008 the state's board seats sat in the VW Law, and that provision was repealed in December 2008 (F016; digest line 30). The sentence is wrong for "the board, as it stood that week". It isn't needed in B32 either; the 20 s ending has no room for it.

## Check-2 watch items
| Watch item | Result |
|---|---|
| 1. Each debt figure once | ✓ ~10bn (B15, NYT, attributed), 4.4bn (B15), 10.75bn as "credit line" (B19), 2bn paydown (B21), 7.1bn (B28): each said once, with the right labels |
| 2. F011 announced, not done; executives unnamed until the acquittal | ✓ in B16/B17 (B16 carries "if the legal requirements were met"). Two leftovers: B16's closer "had agreed to be taken into the company" is slightly stronger than a "stated joint purpose", so keep it on the plan. **B22 names both men in the allegation sentence, and the 30-month ask is its own sentence**, while F029/F044 say names and the sentence ask go in the same sentence as the acquittal (line fix below) |
| 3. No causal "so" at 9:00; ending ≤ 20 s | ✓ B24 links by time and threshold only; B32 is 43 words, about 15 s plus a 4 s hold |

## Owner decisions (rechecked, not marked down)
Dynasty, engine "turning the tables" ✓ · no heist or concealment framing; B07 "Porsche disclosed them itself" ✓ · C1 held; B11 keeps Reuters/CNBC order with Porsche SE's denial as its own words ✓ · no fine figures ✓ · no Tuesday close and no VW closing price (B11's 680 is intraday, CNBC) ✓ · criminal acquittal only, no "final", no civil suits ✓ · "at its intraday peak, by market value" ✓ (B01) · 74.1 and 53.3 never in one block ✓ · no F006 ratio; "much larger" attributed to the NYT (B14) ✓.

## Line-level fixes
Direction only; the Writer owns the words. Keep B16 near 5:55 and B24 near 9:00 when you rebalance.
- **B01:** "At that peak Volkswagen's voting stock was worth 296 billion euros." → a fourth figure after the hook has landed, and it repeats the 370 → cut it or move it to the VISUAL/HEADLINE line (rule 4).
- **B02 → B03:** see P1. CNBC or Reuters, attributed, carries the Porsche link (F028 into B03's SOURCES).
- **B03:** "rights to 74.1 percent … nearly three quarters of a company" → P1 related.
- **B05:** "Two numbers: 75, and 20." → a staged opener aimed at the viewer; the plant lands without it. Optional.
- **B06:** "It holds 42.6 percent …, and cash-settled options over a further 31.5 percent." → fine as the release's own frame; this is the line that should carry the 74.1 definition for the rest of the script.
- **B07:** "an option over a third of a company" → of the ordinary shares (P1 related).
- **B08:** "12.9 percent … were out on loan" → a relayed figure (CNBC citing Data Explorers via the FT, F028). A light attribution ("by one count", "CNBC reported") keeps it honest.
- **B09:** "Horst Schneider of HSBC read it for the New York Times. Porsche heads for a domination agreement and triggers a short squeeze." → spoken aloud, the second sentence sounds like the narrator's own claim. Make it clearly his words (F037 says attribute), for example with "he said" inside the sentence. Also: three numbers in "as much as 1,005.01, up 93 percent"; keep one.
- **B10:** "The biggest company in the world" → loosens the locked qualifier; say "most valuable by market value", or name it as the stock rather than the company.
- **B11:** "Porsche SE denies all responsibility for these market distortions." → same as B09: on audio it sounds like narration until the next line. Put the attribution in front of it.
- **B12:** Writer flag 2 ruling.
- **B13:** Writer flag 3 ruling (cut the 15 percent sentence). Also "investors holding borrowed shares they still had to give back" → they had *sold* the borrowed shares and owed them back; "holding" is wrong.
- **B14/B15/B16:** P2 (order; one retrospective attribution; the reversal told once).
- **B15:** P1 (the "still on the page" sentence).
- **B16:** "Porsche SE had agreed to be taken into the company it had bid for." → keep it on the plan (watch item 2).
- **B18:** "what it would take 25 percent to block anywhere else" → "anywhere else" overreaches; F016 and the CJEU compare against the standard German Act.
- **B19:** "it held 17 percent of Volkswagen's share capital" → Qatar's own figure as reported (F033: "it said"). Story option: F012 says Qatar's second 2009 agreement covered cash-settled VW options. If the Researcher confirms in a row that Porsche SE was the counterparty, this is the hunter selling off its position, a stronger 2009 beat than three facts joined by "and". Do not narrate it without that row.
- **B20:** "The 49.9 percent Volkswagen already holds" → the viewer was never told how Volkswagen got it. One clause saying Volkswagen had already taken a minority stake is enough. No 2009 date or price (F013 unresolved).
- **B21:** "The family name stayed on the carmaker. The ownership moved to Volkswagen." → P3. As it stands this tells the viewer Porsche SE lost control, and B32 then contradicts it. Add the 2012 voting position (F013, NYT 50.7 percent of common stock, attributed).
- **B22:** "Prosecutors had suspected the then chief executive, Wendelin Wiedeking, and the then finance chief, Holger Haerter, of a secret plan…" and "They had sought a 30-month custodial sentence for Wiedeking." → both rows (F029, F044) say the names and the sentence ask go in the same sentence as the acquittal. Keep the allegation unnamed ("prosecutors had suspected two former executives…"), and name both men only in the acquittal sentence, with the 30-month ask folded into that sentence or cut. **Visual:** "Two round-head figures seated … facing away from each other" reads as a relationship claim about two named living men. The Visual Director should check this against the face rule and keep them neutral.
- **B23:** keep. It sets the two dates side by side, as F043 asks, and lets the court's words close it. Don't sharpen it.
- **B25:** "The sale was agreed on Sunday the 18th of September." → the 18th is the Porsche SE share purchase agreement (F019), which B28 reveals. Here it reads as the float and spoils B28 → cut it or say what was set on the 18th per F022 (the price range).
- **B26:** fine as colour, but with B25 and B27 it makes about a minute without Porsche SE. Trim if P2/P3 need the seconds.
- **B29:** "nine tenths of a point short of three quarters of Volkswagen" → "short of its own 75 percent aim", or "of the ordinary shares" (P1 related; Volkswagen's real bar was more than four fifths, B18). "In 2022, it bought the share that keeps Volkswagen just short at Porsche." → keep. It is the best line in the script.
- **B29 → B30:** two analysis blocks in a row. B30 can shrink to its Reuters sentence plus "what else it blocks, our sources do not say", or fold into B29.
- **B32:** P3. Five figures in a row; the observation is right. Once the main question points here, this block can stay as it is, with one fewer figure in the narration (free float can move to the MAP line).
- **Change log (housekeeping, not narration):** it says 31 blocks, the acquittal in "B21" and the ending in "B31". The script has 32 blocks, the acquittal is in B22 and the ending is B32. Two table rows are fused on line 20 ("|| **Claim-vs-row pass**"). Fix both so the next round can audit them.

### Voice / humanizer pass
I ran `humanizer` as a check on all 32 narration blocks. There are no banned phrases (bible s.3), no second-person advice, no announced lesson and no takeaway list. I found no stock AI words, forced triads or dash habit (2 em dashes: B05 inside a quote, and B32).
- **Not-X-but-Y:** 4. B04 "votes and capital are two different counts", B07 "Money, not stock.", B21's name/ownership pair, B32 "Owning isn't controlling." B32's is the bible's own observation. The rest are under the v3 ceiling.
- **Punchline block-closers:** B10, B14, B15, B16, B21. Five blocks end on a one-line flourish. That is a pattern to watch, not yet "across the script". B15's closer is also one of the automatic-fail lines, and B14's goes with P2.
- **"Our reading / that arithmetic is ours / our sources do not say":** 5. All required by the rows. Keep them.
Automatic fail #8 (reads as AI-written) is **not** triggered. Automatic fail #9 (reads as a briefing) is **not** triggered: the retell passes ("Porsche SE wanted three quarters of Volkswagen's votes, but the crisis and about ten billion euros of debt ended the campaign in 2009, so Volkswagen bought its carmaker in 2012, and in 2022 Porsche SE bought the 25 percent plus one that blocks the same move at Porsche"). The weakest stretch is B14–B15.

## Fact checks
16 claims checked against the rows. ✓src = also checked in a saved source file.
| Block | Claim | Cited | Verdict |
|---|---|---|---|
| B01 | 1,005.01 intraday; $370bn vs Exxon $343bn at Monday's close; briefly | F001–F003, F035 | OK |
| B03 | "That buying had come from one company: Porsche" | F032, F013 | **FAIL: beyond the row** (F028 not cited; F039 denial) |
| B05 | March 2008: 31% stake, not seeking 75%, Lower Saxony 20% | F043 | OK, attributed to Reuters |
| B06 | 26 Oct 2008 release: 42.6 + 31.5 = 74.1; aim 75 in 2009; "by far more short positions" | F032, F036 | OK |
| B07 | BaFin: pure cash-settled options need no disclosure | F038 | OK ✓src (NYT 28 Oct 2008); stated without implying wrongdoing |
| B09 | +146.6% Monday close; 93%, 1,005.01; +55% at 11:10; DAX +10% | F042 | OK ✓src (CNBC, NYT); see B09 fix on number density |
| B10 | DAX free-float rule below 5%; Deutsche Börse no changes; BaFin monitoring | F042, F038 | OK ✓src (CNBC, NYT) |
| B13 | Lower Saxony may appoint two board members while ≥15% | F015 | **Anachronistic for Oct 2008** (digest l.10 current articles; repeal Dec 2008, F016): cut |
| B14 | "forced to abandon the takeover campaign in 2009 … seek a rescue"; NYT "much larger company" | F007, F031 | OK, attributed |
| B15 | "rights to 74.1 percent of Volkswagen's votes were still on the page" (Nov 2009) | F009, F031, F007 | **FAIL: beyond the row** (no votes, F032; options moved in 2009, F012/F033) |
| B16 | 23 Jul 2009 departures with immediate effect, no reason; 13 Aug Basic Agreement, 2011 merger "if the legal requirements were met" | F010, F011 | OK |
| B20 | 50.1% for ~4.46bn + one share; 49.9% valued 3.88bn; closes 1 Aug; "three-year negotiation" | F013, F045 | OK ✓src (NYT 5 Jul 2012) |
| B21 | ~7bn cash drain, 320m savings target; 32.2% of capital; 2bn paydown; "virtually free of debt" by 30 Oct | F013, F045 | OK (VW's words per NYT) |
| B22 | acquittal 18 Mar 2016 (a Friday); same charges rejected vs Haerter; judge's words; 30-month ask | F029, F040, F044 | Content OK ✓src (Reuters, CNBC); **name/sentence placement breaks the F029/F044 rule** |
| B28 | SPA 18 Sep 2022; 25% + 1 ordinary; +7.5%; 88.69; 10.1bn; ~7.1bn debt "Porsche SE said"; closed 9 Jan 2023 | F019–F021 | OK |
| B31 | 19.5bn from both blocks; 49% special dividend; 3.0bn tranche offset | F022, F021 | OK (fixes v3 priority 3) |

Weekdays checked: 23 Oct 2008 Thursday, 26 Oct 2008 Sunday, 18 Mar 2016 Friday, 18 Sep 2022 Sunday, 28 Sep 2022 Wednesday. All correct.

## Runtime
12:01 at 170 wpm. The stated holds (B13 4 s, B22 quote card 5 s, B32 4 s, plus B05's) add about 15 s, so about 12:15. That is inside 11–15 min, and no 12:00 turn is needed. P2 and P3 can be done at net zero words: P2 removes repetition, and P3 adds one clause to B21 and can take B30's trim and B25's first sentence.

## What's working (keep it)
- **The shape.** It's a story now: Porsche SE acts in the release, the squeeze aftermath, 2009, 2012 and 2022, and the turns are real events. This is the owner's 2026-11-22 rule met.
- **B06** in the present tense, on a Sunday, with the release headline as the object. A model scene.
- **B10** (the index eject rule) and **B11** (the peak giving way, with Porsche SE's denial in its own words) keep 2008 moving without loosening a fact.
- **B17 → B18:** the 80 percent clause sets up the four-fifths explainer as a question first. That is rule 5 done right.
- **B22 → B23:** the acquittal, then the March and October statements set side by side, closed by the judge's words. Plant and payoff, fair to everyone.
- **B28 → B29:** "it bought the share that keeps Volkswagen just short at Porsche". The wow lands.
- **B31:** the dividend offset is now clear, and it is a good irony beat.
- Discipline: every number has a fact ID, the analysis labels are where the rows put them, and no owner decision is touched.
