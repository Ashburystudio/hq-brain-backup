---
name: competitor-watch
description: Weekly competitor scan, YouTube outliers, price tracker, and borrowing patterns (never assets).
---

# Competitor watch

The list is `market/watchlist.md`. The process is `workflows/competitor-watch.md`.

## The rule: borrow the pattern, never the asset
**May borrow:** formats (length, structure, series ideas), hook types, posting cadence, how an offer is packaged (tiers, retainers, onboarding steps), how proof is presented, disclosure wording that works.
**Never borrow:** their footage, frames, scripts, captions, music, voice, likeness, visual identity, brand names, or claims. Don't download their videos to reuse or feed to a generator. Quote under 15 words, once per source, with a link.
**Then the fit filter:** a pattern goes forward if it serves the audience and Ashbury can make it well. The default look (brief §3) is not a filter: fast cuts, hype hooks, bouncing captions or UGC style are fine when a client or a chosen viral skeleton calls for them. Never copy assets, only the pattern. 02 decides which account it suits.

## Weekly scan (01, Monday, 30–45 minutes of tool time)
For each entry, from public sources only:
1. **Website:** new offers, prices, packages, case studies, client logos, guarantees. Compare with last week's scan; report only changes.
2. **YouTube:** run the outlier script (below) on every confirmed handle.
3. **Instagram / TikTok / LinkedIn:** what can be read on public pages: post count, posts this week, follower count if shown, the formats used. If a page won't load or needs a login, write "not readable" and move on. Never log in or create accounts. Robert can paste numbers or screenshots for deeper looks.
4. **Ads:** the Meta Ad Library (public) for active ads: count, formats, what they promise.
5. **Press:** one news search per entry for the week.

Write `market/scans/YYYY-MM-DD.md` from `templates/scan.md`. Changes and outliers only: if nothing changed, one line says so.

## YouTube outlier script
```
python .claude/skills/competitor-watch/scripts/yt_watch.py @handle1 @handle2 [--videos 30] [--min-age-days 3]
```
Needs a YouTube Data API key in the env var `YT_API_KEY` (the YouTube team's key works) or in `%USERPROFILE%\.youtube\api_key.txt`. For each channel it prints subscribers, total videos, the median views of recent uploads, and **outliers**: videos at 2× the channel median or more, at least 3 days old, marked as Short or long. Uses about 3 quota units per channel. It reads only and never prints the key.

## What makes an outlier worth studying
For each outlier, note: the topic, the first 3 seconds (described, not transcribed), the length, the format, the title pattern ("I let my AI clone…" / a number / a question), and what the comments ask for (read, don't copy). Then one line: "The pattern is ___. It would suit [Ashbury / clone / neither] because ___."

## Monthly pattern sheet (02, first Monday)
`market/patterns.md`: the 3–5 patterns seen in two or more scans, each with evidence (scan dates and links), the brand-filter verdict, and at most **two tests** for next month. Tests go into `plans/content-plan.md` as experiments with one metric each. 12 reports the result after 6 posts. A test that wins becomes a series; a test that loses is logged and dropped.

## Lane A vs Lane B
- **Lane A** (clone and avatar businesses): study the offer, the proof, the cadence, and the disclosure. Their audience isn't Ashbury's; their packaging is useful for D-007 later.
- **Lane B** (luxury AI film): study how big agencies present AI work to luxury clients, what they claim, and which brands buy. This is what Ashbury's outreach is measured against.
- **Lane C** (platforms): any change to AI labels, likeness tools, or creator clones goes to 00 the same day if it affects the clone's disclosure.
