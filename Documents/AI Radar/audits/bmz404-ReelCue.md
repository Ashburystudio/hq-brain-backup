# GitHub Safety & Stack Audit — `bmz404/ReelCue`
- **URL:** https://github.com/bmz404/ReelCue
- **Retrieved:** 2026-12-09 · **Method:** Read-only via `ops/gh_safety_check.py` (never cloned or executed)
- **Safety Grade:** `B`
- **Stack Verdict:** `TEST`

## 1. Repo Snapshot
- **Stars / Forks / Open Issues:** 198 / 29 / 0
- **Created / Last Pushed:** 2026-12-03 / 2026-12-09
- **License:** MIT · **Primary Language:** Python

## 2. Security & Hygiene Findings
- **Pattern scan (README + root manifests):** no high-risk flags, no warnings.
- **Provenance & Maturity:** under a week old; maintainer history not checked.
- **Scope / Agent Hygiene:** SKILL.md opening section read: no injected instructions seen. loop_fetcher.py downloads zips from cdn.mos.musicradar.com and previews from Freesound, URL-checked by regex, and calls subprocess. Other scripts and the .gz catalog not reviewed.
- **Maintenance:** pushed within the last week; issue contents not reviewed.

## 3. Stack Fit
Complements ElevenLabs SFX and DaVinci Fairlight; adds scripted original scoring.

## 4. Safe Next Step
Read scripts/ before running, use an isolated folder and virtual environment, verify sample licences before client use.
