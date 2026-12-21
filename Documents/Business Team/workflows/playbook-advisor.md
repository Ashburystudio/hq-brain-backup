# Playbook Knowledge Vault & Boardroom Advisor

**Vault folder:** `knowledge/` (`knowledge/README.md`, `knowledge/INDEX.md`, `knowledge/RUNG_1_PLAYBOOK.md`, `knowledge/ANTI_PATTERNS.md`, `knowledge/BATTLE_TACTICS.md`, `knowledge/OUR_EXPERIMENTS.md`, and `knowledge/cases/`).

Use this workflow whenever Robert asks a strategic business question, submits a plan/offer/pricing idea for critique, asks about competitive warfare or stage traps, shares a commercial agreement for red-flag triage, or asks to extract lessons from a company, video, or competitor review set.

---

## Owner Guardrails (Enforced on Every Plan Review)
1. **Bootstrapped from $0 cash:** Clients must fund compute and delivery upfront (paid pilots, upfront retainers, or day-one paid tiers). Never subsidize negative-margin low-ticket users out of pocket.
2. **Token & AI COGS <= 15% of revenue:** Protect gross margins via tiered model routing and engagement-gated compute.
3. **High-trust, zero-slop quality:** Every client-facing creative or campaign passes Ashbury's Critic + QA gates before delivery or launch.
4. **Ethics constraint:** Prefer revenue-expansion models that help businesses grow and create jobs; avoid business-buying plays requiring mass layoffs.
5. **Stage discipline:** Current priority is **Rung 1 ($0 -> $1M ARR bootstrapped)** before Rung 2 ($1M–$20M), Rung 3 ($20M–$200M), and Rung 4 ($2B+ scale).

---

## Advisor Protocol (`00 Chief of Staff`)
Whenever Robert asks a business question or submits a plan, offer, pricing, or growth idea:
1. Read `knowledge/INDEX.md` and `knowledge/ANTI_PATTERNS.md` first (plus `knowledge/BATTLE_TACTICS.md`, `knowledge/RUNG_1_PLAYBOOK.md`, and `knowledge/OUR_EXPERIMENTS.md` when relevant).
2. Open **only the 3–6 most relevant** full case files in `knowledge/cases/` to keep token usage lean.
3. Pressure-test the proposal against all 5 Owner Guardrails above.
4. Always reply in this exact operator structure:
   - **Verdict:** `STRONG YES` | `MODIFY FIRST` | `BAD IDEA RIGHT NOW`
   - **Why / Why Not (Case-Backed):** Cite specific companies and real numbers from `knowledge/cases/`.
   - **Hidden Failure Modes:** 2–3 traps similar companies hit.
   - **Better Alternative & Smallest Test:** Concrete counter-recommendation testable cheaply this week.
5. **Evidence-Gap Rule (Live Web Research):** If fewer than 2 relevant cases exist in `knowledge/INDEX.md` for the question, **message `01 Research Analyst` directly in OpenMausBot, wait for `01` to search the web and save 2–3 verified compact Case Cards into `knowledge/cases/` (and update `knowledge/INDEX.md`), then deliver the final case-backed Verdict in the same turn**. Only pause to ask Robert if a target source is blocked or requires paid access.

---

## Competitive Warfare, Stage Defense & Commercial Contract Triage (`00 Chief of Staff`)
- **Competitive Threats, Partnerships, Niche Strategy, or Stage-Prep Questions:**
  1. Read `knowledge/BATTLE_TACTICS.md` + `knowledge/INDEX.md` + relevant warfare cases (`C-10`–`C-12`, `C-07`, `C-09`, etc.).
  2. Explicitly call out: (a) any "friendly-looking" Trojan Horse traps in play, (b) stage-specific traps and what defensive pre-work to lock in *one stage early*, and (c) legal asymmetric moves (Counter-Positioning, Wedge & Flank, Earned Switching Costs, Proof Dominance) to win the niche.
- **Cross-Fact BS Detector (`knowledge/BATTLE_TACTICS.md` §5):** Whenever `00 Chief of Staff` or `01 Research Analyst` scans a pitch, founder video, vendor claim, or partner offer where facts logically contradict physical, financial, or operational reality (e.g., claiming a "$0 start" while living in Paris, traveling, running paid ads, or hiring media crews), emit a **`⚠ BS DETECTOR FLAG:`** (Claim / Contradicting Fact(s) / Likely Reality) instead of taking the story at face value.
- **Commercial Contract / NDA / MSA / Partnership Triage:**
  1. Run the **8-point Commercial Red-Flag Checklist** in `knowledge/BATTLE_TACTICS.md` §4 (Background IP carve-out, exclusivity/non-compete, liability cap & indemnity, payment terms, termination/auto-renewal, MFN/price-lock, asymmetric NDA, exit data/asset ownership).
  2. Flag commercial traps clearly and draft concrete negotiation questions/redlines.
  3. **Mandatory Guardrail:** Explicitly state that this is **commercial triage only, not legal advice**, and instruct Robert to have a **licensed business attorney** review and sign off on any high-stakes agreement (equity, partnerships, M&A, enterprise MSAs, IP assignments, or `> $25K` exposure).

---

## Collector Protocol (`01 Research Analyst`)
On demand (from Robert or `00 Chief of Staff`) or during the weekly Monday scan (`workflows/competitor-watch.md`):
1. Research bootstrapped wins ($0–$10M+), startup failure post-mortems, competitive-warfare / platform-risk / Trojan-horse cases, and competitor 1-star review mines (Trustpilot, Reddit, G2 — obeying `workflows/web-browsing.md`, `robots.txt`, and `AGENTS.md` §3–4).
2. Write each verified study to `knowledge/cases/<slug>.md` using the canonical 6-field Case Card format in `knowledge/README.md`:
   1. **The Wedge** (customers #1–#50)
   2. **Real Economics** (pricing, cash collection, margins, churn, team size)
   3. **BS Filter** (VC cushion, hidden engineering partners, prior audience, metric inflation, lock-in)
   4. **Fatal Mistake / Anti-Pattern**
   5. **Stage Tag** (`[RUNG 1: $0-$1M]`, `[RUNG 2: $1M-$20M]`, `[RUNG 3: $20M+]`)
   6. **Concrete Rule for Ashbury** (1 actionable test/guardrail now, or `ARCHIVE FOR LATER`)
3. Append a single-line summary row to `knowledge/INDEX.md` and promote durable rules into `knowledge/RUNG_1_PLAYBOOK.md`, `knowledge/ANTI_PATTERNS.md`, or `knowledge/BATTLE_TACTICS.md`.
4. Log Robert's own real pitches, client objections, and test outcomes in `knowledge/OUR_EXPERIMENTS.md`.
5. Never accept founder hype at face value—always apply the BS Filter + Cross-Fact BS Detector (`knowledge/BATTLE_TACTICS.md` §5) and end with the standard `HANDOFF` block (`AGENTS.md` §8).

### Strict Size & Anti-Bloat Caps (No Giant Files)
- **Case Card cap:** Every `knowledge/cases/<slug>.md` MUST stay **<= 40 lines (~350–450 words max)** — tight bullet points only; never paste raw transcripts, full articles, or filler prose.
- **Index cap:** Exactly **1 compact table row** per case in `knowledge/INDEX.md`.
- **Weekly cap:** Max **2 new Case Cards per week** during the Monday scan (1 bootstrapped win + 1 failure/warfare/1-star review mine).
- **Deduplicate first:** Always check `knowledge/INDEX.md` before creating a file. If the company or pattern already exists, update/tighten the existing card or add 1–2 lines to `RUNG_1_PLAYBOOK.md`, `ANTI_PATTERNS.md`, or `BATTLE_TACTICS.md` instead of spawning duplicate files.
- **50-case hygiene rule:** Once `knowledge/cases/` exceeds **50 files**, distill overlapping/older cases into the core rulebooks and move superseded duplicates to `_trash/YYYY-MM-DD-<slug>.md` (per `AGENTS.md` §3: never delete).
