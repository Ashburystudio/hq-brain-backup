# Knowledge Vault Rules (`01_Knowledge/CONTEXT.md`)

Read this file when ingesting YouTube notes, course takeaways, or mobile captures, or when linking new ideas to older knowledge.

---

## 1. Ingestion Workflow (`00_inbox/` → `concepts/`)
When Robert drops a YouTube link, transcript, course note, or voice memo into `00_inbox/`:
1. **Check Existing Memory First (Saves Tokens):**
   - Search `../graphify-out/index/*.md` or read `knowledge_map.md` for matching tags/topics from earlier weeks or months.
   - Open only the 1–3 matching concept cards in `concepts/`.
2. **Distill into Atomic Cards (`concepts/`):**
   - Create or update a `<= 40`-line card using `concepts/_TEMPLATE.md` (`YYYY-slug.md` or `<topic-slug>.md`).
   - Add explicit cross-links under `Connected Concepts` so ideas from 6+ months ago stay linked.
   - Add or update one row in `knowledge_map.md`.
3. **Compare Against Current Goals & Workflows:**
   - Check `../00_Cockpit/goals_active.md` and `../02_Registry/ventures_map.md`.
   - If the new insight improves quality, speed, or token/credit efficiency in any venture, write a concrete proposal into `../00_Cockpit/inbox_proposals.md` (proposal-only—never auto-edit venture files).
4. **Archive the Processed Inbox Note:**
   - Move processed raw inbox files to `../_trash/inbox-processed-YYYY-MM-DD/` (or mark `Status: Processed` in the note header if Robert wants to keep the raw text).
5. **Refresh Graph:** Run `py C:\Users\Bots\Documents\HQ\ops\graphify_refresh.py`.

## 2. Hard Rules
- Keep every card in `concepts/` **`<= 40` lines** (same proven discipline as `Game Theory/vault/models/`).
- `lessons_learned.md` is **append-only** (never silently rewrite past rules; supersede with a dated entry if a rule changes).
- Never store copied copyrighted course materials verbatim—distill frameworks, workflows, and actionable principles in your own words with source URL + date.
