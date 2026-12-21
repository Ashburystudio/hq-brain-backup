# Script — Episode 01: How Porsche Briefly Made VW the World's Most Valuable Company — v3
Title: How Porsche Briefly Made VW the World's Most Valuable Company
Thumbnail promise: a share-price line shooting vertically up the frame + "MOST VALUABLE"
Structure: dynasty · Type: evergreen · Hook type: cold-fact

**Timestamps are at the locked narration pace 1.0 (~170 wpm, bible s.2).** Run the checker at that pace so stated and computed times agree:
`PYTHONIOENCODING=utf-8 python .claude/skills/retention-scriptwriting/scripts/script_check.py episodes/01-porsche-vw/04-script-v3.md --factsheet episodes/01-porsche-vw/03-factsheet.md --bible bible/show-bible.md --type evergreen --wpm 170`
**Run log (22 Nov 2026):** 2,160 narration words - approx. 12:42 at 170 wpm - 43 blocks - `script_check` PASS, 0 fail, 0 warn. 27 fact IDs cited, all present. Promise at 0:50; turns at 2:38 (B09), 5:46 (B19) and 8:32 (B28). Stated timestamps were regenerated from the computed times at 170 wpm, so every block header matches the checker. At 12:42 the runtime is below the 13:00 point where the checker also asks for a turn near 12:00. Note for round 3: B28 sits 2 seconds inside the lower edge of the 9:00 window (8:30-9:30), so any cut before it needs the 9:00 turn re-checked.

v1 and v2 are untouched at `04-script-v1.md` and `04-script-v2.md`. This version answers
`05-script-review-v2.md` (76/100, hook 8/10, FAIL, round 2 of 3) — the automatic fail, the three
priorities and all the line-level fixes. Every owner constraint from v2 is carried unchanged.

## Change log — every Critic item and what was done

**Automatic fail**

| Critic item | Done in v3 |
|---|---|
| #2 unsourced, legal-sensitive: B02 "The buyer that had driven the price there" hands the 1,005-euro peak to Porsche; no row says that, and it leans toward the manipulation charge the Stuttgart court rejected | The sentence is gone. B02 now runs in Reuters' order: the short sellers had borrowed the shares they sold, closing the bet meant buying them back, and that buying took the price up; the scarcity they bought into is CNBC's claim, attributed. Porsche is then introduced as the holding company, with no causal claim about the peak. B01's last sentence keeps the same order ("The peak came as short sellers scrambled for shares, after a buying spree by Porsche" — Reuters' wording). Porsche SE's own statement is now carried as a company claim in B17: it said at the time that it had not been active in the market during those price movements (F028). |

**Top 3 priorities**

| Priority | Done in v3 |
|---|---|
| 1. B02 (see above) | Fixed, and B01's "buying... buying" repetition is gone: B01 names the short sellers once, B02 explains the mechanism. |
| 2. 75 vs more than four fifths still muddled (B03, B09, B10, B13, B14, B39) | B09 no longer asserts what 75 would have bought. It attributes it: 75 was Porsche's own stated aim, the level its release said would pave the way to a domination agreement (F032), and 75 is a number set in German company law (F017). The claim that 75 meant "one that could tell Volkswagen what to do" is gone. B10 now ends on what the options could not do, labelled ours, so it no longer implies 75 would have won a vote. B13 lands as the turn: where the Act asks three quarters of the capital represented, the Volkswagen Law asks more than four fifths, so at Volkswagen the bar for a domination agreement sat above four fifths of the capital in the room, higher than the Act's three quarters (F030, F016). B14 keeps the dating caution. B39's mirror is re-pointed at the Act's three quarters — the test Porsche aimed at in 2008, and the one that runs at the carmaker, where no statute of its own sits on top of it (labelled ours; F025, F017). Reuters' 2016 "outright control... would have required a stake of 75 percent" is **not** used: it is in the saved source file but not in a fact-sheet row, and the brief says attribute the 75 to Porsche's stated aim. |
| 3. The 2022 reveal is spoiled and the blocks contradict each other (B33, B35, B36) | The 19.5bn / 49 percent special-dividend loop has moved out of the pre-reveal slot into B37, after the reveal, where the special dividend was already being used. "Part of what Volkswagen collected came back to the buyer" now lands when the viewer knows who the buyer is. The contradiction is gone: B35 says "none of those shares went to the public", which agrees with B36's "Volkswagen was the seller". The freed slot before the reveal is used for the two beats that belong there: B33 the untraded voting class, B34 the same Stock Corporation Act test at the carmaker. Block IDs B01–B43 are unchanged, so round 3 can cite the same numbers; only the content of B33, B34 and B37 moved. |

**Voice — honest counts, by grep on NARRATION lines only**

| | v2 | v3 |
|---|---|---|
| not-X contrast constructions | 8: B06 "not shares at all", B09 "is not 75", B09 "is not a number anybody at Porsche chose", B10 ", not the register", B14 "not a golden share", B14 "not something we can show you", B20 ", not money already borrowed", B42 "isn't controlling". The Critic counted 7; v2's change log said 3 and was wrong. | 4: B09 "74.1 is not 75", B14 "not a golden share", B20 "a limit, not money already borrowed", B42 "Owning isn't controlling". B14 and B20 are the two the Critic marked as needed for accuracy; B09's survivor is a bare numeric statement; B42's is the single closing maxim. Cut: B06, B09's second, B10, B14's "you" line. |
| staged signpost openers | 9: B12, B14 "One caution on dates.", B16 "Count what was actually available to buy.", B22 "Two clauses matter.", B31 "Here is the trick of it.", B34 "That leaves the other class.", B38 "Now count what Volkswagen kept.", B40, B42 "So, the question from the start." | 2 — only the two `board` segment lines the bible requires (B12, B40). The other seven are cut; each block now opens on the thing itself. |
| maxims | 4: B15, B23, B42 twice — over the Critic's ceiling of 3 | 3: B15, B23, B42. B42's "Control sits in the distance..." is cut; "Owning isn't controlling." stays. |

**The line-level fixes, one by one**

| Fix | Done in v3 |
|---|---|
| B01 repeats "buying" | Last sentence rewritten; the short sellers are named here, once. |
| B02 "What pushed the price up was the other side of a trade" is vague at 0:25 | Cut. The next sentence does the work. |
| B05 "which class it counts" (B24 and B40 count both classes) | "which shares it counts". |
| B09 "75 is not a number anybody at Porsche chose" is a not-X and slightly off | Cut. Replaced by Porsche's stated aim plus the law's number (priority 2). |
| B10 must still agree with B13 after the fix | Rechecked. B10 now says only that the release's 74.1 percent counted more than Porsche could vote (ours); it makes no claim that 75 would have carried a vote, which is what B13 now denies at Volkswagen. |
| B11 tagged `analysis` but both lines are attributed statements | Retagged (no tag) and retitled "TWO STATEMENTS, ONE WEEK"; the ANALYSIS screen tag is replaced with a neutral visual. Kept as its own block rather than folded into B08, so every downstream block ID stays put. |
| B19 "The campaign did not survive the year" contradicts "abandoned in 2009" | "The campaign did not survive." Reuters' "in 2009" is in the next sentence, unchanged. |
| B20 "The size of the limit shows the scale of the problem" is judgement with no row | Cut. The visual carries it. |
| B21-a "at that time" reads as October 2008 | "Porsche had said that in March 2008 there was no intention to raise its stake to 75 percent of the votes" (F017: Porsche decided on 3 Mar 2008, with no intention then to reach 75 percent). |
| B21-b the 75 in that sentence is F017, but SOURCES listed only F029, F010 | `SOURCES: F029, F010, F017`. |
| B24 the families sentence sits after the Qatar-in-VW sentence | Moved next to the 10 percent sentence. |
| B27 "gave up the car business to keep them" states a purpose | Stated as a sequence: "sold the car business and kept its Volkswagen shares". |
| B27 visual "a round head in round glasses, smug" is a character judgement | Cut per `legal-and-fairness`. Replaced with an empty chair at the head of the table, no face. |
| B31 "Here is the trick of it." — staged, and calls a lawful structure a trick | Cut. The block opens on the next sentence. |
| B31 tagged `reengage` but is an explanation | `reengage` removed, `analysis` kept. The 9:00 turn is B28. |
| B33 "two sales" and "back to the buyer" before the reveal | Moved to B37 (priority 3). |
| B35 "none of it was for sale" contradicts B36 | "none of those shares went to the public". |
| B35 "eleven days earlier" needs F022 | `SOURCES: F019, F022`. |
| B38 good, keep | Kept; only the "Now count..." opener is cut. |
| B39 recheck the mirror after the B09/B13 fix | Re-pointed at the Act's three quarters (priority 2). |
| B41 "everything anyone can actually buy" — preferred shares trade daily | "The free float is 9.7 percent of the voting shares, all of them that anyone can buy." |
| B42-a answers the 2025 question, not B03's | B42 answers the 2008 version first, in one clause with no figure in it ("The 2008 holding ran out at a line in a statute"), before going to 53.3 — which also keeps 53.3 away from 74.1. |
| B42-b two maxims back to back | One kept (see Voice). |
| B43 good | Unchanged. |

**Owner constraints — all carried from v2, unchanged.** B21 states the criminal acquittal of 18 Mar 2016 only: no civil suits (F034 and F027 cited nowhere), no "in any of this", and the word "final" is not used. B07 states that Porsche disclosed the options itself on 26 Oct 2008, with no concealment framing and no blank-register visual. F006 is cited nowhere, and no size ratio or "fraction" wording appears; size is the NYT's "a much larger company" (F031). Diess appears once, in B29, from F026, with no reason given and no claim about who pushed. "At its intraday peak, by market value" is verbatim in B01 and B18. There is no VW closing price anywhere. No narration block puts 53.3 percent beside 74.1 percent. Every number carries a fact ID on its block's SOURCES line. The 2008 Porsche SE is the buyer throughout. No announced lesson, no takeaway list, no second-person advice; the only direct address is the `your-turn` block the format requires.

**Runtime** — see the run log above. The priority fixes pay for themselves: B02, B09, B16, B20, B22, B31, B34, B38 and B42 each lose a sentence or an opener, and old B33 is absorbed into B37, which funds B13's turn, B34's new beat and B17's company statement. The two required turns sit on the 3:00 and 6:00 marks, with B28 on the 9:00 recommendation.

---

## B01 [00:00] COLD OPEN | tags: hook
NARRATION: On the 28th of October 2008, one Volkswagen ordinary share touched 1,005 euros. At its intraday peak, by market value, Volkswagen was the most valuable company in the world. Bigger than Exxon Mobil, which had closed the day before at 343 billion dollars. It held that title briefly. The peak came as short sellers scrambled for shares, after a buying spree by Porsche.
VISUAL: A single brass share-price line climbing vertically up a black frame, almost off the top edge.
VISUAL: Date card in Oswald, lower third: 28 OCTOBER 2008.
VISUAL: A round-head trader in shirtsleeves, phone to his ear, looking up at the line, mouth a flat line.
VISUAL: Two value cards side by side on ink: a tall brass bar beside a shorter smoke-grey one.
VISUAL: Slow push-in on the brass bar until it fills the frame.
MAP: —
SOURCES: F001, F002, F003, F035, F028

## B02 [00:22] WHO WAS BUYING | tags:
NARRATION: At that peak Volkswagen's voting stock was worth 296 billion euros. The short sellers had borrowed the shares they sold, and closing the bet meant buying them back. That buying took the price up. CNBC reported that Porsche had bought up nearly all of Volkswagen's remaining free float, and that this triggered the squeeze. That Porsche is a holding company owned by the Porsche and Piëch families. Its target, in the New York Times's words, was a much larger company.
VISUAL: The brass line peaks and begins to roll over; the number 296 BN EUR stamps onto the apex.
VISUAL: A borrow ticket on a desk, stamped and dated, with a return date circled in oxblood.
VISUAL: An order book with almost every sell line struck through, one thin row left.
VISUAL: A newspaper column under the lamp, the free-float sentence underscored in brass.
VISUAL: Two name plates on a desk, parchment on ink: PORSCHE · PIËCH.
VISUAL: A 911 silhouette in oxblood beside a factory silhouette in smoke grey, both drawn at the same height, no size comparison.
VISUAL: Ink title card: MOAT & DAGGER.
MAP: state-01 — two nodes only: Porsche SE (oxblood) and Volkswagen AG (brass outline), no line between them yet
SOURCES: F002, F028, F007, F031

## B03 [00:50] THE PROMISE | tags: promise, open:L1
NARRATION: By the end of that October, Porsche's holding company held the rights to 74.1 percent of Volkswagen's ordinary shares. Its own statement gave that total. It wanted 75. It never got there. Four years later Volkswagen owned Porsche's carmaker instead. So how does a shareholder with rights to nearly three quarters of a company end up without control of it? The answer is a short list of numbers that still decide Volkswagen today.
VISUAL: A parchment gauge filling to 74.1 percent and stopping just short of a thick oxblood line marked 75%.
VISUAL: The ownership line between the two nodes reverses direction with a hard snap.
VISUAL: Four date cards flicking past: 2008 · 2009 · 2012 · 2022.
VISUAL: Close-up on a round head in round glasses, calm, lit half in shadow.
VISUAL: A 911 silhouette being drawn inside a factory outline, then held.
VISUAL: The gauge again, held two seconds on the 0.9-point gap.
MAP: state-02 — ownership line drawn from Porsche SE to Volkswagen AG, labelled 74.1% (rights)
SOURCES: F032, F013
HEADLINE: 74.1% of VW ordinary shares (42.6% held + 31.5% options), stated in Porsche SE's release of 26 Oct 2008 — F032 (F007)

## B04 [01:16] ACT ONE — THE BUYER | tags:
NARRATION: The buyer was Porsche Automobil Holding SE. In March 2008 it said it had decided to acquire a majority of Volkswagen's voting shares. It also said it was not seeking 75 percent, and pointed to the 20 percent held by the German state of Lower Saxony.
VISUAL: A brass nameplate being screwed to an ink door: PORSCHE AUTOMOBIL HOLDING SE.
VISUAL: Two round-head figures seated at opposite ends of a long table, neither speaking.
VISUAL: A share certificate under a desk lamp, cross-hatched shadow across it.
VISUAL: An empty assembly line, lit from above, with no car on it.
VISUAL: A press cutting dated March 2008, one paragraph ringed in brass.
VISUAL: Map node for Lower Saxony fading up in smoke grey with 20% beside it.
SOURCES: F007, F017

## B05 [01:32] TWO KINDS OF SHARE | tags:
NARRATION: Volkswagen has two kinds of share. Ordinary shares carry the votes. Preferred shares do not. So every percentage in this story has to say which shares it counts.
VISUAL: Two stacks of paper under one lamp: the left stack stamped VOTES in oxblood, the right stamped NO VOTE in brass.
VISUAL: A hand sliding the two stacks apart on the desk.
VISUAL: Pie of all shares beside a pie of voting shares only, the second visibly different.
SOURCES: F014, F023

## B06 [01:42] THE STAKE IN TWO PIECES | tags:
NARRATION: Porsche built its position in two pieces. The first was ordinary shares, bought and held outright: 42.6 percent of them by late October 2008. The second was cash-settled options over a further 31.5 percent.
VISUAL: The ownership line from Porsche SE splitting into a solid parchment strand and a dashed brass strand.
VISUAL: Number card: 42.6% HELD.
VISUAL: Number card: 31.5% OPTIONS.
MAP: state-03 — the Porsche SE line splits: solid 42.6% ownership, dashed 31.5% option position
SOURCES: F007, F032

## B07 [01:54] WHAT A CASH-SETTLED OPTION IS | tags: analysis
NARRATION: A cash-settled option settles in money. Porsche's own statement spelled it out: on settlement it would receive the difference in cash, and the shares would be bought at market price. So those options carried no votes until they were turned into shares. That reading is ours. Porsche disclosed both pieces itself, on the 26th of October 2008.
VISUAL: Two desks: on the left, a share certificate passing hands; on the right, only a cheque sliding across.
VISUAL: The release page under the lamp, the settlement paragraph ringed in brass.
VISUAL: A vote line drawn from the solid strand only; the dashed strand has no vote line at all.
VISUAL: ANALYSIS tag in the corner of the frame, Oswald 500, uppercase.
SOURCES: F032

## B08 [02:14] THE 26TH OF OCTOBER | tags:
NARRATION: The release said Porsche held 42.6 percent of Volkswagen's ordinary shares and cash-settled options on a further 31.5 percent: a total of 74.1 percent. It said the aim was 75 percent in 2009, paving the way to a domination agreement. Porsche said it published because it had become clear there were by far more short positions in the market than expected, so short sellers could settle without rush.
VISUAL: A press release sliding out of a fax tray, lit hard from the side.
VISUAL: Oswald card, three lines: 42.6% · 31.5% · TOTAL 74.1%.
VISUAL: The two strands of the ownership line merging into one thick parchment line labelled 74.1%.
VISUAL: A clause ringed in brass: PAVING THE WAY TO A DOMINATION AGREEMENT.
VISUAL: Wide shot of a dark trading floor, far-background silhouettes, every screen the same colour.
MAP: state-04 — solid and dashed strands merge; combined label 74.1% of ordinary shares
SOURCES: F032

## B09 [02:38] NINE TENTHS OF A POINT | tags: reengage
NARRATION: 74.1 is not 75. The gap is nine tenths of a percentage point. 75 was Porsche's own stated aim: the level its release said would pave the way to a domination agreement. And 75 is a number set in German company law.
VISUAL: The gauge from the cold open, now huge, the 0.9-point gap glowing oxblood.
VISUAL: The clause from the release ringed in brass: 75 PERCENT IN 2009.
VISUAL: Hard cut to a law book open under the lamp, the same number ringed on the page.
VISUAL: The 75% line drawn across the map as a thick oxblood threshold bar.
SOURCES: F032, F017

## B10 [02:53] THE DOMINATION AGREEMENT | tags:
NARRATION: Under the German Stock Corporation Act, a domination agreement needs at least three quarters of the capital represented at the vote. It is the contract that lets one company instruct another company's management. That test measures the capital in the room on the day. And 31.5 of Porsche's 74.1 points were options, which carried no votes until they were converted. So the 74.1 percent in the release counted more than Porsche could vote. That reading is ours.
VISUAL: Statute text in German filling the frame, one clause isolated in a brass box.
VISUAL: A diagram: one factory silhouette with a control line running into the roof of a second.
VISUAL: An empty meeting hall, rows of chairs, about a third of them taken by silhouettes.
VISUAL: The dashed option strand greyed out, leaving only the 42.6% solid line against the oxblood 75% bar.
SOURCES: F017, F032

## B11 [03:20] TWO STATEMENTS, ONE WEEK | tags:
NARRATION: An analyst at HSBC told the New York Times the disclosure would trigger a short squeeze. Porsche's own release said the aim was a domination agreement.
VISUAL: Newspaper column in ink and parchment, the analyst's line underscored.
VISUAL: A press release and a newspaper laid side by side on the desk, one lit, one in shadow.
VISUAL: Two date stamps falling on the same week of a calendar.
SOURCES: F028, F032

## B12 [03:29] THE BOARD | tags: board
NARRATION: The board, as it stood that week. Volkswagen AG in the middle. Porsche's holding company with 42.6 percent of the ordinary shares outright, and options over 31.5 percent more. The German state of Lower Saxony with 20.1 percent. And spread across the market, the investors who had borrowed Volkswagen shares and sold them.
VISUAL: Full power map lays out in one locked frame, nodes popping in one by one with ink-stamp taps.
VISUAL: Label pass: each line gets its number in Oswald 700, brass on ink.
VISUAL: A ring of small far-background silhouettes around the outside of the map, all facing in.
VISUAL: Locked hold on the finished map, four seconds, no camera move.
MAP: state-05 — THE BOARD: Volkswagen AG centre; Porsche SE 42.6% solid + 31.5% dashed; Lower Saxony 20.1%; short sellers as an outer ring with no ownership line
SOURCES: F007, F015, F028

## B13 [03:48] THE VOLKSWAGEN LAW | tags:
NARRATION: Lower Saxony's stake decides the rest of this story. Volkswagen is governed partly by its own statute, the Volkswagen Law of 1960. Where the Stock Corporation Act asks for three quarters of the capital represented, that law asks, at Volkswagen, for more than four fifths. So at Volkswagen the bar for a domination agreement sat above the Act's three quarters. Ordinary German company law puts the blocking threshold at 25 percent. At Volkswagen, 20 is enough.
VISUAL: A bound statute, 1960 stamped on the cover, dust in the lamp light.
VISUAL: The oxblood 75% bar sliding right and relabelling to MORE THAN 80%, the gauge left further behind.
VISUAL: Two threshold bars side by side: 25% in smoke grey, 20% in oxblood, the oxblood one shorter and thicker.
VISUAL: The Lower Saxony node thickens its control line to the Volkswagen node.
VISUAL: Oswald card: MORE THAN FOUR FIFTHS OF THE CAPITAL REPRESENTED.
MAP: state-06 — Lower Saxony's line re-drawn as a thick oxblood control line labelled 20% = BLOCK; threshold bar re-labelled more than four fifths
SOURCES: F030, F016

## B14 [04:15] NOT A GOLDEN SHARE | tags:
NARRATION: That is not a golden share. It is a line in a statute, and the line has held. In October 2013 the European Court of Justice dismissed the Commission's penalty action against Germany. The wording we can read dates from a 2009 amendment, so what the section required in 2008 cannot be read off the page we have.
VISUAL: A brass key on parchment, then a red stamp slamming across it: NO.
VISUAL: Court building in one-point perspective, deep shadow pools, no people.
VISUAL: Date card: 22 OCTOBER 2013 — ACTION DISMISSED.
VISUAL: A statute page with the amendment date stamped in the margin: 30 JULY 2009.
SOURCES: F016, F030

## B15 [04:35] A SHARE COUNT ON ITS OWN | tags: lesson, analysis
NARRATION: A share count means nothing by itself. It means something next to a threshold, and the threshold is written somewhere else, by somebody else.
VISUAL: A share certificate held up against three unlabelled bars, measured like a ruler.
VISUAL: The statute book closing on the certificate.
SOURCES: F016, F017

## B16 [04:44] WHAT WAS LEFT TO BUY | tags: analysis
NARRATION: Porsche's 42.6 percent and Lower Saxony's 20.1 percent come to 62.7 percent of the ordinary shares. That sum is ours. Reuters put the rest plainly: less than 6 percent of Volkswagen's voting stock was still floating. And by one count reported at the time, 12.9 percent of Volkswagen's shares were out on loan for short bets.
VISUAL: The map's ordinary-share pie darkening block by block until only a thin parchment wedge is left.
VISUAL: Number card: 42.6% + 20.1% = 62.7% (our arithmetic).
VISUAL: Number card: UNDER 6% STILL FLOATING.
VISUAL: Number card: 12.9% ON LOAN, 23 OCT 2008.
VISUAL: Far-background silhouettes of a dozen traders, all standing up at once.
SOURCES: F028, F007, F015

## B17 [05:03] THE SQUEEZE | tags: reengage
NARRATION: To close out, the short sellers had to buy, into a market with less than 6 percent of the voting stock still floating. On Monday the 27th of October, Volkswagen closed 146.6 percent higher. On Tuesday the 28th the price rose as much as 93 percent more, to 1,005 euros. Porsche SE said at the time that it had not been active in the market during those price movements.
VISUAL: The brass line again, this time with the buy orders drawn as small oxblood arrows hitting it from below.
VISUAL: Number card: MON +146.6% · TUE +93%.
VISUAL: The 1,005 EUR card stamping onto the top of the frame.
VISUAL: A company release on the desk, one sentence ringed in brass, PORSCHE SE, 29 OCT 2008 in the margin.
SOURCES: F028, F001

## B18 [05:28] THE PEAK | tags:
NARRATION: At the peak, Volkswagen's voting stock was worth 296 billion euros. Around 370 billion dollars on Bloomberg's figures. Exxon Mobil, the company it had just passed, closed the previous day at 343 billion dollars. At its intraday peak, by market value, a German carmaker was the most valuable company on Earth. Briefly.
VISUAL: Two bars on ink in the same currency, the brass one taller: 370 BN USD beside 343 BN USD.
VISUAL: A globe reduced to a flat ink disc with one brass dot on it.
VISUAL: The brass line rolling over at the apex and starting down.
VISUAL: The apex held, then the frame cuts to black mid-fall.
SOURCES: F002, F003, F035

## B19 [05:46] ACT TWO — THE BILL | tags: reengage
NARRATION: The campaign did not survive. Reuters reported that Porsche was forced to abandon it in 2009, as the financial crisis caused creditors to close in on its mounting debts. The debt came out of the takeover attempt: around 10 billion euros of it. For the financial year 2008/09, Porsche's holding company reported a loss before tax of 4.4 billion euros.
VISUAL: The 74.1% label on the map cracking and falling off the line.
VISUAL: A ledger closing hard, dust jumping off the cover.
VISUAL: Number card in oxblood: ~10 BN EUR DEBT.
VISUAL: Number card in oxblood: 4.4 BN EUR LOSS BEFORE TAX, FY 2008/09.
MAP: state-07 — the dashed 31.5% option line is removed; an oxblood money line labelled ~10bn debt now runs out of the Porsche SE node
SOURCES: F007, F009

## B20 [06:08] WHAT TEN BILLION LOOKS LIKE | tags:
NARRATION: On the 23rd of July 2009, Porsche's chief executive and its chief financial officer left the company with immediate effect. That November, Porsche's holding company replaced an existing credit line of 10.75 billion euros with a new one. A credit line is a limit, not money already borrowed.
VISUAL: Two empty chairs pushed back from a boardroom table, lamp still on.
VISUAL: Date card: 23 JULY 2009.
VISUAL: A bank facility document, signature pages fanned out, 10.75 BN EUR in the header.
VISUAL: The header figure held alone in frame, four seconds, no move.
VISUAL: A corridor in deep shadow, two sets of footprints leading out of frame.
SOURCES: F010, F009

## B21 [06:25] THE CASE, AND HOW IT ENDED | tags:
NARRATION: Prosecutors had suspected a secret plan, under which investors were misled and the share price manipulated. On the 18th of March 2016 the Stuttgart regional court acquitted Porsche's former chief executive, Wendelin Wiedeking, of alleged market manipulation. It rejected the same charges against former chief financial officer Holger Haerter. The judge said the board had no secret plan, and that a conviction would not have been rationally justifiable. Porsche had said that in March 2008 there was no intention to raise its stake to 75 percent of the votes.
VISUAL: A court docket page, names set in plain type, ink on parchment.
VISUAL: An empty courtroom in one-point perspective, no figures.
VISUAL: Date card and verdict card together: 18 MARCH 2016 — ACQUITTED.
VISUAL: The judge's bench alone in frame, the ruling closed on it.
VISUAL: A press statement on the desk beside the ruling, one paragraph ringed in brass, MARCH 2008 in the margin.
SOURCES: F029, F010, F017

## B22 [06:56] THE INTEGRATED GROUP | tags:
NARRATION: Porsche SE said its board approved a basic agreement on the 13th of August 2009, to build what the two companies called an integrated car group. Porsche's holding company agreed not to enter a domination agreement with Volkswagen until 2020. And Volkswagen's own articles would require more than 80 percent wherever the law required 75.
VISUAL: Two document stacks being squared up against each other on the same desk.
VISUAL: Date card: 13 AUGUST 2009 — BASIC AGREEMENT.
VISUAL: A clause ringed in brass, the words NOT UNTIL 2020 readable.
VISUAL: The threshold bar on the map re-drawn inside the articles document at more than 80%.
MAP: state-08 — the threshold bar is written into VW's articles at more than 80%; Porsche SE's control line is marked SUSPENDED UNTIL 2020
SOURCES: F011

## B23 [07:15] THE BAR IN TWO PLACES | tags: lesson, analysis
NARRATION: The level the statute set for Volkswagen was now written into Volkswagen's own articles as well, and it is still in the articles today. A threshold in two places is harder to move than a threshold in one.
VISUAL: Side by side: the statute page and the articles page, the same number ringed on each.
VISUAL: A hand pencilling the number into the bound articles document.
VISUAL: Hold on the gap between the parchment line and the bar, two seconds, no move.
SOURCES: F011, F016

## B24 [07:29] A NEW NAME IN THE REGISTER | tags:
NARRATION: The next day, the 14th of August 2009, Qatar Holding agreed to buy 10 percent of the ordinary shares in Porsche's holding company. The families kept the other 90 percent of them. That December, Reuters reported that Qatar Holding, after exercising options in Volkswagen, held 17 percent of Volkswagen's share capital.
VISUAL: A third node fading up on the map in brass outline: QATAR HOLDING.
VISUAL: An ownership line drawn from it into the Porsche SE node, labelled 10% OF ORDINARY SHARES.
VISUAL: The two family nameplates on the desk, with a third plate set down beside them.
VISUAL: A second line drawn from Qatar Holding to the Volkswagen node, labelled 17% OF SHARE CAPITAL, DEC 2009.
VISUAL: The oxblood debt line still running out of the Porsche SE node, unchanged.
MAP: state-09 — Qatar Holding node appears with a 10% line into Porsche SE and a 17% line into Volkswagen AG
SOURCES: F012, F033

## B25 [07:47] VOLKSWAGEN BUYS PORSCHE | tags: reengage
NARRATION: Three years of negotiation later, the deal ran the other way. On the 4th of July 2012, Volkswagen announced it would buy the 50.1 percent of Porsche's carmaker it did not already own. The price: about 4.46 billion euros in cash, plus one new Volkswagen ordinary share.
VISUAL: The arrowheads on the money line between the two big nodes reversing direction one by one.
VISUAL: Date card: 4 JULY 2012.
VISUAL: Number card: 50.1% · 4.46 BN EUR · + 1 ORDINARY SHARE.
VISUAL: A single share certificate laid on top of a stack of banknote bundles.
MAP: state-10 — Porsche AG node moves inside the Volkswagen AG boundary; money line runs VW to Porsche SE
SOURCES: F013

## B26 [08:03] THE TERMS | tags:
NARRATION: The purchase closed on the 1st of August 2012. Porsche's holding company kept 32.2 percent of Volkswagen's capital and said it would pay down 2 billion euros of debt. By the end of October 2012 it described itself as virtually free of debt.
VISUAL: Date card: 1 AUGUST 2012 — CLOSED.
VISUAL: The oxblood debt line thinning out of the Porsche SE node and disappearing.
VISUAL: Number card: 32.2% OF VW CAPITAL RETAINED.
MAP: state-11 — Porsche SE's debt line removed; its ownership line into VW relabelled 32.2% of capital
SOURCES: F013

## B27 [08:19] THE BUYER BECAME THE SELLER | tags: analysis
NARRATION: So the company that set out to buy Volkswagen had sold Volkswagen its carmaker. The 911 was now built inside the group Porsche had tried to take. The holding company sold the car business and kept its Volkswagen shares.
VISUAL: The 911 silhouette sliding across the frame and coming to rest inside the Volkswagen factory outline.
VISUAL: The map's two nodes with the ownership arrow now pointing both ways at once, held for a beat.
VISUAL: An empty chair at the head of a long table, the lamp still lit, no figure in frame.
SOURCES: F013, F007

## B28 [08:32] ACT THREE — 2022 | tags: reengage
NARRATION: Ten years later the same threshold came back, from the other side of the table. In 2022 Volkswagen decided to float Porsche's carmaker on the stock exchange. It built that float in two halves.
VISUAL: Lateral track across ten date cards, 2012 to 2022, each one ticking past.
VISUAL: A Frankfurt exchange hall in deep shadow, boards blank.
VISUAL: The Porsche AG node, still inside the Volkswagen boundary, starting to glow brass at the edge.
SOURCES: F022

## B29 [08:44] ONE LINE ON THE TOP JOB | tags:
NARRATION: In July 2022 Volkswagen announced that chief executive Herbert Diess would leave at the end of August. Porsche's chief executive, Oliver Blume, would replace him on the 1st of September. The company gave no reason. Blume kept the Porsche job too.
VISUAL: Two name cards in Oswald, one sliding out of frame, one sliding in.
VISUAL: Date card: 22 JULY 2022 — ANNOUNCED.
VISUAL: An office nameplate slot with two plates in it at the same time.
SOURCES: F026

## B30 [08:59] TWO CLASSES AGAIN | tags:
NARRATION: Porsche's carmaker was given two classes of share, the same split as Volkswagen itself. Ordinary shares that vote, preferred shares that do not. The offering sold only the preferred ones.
VISUAL: The two paper stacks from earlier, back under the same lamp, now labelled PORSCHE AG.
VISUAL: An offering prospectus open to the share-class page, one column greyed out.
VISUAL: A queue of far-background silhouettes at a counter, each handed a brass certificate marked NO VOTE.
SOURCES: F022, F023

## B31 [09:09] WHY SELL THE SILENT HALF | tags: analysis
NARRATION: Selling the non-voting shares raises money and gives up no votes. The buyers get the dividend and the share price. The seller keeps the register. On our reading that is the whole point of a two-class structure.
VISUAL: A cash line and a vote line leaving the same node in opposite directions.
VISUAL: ANALYSIS tag in the corner, Oswald 500, uppercase.
VISUAL: A ledger with two columns, the money column filling, the votes column untouched.
SOURCES: F022, F023

## B32 [09:22] THE OFFERING | tags:
NARRATION: The preferred shares were priced at 82.50 euros, the top of the range, and started trading in Frankfurt on the 29th of September 2022. Volkswagen raised 9.4 billion euros from them. Twelve and a half percent of Porsche had been sold, with no votes attached.
VISUAL: Price card stamping on: EUR 82.50.
VISUAL: An exchange board filling with one line of brass type.
VISUAL: Number card: 9.4 BN EUR RAISED · 12.5% SOLD · NO VOTES.
VISUAL: Wide shot of the hall, now full of far-background silhouettes, all facing the board.
MAP: state-12 — Porsche AG node gains outside-investor nodes on dividend lines only, no control lines
SOURCES: F022, F023
HEADLINE: EUR 82.50 IPO price per Porsche AG preferred share; EUR 9.4bn raised by VW — F022

## B33 [09:38] THE CLASS THAT WAS NOT LISTED | tags:
NARRATION: Porsche's ordinary shares were not listed in the offering, and they are untraded. Whoever holds them casts the votes at the carmaker.
VISUAL: The greyed-out prospectus column from earlier, now the only thing in frame.
VISUAL: A locked ledger drawer, brass keyhole, no key.
SOURCES: F023, F025

## B34 [09:46] THE SAME ACT AGAIN | tags: analysis
NARRATION: And under the same Stock Corporation Act as before, a domination agreement at the carmaker needs three quarters of the capital represented. The Volkswagen Law covers Volkswagen; at the carmaker, the Act's three quarters is the bar we can point to. That reading is ours.
VISUAL: The statute page from act one back under the lamp, the same clause ringed in brass.
VISUAL: The 75% threshold bar drawn again, this time across the Porsche AG node.
VISUAL: ANALYSIS tag in the corner, Oswald 500, uppercase.
SOURCES: F017, F025, F016

## B35 [10:02] THE OTHER HALF OF THE DEAL | tags: reengage
NARRATION: The offering was the half the public saw. The other half had been signed eleven days earlier, and none of those shares went to the public.
VISUAL: A calendar with the 29th circled, then a hand moving back to circle the 18th.
VISUAL: Two document piles, one on the exchange floor, one in a dark office.
VISUAL: Hard cut to black, one beat of silence.
SOURCES: F019, F022

## B36 [10:11] THE MOVE | tags: move, wow
NARRATION: On the 18th of September 2022, Porsche's holding company signed a purchase agreement with Volkswagen AG. It was buying 25 percent plus one share of the carmaker's ordinary shares. The voting ones. Volkswagen was the seller. The price was the offering price plus a premium of 7.5 percent. Porsche SE said the total came to 10.1 billion euros.
VISUAL: The signature page under the lamp, pen still on the paper, no face in shot.
VISUAL: A vote line drawing itself from Porsche SE straight into the Porsche AG node, thick oxblood with a parchment edge.
VISUAL: Number card, stamped one line at a time: 25% + 1 SHARE · EUR 82.50 + 7.5% = EUR 88.69 · EUR 10.1 BN.
VISUAL: The threshold bar at Porsche AG with the new line arriving exactly at 25 percent and one share past it.
VISUAL: Slow push-in to a single share certificate lying apart from the stack.
MAP: state-14 — THE MOVE: Porsche SE gains a 25%+1 control line into Porsche AG, drawn one step at a time against the 75% bar
SOURCES: F019, F020
HEADLINE: EUR 10.1bn total, EUR 88.69 per ordinary share, for 25% plus one ordinary share of Porsche AG — F020

## B37 [10:32] HOW IT WAS PAID FOR | tags:
NARRATION: The two blocks together brought in 19.5 billion euros, and Volkswagen agreed to pay 49 percent of that to its shareholders as a special dividend. Porsche SE said it raised around 7.1 billion euros of debt capital for the purchase. The second tranche was settled against its share of that dividend. Porsche SE is a Volkswagen shareholder, so part of what Volkswagen collected came back to the buyer. The purchase closed on the 9th of January 2023.
VISUAL: A syndicate signature page, a dozen signatures in two columns.
VISUAL: Number card: 19.5 BN EUR FROM BOTH BLOCKS · 49% OUT AS SPECIAL DIVIDEND.
VISUAL: Number card: ~EUR 7.1 BN DEBT RAISED (PORSCHE SE).
VISUAL: The teal dividend line curving out of the Volkswagen node, around, and back to the Porsche SE node, where it meets the oxblood debt line and cancels.
VISUAL: Date card: 9 JANUARY 2023 — CLOSED.
MAP: state-13 — special-dividend money line drawn from VW out to all shareholders, with the Porsche SE branch highlighted
SOURCES: F021, F022, F014
HEADLINE: around EUR 7.1bn of debt capital raised by Porsche SE for the purchase — F021

## B38 [10:59] WHAT VOLKSWAGEN WAS LEFT WITH | tags: analysis
NARRATION: Volkswagen remains the majority shareholder of the carmaker. By our arithmetic it also kept just under three quarters of the voting shares. Seventy-five percent, less one share. The one share it sold moves the number across the line.
VISUAL: A gauge at the Porsche AG node filling to just under 75 percent and stopping.
VISUAL: One certificate lifted out of an unlabelled stack, held alone in the light.
VISUAL: ANALYSIS tag in the corner, Oswald 500, uppercase.
VISUAL: The gap between the gauge and the bar, one share wide, held for two seconds.
SOURCES: F019, F023

## B39 [11:12] THE MIRROR | tags: analysis
NARRATION: Twenty-five percent plus one of the voting shares is a blocking minority: the power to stop. Reuters describes Porsche SE's holding that way, in the untraded voting shares of the carmaker. The threshold it works against is the Act's three quarters, the same test Porsche aimed at in 2008. That the number was chosen to sit on that threshold is our reading.
VISUAL: Split frame: the 2008 gauge stopped just under 75 on the left, the 2022 gauge just over 25 on the right.
VISUAL: A door being held open by one foot, nothing else in frame.
VISUAL: ANALYSIS tag in the corner, Oswald 500, uppercase.
VISUAL: The two gauges sliding together until the thresholds line up exactly.
VISUAL: Hold on the matched thresholds, three seconds, locked frame.
MAP: state-15 — the 2008 and 2022 states shown side by side, both against a three-quarters bar
SOURCES: F025, F017, F019

## B40 [11:34] THE BOARD TODAY | tags:
NARRATION: The board as it stands today. At the end of 2025, Porsche's holding company held 31.9 percent of Volkswagen's subscribed capital, and 53.3 percent of the voting rights. The gap between those two numbers is the preferred shares.
VISUAL: The present-day map laying out in a locked frame, nodes stamping in.
VISUAL: Two gauges side by side on the Porsche SE node: 31.9% CAPITAL and 53.3% VOTES.
VISUAL: The preferred-share block drawn in as the grey wedge that separates the two numbers. Note for the Visual Director: do not build the wedge as an exact reconciliation; the two figures do not resolve to each other precisely.
VISUAL: Locked hold on the two gauges, four seconds.
MAP: state-16 — THE BOARD TODAY: Porsche SE 31.9% capital / 53.3% votes; preferred-share wedge shown separately
SOURCES: F014
HEADLINE: 31.9% of VW subscribed capital and 53.3% of VW voting rights, as of 31 Dec 2025 — F014

## B41 [11:48] THE REST OF THE VOTES | tags:
NARRATION: Lower Saxony still holds 20.0 percent of the votes. Qatar Holding holds 17.0 percent. The free float is 9.7 percent of the voting shares, all of them that anyone can buy. And more than four fifths of the capital represented is still what the key resolutions need.
VISUAL: The remaining nodes stamping onto the map with their numbers: 20.0% · 17.0% · 9.7%.
VISUAL: The four-fifths threshold bar drawn across the whole map in oxblood.
VISUAL: The Lower Saxony control line thickening until it is the heaviest line in frame.
VISUAL: Locked hold on the complete map, every number readable.
MAP: state-17 — Lower Saxony 20.0%, Qatar Holding 17.0%, free float 9.7%; four-fifths threshold bar across the map
SOURCES: F015, F016

## B42 [12:04] WHAT 53.3 PERCENT BUYS | tags: lesson, analysis, close:L1
NARRATION: The 2008 holding ran out at a line in a statute. Today the question has a smaller number in it. A holder with 53.3 percent of the votes cannot do as it likes with Volkswagen. The key shareholder resolutions need more than four fifths of the capital represented, and a holder with 20.0 percent can stop them. Owning isn't controlling.
VISUAL: The 53.3% gauge and the 20.0% bar in the same frame, the smaller bar casting the longer shadow.
VISUAL: The 53.3 gauge clears the frame, then the 2008 gauge returns alone in a dated inset, still stopped short of its bar.
VISUAL: Three threshold bars from across the episode stacking up, each dated.
VISUAL: The full map dimming to a single oxblood control line.
SOURCES: F014, F015, F016

## B43 [12:25] YOUR TURN | tags: your-turn
NARRATION: One question, pinned in the comments. Volkswagen's own statute means a 20 percent shareholder can block the resolutions that need more than four fifths of the capital represented. Does a rule like that protect a company, or does it put it permanently out of reach? Say which.
VISUAL: The 20 percent bar alone on an ink frame, the rest of the map gone.
VISUAL: The question in Oswald 700, lower third, parchment on ink.
VISUAL: Cut to black on the last word, no outro card.
SOURCES: F016, F015
