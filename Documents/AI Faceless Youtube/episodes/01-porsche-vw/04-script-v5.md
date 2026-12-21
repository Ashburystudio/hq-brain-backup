# Script — Episode 01: How Porsche Briefly Made VW the World's Most Valuable Company — v5
Title: How Porsche Briefly Made VW the World's Most Valuable Company
Thumbnail promise: a share-price line shooting vertically up the frame + "MOST VALUABLE"
Structure: dynasty · Type: evergreen · Hook type: cold-fact
Story: Porsche SE, the holding company of the Porsche and Piëch families, wanted 75 percent of Volkswagen's votes and the domination agreement its own release named. The financial crisis and about ten billion euros of debt stood in the way, and in 2009 the takeover campaign was abandoned. It ended with Volkswagen buying Porsche's carmaker in 2012, and with Porsche SE paying 10.1 billion euros in 2022 for 25 percent plus one of that carmaker's voting shares — while keeping the majority of Volkswagen's votes it still holds.

**Written against `05-script-review-v4.md` (v4 FAIL, 76/100, hook 8).** Same shape, same 32 blocks, same scenes: the three priorities, the three Writer-flag rulings and every line-level fix are applied. v1–v4 are untouched.

**Timestamps are at the locked narration pace 1.0 (~170 wpm, bible s.2).** Run the checker at that pace so stated and computed times agree:
`PYTHONIOENCODING=utf-8 python .claude/skills/retention-scriptwriting/scripts/script_check.py episodes/01-porsche-vw/04-script-v5.md --factsheet episodes/01-porsche-vw/03-factsheet.md --bible bible/show-bible.md --type evergreen --wpm 170`

## Changes in v5

| Review item | In v5 |
|---|---|
| **P1 — B03 "That buying had come from one company" (automatic fail #2)** | Gone. The scarcity now carries the Porsche link in Reuters' and CNBC's order and words — "after a buying spree by Porsche", "bought up nearly all the remaining free float" — with F028 cited in B03. Nothing hands Tuesday's buying to Porsche; F039's denial (B11) and F040's no-secret-plan (B22) stand. |
| **P1 — B15 "the rights to 74.1 percent of Volkswagen's votes were still on the page" (automatic fail #2)** | Cut, with the "gauge still at 74.1" visual. No row says what became of the options in 2009, so nothing replaces it: the 2009 blocks say only what F009, F010, F011, F012, F031 and F033 support. |
| **P1 — shares / votes / company blur (B03, B07, B13, B29, MAP state-01)** | "Rights to 74.1 percent" is gone everywhere. B03 and state-01 use the release's own frame (74.1 percent of the **ordinary shares**, shares held plus options), B06 carries the 42.6 / 31.5 definition for the rest of the script, B07 asks about "nearly a third of a company's ordinary shares", and B29 measures 2008 against "its own 75 percent aim", not against "three quarters of Volkswagen". |
| **P2 — 2009 ran backwards and the reversal was told three times** | 2009 is now in date order: the aim and the bill (B14) → 23 July, the two departures (B15) → 13 August, the Basic Agreement as the turn at the 5:5x re-engagement (B16) → the 2020 and 80-percent clauses (B17) → the four-fifths explainer (B18) → 14 August Qatar, November's loss and credit line, December's 17 percent (B19). The table turns once, in B16, and B16 is the first time the viewer hears that Porsche SE agreed to be merged into Volkswagen. |
| **P2 — three retrospective attributions in two blocks** | One voice left in 2009: the New York Times, in B14, for the debt and the failed attempt. Reuters' 2016 "forced to abandon … seek a rescue" is out; "It never got there" carries the failure as fact (F007, F014). |
| **P3 — the main question closed at 7:25** | B03's question is re-aimed: how does that company end up selling Volkswagen its own carmaker **and still hold more than half of Volkswagen's votes today**. B20–B21 answer the first half at 7:2x; the second half stays open to B32, which closes it with the 2025 map. |
| **P3 — the ending's 53.3 percent had no setup** | B21 now ends on the 2012 voting position: the carmaker moved, the votes did not — 50.7 percent of Volkswagen's common stock, by the New York Times's count (F013). The 2012 50.7 and the 2025 53.3 are dated and in different blocks; 74.1 and 53.3 are never set side by side (F017). |
| **Writer flag 1 — Diess** | Left out, per the Critic's ruling. His name appears zero times. This is a departure from the passed card ("Diess once") and is in the report to the Showrunner for the owner. |
| **Writer flag 2 — B12's labelled reading** | Narrowed. B12 keeps 75 as Porsche SE's **stated** route and three quarters as the **Act's general** rule, and the right to instruct management stays our reading (F017 ANALYSIS). The claim "at 75 percent Porsche SE could have signed one" is gone; B12 now ends on the open question that B17 and B18 answer with Volkswagen's four fifths (F030), so the 75-vs-80 point is settled once. |
| **Writer flag 3 — B13's 15-percent board seats** | Cut. The rule comes from Volkswagen's current articles, and the state's board-appointment right of 2008 was repealed in December 2008 (F016), so it is wrong for "the board, as it stood that week". Not used in B32 either. |
| **Watch item 2 — B22's names** | The allegation sentence is unnamed ("two former executives"); both men are named in the acquittal sentence (F029, F044). The 30-month ask is cut rather than split off, and the two-seated-figures visual is replaced with empty chairs so nothing reads as a claim about two living men. |
| **Line-level fixes** | B01 (296bn out of the narration, one number per sentence, ends on the forced buying) · B05 ("Two numbers: 75, and 20." cut; the 75 · 20 visual plant kept) · B08 (12.9 percent attributed to CNBC) · B09 (the HSBC reading attributed inside its own sentence; 1,005.01 and 93 percent dropped to one figure) · B10 (the locked market-value qualifier) · B11 (attribution in front of the denial; the trailing "own words" line cut) · B13 ("holding borrowed shares" → had sold them and owed them back) · B18 ("anywhere else" → under the standard German Act) · B20 (one clause for Volkswagen's existing minority) · B25 (the 18th of September cut, so B28 keeps the reveal) · B30 (shrunk to the Reuters sentence, the three-quarters test and the limit) · B32 (free float moved to the MAP line). |
| **Housekeeping (v4's log was wrong)** | v4 has 32 blocks, the acquittal in B22 and the ending in B32 — not 31, B21 and B31. v5 also has 32 blocks: the bill folds into B14 and 23 July becomes its own block. No fused table rows. |
| **Owner decisions (unchanged)** | Dynasty structure, engine "turning the tables"; no heist or concealment framing; C1 unused; no fine figures; no Tuesday close and no Volkswagen closing price; the criminal acquittal only; "at its intraday peak, by market value" kept; no F006 ratio (the NYT's "much larger company" attributed). |

## B01 [00:00] THE SCREEN | tags: hook
NARRATION: On Tuesday the 28th of October 2008, one Volkswagen ordinary share touched 1,005.01 euros. At its intraday peak, by market value, Volkswagen was the most valuable company in the world. 370 billion dollars. Exxon Mobil, at Monday's close, was worth 343. It held the title briefly. And the people buying at that price had no choice.
VISUAL: A single brass share-price line climbing vertically up a black frame, almost off the top edge.
VISUAL: Date card in Oswald, lower third: 28 OCTOBER 2008.
VISUAL: A round-head trader in shirtsleeves, phone to his ear, looking up at the line, mouth a flat line.
VISUAL: Two value cards side by side on ink, both in dollars: a tall brass bar at 370 BN, a shorter smoke-grey one at 343 BN.
VISUAL: Slow push-in on the brass bar until it fills the frame.
VISUAL: A dealing-desk hand reaching for a phone that is already off the hook.
MAP: —
SOURCES: F001, F002, F003, F035
HEADLINE: EUR 1,005.01 intraday high, 28 Oct 2008; VW at $370bn against Exxon Mobil's $343bn, with EUR 296bn of voting stock at the peak — F001, F002, F003, F035

## B02 [00:19] THE FORCED BUYERS | tags:
NARRATION: The shares were climbing because investors who had bet against Volkswagen were being forced to buy them. A short seller borrows the stock, sells it, and has to buy it back later to close the bet. That Tuesday, buying it back meant finding Volkswagen ordinary shares. There were almost none to find. Reuters explained why: short sellers scrambled to find shares after a buying spree by Porsche.
VISUAL: A borrow ticket on a desk, stamped and dated, the return date circled in oxblood.
VISUAL: Three steps drawn as three ink stamps: BORROW · SELL · BUY BACK.
VISUAL: An order book with almost every sell line struck through, one thin row left.
VISUAL: The brass line jerking upward in three hard steps, not a smooth curve.
VISUAL: A newspaper column under the lamp, the phrase A BUYING SPREE BY PORSCHE underscored in brass.
VISUAL: A ticket spike on the desk with one unfilled buy order pushed onto it.
MAP: —
SOURCES: F028

## B03 [00:43] THE PROMISE | tags: promise, open:L1
NARRATION: CNBC put it harder. Porsche had bought up nearly all the remaining free float. The buyer was Porsche Automobil Holding SE, the holding company of the Porsche and Piëch families. Two days earlier it had published its own total: 74.1 percent of Volkswagen's ordinary shares, counting shares it held and options it had bought. So how does that company end up selling Volkswagen its own carmaker, and still hold more than half of Volkswagen's votes today?
VISUAL: Two name plates on a desk, parchment on ink: PORSCHE · PIËCH.
VISUAL: A broadcast caption frozen under the lamp: NEARLY ALL THE REMAINING FREE FLOAT.
VISUAL: A parchment gauge filling to 74.1 percent and holding.
VISUAL: The ownership line between two map nodes reversing direction with a hard snap.
VISUAL: Four date cards flicking past: 2008 · 2009 · 2012 · 2022.
VISUAL: A 911 silhouette being drawn inside a factory outline, then held.
MAP: state-01 — Porsche SE node appears with a line to Volkswagen AG labelled 74.1% of the ordinary shares (shares held plus options)
SOURCES: F028, F032, F014

## B04 [01:10] WHAT A HOLDING COMPANY HOLDS | tags:
NARRATION: Porsche SE is a holding company. Its business is shares: what it holds, and what holding them lets it decide. Through 2008 it was buying Volkswagen's ordinary shares, the class that carries the votes. Volkswagen's preferred shares carry none. A percentage of Volkswagen means nothing on its own: votes and capital are two different counts.
VISUAL: A brass nameplate screwed to an ink door: PORSCHE AUTOMOBIL HOLDING SE.
VISUAL: Two stacks of paper under one lamp, the left stamped VOTES in oxblood, the right stamped NO VOTE in brass.
VISUAL: A hand sliding the two stacks apart on the desk.
VISUAL: A share certificate under a desk lamp, cross-hatched shadow across it.
VISUAL: Pie of all shares beside a pie of voting shares only, visibly different.
SOURCES: F014, F023

## B05 [01:29] MARCH 2008 | tags:
NARRATION: In March 2008, Porsche was sitting on a long-held 31 percent direct stake. Reuters reported what it said then. It was not seeking to increase its holding to 75 percent — bearing in mind, it said, that the state of Lower Saxony holds a 20 percent stake in Volkswagen.
VISUAL: A press cutting dated March 2008 under the lamp, one paragraph ringed in brass.
VISUAL: Number card in Oswald on ink: 31% HELD.
VISUAL: Map node for Lower Saxony fading up in smoke grey with 20% beside it.
VISUAL: Two numbers stamped onto parchment and held four seconds: 75 · 20.
SOURCES: F043, F015

## B06 [01:46] SUNDAY, THE 26TH OF OCTOBER | tags:
NARRATION: Sunday the 26th of October 2008, Stuttgart. Porsche SE publishes a release headed: Porsche heads for domination agreement. It holds 42.6 percent of Volkswagen's ordinary shares, and cash-settled options over a further 31.5 percent. A total of 74.1 percent, in its own words. The aim, it says, is 75 percent in 2009, paving the way to a domination agreement. The gap is nine tenths of a percentage point. It is publishing, it says, because there are by far more short positions in the market than expected.
VISUAL: A press release sliding out of a fax tray, lit hard from the side.
VISUAL: Sunday ringed on a desk calendar in oxblood, the office around it dark.
VISUAL: Oswald card, three lines: 42.6% · 31.5% · TOTAL 74.1%.
VISUAL: The ownership line splitting into a solid parchment strand and a dashed brass strand, then merging.
VISUAL: A clause ringed in brass: PAVING THE WAY TO A DOMINATION AGREEMENT.
MAP: state-02 — Porsche SE's line to Volkswagen AG splits: solid 42.6% held, dashed 31.5% options
SOURCES: F032, F036, F007
HEADLINE: 74.1% of VW ordinary shares (42.6% held + 31.5% cash-settled options), stated in Porsche SE's release of 26 Oct 2008 — F032 (F007)

## B07 [02:16] OPTIONS OVER A THIRD OF A COMPANY | tags: analysis
NARRATION: What does an option over nearly a third of a company's ordinary shares give you? On settlement, the release said, Porsche would receive in cash the difference, and the shares would be bought in each case at market price. Money, not stock. Until they were converted, those options carried no votes. That reading is ours. German law did not require Porsche to show them at all: pure cash-settled options do not require disclosure, BaFin's spokeswoman said. Porsche disclosed them itself.
VISUAL: Two desks, one lamp each: on the left a share certificate passing hands, on the right only a cheque sliding across.
VISUAL: The release page under the lamp, the settlement paragraph ringed in brass.
VISUAL: A vote line drawn from the solid strand only; the dashed strand gets none.
VISUAL: ANALYSIS tag in the corner of the frame, Oswald 500, uppercase.
VISUAL: An empty regulator's lectern, one microphone, a quotation card beside it.
SOURCES: F032, F036, F038

## B08 [02:45] A MARKET WITH NOTHING LEFT IN IT | tags:
NARRATION: Reuters called it a surprise announcement. And it landed in a market that had nothing left in it. CNBC reported one count: on the Thursday before, 12.9 percent of Volkswagen's shares were out on loan for short bets, the highest of any German company. Less than 6 percent of the voting stock was still floating. Porsche said it was disclosing so that short sellers could settle their relevant positions without rush.
VISUAL: A newspaper column under the lamp, the word SURPRISE underscored in brass.
VISUAL: Number card: 12.9% ON LOAN · 23 OCT 2008 · CNBC.
VISUAL: A trading-floor wide shot, far-background silhouettes, every screen the same colour.
VISUAL: A float ring drawn around the Volkswagen node and thinned to a hairline.
VISUAL: The release page again, the "without rush" line ringed in brass.
MAP: state-03 — free float ring around Volkswagen AG drawn at under 6% of the voting stock
SOURCES: F028, F042, F036

## B09 [03:10] SO THEY HAD TO BUY | tags: reengage
NARRATION: So they had to buy. On Monday the 27th, Volkswagen gained 146.6 percent on the close. On Tuesday morning the stock went above 1,000 euros. By 11:10 in the morning in Frankfurt it was up 55 percent. The whole German market moved with it: the DAX rose 10 percent. The New York Times printed one analyst's reading of it, from Horst Schneider of HSBC: Porsche heads for a domination agreement and triggers a short squeeze.
VISUAL: The brass line redrawn from Monday's open, climbing in one unbroken sweep.
VISUAL: Number card: +146.6% · MONDAY 27 OCTOBER.
VISUAL: The figure 1,005.01 stamping onto the frame over the apex.
VISUAL: A board of index tickers, the DAX row highlighted in brass.
VISUAL: Newspaper column in ink and parchment, the analyst's line underscored, the masthead visible.
SOURCES: F042, F001, F028

## B10 [03:37] THE EJECT BUTTON | tags:
NARRATION: There was an index rule waiting underneath all of this. If the free float in Volkswagen's ordinary shares fell below 5 percent, the Frankfurt index committee would replace them in the DAX automatically. Volkswagen, for one morning the most valuable company in the world by market value, could have dropped out of its own index. On Tuesday, Deutsche Börse said it planned no changes. BaFin said it was monitoring trading in Volkswagen shares.
VISUAL: A rulebook open under the lamp, one line ringed: FREE FLOAT BELOW 5%.
VISUAL: An index board with one row lifting out of its slot, held half-removed.
VISUAL: Threshold bar in oxblood labelled 5%, the hairline float ring beside it.
VISUAL: A short printed statement on exchange letterhead, stamped NO CHANGES.
VISUAL: A regulator's window, blinds half drawn, one lamp on inside.
SOURCES: F042, F038, F001

## B11 [04:02] THE PEAK GIVES WAY | tags:
NARRATION: Then the peak gave way. CNBC reported the stock paring its gains to 30 percent up, at 680 euros. On the Wednesday, Porsche SE answered in public, in its own words: Porsche SE denies all responsibility for these market distortions. It said it had not been active in the market during the price movements, and that it had informed BaFin in advance.
VISUAL: The brass line rolling over at the apex and stepping down twice.
VISUAL: Number card: 680 EUR · +30%.
VISUAL: A statement page under the lamp, the denial sentence ringed in oxblood.
VISUAL: A round-head spokesman at a lectern, lit from below, mouth closed.
VISUAL: Two documents laid side by side on ink: PRESS RELEASE · REGULATOR'S COPY.
SOURCES: F042, F028, F039

## B12 [04:24] WHY 75 | tags: analysis
NARRATION: Why 75, and not 51? Because of the contract Porsche SE's own release had named. Under the German Stock Corporation Act, a domination agreement needs a majority of at least three quarters of the capital represented at the vote. Our reading: that is the contract that gives one company the right to instruct another company's management. Seventy-five was the number Porsche SE put on its route to it. Whether three quarters would have been enough at Volkswagen is a separate question, and 2009 answers it.
VISUAL: A law book open under the lamp, the three-quarters clause ringed in brass.
VISUAL: A diagram: one factory silhouette with a control line running into the roof of a second.
VISUAL: An empty meeting hall, rows of chairs, about a third of them taken by silhouettes.
VISUAL: The 75% line drawn across the map as a thick oxblood threshold bar.
VISUAL: The release clause stamped beside the statute clause, same frame, same size.
VISUAL: ANALYSIS tag in the corner of the frame, Oswald 500, uppercase.
SOURCES: F017, F036

## B13 [04:54] THE BOARD | tags: board
NARRATION: The board, as it stood that week. Volkswagen AG in the middle. Porsche SE with 42.6 percent of the ordinary shares outright, and options over 31.5 percent more. The state of Lower Saxony with 20.1 percent, Volkswagen's second-biggest owner. A free float under 6 percent of the voting stock. And around the outside, the investors who had sold borrowed shares and still owed them back.
VISUAL: Full power map lays out in one locked frame, nodes popping in with ink-stamp taps.
VISUAL: Label pass: each line gets its number in Oswald 700, brass on ink.
VISUAL: A ring of small far-background silhouettes around the outside of the map, all facing in.
VISUAL: Locked hold on the finished map, four seconds, no camera move.
MAP: state-04 — THE BOARD: Volkswagen AG centre; Porsche SE 42.6% solid + 31.5% dashed; Lower Saxony 20.1%; borrowed-share sellers as an outer ring with no ownership line
SOURCES: F007, F015, F028

## B14 [05:17] THE AIM AND THE BILL | tags:
NARRATION: The aim was 75 percent in 2009. It never got there. What the attempt left behind was debt. The New York Times, writing in 2012, put it at around 10 billion euros from the botched takeover. A failed attempt, in its words, to acquire a much larger company.
VISUAL: The parchment gauge going dark, the lamp above it switching off.
VISUAL: A calendar page torn to 2009, the new page blank.
VISUAL: An invoice sliding under the lamp, the total stamped in oxblood.
VISUAL: Number card: ~EUR 10 BN DEBT — NEW YORK TIMES, 2012.
VISUAL: The ownership line between the two nodes thinning and starting to drag.
SOURCES: F007, F009, F031
HEADLINE: around EUR 10bn of debt from the failed takeover (NYT, 2012) — F009, F031

## B15 [05:34] THE 23RD OF JULY | tags:
NARRATION: Then the people went. On the 23rd of July 2009, Porsche's chief executive and its chief financial officer left the company with immediate effect. Our sources give no reason. What the company did next, it did with Volkswagen. Volkswagen had begun talks with Porsche that year, the same paper wrote. Three weeks after the departures, Porsche SE's supervisory board met.
VISUAL: Two empty chairs pushed back from a long table, nameplates face down.
VISUAL: Date card: 23 JULY 2009 — WITH IMMEDIATE EFFECT.
VISUAL: A newspaper paragraph under the lamp, the word TALKS underscored in oxblood.
VISUAL: A long boardroom table seen end-on, one lamp over the far end.
SOURCES: F010, F031

## B16 [05:55] THE 13TH OF AUGUST | tags: reengage
NARRATION: On the 13th of August 2009, Porsche SE's supervisory board approved a Basic Agreement with Volkswagen: one integrated car group. The stated joint purpose was to merge Porsche SE into Volkswagen during 2011, if the legal requirements were met. The company that had bid for Volkswagen had agreed, on paper, to be taken into it.
VISUAL: An agreement on the desk under two pens, both caps off.
VISUAL: Date card: 13 AUGUST 2009 — BASIC AGREEMENT APPROVED.
VISUAL: The map's two nodes drawn inside one outline, the outline dashed and labelled PLANNED 2011.
VISUAL: The arrow between the nodes redrawn pointing the other way.
MAP: state-05 — ANNOUNCED PLAN ONLY: a dashed outline drawn around both nodes, labelled "merger of Porsche SE into VW, planned 2011"
SOURCES: F011

## B17 [06:15] EIGHTY, WHERE THE LAW SAYS SEVENTY-FIVE | tags:
NARRATION: That agreement also closed the door Porsche SE had been trying to open. No domination agreement with Volkswagen until 2020. And one clause went further: Volkswagen's articles were to require more than 80 percent, where the law requires 75. Why 80, at Volkswagen?
VISUAL: A clause ringed in oxblood: NO DOMINATION AGREEMENT UNTIL 2020.
VISUAL: The oxblood threshold bar sliding right and relabelling: MORE THAN 80%.
VISUAL: A door in an ink corridor, closing, one lamp above it.
MAP: —
SOURCES: F011

## B18 [06:30] MORE THAN FOUR FIFTHS | tags:
NARRATION: Because Volkswagen has a statute of its own. Where the Stock Corporation Act asks for at least three quarters of the capital represented at a vote, the Volkswagen Law asks, at Volkswagen, for more than four fifths. It covers every resolution the Act gives a three-quarters majority, a domination agreement included. So at Volkswagen a 20 percent holder blocks what it would take 25 percent to block under the standard German Act.
VISUAL: A bound statute, 1960 stamped on the cover, dust in the lamp light.
VISUAL: Oswald card: MORE THAN FOUR FIFTHS OF THE CAPITAL REPRESENTED.
VISUAL: Two threshold bars side by side: 25% in smoke grey, 20% in oxblood, the oxblood one shorter and thicker.
VISUAL: The Lower Saxony node thickening its line into Volkswagen, the 20.1% label held.
MAP: state-06 — threshold bar relabelled "more than four fifths of the capital represented"; Lower Saxony's 20.1% line redrawn as a block line
SOURCES: F030, F016, F015, F011

## B19 [06:55] QATAR, AND THE NOVEMBER NUMBERS | tags:
NARRATION: The day after that agreement, money came in from the Gulf. On the 14th of August, Qatar Holding agreed to buy 10 percent of Porsche SE's ordinary shares. In November the holding company's own numbers arrived. A loss before tax of 4.4 billion euros for the 2008/09 financial year. And a credit line of 10.75 billion euros, replaced by a new one. By December, Qatar said that after exercising options in Volkswagen it held 17 percent of Volkswagen's share capital.
VISUAL: A new node fading up on the map in brass, labelled QATAR HOLDING.
VISUAL: Two lines drawn from it, one to Porsche SE, one to Volkswagen AG.
VISUAL: Number cards in sequence: 10% OF PORSCHE SE · EUR 4.4 BN LOSS · 17% OF VW CAPITAL.
VISUAL: A credit agreement under the lamp, one page lifted off and another laid down.
MAP: state-07 — Qatar Holding node added: 10% of Porsche SE's ordinary shares; separate 17% line into Volkswagen AG
SOURCES: F012, F033, F009
HEADLINE: EUR 4.4bn loss before tax FY 2008/09, and the EUR 10.75bn credit line replaced, Nov 2009 — F009

## B20 [07:24] JULY 2012 | tags:
NARRATION: July 2012, Stuttgart. The company Porsche SE had bid for buys Porsche's carmaker. Volkswagen already owns a minority of it. Now it agrees to take the other 50.1 percent: about 4.46 billion euros in cash, plus one new Volkswagen ordinary share. The 49.9 percent it already holds is valued at 3.88 billion. It closes on the 1st of August, ending what the New York Times called a three-year negotiation.
VISUAL: A deal page under the lamp, the price line ringed in brass.
VISUAL: Oswald card: EUR 4.46 BN + ONE ORDINARY SHARE.
VISUAL: A single share certificate laid on top of a stack of banknote bundles.
VISUAL: The Porsche AG node sliding across the map and docking under Volkswagen AG.
VISUAL: Date card: 1 AUGUST 2012 — CLOSED.
MAP: state-08 — Porsche AG moves under Volkswagen AG: 49.9% line thickens to 100%; Porsche SE's line to Porsche AG is cut
SOURCES: F013, F045, F031
HEADLINE: VW bought the 50.1% of Porsche AG it did not own for about EUR 4.46bn in cash plus one new VW ordinary share, closing 1 Aug 2012 — F013

## B21 [07:48] WHAT IT COST BOTH SIDES | tags:
NARRATION: Volkswagen said the takeover would drain around 7 billion euros from its cash reserves, against 320 million euros of targeted cost savings. Porsche SE stayed a separate holding company, keeping 32.2 percent of Volkswagen's capital, and saying it would pay down 2 billion euros of debt. By the 30th of October it called itself virtually free of debt. The family name stayed on the carmaker. The carmaker moved to Volkswagen. The votes did not: by the New York Times's count, Porsche SE still held 50.7 percent of Volkswagen's common stock.
VISUAL: A cash reserve drawn as a tank, the level dropping a third and holding.
VISUAL: Number cards: EUR 7 BN DRAINED · EUR 320 M SAVINGS TARGET.
VISUAL: A debt ledger under the lamp, lines being struck through one at a time.
VISUAL: A 911 silhouette inside the factory outline, the outline now labelled VOLKSWAGEN.
VISUAL: Two gauges on the Porsche SE node: CAPITAL 32.2% · COMMON STOCK 50.7% (NEW YORK TIMES, 2012).
MAP: state-09 — Porsche SE redrawn as a separate holding: 32.2% of VW's capital, majority of the common stock kept; debt label struck through; no line to Porsche AG
SOURCES: F013, F045
HEADLINE: Porsche SE kept 32.2% of VW's capital and, per the NYT, 50.7% of the common stock after the 2012 sale — F013

## B22 [08:20] THE COURTROOM | tags:
NARRATION: Friday the 18th of March 2016, Stuttgart regional court. Prosecutors had suspected two former executives of a secret plan whereby investors were misled and the share price manipulated. The court acquitted the former chief executive, Wendelin Wiedeking, of alleged market manipulation, and rejected the same charges against the former finance chief, Holger Haerter. Judge Frank Maurer: the board had no secret plan. A conviction, he said, would not have been rationally justifiable.
VISUAL: A court building in one-point perspective, deep shadow pools, no people.
VISUAL: Two empty chairs behind a defence table, one lamp above them, nobody in frame.
VISUAL: A charge sheet under the lamp, the two charges ringed, then stamped ACQUITTED.
VISUAL: The judge's sentence set as a quotation card, Oswald on parchment, held five seconds.
VISUAL: Date card: 18 MARCH 2016 — STUTTGART REGIONAL COURT.
SOURCES: F029, F040, F044

## B23 [08:45] THE MARCH PROMISE | tags:
NARRATION: In March 2008, Porsche had said it was not seeking 75 percent. Seven months later its own release named 75 percent as the aim. Between those two statements sat the question the court answered with that one sentence.
VISUAL: The March cutting and the October release laid side by side under one lamp.
VISUAL: Two date stamps falling on the same desk: MARCH 2008 · OCTOBER 2008.
VISUAL: The quotation card from the courtroom returning, smaller, in the corner.
VISUAL: The two numbers from the plant stamped once more and held: 75 · 20.
SOURCES: F043, F032, F040

## B24 [08:59] THE SAME THRESHOLD, FROM THE OTHER SIDE | tags: reengage
NARRATION: Fourteen years after the Frankfurt screen, the same threshold comes back, with Porsche SE standing on the other side of it. In September 2022, Volkswagen took Porsche's carmaker to the stock market. And it sold a block of shares that never reached the market at all.
VISUAL: The oxblood threshold bar swinging around so the gauge sits on the far side.
VISUAL: Date card: SEPTEMBER 2022.
VISUAL: An exchange hall, bell housing in frame, nobody near it yet.
VISUAL: Two share blocks drawn side by side, one labelled PUBLIC, one left blank.
SOURCES: F019, F022

## B25 [09:15] THE FLOAT | tags:
NARRATION: On Wednesday the 28th of September, Volkswagen priced Porsche AG's preferred shares at 82.50 euros, the top of a 76.50 to 82.50 range. Investors, the Associated Press reported, snapped up the shares at the top end. Trading opened in Frankfurt the next morning. The preferred-share sale raised 9.4 billion euros for Volkswagen, money it said would go into software and electric vehicles.
VISUAL: A bookbuilding range drawn as a bar, the marker sliding to the very top.
VISUAL: Oswald card: EUR 82.50 — TOP OF THE RANGE.
VISUAL: An order queue of far-background silhouettes, all facing one window.
VISUAL: Number card: EUR 9.4 BN RAISED.
VISUAL: A software line and a battery silhouette drawn in brass on the factory wall.
MAP: state-10 — outside-investor nodes attach to Porsche AG on dividend lines only, no control lines
SOURCES: F022, F046

## B26 [09:37] A STRANGE WEEK TO SELL ANYTHING | tags:
NARRATION: The same report called it a venture into turbulent markets. War in Ukraine, inflation, rising interest rates, an energy crunch, and the Stoxx 600 had fallen into bear-market territory the week before. Among European offerings, by Refinitiv's figures, only Enel in 1999 and Deutsche Telekom in 1996 had been bigger.
VISUAL: A newspaper front page under the lamp, four headlines stacked, none of them about cars.
VISUAL: An index line sloping down behind the exchange hall windows.
VISUAL: Three bars in smoke grey and brass: ENEL 1999 · DEUTSCHE TELEKOM 1996 · PORSCHE 2022.
VISUAL: The bell housing again, the bell now rung, dust in the light.
SOURCES: F046

## B27 [09:55] TWO CLASSES OF SHARE | tags:
NARRATION: So Volkswagen floated its carmaker and kept control of it. How? Porsche AG has two classes of share: ordinary shares that vote, and preferred shares that do not. The float sold about 12.5 percent of the company to investors, in non-voting shares. The voting shares were not on sale to the public at all.
VISUAL: Two stacks of certificates again, one stamped VOTES, one stamped NO VOTE.
VISUAL: The public block from the earlier frame filling up with NO VOTE stamps.
VISUAL: The blank block beside it staying blank, one lamp on it.
VISUAL: Pie of Porsche AG's capital beside a pie of its votes, visibly different.
SOURCES: F022, F023

## B28 [10:14] THE BUYER OF THE VOTES | tags:
NARRATION: One buyer got voting shares. On the 18th of September, Porsche SE signed a share purchase agreement with Volkswagen. The subject: 25 percent plus one share of Porsche AG's ordinary shares. The price was the float price plus a 7.5 percent premium: 88.69 euros a share, and 10.1 billion euros in total. Porsche SE said it raised about 7.1 billion euros of bank debt for it. The sale closed on the 9th of January 2023.
VISUAL: The blank block filling in brass, stamped PORSCHE SE.
VISUAL: Two price cards side by side: 82.50 · 88.69.
VISUAL: Oswald card: EUR 10.1 BN — 25% PLUS ONE SHARE.
VISUAL: A syndicate of bank nameplates in a row, lit one at a time.
VISUAL: Date card: 9 JANUARY 2023 — CLOSED.
MAP: state-11 — Porsche SE gains a line into Porsche AG labelled 25% + 1 of the ordinary shares
SOURCES: F019, F020, F021
HEADLINE: EUR 10.1bn total at EUR 88.69 per ordinary share for 25% plus one share of Porsche AG; about EUR 7.1bn of debt raised — F020, F021

## B29 [10:40] ONE SHARE | tags: wow, move, analysis
NARRATION: Porsche SE's block is about 12.5 percent of Porsche AG's capital and 25 percent of its votes. One share more than a quarter. Which leaves Volkswagen holding three quarters of those votes, less one share. That arithmetic is ours. In 2008, Porsche SE finished nine tenths of a point short of its own 75 percent aim at Volkswagen. In 2022, it bought the share that keeps Volkswagen just short at Porsche.
VISUAL: The votes pie splitting at exactly a quarter, with one extra sliver drawn in oxblood.
VISUAL: Slow push-in to a single share certificate lying apart from the stack.
VISUAL: The 75% threshold bar drawn across Porsche AG, Volkswagen's block stopping a hairline below it.
VISUAL: The 2008 gauge and the 2022 bar shown in one frame, mirrored, no trend line between them.
VISUAL: ANALYSIS tag in the corner of the frame, Oswald 500, uppercase.
MAP: state-12 — THE MOVE: the 25% + 1 line drawn one step at a time against the three-quarters bar at Porsche AG
SOURCES: F023, F019, F017

## B30 [11:05] WHAT ONE SHARE STOPS | tags: analysis
NARRATION: Reuters, in March 2025, describes Porsche SE as holding a blocking minority in the untraded voting shares in Porsche AG. One share past a quarter stops resolutions that need three quarters of the votes, the same test the Stock Corporation Act sets for a domination agreement. That link is ours. What else it blocks, our sources do not say.
VISUAL: A news column with the phrase BLOCKING MINORITY underscored in brass.
VISUAL: The same law book from earlier, the three-quarters clause ringed again.
VISUAL: ANALYSIS tag in the corner, and one empty parchment card beside it.
SOURCES: F025, F023, F017

## B31 [11:26] THE MONEY GOING BACK | tags:
NARRATION: The two blocks of shares together brought 19.5 billion euros. 49 percent of that was to be paid out to Volkswagen's shareholders as a special dividend. Porsche SE is one of Volkswagen's shareholders. A tranche of 3.0 billion euros of its purchase price was paid by offsetting its own share of that dividend.
VISUAL: A money line drawn from Volkswagen out to all shareholder nodes.
VISUAL: The Porsche SE branch of that line highlighted in brass while the others dim.
VISUAL: Number cards: EUR 19.5 BN RAISED · 49% PAID OUT.
VISUAL: Two invoices on the desk, one laid over the other, the overlap stamped OFFSET.
MAP: state-13 — special-dividend money line from Volkswagen AG to all shareholders, the Porsche SE branch highlighted
SOURCES: F022, F021

## B32 [11:45] THE MAP TODAY | tags: lesson, analysis, close:L1, ending
NARRATION: The map, on the 31st of December 2025. Porsche SE: 53.3 percent of Volkswagen's votes, on 31.9 percent of its capital. Lower Saxony: 20.0 percent — the same 20 Porsche pointed at in March 2008, and still enough to block. Qatar Holding: 17.0. Owning isn't controlling.
VISUAL: The full map redrawn in its 2025 state, one node at a time, locked frame.
VISUAL: Two gauges side by side on the Porsche SE node: VOTES 53.3% · CAPITAL 31.9%.
VISUAL: The Lower Saxony node's 20.0% label, with the March 2008 cutting fading up behind it.
VISUAL: Locked hold on the finished map, four seconds, no camera move, then cut to black.
MAP: state-14 — THE BOARD TODAY: Porsche SE 53.3% votes / 31.9% capital; Lower Saxony 20.0%; Qatar Holding 17.0%; free float 9.7%
SOURCES: F014, F015, F016
HEADLINE: 31.9% of VW's subscribed capital and 53.3% of its voting rights, as of 31 Dec 2025 — F014
