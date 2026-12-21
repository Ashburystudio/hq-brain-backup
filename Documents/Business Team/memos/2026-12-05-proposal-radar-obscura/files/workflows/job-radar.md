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
Careers pages of the studios in `market/watchlist.md` (Lane B) · LinkedIn Jobs, Indeed, Upwork, Contra, Built In, EntertainmentCareers.net (search pages viewed normally; never log in) · AI Filmmakers Directory jobs page · Runway's job board if still active · contests and open calls (Higgsfield contests, AI film festivals, brand challenges).
Search terms: AI filmmaker, AI video creator, generative video, AI commercial, AI creative producer, AI cinematographer, AI previs, AI content studio contract.

## Classify
`STUDIO` (contract, freelance, subcontract, agency overflow) · `CONTEST` · `FULLTIME` (flag only: note any IP-assignment, non-compete or moonlighting clause; that's Robert's career call, not a pipeline item).

## Legitimacy (any hard fail = discard, count it)
Hard fails: asks for any payment (fees, training, equipment, deposit) · pays in crypto, gift cards, or a check before work · contact only via Telegram, WhatsApp or text · no verifiable company (site, company page, real people, past work) · an unpaid "test" that is really a deliverable · pay far above market with vague duties.
Soft flags (keep, note): below Robert's pay floor (`bible/decisions.md`; until set, write "floor not set") · full rights buyout with no portfolio use · NDA that bans showing the work · older than 21 days · the same ad under different company names.

## Score 1–5 each
Fit (Ashbury's verticals, film and entertainment, cinematic craft) · Pay · Credibility (would the name help the reel, site or pitch?) · Portfolio rights · Effort to win (5 = easy). Grade A ≥ 20, B 15–19. Only A and B go in the radar.
Radar columns: `found_date,company,title,bucket,link,deadline,pay,fit,pay_score,credibility,rights,effort,total,grade,flags,status`

## Contests (priority: cash prizes)
Every run, check open AI film and creative contests. **Cash prizes come first**; credits-only or laurels-only contests are listed only if Robert asks.

**Sources, check all each run:**
- Higgsfield contests: `higgsfield.ai/contests` (talent contests, film festivals, ad-a-thons, model challenges)
- Chroma Awards (ElevenLabs): `chromaawards.com`, also listed on Curious Refuge's events page
- Runway AI Film Festival: `aif.runwayml.com`
- Aggregators: `aifilmcontests.com` (its cash-prize list) and FilmFreeway searches for "AI film"
- Tool makers' challenges: PixVerse, Kling, Luma, Pika, LTX, AKOOL, Freepik, Dreamina/CapCut, ElevenLabs, Artlist, Curious Refuge
- Big funds when announced: Future Vision XPRIZE, Astana AI Film Festival, 1 Billion Followers Summit AI Film Award

**Legitimacy:** the same hard fails as jobs, plus: no official rules page, prizes that aren't stated in cash amounts, or an organizer you can't verify. An entry fee is a soft flag (note the amount).

**Check before scoring, from the official rules page only:**
- Prize: total cash pool, the top prize, and the number of cash awards
- Deadline, and whether the creation window is fixed (some give only 2 weeks)
- Tool lock: which tools are required (for example all AI generation inside Higgsfield). Fine for Ashbury's Higgsfield stack; a contest locked to a tool Ashbury doesn't use is a soft flag
- Format: length, aspect ratio, theme, team size, age and country limits
- Rights: who owns the film, and what the organizer may do with it (some keep broad perpetual marketing rights). Flag any rights grab in one line
- Entry fee

**Score 1–5 each:** Cash (5 = top prize $25k+ or 10+ cash awards) · Odds (fewer entries, narrower category, a niche that fits Dark Luxury) · Fit (can Ashbury make a strong entry that also works as portfolio?) · Rights (5 = Ashbury keeps full use) · Effort vs deadline (5 = doable well in the time). Grade A ≥ 19, B 15–18. Only A and B go in `market/radar/contests.csv`:
`found_date,contest,organizer,link,deadline,cash_pool,top_prize,cash_awards,entry_fee,tool_lock,format,rights,cash,odds,fit,rights_score,effort,total,grade,flags,status`

**Report:** contests come first in the radar report, sorted by deadline. For an A contest, add one line on what an entry could be. Robert decides whether to enter. Entering is a Studio project (D-017), so 00 sends 15 a `request` with the rules link, or Robert briefs 05 directly. Submitting is always Robert's.

## What is kept, and where
- `market/radar/` is temporary: job rows expire after 14 days, contest rows the day after their deadline, and the folder is never mapped by graphify.
- `pipeline/pursuits.csv` keeps only what Robert chose, until closed (confidential, unmapped).
- `market/portfolio-gaps.md` keeps **patterns only**: skills or verticals postings ask for that Ashbury's reel can't show yet, with counts. No company names, links or job details. 00 passes a recurring gap to the Studio as a `request` for 15.

## Report (to 00, one screen)
`RADAR YYYY-MM-DD: X found · Y passed · Z discarded`. Then **open cash contests** (by deadline: contest, top prize and pool, deadline, tool lock, rights flag, entry idea), then the top 5 jobs (company, role, pay, deadline, why it fits, the angle). If nothing qualifies: "Nothing worth Robert's time this run."
