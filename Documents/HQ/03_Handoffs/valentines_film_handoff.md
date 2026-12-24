# Handoff: Valentine's Personalized Film (`G-001c`)

- **Last Model & Timestamp:** Claude Opus 5.6 · 2026-12-23
- **Active Venture / Folder:** HQ for the plan; films are made in `C:\Users\Bots\Documents\Content Factory\productions\standalone\`. Keep separate from Ashbury Studios.
- **Phase / Gate:** Films passed (3 good in a row, 2026-12-23). Now building the year-round shop.

## The idea in short
Sell 60-second personalized storybook love films for Valentine's Day (Sunday 2027-02-14). The customer answers questions and uploads photos, sees a free poster, pays about $49, approves the script and characters, then gets the film. Modelled on @joshiii999, who reported $494,420 in sales doing this for Christmas at `unser-weihnachtsfilm.de`.

## Read in this order
1. This file.
2. `00_Cockpit/valentines_film_plan.md`: 8 dated steps, pass marks, budget, order limits.
3. `C:\Users\Bots\Documents\Content Factory\productions\standalone\christmas_gift_test\FILM_TEMPLATE.md`: order questions, 12-scene structure, results and lessons (section 6).
4. `01_Knowledge/concepts/seasonal-gift-movie-meta-ads-playbook.md`: ad rules and his store. Only needed from step 3 on.

The original ad-playbook screenshots are not needed; their rules are in item 4.

## 1. Completed
- **Films 2 and 3 (2026-12-23), made with no help from Robert:** `valentine_theo_naomi\theo_naomi_the_wrong_dryer.mp4` (73s, about 167 credits) and `valentine_daniel_grace\daniel_grace_stuck_at_the_top.mp4` (69s, about 166 credits). Invented couples and pets, safe to show publicly. Both together took 21 minutes; 0 clips and 8 stills redone. Robert passed both on 2026-12-23.
- **Film 4 (2026-12-23), first 3-minute film:** `mothers_day_rosa\rosa_four_in_the_morning.mp4`, 3:00, 30 scenes (20 animated, 10 moving paintings), about 300 credits. Invented family with a child; safe to show. Automatic checks pass; Robert passed it on 2026-12-23.
- **Critic:** `gift_film_kit\critic.py`. Blind test: 9 of 9 broken clips caught, 0 good clips failed, judged by the same agent that made the film. The unattended judging step needs the `anthropic` package and an API key and has never run. Repaints and retries are still started by an agent.
- **Shop page:** 16 occasion covers with different casts and pets, new "Who is it for?" grid, children allowed with a guardian's permission, hidden review section (`?demo` shows the layout).
- **Plan page (private):** https://claude.ai/artifact/XcxHgqjtPvMhPA7MpsSfoT covers the offer, upsells, survey, money, dates and 2027 seasons.
- **Shop, local test version:** `gift_film_shop\README.md` in the same folder. Changes theme by date; quiz works; payments, uploads and emails are not connected.
- **Production kit:** `gift_film_kit\README.md` in the same folder as the films. Use it for every new film.
- Christmas film for Robert and Kaye: 69 seconds, approved as final 2026-12-23. This is good film 1 of the 3 in a row wanted before selling. File: `christmas_gift_test\robert_kaye_christmas_final.mp4`.
- Real numbers: about 240 credits with all tests and retakes; 4 of 12 scenes redone; made in one day. Robert's hands-on time was NOT measured.
- His change policy (store and Trustpilot, 2026-12-23): script and first images approved before the film; free fixes, then refund, within 14 days. Some reviewers said faces were not personal enough.

## 2. Locked decisions (Robert's)
- No selling until quality is reliable.
- Painted storybook style with soft ink outlines, not 3D.
- Narration only. The voice "Arthur" was "good enough" for the Christmas film.
- Lines must be personal. He rejected generic comparisons ("every great love...") and plain description ("One tall table. Two stools.").
- Personal seed money: $1,000 at most (`G-001`). Only Robert changes ad budgets.
- **Sell all year (2026-12-23):** launch as soon as ready, change the site theme each season. Easter, Halloween and Thanksgiving are open but get no ads.
- **Ads (2026-12-23):** sales pay for ads, with no fixed total, as long as they make a profit. Claude's proposed floor, not yet confirmed: $10 profit per order, 14 days of ads and credits in the bank, 95% on time.
- 240 credits per film was the cap for films 2 and 3. Agree a cap before generating anything new.

## Proposed, NOT yet approved
$49 Story and $79 Keepsake prices, one free round of up to 2 scene changes, all dates in the plan.

## 3. How to make the next film
Follow `C:\Users\Bots\Documents\Content Factory\productions\standalone\gift_film_kit\README.md`.

- **Goal (2026-12-23):** $500,000 profit on about $250,000 of ads, long term. Needs about 9,100 orders at a $99 average.
- **Name:** Robert likes "Painted Story Films". Trademark and county searches still to do; paintedstoryfilms.com had no registration on 2026-12-23.
- **Proposed by Claude, not confirmed:** open with the painted style only, test oil painting next; no named-studio styles; no photos of Illinois residents at launch.
- **Rival:** couple.video, from $49.90, 1:30 to 3 min, about an hour. Also sells extras and a bundle. Our test page now has the same kinds of sections in our own words and art.
- **Law and security:** `gift_film_shop\LAW_AND_SECURITY.md`. No schedule or scanner is set up yet.

- **Fully passive (Robert, 2026-12-23):** no employees and no person checking each film. Software checks, customer approves faces and script, failed films refund themselves. Rules: plan page, "Growth".
- **Offer (Robert asked for this shape; prices are Claude's):** 1:30 $49, 2:00 $62, 3:00 $85. Song $24, book $14, letter $9, audio story $12, bundle of the first three $39. Free poster and faces before paying. 7-day refund, no questions. Replaces Story/Keepsake/Rush.
- **Children (Robert, 2026-12-23):** allowed when the parent or legal guardian orders and gives permission. Lawyer and Higgsfield still to confirm.
- **Reviews (Robert wants a section, as near 5 stars as possible):** same neutral request to every customer on day 2, no reward. Wording in `gift_film_shop\README.md`. Robert opens the Trustpilot account.
- **Casting (Robert, 2026-12-23):** people across the page must reflect all customers, not lean on one group. No couple twice in one section.
- **Never fake** customer posts or "Featured on". Both stay hidden until real.

## 4. Exact next step
0. Unattended orders: `gift_film_kit\order.py` is built and passes its tests with stand-ins (2026-12-23); details in the kit README. Pictures and clips use Runware (Robert, 2026-12-23), not fal.ai. Robert opens Claude Console (own workspace, $50 monthly limit), Runware ($20 minimum, balance never expires) and ElevenLabs Starter accounts and saves the keys himself, never in chat. Then the agent installs `anthropic` (ask first), finds the Arthur voice, and makes one painting to compare with our films (ask first, under $1). No more test films (Robert). Higgsfield account can't run unattended and its API lacks our pictures and voice.
1. Robert confirms the name after the trademark search, buys the web address, then files the San Diego County name, applies for the Vista license, and opens Stripe and Meta accounts by Jan 6. Steps and costs: plan page, "Business setup".
2. Agent: connect the shop to checkout, private photo storage, free poster and approval emails; make season pictures (agree a credit cap first).
3. First 5 to 10 paying customers from people Robert knows. Watch blurry photos and no-pet orders there.
4. Open the shop when a $1 test order works. No ads until the plan's gates pass.
5. LLC after Valentine's, before Mother's Day ads. Accountant confirms.

## Watch out
- Robert's and Kaye's photos, film and characters are private: never use them in ads, samples or a public page without both people's OK.
- The Zephyr contest film is due 2026-12-28 and comes first (`03_Handoffs/active_batons.md`).
- The January client (`G-001b`) still matters: the middle estimate for Valentine's films is about $4,500 profit, not $10,000.
- Scale, ad-cost and checking-time figures in the plan are estimates.
