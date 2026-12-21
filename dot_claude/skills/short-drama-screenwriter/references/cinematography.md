# Cinematography: Scene Blueprints and Shot Cards

Read this before filling the first Scene Blueprint. It holds the options and starting points for every decision. Starting points are defaults to depart from when the scene's emotion asks for something else, not rules.

## Scene Blueprint decisions

The Blueprint holds what stays identical across a scene's shots, which is why separately generated clips cut together as one camera in one room. The scene's story fields (purpose, turn, point of view, the image to remember) come from the scene outline and are decided first; everything here serves them. Color and light come before the camera, because a grade can be adjusted later but a shot that was never lit can't be relit.

### 1. Rhythm and sound

When audio-master has written the scene's sound plan, use it here and keep only pace and shot count from this section.

- **Pace from the emotion:** dread, awe, luxury, calm → slow (long holds); intimacy, melancholy → medium-slow; tension → slow, then shortening into the payoff; panic, energy, comic timing → fast cutting. Pace sets how often the scene cuts. The model's reliability (one beat per 5–8 s) sets how long each generated beat runs, and the edit can trim beats shorter.
- **Shot count** = scene length ÷ average shot length.
- **Sound stack, in order:** bed (room tone); foley (touch sounds synced to action); dialogue; hard effects on the turn; score (with or against the image, in the world or commenting on it); low-frequency rumble; and exactly one silence, just before the scene's reveal. Plan J-cuts and L-cuts (the next scene's sound arriving early, this scene's lingering) to pull the viewer forward.
- **Skin line:** temperature, texture and weight in a few words. These become the sound prompts.

### 2. Color

Two or three colors, and ban the rest. Starting points: luxury, desire → black and gold; dread, the unknown → abyssal blue-black with one warm accent; urban loneliness → neon noir; grief, grit → desaturated; grounded → earth tones; whimsy, nostalgia → pastel; cold menace, power → steel blue-grey. Then choose the harmony (monochromatic for unity, analogous for calm, complementary for tension and separation, used knowingly), a 60-30-10 split with the accent on the character the scene favors, and warm or cool overall. Check value before saturation, and protect skin tones. Across an episode the palette changes only when the story changes worlds; give each color one meaning and repeat it.

### 3. Light (the scene lock)

Exactly one style (high-key, low-key, chiaroscuro, tenebrism, film noir, naturalistic, expressionistic), one primary motivated source placed on the location map (a window on frame left, a ring of mirror bulbs, overhead studio fluorescents), and at most one atmosphere (haze, volumetrics, interactive light). Starting points: luxury → low-key, one motivated source, thin rim; menace → noir, practicals, slatted light; intimacy → naturalistic or soft chiaroscuro; melancholy → overcast or blue hour; clean, optimistic → high-key. Keep the key on the same side and the same color throughout the scene. If the scene's turn changes the light (the lights cut out, a door opens onto daylight), an event in the scene motivates the change; it never drifts between clips.

### 4. Look

Aspect ratio; lens family (spherical, anamorphic, vintage, modern cine); one film stock or camera look. Usually one Look per episode or series, recorded in the bible. Models imitate the look tied to these names, so treat them as style cues and check what comes back.

### 5. Rules

Dialogue scenes live or die on these: the 180-degree line between the speakers (keep the camera on one side, or the spatial logic flips), screen direction, key-light side, the 30-degree rule between cuts of the same subject, and eyeline matches (when a character looks off-screen, the next beat shows what they see, from a matching direction). Write the line side into the LOCATION MAP. Then break exactly one rule on purpose and write why: withhold a face to build anticipation, center a character for power, cross the line at the moment the power flips. A broken rule with a reason is style; without one it's an error.

### The style block

One phrase: the environment, lens family, light style and source, palette, film look and the scene's emotion. It goes into every keyframe still of the scene and anchors the LIGHTING and OPTICS blocks of every clip spec.

## Shot Card decisions

Every beat is a shot, and every shot gets a card: what changes from shot to shot, decided against the scene's Blueprint.

1. **Job.** One sentence: what does this beat show, or make the viewer feel, that no other beat does? If nothing, cut it. In a short drama the job is often a reaction: whose face carries this moment?
2. **Size, angle, movement.**
   - **Size:** extreme wide (scale, isolation); wide (context, the room); medium (body language); close-up (emotion); extreme close-up (intensity, a detail); insert (a prop that carries information, often the plant); two-shot (the relationship and the distance between people); over-the-shoulder (dialogue, eyeline, shared space); POV (complicity). Establish before going close, unless withholding the wide or a face is the broken rule.
   - **Angle:** eye level (honest, equal); low (power); high (small, trapped, observed); top-down (fate, detachment); ground level (intimate with surfaces); Dutch (wrongness, at most once per episode). Angles track power: the character gaining it is shot lower, the one losing it higher.
   - **Movement:** static by default. Move only when a character, an action or an emotional shift motivates it, and use one move per beat (push-in, pull-out, pan, track, crane, handheld, orbit). Combined moves make AI video warp.
3. **Lens.** Match the scene's point of view: wider puts the viewer inside, longer makes them watch. 24mm: context and energy; 35mm: natural storytelling; 50mm: honest; 85mm: intimate, soft background, the default for emotional close-ups; 100–200mm: compressed, voyeuristic, isolating (the one watched from across the room). Shallow depth of field isolates the face that carries the beat; deep keeps the room and its reactions readable.
4. **Composition (one sentence).** The one thing; where it sits (thirds by default, center for power or confrontation); space (lead room in the direction they look, short-siding for unease, negative space for isolation); layers (a foreground shoulder, a doorway, an out-of-focus onlooker, because a flat frame is a beginner tell); geometry (verticals for strength or imprisonment, diagonals for instability, leading lines to the subject). In dialogue, keep each character on their side of the frame, consistent with the 180-degree line.
5. **Light dials.** Always set all four, or the model fills them with a flat default: direction (front: flat; side: drama; back: mystery; top: isolation; under: horror), quality (hard or soft), ratio (2:1 friendly, 4:1 dramatic, 8:1 and up noir), falloff (fast falloff makes pools of light). On faces, add a pattern: Rembrandt for gravitas, butterfly for glamour, split for duality. Soft, slow-falloff light reads glamorous; hard top or under light reads dangerous.

The card's answers flow into the spec: size, angle, movement, focal length and depth of field go into OPTICS and CAMERA and the beat's line; the composition note goes into FIRST FRAME AND SPATIAL BLOCKING (first beat) or the beat itself; the dials go into LIGHTING, where the style and source stay word for word from the Blueprint and only the dial words change per beat.
