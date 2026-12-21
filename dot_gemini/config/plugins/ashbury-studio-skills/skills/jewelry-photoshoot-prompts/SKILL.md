---
name: jewelry-photoshoot-prompts
description: "Use when asked for photoshoot or product-shot prompts: writes 6 Nano Banana Pro jewelry prompts (4 angles + 2 on-model) matched to a supplied product photo and background image."
---

# Jewelry Photoshoot Prompts

Turns one product photo and one background photo into a six-image e-commerce photoshoot for Nano Banana Pro on Higgsfield: four product shots from different angles in one consistent setting, plus two shots of the piece worn by a model. Built for women's jewelry sold online. The same logic works for other small products.

## Inputs

- **Image 1: product photo (required).** If the user sends extra product photos (back, side, clasp), label them Image 3, 4 and so on as additional views of the same product.
- **Image 2: background photo (expected).** Usually a warm, feminine home corner. It sets the location, surfaces, palette and light for all six shots.
- If the product photo is missing, ask for it. If the background is missing, ask once. If the user says to go ahead without it, invent a warm women's home-corner setting, describe it in words in every prompt in place of "Image 2," and say so in the SETTING line.

The SETUP line always tells the user to upload the product first and the background second, so the image numbers in the prompts match.

## Workflow

1. Read the product and write the PRODUCT LOCK.
2. Read the background and write the SETTING.
3. Plan the six shots: angles, placements, model crops.
4. Write the six prompts in the template.
5. Run the checklist.

### 1. Product lock

Study Image 1 closely and write one paragraph naming every visible design fact:
- type (ring, pendant, studs, hoops, bangle...), metal color and finish (high-polish yellow gold, brushed sterling silver, hammered rose gold, vermeil)
- stones: count, cut, color, setting style (claw/prong count, bezel, pavé, channel)
- structure: band profile and width, chain type and link style, bail, clasp, drop length, hinge, charm count
- surface details: engraving, texture, milgrain, hallmark, enamel
- real-world size, estimated (a stud smaller than a fingernail, a pendant about the size of a thumbnail). Models tend to render jewelry too large.

End it with the preserve instruction: "Reproduce it exactly as it appears in Image 1: same shape, proportions, metal color and finish, stone count, size and cut, [prong count / link style / other key features]. Add nothing, remove nothing, redesign nothing."

Paste this paragraph **word for word** into the [SUBJECT] of all six prompts. Identical wording across the set is what keeps the piece identical.

**Only shoot what the reference shows.** If an angle would reveal a side Image 1 doesn't show (back of a pendant, earring closure, inside of a band), the model will invent it and the photo will no longer match the real piece. Pick a different angle, or flag it in PRODUCT READ and ask for another product photo. If any detail is unclear (the far prongs can't be counted), state the assumption in PRODUCT READ so the user can correct it.

### 2. Setting

Study Image 2 and note:
- surfaces and materials (oak table, travertine, linen, plaster wall, ceramic, books, dried flowers, curtains)
- palette: 4 to 6 colors named by material, with approximate HEX
- light: source (window, lamp), direction, softness, color temperature, time of day
- mood

Then design the **placement** for the product shots: one surface from that room (or one that would belong in it) plus at most two or three props a warm home corner would hold, such as a folded linen napkin, a small ceramic trinket dish, a stack of cloth-bound books, a single dried stem, a vanity tray, an unbranded glass bottle or a teacup. Props are always secondary: smaller in frame, softer in focus and lower in contrast than the jewelry, never touching or covering it. Use the same surface and props across all four product shots. Only their arrangement shifts with the angle.

**How the prompts use Image 2.** Image 2 sets the location, materials, palette and light. The camera moves between shots; the room doesn't. Each prompt's [COMPOSITION] says what of the room this angle sees:
- 3/4 and side shots: the piece sits on the placement surface inside the Image 2 room, and the room falls into soft focus behind it, keeping its colors, materials and window light.
- Top-down shots: only the placement surface is in frame, carrying the palette and the light direction.
- Macro shots: the background is a soft blur of the Image 2 palette.
- Model shots: the model is in the Image 2 room, near the placement surface.

Always phrase it as photographing the piece on location in that room, never as pasting the product onto the picture.

Keep the light source fixed in the room (the window stays on the same wall) and describe its direction relative to the camera for each angle.

### 3. Shot plan

**Prompts 1-4: product angles, chosen per piece.** Pick the four views that sell that type, then check every placement against the gravity rules below. Defaults:

| Piece | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Ring | 3/4 hero, low camera: lying on its side, stone turned toward camera | Side profile at table level: setting height, gallery and band profile | Face-up from above: ring held upright in a linen fold or ring-dish slot, looking down onto the stone | Macro: stone and prongs, or band texture/engraving if Image 1 shows it |
| Necklace / pendant | Top-down flat lay: chain in a loose, relaxed curve, pendant centered | 3/4 low angle on the pendant, chain trailing away into soft focus | Hanging: chain draped over the rim of a ceramic dish, a vase lip or a wall hook, showing drop and length | Macro: pendant face, or bail and chain detail |
| Earrings | Pair flat lay from above, mirrored, fronts up | 3/4 on one earring, its partner soft behind | Side profile: drop earrings hung from a dish rim or linen edge; studs lying on their side showing depth | Macro: stone or detail |
| Bracelet / bangle | 3/4 hero: chain bracelet in a loose oval; bangle or cuff lying flat or standing on edge leaning against a book or dish | Top-down: full shape | Side profile: width and thickness | Macro: clasp, link or charm |
| Set | Whole set together | The lead piece alone | A pairing (e.g. earrings + necklace) | Macro of the signature detail |

For anything else (anklets, brooches, hair pieces, non-jewelry), use the same logic: the hero view, the profile that shows depth, the view that shows the whole shape, and the detail that proves quality.

**Gravity and placement rules. Every shot must be physically possible:**
- Every piece rests on something and casts a soft contact shadow. Nothing floats, and nothing balances on a point.
- Rings lie on their side. A ring stands upright only when something holds it: a fold of linen, a ring-dish slot, a ring cone, the gap between two books. Never upright by itself on a flat hard surface.
- Chains drape and pool under their own weight in soft, uneven curves. Pendants lie flat or hang straight down. No stiff, perfect shapes.
- Hoops and bangles stand on edge only when leaning against something.
- Drop earrings hang only from something they could really hook over. Studs lie on their backs or sides, never balanced on the post.
- A pair of earrings is a mirrored left and right.
- State a scale anchor in every prompt (the band about as wide as a fingertip; the stud smaller than the dish's foot ring).

**Prompts 5-6: on-model, no face.** The jewelry is the hero and the body presents it. Crop to the piece:

| Piece | Prompt 5 (close) | Prompt 6 (wider, in the setting) |
|---|---|---|
| Ring | Hand and lower wrist resting relaxed on the placement surface, ring finger toward camera | Hand and forearm in a quiet gesture: on a teacup handle, on an open book, smoothing linen |
| Necklace | Front, from just below the chin to the collarbones, open neckline | Three-quarter neck and shoulder, fingertips lightly touching the pendant |
| Earrings | Side profile of ear, jawline and neck, hair tucked behind the ear, crop below the eye line | Three-quarter from behind, hair loosely up, earring catching the window light, nape and shoulder |
| Bracelet | Close crop on the wrist, hand relaxed | Forearm and hand in a gesture on the placement surface |

Never show eyes or lips.

**The model.** Always an adult woman, mid-20s to 30s. Write one MODEL description and paste it word for word into both prompts. It covers skin tone and undertone chosen to complement the metal (warm golden undertones with yellow gold, cool or neutral with silver and white gold, any tone with rose gold), hand and neck shape, nails (short to medium almond, sheer nude or milky polish, clean cuticles), hair if visible, and wardrobe in soft matte textures from the palette (cream knit, silk camisole, linen shirt). She wears no other jewelry. If the user names a look for the model, use it.

**Skin: describe it as beautiful real skin. Never write "imperfect," "flawed," "blemish" or "defect" in a prompt.** The model turns those words into warped anatomy. Describe real texture instead, choosing what the crop shows:
- hands: fine visible pores, soft creases at the knuckles, faint lines at the wrist, one delicate vein across the back of the hand, natural warmth at the knuckles and fingertips, slender fingers with natural proportions
- neck and collarbones: faint natural neck lines, the soft shadow of the tendon, gentle collarbone definition, fine downy hair catching the light
- ears: natural ear shape, the soft glow of cartilage where light passes through, fine baby hairs at the hairline
- always: a soft real sheen, gentle natural variation in tone, unretouched but healthy and well cared for

### 4. The prompt template

Write every section in full sentences, because Nano Banana Pro reads flowing description better than keyword lists. Every prompt must stand alone, since each is pasted separately.

```
[SUBJECT]
Hero shot of: the exact [piece] from Image 1, [PRODUCT LOCK paragraph]. [Model shots: how it is worn, and that the jewelry is the hero of the frame.]

[COMPOSITION]
[Shot size and angle, camera height, where the piece sits in frame, placement and how it rests, props and their positions, what of the Image 2 room this angle sees, scale anchor. Model shots: the crop and pose.]

[LIGHTING]
[The Image 2 light source, its direction relative to this camera, quality, color temperature; bounce or fill; how the metal's gradient and the stone's sparkle are lit.]

[LENS & CAMERA]
[35mm film SLR, lens mm, aperture, focus point, depth of field, camera height.]

[MATERIALS & TEXTURE]
[Metal finish and what it reflects; stone clarity, facets, color; surface and prop textures; skin texture on model shots; the grain rule.]

[COLOR PALETTE]
[The Image 2 palette named by material with approximate HEX; where the jewelry's color sits in it; white balance.]

[STYLE REFERENCE]
[Genre and medium in words, plus the film stock.]

[QUALITY MARKERS]
[Concrete visible quality cues.]

[AVOID]
[Short list of specific failures.]

[STYLE]
Photorealistic 35mm film product photography · aspect ratio 4:5 · resolution: 2K
```

**Section rules**

- **[LIGHTING]** Metal reflects its surroundings. A large soft source (the window) draws a long smooth gradient across polished metal, so say what the metal reflects. Stones need a small crisp light to come alive: diamonds and clear stones get bright white sparkle with faint rainbow flashes; colored transparent stones glow with saturated color when light passes through them; pearls get soft light, a round soft highlight and visible luster. Add a white bounce card on the shadow side so the dark side doesn't fall to black. Shadows stay soft and warm.
- **[LENS & CAMERA]** Defaults: product shots, 100mm macro at f/8 (the whole piece sharp); macro detail, 100mm macro at f/11 focused on the stone or detail; close model shots, 100mm at f/4; wider model shots, 85mm at f/2.8. Focus is always on the jewelry.
- **[MATERIALS & TEXTURE]** Always end with the grain rule: "Fine 35mm film grain lives in the [surfaces, props, skin] and background; the jewelry itself is rendered crisp and clean, free of grain and noise, with sharp edges and clear stones."
- **[COLOR PALETTE]** Colors come from Image 2, tied to materials and light. The jewelry's metal is the brightest warm (or cool) note in the frame, and a clear stone is the only pure white.
- **[STYLE REFERENCE]** Describe the genre, not people, e.g. "quiet editorial still life for a fine-jewelry home collection, like a page from a calm interiors magazine." Default film stock is Kodak Portra 400 (warm, soft contrast, fine grain). For a cooler or greener background, use Fujifilm Pro 400H. No photographer or artist names.
- **[QUALITY MARKERS]** Concrete, visible cues only, never "8K" or "masterpiece": tack-sharp prongs and facets, true-to-life scale, accurate reflections of the room in the metal, a natural contact shadow, real depth-of-field falloff, clear bright stones, "looks like a real photograph taken in a real home."
- **[AVOID]** At most 8 to 10 items. Nano Banana follows positive description best, so every item here must already have its positive version stated earlier in the prompt. The list is a backstop, not the main control. Always include: any change to the piece's design, stone count or [key structural feature]; grain or noise on the jewelry; floating or unsupported placement; oversized scale; plastic, CGI-smooth or overly glossy metal; cloudy stones; text, logos, watermarks; other jewelry. Model shots add: face, eyes or lips in frame; airbrushed or waxy skin; extra, missing or fused fingers.

## Output format

```
SETUP: Model: Nano Banana Pro · Aspect: 4:5 · Resolution: 2K · Upload order: Image 1 = product, Image 2 = background
PRODUCT READ: [one or two lines: what was locked; any assumption or side the reference doesn't show]
SETTING: [one line: surface + props, palette, light]
MODEL: [one line, for prompts 5-6]
SHOTS: 1 [angle] · 2 [angle] · 3 [angle] · 4 [angle] · 5 [crop] · 6 [crop]
```

Then six headed prompts, each in its own code block (**PROMPT 1: 3/4 Hero**, and so on), with nothing between them.

## Example (ring, warm home corner)

```
SETUP: Model: Nano Banana Pro · Aspect: 4:5 · Resolution: 2K · Upload order: Image 1 = product, Image 2 = background
PRODUCT READ: Yellow gold solitaire, one round brilliant clear stone in six claw prongs, thin rounded plain band tapering toward the back. Underside of the setting not visible, so no angle shows it.
SETTING: Oat linen napkin on the oak side table, small cream ceramic dish, one dried stem. Cream plaster, oak and terracotta; soft late-afternoon window light from the left, about 4500K.
MODEL: Adult woman, light-medium skin with warm golden undertones, slender hands, short almond nails in sheer milky nude, cream knit sleeve.
SHOTS: 1 3/4 hero · 2 side profile · 3 face-up in linen fold · 4 prong macro · 5 hand close · 6 hand on teacup
```

**PROMPT 1: 3/4 Hero**
```
[SUBJECT]
Hero shot of: the exact ring from Image 1, a high-polish yellow gold solitaire with one round brilliant-cut clear stone held in six slim claw prongs, on a thin, rounded, plain band that tapers slightly toward the back. Reproduce it exactly as it appears in Image 1: same shape, proportions, metal color and finish, stone size and cut, six prongs in the same placement, and the same band profile. Add nothing, remove nothing, redesign nothing.

[COMPOSITION]
Three-quarter hero view from a low camera height, just above the tabletop. The ring lies on its side on a folded oat-colored linen napkin, the stone turned toward camera and tipped slightly up, a soft contact shadow under the band. The ring sits on the lower third, slightly right of center, with open space above it. Behind it, a small cream ceramic dish and a single dried stem sit soft and out of focus. Image 2 is the location: the ring is photographed on location in that room, its oak table, plaster wall and window falling into a gentle blur behind. The band is about as wide as a fingertip, small beside the dish.

[LIGHTING]
Soft late-afternoon window light from camera left, the same window and warmth as Image 2, around 4500K. A white bounce card on camera right lifts the shadow side of the band. The large soft window draws a long, smooth gradient along the polished gold, and a small bright point of light catches the stone's top facets so it sparkles with crisp white and faint rainbow flashes. Shadows are soft and warm, never black.

[LENS & CAMERA]
35mm film SLR with a 100mm macro lens at f/8, focused on the stone, the whole ring sharp, the background falling off smoothly into soft blur. Camera on a tripod, level, just above the ring's height.

[MATERIALS & TEXTURE]
Mirror-polished gold with clean reflections of the window and the warm room. A clear, bright stone with crisp, defined facets. The linen shows its slubby weave and soft creases, the ceramic dish has a matte glaze with tiny pinholes, and the oak shows fine grain. Fine 35mm film grain lives in the linen, the props and the background; the ring itself is rendered crisp and clean, free of grain and noise, with sharp edges and a clear stone.

[COLOR PALETTE]
Taken from Image 2: warm cream plaster (#EDE3D3), oat linen (#D8C9B0), honey oak (#B08A5A), soft terracotta accents (#C07A5A), and warm umber shadows (#5A4232). The yellow gold is the warmest, brightest note in the frame; the stone is the only pure white. Warm, natural white balance.

[STYLE REFERENCE]
Quiet editorial still life for a fine-jewelry home collection, like a page from a calm interiors magazine, shot on Kodak Portra 400 35mm film: gentle warmth, soft contrast, creamy highlights.

[QUALITY MARKERS]
Tack-sharp prongs and facets, true-to-life scale, accurate reflections of the room in the gold, a natural contact shadow where the band meets the linen, real depth-of-field falloff, a clean bright stone. It looks like a real photograph taken in a real home.

[AVOID]
Any change to the ring's design, stone, prong count or band shape; grain or noise on the ring; the ring standing upright unsupported or floating; oversized scale; plastic or CGI-smooth metal; a cloudy or glassy stone; harsh flash; text, logos or watermarks; any other jewelry.

[STYLE]
Photorealistic 35mm film product photography · aspect ratio 4:5 · resolution: 2K
```

**PROMPT 5: Hand Close** (the sections that differ from a product shot; [LIGHTING], [COLOR PALETTE], [STYLE REFERENCE], [QUALITY MARKERS] and [STYLE] follow Prompt 1's pattern)
```
[SUBJECT]
Hero shot of: the exact ring from Image 1, [same PRODUCT LOCK paragraph, word for word], worn on the ring finger of a woman's left hand. The ring is the hero of the frame; the hand presents it.

[COMPOSITION]
Close crop of the hand and lower wrist only, no face. An adult woman with light-medium skin and warm golden undertones, slender hands, short almond nails in sheer milky nude, and a cream knit sleeve rests her hand relaxed on the oat linen napkin on the oak table from Image 2, fingers gently curved and slightly apart, the ring finger nearest camera so the stone faces the lens. The ring sits on the upper-third line; the wrist and sleeve leave frame at the lower left. The room from Image 2 falls soft behind.

[LENS & CAMERA]
35mm film SLR with a 100mm lens at f/4, focused on the stone, fingertips softening slightly.

[MATERIALS & TEXTURE]
Beautiful, real skin with natural texture: fine visible pores, soft creases at the knuckles, faint lines across the wrist, one delicate vein across the back of the hand, natural warmth at the knuckles and fingertips, and a soft real sheen. A natural, elegant hand with five slender fingers in natural proportions, unretouched and well cared for. The knit sleeve shows its soft loops. Fine 35mm film grain lives in the skin, linen and background; the ring itself is crisp and clean, free of grain and noise.

[AVOID]
Any change to the ring's design, stone, prong count or band shape; grain on the ring; face or lips in frame; airbrushed or waxy skin; extra, missing or fused fingers; oversized ring scale; any other jewelry; text or watermarks.
```

## Fixing results

- **The piece changed** (extra prong, different stone, new links): regenerate with the lock unchanged. If it persists, add another product photo as Image 3 labeled "another view of the same product," cut the props to one, or switch to an edit: "Change nothing except make the ring match Image 1 exactly."
- **Wrong scale:** strengthen the scale anchor with a nearby object.
- **Grain on the jewelry:** regenerate once. Real film grain covers the whole frame, so models only partly follow this instruction. If it persists, mask the piece and clean it in post.
- **Background drifting between shots:** add the approved Prompt 1 result as Image 3: "Image 3 shows the approved setting: match its surface, props and light exactly."
- **Plastic-looking skin:** add more specific texture for that body part. Never add "imperfect."
- **Wrong anatomy:** simplify the pose first (hand resting flat, fingers together).

## Checklist

- Product lock identical in all six prompts, with every visible design fact and a scale anchor?
- No angle shows a side the reference doesn't?
- Every placement physically possible under the gravity rules?
- Image 2 used as location, palette and light in every prompt, with the light fixed in the room?
- Model shots: no face, crop fits the piece, MODEL description identical in 5 and 6, no "imperfect"-type words?
- Grain rule in every prompt, jewelry grain-free?
- All ten sections present, in order, in full sentences, ending with [STYLE] ... resolution: 2K?
- Every [AVOID] item backed by a positive description earlier in the prompt?