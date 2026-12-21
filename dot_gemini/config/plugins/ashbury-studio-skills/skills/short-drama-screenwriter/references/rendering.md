# Shot spec and rendering

Read this before writing the first clip prompt. If a prompt-writer skill exists for the target model (for example a Seedance or Kling prompt-writer skill), use it for the render, because it knows that dialect better than any general rule; the shot spec below is still the input you give it. For video-prompter-2, follow the handoff in SKILL.md 6F: give it the spec and it writes the whole clip prompt.

## The Director's Shot Spec

Every clip gets a spec in these blocks, in this order, using only the ones the clip needs. The spec is model-neutral; the render patterns below turn it into the model's prompt.

- **SPEC LINE:** aspect ratio, "Stereo." when the model makes audio, "No subtitles.", and "No background music." if the scene has none.
- **SCENE CONTEXT:** what happens in the clip, in three to five sentences, including its emotional turn.
- **ACTIVE REFERENCES:** every reference by its exact name with one job each, plus what to preserve: "@Lucy defines the accountant. Preserve the face, the loose bun and the grey cardigan." Don't describe again what the image already shows, because long appearance text competes with the reference and drifts the face. State small critical details (a logo, label text, an exact color) as preserve lines.
- **LOCATION MAP:** where the furniture, doors, windows, paths and the key light source are, where the camera stands, and which side of the 180-degree line it keeps to.
- **FIRST FRAME AND SPATIAL BLOCKING:** who is where in the first frame, left and right from the camera's view.
- **FORMAT MODE:** a long take that never cuts, or beats with cuts at stated seconds; real time or slow motion.
- **OPTICS and CAMERA:** the Blueprint's lens family and film look, then per beat the Shot Card's size, camera behavior, focal length or lens feel, depth of field, height and distance, and why the camera moves.
- **BEATS:** whole-second ranges, each with its framing, its camera behavior and one action, like "4–7s: Close-up, locked camera. Lucy lifts her face into the light." Repeat each character's short identifier in every beat ("Lucy, the accountant in the grey cardigan") so nobody drifts when the shot changes. Dialogue goes inside the beat where it's spoken, in the label format.
- **PERFORMANCE:** what each face and body does while others speak.
- **PHYSICS:** how bodies, fabric, hair and objects move.
- **LIGHTING:** the Blueprint's style, source and atmosphere word for word, the same in every clip of the scene, then each beat's dials where they change.
- **PACING:** how time should feel: a slow build, a quick cut to the reveal, a three-second hold on the last frame.
- **SOUND:** only what the model renders inside this clip, taken from the scene's sound plan (audio-master's in-clip versus post decision); everything made in post stays out of the prompt. Room tone first, each sound effect as its own sentence on its beat, then music with an entrance and a change, or "No background music." Place the scene's one silence.
- **POSITIVE LOCKS:** what must stay true in every shot: "the room is identical to @CastingRoom", "only the quoted lines are spoken", "the cast is exactly the three listed characters", "a limited palette of only [color A] and [color B]", and "the assistant reads clearly as staff" where someone must not be mistaken for someone else.

## Render patterns

Pick the pattern the profile calls for. If you don't know the model, use A: most current models accept it, and it compresses easily into B or D later.

**A. Structured blocks:** for models that accept long, structured prompts with references, especially those with native audio. Write the spec's blocks in order, in plain text, each with its label. Point at references in the model's own syntax (@name, "image 1", or upload order).

**B. Cinematic prose:** for models that respond best to natural language. One or two paragraphs, usually 80–250 words, in this order: format and shot type; who (by reference) and where; the action beat by beat with timing ("at first", "then", "in the final seconds", or seconds if the model honors them); camera and lens; light; sound and quoted dialogue; then the locks as plain statements. Shrink the location map to the one or two details the shot actually sees.

**C. Keyframe animation:** image-to-video from a still that already shows the right people in the right place. The image defines who and where; the prompt defines only what changes: motion, performance, camera, timing and sound. Don't describe appearance at all, because it fights the image.

**D. Compact or field-based:** for models with short prompt limits or separate fields (prompt, negative, camera, audio). Put each block's essentials in its field, compressing in the order given in `model-profiles.md`.

**The same beat in three patterns.** Spec beat: *4–7s: Close-up, locked camera, portrait lens, shallow depth of field. Lucy, the accountant in the grey cardigan, lifts her face into the window light; behind her, out of focus, Etienne stops mid-step.*

- **A:** the beat goes into BEATS exactly as written, with LIGHTING, SOUND and LOCKS in their own blocks.
- **B:** "Close-up of @Lucy, the accountant in the grey cardigan, locked camera, portrait lens with shallow depth of field. She slowly lifts her face into soft window light from frame left. Behind her, out of focus, @Etienne stops mid-step and turns his head toward her. Quiet room tone, the faint hum of studio lights. No subtitles."
- **C:** "Locked camera. She slowly lifts her face into the window light; behind her, the out-of-focus man stops walking and turns his head toward her. Quiet room tone. No subtitles."

## Keyframe stills in the master order

When frame-composer is in use it writes every keyframe still, and this section is only a check on its order. Otherwise, when an image model makes a still (a pattern C start frame or a keyframe asset), write it in the order models weight most: (1) shot type: size and angle; (2) subject by reference, with what to preserve; (3) the action frozen at that frame; then the scene's style block: (4) environment; (5) lens: focal length, depth of field, lens family; (6) light: style and source, then this shot's dials, then atmosphere; (7) palette and temperature; (8) film or camera look; (9) the scene's emotion as one word, last, after everything visible. Slots 1–3 change per still; 4–9 are pasted word for word. Before animating, lay a scene's stills side by side: if they don't look like one camera in one room, the style block isn't locked yet.

## SETUP line and sound cue sheet

Put a SETUP line above every rendered prompt:

```
SETUP — Model: [name and version] · Duration: 24s · Aspect: 9:16 · Mode: [multi-reference / start frame / keyframes / text] · References: @Lucy, @Etienne, @CastingRoom (in upload order) · Audio: [native / silent, see cue sheet]
```

When sound is made in post, add a SOUND CUE SHEET under the prompt, timed to the clip (when audio-master has written the audio script, copy this clip's rows from it):

```
SOUND CUE — Clip 3 (24s)
0s   Room tone: large empty studio, faint hum of lights
4s   SFX: heel catches on the floor, a sharp scrape
6s   [Character A: Lucy, junior accountant, speaks English with a soft London accent, quick and nervous]: "I'm so sorry."
18s  Music in: a single low piano note, sustained
24s  Hard cut to silence
```
