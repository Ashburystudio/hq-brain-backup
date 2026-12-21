# Anti-Patterns: Hard "Never Do This" Rules

> Every rule below is backed by real-world financial losses, churn collapses, or customer backlash documented in `cases/`.

---

## AP-01: Subsidizing Low-Ticket AI Compute Without VC Cushion
- **Rule:** Never offer free tiers or \$20–\$50/mo unlimited agent loops at Rung 1 when you have \$0 cash reserves.
- **Evidence:** Polsia's Anthropic API bill hit **~\$1.2M/month** during rapid growth, forcing a \$30M VC round and a risky migration to open-source models on rented GPUs ([cases/polsia.md](cases/polsia.md)). Conversely, Midjourney survived bootstrapped from Month 1 specifically by **refusing a free tier** so paid plans funded GPU burn immediately ([cases/midjourney.md](cases/midjourney.md)).

## AP-02: Building a Thin UI Wrapper Without Workflow or Data Moat
- **Rule:** Never sell generic AI text/image generation packaged in a thin UI. Own the end-to-end operational workflow, brand context, QA, distribution, and conversion data.
- **Evidence:** Jasper AI raised \$125M at a \$1.5B valuation in Oct 2022; **43 days later** OpenAI released ChatGPT for free, triggering massive SMB churn, steep revenue contraction (toward ~\$55M–\$60M), valuation haircuts, and layoffs ([cases/jasper-ai-failure.md](cases/jasper-ai-failure.md)).

## AP-03: AI-Washing, Fake Autonomy, or Inflated Metrics
- **Rule:** Never pretend manual human labor is autonomous AI, and never pad ARR with pass-through spend or circular revenue.
- **Evidence:** Builder.ai reached a \$1.5B valuation pitching "Natasha" AI, then imploded into **Chapter 7 bankruptcy in May–June 2025** after investigations exposed manual offshore coders behind the AI facade and ~300% revenue inflation (~\$220M reported vs. ~\$55M actual) ([cases/builder-ai-collapse.md](cases/builder-ai-collapse.md)).

## AP-04: Dark-Pattern Trial Billing & Hostile Cancellations
- **Rule:** Never require a credit card for a short trial that silently auto-upgrades into \$249–\$1,000+ charges, and never make cancellation or card removal difficult.
- **Evidence:** AdCreative.ai's biggest wave of 1-star Trustpilot and Reddit backlash stems from 7-day card-required trials auto-billing high tiers and friction around canceling/removing cards ([cases/competitor-1star-reviews.md](cases/competitor-1star-reviews.md)).

## AP-05: Unvalidated "AI Slop" & Credit Burn Loops
- **Rule:** Never let agents publish unreviewed generic creative ("AI slop") or burn client/company credits in broken loops without human-readable QA gates.
- **Evidence:** Polsia reviews cite ~50% month-1 churn, credits burned on failed/broken tasks, and "AI startup slot machine" outputs lacking market validation ([cases/polsia.md](cases/polsia.md), [cases/competitor-1star-reviews.md](cases/competitor-1star-reviews.md)).

## AP-06: Selling Custom Meetings & Unbounded Scope
- **Rule:** Never let retainers turn into endless Zoom status calls and 20 simultaneous unprioritized requests.
- **Evidence:** Designjoy sustained \$1.2M–\$2M+ ARR as a solo operator at ~95%+ margins specifically by banning meetings and enforcing **one active task at a time** ([cases/designjoy.md](cases/designjoy.md)).

## AP-07: Raising Dilutive VC Before Proving Retention & Unit Economics
- **Rule:** Do not chase outside investors at Rung 1 to mask weak margins or high churn. Prove profitable client retention first.
- **Evidence:** Mailchimp (\$0 VC -> \$12B Intuit exit), Ahrefs (\$0 VC -> \$100M+ ARR), and Midjourney (\$0 VC -> \$200M–\$500M ARR) proved extreme capital efficiency keeps founder ownership intact ([cases/mailchimp.md](cases/mailchimp.md), [cases/ahrefs.md](cases/ahrefs.md), [cases/midjourney.md](cases/midjourney.md)).

## AP-08: Mass-Layoff Turnarounds Without Mission Alignment
- **Rule:** Avoid acquisition/turnaround plans whose primary profit lever is firing existing human staff. Focus on revenue-expansion systems where growth creates jobs.
- **Evidence:** Owner guardrail ([README.md](README.md)).
