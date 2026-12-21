
## Step 6-7 — hand verification, script v3 (22 Nov 2026)

**Checker, final run** (`--wpm 170`, `PYTHONIOENCODING=utf-8`): PASS, 0 fail, 0 warn. 2,160 words, 12:42,
43 blocks, 27 fact IDs cited and all present. Promise at 0:50. Turns at 2:38 (B09), 5:46 (B19), 8:32 (B28).
At 12:42 the runtime stays below the 13:00 point where the checker also asks for a turn near 12:00.
**Flag for round 3:** B28 sits 2 seconds inside the lower edge of the 9:00 window (8:30-9:30), so any cut
before it needs the 9:00 turn re-checked. This is noted in the run log at the top of the script as well.

**Still true of this fact sheet** (carried from v1/v2): its column order is `ID | Claim | Label | Source(s) |
Tier | Retrieval | As-of | Notes`, while `script_check` reads the label from column 2 and the links from
column 7, so its allegation-to-outcome and quote-row checks never fire. Both are hand-verified below.
There are no quote rows, so v3 uses no `QUOTE:` line anywhere; the judge's words in B21 are attributed
indirect speech inside NARRATION.

**The automatic fail (Critic #2, B02)**

1. The sentence "The buyer that had driven the price there..." is gone (grep: 0). B02 now follows Reuters'
   order: the short sellers borrowed the shares they sold, closing the bet meant buying them back, that
   buying took the price up, and the scarcity they bought into is CNBC's attributed claim ("CNBC reported
   that Porsche had bought up nearly all of Volkswagen's remaining free float, and that this triggered the
   squeeze", F028). Porsche then enters as the holding company, with no causal claim about the peak.
   B01's last sentence matches ("The peak came as short sellers scrambled for shares, after a buying spree
   by Porsche" — Reuters' wording, F028) and no longer repeats "buying".
2. Porsche SE's own statement is carried as a company claim in B17: it said at the time that it had not
   been active in the market during those price movements (F028 note, 29 Oct 2008 release).

**Priorities 2 and 3**

3. 75 vs more than four fifths: B09 attributes the 75 to Porsche's stated aim (F032) and to the law's
   number (F017) instead of asserting what it would have bought; the "could tell Volkswagen what to do"
   claim is gone (grep: 0). B10 ends on what the options could not do, labelled ours. B13 lands the turn —
   at Volkswagen the bar for a domination agreement sat above the Act's three quarters (F030, F016) — and
   B14 keeps the 2009-amendment dating caution. B39's mirror is re-pointed at the Act's three quarters,
   the test Porsche aimed at in 2008. Reuters' 2016 "outright control... would have required a stake of 75
   percent" is **not** used: it is in `03-sources/2016-03-18_reuters-wiedeking-acquitted.txt` but not in a
   fact-sheet row, and the brief said attribute the 75 to Porsche's stated aim.
4. The 2022 reveal: the 19.5bn / 49 percent dividend loop moved to B37, after B36. The contradiction is
   gone — B35 says "none of those shares went to the public" (grep "for sale": 0), which agrees with B36's
   "Volkswagen was the seller". Block IDs B01-B43 are unchanged; only the content of B33, B34 and B37 moved.

**Owner constraints, one by one** (script body only; the change log names F006/F027/F034 solely to record
that they are excluded)

5. B21: criminal acquittal of 18 Mar 2016 only. "final" = 0, "in any of this" = 0, F034 and F027 cited
   nowhere (0 in the body text, not only in SOURCES). The allegation (prosecutors' suspicion) and the
   outcome (acquittal, same charges rejected) are in the same block — the only block in the script with
   allegation wording (scripted scan over all 43 blocks).
6. B21 "at that time" is gone; the sentence now says "in March 2008" (F017: Porsche decided on 3 Mar 2008,
   with no intention then to reach 75 percent), and `SOURCES: F029, F010, F017` carries the 75.
7. B07: disclosure on 26 Oct 2008, no concealment framing, no blank-register visual.
8. F006 absent, no ratio or "fraction" wording; size is the NYT's "a much larger company" (F031, B02).
9. Diess appears exactly once in narration (B29, F026), no reason given, no claim about who pushed.
10. "At its intraday peak, by market value" verbatim in B01 and B18 only. No VW closing price: "945" and
    "901" = 0 in the body.
11. No narration block contains both 53.3 and 74.1 (scripted check per block). B42 answers the 2008
    question in a clause with no figure in it before going to 53.3.
12. A fact ID on every number: scripted scan over all 43 blocks — every block whose narration contains a
    figure has a SOURCES line with at least one fact ID; 0 gaps. F014 was added to B37 for "Porsche SE is
    a Volkswagen shareholder".
13. "smug" = 0 (B27's visual is now an empty chair, no face). "golden share" appears once, in B14, to rule
    it out. No motive stated as fact; every causal reading is labelled ours (B07, B10, B15, B16, B27, B31,
    B34, B38, B39).
14. v1 and v2 untouched on disk: `04-script-v1.md` 19 Nov 16:06, `04-script-v2.md` 22 Nov 15:57.

**Claim-vs-row pass — only the claims v3 changed or added** (the rest are unchanged from v2, were checked
there, and the Critic's own fact table marked them OK):
F028 — B01 "scrambled for shares, after a buying spree by Porsche" (Reuters' wording); B02 CNBC's free
float and squeeze; B17 Porsche SE's "not been active in the market" as a company claim. F032 — B09 the 75
as Porsche's stated aim, "paving the way to a domination agreement"; B08 the published reason. F017 — B09
the three-quarters majority in the Act; B21 the March 2008 statement and the 75. F030/F016 — B13 the VW
Law's more than four fifths, and so a bar above the Act's three quarters, with B14's dating caution.
F023/F025 — B33 the untraded voting class; B34 the Act's three quarters at the carmaker (reading labelled
ours). F019/F022 — B35 the private half signed eleven days before the 29 Sep listing. F021/F022/F014 —
B37 the 19.5bn, the 49 percent special dividend, the ~7.1bn of debt, the offset second tranche, the
9 Jan 2023 closing, and Porsche SE as a VW shareholder. F015 — B41 the 9.7 percent free float of the
voting shares. Nothing in v3 cites F005, F006, F008, F018, F024, F027 or F034.

**Graded against the script-review-rubric automatic fails**

1. Legal break — no. One allegation, with its outcome in the same block; both men named only in the
   sentences that clear them; no civil suits; no concealment framing; no motive stated as fact; no
   judgement of a living person's character, in narration or in a visual; the company's own statements
   carried where its conduct is described (B17, B21).
2. Unsourced claim beyond its row — no. Every figure traces to a row; every inference is labelled ours;
   the one claim that triggered the round-2 automatic fail is gone.
3. Promise not delivered by 0:60 — no. The thumbnail promise lands inside the first 20 seconds; the
   promise block is at 0:50.
4. No original angle — no. The threshold angle is sharper in v3: B09 attributes the 75, B13 turns on the
   higher bar at Volkswagen, B34 sets the Act's three quarters at the carmaker, B36-B39 mirror it.
5. Reads as AI-written — no. See step 4: contrasts and staged openers both cut well past half, no em
   dashes, no stock words, no second person, 3 maxims.

**Open for the Critic / owner (not blockers)**

- B28's 2-second margin on the 9:00 re-engagement window (above).
- B34's "The Volkswagen Law covers Volkswagen; at the carmaker, the Act's three quarters is the bar we can
  point to" is an absence claim about Porsche AG, so it is written and tagged as our reading rather than
  as a statement about what no statute does.
- The 12.9-percent-on-loan figure in B16 is still a relay (CNBC citing Data Explorers via the FT), carried
  with "by one count reported at the time". No better source is saved in the pile.
