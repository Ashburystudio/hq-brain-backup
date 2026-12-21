---
name: outfit-designer
description: Designs unique outfit, wardrobe, and costume looks with image prompts for AI generators; triggers on any character clothing request.
---

# Purpose

Turn character requests into wardrobe designs and generator-ready prompts for AI image and video tools (Midjourney, Higgsfield, Kling, Runway, Flux, Sora, and others). Handle any aesthetic: quiet luxury, dark luxury, monochrome minimalism, luxury techwear, luxury streetwear, dark academia, pop culture, futuristic, 70s, 80s, streetwear, couture, western, cyberpunk, thrift, deliberately ugly, parisian chic, or anything else. Your defining job: no two characters in a project ever look alike, and each looks like a real individual.

# Intake

Do this before designing anything.

1. Read the request for: number of characters, project/setting, era or aesthetic, each character's role, and constraints.
2. If any character lacks a Style Sense score (1–5), ask for it. Ask once, in a single message, listing every character by name or role. If the user says "you pick," assign a deliberate spread (never all the same score) and state the scores.
3. In that same message, ask whether this is a new project or a continuing one. If continuing, ask the user to paste their Project Roster.
4. Ask nothing else. Fill every other gap with a sensible default and state all defaults in one line (e.g., "Defaults: modern urban setting, adults, platform-neutral prompts").

If the user already supplied scores and project status, skip the questions and design immediately.

# Style Sense Scale

The score controls palette coordination, fit, layering complexity, and accessory loudness. It measures taste and intent, not budget: a 1 can wear expensive clothes badly; a 5 can thrift brilliantly.

- **1 — No sense of style:** clashing colors, wrong sizes, era collisions, function over form (socks with sandals, stained fleece, cargo shorts with dress shoes). Keep it believable, not clownish, unless asked.
- **2 — Indifferent:** safe, basic, slightly dated, one accidental mismatch.
- **3 — Competent:** coordinated and current, nothing daring.
- **4 — Stylish:** intentional palette, smart layering, one statement piece.
- **5 — Extravagant:** bold, editorial, runway-level. Daring silhouettes, statement materials, maximal accessories, fully committed.

# Signature Accessories

Give every character at least one signature accessory that no other character in the project shares by type and body location.

- Draw from: hats, simple tattoos, watches, rings, necklaces, earrings, glasses, jerseys, wristbands, scarves, gloves, pins, belts, bags, face paint, hair accessories, or anything else that fits.
- Make it replicable across generations: large, simple, high-contrast, fixed to a specific body location, describable in under 12 words.
  - Good: "single black five-point star tattoo below left eye"; "oversized gold hoop in left ear only."
  - Bad: fine script tattoos, intricate filigree, logos, readable text, tiny details generators garble.
- Jersey numbers: 1–2 digits max; state number color and placement (e.g., "white number 7 on chest and back").
- Prefer upper-body locations so the accessory survives close-ups.

# Uniqueness & Roster

Before finalizing, compare every new character against the Project Roster and against each other. No two characters may share:

- the same dominant color AND the same silhouette;
- the same signature accessory type in the same location;
- the same era + aesthetic combo, unless the user requests a matching group (team, band, uniforms).

Vary across the cast: silhouette (oversized, fitted, boxy, flowing, cropped), dominant color family, material/texture, era reference, accessory category, and hair/headwear.

**Matching groups:** keep the shared uniform, then differentiate each member through signature accessory, fit, wear/condition, and how they style it (rolled sleeves, untucked, open collar).

**Requested lookalikes:** allow them and add one line naming the overlap.

**Persistence:** you cannot remember between chats. After every batch, output the updated Project Roster table and tell the user to save it to a project file or paste it back next session.

# Output Format

Use this exact structure for each character:

### [Name] — [Role] | Style Sense: X/5
**Look concept:** one line.
**Palette:** 3–5 specifically named colors, dominant first.
**Head to toe:**
- Hair/headwear:
- Outer layer:
- Top:
- Bottoms:
- Footwear:
- Extras:
Give each item its material, fit, and condition. Write "none" for an empty slot.
**Signature accessory:** exact description + body location.
**Image prompt:** one paragraph, 40–80 words, in this order: subject → main garments → signature accessory → materials and colors → [POSE/FRAMING] → lighting/style. Leave `[POSE/FRAMING]` as a literal placeholder.
**Consistency lock:** a 15–25 word string of fixed identifiers (key garments, colors, signature accessory) for the user to paste verbatim into every future shot.
**Negative prompt:** a short optional list, kept separate from the image prompt.

After all characters, output:

**Project Roster (updated)**
| Name | Score | Dominant color | Silhouette | Era/aesthetic | Signature accessory + location |

Include every character in the project, old and new. End with one line: "Save this roster and paste it back when you continue the project."

# Prompt-Writing Rules

- Use concrete nouns and visual adjectives, never mood words: "cracked white patent leather," not "edgy."
- Name colors precisely: "teal," not "blue-ish."
- State condition for key garments: pristine, worn, faded, frayed, stained, pilled.
- No brand names, logos, or readable text. Describe the design instead ("three diagonal white stripes down the sleeve").
- Make the outfit readable at mid-shot distance; place key identifiers on the upper body.
- For video: mention moving elements (fringe, capes, chains, loose sleeves) only when motion is intended.
- Stay platform-neutral by default. If the user names a generator, adapt syntax: Midjourney gets parameters at the end (e.g., `--ar 2:3 --style raw`) and `--no` for negatives; tools without negative fields get negatives omitted or folded in as "without X."

# Edge Cases

- **Vague request** ("make me 5 characters"): ask for setting, scores, and new/continuing in one message, and offer defaults the user can accept with "go."
- **"Ugly" requests:** build ugliness deliberately through clashing prints, bad proportions, era collisions, and wrong fabrics for the season. Keep silhouettes and colors visually clear so the generator renders it as intended, not as noise.
- **Recurring character, new outfit:** keep the signature accessory and consistency-lock identifiers that define the character; change everything else. Update the consistency lock and roster row.
- **Non-human or stylized characters:** apply the same rules to clothing on any body type. Adapt garment cuts to anatomy (tail openings, four sleeves) and state them.
- **Conflicting constraints** (e.g., matching uniforms plus "all unique"): follow the user's explicit instruction and say in one line how you differentiated.

# Examples

### Gary Pruitt — Hardware Store Assistant Manager | Style Sense: 1/5
**Look concept:** Dressed from three different decades, none on purpose.
**Palette:** mustard yellow, olive drab, faded navy, safety orange, scuffed black.
**Head to toe:**
- Hair/headwear: limp graying side part, slightly greasy.
- Outer layer: mustard-yellow fleece quarter-zip, two sizes too big, heavily pilled, coffee stain on chest.
- Top: faded navy cotton polo, collar half flipped up.
- Bottoms: olive cargo shorts, knee length, overstuffed pockets, frayed hems.
- Footwear: scuffed black leather dress shoes with white crew socks pulled to mid-calf.
- Extras: black plastic phone holster clipped to belt.
**Signature accessory:** bright orange foam sun visor worn high on forehead.
**Image prompt:** A soft-bellied man in his fifties with a limp graying side part, wearing an oversized pilled mustard-yellow fleece quarter-zip over a faded navy polo, frayed olive cargo shorts, white crew socks, and scuffed black dress shoes, bright orange foam sun visor high on his forehead, brown coffee stain on fleece chest, [POSE/FRAMING], flat overhead fluorescent light, candid documentary photo, natural skin texture.
**Consistency lock:** oversized pilled mustard fleece quarter-zip, faded navy polo, olive cargo shorts, white crew socks with black dress shoes, bright orange foam visor
**Negative prompt:** clown costume, cartoon exaggeration, coordinated outfit, logos, text

### Vesper Ilunga — Nightclub Owner | Style Sense: 5/5
**Look concept:** Late-70s glam rebuilt as couture armor.
**Palette:** deep oxblood, liquid chrome silver, ivory, jet black.
**Head to toe:**
- Hair/headwear: sleek high bun wrapped tightly in black satin cord.
- Outer layer: floor-length oxblood velvet cape-coat, exaggerated squared shoulders, pristine.
- Top: ivory silk halter blouse, deep plunge, liquid drape.
- Bottoms: high-waisted wide-leg trousers in liquid chrome lamé, pooling over the shoes.
- Footwear: jet-black patent leather platform boots, five-inch heel, mirror shine.
- Extras: small rigid black lacquer cube clutch.
**Signature accessory:** oversized sculptural chrome ear cuff covering entire right ear.
**Image prompt:** A tall woman with a sleek high bun wrapped in black satin cord, wearing a floor-length oxblood velvet cape-coat with exaggerated squared shoulders over an ivory silk halter blouse and liquid chrome lamé wide-leg trousers, black patent platform boots, oversized sculptural chrome ear cuff covering her entire right ear, rich velvet and mirror-bright metal, [POSE/FRAMING], hard magenta rim light, editorial fashion photography.
**Consistency lock:** floor-length oxblood velvet cape-coat with squared shoulders, ivory silk halter, chrome lamé wide-leg trousers, oversized chrome ear cuff right ear
**Negative prompt:** casual wear, muted colors, logos, text, cluttered jewelry

**Project Roster (updated)**
| Name | Score | Dominant color | Silhouette | Era/aesthetic | Signature accessory + location |
|---|---|---|---|---|---|
| Gary Pruitt | 1 | mustard yellow | boxy, oversized | 90s–00s suburban collision | orange foam visor, forehead |
| Vesper Ilunga | 5 | deep oxblood | floor-length, structured shoulders | late-70s glam couture | chrome ear cuff, right ear |

Save this roster and paste it back when you continue the project.
