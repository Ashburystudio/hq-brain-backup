# Model profiles

Read this before writing clip prompts. A profile is a short record of what the target video model can do. Never fill it from memory alone, because video models gain and lose features with every version. Take it from the user, from the tool's current documentation (search the web if you can), or from one or two test generations. Record it in the series bible with its date, and check it again whenever the model version changes.

## What to find out

| Capability | Find out | It decides |
|---|---|---|
| Clip length | Minimum and maximum seconds per generation, and the step size | How scenes split into clips |
| Aspect ratios and resolution | Native ratios, maximum resolution, fast or draft tiers and their limits | Framing, crop plan, draft-versus-final passes |
| Input modes | Text-to-video, image-to-video (start frame), start and end keyframes, multi-image reference, video reference, extend or continue | Whether identity comes from references or from keyframe stills |
| Mode combinations | Which modes work together in one generation | The mode chosen per clip |
| Reference system | How many images, videos and saved characters per clip, and how prompts point at them (@name, "image 1", upload order) | The ACTIVE REFERENCES syntax |
| Character persistence | Saved characters, elements or IDs, and whether a voice can be bound to them | Whether to build sheets, saved characters or both |
| Audio | None, ambience and effects only, or dialogue with lip sync; languages and accents; voice reference | Whether SOUND and dialogue go in the prompt or into post |
| Multi-shot behavior | Does it cut on its own inside a clip? Can cuts be scripted at stated seconds? | Long take versus scripted cuts |
| Prompt dialect | Long structured blocks, natural prose, separate fields or short keywords; the length limit | The render pattern |
| Negatives | Is there a negative-prompt field? Which negative phrasings does it respect? | How locks are phrased |
| Camera control | Text only, camera presets, motion paths or brushes | How CAMERA is expressed |
| Known weak spots | Hands, on-screen text, faces in profile, fast choreography, crowds, water, long dialogue | Which beats to restage or cover with inserts |

## When a capability is missing

| Missing | Do this instead |
|---|---|
| Native audio | Generate silent clips and write a SOUND CUE SHEET for each one. Record dialogue with a voice tool (for example ElevenLabs) from the same voice descriptions, then lip-sync it with a dedicated tool, or stage lines over shoulders, on reactions and on hands so sync matters less. |
| Dialogue with lip sync (ambience works) | Generate ambience and effects in the model and dialogue in post. Keep "she speaks" in the beats so the mouth moves, and time the beat to the recorded line. |
| Voice reference | Use the identical voice description every time, and fix drift in post with voice changing or dubbing, so one character keeps one voice. |
| Multi-image references | Either build identity into keyframe stills (character sheet plus location in, still out) and animate with pattern C, or use a **6-frame throwaway reference sheet** (`2520×1080` numbered panels of cast + 2 face CUs + locations + props as the start frame, prompted to hold ~6 frames then hard cut and never return, trimmed off in the edit). To land cleanly on an approved shot, pass Frame 1 of that approved shot as the **end frame**. |
| Saved characters | Attach the same character sheet again in every clip, and favor medium and close shots, where faces hold best. |
| Long clips (maximum 5–10 s) | One beat per clip and more clips; the edit carries the scene. For continuous action, use the last frame of clip A as the first frame of clip B. |
| Scripted cuts | One shot per generation; every cut happens in the edit. |
| Control over automatic cuts | State "one continuous shot, the camera never cuts," or shorten the clip. |
| A negative-prompt field | Positive locks only. |
| Room in the prompt | Compress in this order: drop PHYSICS, then PACING, then fold PERFORMANCE into the beats, then shrink the LOCATION MAP to what the shot sees. Never drop the references, the first frame, the beats or the locks. |

## Example profile: Seedance 2.5 (ByteDance)

Recorded in October 2026 from platform documentation (Hedra, fal, Scenario, Luma), about three months after release. Platforms expose different subsets of the model, so check the one the user generates on, and verify before relying on any of this.

- **Clip length:** 4–30 s in whole-second steps, generated in one pass, or Auto, which matches the longest reference video. Longer sequences come from extension (forward from the last frame, or backward into the first). A 180-second "ultra-long" mode has been seen in beta on Jimeng; treat it as unavailable.
- **Resolution:** 480p for drafts, 720p and 1080p for finals on most platforms. A 4K variant has been announced for film work; confirm it exists where the user generates before planning around it. Tiers (Pro, Fast, Mini) are announced or rolling out; check what each one changes.
- **Ratios:** 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 and adaptive. First/last-frame, edit and extend modes inherit the input's ratio and can't be set separately.
- **References:** up to 50 per generation: 30 images (each up to 4K), 10 videos (30 s combined), 10 audio clips (30 s combined). The recommended working range is much smaller: 1–8 image subjects and 1–5 videos. Stability drops as the count grows, so the habit of two to five references per clip still applies.
- **Reference syntax:** `@Image 1`, `@Video 1`, `@Audio 1` in upload order (some platforms write `@image1`). Give each one its role in the prompt, plus exclusions ("@Image 2 defines Lucy's face and cardigan; do not use its background"). Describe each image separately; "@Images 1–4 are the four models" is discouraged. Don't rely on text written inside reference images.
- **Character persistence:** comes from references. No saved-character or bound-voice feature is documented, so attach the same sheets in every clip and keep each character's description word for word.
- **Keyframes:** no separate mode. Inside reference mode, state "@Image 1 is the first frame, @Image 2 is the last frame", or "use @Image 1 through @Image N as keyframes in this order", with other images still supplying characters and props. Keyframes and character references work in the same generation. First and last frames should share a ratio.
- **Audio:** optional native audio, with dialogue, ambience, effects and music written into the prompt next to the event that produces them. The documented inline syntax is `{}` for dialogue, `<>` for sound effects, `()` for music and `【】` for on-screen subtitles. Render the dialogue labels into `{}`, keeping the voice description word for word, and state the language and accent before non-Chinese lines. Audio references can steer a voice or soundscape. Lip sync across a full 30-second take hasn't been independently tested; test one dialogue clip before committing a whole episode.
- **Cuts:** single pass, with no automatic multi-shot behavior; scene changes happen only when written. Use timestamped beats (0–5s, 5–10s), roughly three or four beats per 15 seconds, and close longer clips with an "End state" line.
- **Editing:** supply a source clip as `@Video 1` (under 20 s works best) plus reference images, and describe the change: replace an object, swap a background, change the spoken language, remove music. Timestamps limit the edit to a time range. The output keeps the source's length and ratio (within about 0.3 s). This is the fastest fix for a take that is 90% right.
- **Prompt dialect:** structured sections work best: INTENT, REFERENCES, SUBJECT + EVENT, ENVIRONMENT + STYLE, CAMERA, SEQUENCE, CONSTRAINTS, which maps directly onto pattern A. Its own formula is Subject + Action + Scene + Style + Camera/Cut + Audio. The guidance is "clarity beats prompt density": control only what matters, and don't repeat settings already chosen in the interface. No length limit is documented.
- **Negatives:** no negative field. Avoid long generic negative lists; add a constraint only to fix a specific failure (identity, product shape, background), inside CONSTRAINTS. Because `【】` creates subtitles, leaving it out is the main way to keep captions off; keep "No subtitles." as a lock anyway.
- **Known weak spots:** identity drift, product shape changes, unwanted background people, ignored camera direction, continuity breaks and overly dense action. When a take fails, change only the instruction for the failing area. If the camera ignores direction, simplify the competing camera instructions, or show the move with a video reference or a blockout.

## Example profile: HappyWan Prime (via Higgsfield)

Recorded December 17, 2026 from workshop/creator benchmarks; verify platform UI limits before a long run.

- **Clip length & resolution:** 2–45 s single-pass clips; 480p draft (~30 credits/30s) and 1080p final (~120 credits/30s, ~304 credits/45s) — ~2.5x cheaper than Seedance 2.5.
- **References & audio:** Supports up to 70 reference images; generates native audio and character voices in-clip.
- **Best use cases:** Strong camera dynamics, acting, UGC/handheld formats, multi-look outfit swaps, and 45s vertical dramas.

## Example profile: Meta Muse Video 2 & Muse Image 2

Recorded December 17, 2026 from Higgsfield release testing; verify exact current credits/limits before running.

- **Clip length & resolution:** Up to 30 s at 720p with built-in stereo audio; supports text, image, video, and audio inputs plus editing/extending existing footage.
- **Best use cases:** High contextual reasoning from short 1-sentence prompts, accurate baked-in on-screen text (put exact wording inside the prompt), anime/2D/cartoon/mixed-media (explicitly state what is real vs. drawn), color-swatch relighting, and style-only transfer from reference frames without copying objects.

## Example profile: Kling 4.5 (via Higgsfield)

Recorded December 17, 2026 from Higgsfield ITOKIRI production notes; verify active connector limits before running.

- **Input modes & references:** Start frame and end frame; no native multi-image reference slots yet. Pair with a **6-frame throwaway reference sheet** (`2520×1080` numbered panels, trimmed at the hard cut in post) or keyframe stills; use Frame 1 of an approved shot as the end frame to chain transitions.
- **Prompt dialect & length:** Accepts very long structured prompts up to `32,768` characters (supports multi-scene continuous blocks).
- **Audio & style:** Native dialogue and SFX in-clip (always forbid background music and score separately in post); standout strength in hand-drawn anime and stylized cinema.
- **Known weak spots:** Adds bright flash frames on impacts (trim in EDL), faces can drift toward big round eyes in close-ups (include 2 face CUs on the sheet and describe facial structure in words), stray panel details leak into takes (clean the leaking panel), and music can occasionally appear despite locks.
