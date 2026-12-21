p = r"C:\Users\Bots\Documents\AI Faceless Youtube\episodes\01-porsche-vw\03-factsheet.md"
rows = open(r"C:\Users\Bots\Documents\AI Faceless Youtube\ops\scratch\f028_rows.txt", encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()

# 1. rows after F027
a1 = 'before anything about "hedge fund losses" is described as unfounded. |'
assert s.count(a1) == 1
s = s.replace(a1, a1[:-1] + '**UPDATE 2026-11-22: see F034 (appeal outcome per Porsche SE release; not for script per owner call 1).** |\n' + rows)

# 2. source table rows
a2 = "| `scope-change-2026-11-19_sources-digest.txt` |"
assert s.count(a2) == 1
new = """| `2008-10-26_porsche-se-domination-agreement-release.txt` | Porsche SE release 26 Oct 2008 "Porsche heads for domination agreement" (options disclosure, 74.1%): F032 | YES (verbatim body; Wayback capture) |
| `2008-10-29_porsche-se-short-sellers-release.txt` | Porsche SE release 29 Oct 2008 on short sellers (company statement): F028 | YES |
| `2016-03-18_cnbc-haerter-acquittal.txt` | CNBC 18 Mar 2016, Wiedeking and Haerter acquitted; Judge Maurer quote: F029 | YES |
| `2026-11-19_vw-gesetz-s4-3-full-text.txt` | VW-Gesetz s.4(3) verbatim, gesetze-im-internet.de: F030 | YES |
| `2009-12-20_reuters-qatar-17-vw.txt` | Reuters 20 Dec 2009, Qatar Holding 17% of VW: F033 | YES |
| `2012-12-27_reuters-ny-appeals-court-dismissal.txt` | Reuters 27 Dec 2012, NY appeals court dismisses hedge-fund suit on forum grounds: F034 | YES |
| `2022-09-30_bloomberg-porsche-dismissal-5-3bn.txt` | Bloomberg headline 30 Sep 2022: F027/F034 | NO (headline/snippet only) |
| `2026-09-30_porsche-se-bgh-model-case.txt` | Porsche SE release 30 Sep 2026, BGH dismisses hedge-fund appeals: F034 | YES (company release) |
| `2026-11-19_exxon-f004-comparison.txt` | Quotes compiled from the saved Reuters/CNBC/NYT files on VW close vs Exxon: F035 | YES (from saved files) |
| `2026-11-19_script-review-asks_digest.txt` | Working digest of the Script Critic asks (paraphrase; superseded by F028-F035) | NO (working notes, not evidence) |
"""
s = s.replace(a2, new + a2)

# 3. F006 pointer
a3 = "Mark UNSUPPORTED; clause should be cut or qualified in script. |"
assert s.count(a3) == 1
s = s.replace(a3, a3[:-1] + '**UPDATE 2026-11-22: "much larger company" is pinned in F031 (NYT 2012); the size ratio stays UNSUPPORTED.** |')

# 4. status header
a4 = "F019–F027 added (scope v2)."
assert s.count(a4) == 1
s = s.replace(a4, a4 + " F028–F035 added 2026-11-22 (script-review v1 asks; owner legal calls: criminal acquittal only, options disclosed 26 Oct 2008).")

open(p, "w", encoding="utf-8").write(s)
print("ok")
