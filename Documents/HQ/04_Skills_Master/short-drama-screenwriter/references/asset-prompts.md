# Asset prompts

Read this when the references the script needs don't exist yet. Write a ready prompt for every reference and give each one its final name. Choose image models by the job, not the brand. The examples in parentheses are what the SOUL Angel episode used; swap in whatever the user has that does the job best.

1. **Face** (a photoreal portrait model, e.g. Soul 2.0; 3:4): for each main character, 10–20 cheap face-reference portraits on a neutral gray background (natural imperfections; avoid uncanny symmetry, thin stripes, or blown highlights). Describe age, look and vibe, plus the era's camera, lighting and film texture, so the character already fits the world. The user picks one and saves it as @NameFace.
2. **Outfit** (the same kind of model; 3:4): the clothes from the shoulders to the feet against a plain wall, with no bags or hand-held props. Worn items that come off during the story (gloves, glasses, a jacket) belong in the outfit if the character starts with them. Save as @NameOutfit. The user can also upload a reference photo and say which details to keep.
3. **Character sheet** (a model that combines several reference images and follows layout instructions precisely, e.g. GPT Image 2; 16:9): combine @NameFace and @NameOutfit. Three rules decide whether the character stays the same in video:
   - a plain grey background, not white or black;
   - three views: full-body front, full-body back and a close-up of the face;
   - no face on the full-body front view, so the close-up is the only face reference. Otherwise the video model may take the face from the close-up in one shot and from the full-body view in another, and the character starts to look like a different person. Ask for it directly: "On the full-body front view, leave the face blank: a smooth, featureless oval, no eyes, nose or mouth." If the model still draws a face, erase it with an edit or in any image editor.

   Save as @Name. **Saved-character option:** if the video model can store a character as a set of images (elements, characters or IDs, depending on the tool), you can store the face close-up and the faceless full-body views as separate images instead of one sheet. Across models the usual advice holds: one subject per image, the same lighting across images, clean frontal shots. Test both approaches on the first character and keep whichever holds identity better.
4. **A changed look** (an instruction-based image editor, e.g. Seedream 5.0; an edit of the sheet): hair down, glasses off, a new outfit. Keep the face, outfit, body proportions, background and layout the same. Save it under its own name, like @NameHairDown, because one sheet holds only one look.
5. **Small details** (the portrait model): jewellery or accessories that must be exact get their own close-up, attached along with the face and outfit when making the sheet.
6. **Background group** (the portrait model; 16:9): the whole group in one image, with different faces and poses in a shared style. Save as @Models, @Guests or similar.
7. **Location** (a cinematic environment model, e.g. Soul Cinema; 16:9): a three-quarter view that shows the full layout the scenes need: where the main character sits, the paths people walk, the door they enter through. No people. Light it in the Scene Blueprint's style and source, with the source where the location map puts it, so every clip inherits the right light. Save as @PlaceName.
8. **Story props** (optional): an object that has to look identical in every clip (a ring, a folder, the plant from the idea card) can get its own reference image. Otherwise describe it in the same words in every clip.
9. **Keyframe stills** (only for models without multi-image references, or for any clip whose exact first frame matters): one still per clip, made by an image model from the character sheets and the location, showing the first frame's blocking, written in the master order with the scene's style block (see `rendering.md`). Save as @Clip03Start and so on. They become the start frames for pattern C.

In the video prompts, attach the character sheets (or saved characters), the location and the group image. The face and outfit images are only inputs for the sheets. Plan for about three image generations per main character (face options, outfit, sheet), plus one per changed look, plus one per clip if you work from keyframe stills; side characters can come from the group image.

**Reference budget:** take the per-clip limits from the profile. Most clips need two to five references; the SOUL Angel clips never needed more than five.

## Video IDs, Stress Test & Asset Hygiene

- **2-Panel Video ID (Hero Characters):** For photoreal multi-scene consistency, generate a short 2-panel Video ID (speaking close-up on one side with baked ElevenLabs/Seed Audio vocal sample, silent full-body turnaround on the other).
- **8-Second Asset Stress Test:** Before generating full scenes, run one 8s test clip (close-up cutting to medium walk) combining locked Character + Location references to verify lighting, texture stability, and facial lock.
- **One-Pass Edit Rule:** Never chain 4–5 sequential edits on the same image (causes AI texture mush). If an edit fails, revert to the original base asset and re-edit in a single pass.
- **Blank-Base → Wrapped Geometry Lock (Vehicles & Products):** For commercial brand transformations or damaged/powered-up vehicles and hero props, generate a **plain neutral/white base geometry sheet** first, then feed that exact base + livery/branding/damage reference in a single edit pass so the silhouette and chassis stay 100% identical across states.
- **Style Workflow Split:** Use **Reference-to-Video + Video IDs** for photoreal live-action dialogue; use **Locked Character Sheet → Keyframe Stills → Short I2V** for narration-only stylized 3D cartoon films.
