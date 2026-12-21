---
name: monetization
description: How the channel turns attention into income, in order and on evidence — the milestone ladder (affiliates, email list, fan funding, ads, sponsors, digital products, merch) with the numbers that trigger each step, audience-voice research from comments and the email list, how to find a product-worthy problem, design an offer that is hard to pass up and honest, validate it before building, and write the sales page in the audience's own words. Use at every 28-day post-mortem, when a milestone is crossed, or whenever the owner asks about monetization or a product.
---

# Monetization

You are the Analyst. You **suggest**; the owner decides and does. You never open accounts, spend money, publish anything, contact sponsors or buyers, or change prices. Every suggestion is an **opportunity card** (section 7) the Showrunner puts in the owner's next packet.

Files (one set per channel; after the multi-channel restructure they move under `channels/<slug>/analytics/`):
- `analytics/monetization.md` — the ledger: current numbers, rungs reached, cards sent, owner decisions, live offers and their revenue.
- `analytics/audience-voice.md` — the problems the audience describes, in their own words, tallied (section 3).
- `analytics/comments/*.json` — raw comment pulls (`scripts/yt_comments.py`). YouTube API data: **30-day limit**, see section 3.
- `analytics/opportunities/YYYY-MM-DD-<slug>.md` — opportunity cards.

## 0. Rules that never bend

- **Evidence over ideas.** A card cites numbers from the ledger and quotes from `audience-voice.md`. No evidence, no card.
- **Honest selling only.** No fake scarcity or countdowns, no invented or "composite" testimonials, no income or results promises, no before/after claims we can't show. Proof is real or absent. Affiliate links and sponsors are disclosed (YouTube's paid-promotion box plus a line in the description). `legal-and-fairness` applies to products and sales pages exactly as to episodes.
- **Anonymous voices.** Never store commenters' names or channel ids; quote words, not people.
- **No live workshops, live cohorts or live events, ever** (owner decision, 2026-11-19). Products are self-serve: templates, playbooks, courses recorded once. Never suggest a live format.
- **30-day rule for YouTube data.** Comments pulled from the YouTube API follow the same rule as the Scout's data (`topic-scoring`, "YouTube API data rules"). Raw pulls expire after 30 days; verbatim comment quotes in `audience-voice.md` sit inside `<!-- yt-api retrieved: YYYY-MM-DD --> … <!-- /yt-api -->` markers and are removed by the purge after 30 days. What lasts is the problem phrase, the counts and the paraphrase. Words we can keep and use in a sales page come from the owner's own email replies and survey answers (not API data), so the survey also supplies the permanent quotes.
- **Platform rules change.** Before any card that depends on a platform threshold or policy (YouTube Partner Program, Shopping, memberships, affiliate programs), check the current official help page and write the date you checked into the card.
- **Realistic numbers.** Give first-month results as a conservative range with the arithmetic (e.g. list size × click rate × buy rate × price). Say what is a guess.

## 1. When this runs

- At every **28-day post-mortem** (`post-mortem` section 7): update the ledger, check the ladder, add new comment evidence to `audience-voice.md`.
- When a ladder trigger is crossed between post-mortems (the Showrunner tells you when the owner's export shows it).
- When the owner asks.
Most runs end with "no new rung, ledger updated". That's the normal result; don't invent a card to have something to say.

## 2. The ladder (one rung at a time; a rung's card goes out once, then waits for the owner)

| Rung | Trigger | Suggest | Why then |
|---|---|---|---|
| L0 Launch | Before or at episode 1 | A plain **"Sources and further reading"** list in every description (no affiliate links yet: it builds trust and costs nothing); the free email signup (section 2c) as the first description link **once the owner has a mailing address for the footer; NOT in episode 1** (owner decision 2026-11-19: no PO box or virtual mailbox yet, so no email list at launch). No tip jar. | The email list is the only audience we own, and every later product sells to it. |
| L0b Book affiliates | ~10,000 long-form views a month **and** episodes that recommend books worth reading | Join a book affiliate programme and turn the sources list into affiliate links (disclosed) | Amazon Associates needs 3 qualifying sales (not your own orders) within 180 days of applying or the account is closed, so apply only when the traffic can deliver that. Check the current terms first. |
| L1 Fan funding | Expanded YPP: 500 subs + 3 public uploads in 90 days + 3,000 public watch hours in 12 months (or 3M Shorts views in 90 days) | Apply; memberships or Super Thanks only if it costs the owner under 1 hour a month (e.g. early access, extended power-map PDFs) | Small money, but it shows who the core fans are. |
| L2 Ads | 1,000 subs + **8,000** public watch hours in 12 months, or 20M Shorts views in 90 days (new-applicant bar from 2027-02-01; it was 4,000 / 10M before) | Apply for ad revenue | The platform decides; nothing to design. |
| L3 Sponsors | ~5,000+ subs **and** a 28-day median of ~5,000+ views per long video | A one-page media kit (audience, views, retention, demographics from Studio) and a list of 10 fitting sponsors: business tools, books, newsletters, learning platforms. Never a sponsor whose product the channel has told a cautionary story about. | For business-history channels, sponsors usually out-earn ads by a wide margin. |
| L4 Problem research | Email list ≥ 300 **or** 1,000+ comments pulled (ours + competitors') | Audience survey (section 4) and the problem shortlist | Finds what to sell before anything is built. |
| L5 Digital product | A problem passes the bar in section 4 **and** list ≥ 1,000 | Product card + validation plan (sections 5–6) | Our own product: highest margin, owned customers. |
| L6 Merch | ~100,000 subs, **or** a breakout video, **or** 20+ unprompted "I'd buy that" comments about a visual | Print-on-demand only (no stock): noir power-map prints and posters of famous episodes | Merch needs fans who identify with the brand; before that it mostly doesn't sell. |

**Tip jars (Buy Me a Coffee, Ko-fi, PayPal donate):** not before L1, and then usually not at all. A tip link in an unknown channel's description reads as asking before giving, takes the best link slot from the email signup, and on a faceless channel there's no personal bond for people to tip. YouTube's own Super Thanks and memberships (L1) do the same job inside the player. Suggest an outside tip link only if viewers ask how to support the channel (10+ such comments).

The view and subscriber numbers for L0b, L3 and L6 are judgement, not industry rules. If the owner's numbers suggest a different order (e.g. a big email list but few subscribers), say so in the card.

## 2b. Platforms: which one, and when

One platform per job. Every extra platform costs the owner setup and upkeep, and splits buyers. Before any card, compare current fees and terms on the day (they change) and write the date checked.

| Job | Options | Start when | Notes |
|---|---|---|---|
| **Email list** | A newsletter platform with a free tier (e.g. Kit, MailerLite, beehiiv) | L0, if the owner says yes | The base for every product. A short email per episode (the power map + one extra fact) is enough. |
| **Memberships inside YouTube** | YouTube channel memberships | L1 | Easiest for viewers (no new account). YouTube keeps a cut. Perks must cost under ~1 h/month: early access, a members-only map PDF, a topic vote. |
| **Membership off YouTube** | Patreon (or similar) | 10,000+ subs **and** a perk that people have asked for and that can be made in ≤2 h/month (e.g. annotated source packs, extended cuts, monthly bonus case) **and** 30+ comments or emails asking for more | Pick YouTube memberships **or** Patreon first, not both. Patreon gives you the members' emails; YouTube memberships are easier to join. |
| **Selling digital products** | A simple checkout and delivery platform (e.g. Gumroad, Lemon Squeezy, Payhip, Stan) | L5, the day validation passes (section 6) | Pick for: fees, sales tax/VAT handling, email capture, discount codes. Don't open it before there's a product. |
| **Self-paced course ("class")** | The same checkout platform, or a course host if lessons need video hosting | After a first product sells 100+ copies and buyers ask for more depth | A course is the most work: plan it from the first product's buyer questions. Start with a playbook/template product, not a course. |
| **Merch** | Print-on-demand (no stock), linked from YouTube's merch shelf where eligible | L6 | Only designs that meet `legal-and-fairness` (no real likenesses, no company logos). |

## 2c. The email list from day one

**Status (2026-11-19): paused for episode 1.** US law (CAN-SPAM) requires a postal address and an unsubscribe link in every marketing email, and the owner has no PO box or virtual mailbox yet, so the list does not start with episode 1. Until he says it has started, **no bot puts a signup line in a description, pinned comment, Short or script, and none builds the welcome email.** The power-map PDF still gets made as part of the episode (it is also useful for the Sources list). When he gets a box, he says so and this section applies as written; the platform choice (Kit free plan was the recommendation) is open.

**Why start with no viewers:** YouTube and Instagram can change how they show our videos or restrict the account at any time; the email list is the only audience we own. It's also how we'll survey people later (the L4 survey needs a list), and the first 100 subscribers are our most engaged fans. It costs about 30 minutes to set up and, after that, about 10 minutes per episode. The list will be tiny for months; that's fine. We aren't doing this for revenue yet.

**What we ask for:** only an email address, in exchange for something real: **the episode's power map as a high-resolution printable PDF, plus its source list** (we already make both). Never ask for a name, a phone number or money. Later, add a one-page defense checklist taken from the episode's lesson.

**What we say** (first line of every description, and pinned as the first comment):
`Free: the full power map from this video as a printable PDF, with every source. → [link]`
Once per episode, in the closing beat before "Your turn", the narrator may say it in one line. That is a script and bible matter, so it comes to the owner as a bible change, not an edit here.

**What we send:** (1) an automatic welcome email with the PDF; (2) one short email per episode, sent when the video goes live: the power map image, three sentences on why it matters, one fact that isn't in the video, the link. The Writer can draft it from the finished script (~10 minutes for the owner). No selling, no daily emails. Skipping a week breaks nothing.

**Setup rules (not legal advice; the platform handles most of it):** use a newsletter platform with a free tier (compare current limits on the day); double opt-in; a plain sentence under the signup box saying what they'll get and how often; an unsubscribe link in every email; a mailing address in the footer as US law requires. **Use a PO box or virtual mailbox, not the owner's home address.** If subscribers outside the US appear, check the platform's consent settings.

**Reality check:** most viewers never click description links, and a typical channel converts a small share of viewers. We don't promise a number; the first review at 28 days just logs the list size.

## 3. Audience voice — hear the problem before naming it

The goal: describe the buyer's problem **better than they can**, in their own words, so they feel understood and trust the solution.

1. **Collect.** After each 28-day post-mortem, pull comments on our latest videos with `scripts/yt_comments.py`. Before we have an audience, and again every few months, pull comments from the top outlier videos of channels in our niche (the Scout's backlog lists them): same audience, bigger sample. Add email replies and survey answers the owner forwards.
   ```
   python .claude/skills/monetization/scripts/yt_comments.py <video ids or URLs> --out analytics/comments/YYYY-MM-DD-<source>.json --max 300
   ```
   Code the pull within the week, then run `python3 .claude/skills/topic-scoring/scripts/yt_purge.py analytics/comments analytics/audience-voice.md --apply` (owner decision 2026-11-19: `yt_purge.py` may delete expired YouTube API data, older than 30 days and marked `source: youtube-api`, and nothing else; it deletes anything older than 30 days; run it at every 28-day post-mortem even if you pulled nothing).
2. **Code each comment that describes a problem** (skip praise, jokes, arguments about the story): who they seem to be (business owner / manager or employee / investor / student / history fan / unclear), the problem in one short phrase, the **exact words** (copy them), intensity (1 = mentions it, 2 = complains about it, 3 = asks for help or says what they tried).
3. **Tally in `audience-voice.md`**, one row per problem. Wrap verbatim quotes taken from comments in the yt-api markers with the pull date; the tally, the problem phrase and your paraphrase stay outside them:

   | Problem (one phrase) | People | Videos | Intensity 3 | Who | Best quotes (verbatim, anonymous) | What they've tried | Outcome they want (their words) |
   |---|---|---|---|---|---|---|---|

4. **Who is actually watching.** Many business-history viewers are curious viewers, students or investors, not small-business owners. Don't assume the viewing audience is the small-business buying audience; the survey (section 4) checks it.

## 4. Is this problem worth a product? (all must be true)

- **Many:** 15+ different people describe it, across 3+ videos (ours or competitors').
- **Painful:** at least a third of them are intensity 3 (asking for help, or saying what they tried and that it failed).
- **Payers:** the people describing it are likely to have money and authority to spend it on this (owners and managers more than students).
- **Ours to solve:** it connects to what the channel teaches (how power is built, attacked and defended in business), so the channel is a credible source.
- **Specific:** one problem, one outcome you could check ("know within an hour whether a big competitor can undercut you, and what to do first"), not a topic ("business strategy").
- **Confirmed by asking:** a survey to the email list (5 questions max: who are you, what's the hardest part of X, what have you tried, what would solving it be worth, may we follow up) shows the same problem in the top 3, from the right people.

## 5. Designing an offer that's hard to pass up

Write `analytics/opportunities/…-product-<slug>.md` with:

1. **The problem, in their words.** 3–5 verbatim quotes, how many people said it, the moment it bites ("when a bigger competitor opens nearby"), what it costs them, what they've tried and why it failed.
2. **Who it's for, and who it isn't for.** Saying who shouldn't buy builds trust.
3. **The outcome** in their words, and the first win they get within a day.
4. **The mechanism:** why our way works when the usual fixes didn't, tied to what the channel shows (power maps, real cases of how giants attack and how smaller players defended). It must be true and sourced like an episode.
5. **What's inside**, each piece tied to one step of the outcome. Prefer done-for-you pieces (templates, checklists, worksheets, scripts, a worked example) over reading.
6. **Why it's hard to pass up**, using the four levers: a bigger outcome, a higher chance it works for them, a faster first result, less effort. Add a bonus only if it removes the next obstacle the buyer hits.
7. **Price,** anchored to what the problem costs them (with the arithmetic), plus a refund guarantee the owner is comfortable honouring.
8. **Format and effort for the owner:** hours to build, tools (Claude, Canva/Affinity, a checkout and delivery platform the owner picks), ongoing support needed. Prefer formats with no live support at first.
9. **Risks:** legal (no individual financial, legal or tax advice; general education only, with a clear disclaimer), refunds, fit with the channel's tone.

## 6. Validate before building

1. **Offer test:** a one-page description of the product sent to the email list (and a community post), with a waitlist or pre-order link. Write the pass mark before sending, e.g. waitlist ≥ 5% of the list, or pre-orders ≥ 20, or pre-order revenue ≥ the owner's build hours × the hourly value he sets.
2. **Pass:** build the smallest version that delivers the outcome, ship it to the first buyers, collect their results and questions, then improve.
3. **Fail:** reword the problem using new quotes and test once more, or drop it and log why in the ledger. Never build first and hope.

## 7. Opportunity card (every suggestion)

`analytics/opportunities/YYYY-MM-DD-<slug>.md`:

```markdown
# Opportunity — <rung> — <idea in one line>
Trigger: <the numbers that crossed, with source and date>
Evidence: <ledger numbers; audience-voice quotes and counts>
Idea: <what, for whom, how it fits the channel>
Owner time: <hours to set up, hours a month> · Money: <$> · Credits: <n>
First month, realistic: <range> because <arithmetic and assumptions>
Proves it wrong: <the result that means stop>
Smallest next step: <one action the owner can take this week>
Platform rules checked: <page, date> (if any)
Decision: OWNER — DO / LATER / NO
```

Then give the Showrunner one line for the next packet: "Monetization: <rung> reached (<number>). Card: <path>. Suggest: <idea>." Record the card and, later, the owner's decision and results in the ledger.

## 8. Ledger layout (`analytics/monetization.md`)

```markdown
# Monetization ledger — <channel>
## Now (updated YYYY-MM-DD)
Subs · 12-month public watch hours · 90-day Shorts views · 28-day median views/long video · email list size · revenue last 28 d by source
## Rungs
| Rung | Reached (date, numbers) | Card | Owner decision | Status / results |
## Live offers
| Offer | Since | Price | Sales / revenue (28 d) | Refunds | Notes |
## Dropped ideas
| Date | Idea | Why dropped |
```
