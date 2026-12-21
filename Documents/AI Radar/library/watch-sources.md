# AI Radar Watch Sources

Reference seeds and **Scan Priority Order** for autonomous scans across **X (first)**, Big Tech, GitHub, and secondary communities (**Reddit → YouTube → Instagram**).

---

## 1. Priority #1: X (Twitter) — Front-of-Scan AI & Tech Radar
*(Always scan X first in both Weekly Deep Digest and 2x/Week Pulse. Because direct `x.com` page fetches hit login walls, use **WebSearch (`site:x.com`)** first—never attempt X login or bypasses. Verify claims by following the linked official blog, changelog, or GitHub repo, and run `py ops/gh_safety_check.py` on any X-spotted repo.)*

### Ready-to-Run X WebSearch Playbook
- **Lab, Model & Researcher Drops:**
  - `site:x.com (Anthropic OR "Claude Code" OR Google DeepMind OR Antigravity OR OpenAI OR xAI) (launched OR released OR update OR changelog)`
  - `site:x.com (DeepSeek OR Qwen OR Kimi OR Cursor OR Higgsfield OR ElevenLabs) (new OR release OR model OR pricing)`
- **Practitioner AI Workflows (High-Signal Builders):**
  - `site:x.com ("Claude Code" OR "Antigravity" OR "MCP server" OR "Agent Skills") (workflow OR setup OR tip OR thread)`
  - `site:x.com ("n8n" OR "local llm" OR "ai agent" OR "ai video") (workflow OR pipeline OR production)`
- **X-Spotted GitHub Launches (Pipe Candidates to `ops/gh_safety_check.py`):**
  - `site:x.com "github.com" (mcp OR "claude code" OR agent OR skill OR cli OR video)`
- **Indie AI Business & Monetization Signals:**
  - `site:x.com ("ai agency" OR "micro-saas" OR "productized" OR "MRR") (automation OR workflow OR B2B)`

### Priority X Handles (Add / Edit Anytime)
*(AI Radar runs targeted `site:x.com/<handle>` WebSearch checks across handles listed here. Add any favorite AI researchers, builders, or indie founders below.)*
- **Official Labs & Stack Tools:** `@AnthropicAI`, `@claudeai`, `@GoogleDeepMind`, `@GoogleAI`, `@OpenAI`, `@xai`, `@AIatMeta`, `@cursor_ai`, `@elevenlabsio`, `@higgsfield_ai`
- **AI Builders & Researchers (Robert's Picks):**
  - *(Add `@handle` — short note on what they cover)*

---

## 2. Big Tech & Frontier Labs (Tier 1 Primary Verification & Releases)
- **Google / DeepMind:** Gemini API & app releases, Google Antigravity updates, Veo video models, AI Studio, NotebookLM, Gemini CLI.
- **Anthropic:** Claude models, Claude Code updates, Model Context Protocol (MCP) spec & official servers, Agent Skills standard.
- **OpenAI:** Frontier models, Codex / Agent SDK, Sora, Realtime/Voice, pricing & API shifts.
- **xAI:** Grok models, API/tool updates, X integration shifts.
- **Meta:** Llama open-weights, SAM/video/vision releases, open-source agent tooling.
- **Microsoft / GitHub:** GitHub Copilot / Agentic workflows, VS Code AI, AutoGen / Agent Framework.
- **Coding & Automation Platforms:** Cursor, Windsurf, Replit, Factory/Droid, n8n, Zapier, Make, Hugging Face trending spaces/models.
- **Open-Weight Challengers:** DeepSeek, Qwen, Kimi, Mistral, Kling/Seedance/Runway/Higgsfield/ElevenLabs platform announcements.

---

## 3. Secondary Communities (Ordered: Reddit → YouTube → Instagram)
*(Systematic across all three in Weekly Deep Digest; optional/delta-only in Pulse mode. Remember `AGENTS.md` §2–4: verify claims against Tier 1 docs/GitHub before recommending, and never log in or bypass blocks.)*

1. **Reddit:**
   - `r/LocalLLaMA` (open-source models, local inference, ComfyUI/quantization breakthroughs)
   - `r/ClaudeAI` (Claude Code workflows, skills, MCP servers, prompt/context tricks)
   - `r/OpenAI`, `r/singularity`, `r/ArtificialInteligence` (major launches & capability shifts)
   - `r/AI_Agents`, `r/n8n`, `r/vibecoding` (practical agent architectures & automation stacks)
   - `r/SaaS`, `r/Entrepreneur` (real buyer pain points, B2B AI adoption, monetization signals)
2. **YouTube:**
   - Engineering & practitioner channels demonstrating end-to-end AI coding, MCP, agentic workflows, and business automation with visible outputs (skip clickbait "THIS CHANGES EVERYTHING" hype without demos).
3. **Instagram:**
   - Public AI tool demos, workflow reels/carousels, and AI business breakdowns (if an IG page hits a login wall, mark `not readable` and check cross-posted YouTube/X/blog coverage).

---

## 4. GitHub Discovery Seeds (`ops/gh_radar.py`)
Priority search queries for fast-rising AI utilities (run with `--days 14 --min-stars 100`, or `--days 7` in Pulse mode):
- `"mcp server" OR "model-context-protocol"`
- `"agent skills" OR "claude code" OR "antigravity"`
- `"ai agent" OR "agentic workflow" python OR typescript`
- `"browser automation" OR "research agent" ai`
- `"video" OR "audio" "ai" workflow cli OR mcp`
