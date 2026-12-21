# Script review — v2 — FAIL   Round 2 of 3
Score: 76/100 · Hook: 8/10 · Automatic fails: #2 unsourced claim, legal-sensitive (B02 "The buyer that had driven the price there"). Not counted: #8 reads-as-AI (improved, still borderline, see Voice); B21 number without fact ID (a missing SOURCES tag, the row exists: see fix).
script_check (170 wpm, run 2026-11-22, log `ops/logs/script-critic-check-v2.txt`): `PASS (0 fail, 0 warn)` · 2,153 words · ≈ 12:39 · 43 blocks · promise at 0:46 · turns at 2:37 / 5:39 / 8:34 · 27 fact IDs, all present. (The checker crashes on a Windows console when printing "≈"; run it with `PYTHONIOENCODING=utf-8`. The result is unaffected.) As in round 1, its PASS does not read claim wording against the row.

v2 is a clear improvement. Every round-1 top-3 priority was addressed, both owner legal calls are carried out correctly, and the squeeze now starts in the first 25 seconds. It fails on one sentence in B02 that hands the price spike to Porsche, which is the one claim this episode most needs to avoid. That and the 75-vs-80 tension are one-round fixes. Nothing here needs a rebuild.

## Round-1 priorities — were they fixed?
| v1 priority | Status in v2 |
|---|---|
| 1. Claims beyond their row (B02 "to the close", "not a government…", B10 "could not", B24 "no longer controlled") | **Fixed.** All four gone; B10 now quotes the "represented" test and labels its conclusion; B24 uses F012/F033. **New beyond-row claim introduced in B02** (see priority 1 below). |
| 2. Legal wording (B07, B16, B20, B21) | **Fixed.** B07 concealment framing and blank-register visual gone, disclosure on 26 Oct stated (owner call 2). B16 intent claim gone. B20 unnamed; both men named once, in the acquittal sentence (F029). B21 narrowed to the criminal acquittal, no "final", no civil suits (owner call 1). |
| 3. Squeeze unsourced and late | **Fixed.** F028 carries it; mechanism stated at about 0:25 (B02), payoff 5:03–5:21. |

## Top 3 priorities (fix these first)
1. **B02 "The buyer that had driven the price there was a holding company…" (automatic fail #2, legal-sensitive).** It says Porsche drove VW to the 1,005-euro peak. No row says that. Reuters (F028) says short sellers "scrambled to find shares after a buying spree by Porsche"; CNBC says scarcity after Porsche bought the free float "triggered a short squeeze". Porsche SE's 29 Oct release says it "has not been active in the market during this share price movements". And the sentence two lines earlier in the same block says what pushed the price was the short sellers buying back. Saying Porsche drove the price gets close to the manipulation allegation the Stuttgart court rejected (B21). Good looks like: Porsche's buying is the cause of the scarcity, and the short sellers' buying is what drove the price, in Reuters' order ("after a buying spree by Porsche"). If the script says Porsche's role in the spike at all, it should carry Porsche SE's own statement as a company claim (F028 note). B01's last sentence already gets the order right; B02 only needs to match it.
2. **75 vs more than four fifths is still muddled, and it is the episode's central question (B03, B09, B10, B13, B14, B39).** B09 says, without a label, that the 0.9-point gap "sat between a shareholder with the rights to most of Volkswagen and one that could tell Volkswagen what to do". Then B13 says that at Volkswagen the bar was more than four fifths, and B14 says we can't show what the section required in 2008. A careful viewer ends up with two answers to the B03 question. The sources support both halves: Reuters 2016 says outright control "would have required a stake of 75 percent", Porsche's own release said 75 would pave the way (F032), and F030 says the VW Law asks more than 80% for anything AktG puts at 75%. Good looks like: B09 attributes the 75 (Porsche's stated aim / Reuters' framing) instead of asserting it, and B13 lands as the turn it really is: even 75 might not have been enough at Volkswagen, with B14's dating caution kept. That is a stronger reveal than the one in v2, and it adds no words.
3. **The 2022 reveal is spoiled and the voice tics are back up (B33, B35; Voice).** B33 says "The two sales together brought in 19.5 billion euros" and "part of what Volkswagen collected went back to the buyer" 40 seconds before B35/B36 reveal the second sale and the buyer. The viewer hears about a sale they haven't been told of, and the wow loses its surprise. B35 then says "none of it was for sale", but B36 says "Volkswagen was the seller". Good looks like: the 19.5bn / 49% dividend loop moves after B36 (B37 already uses the special dividend, which is a natural home), and B35 says what was different about the second half (private, the voting shares) without denying it was a sale. On voice: see the Voice section. The change log says the not-X-but-Y count is down to three; I count seven.

## Scores
| Criterion | Score | Why (one line) |
|---|---|---|
| Hook /15 | 12 | Spike + "most valuable" by 0:08, Porsche and the borrow-and-buy-back by 0:25; line 1 still opens on a bare price |
| Clarity /10 | 7 | Share classes and no-vote options now clear; 75 vs >80 (B09/B13), "two sales" before the reveal (B33), "at that time" (B21), B24 sentence order |
| Momentum /15 | 11 | Squeeze moved up; B10–B16 is still 2:10 of law and arithmetic in a row; B33 drains the B35/B36 reveal |
| Re-engagements /10 | 8 | Real turns at 2:37, 5:03/5:39, 7:47, 8:34, 10:13; B31 is tagged reengage but is an explanation |
| Educational clarity /10 | 8 | Thresholds, share classes and the blocking minority are redrawable; the 75/80 tension weakens the core lesson |
| Ending /10 | 7 | B42 says "the question from the start" but answers the 2025 version (53.3%), not B03's 2008 question; two maxims stacked; question in B43 is specific; ends 16 s after the payoff |
| Voice /10 | 7 | Short, dry, no banned phrases, no advice; seven not-X contrasts and a run of staged signpost openers |
| Visual potential /10 | 8 | Currency bar and silhouettes fixed, map moves at every control shift, one wow (B36); B27 "smug" figure, see fixes |
| Packaging delivery /10 | 8 | The video the title sells; Porsche + spike + mechanism inside 0:30; "how" pays off 5:03–5:21 |
| **Total** | **76** | Threshold 80 and hook ≥ 8: hook met, total not met; automatic fail stands regardless |

Hook /10 = 8: specific, true, matches the thumbnail, and now names Porsche and the cause inside B01–B02. It loses points on line 1 being a price with no stakes until line 2, and on B01's last sentence ("The buying that took it there followed a buying spree by Porsche"), which says "buying" twice and is the weakest sentence in the cold open.

## Line-level fixes
Direction only; the Writer owns the words.
- **B01:** "The buying that took it there followed a buying spree by Porsche." The order is right (keep it), but it repeats "buying". Name the short sellers here or in B02, once.
- **B02:** priority 1. Also "What pushed the price up was the other side of a trade" is vague for 0:25. The next sentence explains it, so this one can go.
- **B05:** "every percentage in this story has to say which class it counts": B24 (17% of share capital) and B40 (31.9% of subscribed capital) count both classes. Small fix: "which shares it counts".
- **B09:** priority 2. Also "75 is not a number anybody at Porsche chose" is still a not-X contrast and slightly off: Porsche chose 75 as its aim (F032). The point is that the law sets it.
- **B10:** "On our reading, that gap is the distance between the statement and a vote Porsche could win." Correctly labelled. Once B09 is fixed, check it still agrees with B13.
- **B11:** 26 words under an "analysis" tag, but both lines are attributed statements, not analysis. Retag, or fold the HSBC line into B08 and save a block.
- **B13/B14:** see priority 2. Keep B14's dating caution. The "you" in "not something we can show you" is fine (it isn't advice).
- **B19:** "The campaign did not survive the year." The next sentence says it was abandoned in 2009, so it did survive 2008. Match Reuters' "in 2009".
- **B20:** "The size of the limit shows the scale of the problem." This is judgment with no row behind it. Cut it; the visual does the work.
- **B21-a:** "Porsche had said there was no intention at that time to raise its stake to 75 percent": "at that time" is 3 Mar 2008 in the source (Reuters 2016: "Porsche decided on March 3, 2008… There was no intention at that time…"). Right after B08's "aim was 75 percent in 2009", a viewer will hear it as October 2008 and think the script contradicts itself. Say March 2008.
- **B21-b:** the 75 in that sentence is from F017, but B21's SOURCES lists only F029, F010. Add F017. (The owner's number rule makes an uncited figure an automatic fail. I haven't counted this one because the row exists and it's a missing tag. Fix it so round 3 doesn't have to rule on it.)
- **B24:** "The families kept the other 90 percent…" comes after the Qatar-in-VW sentence, so "the holding company's ordinary shares" reads as an afterthought. Put it next to the 10% sentence.
- **B27:** "gave up the car business to keep them" states a purpose. Label it as our reading or say it as a sequence ("sold the car business, kept the shares"). Visual: "A round head in round glasses, smug" puts a judgement on a figure the viewer will read as a 2008/2012 executive. Per `legal-and-fairness`, no character judgement of living people, visual included. Use a neutral expression or no face.
- **B31:** "Here is the trick of it." is a staged opener and calls a lawful structure a "trick". Cut it; the block starts fine on the next sentence. The block is tagged reengage but is an explanation, so don't count it as a turn.
- **B33:** priority 3 (move after B36). "back to the buyer": in 2022 the viewer doesn't know Porsche SE is a buyer yet.
- **B35:** "none of it was for sale" contradicts B36's "Volkswagen was the seller". Use "none of it went to the public" or similar. "eleven days earlier": the 29th is F022, so add F022 to SOURCES.
- **B38:** good, correctly labelled arithmetic. Keep.
- **B39:** "the same three quarters Porsche missed in 2008": fine as labelled analysis (F025 allows it). Recheck it after the B09/B13 fix so the mirror still holds: the 2008 bar was 75 as Porsche framed it, and higher at VW under F030.
- **B41:** "The free float, everything anyone can actually buy, is 9.7 percent of the ordinary shares": preferred shares are bought every day. Say "of the voting shares, all anyone can buy".
- **B42-a:** "So, the question from the start." The B03 question was about 74.1% in 2008. This block answers it for 53.3% today. Either say it is the same question asked again today, or answer the 2008 version in one clause before going to 53.3.
- **B42-b:** "Owning isn't controlling." and "Control sits in the distance… and statutes set that distance." are two maxims back to back, on top of B15 and B23. That makes four maxims; the ceiling I set in round 1 was three. Keep one here.
- **B43:** good. Specific, one question, ends fast.

### Voice / humanizer pass
I ran `humanizer` on the narration lines. No banned phrases, no second-person advice, no announced lessons, no stock AI words, sentences short. The staged one-liners from v1 are gone. Two patterns remain:
- **Not-X-but-Y contrasts, 7 (change log says 3):** B06 "not shares at all", B09 "74.1 is not 75" and "75 is not a number anybody at Porsche chose", B10 "the capital in the room on the day, not the register", B14 "not a golden share", B20 "a limit, not money already borrowed", B42 "Owning isn't controlling". B14 and B20 are needed for accuracy. B09 has two in one block.
- **Staged signpost openers, about 8:** B12 "The board, as it stood that week.", B14 "One caution on dates.", B16 "Count what was actually available to buy.", B22 "Two clauses matter.", B31 "Here is the trick of it.", B34 "That leaves the other class.", B38 "Now count what Volkswagen kept.", B42 "So, the question from the start." The two "board" lines are a bible segment, so keep those. The rest are the narrator announcing the next move instead of making it.
Together this is down from round 1, and I haven't scored it as automatic fail #8. It is still the most noticeable thing in the read. Cut half of each list in v3. If v3 adds new ones, #8 applies.

### Tone rule (owner, bible) and owner-style
`bible/owner-style.md` has no confirmed Rules yet, and `analytics/lessons-log.md` has no rows for this bot, so neither changed the grading. No second-person advice. No announced lesson, no takeaway list. B15's recap list is gone (good). Maxims: four (B15, B23, B42 ×2); see B42-b.

## Fact checks
16 claims checked against `03-factsheet.md`. Five of them (marked ✓src) were also checked against the saved source files in `03-sources/`.
| Block | Claim | Cited | Verdict |
|---|---|---|---|
| B01 | short sellers' buying "followed a buying spree by Porsche" | F028 | OK ✓src (Reuters 28 Oct 2008: "scrambled to find shares after a buying spree by Porsche") |
| B02 | "The buyer that had driven the price there" | F028 | **BEYOND ROW**: Reuters and CNBC give Porsche's buying as the cause of scarcity, not of the peak; Porsche SE 29 Oct: "has not been active in the market during this share price movements" ✓src |
| B02 | "a much larger company", NYT's words | F031 | OK, attributed |
| B03/B08 | 74.1% total stated in Porsche's own release; aim 75 in 2009 | F032 | OK |
| B07 | cash difference, shares bought at market price; no votes until converted (ours) | F032 | OK, labelled |
| B09 | 75% = "one that could tell Volkswagen what to do" | F032, F017 | **UNLABELLED, in tension with F030** (Reuters 2016 does say outright control "would have required a stake of 75 percent" ✓src; F030 says >80% at VW). Priority 2 |
| B10 | domination agreement needs ¾ of capital represented | F017 | OK (AktG s.293(1)) |
| B13 | VW Law: >4/5 where AktG asks ¾; 20% blocks vs 25% | F030, F016 | OK |
| B16 | 62.7% (ours); <6% floating; 12.9% on loan "by one count" | F028, F015 | OK; relay correctly flagged |
| B17 | Monday close +146.6%; Tuesday up to 93% more, 1,005 | F028, F001 | OK ✓src (CNBC: "gained 146.6 percent Monday at the close") |
| B18 | 296bn EUR ≈ $370bn; Exxon $343bn Monday close; "briefly" | F002, F003, F035 | OK, no closing-price claim |
| B19 | abandoned in 2009 as creditors closed in; ~10bn debt; 4.4bn loss FY 2008/09 | F007, F009 | OK ✓src (Reuters 2016: "forced to abandon the takeover campaign in 2009…"); "did not survive the year" contradicts it, see fix |
| B21 | suspicion, acquittal of Wiedeking, same charges rejected vs Haerter, judge's words, Porsche's denial | F029, F010 (+F017 missing) | OK on content ✓src; "at that time" = 3 Mar 2008, see fix; no "final", no civil suits: owner call 1 met |
| B24 | Qatar 10% of Porsche SE ordinary shares; Dec 2009 17% of VW share capital after options | F012, F033 | OK ✓src (Reuters 20 Dec 2009) |
| B36 | 18 Sep 2022; 25% + 1 ordinary share; VW seller; +7.5%; 10.1bn "Porsche SE said" | F019, F020 | OK |
| B38 | VW kept 75% of votes less one share (ours) | F019, F023 | OK, labelled |
| B40/B41 | 31.9% / 53.3% at end 2025; 20.0 / 17.0 / 9.7 | F014, F015 | OK; 53.3 and 74.1 not mixed in narration; B42 inset dated |

### Hand checks the script_check cannot do
- **Allegation→outcome:** one allegation (B21, prosecutors' suspicion), outcome in the same block, both men named only in the acquittal sentence. PASS. B02's "driven the price" is the only line elsewhere that leans toward the allegation (priority 1).
- **Quotes:** zero `QUOTE:` lines. The judge's words in B21 are reported speech, attributed, and match F029. PASS.
- **Owner constraints from round 1:** "at its intraday peak, by market value" verbatim in B01 and B18 ✓; no VW closing price ✓; F006/F027 absent, F034 cited nowhere ✓; 53.3 and 74.1 never in one narration block ✓; 2008 buyer is Porsche SE ✓; Diess only in B29, F026 wording ✓; €10.1bn / €7.1bn attributed to Porsche SE ✓.

## Runtime
12:39 at 170 wpm, inside the band, with 21 s to 13:00. Stated visual holds (B12 4 s, B23 2 s, B38 2 s, B39 3 s, B40 4 s, B41, B35's silent beat) add about 17–20 s if they sit on top of narration, which puts the cut near 12:58. None of the fixes above add net words: B02 loses a sentence, B20 loses one, B31 loses one, B33 moves rather than grows. Don't buy back the cuts.

## What's working (keep it)
- Both owner legal calls carried out exactly. B21 is now a model allegation-with-outcome block: suspicion, court, date, both names in the acquittal sentence, judge's words, the company's denial.
- The squeeze is sourced and early. B16–B18 is now the clearest stretch in the script: our arithmetic labelled, Reuters' figure, the relay flagged, then the two-day climb.
- B07 explains cash settlement from Porsche's own release and labels the no-votes reading. B10 now quotes the "represented" test. Both are accurate and drawable.
- Labelling discipline (B07, B10, B16, B38, B39) and attribution (B08, B11, B22, B36, B37) are consistent throughout.
- The 2008/2022 mirror (B36–B39) is still the best idea in the script and the right wow.
- The change log is thorough and easy to audit. One inaccuracy: the voice count (see Voice).
