# Skills Master Index (`02_Registry/skills_master_index.md`)

**Source of Truth:** `C:\Users\Bots\Documents\HQ\04_Skills_Master\` (manifest: `04_Skills_Master/skills_manifest.json`)  
**Sync Tool:** `py C:\Users\Bots\Documents\HQ\ops\sync_shared_skills.py --check | --apply | --add`

---

## 1. Sync Tiers (88 Total Distinct Skills Across PC)

| Tier | Count | Managed By | Rule |
|---|---:|---|---|
| **Shared Multi-Target Skills** | 15 | `HQ/ops/sync_shared_skills.py` | Edit ONLY in `HQ/04_Skills_Master/<skill>/`, then run `--apply` to sync plugins + Ashbury + YouTube |
| **Global Single-Target Skills** | 12 | `HQ/ops/sync_shared_skills.py` | Mirrored in `04_Skills_Master/` (includes `ffmpeg-skill` and `visual-qa-ratchet`) so all global Antigravity skills can be edited & backed up from one place |
| **Ashbury Relay-Managed** | 4 | `Business Team/ops/relay.py` | `ashbury-brand`, `research-and-sources`, `social-content`, `studio-ops` (Business Team is master → relayed to Ashbury) |
| **Venture / Layout-Separate** | 3 | Local venture folders | `competitor-watch` (Business vs YouTube), `shot-design` (Ashbury vs YouTube), and YouTube's root-layout `ffmpeg-skill` (kept separate from plugin `_plugin/` layout) |
| **Media-Heavy Local Skill** | 1 | `~/.claude/skills/real-sfx` | Contains 936 `.mp3` files (kept out of OneDrive `04_Skills_Master`; its `.py`/`.md`/`.json` files are still backed up by `backup_brain.py`) |
| **Venture/Lab-Only Skills** | 53 | Respective venture/lab `.claude/skills/` | `AI Faceless Youtube` (20), `Ashbury Studios` (12), `AI Radar` (5), `Business Team` (4), `Cinema Lab` (3), `Viral Lab` (3), plus `ponytail` plugin skills (6) |

## 2. How to Add a New Shared or Global Skill
1. Create or copy the skill folder into `HQ\04_Skills_Master\<new-skill>\` (with `SKILL.md`).
2. Register its target paths:
   ```powershell
   py C:\Users\Bots\Documents\HQ\ops\sync_shared_skills.py --add <new-skill> --targets "C:\Users\Bots\.gemini\config\plugins\ashbury-studio-skills\skills\<new-skill>"
   ```
3. Run `--apply` and `--check` to verify all targets match.
