---
name: viral-hunt
description: Autonomously discover viral outliers across Instagram, YouTube (Long-form & Shorts), TikTok, and X without waiting for user-supplied videos. Combines Track A (universal cross-niche virality) and Track B (active niches: AI cinema/ads, business history, AI/tech).
---

# Viral Hunt

Run weekly (or on demand) to surface genuine, high-transferability viral outliers across **YouTube (Long-form & Shorts), TikTok, Instagram (Reels & Carousels), and X**.

Read `AGENTS.md` and `library/watch-targets.md` before starting.

## Step 1 — Purge Expired YouTube API Data (Compliance First)
Before any YouTube run, enforce YouTube's 30-day data rule:
```powershell
py ops/yt_purge.py hunts breakdowns --apply
```

## Step 2 — Run Multi-Platform Discovery (Track A + Track B)
Gather candidates across **both** lenses defined in `library/watch-targets.md`:
- **Track A (Universal Cross-Niche):** any niche where the *format/hook/retention structure* drove an extreme outlier.
- **Track B (Active Niches):** AI cinema & commercial ads, faceless business history / documentaries, and AI / creator tech.

### 1. YouTube (Long-form & Shorts)
Run `ops/yt_outliers.py` on priority queries from `library/watch-targets.md` (aim for 4–8 queries per hunt; stay well under the 10,000/day API quota):
```powershell
py ops/yt_outliers.py "<query>" --mode long --min-ratio 3 --max 20 --cache hunts/yt-cache.json
py ops/yt_outliers.py "<query>" --mode shorts --min-ratio 3 --max 20 --cache hunts/yt-cache.json
```
- **3x+** channel median = **Outlier**; **10x+** = **Breakout**.
- Keep the `<!-- yt-api retrieved: YYYY-MM-DD -->` markers intact whenever copying rows into `hunts/` so `yt_purge.py` can clean them after 30 days.
- If `YT_API_KEY` is missing or quota fails, note it honestly and fall back to public web searches for YouTube breakouts.

### 2. TikTok
Using web search (never log in or bypass blocks):
- Search TikTok Creative Center trending formats/ads, current breakout creator roundups, viral TikTok format breakdowns, and high-velocity TikTok URLs in Track A & Track B queries.
- Record public stats visible in search/page metadata with retrieval date; mark missing metrics blank or `est.` if inferred from cited commentary.

### 3. Instagram (Reels & Carousels)
Using web search (never log in or bypass Instagram login walls):
- Search for trending Reels & Carousel formats, viral Reels case studies, Meta/brand ad format roundups, and cross-posted viral Shorts/TikToks breaking out on Instagram.
- If a direct Instagram page hits a login wall, mark `not readable` and gather evidence from public mirrors, creator breakdowns, or ask Robert to drop the clip in `drop/` if he wants frame-level extraction.

### 4. X (Twitter — Threads, Native Video, High-Velocity Posts)
Using web search:
- Hunt viral threads, native video demos, and high-bookmark/high-repost structures (`site:x.com`, viral thread archives, newsletter/creator teardowns, Track A & Track B keywords).
- Record likes, reposts, bookmarks, replies, and views when publicly shown, with retrieval date.

#### X posts (every hunt)
Also find 5-10 recent high-performing **text posts** on X in two lanes: (a) business lessons, business stories, quotes and history; (b) AI and AI filmmaking. Use public pages and search results only; never log in.
For each: link, author size, the public numbers with retrieval date, opener pattern, why it spread (labeled hypothesis) and a `[SLOT]` version. Never copy wording.
Write the current set to `hunts/x-latest.md` (replace it each hunt). If X cannot be read, say so there instead of guessing.

## Step 3 — Outlier Qualification & Transferability Gate
Do **not** pick hits just because a huge account got normal views. Qualify candidates on two filters:
1. **Outlier Proof:**
   - YouTube: ≥ 3x channel median (≥ 10x preferred).
   - IG / TikTok / X: strong views/bookmarks/shares relative to account size (or documented breakout velocity in public coverage).
2. **Transferability Filter (1–5):**
   - **Reject** hits driven purely by celebrity gossip, breaking news luck, existing massive fame, or unrepeatable stunts.
   - **Keep** hits driven by a *reproducible structural choice* (hook framing, visual disruption, pacing, story spine, format packaging, or psychological trigger).

Select the **top 3–5 highest-transferability hits** (ideally spanning at least 2–3 platforms and both Track A & Track B).

## Step 4 — Deconstruct & Update Skeleton Library
For each selected hit:
1. Run `viral-deconstruction` to create `breakdowns/YYYY-MM-DD-<platform>-<slug>/breakdown.md`.
2. Run `skeleton-engine` to either extract a new `skeletons/VS-###-<slug>.md` or link & validate an existing skeleton in `library/skeletons.md`.
3. Add new fill-in-the-blank openers to `library/hooks.md` and update `library/pattern-trends.md` if a cross-platform shift appears across 2+ hunts.

## Step 5 — Write Hunt Report & Log
1. Write `hunts/YYYY-Www-hunt.md` (or `hunts/YYYY-MM-DD-hunt.md` for ad-hoc hunts) using `templates/weekly-hunt-template.md`.
2. Append one line to `log.md`.
3. Present Robert with a crisp executive summary: top hits found, why they broke out, new/reinforced `VS-###` skeletons, and 2–3 ready-to-use plug-in ideas.
