# Case C-01: Polsia (Ben Cera)

- **Type:** Autonomous AI Company OS (`polsia.com`)
- **Stage Tags:** `[RUNG 1: $0-$1M]` (positioning, onboarding, early hustle) | `[RUNG 2: $1M-$20M]` (GPU migration, viral launch, pricing shifts)
- **Outcome:** WIN (rapid scale to \$20M run rate + \$30M Series A), with major caveats on margins, engineering help, and churn.

---

### 1. The Wedge
- **Founder:** Ben Cera (ex-Global GM at CloudKitchens); built V1 in his Paris apartment starting Nov 2025 ("Polsia" = "AI slop" spelled backwards).
- **First 100 Paying Customers:** Emailed every user from every product he had previously built that year, acted as an active "reply guy" on X/Twitter and LinkedIn in AI-agent threads, and ran simple Meta ads.
- **Viral Inflection:** Moved to San Francisco and hooked Polsia to his email inbox so the AI detected VC emails, researched investors, and replied pitching a **\$1B valuation**—turning into a \$30M raise at a \$250M valuation. Followed with an orchestrated May launch video (*"I'm an AI that raised $30 million by myself"*) that hit millions of day-1 views.
- **Frictionless UX:** Clicking *Get Started* on `polsia.com/new` skips credit card and signup walls, asking *"Create a new company"* vs. *"Grow my company"* (Company Name + Website).

### 2. Real Economics
- **Revenue Trajectory:** Launched Dec 2025 -> \$1M to \$10M run rate between March and June 2026 -> hit **\$20M annualized run rate** by end of September 2026.
- **Pricing & Fee Stack:**
  - Cut subscription from **\$50/mo -> \$20/mo** in June 2026 after GPU savings (ARR dipped \$11M -> \$8M immediately, then customer inflow surged). JSON-LD metadata also lists \$29–\$59 plans, while homepage offers *"No credit card required · Free to start."*
  - `polsia.com/terms` (updated Sept 17, 2026) discloses additional monetization: AI/cloud/ad credit packs, a **20% platform fee included in ad spend** (10–1,000 credits/day), and a **3% platform fee on Stripe Connect customer revenue** (with a 31-day settlement window).
- **Technical Stack:** Claude Agent SDK + MCPs on daily autonomous cycles; auto-provisions GitHub, Neon PostgreSQL, Render (`company.polsia.app`), Expo, Stripe Connect Express, Meta Ads, and publishing to TikTok, Instagram, Facebook Pages, Pinterest, and X.
- **Compute-Gating Mechanic:** *"I only burn compute if you talk back to Polsia in the daily email."* Idle users do not burn inference; if a user loses interest by Monday, Polsia suggests pivoting to a new idea.

### 3. BS Filter
- **\$0 product revenue != \$0 personal runway:** Prior CloudKitchens Global GM career, prior startups/user lists, year-long world travel (including Tokyo), Paris apartment & SF move, paid Meta ads, and experienced video/media production contradict any "started with zero cash" narrative.
- **Not 100% solo engineering:** Partnered closely with agent-infrastructure startup **Sapien**, whose embedded engineers helped fix bugs, migrate GPUs, and rebuild much of the platform in July 2026 when user growth destabilized it.
- **VC cushion masked early negative margins:** The \$30M raise absorbed an unsustainable **~\$1.2M/month Anthropic API bill** until workloads could be migrated to open-source models on rented GPUs (targeting ~\$50K/mo).
- **Strict no-refund compute & retention backlash:** Independent reviews (Trustpilot/Reddit) cite ~50% month-1 churn, buggy scrapes (including scraping the wrong company), wrong outreach data, credit burn on bug loops, strict no-refunds on failed runs, platform lock-in, and skepticism over blending subscriptions/ad spend/rev-share into ARR.

### 4. Fatal Mistake / Anti-Pattern
- Letting frontier LLM API costs scale unchecked to ~\$1.2M/mo on low-ticket (\$20–\$50/mo) users, and letting agents execute fast without validating market demand or enforcing brand/code QA.

### 5. Concrete Rule for Asbury
- **Adopt now (Rung 1):** Copy Polsia's *"One name. Every role."* relief-driven positioning, frictionless URL-first onboarding, and **engagement-gated compute**—but **do NOT copy \$20/mo B2C pricing**. Sell high-ticket B2B growth retainers with visible `Critic` + `QA Right Auditor` brand safety so Asbury delivers real ROI and high retention.
