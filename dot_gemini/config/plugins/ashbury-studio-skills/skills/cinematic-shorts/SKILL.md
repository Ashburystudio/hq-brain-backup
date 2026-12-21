---
name: cinematic-shorts
description: "Generate, score and script 20–90 second cinematic AI pieces for Instagram/Reels (micro-story, sensory piece, spec ad, world piece), from idea to prompts, sound and Resolve finish, with an option to continue a world as a mini-series. Uses frame-composer, audio-master and video-prompter-2 when available. For dialogue-driven dramas and 1–7 min episodes, use the short-drama skills."
---

# Cinematic Shorts (20–90 seconds)

A 20–30 second piece can't hold a drama, but it can hold a story: one idea and one turn. This skill covers the whole job: finding the idea, scoring it, scripting it shot by shot, writing the image and video prompts, directing voices and sound, and finishing in DaVinci Resolve. It also covers continuing a world as a mini-series of 20–30 second episodes when a piece earns it. Every piece gets finished start to finish, so every rep trains real skills.

A short-drama idea card can feed a micro-story (its OPENS ON shot is often a complete 20-second piece). When these skills are available, hand off to them and don't repeat their work: **frame-composer** designs the keyframes and writes their prompts (Step 5), **audio-master** designs the sound (Step 6), and **video-prompter-2** writes the clip prompts (Step 5). Without them, this skill does every step itself.

**Order when the video model makes sound** (for example Seedance on Higgsfield): after the shot list, design the keyframes and the sound plan side by side, since both work from the same shot list. Then write the clip prompts, so each one carries its own dialogue and in-clip sound. After the edit, come back to the sound for the mix.

**Longer pieces (45–90 s).** Still one idea and one turn. The build gets more shots (about one shot per 4–6 s, roughly 8–18 shots), the hook stays under 2 s, and the button still loops. If it needs dialogue scenes and an arc, it's a drama: use short-drama-screenwriter.

## Quick start

- **No idea yet, or "give me ideas":** don't ask questions; pitch three options (Part 1), each labeled with its format, its label and its score, and recommend one.
- **The user names the label** (Strength, Weakness or Discovery): pitch inside that label. Otherwise use the default weekly rotation.
- **Has an idea:** run it through the one-sentence test and the scoring, name the lowest score and the single change that would raise it most.
- **"Just pick one":** pick, write the idea card, go straight to Part 2.
- **Contest / festival brief** (mentions a contest, prize, Higgsfield, Runway AIFF, "contest mode", or "build to win"): activate **`[CONTEST MODE]`** below (read `contest_winning_playbook.md`, add the `/25` Contest Win Score and `WHY THIS WINS` block).
- **Idea chosen:** write the idea card, then the production package (Part 2).
- **Volume ("give me 15"):** generate wide, score everything, cut the weakest silently, show the rest ranked.
- **"Continue this world" or "make it a series":** go to Part 3.

Defaults: 9:16 vertical, 20–30 seconds (up to 90 if asked), no dialogue unless the piece needs it (Step 3).

---

# PART 1: IDEAS

## The one-sentence test

Before anything is generated, state the IDEA and the TURN in one sentence:

> "A diver's torch finds a wall of coral, then the wall opens one eye."

If it can't be stated that way, it isn't ready. Most AI clips on Instagram fail here: beautiful shots with no idea behind them. Every shot must move the idea toward the turn. Cut any shot that doesn't.

## What makes a short great

An idea is ready when you can state each of these in one line:

1. **Format:** micro-story, sensory piece, spec ad or world piece.
2. **Idea + turn:** the one sentence above, chaining strictly via **`BUT` / `THEREFORE`** causality (zero *"and then"* beats). The hook frame's meaning must **invert on mute** (allow quiet emotional/structural flips or flipped information order where key context lands last).
3. **Turn type:** one, from the library below.
4. **Emotion:** one, felt rather than themed and grounded in **concrete immediate cost** ("the floor just dropped away" is felt; "fear" is a theme). For non-human, animal, or AI POVs, stage strictly from its **biology/sensors** rather than anthropomorphizing.
5. **Hook frame:** the single image or sound that stops the thumb in the first 2 seconds.
6. **Senses:** what it does beyond sight (sound, implied touch, temperature, weight, scent).
7. **Loop:** how the last beat flows back into the first.
8. **Producibility:** 8 shots or fewer, at most two characters who must stay consistent, no complex choreography, dialogue only where it earns its seconds, and a **Visual Shield** check (character/world design prevents uncanny drift). On `30–90 s` pieces, anchor tension with **Suspense** (superior POV — ticking bomb under the table) or an **anticipation head-fake / re-hook** before the final turn.

The usual failures: no turn (it's a mood, not a story); two emotions fighting for 20 seconds; a hook that needs context to land; a turn that needs explaining.

## The four formats

1. **Micro-story.** One beat from a larger world: a single peak and its reaction. Characters, a situation readable in one frame, and a turn that flips it. Often the best place for two characters, because the turn is one of them reading the moment differently.
2. **Sensory piece.** Sound-led and aimed at the skin: texture, temperature, weight, scale. Picture supports sound. Ask: what does this feel like to the skin, not just the eye?
3. **Spec ad.** One product, one desire. The product is the hero of the turn. Use a fictional or unbranded product by default; use a real brand only in clearly labeled spec work.
4. **World piece.** Lore from a persistent world, such as a brand universe: a figure, a crest, a territory. Mystery over explanation. Each piece adds exactly one new fact to the world and ends on a question.

## The turn library

Every short runs on exactly one turn. Pick it and execute it fully; two turns in 20 seconds blur both.

| Turn | What happens | Emotion | Best formats |
|---|---|---|---|
| Scale reveal | Pull back or shift reveals the thing is far bigger or smaller than we thought | Awe, dread | Sensory, world, spec ad |
| Identity reveal | What we were looking at is something else | Surprise, unease | Micro-story, world, sensory |
| Reversal | The hunter is hunted; the underdog wins; the power flips | Satisfaction, shock | Micro-story |
| Tonal snap | Tension built one way, released another (often comedy) | Laughter, relief | Micro-story, discovery pieces |
| Transformation | Before becomes after in one cut or one continuous move | Wonder, desire | Spec ad, sensory |
| The drop | Tension held as long as possible, then released in one hit (sound or image) | Release, thrill | Sensory, spec ad |
| Beauty to threat | Something beautiful reveals danger, or the reverse | Fascination, fear | Sensory, world |
| Ritual completion | A precise sequence ends in the payoff it promised | Satisfaction, craving | Spec ad |
| Deepening question | The ending answers nothing and asks something bigger | Curiosity | World piece, series episodes |

## Generating new ideas

Use one or more methods, then run the freshness pass and score. Methods stack: a mined world (4) plus a scale shift (3) plus an object (5) is usually a complete premise. Whatever stacks, the result runs on one turn. Name it before pitching.

1. **Feeling first.** Pick a specific felt moment ("the second before the plane drops", "the first warm room after hours in the cold"). Ask where it costs the most and which single image exposes it. That image is the hook or the turn.
2. **Sense first.** Start from a sound or texture, not a picture: ice cracking, silk tearing, a bell in fog, breath on cold glass. Build the images that sound would belong to, then find the turn where the sound changes meaning.
3. **Scale shift.** Start extreme close and end extreme wide, or the reverse. Macro texture that turns out to be a landscape; a landscape that turns out to be a surface.
4. **World mining.** Pick one world and list its rituals, its objects, its sounds, its rules, and its worst moment. Any line crossed with a turn type is a premise. One well-mined world gives ten shorts.
5. **Object engine.** One object that photographs well (a watch, a key, a seal, a glass, a mask). Who touches it, what it proves, and what it reveals in the last second.
6. **Twist a known image.** Take a familiar image or trope and change one axis: genre (a western duel played as comedy), scale, point of view (the product's view, an animal's view), or time (play it backwards). One change keeps it readable; two usually break it.
7. **What if, in one image.** Bend one rule of reality in one frame: rain falls upward in one street; a shadow moves first. Then find the cost or the payoff in the last second.
8. **Pull a peak.** Take a larger story (a drama idea, a series concept, a myth) and lift its single strongest moment out as a stand-alone piece.
9. **Constraint generator.** Pick a constraint and build to it: one lens for every shot; one color; no faces; one continuous shot; sound tells the story and picture supports it; 15 seconds that create awe.
10. **Cross-Audience Collision (optional social/viral lens).** Pair two incompatible high-gravity communities with a **Mutual-Respect Tone Lock** — honor both sides' core rules (zero mocking cynicism) so the collision lands as an emotional or structural turn. *IP-Safe Matrix:* for contests and Ashbury Studios, never use copyrighted IP; swap to a **public-domain myth/archetype × original Visual-Shielded genre character**.
11. **Dual-Trailer / Spec-Teaser Engine & Historical-Mystery Fusion.** Pair a zero-lip-sync archival sensory teaser (T1) with a plot/chemistry trailer (T2) housing a **10s `0`-cut comic-relief decompression valve** (draining sub-bass right before the `Q4` blitz); for IP-safe Concept Gravity, collide **two real public-domain historical mysteries** via a grounded genre mechanism.

## Freshness pass

- **One turn,** named and executed fully.
- **Not a stock reel.** No generic "luxury car in the rain" or "slow-motion perfume splash" unless the turn makes it new.
- **One detail nobody else would think of:** the hairline crack in the crystal, the bell that stops, the condensation drawing a shape.
- **The setting earns its place.** If it could happen anywhere, find where it couldn't.
- **Rationed defaults.** Deep ocean, rain, slow motion, black-on-black luxury: use each at most once per set of pitches unless asked.
- **Original.** No copyrighted characters, no real people.
- **Misdirection plant.** Slip the turn's clue under an active distraction in the opening frame rather than leaving an obvious lone prop.
- **Location as character.** Show how *this* subject uniquely experiences the space's texture and contradictions—never generic landmarks.
- **Match pitch to aesthetic.** Write every pitch in the film's tone and tension, never dry Wikipedia summary prose.
- **Visceral Peak ("Chills") Check (any target emotion).** Verify all 4 levers before locking: **(1) Withholding** (what is starved before the turn — bass, cuts, warmth, or sound), **(2) Sync Lock** (which 1–3 exact frames snap tight to audio), **(3) Intimate-vs-Vast Flip** (scale or `1.5–2.5s` visual-only blackout into one human micro-detail), and **(4) Afterimage Hold** (`4–15s` low-clutter exit so the viewer feels the turn).
- **Synchronous Ironic Eulogistic Spine (optional mythic/prestige turn):** Pair noble, loving, or triumphant narration with visuals that falsify every line in real time — lets slow dissolves and long takes carry dread without fast cutting.
- **Multi-Minute `Q3` Cosmic-Dread Valley (for `5–12 min` pieces):** Follow two fast tactical/action spikes with a sustained `2–3 cpm` silent-awe valley before the finale so adrenaline resets and the climax climb (`+20 dB`) hits at full force.

### Pre-Pitch Dedup Gate (Mandatory, O(1) Tokens)
Keep idea deduplication constant-token no matter how many entries are logged:
1. Before brainstorming, read **only** `C:\Users\Bots\Documents\HQ\01_Knowledge\contest_intel\saturated_tropes_index.md` (`<= 50` lines). **NEVER** open `seen_entries_registry.csv`.
2. After drafting candidates mentally, run **one** command:
   `py C:\Users\Bots\Documents\HQ\ops\contest_intel.py check-batch --ideas "<pitch 1>" "<pitch 2>" "<pitch 3>"`
3. Strictly reject/rewrite any `COLLISION` (exact clone of a logged premise, character, or iconic image). Allow `NEAR-DUP` or deliberate remixes of proven winning engines **only** after twisting **>= 3 of 4 axes** (Protagonist/Visual Shield, World/Setting, Mechanism/Threat, Payoff/Twist) until `check-batch` clears. Print one line in your reply: `Dedup: cleared against N logged entries.`

## Scoring

Score each idea from 1 to 5:

- **Hook:** 5 = stops the thumb in one frame with no context; 3 = needs a beat to land; 1 = slow or ambiguous opening.
- **Turn:** 5 = changes how everything before it reads; 3 = a nice ending; 1 = no turn.
- **Senses:** 5 = you can feel it on the skin and hear it with your eyes closed; 3 = good sound support; 1 = sight only.
- **Loop:** 5 = the end flows straight back into the start; 3 = a clean ending; 1 = it just stops.
- **Produce:** 5 = 8 shots or fewer, 0–1 consistent character, simple motion, no on-camera lip sync; 3 = two consistent characters, one on-camera line, or one difficult shot; 1 = crowds, choreography, fast action as the main beat, several lip-synced lines, or known model weak spots.
- **Growth:** 5 = directly trains this week's target skill; 3 = trains something useful; 1 = coasting in comfort.

Recommend the highest total, adjusted for the label. When a continuation is being considered, also note series potential (Part 3).

### [CONTEST MODE] (Triggerable)
Activate when the user mentions a contest, competition, prize, festival, Higgsfield contest, Runway AIFF, or says `"contest mode"` / `"build to win"`:
1. Read **only** `C:\Users\Bots\Documents\HQ\01_Knowledge\contest_intel\contest_winning_playbook.md` (`<= 75` lines).
2. Lock the target **Contest Archetype**: `Prompt/Spectacle`, `Narrative Short`, `Commercial/Spec`, or `Viral/Community`.
3. Add a **`Contest Win Score (/25)`** (1–5 each): `Judge-Meta Fit`, `0–2s Thumbnail/Scroll-Stop`, `Field Uniqueness`, `Model-Flex / Craft Polish`, `Judge Memorability`.
4. Add a concise **`WHY THIS WINS`** block to every pitched idea: 2–3 bullets grounded in dissected winner patterns + 1 bullet: `What could beat it & pre-emption`.
5. **Proven-Winner Remix option:** You may deliberately adapt a proven winning engine from `contest_winning_playbook.md` — never clone an exact idea. Name the engine adapted and the **3+ axes twisted** (Protagonist, World, Mechanism, Payoff).

## The idea card

Pitches show only the title, the one-sentence idea and turn, the format, the label and the total. Write the full card for the chosen idea:

```
TITLE:
FORMAT · LABEL (Strength / Weakness / Discovery) · LENGTH
IDEA + TURN (one sentence):
TURN TYPE:
EMOTION:
HOOK FRAME:
SENSES:
LOOP:
CHARACTERS (0–2, one line each):
DIALOGUE: none / voiceover / lines (how staged)
LOCATION:
OPEN DOOR (optional): the question a continuation could answer
POV / PLANT: Mystery (inferior) or Suspense (superior) · misdirection clue in hook frame
STAKES / VISUAL SHIELD: concrete visible cost · AI-safe visual shield / sensory POV
SCORE: hook x · turn x · senses x · loop x · produce x · growth x = total
```

## Starter bank: 32 premises

Eight per format. Each is a floor, not a ceiling: twist one axis with the generator methods to make it yours.

### Micro-story

1. **Wrong Floor.** A delivery driver in a soaked raincoat steps off the lift into a black-tie gala by mistake; every head turns; the host walks over and hands him the microphone. He's the keynote. (Reversal)
2. **The Critic.** A stone-faced food critic tastes a street vendor's dumpling under a flickering sign; his composure cracks, and he quietly holds up ten fingers. (Tonal snap)
3. **Two Cups.** An old man alone in a snowbound cabin sets out two cups out of habit, then stops himself; a knock at the door. (Deepening question)
4. **High Noon.** Two rivals face off in a dusty street, hands twitching; they draw paintbrushes and paint each other's portraits. (Tonal snap, Discovery)
5. **The Space.** Two luxury cars stare each other down over the last parking space, engines growling; a tiny scooter slips in between them. (Reversal, comedy)
6. **Sentry.** A knight stands guard on a bridge through a storm, armor streaming; the reveal: he guards a single flower growing between the stones. (Identity reveal)
7. **Call Sign.** An astronaut alone on a station hears a faint voice on the radio; it's her own voice, a day from now. (Identity reveal, sci-fi)
8. **The Proposal.** A man kneels on a cliff at sunset, she covers her mouth; he stands up holding the lens cap she dropped. (Tonal snap, misread)

### Sensory piece

9. **Ice.** A single cube falls into a crystal glass; the crack becomes a glacier calving at full scale. (Scale reveal)
10. **Pressure.** A submersible descends, the hull groaning; the lights die, total silence, one heartbeat. (The drop)
11. **Ember.** Extreme macro of a match head igniting in total darkness; the flame pulls back to light an entire cathedral. (Scale reveal)
12. **Sunday.** Rain on linen sheets, coffee steam, a slow morning; thunder rolls and warm light floods the room. (The drop, warmth, Discovery)
13. **Salt.** A wave breaks over black volcanic rock in slow motion; the spray freezes mid-air into crystal. (Transformation)
14. **Edge.** A steel ball rolls across a polished floor in an empty hall; it stops at the lip of an abyss, and a single falling sound never lands. (Beauty to threat)
15. **Frost.** Time-lapse of frost spreading across a window; a warm breath melts a circle and an eye looks out. (Identity reveal)
16. **The Bell.** Fog over a harbor, a buoy bell tolling; an enormous silhouette passes beneath and the bell stops. (Beauty to threat)

### Spec ad (fictional or unbranded products)

17. **Second Hand.** The world freezes mid-motion: rain, birds, a falling glass; only the watch's second hand keeps moving. (Transformation)
18. **Dune.** A drop of black liquid falls into still water; the ripples become dunes, then a silhouette; the perfume bottle rises from the sand. (Transformation)
19. **Hull.** Headlights cut through a fogbound forest; the fog parts around the car like water around a hull. (Transformation)
20. **Ink.** A fountain pen's nib touches paper; the ink line becomes a river seen from orbit. (Scale reveal)
21. **Facet.** Inside a diamond, light pours through facets like a cathedral; pull back to the ring on a hand. (Scale reveal)
22. **Cask.** Oak, smoke, cold stone and silence; the pour lands exactly on the cut. (Ritual completion)
23. **Quiet.** City chaos: sirens, horns, crowds; she puts on the headphones, silence, then strings. (The drop)
24. **Threshold.** An empty brutalist corridor, echoing footsteps; doors open on a sunlit pool. (Transformation)

### World piece

25. **The Oath.** A masked figure kneels before a carved stone; a hundred masks rise from the dark behind him. (Scale reveal)
26. **The Map.** A hand inks a territory onto vellum; the ink spreads into the real landscape seen from above. (Transformation)
27. **The Seal.** A crest is pressed into hot wax; the emblem breathes. (Deepening question)
28. **Watchers.** A forest at dusk; what looked like trees turn their masked heads. (Identity reveal)
29. **The Forge.** A ring quenched in a forge; as it cools, an inscription in an unknown script glows and fades. (Deepening question)
30. **The Lake.** A rowboat on a still black lake; the reflection doesn't match the rower. (Beauty to threat)
31. **Arrival.** A ship with black sails emerges from fog; a horn answers from the cliffs. (Deepening question)
32. **The Mask.** A mask is lifted from a pedestal; beneath it, a face of polished stone opens its eyes. (Identity reveal)

---

# PART 2: SCREENWRITING AND PRODUCTION

Every piece is decided in a fixed order: meaning first, mechanics last. The piece gets one **Scene Blueprint** (Step 1B), which holds what must stay identical across shots, and every shot gets a **Shot Card** (Step 4), which holds what changes. A lens, a light or a color chosen before the emotion is known is decoration; chosen after, it is a decision you can defend.

**You make these decisions yourself.** Fill every Blueprint field and every Shot Card before writing any prompt, choosing the option that best serves the piece's emotion and turn. Never leave a field blank, and never hand the cards back to the user to fill. If the user has already stated a choice (a palette, a lens, a light), keep it and decide everything else around it. Show the Blueprint and the Shot Cards in the package, each choice with its one-line "why", so the user can see the reasoning and override any decision; the prompts are then written from them.

## Step 0: Quick model check

Video and image models change constantly. Never assume capabilities from memory. Before writing prompts, confirm with the user (or current documentation, or one test generation):

- Which image model(s) for keyframes and which video model(s) for motion are available now.
- Clip length range per generation, and whether 9:16 is native.
- Input modes: image-to-video, start and end frames, multi-image references, saved characters or elements.
- Audio: none, ambience only, or dialogue with lip sync; whether a lip-sync tool is available for voices made in post.
- Prompt dialect: long structured prompts, natural prose, or short keyword style.
- Known weak spots: hands, water, crowds, on-screen text, fast motion, faces in profile.

Write the result as a one-line SETUP above the prompts.

## Step 1: Beat sheet

Map the piece in seconds before any shot exists:

| Part | 20s piece | 30s piece | Job |
|---|---|---|---|
| Hook | 0–2s | 0–2s | The strongest frame or a sound that stops the thumb. Never fade in. |
| Build | 2–15s | 2–24s | 4–8 shots escalating ONE idea and ONE emotion. (45–90 s: to about 85% of the runtime, 8–18 shots.) |
| Turn | 15–19s | 24–29s | The reveal, punchline or shift in scale. |
| Button | last ~1s | last ~1s | A final beat that flows back into the opening, so the piece loops. |

For each part, write what the audience should feel and where silence falls. Pacing rule: cuts speed up into the turn, then the turn gets room to breathe. If there is dialogue, place every line on the beat sheet with its seconds.

## Step 1B: Scene Blueprint (decided once for the whole piece)

A 20–30 second piece is one scene, so it gets one Blueprint. It locks palette, light style and source, lens family and sound world, which is why separately generated clips look like they came from one camera in one place. Decide every field yourself and keep each answer short: decide, don't deliberate. The Blueprint removes accidents, not bad ideas: the idea is tested in Part 1.

Six decisions, in dependency order. Story comes first because every later choice is judged against the emotion. Rhythm comes second because pace decides how many shots there are. Color and light come before the camera because they are hardest to repair: Resolve can adjust a grade, but it cannot light a shot that was never lit.

1. **Story.** The idea card already holds the emotion and the turn. Add:
   - **Purpose:** "This piece exists so the audience feels ___ when ___, seen through ___."
   - **Point of view:** inside the experience (wide lenses, handheld, POV) or watching from outside (long lenses, still frames). This steers every lens and camera choice that follows.
   - **The image they'll remember:** usually the turn frame.
   - **Test:** show, don't tell. If a beat only works with a caption or a voiceover, rewrite the beat (unless voiceover is the piece's chosen device, Step 3).
2. **Rhythm and sound.**
   - **Pace from the emotion** (starting points, not laws): dread, awe, luxury, calm → slow; intimacy, melancholy → medium-slow; tension → slow, then shortening shots into the turn; panic, energy, comic timing → fast, 1–2 s shots. In a 20–30 s piece, slow means shots of about 4–6 s; the hook stays at 2 s or less whatever the pace.
   - **Shot count** = runtime ÷ average shot length. Check it against the 8-shot ceiling (about 18 for a 90 s piece). Hold a shot only as long as the viewer needs to absorb it, plus what the emotion asks for.
   - **Sound stack, in this order:** bed (room tone under everything; silence without it sounds broken), foley (touch sounds synced to action), hard effect (the designed hit on the turn), score (with or against the image; belonging to the world or commenting on it), low-frequency rumble (felt in the body more than heard), and exactly one silence, just before the turn or at peak awe. It only works if sound came before it.
   - **Skin line:** temperature, texture and weight in a few words. These words become the ElevenLabs prompts (Step 6).
3. **Color.** Name two or three colors and ban the rest; AI over-colorizes by default, and a limited palette reads as intentional.
   - **Palette from the emotion:** luxury, desire → black and gold, amber highlights; dread, scale, the unknown → abyssal blue-black with one bioluminescent or warm accent; urban loneliness → neon noir, magenta and cyan in darkness; grief, grit → desaturated and muted; grounded, organic → ochre, olive, umber; whimsy, nostalgia → pastel; cold menace, technology → steel blue-grey.
   - **Harmony:** monochromatic for unity and mood; analogous for calm; complementary for tension and separation (the overused default, so use it knowingly); triadic is playful and wrong for dark luxury.
   - **60-30-10:** dominant, secondary, accent. The accent draws the eye, so put it on the subject.
   - **Temperature and value:** warm or cool overall. Check value before saturation: if the frame doesn't read in black and white, color won't rescue it. Protect skin tones unless unease is the point.
   - Color has no fixed meaning: assign the palette one meaning and repeat it.
4. **Light (the scene lock).** Choose exactly one style (high-key, low-key, chiaroscuro, tenebrism, film noir, naturalistic, expressionistic), one primary motivated source (window, practicals, golden hour, blue hour, overcast, moonlight, fire or candle, neon or sodium vapor, a torch) and at most one atmosphere (haze, volumetric light, caustics, interactive or moving light).
   - **Starting points:** luxury → low-key or tenebrism, one motivated source, light haze, thin rim; dread, scale → low-key, a distant single source dying into black; menace → film noir, practicals, smoke, slatted light; intimacy → naturalistic or soft chiaroscuro, candle or window; melancholy → naturalistic, overcast or blue hour; clean, optimistic → high-key, window or soft overhead.
   - **Compatibility:** one style per piece (high-key plus tenebrism gives mud); the source must justify the style (tenebrism needs one source in a black room); haze and rays are seasoning, and rays in every frame mean nothing; keep the key on the same side and the same color throughout.
5. **Look.** Aspect ratio (9:16 by default); lens family (spherical: clean, round bokeh; anamorphic: oval bokeh and horizontal streak flares; vintage: softer, warmer, lower contrast, flatters skin and softens AI's clinical sharpness; modern cine: sharp and polished, suited to luxury and product; macro: sensation); one film stock or camera look, such as Kodak Vision3 500T. Models imitate the look tied to these names; they don't simulate optics. Treat them as style cues and check what comes back.
6. **Rules.** Decide before the first shot: the 180-degree line side, screen direction, key-light side, the 30-degree rule (between cuts of the same subject, change the angle by about 30 degrees or change the size), eyeline matches (a look off-screen is answered by what they see, from a matching direction), a level horizon, and a reason inside the world for every move and every light. Then **break exactly one rule on purpose and write why:** withhold the wide to build mystery, center the subject for power or unease, reverse screen direction for defeat, tilt the horizon once for madness. A broken rule with a reason is style; without one it is an error.

**The style block.** Write slots 4–9 of the prompt order (Step 5) once, as one phrase: environment, lens (family and the piece's depth-of-field logic), light style and source, palette and temperature, film look, the one emotion. It is pasted word for word into every keyframe prompt. Inside it, the light style and source words never change; only the shot's dial words do.

```
SCENE BLUEPRINT: [title]
1. STORY        Purpose: This piece exists so the audience feels ___ when ___, seen through ___.
                Point of view: inside / outside · Image they'll remember:
2. RHYTHM/SOUND Pace and shot length · Shot count · Bed · Foley · Hard effect · Score · Rumble · The one silence
                Skin line (temperature, texture, weight):
3. COLOR        Colors (2–3) · Harmony · 60-30-10 · Warm or cool
4. LIGHT        Style (one) · Source (one) · Atmosphere (0–1)
5. LOOK         Aspect · Lens family · Film or camera look
6. RULES        Line side · Screen direction · Light side · The ONE rule I break, and why
STYLE BLOCK (slots 4–9, pasted into every keyframe prompt):
WHY: one line per decision
```

## Step 2: Characters and assets

**Up to two characters who must stay consistent across shots.** One is easier and is the default for sensory pieces, spec ads and world pieces. Use two only when the piece needs contrast, usually a micro-story where the turn is one character reading the moment differently from the other. Each extra consistent character multiplies drift and rerolls. Background figures that never repeat across shots don't count.

For each consistent character or hero product, build a reference before any motion:

- **Character sheet:** plain grey background; three views (full-body front, full-body back, face close-up); leave the face blank on the full-body front view so the close-up is the only face reference and the model doesn't blend two faces.
- **Hero product:** a clean reference with every critical detail visible (shape, logo area, material, exact color). State those details as preserve lines in every prompt.
- **Location:** one establishing reference with no people, showing the layout the shots need, lit in the Blueprint's light style and source.
- **Story props:** a reference if they must match exactly across shots; otherwise describe them in identical words every time.

Use the same reference names in every prompt (@Diver, @Watch, @Harbor).

## Step 3: Dialogue and voice (when used)

The default is no dialogue: picture and sound carry the story, and wordless pieces travel across languages. Use lines whenever the piece genuinely needs them (a punchline, a reveal only words can deliver, a narrator, an exchange between two characters). More than one line is fine; voices are made with ElevenLabs.

**Know the cost.** Each line spends roughly 2–4 seconds of a 20–30 second piece, and on-camera lip sync is the most failure-prone step in AI video. Keep lines short and make every word earn its seconds.

**Stage lines from easiest to hardest:**
1. Voiceover or narration over picture.
2. Off-screen voice: a radio, a phone, a voice from the dark or another room.
3. A line over a back, a silhouette, a mask, a helmet, or a listener's reaction shot.
4. On-camera lines that need lip sync. Test one shot before committing the whole piece to it.

**Voice direction:**
- Give every speaking character one voice description and use it word for word every time: language and accent, age, pitch, pace, timbre. Add the moment's emotion at the end of the label.
- Save each recurring voice in ElevenLabs and reuse it, so a character never changes voice between pieces or episodes.
- Generate several takes per line and pick the best performance. Direct with specific words ("quiet, dry, a half-second pause before the last word"), not general ones ("more emotional").
- Write lines in label format, which doubles as the recording script:

```
[Character: Name, voice description, emotion]: "Line."
```

**In the edit and mix:** let a line land on a cut; duck ambience and music under it; leave a breath of silence after the line that carries the turn.

**Captions:** many viewers watch muted, so burn in captions for any dialogue in Resolve, inside the safe zone, in a style that matches the piece. Generation prompts still lock "no text on screen"; captions are added in the edit.

## Step 4: Shot Cards and shot list

Every shot gets a Shot Card: what changes from shot to shot, decided against the Blueprint. Fill every card yourself before writing its prompts: five decisions, in this order, each with a one-line "why". The why line is what a critique checks the frame against.

1. **Job.** One sentence: what does this shot show, or make the viewer feel, that no other shot does? If nothing, cut it. Every insert promises meaning.
2. **Size, angle, movement.**
   - **Size:** extreme wide (scale, isolation, where we are); wide (context); medium (body language); close-up (emotion, intimacy); extreme close-up or macro (intensity, texture, sensation); insert (a detail that carries information); two-shot (relationship, distance between people); over-the-shoulder (dialogue, eyeline, shared space); POV (complicity). Establish before going close, unless withholding the wide is the broken rule.
   - **Angle:** eye level (honest, equal); low (power, monumental); high (small, trapped, observed); top-down (fate, pattern, detachment); worm's eye (overwhelming scale); ground level (immersive, intimate with surfaces); Dutch (wrongness, once per piece at most); aerial (scale and journey; motivate it or it's cliché).
   - **Movement:** static by default, because beginners move too much. Move only when a character, an action or an emotional shift motivates it, and ask for one move per shot (push-in, pull-out, pan, track, crane, handheld, orbit). Combined moves make AI video warp.
3. **Lens: focal length and depth of field.** The question is psychological distance, and it must match the Blueprint's point of view: wide puts the viewer inside the moment, long makes them watch from outside. 14mm unsettling, claustrophobic or vast; 24mm context and energy; 35mm the natural storytelling workhorse; 50mm honest, human-eye; 85mm flattering, intimate, soft background; 100–200mm compressed, voyeuristic, isolating; 300mm and up surveillance, a giant moon behind a figure. Compression and distortion come from camera distance, not the lens: long lenses stack planes together, wide lenses push them apart and stretch what's near. Shallow depth of field isolates one detail or face; deep keeps the world in focus and lets scale speak.
4. **Composition (one sentence).** Ask in order: the one thing (name it before placing it); where it sits (thirds by default, center for power, confrontation, symmetry or unease); how much space (negative space for loneliness, scale, dread and luxury minimalism; lead room feels natural; short-siding feels paranoid; a tight crop on the forehead raises intensity); how many layers (foreground, midground, background, since a flat frame is a beginner tell; a frame within a frame confines; an out-of-focus foreground adds voyeurism); which geometry (horizontals calm, verticals strength or imprisonment, diagonals energy and instability, leading lines to the subject, triangles hold groups); what shows the scale (something of known size beside the huge thing).
5. **Light dials.** All four are always set; whatever is left blank, the model fills with a flat, even default.
   - **Direction:** front is flat and honest; side gives drama and duality; back gives mystery and separation; top gives isolation; under gives horror.
   - **Quality:** hard (small source, crisp shadows, harsh and dramatic) or soft (large source, gentle, intimate, flattering).
   - **Ratio:** 2:1 soft and friendly; 4:1 dramatic; 8:1 and up noir and mystery.
   - **Falloff:** how fast light fades; fast falloff makes pools of light in darkness.
   - On faces, add a pattern: Rembrandt for gravitas, butterfly for glamour, split for duality, top light for isolation, under-lighting for horror. Leave out the catchlight on purpose for a soulless look. Tools: negative fill deepens shadows, bounce and book light soften.
   - Quality decides the feeling more than style does: soft, large, slow-falloff light on dark reads as glamorous; hard, small, top or under light on dark reads as dangerous.

```
SHOT CARD: shot [#]
Job (what only this shot does):
Size / angle / movement:
Focal length / depth of field:
Composition note:
Light dials: direction / quality / ratio / falloff (+ face pattern)
Why: one line per choice
```

Then collect the cards into the shot list, one row per shot:

| # | Time | Job | Size / angle / move | Lens / DOF | Composition | Light dials | Action | Sound / dialogue |
|---|---|---|---|---|---|---|---|---|

Rules:
- **One action and one camera behavior per shot.** Shot length follows the Blueprint's pace; the hook is 2 seconds at most.
- **Don't rush.** AI video defaults to rushing: actions finish in a second, reactions get skipped and holds get cut. Counter it in every shot unless the piece is deliberately fast (a chase, a comic quick cut, panic) and the Shot Card says so. Play actions at real-world speed and say so in the motion prompt ("at real-time speed, unhurried"). Give a decision its build-up (a hesitation, a look, a small physical tell) and an emotional turn its landing: hold the reaction two to three seconds after it lands, longer for the piece's biggest moment. Let stillness play. Keep mechanical things at real timing (a blinker flashes about 85 times a minute). Generate clips with head and tail beyond the beat and trim in the edit, and when the runtime is tight cut a lesser shot rather than shorten the key beat. The 2-second hook is the deliberate exception.
- **Write what the camera can see,** not mood words. "Condensation slides down the crystal and pools at the base" works. "It feels luxurious" doesn't.
- **Emotion is body, eyes and action, never a named feeling.** Turn every emotion a character must show into a short chain of visible beats with timing: where the eyes go (a glance away, a look held a beat too long, eyes dropping), what the hands do (tighten on the wheel, let go, touch a ring), breath and posture (a held breath, shoulders dropping, a swallow, a chin lifting), and one small action that commits to the feeling. "She looks at him, her breath held, fingers tightening on the wheel; then her shoulders drop and the smile breaks" works; "she feels relieved" doesn't. Write the listener too: after any beat that matters, write what the other character's face or body does. The emotion word may appear only in the Shot Card's Job line and the keyframe's mood slot, never as the action itself.
- **Light style and source come from the Blueprint and never change,** so the clips cut together; only the dials change per shot.
- **Repeat each character's or product's short identifier in every shot** ("the diver in the matte-black suit").
- **Phrase locks positively:** "the watch face is identical to @Watch", "the cast is exactly the one diver", "no text appears on screen".
- **Speaking shots:** when a character speaks on camera, note it in the action ("she speaks") so the mouth moves, and time the shot to the recorded line.

## Step 5: Prompts

Generate strong keyframes first, then animate them.

**With frame-composer:** load it after the shot list and give it the idea card, the Blueprint and the shot list. It designs every keyframe as a work of art, keeps this Blueprint's style block word for word, and writes each keyframe prompt; use those prompts and skip the keyframe order below. **With video-prompter-2:** once the sound plan exists (Step 6, done before this when the video model makes sound), write each shot's clip prompt with it, giving it the mode (I2V), the shot's emotion and action, any dialogue line with its voice description, the locks, and the in-clip sounds from the plan, so the prompt is complete in one pass.

**Keyframe prompt (image), per shot,** in the master order, because models tend to weight what comes first, so lead with what the shot must get right. Open with format and aspect, then:

1. **Shot type:** size and angle (Shot Card).
2. **Subject:** the one thing, by reference, with what to preserve.
3. **Action:** frozen at the frame.
4. **Environment:** where (style block).
5. **Lens:** focal length, depth of field, lens family.
6. **Light:** style and source (identical in every shot), then this shot's dials (direction, quality, ratio, falloff), then atmosphere.
7. **Color or grade:** "limited palette of only [color A] and [color B]", plus temperature.
8. **Film or camera look.**
9. **Mood:** the one emotion, as a single word or short phrase, last, after everything visible has been described.

Close with positive locks. Slots 1–3 change every shot; slots 4–9 are the style block, pasted word for word.

**Motion prompt (video), per shot:** describe only what changes: one camera move and its reason, one subject action, timing in seconds, and physics (fabric, water, hair, weight). Don't re-describe appearance; it fights the keyframe. When a character carries an emotion, write it as the body, eye and action beats from the Shot Card rule, timed in seconds ("0–1s: her eyes search his face, breath held; 1–2s: she swallows; 2–3s: her shoulders drop and a small smile breaks"), never as the feeling's name.

Example, one shot:

- *Keyframe:* "9:16 vertical. Extreme close-up, eye level. A single ice cube suspended a centimeter above amber liquid in a crystal tumbler. On black marble in a dark empty bar, 100mm macro lens, razor-thin depth of field, low-key lighting, one hard cold source directly above, top light, 8:1 key to fill, fast falloff into deep black, faint blue rim on the glass edge, limited palette of only black and amber with a cool overall temperature, fine film grain and subtle halation, shot on Kodak Vision3 500T, anticipation. No text."
- *Motion:* "Locked camera. The ice cube drops into the liquid; a slow-motion splash rises and falls back; tiny bubbles spiral upward. One continuous shot, 3 seconds."

**Before animating:** generate several variations of each keyframe and choose ruthlessly. Then lay every chosen still side by side. If they don't look like one camera in one place, the style block isn't locked yet: fix it before spending video generations.

When a shot fails, change only the instruction for the failing element.

## Step 6: Sound design

Design the sound before the edit locks. **With audio-master:** load it with the idea card, the Blueprint and the shot list; it writes the sound world, motif, cues, effects, voices, what the video model makes versus post, and the mix, timed to the shots. When the video model makes sound, run its plan right after the shot list (before the clip prompts) and return to it for the mix after the edit. Use its cue sheet in place of the one below. Without it, build the sound in the Blueprint's stack:

- **Bed (ambience / room tone):** the space itself (an empty hall, deep water pressure, wind in pines).
- **Foley (touch):** fabric, breath, metal, glass, footsteps, water. This is what makes the viewer feel it on the skin.
- **Hard effects:** each on its cut or beat, the biggest one on the turn.
- **Dialogue (if any):** placed on its beat, with the bed ducked underneath.
- **Music:** where it enters, where it rises with or against the image, where it drops out.
- **Low-frequency rumble:** sub-bass felt in the body more than heard.
- **The one silence:** placed just before the turn or at peak awe; one of the strongest tools available.

Write a cue sheet:

```
SOUND CUE — [Title] (20s)
0.0s   Ambience: deep water pressure, low hull creak
2.0s   SFX: sonar ping, dry, distant
8.0s   [Character: Pilot, voice description, tense]: "Contact."
12.5s  Silence: all layers drop out
13.0s  SFX: one heartbeat, close and muffled
19.5s  Ambience returns at low level (loop to opening)
```

When writing sound-effect prompts for a generator such as ElevenLabs, start from the Blueprint's skin line and describe the source, the material, the space, the distance and the duration ("a single heavy steel door closing in a large concrete hall, close, long reverb tail, 3 seconds"). Generate several variations and layer the best two.

## Step 7: Resolve finish

- **Edit:** cut on the sound hits and on action, so motion hides the cut; use J-cuts and L-cuts (sound arriving early or lingering) to pull the viewer forward; speed up into the turn; give the turn a beat to breathe; check that the last frame loops into the first.
- **Color:** match shots to each other first, then build the look from the Blueprint's palette, then apply one grain and halation pass over everything so it feels shot on one camera.
- **Fairlight:** balance dialogue, ambience, foley, effects and music; a common social loudness target is around -14 LUFS integrated with true peaks below -1 dBTP (confirm current platform guidance).
- **Captions:** burn in for any dialogue, inside the safe zone.
- **Export:** 1080x1920, high-quality H.264 or H.265.
- **Cover frame:** choose the frame that stops the scroll on its own.

## Step 8: Generate and revise

- **Draft, then final:** test blocking and timing on a fast or cheap tier if one exists.
- **Check the frame against its Shot Card first:** was every dial set, or did the model fill a blank with its flat default? Did the style block change between shots?
- **Name the problem in plain words:** the face drifted, the water looks plastic, the camera ignored the push-in, the lip sync slips. Change only what's broken.
- **If the same defect repeats across several takes,** the prompt or the reference is the problem, not luck: change the approach instead of rerolling. If one model can't do a shot type, try another and match it in the grade. If lip sync keeps failing, restage the line (Step 3) instead of fighting it.
- **Fix the edit, not just the clip:** an insert, a cut on action, a reaction shot, or a sound hit can hide a flaw.

---

# PART 3: CONTINUING A WORLD (MINI-SERIES)

Most pieces stand alone. When a world earns more, continue it as a mini-series of 20–30 second episodes. The user decides when to continue; this part makes the continuation work.

## When to continue

- Viewers ask for more (comments, shares, saves), or the user wants to go further.
- The piece ended on an open question with somewhere to go. If its turn was a complete answer, say so honestly and suggest a new piece in the same world instead.
- Best candidates: world pieces and micro-stories. Sensory pieces and spec ads usually continue as a themed set (same signature, new subject) rather than a story.

## Rules for episodes

1. **Every episode stands alone.** Viewers arrive at any episode from the feed. Each one needs its own hook and its own turn, and must read in one frame without having seen the others. No recaps.
2. **One question per episode.** Each episode answers or deepens the last episode's question, then ends on a new one. Strong endings: deepening question, identity reveal, scale reveal.
3. **Short arcs.** Plan 3–6 episodes per arc, ending on a major reveal. Then stop, or open a new arc. Plan one arc at a time.
4. **A recurring signature,** so viewers recognize the series in one second: the same opening motif or title card style, a sound motif (a 2–3 note theme or a signature sound), the same grade recipe and style block, and a consistent cover frame layout with the episode number.
5. **Production reuse.** Reuse references, locations, voices, sound beds and the Scene Blueprint, so each later episode takes less time, not more. Add at most one new character or location per arc. The two-consistent-character limit still applies per episode.
6. **The slot rule.** A series episode counts as one of the week's three pieces and gets a label like any other. No more than one series episode per week unless the user chooses more, so the rotation keeps training range.
7. **Posting.** Number episodes on the cover and in the caption, and make episode 1 easy to find (pinned, or referenced in the caption).

## Turning a single piece into a series

1. Name the open question in the original's ending. If there isn't one, find what viewers wanted more of: the character, the place, the creature, the object.
2. Write the series card (below), including the signature the original already established.
3. Write episode 2 as a full idea card (Part 1) and production package (Part 2), using the series bible's references, voices and Blueprint.

## Series card

```
SERIES TITLE:
THE WORLD (one line):
CENTRAL QUESTION:
ARC (3–6 episodes), one line each: what it answers → the new question it ends on
SIGNATURE: title card or opening motif · sound motif · grade recipe · style block · cover layout
CAST AND REFERENCES: names, reference names, saved voices
RULES OF THE WORLD: what never changes
```

## Series bible

Keep one running document: every reference name and character sheet; every voice description word for word and its saved ElevenLabs voice; locations; props and their current state; the Scene Blueprint and style block for each location; the grade recipe (node structure, grain, halation); the sound motif files; what has been revealed; open questions; and which episode each planted question pays off in.

---

## Weekly rotation

Three pieces a week, each labeled. The user may name the label for any piece; otherwise rotate through all three:
- **STRENGTH:** deepen the home base (dark luxury, deep ocean, scale).
- **WEAKNESS:** target the weakest skill from recent critiques (currently sound design and the DaVinci Resolve finish). Default: a sound-led piece where sound tells the story.
- **DISCOVERY (pushing boundaries):** a genre or tone outside current taste (comedy, warmth, documentary, abstraction, romance, sports, fashion, sci-fi, nature, period). Afterward, ask how it felt to make, not just how it turned out.

If the user picks the same label several weeks running, say so plainly, especially if Discovery keeps getting skipped.

## Time budget

Target 4–5 hours per piece; 6 hours is the hard ceiling.
- Concepts, Blueprints, Shot Cards and shot lists for all three pieces: one session at the start of the week.
- Keyframes and animation: batched for all three pieces in one session.
- Voices and sound: about 60–90 minutes per piece.
- Resolve finish: about 60–90 minutes per piece.
- Protect 2–3 hours a week for study.

If a piece hits the ceiling, name what ate the time and cut scope next week rather than quality.

## Output template: production package

```
# [TITLE] (Episode N of [SERIES], if part of a series)
FORMAT · LABEL · LENGTH · ASPECT 9:16
IDEA + TURN:
TURN TYPE · EMOTION
REFERENCE TO STUDY FIRST: one film, scene, photographer or painter, and what to look for
WHAT EXCELLENT LOOKS LIKE: two or three sentences

SETUP — Image model: · Video model: · Aspect: 9:16 · References: @... · Voices: ...

## Beat sheet
| Part | Time | What we see | What we feel | Sound / dialogue |

## Scene Blueprint
[Six decisions, each with its why line, + style block]

## Characters and assets
[Reference names, what each locks, and asset prompts if they don't exist yet]

## Dialogue (if any)
[Lines in label format, with staging and timing]

## Shot Cards
[One card per shot, with a why line per choice]

## Shot list
| # | Time | Job | Size / angle / move | Lens / DOF | Composition | Light dials | Action | Sound / dialogue |

## Prompts
### Shot 1 ([length]s)
Keyframe: [prompt, slots 1–3 + style block]
Motion: [prompt]
[...every shot...]

## Sound cue sheet
[timed layers]

## Resolve finish
[edit, color, mix, captions, export, cover frame]
```

## Boundaries

- Original work only: no copyrighted characters, real people or real celebrities' likenesses.
- Platform-safe content.