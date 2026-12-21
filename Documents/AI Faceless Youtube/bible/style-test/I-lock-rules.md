# Style I (Noir round-heads) — lock rules and look

The owner prefers style I. The lock test showed drift only in crowds (about 3 of 25 figures grew a nose or a hair line): the model's default is a normal face, so it fights the round-head rule when it has to draw many people at once. These rules remove that problem. The Channel Architect copies them into the show bible at G0 if I is chosen; until then they guide any further I tests.

## 1. Three depth tiers, each with its own fixed rule
- **Foreground and mid-ground people:** the full face rule (perfectly round smooth head, no nose, no hair beyond a simple cap shape, two dot eyes or round glasses with dot pupils, emotion only from thick ink eyebrows and a one-line mouth), lit with full noir lighting (section 1a).
- **Far background people:** solid ink silhouettes with perfectly round heads and no facial features at all. This is a deliberate noir look, not drift: "no face" is only correct in this tier.
- Never mix tiers in one figure, and never leave a mid-ground figure faceless.

## 1a. Noir light on simple heads (the look, and the joke)
The head *shape* stays perfectly simple, but it is **lit like a film-noir close-up**: hard key light, half the head in deep shadow, rim light along the edge, venetian-blind shadow bars, cigarette-smoke haze in front of it, reflections in round glasses. Lighting and shadow on the head are encouraged; features (nose, hair, wrinkles) never are.
Everything that isn't a head is **richly detailed noir**: tailored suits with fabric texture and pinstripes, cufflinks, wristwatches, rain on windows, smoke, ledger pages, wood-panelled boardrooms, deep shadows. The more serious and detailed the world, the funnier the round heads.
Prompt addition for every shot with people: "the round smooth head is lit dramatically like a film-noir close-up (hard key light, half in shadow, rim light), while clothing and surroundings are richly detailed and serious".

## 1b. Humor rules (deadpan, never overplayed)
- **Nobody is in on the joke.** Characters, narration and music always play it completely straight. The humor comes from the contrast, never from winking: no cartoon reactions, no sweat drops, no exaggerated expressions beyond the eyebrow and mouth system, no slapstick, no comedy sound effects.
- **Deadpan beats:** 2–4 per episode, flagged `DEADPAN` in the shot list: a held, beautifully lit close-up of a round head on a dead-serious line (a 1–2 s hold longer than normal), or a lavishly detailed noir setup revealed to contain a very round man. Never two in a row; at least 2 minutes apart.
- **Never on serious-harm moments:** no deadpan beat during deaths, injuries, layoffs, people losing savings, allegations, or court outcomes. The narration's dry wit (if the bible allows it) follows the same rule.
- **Laugh with the situation, never at a real person.** Every real person is drawn with the same round-head design, so the look is never used to single someone out, mock their appearance or suggest they're foolish.

## 2. Crowds are built, not generated
- A crowd of more than 5 people is a **LAYERED** shot (`shot-design` section 1): a background plate with **no people** (or far-background silhouettes only), plus approved round-head cut-outs from `library/cutouts/` placed at different depths, sizes and with `flip` for variety.
- Build a **crowd kit** once: 8–12 approved round-head cut-outs (traders, executives, workers; standing, arms up, phone, pointing, head in hands, walking), each passed by the face-rule check. Every crowd after that is copies of approved figures, so it can't drift.
- A generated crowd (only if the shot list insists) must use the crowd kit sheet as references and passes the face-rule check below.

## 3. References every time
- Every I generation with people uses at least two references: the character's own sheet (or the archetype sheet), plus the **face-rule sheet** (one image of 6 round heads showing the eyebrow and mouth expressions: calm, angry, shocked, smug, worried, laughing).
- The prompt always ends with: "round smooth heads, no nose, no nostrils, no hair strands, no realistic faces".

## 4. Face-rule check and fix pass (Production, before G3)
- Check every keyframe with people: count figures that break the tier rules. Zero is the only pass.
- **Fix pass instead of a full retry:** send the keyframe to the image model as an edit with a precise instruction ("remove the nose from the second figure from the left; make the head a smooth round shape; keep everything else identical"). That costs one image, not a new shot, and keeps the composition. Max 2 fix passes, then a retry.
- Log fixes in the generation log (`status: fixed`).

## 5. Later, once the library has ~30 approved I images
Consider training a style model (LoRA) on them, if Higgsfield or another service supports it for the image model in use: it makes the look the model's default. Check support and cost first; not needed to launch.
