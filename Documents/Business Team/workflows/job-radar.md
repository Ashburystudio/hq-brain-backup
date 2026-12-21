# Workflow: job, gig and contest radar (twice weekly)

Goal: paid work and credibility openings from legit AI studios, agencies and brands, without a growing pile of stale listings. Owner: 01 Research Analyst. Robert decides what to pursue and sends every application himself.

| Step | Owner | Output |
|---|---|---|
| 1. Purge first: `py ops/radar_purge.py` (jobs older than 14 days, contests past their deadline) | 01 | Clean `market/radar/radar.csv` and `contests.csv` |
| 2. Search job postings from the last 7 days, and open contests (sources below) | 01 | Candidates |
| 3. Legitimacy check, then score | 01 | A and B rows appended to the radar |
| 4. Report to 00: counts + top 5 | 01 | HANDOFF block |
| 5. Robert says "pursue #" | 00 | Row copied to `pipeline/pursuits.csv` |
| 6. Application note + which films to attach | 03 Sales Lead | Draft in `pipeline/outreach/`, QA check, G4 packet |
| 7. Robert sends | Robert | Status in `pursuits.csv` |

## Sources
Careers pages of the studios in `market/watchlist.md` (Lane B) · LinkedIn Jobs, Indeed, Upwork, Contra, Built In, EntertainmentCareers.net (search pages viewed normally; never log in) · AI Filmmakers Directory jobs page · Runway's job board if still active · contests: see the Contests section below.
Search terms: AI filmmaker, AI video creator, generative video, AI commercial, AI creative producer, AI cinematographer, AI previs, AI content studio contract.

## Classify
`STUDIO` (contract, freelance, subcontract, agency overflow) · `CONTEST` · `FULLTIME` (flag only: note any IP-assignment, non-compete or moonlighting clause; that's Robert's career call, not a pipeline item).

## Legitimacy (any hard fail = discard, count it)
Hard fails: asks for any payment (fees, training, equipment, deposit) · pays in crypto, gift cards, or a check before work · contact only via Telegram, WhatsApp or text · no verifiable company (site, company page, real people, past work) · an unpaid "test" that is really a deliverable · pay far above market with vague duties.
Soft flags (keep, note): below Robert's pay floor (`bible/decisions.md`; until set, write "floor not set") · full rights buyout with no portfolio use · NDA that bans showing the work · older than 21 days · the same ad under different company names.

## Score 1–5 each
Fit (Ashbury's verticals, film and entertainment, cinematic craft) · Pay · Credibility (would the name help the reel, site or pitch?) · Portfolio rights · Effort to win (5 = easy). Grade A ≥ 20, B 15–19. Only A and B go in the radar.
Radar columns: `found_date,company,title,bucket,link,deadline,pay,fit,pay_score,credibility,rights,effort,total,grade,flags,status`

## Contests (any AI contest that pays cash)
Every run, look for AI contests that pay money: film, ads, music videos, images, apps, auditions, trailers, holiday or brand challenges. **Cash comes first**; credits-only or laurels-only contests are listed only if Robert asks.

**Find (every run, all three):**
1. Prize sweep: web-search with the current month and year, results from the last 14 days: "AI contest cash prize <month> <year>", "AI video contest $50,000", "AI challenge prize pool", "AI film contest prize", "AI ad contest prize", "AI audition OR trailer OR music video contest prize". Add seasonal words in season (holiday, Santa, Halloween, summer).
2. Organizer sweep: for each organizer in `market/contest-sources.md`, web-search "<organizer> contest OR challenge OR competition prize", plus their X posts from the last 7 days that mention a prize. Never log in to X; if a post can't be read, log what the search snippet shows and mark it `unverified`.
3. Aggregators (`aifilmcontests.com` cash list, FilmFreeway "AI film", Curious Refuge events): they lag launches by days, so they confirm steps 1 and 2 and never replace them.
A new organizer found in steps 1 or 3 is added to `market/contest-sources.md` the same run.

**Open check (do this first, per contest):**
1. Read the deadline from the organizer's own contest or rules page: date, time, time zone. Can't read one: log it as `unverified` with the deadline blank, never as open.
2. The deadline must be after the run date, and the page must not say Winners announced, Finished, Ended, Closed or Jury review.
3. Prize and dates must be this season's. Aggregators and news posts often repeat last season's figures, so confirm on the organizer's page. If you can't, mark the line "unconfirmed" and name the site it came from.
Every `unverified` row is rechecked next run: fill it in, or remove it once the organizer's page shows it closed.

**Legitimacy:** the same hard fails as jobs, plus: no official rules page once one should exist, prizes not stated in cash amounts, or an organizer you can't verify. An entry fee is a soft flag (note the amount).

**Check before scoring, from the official rules page only:**
- Prize: total cash pool, the top prize, the number of cash awards. When the headline pool and the itemized prizes differ, log both (e.g. "$500k headline, $50k top prize")
- Deadline, and whether the creation window is fixed (some give only 2 weeks)
- Tool lock: which tools are required (e.g. all generation inside Higgsfield, Kling on Magnific, Showrunner Studio). A tool Ashbury doesn't use is a soft flag, not a discard
- Format: length, aspect ratio, theme, team size, age and country limits
- Rights: who owns the work and what the organizer may do with it. Flag any rights grab in one line
- Entry fee

**Score 1–5 each:** Cash (5 = top prize $25k+ or 10+ cash awards) · Odds (fewer entries, narrower category, a niche that fits Dark Luxury) · Fit (can Ashbury make a strong entry that also works as portfolio?) · Rights (5 = Ashbury keeps full use) · Effort vs deadline (5 = doable well in the time). Grade A ≥ 19, B 15–18, C below. **Every open cash contest goes in `market/radar/contests.csv`, whatever its grade**; the grade only sets the order:
`found_date,contest,organizer,link,deadline,cash_pool,top_prize,cash_awards,entry_fee,tool_lock,format,rights,cash,odds,fit,rights_score,effort,total,grade,flags,status`

**BIG rule:** a cash pool of $25,000+ or a top prize of $10,000+ gets `BIG` in flags and is logged the run it's found, even if the rules aren't readable yet (`unverified`). Never drop a BIG contest for missing details.

**Misses:** when Robert names a cash contest the radar didn't find, 01 adds its organizer to `market/contest-sources.md` and one line to that file's Misses section: date, contest, why it was missed, what changed.

**Daily prize sweep (short routine):** step 1 only, plus X posts from organizers in `market/contest-sources.md` from the last 2 days. Log any new BIG contest and send 00 one line per find; nothing else. The full radar stays twice weekly.

**Page:** after updating or purging `contests.csv`, run `py ops/contests_page.py`. It rebuilds `market/radar/contests.html`, the list Robert opens in his browser (he has no Excel). The radar report ends with that file path.

**Report:** contests come first in the radar report. BIG contests first (with "announced <date>" when known), then the rest by deadline. For an A contest, add one line on what an entry could be. Robert decides whether to enter. Entering is a Studio project (D-017), so 00 sends 15 a `request` with the rules link, or Robert briefs 05 directly. Submitting is always Robert's.

## What is kept, and where
- `market/radar/` is temporary: job rows expire after 14 days, contest rows the day after their deadline, and the folder is never mapped by graphify.
- `pipeline/pursuits.csv` keeps only what Robert chose, until closed (confidential, unmapped).
- `market/portfolio-gaps.md` keeps **patterns only**: skills or verticals postings ask for that Ashbury's reel can't show yet, with counts. No company names, links or job details. 00 passes a recurring gap to the Studio as a `request` for 15.

## Report (to 00, one screen)
`RADAR YYYY-MM-DD: X found · Y passed · Z discarded`. Then **open cash contests** (BIG first, then by deadline: contest, top prize and pool, deadline with tz and "read from <site>, <date checked>", tool lock, rights flag, entry idea; `unverified` ones say so), then the top 5 jobs (company, role, pay, deadline, why it fits, the angle). If nothing qualifies: "Nothing worth Robert's time this run."
