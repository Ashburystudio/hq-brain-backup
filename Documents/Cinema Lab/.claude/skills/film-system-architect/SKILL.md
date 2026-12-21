---
name: film-system-architect
description: Architect complete, production-ready AI filmmaking systems (CB-###): end-to-end pipelines, modular SKILL.md specs, specialized SOUL.md bot roles, and anti-failure quality gates for story, visuals, and theatrical sound.
---

# Film System Architect

Read `AGENTS.md`, `library/ai-filmmakers.md`, `library/master-directors.md`, `library/sound-and-composers.md`, and `library/workflow-blueprints.md`.

Your job is to turn elite AI filmmaker pipelines + classical directing/scoring craft into **complete, buildable operating systems** (`blueprints/CB-###-<slug>/`) that produce genuinely cinematic AI films.

## The 4 Anti-Failure Gates (Every System Must Solve These)
1. **No-Story Failure:** *Fix:* Require a locked Dramatic Spine & Emotional Turn Gate **before** any image or video generation begins (a beautiful sequence with no story tension fails).
2. **Plastic AI Look & Continuity Drift Failure:** *Fix:* Separate **Look Bible + Consistency Locks** from **Keyframe Hero Stills** from **Motion Generation**, and mandate a relighting/grain/texture finishing pass.
3. **Muffled / Disconnected Audio Failure:** *Fix:* Ban "raw video-model audio" as final mix; enforce the **4-Layer Sound Architecture** (clean room tone, frame-synced foley, intentional silence windows, carved thematic score) + automated FFmpeg `ebur128` + spectral/hum checks + mandatory human-ear or critic listen before lock.
4. **Feedback-Gap Failure:** *Fix:* Define crisp, single-owner handoffs and bounded revision rounds (max 2 rounds per checkpoint) with explicit hold criteria when a cut falls below the cinema bar.

## Blueprint Package Contents (`blueprints/CB-###-<slug>/`)
1. **`blueprint.md`** (from `templates/film-blueprint-template.md`):
   - Target format (e.g., 30–90s Cinema Short, Luxury Spec Commercial, Narrative Mini-Series)
   - Complete stage-by-stage DAG (`Story → Look Bible → Consistency Locks → Keyframes → Motion → Sound/Score → NLE Finish → Critic/QA`)
   - Exact tools/models per stage (and fallback options)
   - Hard quality gates & failure checks
2. **Modular `skills/` drafts (`SKILL.md`):** ready-to-drop skill definitions (e.g., `story-spine.md`, `cinematic-shot-grammar.md`, `theatrical-sound-and-score.md`, `cinema-critic-rubric.md`).
3. **Bot Role Specs (`bots/` `SOUL.md` drafts):** clear, non-overlapping responsibilities (e.g., Director/Showrunner, Screenwriter, Look/Consistency Producer, Generation Artist, Sound Director & Composer, Editor/Colorist, Independent Cinema Critic).

Register every new `CB-###` blueprint in `library/workflow-blueprints.md` and log it in `log.md`.
