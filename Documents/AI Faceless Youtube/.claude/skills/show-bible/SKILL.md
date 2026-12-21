---
name: show-bible
description: The channel's identity and single source of truth — positioning, tone, visual system, narrator voice, story structures, episode types, recurring segments, variation rules, banned phrases, music, credit cap, length and cadence. Use when writing or changing bible/show-bible.md, or whenever any bot needs a locked channel decision.
---

# Show bible

The bible lives at `bible/show-bible.md` with character sheets in `bible/characters/`. It is the only place channel-level decisions are recorded. Every creative bot reads it before working; QA checks against it. If a skill and the bible disagree on a channel decision, the bible wins. If the bible and `legal-and-fairness` disagree, legal wins.

## Who may change it

- **Channel Architect** owns the file. Nobody else edits it.
- Any change after G0 goes to the owner as an approval packet (`approval-packet` skill) with the exact before/after lines and the lesson or reason behind it. Only after APPROVE does the Architect edit the file and add a change-log line.
- Other bots that think a rule is wrong write a one-line proposal to `bible/proposals.md` (date, bot, rule, proposed change, evidence). The Architect batches them.

## Writing the bible at setup (Channel Architect, before G0)

1. Copy `templates/show-bible.md` (in this skill folder) to `bible/show-bible.md`. Sections marked **LOCKED** are already decided by the owner — keep them word for word.
2. Fill every section marked **G0** by producing real options, not placeholders:
   - **Channel name:** 3–5 options. Each: name, one-line rationale, check that the exact name has no existing YouTube channel or trademark conflict you can find with web search, and that the handle is likely free. Recommend one.
   - **Narrator voice:** 3 auditions in VoiceStudio on the VoxCPM2 engine (commercial-OK; never OmniVoice, which is non-commercial). Design 3 voices from written descriptions that fit the tone (`design_voice`, or Voice Design in the app; never clone a real person), render the same 45-second test paragraph (the cold open of episode 1) with `sound-recipe/scripts/vs_narrate.py`, and save to `bible/voice-auditions/`. Recommend one. Also pick the closest ElevenLabs voice on Higgsfield (`list_voices`) as the fallback and include one fallback audition.
   - **Style test (graphic novel):** with Production, make the same 30-second cold open of episode 1 in two graphic-novel variants: **A · Ink noir** (heavy black inks, hard shadows, cross-hatching, halftone texture, high contrast) and **B · Painted graphic novel** (painterly brushwork, soft dramatic light, visible brush texture, richer colour). Same 8 shots, camera moves, timing, temp narration and music bed; only the style changes. Fictional, generic characters only; no logos. Brief: `bible/style-test/BRIEF.md`. Output: `bible/style-test/variant-A/` and `variant-B/`. The Trend & Competitor Analyst scores both with `virality-testing` (section 1) into `bible/style-test/scorecard.md`.
   - **Character style sheet:** once the owner picks a variant at G0, write the visual system (section 5 of the template) in that variant and generate a style sheet: one neutral character in front, side and three-quarter view, plus one environment sample, using `shot-design` prompts. Save to `bible/characters/_style-sheet.png`.
   - **Palette:** 6 named hex colours with roles (background, ink, accent, power-map ownership/board/money/control lines). Check contrast: ink on background at least 7:1.
   - **Music direction:** 3–4 moods tied to story beats, the instrument palette, and what is banned.
   - **Sound kit:** with Sound, pick the channel's designed sounds (whoosh, hit, tick, pop, riser, sting) as an earshot kit in `bible/sound-kit.json`, render it into `library/sfx/channel-kit/`, fill the Openverse library, and render an audition file for the G0 packet (see `sound-recipe` section 4).
   - **Credit cap:** a per-episode Higgsfield credit cap with the arithmetic shown (estimated shots × average credits per shot, from `estimate_image_cost` / `estimate_video_cost`, plus 25% for retries).
3. Hand the Showrunner a G0 packet. Nothing else in the pipeline starts before G0 is approved.

## Keeping it current

- The Analyst's lessons log (`analytics/lessons-log.md`) is read monthly. A lesson that repeats across 3+ episodes is a candidate bible change.
- The Architect proposes at most 3 changes per packet so the owner can judge each one.
- Every change gets a change-log line: date, section, old → new, reason, approved at (packet name).

## How other bots use it

| Bot | Reads |
|---|---|
| Scout | positioning, banned topics, structures (rotation) |
| Writer, Script Critic | voice, tone, banned phrases, structures, segments, episode types, length |
| Visual Director, Production | visual system, characters, palette, power-map spec, credit cap |
| Sound | narrator voice ID and settings, pronunciation rules, music direction |
| Editor, Edit Critic, Shorts Editor | on-screen text style, palette, pacing, length |
| Packaging Lead | positioning, thumbnail styles, tone |
| QA | everything (it audits against the bible) |

A bot that needs a value the bible doesn't have yet must stop and report the gap to the Showrunner. It never invents a channel-level decision.
