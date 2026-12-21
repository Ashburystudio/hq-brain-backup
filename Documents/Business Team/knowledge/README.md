# Asbury Playbook & Anti-Pattern Knowledge Vault

**Location:** `C:\Users\Bots\Documents\Business Team\knowledge\`  
**Purpose:** Shared, stage-filtered operating memory for the Business Team so strategy advice, pricing, client offers, competitive defense, and growth experiments are backed by real case studies—not generic AI advice or survivor-biased hype.

---

## Core Vault Files
- `INDEX.md` — Compact directory of every Case Card in `cases/`.
- `RUNG_1_PLAYBOOK.md` — Bootstrapped `$0 -> $1M` ARR operating rules.
- `ANTI_PATTERNS.md` — Hard "Never Do This" failure rules.
- `BATTLE_TACTICS.md` — Competitive warfare, "friendly-looking" Trojan horse traps, stage-by-stage defensive prep, asymmetric niche offense, and 8-point commercial contract red-flag triage.
- `OUR_EXPERIMENTS.md` — Log of Ashbury's real pitches, client objections, and test outcomes.

---

## Owner Guardrails (Always Enforce During Plan Reviews)
1. **Bootstrapped from \$0 cash:** Clients must fund compute and delivery upfront (paid pilots, upfront retainers, or day-one paid tiers). Never subsidize negative-margin low-ticket users out of pocket.
2. **Token & AI COGS <= 15% of client revenue:** Protect gross margins from Day 1 via tiered model routing and engagement-gated compute.
3. **High-trust, zero-slop quality:** Leverage Asbury Studios' `Critic` + `QA Right Auditor` pipeline before anything ships to a client or ad account.
4. **Ethics & jobs constraint:** Prefer growth models (e.g., Autonomous Growth OS for SMBs) that expand client revenue and create jobs. Avoid business-buying plays that depend on mass layoffs.
5. **Stage discipline (current priority = Rung 1):**
   - **`[RUNG 1: $0-$1M]`** — Bootstrapped cash-flow offers, clients #1–#50, high retention, upfront revenue. **(ACT NOW)**
   - **`[RUNG 2: $1M-$20M]`** — Self-serve/productized OS, GPU/model cost engineering, viral distribution. **(PREPARE ONLY WHEN RUNG 1 WORKS)**
   - **`[RUNG 3: $20M+]`** — Closed-loop attribution data moat, take-rate pricing, platform ecosystem. **(ARCHIVE FOR LATER)**
   - **`[RUNG 4: $2B+]`** — Compounding data/revenue infrastructure or ethical holding-company scale.

---

## Team Roles
- **`Chief of Staff` (Boardroom Advisor, Plan Critic & Warfare Strategist):** Stress-tests Robert's business plans, offers, pricing, competitive threats, stage readiness, and commercial contract red flags against the vault and Owner Guardrails.
- **`Research Analyst` (Playbook Collector & BS-Filter):** Researches bootstrapped wins, failure post-mortems, competitive warfare cases, and competitor 1-star review mines; authors compact Case Cards; maintains `INDEX.md`, `RUNG_1_PLAYBOOK.md`, `ANTI_PATTERNS.md`, and `BATTLE_TACTICS.md`.

---

## Two-Tier Retrieval Protocol (Keep Token Costs Low)
When reviewing a plan or answering a business question, **`Chief of Staff` MUST:**
1. Read `INDEX.md` and `ANTI_PATTERNS.md` first (plus `BATTLE_TACTICS.md` for competitive threats, partnerships, stage defense, niche positioning, or contract red flags; and `RUNG_1_PLAYBOOK.md` / `OUR_EXPERIMENTS.md` when relevant).
2. Open **only the 3–6 most relevant** full case files in `cases/`.
3. Check the Owner Guardrails above.
4. If fewer than 2 relevant cases exist in `INDEX.md`, **message `01 Research Analyst` directly in OpenMausBot, wait for `01` to search the web and save 2–3 verified compact Case Cards into `cases/` (and update `INDEX.md`), then deliver the final case-backed Verdict in the same turn**.

---

## Size & Anti-Bloat Rules (No Giant Files)
1. **Case Card cap:** Keep every `cases/<slug>.md` **<= 40 lines (~350–450 words max)** using tight bullets—never paste raw transcripts or full articles.
2. **1-line index rows:** Exactly 1 compact row per case in `INDEX.md`.
3. **Weekly cap:** Pull at most **2 new Case Cards per week** during the Monday scan (1 bootstrapped win + 1 failure/warfare/1-star review mine).
4. **Deduplicate first:** Check `INDEX.md` before creating a new file; update/tighten existing cards or rulebooks instead of creating duplicates.
5. **50-case hygiene rule:** Above 50 files in `cases/`, distill overlapping cases into the core rulebooks and move superseded files to `_trash/YYYY-MM-DD-<slug>.md`.

---

## Canonical 6-Field Case Card Template
Every new file in `cases/<slug>.md` MUST follow this exact structure (<= 40 lines):

1. **The Wedge:** How they got customers #1–#50 with minimal spend.
2. **Real Economics:** Pricing, cash collection, margins, churn, and team size.
3. **BS Filter:** What public interviews omit (VC cushion, hidden engineering partners, prior audience, lock-in, inflation).
4. **Fatal Mistake / Anti-Pattern:** What nearly killed them or killed competitors.
5. **Stage Tag:** `[RUNG 1: $0-$1M]`, `[RUNG 2: $1M-$20M]`, and/or `[RUNG 3: $20M+]`.
6. **Concrete Rule for Asbury:** 1 actionable test/guardrail for right now, or `ARCHIVE FOR LATER`.
