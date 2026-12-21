---
name: frame-composer
description: "Design every keyframe of a film, ad or short as a composed work of art, and the keyframes as one connected sequence that carries the chosen story in pictures (value plan, composition, light, palette, shot-to-shot links), then write each image prompt with full camera, lens, light and film craft. Use for keyframes, storyboards, shot sequences, visual storytelling, or stills that should look like paintings or award-winning photographs."
---

# Frame Composer

Turn a shot list, script or scene into a sequence of keyframes where every frame could hang on a wall without its story, and every frame cuts into the next as one film. Where the story allows, the pictures carry it too, so less of it depends on words. This skill designs the frames and writes their image prompts.

Most AI keyframes fail in three ways: each still is prompted alone, so the sequence looks like stills from different films; each still is described but never composed, so the model falls back to a centered subject in flat light; and the frames are beautiful but say nothing about the moment they belong to. A beautiful frame is decided before it is prompted: its values, its shapes, where the eye goes first, and what it rhymes with in the next shot. Art comes first; the story rides inside it.

## Inputs

Use whatever exists: a screenplay, the screenwriter's Scene Blueprints and Shot Cards, a shot list, or a scene described in chat. Keep every decision the user or the Blueprint has already made (palette, lens family, light source, aspect ratio). If the story's location map exists, every frame obeys it: positions, facing directions and light sources come from the map, never from what would look nicer.

The story is already chosen (by the user, the idea bank or the script): serve it, never change it. If the screenwriter's Turn Map exists, use each turn's PICTURE line as that frame's starting idea. Use each Scene Blueprint's STYLE BLOCK word for word as the look lock; never write a second one. Name frames by clip and beat (Clip 3 · Beat 2), the address the clip and the sound cue share.

Works in any style: photoreal, 3D animation, stop-motion, anime, painterly. The rules below are about light, shape and value, which every style has.

## Step 1: The sequence plan (once per film or scene)

Decide what holds the frames together before designing any one of them.

**Story in the frames (adapt, don't force).** Read the story as it is and note the few places a picture can carry it: the turns, a reveal, a shift in who holds power. Then pick only the tools this story invites, as many or as few as fit:

- **A visual motif** whose state changes with the story (pins in her hair, then scattered on the floor; a door shut, then open).
- **Power in the composition:** height in frame, size, who stands in the light, who looks down at whom.
- **Withhold, then reveal:** what stays off-screen, in shadow or seen from behind until one frame shows it.
- **A rhyme between two frames,** such as the first and the last, when the story's ending calls for an echo.

None of these is required. If a story plays best in its dialogue or its performances, the frames stay beautiful and true to the moment, and that is enough.

1. **Look lock.** One style block: medium and style, lens family, light style and primary source, palette, texture and film look, atmosphere. Paste it word for word into every prompt; never retype it.
2. **Color script & act polarity.** A palette per section (two or three colors each, with hex codes and what each color means) and the one rule for when an accent color is allowed. Assign **opposing palettes per act** so cinematography carries the story arc silently, and anchor the **0–2s hook frame on one saturated hero accent** popping against a darker field. A color that carries the story (a climax color, a character's color) appears nowhere else. For multi-timeline pieces, assign **Era-Coded Lighting Anchors** (one exclusive palette/lighting signature per timeline) so sub-second cross-cuts stay legible without date chyrons. For prestige weight/darkness, use **Pinpoint Practical Chiaroscuro** (`70–85%` zero-fill shadow + tiny practical speculars + fog occlusion) to eliminate CG/AI midtone sheen.
2b. **Character Visual Shield check.** Confirm whether photoreal bare faces are worth the consistency risk, or if the project uses a **Visual Shield** upfront (clay, caricature, masks, opaque helmet visors, silhouettes, or sub-second cut cadence) to eliminate uncanny drift by design. Apply **Bare-Face Rationing (`<= 10%` of shots)** on masked/armored epics to maximize human gravitas on reveal shots. When opening an awe/dread piece, consider an **Inverted-`Q1` Prestige Hold** (`1–2` cuts in `Q1`, `8–12s+` linear heavy-inertia camera over Visual-Shielded subjects with progressive fog/light emergence — never bare talking AI faces).
3. **Value script.** For each section, the dominant value: low-key (mostly dark), high-key (mostly light) or mid. Change it only when the story changes.
4. **Scale ladder.** Plan how shot sizes move through each scene: establish wide, move closer as emotion rises, return wide for release or for a final image. Two frames of the same size and angle never cut together on the same subject.
5. **Rhymes.** Pick two or three visual rhymes: a shape, composition or color that returns at key moments (the opening frame mirrored in the last, a circle that recurs, a figure always placed in the same third). Rhymes are how a sequence feels authored.
6. **Anchor frames.** One anchor per section. Design and approve these first; every other frame in the section is judged beside its anchor.

## Step 2: The frame card (every shot)

Design each frame with these decisions, one line each. They are the art; the prompt only carries them.

1. **Job.** What this frame makes the viewer feel or understand (and its turn ID, if it carries one).
2. **Value plan (notan).** Reduce the frame to two or three values: which shapes are dark, which are light, roughly what share of the frame each takes (for example 70% dark, 25% mid, 5% light). The frame must read at thumbnail size with color removed. The lightest value and strongest contrast sit at the focal point.
3. **Focal hierarchy.** One primary point of interest and at most one secondary. Name how the eye gets there: value contrast, color accent, sharp edge, leading line, isolation in negative space or a face. Everything else is subordinate: softer, darker or less saturated.
4. **Armature.** The underlying structure: rule of thirds, golden section, center symmetry, strong diagonal, triangle, S-curve, L-shape, frame within a frame, or a horizon line placed high or low. Say exactly where things sit in frame (subject in the lower right third, horizon at the lower fifth, figure one tenth of frame height).
5. **Shapes and space.** Big, medium and small shapes; simple readable silhouettes; negative space treated as a shape with a job. Avoid tangents (edges that just touch), mergers (a head against a pole) and accidental centering. For **action / combat hit-stops**, stage freeze-poses against **desaturated steel-blue, grey concrete, or white mist pockets** with strict **warm-vs-cool fighter separation** (and distinct left/right weapon hues if wide) so silhouettes read in `<0.2s`. For faction hierarchy or crowd combat, use **Equidistant Diagonal Hierarchy & Kinetic Dissonance** (uniform character spacing along strong diagonal terrain vectors + eerily graceful motion on brutal foes) and snap **`90°` God's-Eye Radial Resets** overhead mid-melee to clear crowd chaos into clean geometry.
6. **Depth.** Foreground, midground and background layers, and how depth reads: overlap, scale, atmospheric haze, focus falloff, value falling lighter with distance.
7. **Light.** The motivated source from the map, its direction, quality and ratio, and the shape the light makes (a pool, a shaft, a rim, a silhouette). Light designs the frame; it does not merely illuminate it. For high-chaos combat or surreal worlds, deploy **Diegetic Weapon-Light Polarity** (self-luminous hero weapons casting overexposed white-gold key light against crimson-black shadow to survive `2.5×` flash blur), **Anti-"Cold Wet Swimsuit" Scene-Flips** (invert lighting polarity across adjacent sequences), and **Optical Band-Stripping** (prompt physical IR/blue-green channel stripping instead of flat color LUT tinting).
8. **Edges.** Hard and sharp at the focal point, softer or lost elsewhere.
9. **Color.** The section palette with a 60-30-10 split; saturation highest at the focal point; warm against cool for separation.
10. **Link.** How this frame connects to the shots on either side: screen direction, eyeline match, light side kept, the shape or color it hands to the next frame (a match cut), where it sits on the scale ladder, and the motif's state if the story uses one. For high-concept trailers and multi-era cuts, deploy: **Foreground-Anchor Temporal Match-Cut** (lock cockpit/hood geometry across 1-frame era leaps), **Optical Mask Vignettes** (binocular/porthole/tunnel masks framing scale + hiding AI edges), **`0.5s` Diegetic Lore Micro-Inserts** (patches/gauges instead of chyrons), and **Visual-Only Blackout Bridge** (`1.5–2.5s` `#000000` picture under continuous audio before an unmasked face reveal to erase AI seams and double gravitas). For bright/cold biomes or psychic ruptures, swap `#000000` blackouts for **Whiteout (`#FFFFFF`) & Mist-Veil Dissolve Bridges** (`1`-frame hard whiteout or snow/mist dissolves across huge spatial leaps). Anchor macro scale via a **Sensory Micro-to-Macro Cold-Open** (`5s` tactile macro texture before wide army scale), escalate mythic power via **Solo → Terrain-Fracture → Kaiju → Horde → Eyes-ECU**, and track multi-beat arcs with a **3-Stage Celestial / Environmental Progress Meter** (evolving sky/eclipse cutaways encoding Tension → Climax → Resolution).
11. **Borrowed principle.** One principle borrowed from a painter, photographer or cinematographer, named as a principle, not a copy (for example: a Friedrich-style figure seen from behind against an immense landscape; Hammershoi's single window light in a near-empty room; Sugimoto's horizon dividing the frame into two calm fields).

## The art library

Reach for these when designing; each is a principle, not a look to copy.

**The monumental school (Villeneuve, Deakins, Fraser, Young).** Strip the frame to a few strong shapes. Let scale tell the story: a tiny human against vast architecture, landscape or sky, with negative space as the dominant shape. Use a near-monochrome palette per sequence with one accent. Light from one strong source, often top or back, shaped by haze, dust, rain or snow so light has volume. Faces and figures often half in shadow or in silhouette. Prefer symmetry and hard geometry for power, low horizons for the sky's weight, high horizons for the ground's. Compose for stillness: a frame that holds for five seconds must be complete when nothing moves. Remove every element that does not serve the frame's job.

**Story in the image (Villeneuve's method).** Let one image carry what a line of dialogue would: scale says who is powerless, a silhouette says who is unknown, a held wide before a reveal says something is coming. Withhold, then reveal in a single frame. Stay with one character's knowledge. Repeat a composition with one thing changed so the change is the story (the same doorway, empty, then with a figure in it). Cut on new information, not on a line. Borrow the method, not the pace: hold frames long only where the length and the moment allow it. In 9:16, scale runs vertically: a small figure low in a tall frame, the architecture or sky above.

**Painters.** Caravaggio and Rembrandt (one source, deep shadow, the face emerging); Vermeer (soft side light from one window); Hammershoi (emptiness, quiet geometry, a figure from behind); Hopper (isolation, hard light shapes, a figure inside architecture); Friedrich (the figure from behind facing the sublime); Turner (atmosphere dissolving form); Wyeth (vast muted ground, one figure, a high horizon).

**Photographers.** Sugimoto (calm horizons, minimal fields of value); Gursky (scale and pattern); Crewdson (staged suburban twilight, practicals against blue hour); Fan Ho (light shafts and silhouettes in architecture); Saul Leiter (layered color through glass and foreground blur); Todd Hido (lit windows in fog at night).

**Restraint rules.** Fewer elements beat more. One accent color beats three. One light shape beats scattered highlights. If a frame needs a caption to be understood, its composition has not done its job.

## Step 3: The art pass (before writing any prompt)

**The camera-logic check comes first.** Before scoring, place the camera on the location map and check the frame against the real world:
- **Facing:** every directional object (a traffic signal, a sign, a screen, a lamp, a face) points the way the story needs it to point. A traffic signal faces the drivers it controls, never the camera by default. Anything the viewer must read (a lit signal, a sign, an expression) must also face the camera, so put the camera where both are true: usually behind the person the object serves, looking past them at it. If the two can't both be true, move the camera, not the object.
- **Placement:** objects stand where they stand in reality (signals on poles or mast arms at the corners or over the lanes, never in the roadway; cars in their lanes on the correct side of the road; buildings off the road).
- **Nothing unexplained:** no object in frame that a viewer can't place in the story (a light hanging in the middle of the road at the horizon). Cut it or make its place clear.
- **Model habits:** image models turn signs, lights and faces toward the camera, make frames mirror-symmetric, and duplicate objects. When facing matters, state it against the camera in plain words ("the signal's lit lenses face away from camera toward the car", "we see the back of the signal housing") and say how many of each object appear.

Then score each frame card 1 to 5 on: value structure, focal clarity, composition, depth, light design, color discipline, sequence link, and story job. If any score is below 4, change that decision and score again. Then apply the wall test: would this frame hang on a gallery wall without its story? If not, simplify it until it would. Also run Joe Walker's **"Brain-Stemmy" Non-Verbal Image Gate**: confirm hero images trigger primal sensory/emotional circuitry on mute before relying on spoken exposition.

## Step 4: The prompt

Write the prompt yourself, in six blocks, in the order image models weight most. (Image-prompter-2 stays the tool for one-off stills; sequence work doesn't need it.)

1. **Framing:** aspect ratio, shot size, angle, and the layout.
2. **Subject and pose:** by reference with what to preserve, or described with posture and wardrobe by how its surfaces take light.
3. **Action and props:** the action frozen at this frame; every prop grounded in a hand, on a strap or on a surface, so nothing floats.
4. **Environment and depth:** foreground, midground and background, plus one atmosphere cue (breath in cold air, condensation, dust motes, heat shimmer, rain).
5. **Light and grade:** the light as a shape from its motivated source, its direction and ratio, any practicals, the temperature, the section palette and the values.
6. **Camera and finish:** focal length and lens family, depth of field, filtration, shutter feel, film stock and grain.

Close with a short negative line when it helps: plastic CGI sheen, waxy skin, extra fingers, floating props, text.

Carry the frame card into the words the model responds to:

- **State the layout in plain spatial terms:** what sits where in the frame, at what size, where the horizon is, what fills the negative space. Models follow positions far better than composition jargon.
- **State the values:** what is in deep shadow, what is in light, where the brightest point is.
- **State the light as a shape:** "a single hard shaft of low sun from frame left falls across the floor in a long bright band".
- **Paste the style block and the section line word for word.**
- **References carry identity.** When a character, prop or location reference is attached, name it and say what to preserve; describe only pose, position, expression and light, never the face or wardrobe again, because extra appearance text fights the reference. The subject block shrinks to that.
- **Match the style.** For animation or painterly styles keep the block order but drop the photoreal lines (film stock, lens physics) where they fight the look.
- **Translate names and shorthand into qualities.** Use painters and cinematographers as principles in the frame card; in the prompt, describe what the principle looks like. Write "8:1" as "deep shadow on the far side of the face", and never use empty words (cinematic, epic, stunning, masterpiece).
- **Make it physical.** Fight the plastic AI look with one or two optical imperfections (highlight bloom from diffusion, anamorphic oval bokeh and streak flares, motion blur or a frozen splash), surfaces described by how they take light (brushed titanium, matte ceramic, wet basalt, hand-stitched leather), and a film emulsion with real grain.
- **Make the optics agree.** Wide and extreme wide frames sit on 14–24mm; a long lens on a wide frame only to compress a huge background on purpose; depth of field matches the focal length and the distance.
- **Chain the references.** Attach the section's anchor frame for color, light and texture, and the previous approved frame in the scene when light, set or characters must carry over: "match the colour, light and film texture of the anchor; do not copy its composition".
- **Ask for headroom:** soft contrast, no crushed blacks, no clipped highlights, so the frames grade together.

**Optics and finish menu** (pick what serves the frame, never all of it):
- **Lenses:** 14–24mm for space and scale; 35mm natural; 50mm honest; 85mm intimate, soft background; 135–200mm compression; anamorphic for oval bokeh and horizontal streak flares (2.39:1); vintage glass (Cooke Panchro, K35) for warm, soft flares; 100mm macro for surface detail.
- **Filtration:** 1/8–1/4 Black Pro-Mist for highlight bloom; Glimmerglass for sparkle; a polarizer to cut glare on water and glass.
- **Shutter feel:** narrow (45–90°) freezes droplets and sparks; 180° natural blur; wide (270–360°) dreamlike smear.
- **Film and grain:** Kodak Vision3 500T (night, tungsten, halation), 250D or 50D (clean daylight), Double-X 5222 (black and white), Cinestill 800T (red halation on neon), Fujifilm Eterna (muted greens), bleach bypass (desaturated grit); fine 35mm or heavy 16mm grain; medium-format clarity.
- **Camera looks:** Alexa 65 or IMAX for large-format scale, Alexa 35 for skin, Venice for clean night. Models imitate the look tied to these names; treat them as style cues and check what comes back.

## Step 5: The contact-sheet check

Check every generated frame against the camera-logic check first (facing, placement, nothing unexplained), and name any failure before anything else, so it is caught on the first image and not the tenth. Then lay the approved frames of each scene in order beside their anchor. Check the squint test (do the value masses and colors read as one film?), black and highlight levels, light direction, lens feel, texture, the scale ladder and the rhymes. Fix outliers while they are still stills, before any video is generated.

Then glance at the frames in order with no captions. Where a turn could easily read from the picture too (an insert of the plant, a reveal wide, a shift in who holds the light) and it fits the story, suggest it. Don't redesign a strong frame just to explain more.

## Output

1. The sequence plan: the story tools chosen (if any), style block, color script, value script, scale ladder, rhymes, anchors.
2. For each frame: the frame card (one line per decision), its art-pass scores in one line, then the prompt in a code block, with the references to attach.
3. The contact-sheet notes after the frames are generated, if the user shares them.

Keep the frame cards short and specific. They are also how the user learns what made each frame work, so every line names a real decision, never a generic adjective.