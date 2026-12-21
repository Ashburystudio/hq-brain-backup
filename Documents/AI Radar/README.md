# AI Radar — Standalone AI Intelligence, Safe GitHub & Business Scout

Self-contained workspace for **AI Radar**, a solo bot (no teammates, reports only to Robert) that tracks Big Tech releases, safe GitHub AI tools, and practitioner AI communities across **X, Reddit, YouTube, and Instagram**, evaluates everything against your actual stack (`stack/my-stack.md`) to prevent tool bloat, and surfaces concrete AI business & money-making opportunities across any field.

## Folder Map
- `AGENTS.md` — hard safety limits, anti-exec rules, and source-tier discipline
- `BOT_INSTRUCTIONS.md` — full `SOUL.md` instructions for AI Radar
- `.claude/skills/` — `ai-radar-scan`, `github-safety-audit`, `stack-fit-evaluator`, `business-opportunity-radar`, `stack-architect`
- `stack/`
  - `my-stack.md` — your real current tools, subscriptions, and decision rule (edit anytime as your stack evolves)
  - `workflow-gaps.md` — current bottlenecks and priorities so scans target real leverage
- `library/`
  - `watch-sources.md` — Big Tech labs, X/Reddit/YouTube/Instagram communities, and GitHub queries
  - `ledger.md` — master `AR-###` evaluation log
  - `github-vetted.md` — safety-audited GitHub AI tools (`A`–`C` safe/caution; `D`/`F` blocked)
  - `business-opportunities.md` — `BO-###` monetization & business opportunity tracker
  - `stack-blueprints.md` — `SA-###` zero-overlap AI stack blueprints
- `stacks/` — saved capability stack blueprints (`SA-###-<slug>.md`)
- `digests/` — Weekly Deep Digests (`YYYY-Www-digest.md`) & 2x/Week Breaking Pulses (`YYYY-MM-DD-pulse.md`)
- `audits/` — individual GitHub safety & stack audits
- `opportunities/` — detailed AI business & monetization memos
- `templates/` — markdown templates for digests, pulses, audits, opportunities, and stack blueprints
- `ops/` — stdlib Python tools (`gh_radar.py`, `gh_safety_check.py`)
- `_trash/` — retired files (never deleted)

## How to Use AI Radar
1. **Autonomous Cadence:** Runs a **Weekly Deep Digest** plus a **2x/Week Breaking & Safe GitHub Pulse** (via OpenMausBot routines below), or trigger either anytime in chat.
2. **Audit Any Repo Safely:** Paste a GitHub URL or `owner/repo` and ask *"Is this safe and worth adding to my stack?"*
3. **Compare Any New Tool:** Ask *"Should I adopt/switch to [Tool], or keep my current workflow?"*
4. **Hunt Business Plays:** Ask *"What AI automation / productized service / micro-SaaS opportunities are emerging this week?"*
5. **Architect a Zero-Overlap AI Stack:** Ask *"I want to allow AI to be an expert video editor for my content"* (it will ask 3–4 scoping questions first, then design a Lean vs. Pro stack reusing `stack/my-stack.md` with zero overlap).

## Optional GitHub Token
`ops/gh_radar.py` and `ops/gh_safety_check.py` work unauthenticated out of the box (60 GitHub API req/hour). Setting `GITHUB_TOKEN` in your Windows environment raises the limit to 5,000 req/hour (never paste tokens into files or chat).

## OpenMausBot Setup
1. Click **New Bot** in OpenMausBot.
2. Name it **AI Radar**, leave **Section / Department** blank (standalone — not on any team), and select **Claude Sonnet 5.5** (`claude / claude-sonnet-5-5`).
3. Set **Working folder** to: `C:\Users\Bots\Documents\AI Radar`
4. Copy `BOT_INSTRUCTIONS.md` to your clipboard and paste it into `SOUL.md` / Instructions:
   ```powershell
   Get-Content "C:\Users\Bots\Documents\AI Radar\BOT_INSTRUCTIONS.md" -Raw | Set-Clipboard
   ```
5. Enable **Web search** and **Shell / Python** tools.
6. Add two scheduled routines:
   - **Routine 1 — Weekly Deep Digest (e.g., Sundays or Mondays morning):**
     > Run the Weekly Deep Digest following `.claude/skills/ai-radar-scan/SKILL.md`, `github-safety-audit`, `stack-fit-evaluator`, and `business-opportunity-radar`. Start by scanning X first (`site:x.com` via web search per `library/watch-sources.md`), then scan Big Tech & upcoming releases, fast-rising GitHub repos (`py ops/gh_radar.py`, plus X-spotted repos), and secondary communities (`Reddit → YouTube → Instagram`). Safety-audit every recommended repo (`py ops/gh_safety_check.py`), compare every find against `stack/my-stack.md`, save the digest to `digests/`, update `library/`, and summarize top Adopt/Replace verdicts plus 2–3 business opportunities.
   - **Routine 2 — Breaking & Safe GitHub Pulse (2x/week, e.g., Tue & Fri mornings):**
     > Run the Breaking Releases & Safe GitHub Pulse following `.claude/skills/ai-radar-scan/SKILL.md` (Pulse mode). Start by scanning X first (`site:x.com` via web search per `library/watch-sources.md`) for breaking AI/tech moves, top builder workflows, and surging repos; then check major Big Tech releases/announcements, urgent changes affecting `stack/my-stack.md`, and 2–3 surging AI GitHub repos audited via `py ops/gh_safety_check.py`. Save to `digests/` and report only genuine high-signal moves.
