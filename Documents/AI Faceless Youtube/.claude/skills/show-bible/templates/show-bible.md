# Show bible — [CHANNEL NAME, set at G0]

Version: 1.0 · Approved at: G0 · Owner: Channel Architect
Sections marked LOCKED were decided by the owner. Sections marked G0 are filled by the Channel Architect and approved at G0.

---

## 1. Positioning (LOCKED)

- **Promise:** Animated stories of how power is built and lost in business: tycoons, dynasties, rivalries and takeovers, with a power map in every episode.
- **Audience:** Curious adults, roughly 18–45, into business, history and strategy. They are smart, not specialists: explain every financial term once, in one plain sentence, the first time it appears.
- **What a viewer leaves with:** one true story told well, a clear understanding of how control worked in it, and a power map they could redraw from memory.
- **Families, never peoples.** Power belongs to named companies, families and individuals acting through documented mechanisms (ownership, board seats, money, control). Never to an ethnic, religious or national group. A nationality may describe where a company is based; it never explains why it won.

## 2. Tone and narrator voice

- **Tone (LOCKED):** a sharp friend who has read the court filings. Curious, dry, confident, never cynical. Drama comes from the facts, not from adjectives.
- **Narrator (G0):** VoiceStudio voice profile id + name, engine `voxcpm2` (licence: Apache-2.0, checked YYYY-MM-DD), speed, delivery note (`--instructions`). Fallback: Higgsfield `elevenlabs_v4_turbo`, voice_id + voice_type + settings (used only when VoiceStudio is unavailable; never mixed within an episode). Audition files: `bible/voice-auditions/`.
- **Voice rules:**
  - Present tense for the story's action ("It's October 2008. Porsche owns..."), past tense for context and outcomes.
  - Short sentences. Average under 16 words; no sentence over 30.
  - Numbers spoken the way people say them: "about 74 percent", "over a thousand euros a share".
  - No second-person advice. Short observations right after the numbers that prove them ("Owning isn't controlling.").
  - Never announce a lesson ("here's what you can learn", "lesson time", "what this means for your business"); no takeaway lists.
- **Pronunciation rules:** every proper noun in a script gets a line in the episode's pronunciation sheet (`09-audio/pronunciation.md`) before recording.

## 3. Banned phrases

Never in narration, titles or descriptions:
- "In a world where", "little did they know", "but here's the thing", "buckle up", "let that sink in"
- "Welcome back to the channel", "don't forget to like and subscribe", "smash that"
- "shocking", "insane", "mind-blowing", "you won't believe"
- "secretly controls", "pulling the strings", "puppet master", "the elite", "cabal", "globalist"
- "allegedly" used as a shield (attribute instead: who claimed what, and how it ended)
- "In this video, we will", "Before we begin", "So, without further ado"
- "the rest is history", "and the rest, as they say"
- "game-changer", "changed everything forever"

## 4. Story structures (LOCKED) — never the same structure twice in a row

| Structure | Spine | Power map arc |
|---|---|---|
| **Heist** | A player sees a hidden opening, builds a position in secret, springs it, and the system reacts. | Quiet accumulation → sudden reveal of control → counter-moves |
| **Rivalry** | Two players fight over the same prize; each move answers the last. | Two clusters → lines shift between them → one cluster absorbs or breaks the other |
| **Dynasty** | A family builds, holds and fights over power across generations. | A tree that grows, splits at succession, and is re-tied or cut |
| **Autopsy** | A powerful company dies; we work back from the body to the fatal decision. | Start at the collapsed map, rewind to the healthy one, mark the cut line |

## 5. Visual system (G0, fill with the style sheet)

- **Style:** graphic-novel illustration, variant [A · Ink noir / B · Painted graphic novel], chosen at the G0 style test.
- **Characters:** original illustrated characters in that graphic-novel style. Faces are simplified but expressive (serious and adult, never cute or chibi), with no realistic skin detail and never a likeness of a real person. Identity is carried by silhouette, hair shape, glasses, clothing and one signature colour.
- **Line and fill:** [ink weight and hatching density for A, or brush texture and edge softness for B], [shadow treatment], [halftone / paper grain on/off].
- **Environments:** cinematic, stylized graphic-novel settings with dramatic light and depth, [perspective style], props reduced to readable silhouettes.
- **Camera language:** slow push-ins for tension, lateral tracks for time passing, locked frames for the board. No handheld shake, no whip pans.
- **Palette:** 6 named colours with hex and role:
  - Background:
  - Ink:
  - Accent (the episode's "hero" highlight):
  - Ownership line:
  - Board-seat line:
  - Money line:
  - Control line:
- **Photoreal shots:** rare (max 3 per episode), never of people, always flagged for disclosure.
- **On-screen text:** font [name], weights [x], max 6 words on screen, placed in the lower third or on the map only.

## 6. Characters (G0, then grows per episode)

One file per recurring character in `bible/characters/<slug>.md` with: real person or company they stand for, role, signature colour, silhouette notes, front/side/3-4 reference image, Higgsfield reference element id, first episode. Real people are drawn only as these characters. Each character also keeps reusable cut-outs (transparent PNGs, 3–6 poses: standing, seated, pointing, arms crossed, walking, shocked) in `bible/characters/<slug>/cutouts/`.

**Archetype cast (for the library):** generic, unnamed figures reused across episodes for everyone who isn't a named player: [e.g. executive A/B, banker, trader, factory worker, journalist, crowd group], each with the same set of cut-out poses in `library/cutouts/`.

## 7. The power map (LOCKED as signature; spec in `shot-design`)

Appears in every episode. Nodes are companies, families, people, funds and regulators. Line types: ownership, board seat, money, control. The map has a numbered state for every story beat. It is rendered by script, not generated, so names and numbers are always exact.

## 8. Episode types (LOCKED)

| Type | What it is | Labelling |
|---|---|---|
| **Evergreen** | A complete, settled story from the past. | None |
| **What actually happened** | Corrects a popular but wrong version of a story. | The myth is stated once, attributed ("Most videos say..."), then corrected with sources. |
| **What if** | A documented story, then a clearly labelled counterfactual. | On-screen "WHAT IF" tag for the whole counterfactual section and a spoken switch: "None of what follows happened." |

## 9. Recurring segments (LOCKED)

- **Cold open** (0:00–0:30): drop into the most dramatic documented moment; deliver the thumbnail's image or promise inside the first 30 seconds.
- **The board** (once, before the halfway point): the power map is laid out in full for the first time and the narrator names who holds what.
- **The move** (the climax): the single decisive move, slowed down step by step on the map. This is usually the wow moment.
- **The last beat** (the last 20 seconds): the story's final turn or final image, closing the main loop. No question to the viewer and no outro. A discussion question goes only in the pinned comment.

## 10. Variation rules

- Same structure never twice in a row; same hook type never twice in a row.
- No two of the last 5 titles share a pattern (e.g. "How X Y'd Z").
- Thumbnail style rotates through the 3 styles in `packaging`; never the same style twice in a row.
- No reused generated shots across episodes except the opening ident and the power-map frame.
- Recurring phrases: the only repeated lines allowed are the segment names. Everything else is written fresh.

## 11. Banned topics

See `legal-and-fairness` section 6. Mirror any additions here.

## 12. Music direction (G0)

- Moods by beat: tension build, reveal, aftermath, lesson.
- Instruments: [palette].
- Banned: vocals under narration, recognisable-genre pastiche of a known song, anything without a license record.
- Music sits 12–18 dB under narration (see `sound-recipe`).
- **Sound kit:** `bible/sound-kit.json` (earshot), rendered to `library/sfx/channel-kit/` — the channel's fixed whoosh, hit, tick, pop, riser and sting, used in every episode and Short. Ambience and realistic effects: `library/sfx/openverse/` (Openverse: CC0, public domain and CC BY only, credits in each library's credits.csv). Placement: Real SFX, from the animation and script cues (`sound-recipe` section 4).

## 13. Production limits (G0)

- **Length:** 11–15 minutes (1,700–2,200 narration words).
- **Cadence:** 1–2 long videos a week, never more; 2–3 Shorts/Reels per video.
- **Credit cap per episode:** [N] credits (arithmetic: [new images × price + new clips × price + 25% retries]). Start at ≤ 800 and lower it as the library grows (target ≤ 500). Production pauses and the Showrunner asks the owner before exceeding it.
- **Motion budget:** new video clips only in the first 60 seconds, the WOW and up to 3 `LIBRARY-ADD` clips per episode; everything else moves in the edit (LAYERED, LIBRARY, MAP, TEXT). See `shot-design` section 1.
- **Disclosure:** About section states the channel is AI-produced.

## 14. Change log

| Date | Section | Old → New | Reason | Approved at |
|---|---|---|---|---|
| | all | v1.0 created | Setup | G0 |
