import os
os.chdir(r"C:\Users\robdl\Documents\AI Faceless Youtube\episodes\01-porsche-vw")
p = '03-factsheet.md'
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    assert old in s, old[:60]
    s = s.replace(old, new, 1)


rep("**Status:** COMPLETE — updated 2026-11-19 (owner scope change: 2008 squeeze → 2009-2012 reversal → 60-90 s closer on who controls VW today; NO 2022 act). F001–F008 unchanged; F009–F018 added.",
    "**Status:** COMPLETE — updated 2026-11-19 (Scope v2, owner: THREE acts = 2008 squeeze → 2009-2012 reversal → 2022 Porsche AG IPO and Porsche SE's 25%+1 blocking stake, then a 60-90 s closer on who controls VW today). F001–F008 unchanged; F009–F018 added (scope change 1); F019–F027 added (scope v2).")

headline = """
## Headline numbers (the five figures the owner named; quotes verbatim from saved sources)

| # | Number | Fact ID | Source file in 03-sources/ | Quoted sentence | Status |
|---|---|---|---|---|---|
| 1 | **74.1%** (42.6% held + 31.5% options) of VW ordinary shares, needed 75%, 26 Oct 2008 | F007 (F017) | `2008-10-28_nyt-dealbook-vw-peak.txt`; `2008-10-28_reuters-vw-priciest-firm.txt` | NYT DealBook 28 Oct 2008: Porsche holds 42.6% of VW's ordinary shares plus options on a further 31.5%, 74.1% in total, and aims to raise the stake to 75% in 2009. | VERIFIED (2 sources) |
| 2 | **EUR 10.1 billion** (EUR 88.69 per ordinary share) for 25% plus one ordinary share of Porsche AG | F020 | `2022-2023_porsche-se-releases-porsche-ag-stake.txt` | Porsche SE press release 29 Sep 2022: "The total price for 25 percent plus one share of ordinary shares in Porsche AG accordingly amounts to 10.1 billion euro." | VERIFIED, single publisher (Porsche SE) |
| 3 | **About EUR 7.1 billion** of debt raised via a syndicate of banks | F021 | `2022-2023_porsche-se-releases-porsche-ag-stake.txt` | Porsche SE press release 9 Jan 2023: the purchase "required Porsche SE to raise debt capital of around 7.1 billion euro. This involved a multi-year financing agreement with an international syndicate of banks." | VERIFIED, single publisher. Plan on 18 Sep 2022 was up to EUR 7.9bn. Never say "borrowed 10.1bn". |
| 4 | **31.9%** of VW capital and **53.3%** of VW voting rights (Porsche SE) | F014 | `scope-change-2026-11-19_sources-digest.txt` (VW AR 2024/2025, Porsche SE AR 2025); `2025-03-16_reuters-porsche-se-denial.txt` | Porsche SE Annual Report 2025: "Stake of ordinary shares: 53.3 % / Stake of subscribed capital: 31.9 %" (31 Dec 2025). Reuters 16 Mar 2025: 31.9% of equity, 53.3% of voting rights. | VERIFIED (3 sources). Always name which is capital and which is votes. |
| 5 | **EUR 82.50** IPO price per Porsche AG preferred share; **EUR 9.4 billion** raised by VW | F022 | `2022-09-29_ap-cbs-porsche-ipo.txt`; `2022-2023_porsche-se-releases-porsche-ag-stake.txt` | AP/CBS 29 Sep 2022: "initial offering price of 82.50 euros established Wednesday"; "Volkswagen raised 9.4 billion euros." | VERIFIED (2 sources). No first-day price quoted (outlets differ). |

Cross-check (ANALYSIS, our arithmetic): 82.50 x 1.075 = 88.69; 9.4bn (IPO) + 10.1bn (Porsche SE block) = 19.5bn total proceeds (AP: 19.5bn); 49% of that goes to VW shareholders as a special dividend.

---
"""
i = s.index("---\n", s.index("**Basis:**")) + 4
s = s[:i] + headline + s[i:]

rep("| `scope-change-2026-11-19_sources-digest.txt` |",
    "| `2022-09-29_ap-cbs-porsche-ipo.txt` | AP/CBS, Porsche AG IPO priced EUR 82.50, 29 Sep 2022 | YES |\n| `2022-2023_porsche-se-releases-porsche-ag-stake.txt` | Porsche SE press releases 18 Sep 2022, 29 Sep 2022, 9 Jan 2023 (25%+1 purchase, price, debt) | YES (company releases) |\n| `2022-07-22_cnbc-diess-depart-blume-lead.txt` | CNBC 22 Jul 2022, Diess to leave, Blume to lead | YES |\n| `scope-change-2026-11-19_sources-digest.txt` |")

rep("## Safe-story filter (legal-and-fairness) — **PASS** (re-stated 2026-11-19 for the new scope: 2008 squeeze → 2009-2012 reversal → closer on today's control)",
    "## Safe-story filter (legal-and-fairness) — **PASS** (re-stated 2026-11-19, Scope v2: 2008 squeeze → 2009-2012 reversal → 2022 Porsche AG IPO act → closer on today's control)")
rep("**Verdict: PASS** — scope is narrower than before (no 2020 / 2022 act), which removes the old \"Diess ouster\" check. Re-check for the new scope:",
    "**Verdict: PASS** — the 2022 act is corporate finance only (IPO, share purchase, financing), from company releases and AP. The old \"Diess ouster\" check stays removed: the only 2022 personnel fact is the one-line July 2022 announcement (F026), no reason, no \"ousted\". Re-check for the v2 scope:")
rep("7. **Legal-stance rule (owner, 2026-11-17):**",
    "7. **2022 act (F019–F027):** deal terms are company-announced and AP-reported; no allegation about any person. Diess/Blume: one neutral sentence only (F026). **Open flag (F027):** a Bloomberg headline (30 Sep 2022) says Porsche won dismissal of a USD 5.3bn hedge-fund case linked to 2008; snippet only, appeal status unknown. Not used in script; QA to confirm before anything is said about hedge-fund claims. Keep \"prosecutors alleged\" for any 2008 manipulation reference.\n8. **Legal-stance rule (owner, 2026-11-17):**")
rep("item 3 \"Diess ouster (2020)\" is superseded: Diess left in 2022 per F018 and is out of scope.)*",
    "item 3 \"Diess ouster (2020)\" is superseded: Diess left in 2022 per F018/F026; only the neutral one-line announcement is used.)*")

rep("**Our original angle (re-stated for the new scope, 2026-11-19):**",
    "**Our original angle (re-stated for Scope v2, 2026-11-19):**")
a = s.index("> **The control map, not the squeeze.**")
b = s.index("\n", a)
s = s[:a] + "> **The control map, not the squeeze.** Porsche SE bought the rights to 74.1% of VW in 2008 but missed the 75% that would have let it dictate to VW (F007, F017), was crushed by its own ~10bn euro debt (F009), and by 1 Aug 2012 had sold its carmaker to the company it tried to take (F013). In 2022 the loop closed from the other side: VW floated Porsche AG's non-voting shares (EUR 82.50, EUR 9.4bn, F022) and sold Porsche SE 25% plus one voting share for EUR 10.1bn (F020), financed with about EUR 7.1bn of bank debt (F021): a blocking minority at the same 75% threshold that mattered in 2008 (F025, labelled analysis). Today Porsche SE holds 31.9% of VW's capital but 53.3% of its votes, with Lower Saxony's 20% as a legal veto (F014–F016). The episode shows how thresholds (75%, 80%/20%) and share classes (voting vs non-voting) decide who controls a company, then gives a defense lesson for smaller businesses." + s[b:]
rep("The old \"three-crisis dynasty\" angle (2008 / 2020 / 2023-25) is **withdrawn**: the 2020 events were wrong and the 2022 act is out of scope.",
    "The old \"three-crisis dynasty\" angle (2008 / 2020 / 2023-25) stays **withdrawn** (the 2020 events were wrong); the three acts are now 2008 / 2009-2012 / 2022, plus a today-closer. The audit remains title-level; titles #5 and #9 already cover \"who owns whom\", and none of the ten titles presents the 2022 Porsche AG IPO and 25%+1 stake as the mirror of 2008 (title-level claim; flag for Trend Analyst if a transcript audit is wanted).")

rep("| Herbert Diess / Oliver Blume | VW CEOs | **Out of scope.**",
    "| Porsche AG (IPO 2022) | Sports-car maker, listed Sep 2022 | Ordinary (voting) + preferred (non-voting) shares; IPO sold 12.5% of capital as non-voting shares at EUR 82.50 (F022, F023); VW keeps the majority | 29 Sep 2022 |\n| Porsche SE → Porsche AG | Blocking-minority holder | 25% plus one ordinary share (~12.5% of capital, 25% of votes) bought from VW for EUR 10.1bn, EUR 88.69 per share, 7.5% premium; ~EUR 7.1bn bank debt (F019–F021, F025); closing 9 Jan 2023 | 18 Sep 2022 – 9 Jan 2023 |\n| Qatar / Norway / Abu Dhabi funds, T. Rowe Price | IPO buyers | Took stakes in the non-voting shares; no percentages (F024) | 29 Sep 2022 |\n| Herbert Diess / Oliver Blume | VW CEOs | **One neutral line only (F026):** announced 22 Jul 2022, Diess leaves end Aug, Blume (also Porsche CEO) takes over 1 Sep 2022. No reason, no \"ousted\".")
rep("Not shown in the map unless the closer needs a one-line mention | 2022 |", "Timeline note in act 3, not a map node | 2022 |")

rep("| Thresholds |",
    "| Porsche AG IPO price (preferred) / raised by VW | EUR 82.50 / EUR 9.4bn | 29 Sep 2022 | AP/CBS; Porsche SE (F022) |\n| Porsche SE price for 25%+1 ordinary / per share | EUR 10.1bn / EUR 88.69 (82.50 x 1.075) | 29 Sep 2022 | Porsche SE releases (F020) |\n| Porsche SE debt raised for the deal | ~EUR 7.1bn (plan: up to 7.9bn) | 9 Jan 2023 (plan 18 Sep 2022) | Porsche SE releases (F021) |\n| Total IPO + block proceeds / special dividend share | EUR 19.5bn / 49% | 29 Sep 2022 | AP/CBS (F022) |\n| Stake bought: % of Porsche AG capital / of ordinary shares | ~12.5% / 25% plus one share | 18 Sep 2022 | Porsche SE (F019, F023) |\n| Thresholds |")

s = s.rstrip("\n") + "\n- **Scope v2 flags (2026-11-19):** Act 3 (2022) wording only from F019–F026. Say \"25 percent plus one ordinary share\" (Porsche SE wording), not AP's loose \"12.5% plus one share\". IPO shares are **non-voting preferred**; Porsche SE bought **voting ordinary** shares. EUR 10.1bn is the price, EUR 7.1bn the debt raised: never \"borrowed 10.1bn\". No first-day trading price. No percentages for Qatar/Norway/Abu Dhabi/T. Rowe Price. Diess/Blume: the one-line wording in F026 only. \"Blocking minority at the same 75% threshold\" is labelled ANALYSIS (F025): do not list further vetoes. F027 (hedge-fund suit) not for script. The 10.1bn and 7.1bn pins are single-publisher (Porsche SE): narrate as \"Porsche SE said\".\n"
open(p, 'w', encoding='utf-8').write(s)
print("ok")
