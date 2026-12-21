# Autonomous Hunt Watch Targets & Search Seeds

Used by `viral-hunt` for weekly and on-demand discovery across **YouTube (Long-form & Shorts), TikTok, Instagram, and X**. Grow and prune this list as new outlier channels and reliable discovery sources prove themselves.

---

## Track A — Universal Cross-Niche Virality (Pure Mechanics)
Goal: surface extreme structural outliers from **any** niche where pacing, hook framing, storytelling, or psychological packaging—not celebrity fame—drove massive reach.

### YouTube (`ops/yt_outliers.py`)
- Long-form queries (`--mode long --min-ratio 3`):
  - `"how I built" OR "I tried" storytelling`
  - `"why nobody" OR "the real reason" documentary`
  - `"secret behind" OR "hidden physics" OR "breakdown"`
  - `"vs" challenge experiment`
- Shorts queries (`--mode shorts --min-ratio 3`):
  - `"3 things" OR "stop doing" OR "here's why"`
  - `"wait until the end" OR "nobody talks about"`
  - `"before and after" transformation`

### TikTok / Instagram / X (Web Search Seeds)
- **TikTok:** TikTok Creative Center top trending ads & formats, viral TikTok format breakdowns, high-velocity storytelling/POV trends, "TikTok hook format going viral" (current month/year).
- **Instagram:** Viral Reels format teardowns, high-save Carousel structures, Meta/social creative strategy newsletters, Reels audio/pacing trends.
- **X:** High-bookmark X threads (`site:x.com` "bookmark" OR "thread" breakdown), viral native video demos, high-velocity contrarian/data-backed posts, curated viral X post archives.

---

## Track B — Active-Niche Lens
Goal: track outliers specifically adjacent to Robert's active content & creative lanes so skeletons are immediately plug-ready.

### 1. AI Cinema, Commercials & Visual Storytelling
- YouTube / IG / TikTok / X searches:
  - `"AI short film" OR "AI commercial" OR "spec ad"`
  - `"AI filmmaking workflow" OR "AI video breakdown"`
  - `"luxury commercial breakdown" OR "cinematography breakdown"`
  - Viral X AI film/video demo threads (high bookmark/repost velocity)

### 2. Faceless Business History & Documentaries
- YouTube (`--mode long --min-ratio 3`):
  - `"business documentary" OR "corporate rivalry" OR "hostile takeover"`
  - `"how [company] lost" OR "rise and fall of" OR "billion dollar"`
  - `"why [company] failed" OR "the heist" OR "secret empire"`
- Reference outlier channels (check periodically via `yt_outliers.py` or search):
  - MagnatesMedia, ColdFusion, Modern MBA, Business Casual, Company Man, Logically Answered, How Money Works, James Jani, fern, Wendover Productions, PolyMatter.

### 3. AI, Automation & Creator Tech
- YouTube / TikTok / IG / X searches:
  - `"AI agent workflow" OR "AI automation" OR "built with AI"`
  - `"Claude" OR "AI tools" viral demo / workflow breakdown`
  - High-bookmark X demo threads showing visual before/after or "I replaced X workflow with Y"

---

## Pruning Rules
- Add any newly discovered channel/source that produces **2+ transferable 3x+ outliers**.
- Retire targets that haven't produced a transferable outlier in 6 months (move to a `## Retired` section at the bottom with date and reason; never delete).
