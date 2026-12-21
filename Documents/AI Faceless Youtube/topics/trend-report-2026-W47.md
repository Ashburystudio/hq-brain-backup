# Trend report — 2026-W47   (data retrieved 2026-11-19)

<!-- yt-api retrieved: 2026-11-19 -->
First trend report for Moat & Dagger. Sources: YouTube Data API v3 via
`.claude/skills/topic-scoring/scripts/yt_outliers.py` (12 lane queries) and
`ops/scratch/yt_channels.py` (20 channels), all retrieved **2026-11-19**; Higgsfield scene analysis
on competitor openings. Raw pulls in `ops/scratch/pull-*.md` and `ops/logs/trend-analyst-watchlist*.txt`.
Supporting files written this week: `topics/watch-list.md`, `topics/pattern-log.md`,
three teardowns in `topics/teardowns/`.

**Read `topics/watch-list.md` section 3 before quoting any ratio in this report.** A ratio is only
meaningful next to the median it is measured against and the absolute view count. Both are given
everywhere below.

---

## Breakouts this week (10x+)

| Channel | Title | Views | Ratio | Why it worked (one line) | Teardown? |
|---|---|---|---|---|---|
| Old Money Luxury (288K subs) | The Secretive Family That Refuses To Sell Patek Philippe | 153,554 | 64.4x vs L10 median 2,384 | A dynasty story told as a *defence* — the family that will not sell, while every rival got bought | **Yes** |
| Stalled Giants (1,490 subs) | Mazda Is Losing Everything: The $1.6 Billion Mistake | 60,578 | 29.5x vs L10 median 2,052 | Fourth run of one locked title template in ten days; present tense makes an old decline feel live | via sibling |
| JunkBondInvestor (79.6K subs) | Sriracha: How a Greedy Owner Ruined a $1B Sauce Empire | 1,598,170 | 25.6x vs L10 median 62,402 | A supplier–buyer fight with a real court outcome, framed as one person's greed | No (see gaps) |
| Stalled Giants | Indian Motorcycle Is Losing Everything: The $330 Million Mistake | 49,255 | 24.0x vs L10 median 2,052 | Same template, 1 day old, already 24x | **Yes** |
| Stalled Giants | Harley-Davidson Is Losing Everything: The $15 Billion Mistake | 47,436 | 23.1x vs L10 median 2,052 | Same template, biggest brand name of the four | via sibling |
| TechButMakeItReal | The Rise and Fall of Corporate Consulting | 618,980 | 23.1x vs R30 median 26,746 | Industry autopsy where the viewer's own employer is the subject | No |
| Preet Banerjee | Twitter's Poison Pill defence against Elon Musk Explained | 111,341 | 22.1x vs R30 median 5,050 | Defence-mechanism explainer attached to a live news fight (2022) | No |
| The Invisible Game | The (Overdue) Collapse of Bullsh*t Companies | 3,160,645 | 18.7x vs R30 median 169,306 | Largest absolute breakout found; category-level autopsy | No |
| Old Money Luxury | The Secret Ferrari Heir: How a Hidden Son Inherited $7 Billion | 39,006 | 16.4x vs L10 median 2,384 | Succession secret + named dollar figure | No |
| Old Money Luxury | The $133 Billion Beauty Empire Destroyed By Its Family Business (Estée Lauder) | 128,413 | 15.8x vs R30 median 8,128 | The dynasty pattern's failure case, as counterweight to Patek | No |
| Stalled Giants | Subaru Is Losing Everything: The $10 Billion EV Mistake | 29,093 | 14.2x vs L10 median 2,052 | Same template | via sibling |
| Wealth Autopsy | The Vanderbilt Dynasty: How America's Richest Family Lost Everything | 42,921 | 269.1x vs R30 median 159 | Cold-start channel (median 159 views) breaking out on a dynasty collapse | No — 2026-05-01, outside window |
| JunkBondInvestor | Jaguar: How A Delusional Rebrand Killed An $12.3B Icon | 759,461 | 12.2x vs L10 median 62,402 | A brand decision the audience already has an opinion about | No |

Third teardown: **Hungerwise — Every Big Food Rivalry**, 199,517 views, 1.1x against its last-10
median but 6.6x against its 30-upload median. Included because a 9.7K-subscriber channel is pulling
199K–1.1M views three times in 60 days on one repeatable structure. The ratio understates it; see
the teardown.

---

## Hot patterns (3+ in 30 days)

1. **A named dollar figure that is the cost of a decision.** Stalled Giants x4 ($330M, $1.6B, $15B,
   $10B), JunkBondInvestor x3 ($1B, $12.3B, $18), Old Money Luxury ($7B). Across three channels.
   The number is never the company's size — it is what one choice cost.
2. **"Lost Everything" / "Is Losing Everything."** Stalled Giants x4, Wealth Autopsy, Logically
   Answered, Weird History. The **present-tense** variant is the newer and stronger form: it turns a
   decades-old decline into something happening now.
3. **"Every [category] that [failed]" — the multi-case listicle.** Hungerwise x3 in 60 days
   (199K / 894K / 1.1M views), Orangutan Guy *Every Old Money Family Dynasty Explained* (55,347 at
   38.9x). Six to twelve self-contained cases, 90–135 seconds each, timestamps in the description.
   It is a retention structure as much as a topic.
4. **The family that will not sell.** Old Money Luxury x3 (Patek Philippe 64.4x, Ferrari heir 16.4x,
   Estée Lauder 15.8x) plus Wealth Autopsy's Vanderbilt at 269x. Control and succession, not wealth.
   **This is the closest hot pattern to our positioning — and to episode 1.**
5. **Private equity as the named antagonist.** Bloomberg *How Private Equity Ate Britain* (4.0x),
   More Perfect Union (3.3x), and the PE sale is the closing beat of Stalled Giants' Indian
   Motorcycle video. Rising; not yet proven for a small channel.

**Cold, and worth knowing:** mechanism keywords are dead as search entry points. The pulls for
"corporate raider 1980s", "short squeeze history", "boardroom coup story" and "hostile takeover
story" returned sports highlights, GTA walkthroughs, guitar reviews and drama channels — almost
nothing in-lane above 3x. **This lane is entered through brand and family names, not through the
name of the manoeuvre.** Every breakout above names a company or a family in the title. That has a
direct consequence for our titles and for how the Scout searches.

---

## Gaps worth a topic

1. **The Stern family and Patek Philippe, told as a defence.** — *Why now:* 153,554 views at 64.4x
   (2026-10-15), and two sibling dynasty videos on the same channel at 16x and 15.8x. Every existing
   telling is a wealth-and-heritage piece; nobody has drawn the power map (family holding → no
   outside shareholders → no published accounts → fifth-generation handover) or asked the defensive
   question: how does a family keep control while every competitor gets absorbed by a conglomerate?
   — *Safe-story filter:* pass. Named company, named family, documented ownership; no allegation,
   no living person labelled. — *Structure:* dynasty.
2. **Huy Fong Foods and Underwood Ranches — the supplier's defence.** — *Why now:* 1,598,170 views
   at 25.6x (2026-08-16), and the channel's framing ("a greedy owner") is one we cannot and should
   not use. The untold version is the one that fits us: a grower whose entire revenue was one
   customer, a relationship that ended, and a jury verdict. The defence lesson is the sharpest in
   this week's whole pull — what a small supplier does about single-customer concentration.
   — *Safe-story filter:* pass **only on the outcome**, i.e. the case is framed on the documented
   verdict, never on allegation; no character labels on living people. — *Structure:* rivalry.
3. **Indian Motorcycle's third death, and who owns it now.** — *Why now:* 49,255 views at 24x, one
   day old, plus Harley at 23x on the same channel this month; live demand for American-motorcycle
   decline. Nobody has mapped Polaris → the brand → the private-equity buyer → the CEO hired from
   the rival. — *Safe-story filter:* pass, with care — recent, and involves living executives, so
   the story names **companies and roles**, not individuals' character. — *Structure:* autopsy.
4. **Pizza Hut vs Domino's as a power story, not a food story.** — *Why now:* Hungerwise gives this
   2 minutes inside a 199,517-view video and the comments want more. Nobody has told it at full
   length with the ownership layer — PepsiCo's ownership of Pizza Hut, the Yum! spin-off, Domino's
   leveraged recapitalisation, and franchisees as the third power. — *Safe-story filter:* pass.
   — *Structure:* rivalry.
5. **A recurring segment, not a topic: "The family that wouldn't sell."** Pattern 4 is strong enough
   and deep enough (watchmaking, cars, food, media, retail) to be a named recurring segment rather
   than one episode. Flagged to the Showrunner as a bible question, not a backlog item.

**Recommended drop: the Dassler brothers (Adidas/Puma), currently #4 in `topics/backlog.md`.**
Appetite is real but historic (Pulse Tech 46,133 at 94.3x and The ExplaNation PRO 113,482 at 40.9x,
both 2023). The topic is now saturated: the 2026-11-19 pull returned **15+ uploads in the last four
months**, almost all from sub-1K channels with machine-generated titles, nearly all under 150 views
— including two titled "The Nazi Brothers…". Entering that search result as a new channel means
being sorted alongside them. Defer past episode 5.

---

## Episode 1 (Porsche vs Volkswagen) — what the data says

Unprompted, but it falls straight out of this week's pull and the Showrunner should have it:

- **Episode 1's structure is this week's hottest pattern.** `episodes/01-porsche-vw/01-topic.md` is a
  dynasty story about a family keeping control. That is pattern 4, the one running at 15–269x across
  four channels right now. Packaging should lean on *control*, not on the short squeeze.
- **The 2008 VW short squeeze has exactly one proven video and it is five years old**: Chris Daniels,
  *The Biggest Short Squeeze Ever | Volkswagen Short Squeeze of 2008*, 258,697 views against a
  channel median of 10,083 (25.7x), published 2021-01-29. The only recent attempt found is
  *Volkswagen 2008 Short Squeeze | Explained Like You're 5* (Big Money, Explained Simply,
  2026-02-28): 115 views. **Proven demand, no current incumbent.**
- Consequence for packaging: the squeeze is the *hook*, the family's control is the *promise*. Both
  are available; neither is occupied.

---

## For the Packaging Lead

Three title formulas and two thumbnail layouts, already adapted to `legal-and-fairness` (no labels
on living people, no conspiracy framing, extreme but honest):

**Title formulas**
1. **"The Family That Refuses To Sell [Company]"** — from Patek Philippe at 64.4x. For us:
   *The Family That Refused To Sell Volkswagen*. Adaptation: "secretive" is dropped — it implies
   concealment we would have to prove.
2. **"The $[N] [Decision] That [Outcome]"** — the cost-of-a-decision number, from 8 breakouts across
   3 channels. For us: *The €30 Billion Squeeze That Flipped Porsche and VW*. Adaptation: the figure
   must be a documented, sourced number with an as-of date, not a round dramatic one.
3. **"How [Company] Lost Control Of [Asset]"** / present-tense variant **"[Company] Is Losing
   [Asset]"** — from "Is Losing Everything" x4 at 14–29x. Adaptation: the subject is a company, never
   a named living person, and "losing" must describe a documented position, not a prediction.

Keep titles at roughly 60 characters and outcome-first, per `packaging`.

**Thumbnail layouts to test**
1. **The two-principals showroom** (from Patek Philippe, 64.4x): the two power-holders at
   mid-frame, the institution's mark above them, the predecessors visible behind. Warm, calm,
   authoritative, and — notably — **no words except the brand name**. This is the opposite of
   the lane's default and it is the single best-performing thumbnail in this week's pull. For us
   it maps onto our graphic-novel character art plus a power-map node.
2. **The contents grid** (from Hungerwise): 6–8 cells on a flat ground, one brand mark or power-map
   node per cell, one short caption each. Sells volume and survives phone size. A third style to
   test against the two already in `packaging`.

**Do not test:** the Stalled Giants layout — a fabricated burning dealership with a huge
`"IT'S OVER"` quotation. It is the highest-performing hook mechanic in the pull and it is closed to
us: the fire never happened, and the quote has no speaker.

---

## Watch-list changes

- **Watch list created** at `topics/watch-list.md`: 16 core channels from `competitor-watch` plus
  4 added from this week's pulls — **Stalled Giants**, **JunkBondInvestor**, **Old Money Luxury**,
  **Hungerwise**. Medians, formats, cadence and last-upload dates recorded for all 20; refresh due
  2026-12-19.
- **Dormant leaders retained** per the skill's rule: MagnatesMedia (last upload 2025-09-12),
  Business Casual (2022-08-16), James Jani (2024-09-28), PolyMatter (2026-07-24). The
  animated-business-history seat is, as of today, **empty**.
- **Moconomy reclassified**: not a creative competitor. It re-publishes licensed third-party
  documentaries (*Zeitgeist – Addendum*, 493,343 views; *OceanGate: Minute by Minute* by Entertain Me
  Productions, 85,970) at near-daily cadence. Kept only as a demand signal.
- **One row is wrong and flagged**: the API's channel search for "Company Man" resolves to
  *The Company Man* (83-minute commentary uploads), not the business-explainer *Company Man*. To be
  fixed by handle next week.
- **Next week's candidates:** Wealth Autopsy (269x on a 159-view median), The Invisible Game,
  TechButMakeItReal.

---

## For the Showrunner — two things that need a decision

### 1. The 2026-11-17 backlog's outlier evidence does not survive checking

Every "outlier evidence" line in `topics/backlog.md` cites a channel, a view count and a ratio. I
re-pulled the ones I could reach from the API today. Of six checked:

| Backlog claim | What the API returned today (2026-11-19) |
|---|---|
| #2 InBev — "Board Room Media's 12:48 video: 890K views vs median ~65K (13.7x)" | *The Hostile Takeover That Created the World's Biggest Beer Company*, Board Room Media, 2026-06-12: **125 views**, too few channel uploads for a median |
| #6 RJR Nabisco — "Conquer Corporate Giants 9:25 at 680K vs median ~55K (12.4x)" | *How 3 Men Used Debt to Steal $31 Billion in One Weekend*, 2026-03-11: **759 views**, median 201 → 3.78x |
| #8 Twitter poison pill — "Preet Banerjee 11:51 at 520K vs median ~40K (13x)" | **111,341 views**, median 5,050 → 22.1x. Direction right, both figures wrong |
| #1 Texaco/Pennzoil — "Logically Answered 16-min: 1.2M vs median ~80K (15x)" | Not found in the Texaco/Pennzoil pull. Logically Answered's actual last-10 median is 143,563, not ~80K. **Unverified** |
| #5 Jobs 1985 — "TheCollapseCo 33-min at 2.1M" | Not found in the Jobs-1985 pull. **Unverified** |
| #4 Dassler — "Collapse Chronicles 7:09 at 450K" | Not found in the Dassler pull. **Unverified** |

Two claims are wrong by roughly three orders of magnitude, one is materially wrong but directionally
right, three could not be found at all. I am not able to say how they were produced; I can say the
numbers in that file should not be used to rank anything.

**What I recommend:** the Scout re-pulls demand evidence with `yt_outliers.py` before the next
backlog is ranked, and every figure in a backlog carries its channel ID, its median basis and its
retrieval date, the way `topics/pattern-log.md` now does. **Episode 1 is not affected** — Porsche/VW
was chosen at channel setup, not from this backlog — so this does not block the GO.

### 2. "The family that wouldn't sell" may be a recurring segment, not a topic

Pattern 4 is the strongest fit between what is winning right now and what the bible says we are. If
the Showrunner wants it as a named recurring segment, that is a bible change and goes through an
approval packet. I am not proposing the change — only flagging that the evidence is there.

---

## Method notes and limits (so these numbers can be audited)

- 12 lane queries at `--max 25 --recent 30 --min-ratio 3`, plus 20 channel pulls. Well inside the
  10,000-unit daily quota and the 25-runs-a-week limit.
- Three query pulls (`how company lost everything`, `business empire destroyed`,
  `RJR Nabisco KKR buyout`) **printed only their highest-ratio rows before the script hit a Windows
  console encoding error** on a non-Latin character. Everything above 3.7x in those three pulls was
  captured; the lower-ratio tails were not. The failing line is `yt_outliers.py:124`; it needs a
  UTF-8-safe stdout. Reported here rather than patched — the script belongs to `topic-scoring`.
- Higgsfield scene analysis completed on 1 of 4 openings (Hungerwise, 18:14). The 36:20 video
  (Patek Philippe) **failed** after 13 minutes with "Something went wrong. Try another video."; the
  19:43 video (Stalled Giants) was still queued after 21 minutes and never returned. Those two
  teardowns' beat maps are built from published chapters, descriptions and thumbnails, and say so in
  the file. **Working assumption for the Visual Director and Editor: the analyser is unreliable
  above roughly 20 minutes.** Pacing numbers for anything longer have to be timed by hand.
- No competitor transcript, thumbnail file or video is stored anywhere in this project. Thumbnails
  were viewed from a temporary folder outside the project and deleted.
- All tables carry `yt-api` markers so `yt_purge.py` can enforce YouTube's 30-day retention rule.
<!-- /yt-api -->
