# Show bible — Moat & Dagger

Version: 1.4 · Approved at: G0 (2026-11-19); G0 open items locked 2026-11-19 · Owner: Channel Architect
Sections marked LOCKED were decided by the owner. Sections marked G0 are filled by the Channel Architect and approved at G0.
All G0 items are locked as of 2026-11-19. One owner listening check is still pending before episode 1 (music sample beds in section 12); until it's done, the part it covers is not final. The narration pace test is closed (section 2: pace 1.0).

- **Channel:** Moat & Dagger · handle `@moatanddagger` (YouTube and Instagram, claimed by the owner)
- **Tagline (draft):** "How business power is won, stolen and defended."
- **Story first** (owner rule, 2026-11-22): every episode tells a story the viewer wants to hear the end of: one protagonist who wants something and meets opposition, the key moments told as scenes, explanation only when the story makes the viewer want it. It must never read as a briefing of statements and numbers. See the `story-craft` skill.
- **Every episode is educational throughout, inside the story** (owner tone rule, 2026-11-19): it explains how control actually works (ownership thresholds, voting vs. non-voting shares, blocking minorities, who holds what). Short observations ("Owning isn't controlling.") are encouraged right after the numbers that prove them. Never announce a lesson ("here's what you can learn", "lesson time", "what this means for your business"), no takeaway lists, no second-person advice. This replaces the earlier "defence lesson for smaller businesses" rule.
- **Number rule (owner, 2026-11-19):** every number in a script carries a fact ID, and QA confirms each figure appears in its saved source file; before G2 the 5 headline numbers are listed with their source files for the owner's spot-check.

---

## 1. Positioning (LOCKED)

- **Promise:** Animated stories of how power is built and lost in business: tycoons, dynasties, rivalries and takeovers, with a power map in every episode.
- **Audience:** Curious adults, roughly 18–45, into business, history and strategy. They are smart, not specialists: explain every financial term once, in one plain sentence, the first time it appears.
- **What a viewer leaves with:** one true story told well, a clear understanding of how control worked in it, and a power map they could redraw from memory.
- **Families, never peoples.** Power belongs to named companies, families and individuals acting through documented mechanisms (ownership, board seats, money, control). Never to an ethnic, religious or national group. A nationality may describe where a company is based; it never explains why it won.

## 2. Tone and narrator voice

- **Tone (LOCKED):** a sharp friend who has read the court filings. Curious, dry, confident, never cynical. Drama comes from the facts, not from adjectives.
- **Narrator (G0, locked 2026-11-19):** **G1 "Deep British narrator"**, ElevenLabs Voice Design voice in the channel's own account, voice id `AWg8RoYjE6H0HAhqv6kA`, model `eleven_v4_turbo`, stability 0.5, similarity 0.75, style 0, speed 1.0. Delivery: calm, low, unhurried; dry rather than theatrical; no "trailer voice".
  - **Backup:** **G4 "Calm storyteller US"**, voice id `1UGUz9RkNRzfGd6pbpT7`, same model and settings. Used only if G1 is unavailable; **never mixed within an episode** (a whole episode is re-recorded in one voice).
  - Both voices were designed in our own account (not shared library voices), so they can't be withdrawn by a third party. No real person was cloned.
  - Account: ElevenLabs `creator` plan (paid, active as of 2026-11-18). Commercial-use terms of the plan: read 2026-11-19 (`bible/legal-notes-elevenlabs.md`; see Open risks for what stays unverified).
  - Offline emergency fallback only: VoiceStudio VoxCPM2 (Apache-2.0); never OmniVoice (non-commercial). Not auditioned; needs an owner OK before first use.
  - Audition files: `bible/voice-auditions/round-2/matched/G1.mp3`, `G4.mp3` (key and measurements in the same folder).
  - **Narration pace (LOCKED, owner decision 2026-11-19):** native pace **1.0**; no post-process stretch (no ffmpeg atempo slowdown) on narration. Pace test: blind test, owner picked P-A (1.0) over the 0.92 stretch. Narration is generated at speed 1.0 for every episode.
- **Voice rules:**
  - Present tense for the story's action ("It's October 2008. Porsche owns..."), past tense for context and outcomes.
  - Short sentences. Average under 16 words; no sentence over 30.
  - Numbers spoken the way people say them: "about 74 percent", "over a thousand euros a share".
  - No second-person advice (never "you should", "if you run a business"). Short observations right after the numbers that prove them are encouraged ("Owning isn't controlling.").
  - Never announce a lesson: no "here's what you can learn", "lesson time", "what this means for your business", "the lesson", "here's what this teaches"; no takeaway lists.
  - **Dry wit:** allowed in narration in small doses (an understated line, never a joke at a real person's expense), under the same limits as the visual deadpan beats (section 5): never during deaths, injuries, layoffs, people losing savings, allegations or court outcomes.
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

## 5. Visual system (G0, locked 2026-11-19: Style I · Noir round-heads)

- **Style:** graphic-novel illustration, **Style I · Noir round-heads** (owner's pick at G0; an ink-noir world whose people have perfectly round, simple heads). Chosen over A · Ink noir (scored 45/50) for distinctiveness; I scored 39/50 and showed no halftone shimmer in the motion test. Reference images: `bible/style-test/lock-test/I/sheet.png`, `shot-1.png`, `exec-cutout-2k.png`; motion: `lock-test/I/motion-test-v2-slow.mp4`.
- **Characters:** original illustrated characters in that graphic-novel style. Faces are simplified but expressive (serious and adult, never cute or chibi), with no realistic skin detail and never a likeness of a real person. Identity is carried by silhouette, hair shape, glasses, clothing and one signature colour.
- **The face rule (Style I):** perfectly round smooth head, no nose, no nostrils, no hair beyond a simple cap shape, two dot eyes or round glasses with dot pupils; emotion only from thick ink eyebrows and a one-line mouth. Six expressions: calm, angry, shocked, smug, worried, laughing (the face-rule sheet). Every prompt with people ends with: "round smooth heads, no nose, no nostrils, no hair strands, no realistic faces".
- **Depth tiers (never mixed in one figure):**
  - Foreground and mid-ground people: the full face rule, lit with full noir light. A mid-ground figure is never faceless.
  - Far-background people: solid ink silhouettes with perfectly round heads and no features at all.
- **Noir light on simple heads:** the head shape stays simple but is lit like a film-noir close-up: hard key light, half the head in deep shadow, rim light, venetian-blind shadow bars, smoke haze, reflections in round glasses. Light and shadow on heads are encouraged; features never are. Prompt addition for every shot with people: "the round smooth head is lit dramatically like a film-noir close-up (hard key light, half in shadow, rim light), while clothing and surroundings are richly detailed and serious".
- **Line and fill:** heavy black ink outlines with confident variable weight; dense cross-hatching in shadows and on fabric, none on faces; hard-edged shadow shapes (no soft airbrush); fine halftone texture and light paper grain ON, kept fine enough not to shimmer under a push-in (motion test v2 passed).
- **Environments:** cinematic, stylized graphic-novel settings with dramatic light and depth, low-angle and one-point perspective with deep shadow pools, props reduced to readable silhouettes. Everything that isn't a head is richly detailed noir: tailored suits, pinstripes, cufflinks, wristwatches, rain on windows, smoke, ledger pages, wood-panelled boardrooms. The more serious the world, the funnier the round heads.
- **Deadpan humour (deadpan, never overplayed):** nobody is in on the joke; characters, narration and music play it straight. No cartoon reactions, sweat drops, slapstick or comedy sound effects. 2–4 `DEADPAN` beats per episode (a held 1–2 s longer close-up on a round head during a dead-serious line, or a lavish noir reveal containing a very round man), never two in a row, at least 2 minutes apart, never on serious-harm moments (deaths, injuries, layoffs, people losing savings, allegations, court outcomes). Every real person gets the same round-head design, so the look never singles anyone out or suggests they're foolish.
- **Crowds are built, not generated:** any crowd over 5 people is a LAYERED shot: a plate with no people (or far-background silhouettes only) plus approved round-head cut-outs from `library/cutouts/` at different depths and sizes, flipped for variety. A crowd kit of 8–12 approved cut-outs is built once (traders, executives, workers; standing, arms up, phone, pointing, head in hands, walking).
- **References every time:** every generation with people uses at least two references: the character's (or archetype's) sheet plus the face-rule sheet.
- **Face-rule check (Production, before G3):** every keyframe with people is checked; zero tier-rule breaks is the only pass. Fix with an image edit ("remove the nose from the second figure from the left; make the head a smooth round shape; keep everything else identical"), max 2 fix passes, then a retry. Logged as `status: fixed`.
- **Compositing:** cut-outs are relit and shadowed to match their plate per `edit-and-finish` section 0 (the motion test showed a pasted-on look; unproven until the first real LAYERED shot).
- **Generated text:** no shot with model-generated lettering enters the library or an episode (test shot-3 is test-only). All words on screen come from the edit.
- **Camera language:** slow push-ins for tension, lateral tracks for time passing, locked frames for the board. No handheld shake, no whip pans.
- **Palette "Moat and blood"** (6 colours, locked 2026-11-19). Contrast measured 2026-11-19 (WCAG formula, `ops/scratch/contrast.py`):

  | Name | Hex | Role | Contrast on ink | Text allowed? |
  |---|---|---|---|---|
  | Ink | `#14110F` | **Background** of the edit, cards and power map; also all outlines in the art | — | — |
  | Parchment | `#F2E8D5` | **Ink/text colour** on ink background; **ownership line** | 15.5:1 | Yes |
  | Brass | `#C9A227` | **Accent text** (numbers, the hero highlight label); **board-seat line** | 7.8:1 | Yes (on ink only; 2.0:1 on parchment, never there) |
  | Oxblood | `#A3262A` | **Accent shape**: the episode's "hero" highlight (the mover's node ring, the WOW arrow); **control line** | 2.6:1 | **No** — shapes and arrows only |
  | Moat teal | `#2E6E6A` | **Money line**; defensive/"moat" shapes in the lesson | 3.2:1 | **No** — shapes and arrows only |
  | Smoke | `#8A8178` | Inactive, past or neutral nodes; gridlines; dimmed map states | 4.9:1 | No (secondary shapes only) |

  - Ink on background: parchment on ink 15.5:1 (passes 7:1).
  - Power-map lines are told apart by **pattern as well as colour**, so the map reads for colour-blind viewers and at phone size: ownership = parchment solid · board seat = brass dashed · money = moat teal with travelling arrowheads · control = oxblood, thick (≥ 6 px at 1080p) with a 1 px parchment edge (oxblood alone is below 3:1 on ink).
  - In the illustrations, oxblood and brass are the only saturated colours (rim lights, ties, screens, wax seals); everything else stays in ink, parchment and warm greys.
- **Photoreal shots:** rare (max 3 per episode), never of people, always flagged for disclosure.
- **On-screen text (locked 2026-11-19):** font **Oswald** (SIL Open Font License 1.1, free for commercial use) for labels, dates and numbers, weights 500 and 700, uppercase for labels; **Libre Caslon Text** (SIL OFL 1.1) Regular/Italic for quote cards only. Files are in `bible/fonts/` (downloaded 2026-11-19; licence record in `bible/fonts/LICENCE-NOTE.md`). Max 6 words on screen, placed in the lower third or on the map only; parchment or brass on ink only.

## 6. Characters (G0, then grows per episode)

One file per recurring character in `bible/characters/<slug>.md` with: real person or company they stand for, role, signature colour, silhouette notes, front/side/3-4 reference image, Higgsfield reference element id, first episode. Real people are drawn only as these characters. Each character also keeps reusable cut-outs (transparent PNGs, 3–6 poses: standing, seated, pointing, arms crossed, walking, shocked) in `bible/characters/<slug>/cutouts/`.

- **Style sheet:** `bible/characters/style-sheet.png`: one neutral round-head character in front, side and three-quarter view plus one environment sample, in Style I. Made 2026-11-19 by Production (sources and tries in `bible/characters/sources/` and `generation-log.csv`). The neutral man wears round glasses; the neutral reference **keeps them: KEEP (owner decision 2026-11-19)**.
- **Face-rule sheet:** `bible/characters/face-rule-sheet.png`: six round heads: calm, angry, shocked, smug, worried, laughing. Made 2026-11-19 by Production; 0 face-rule breaks after fix passes.
- **Which file to use:** the unlabelled sheets (`style-sheet.png`, `face-rule-sheet.png`) are the generation references. The `-labelled` copies (`style-sheet-labelled.png`, `face-rule-sheet-labelled.png`) are for people only; never use them as generation references (their text labels leak into images).
- **Signature colour:** each named character gets one signature accent from the palette (brass, oxblood or teal) on one clothing item (tie, pocket square, scarf, hatband). Two rivals in one episode never share a signature colour.

**Archetype cast (for the library):** generic, unnamed round-head figures reused across episodes for everyone who isn't a named player, each with the same cut-out poses (standing, seated, pointing, arms crossed, walking, shocked) in `library/cutouts/`:
- Executive A (dark three-piece suit, round glasses) · Executive B (double-breasted suit, no glasses)
- Banker (bowler-cap head shape, pinstripes, briefcase)
- Trader (shirtsleeves, loosened tie, phone)
- Lawyer (long coat, document folder)
- Regulator / official (plain grey suit, lanyard or ledger)
- Factory worker (overalls, flat cap shape)
- Journalist (trench coat, notepad)
- Crowd kit: 8–12 approved cut-outs as in section 5, plus far-background silhouettes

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
- **The last beat** (the last 20 seconds): the story's final turn or final image, closing the main loop. No question to the viewer and no outro (owner decision 2026-11-22). A discussion question goes only in the pinned comment.

## 10. Variation rules

- Same structure never twice in a row; same hook type never twice in a row.
- No two of the last 5 titles share a pattern (e.g. "How X Y'd Z").
- Thumbnail style rotates through the 3 styles in `packaging`; never the same style twice in a row.
- No reused generated shots across episodes except the opening ident and the power-map frame.
- Recurring phrases: the only repeated lines allowed are the segment names. Everything else is written fresh.
- Deadpan beats: never the same deadpan setup in two consecutive episodes.

## 11. Banned topics

See `legal-and-fairness` section 6. Mirror any additions here. (No additions at v1.0.)

## 12. Music direction (G0 · locked 2026-11-19)

- **Sound of the show:** restrained noir score. Dark, low, patient; it supports the facts and never comments on them. Plays dead straight, including under deadpan beats.
- **Moods by beat:**

  | Mood | Used under | Character | Intensity |
  |---|---|---|---|
  | **Tension build** | Cold open, accumulation, minutes 1–3, before re-engagements | Low string ostinato or pizzicato bass pulse, muted piano, 70–90 BPM, slowly adding layers | 2 |
  | **Reveal** | Re-engagements (~3:00, ~6:00), "the board", "the move"/WOW | 2–3 s of silence first, then a low brass swell or piano-and-timpani hit, held | 3 |
  | **Aftermath** | Outcomes, collapses, consequences | Solo cello or piano, sparse, lots of space; no rhythm | 1 |
  | **Lesson** | Closing observation and the last beat | Near silence: a single warm pad or sustained bass note; music ends with the video (no outro sting after the question) | 1 |

- **Instruments:** upright bass (bowed and plucked), cello and low strings, muted piano, brushed snare and soft kick, felt-mallet percussion, low brass (muted trumpet used sparingly, horns for reveals), subtle tape hiss/vinyl texture. Noir jazz colour is allowed as instrumentation, never as a pastiche.
- **Banned:** vocals under narration; recognisable-genre pastiche of a known song or film theme; comedy cues or "wah-wah" stings (they break the deadpan rule); EDM drops; constant trailer "braams"; anything without a licence record.
- **Source:** generated instrumental music (`elevenlabs_music_v2_5`, `force_instrumental: true`) or a licensed library, with a licence record per track (`sound-recipe` section 3). The commercial terms of the music source must be read and dated before the first episode's mix.
- **Sample beds first (owner decision 2026-11-19):** before episode 1's mix, Sound makes **2 short blind sample beds per mood (≤ 30 s each, 8 in total)** from the direction above, blind-labelled with the key kept by Sound, like the voice audition. The owner picks by ear, one per mood. The moods, instruments and bans above are locked; the actual sound of each mood (and any per-track choice) is **not locked until the owner has picked**. The picked beds are recorded here as the reference for each mood.
- Music sits 12–18 dB under narration (see `sound-recipe`).
- **Sound kit (locked 2026-11-19; owner picks recorded 2026-11-19 in `bible/sound-kit.json`: whoosh, pop, sting = audition variant 1; tick, riser = variant 2; hit = `hitc4_book-snap.wav`, a CC0 recording; earshot `pro_impact/deep` retired, owner decision 2026-11-19; not yet rendered):** `bible/sound-kit.json` (earshot), rendered to `library/sfx/channel-kit/` — the channel's fixed whoosh, hit, tick, pop, riser and sting, used in every episode and Short. Direction for Sound when building it (start from the earshot `minimal` preset, tune to the noir palette):

  | Role | Channel character | Used on |
  |---|---|---|
  | Whoosh | Soft air/paper swipe, short, low-mid, no sci-fi sheen | Ownership lines drawing, transitions |
  | Hit | Low felt thump, like a heavy ledger closing or a desk stamp | Number cards, re-engagements |
  | Tick | Dry typewriter key / clock tick | Dates, counters, timelines |
  | Pop | Muted ink-stamp tap | Nodes appearing on the map |
  | Riser | Bowed-string or reversed-piano swell, 2–4 s | Into the WOW and "the move" |
  | Sting | One low muted-brass + piano chord, short decay | Episode title card / ident only |

  Ambience and realistic effects: `library/sfx/openverse/` (Openverse: CC0, public domain and CC BY only, credits in each library's credits.csv). Placement: Real SFX, from the animation and script cues (`sound-recipe` section 4). No comedy sound effects anywhere (section 5).

## 13. Production limits (G0 · locked 2026-11-19)

- **Length:** 11–15 minutes (1,700–2,200 narration words). Target 12–13 minutes for the first 3 episodes while the pipeline is new.
- **Cadence:** start at **1 long video a week** with 2–3 Shorts/Reels per video (the library is empty, so each early episode costs more time and credits). Move to the bible maximum of 2 long videos a week, never more, only after 3 episodes ship on time and within the credit cap; that step is a bible change the owner approves.
- **Credit cap per episode:** **800 Higgsfield credits** for episodes 1–3; target **≤ 500** once the library covers routine shots. Production pauses and the Showrunner asks the owner before exceeding it.
  - Arithmetic (unit prices from Production's Higgsfield preflight on 2026-11-18: `nano_banana_2_1` 1.5 credits/image; `seedance_2_5` 4 s clip 28 credits at 720p, 12 at 480p draft, 64 at 1080p):
    - Episode 1 (empty library): new images 100 (≈ 20 backgrounds, 40 cut-outs incl. the crowd kit and named characters' poses, 25 stills/keyframes, 15 face-rule fix passes) × 1.5 = **150**
    - New clips 17 (11 first-minute ANIMATED + 3 WOW + 3 LIBRARY-ADD) × 28 = **476**
    - Subtotal 626 + 25% retries = **≈ 783 → cap 800**
    - Episode 4+ (library-led): images 40 × 1.5 = 60 · clips 14 (11 first minute + 3 WOW, LIBRARY-ADD only when needed) × 28 = 392 · subtotal 452 + 25% = **≈ 565**; reaching ≤ 500 means more first-minute shots from LAYERED/LIBRARY or 480p-draft-then-finalize (saves 12 per clip that's discarded).
  - Clips are made at 720p and upscaled (the motion test upscale cost 5 credits); 1080p generation (64/clip) is not used. Prices must be re-confirmed by Production with the estimate tools before each batch (model prices change).
- **Motion budget:** new video clips only in the first 60 seconds, the WOW and up to 3 `LIBRARY-ADD` clips per episode; everything else moves in the edit (LAYERED, LIBRARY, MAP, TEXT). See `shot-design` section 1.
- **Disclosure:** About section states the channel is AI-produced.

## 14. Change log

| Date | Section | Old → New | Reason | Approved at |
|---|---|---|---|---|
| 2026-11-19 | all | v1.0 created: name, Style I, narrator G1 (backup G4), palette "Moat and blood" locked; music, sound kit, length, cadence, credit cap, 6th colour and fonts drafted as PROPOSED | Setup | G0 (`bible/approval-G0.md`) |
| 2026-11-19 | 5, 12, 13, 2 | v1.0 → v1.1: Smoke #8A8178, fonts, music direction, sound kit, length, cadence, credit cap 800 (eps 1–3, target ≤ 500) PROPOSED → LOCKED; the 4 extra rules (narration dry wit, no repeated deadpan setup, character signature colours, map line patterns) confirmed; added owner checks: music sample beds per mood and episode-1 pace test (1.0 vs ~0.92) | Owner approved the G0 For-owner items with two additions | G0 For-owner reply via Showrunner (assignment 837dbfa7) |
| 2026-11-19 | 5, 6, Open risks | v1.1 → v1.2: sheet paths corrected to `bible/characters/style-sheet.png` and `face-rule-sheet.png` (no underscore), "Not yet made" replaced with made 2026-11-19, unlabelled = generation references / `-labelled` = people only; neutral man's round glasses noted as owner decision pending; fonts downloaded to `bible/fonts/` with licence note | Sheets made by Production; fonts fetched (housekeeping, no channel decision changed) | Showrunner brief (assignment 59762cbc) |
| 2026-11-19 | 6, Open risks | v1.2 note: neutral man's round glasses on the style sheet: KEEP, recorded as owner decision (no version change, no visual change; the sheet already has them) | Owner decision 2026-11-19, as relayed by the Showrunner | Showrunner brief (Channel Architect, legal-notes job) |
| 2026-11-19 | Header, 1, 2, 12 | v1.2 → v1.3: "defence lesson for smaller businesses" rule replaced by the educational tone rule (explains how control works; short observations after proving numbers; no announced lessons, no takeaway lists, no second-person advice); number rule added (fact ID on every number, QA checks saved source files, 5 headline numbers listed before G2); voice rules and music row reworded | Owner stated decision 2026-11-19 | Owner statement via Showrunner (assignment 356a7254); packet `bible/approval-change-2026-11-19.md` |
| 2026-11-19 | 12, Open risks | v1.3 note: sound kit picks recorded (whoosh, pop, sting = variant 1; tick, riser = variant 2; hit = book-snap, CC0); `pro_impact/deep` retired; Open risks ElevenLabs line corrected (terms read 2026-11-19) | Owner decisions 2026-11-19 (Round B picks, hit pick); stale line fix | Showrunner brief (assignment b065b220) |
| 2026-11-24 | 1, 9, 12 | v1.3 → v1.4: "Story first" rule added above the educational tone rule (new `story-craft` skill); segment "Your turn" (closing question to the viewer) replaced by "The last beat" (end on the story; the question lives only in the pinned comment); music row renamed to match | Owner after reading the episode 1 script (2026-11-22): it read as stated information, and the closing question felt like a test | Owner, in chat ("confirm your changes", 2026-11-24) |

| 2026-11-19 | 2, header, Open risks | Pace test open (1.0 vs 0.92) → narration LOCKED at pace 1.0, no post-process stretch; no version bump (stays v1.3) | Blind pace test, owner pick P-A (1.0) over the 0.92 stretch, 2026-11-19 | Owner decision 2026-11-19 |
---

## Open risks

No owner design decision is open (glasses: KEEP, owner decision 2026-11-19). Pending owner listening check: music sample beds (section 12). The pace test is closed (pace 1.0).

Known risks the owner should know about (no decision needed now):
- **ElevenLabs commercial terms** read 2026-11-19 by Sound (voice and music, plan `creator`): commercial use allowed on a paid plan, no bar found; notes in `bible/legal-notes-elevenlabs.md`. Still unverified: the Creator "Commercial License" is read from the pricing page structure, not an explicit sentence; whether the subscription is direct or via a reseller; the owner's training opt-out (stated, not checked in the account).
- **Narrator pace:** G1 reads at about 175 words a minute (target 135–165). Settled 2026-11-19: owner kept native pace 1.0 after the blind pace test (section 2); scripts are written to the voice's pace, not stretched.
- **Name conflict search:** no bot has searched "Moat & Dagger" for trademark or channel conflicts; the owner's claim of both handles is the only evidence.
- **Cut-outs looked pasted on** in the motion test; the compositing rules are unproven until the first real LAYERED shot.
- **Neutral man's round glasses** on the style sheet: KEEP (owner decision 2026-11-19). Closed.
