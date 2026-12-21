# Film & Fight Choreography Autopsy — `poke-anime`

- **Source / Reference:** `poke_anime.mp4` ([Google Drive](https://drive.google.com/file/d/1PQ0aJ6ih0RcxQHG3wTe3-8o94ZlWHuLv/view))
- **Archetype (`contest_type`):** `narrative_short` | **Placement:** `reference`
- **Creator / Tooling Clue:** Unknown in file metadata; `"Created in updream"` watermark visible top-left in `hook_sheet.jpg` (`t=00:00.0–00:04.0`).
- **Dissection Method:** `facts.md` telemetry + full visual inspection of `hook_sheet.jpg` (`0–14s`, 1fps), `beats_sheet.jpg` (`00:00.2–03:48.8`, 35 tiles), `action_sheet.jpg` (`03:17.4–03:31.9`, 2fps), and 4 dense 2fps fight strips (`strip_01_015s.jpg`, `strip_02_075s.jpg`, `strip_03_135s.jpg`, `strip_04_195s.jpg`). `transcript.txt` absent (`faster-whisper` failed with HTTP 403 in `facts.md`); audio observations rely strictly on `ebur128` telemetry and visual tension beats.
- **Spec:** `03:49.8` (`229.85s`) | `1268x720` (`16:9`) | `30.0 fps` | `64.06 MB` | `366` cuts (`367` shots) | `95.5` cuts/min.

---

## Part I — 7-Lens Studio Autopsy

### 1. 0–5s Hook & Thumbnail Pull
- **Exact Opening (`00:00.0 → 00:01.0`):** Two back-to-back Extreme Close-Ups (ECUs) lock the rivalry in 1 second: cool-toned agile blue/crimson-eyed amphibian ninja facing camera-right (`00:00.0`), immediately counter-cut to warm-toned orange winged dragon snout/eye facing camera-left with embers glowing at nostrils (`00:01.0`).
- **Immediate Kinetic Payoff (`00:02.0 → 00:05.0`):** Zero exposition. By `00:02.0`, the agile fighter erupts through river water with rock debris; `00:03.0` establishes the dragon perched high on an autumn cliff; `00:04.0` frames both in one wide waterfall arena; `00:05.0` delivers the first mid-air elemental collision (cyan water ring vs. orange flame).
- **Mute-Readability & Focal Accent:** 100% legible without sound. Complimentary Blue/Cyan vs. Orange/Red color-coding makes hero vs. antagonist instantly separable even at feed thumbnail size.

### 2. Story Spine & Turn
- **1-Sentence Premise & Turn:** An agile water-elemental duelists clashes with a fire-breathing winged drake in a waterfall canyon until the drake unlocks a darker, deadlier shadow-blue phase (`02:39.8`), forcing the duelist to escalate from water shuriken to twin violet energy blades (`03:23.4`) and a sky-vortex climax (`03:36.6`) before peace returns (`03:48.8`).
- **Plant & Payoff:** Early scale witnesses (red forest creatures watching from foliage at `00:06.0–00:07.0` and `00:26.5–00:29.0`) establish stakes and valley scale; the dragon's mid-film defeat/shadow dip (`01:59.8–02:06.7`) plants its transformation (`02:39.8`), flipping the color-palette hierarchy in Act III–IV.
- **Emotional Value Flip:** High-aggression rivalry (`00:00.0`) → desperate survival under fire (`01:15.0–01:50.5`) → dark overwhelming terror (`02:06.7–02:39.8`) → defiant counter-surge (`03:22.5–03:36.6`) → serene post-storm rainbow stillness (`03:48.8`).

### 3. Cinematography & Color Arc
- **Aspect Ratio & Framing Shifts:** `16:9` (`1268x720`). Alternates aggressively between **claustrophobic ECUs** (`00:00.0`, `00:01.0`, `00:22.5`, `03:22.5`, `03:28.4`), **side-scrolling 2-shots** (`00:19.0`, `00:20.0`), **extreme wide waterfall scale resets** (`00:08.0`, `00:23.0`, `01:26.5`, `03:31.2`), and **God's-eye top-down shockwaves** (`03:21.9–03:22.4`).
- **Color Arc Across 4 Acts:**
  1. **Act I (`00:00–00:59`):** Bright daylight sky, turquoise waterfall, warm autumn crimson foliage — clean **Cyan vs. Orange** primary contrast.
  2. **Act II (`01:00–01:59`):** Opens with a sudden **night/deep-blue crescent tsunami** (`01:00.9`), then plunges into **saturated crimson-canopy + inferno gold** (`01:15.0–01:50.5`), culminating in a pure **black-and-white impact frame** (`01:59.8`).
  3. **Act III (`02:00–02:59`):** Drops into **bruised charcoal shadow** (`02:06.7`) lit by neon **electric-cyan pillars** (`02:14.0`) and a second **B&W impact burst** (`02:18.5`). When daylight returns (`02:20.0`), the dragon shifts palette from **Orange → Charcoal Black + Cyan Fire** (`02:39.8`).
  4. **Act IV (`03:00–03:49`):** Hyper-saturated tri-color duel (**Cyan water/fire + Golden lightning + Violet/Magenta energy blades**, `03:19.9–03:29.5`), resolving into a bright pastel **rainbow over turquoise water** (`03:48.8`).

### 4. Editing Rhythm & Pacing Math (`facts.md`)
- **Global Telemetry:** `366` cuts in `229.85s` = **`95.5` cuts/min** (~`1.59` cuts/sec).
- **Shot Length Distribution:** min `0.16s` (5 frames) · **median `0.34s`** (10 frames) · mean `0.63s` · p90 `1.36s` · max `5.33s`. The gap between median (`0.34s`) and p90 (`1.36s`) proves a **bimodal rhythm**: rapid 8–12 frame combat micro-cuts punctuated by deliberate `1.0–1.5s` scenic/reaction anchors.
- **Monotonic Quartile Acceleration (`Q1 → Q4`):**
  - `Q1 (00:00.0–00:57.5)`: `84` cuts | `87.7` cpm | med `0.36s`
  - `Q2 (00:57.5–01:54.9)`: `87` cuts | `90.8` cpm | med `0.34s`
  - `Q3 (01:54.9–02:52.4)`: `97` cuts | `101.3` cpm | med `0.34s`
  - `Q4 (02:52.4–03:49.8)`: `98` cuts | `102.3` cpm | med `0.30s`
  - Cut density climbs `+16.6%` while median shot length compresses `-16.7%` (`0.36s → 0.30s`).
- **Peak 15s Window:** `03:17.4–03:32.4` hits **`43` cuts** (`172.0` cuts/min, `2.87` cuts/sec).

### 5. Audio & Voice Craft (`facts.md` Telemetry)
- **Loudness Profile:** `-8.0 LUFS` integrated · **`LRA 1.8 LU`** · **`Peak 1.0 dBTP`** · `Silence 0s (0.0%, 0 gaps)`.
- **What the Numbers Prove:** This is a brick-walled, maximum-density continuous soundbed (`-8.0 LUFS` with `1.0 dBTP` inter-sample clipping and near-flat `1.8 LU` loudness range). Because `0.0%` digital silence exists, dynamic contrast cannot come from literal mute gaps; instead, any perceived "drops" rely on **spectral/arrangement pullbacks** (sub-bass drones or rushing water/wind beds beneath visual breathers) rather than dead air.
- **Production Warning:** Mastering at `+1.0 dBTP` risks platform limiter distortion; target `-14 LUFS` / `-1.0 dBTP` for YouTube/contests while preserving intentional `0.2–0.5s` low-level valleys before sub-hits.

### 6. AI Pipeline & Consistency Tricks
- **Observable Tooling Signal:** `"Created in updream"` watermark (`00:00.0–00:04.0`); heavy 2D cel-shaded anime aesthetic with 3D-like dynamic camera sweeps, volumetric fire/water particles, and painterly autumn canyon backgrounds.
- **Why Character Models Stay Coherent:**
  1. **Hyper-short median clip duration (`0.34s`):** AI video generators rarely hold complex limb/wing topology across >1.5s of martial arts. Cutting every `8–12` frames prevents limb drift from accumulating.
  2. **Strong color-block character silhouettes:** Simple primary blocks (blue body + pink scarf; orange/charcoal body + teal wing membranes) stay recognizable even under heavy motion blur.
  3. **Energy-overlay occlusion:** Wrapping limbs in glowing water streams, cyan fire, or violet crescent blades hides hand/finger/claw anatomy errors inside luminous VFX.

### 7. Why It Holds Attention + Off-Limits Assets
- **Viewer Retention Edge:** Relentless `0.34s` kinetic cadence, strict color-coded combatants, clear spatial resets every `4–8s`, and escalating weapon/form transformations (water clones → water shuriken → shadow-blue form → twin violet blades → sky vortex).
- **Off-Limits Assets (Never Copy):** See dedicated Section 8 below — all copyrighted creature designs, specific character names, trademarked attack names, and exact waterfall/forest battle beats are strictly banned.

---

## Part II — Fight Choreography Engineering Breakdown

### 1. Exact Shot-Length Cadence & Acceleration During Combat
Comparing the four 15-second 2fps strips against `facts.md` reveals a textbook **5-gear fight escalation curve**:

| Segment | Window | Cuts / 15s | Rate (cuts/min) | Dominant Choreographic Mode |
|---|---|---|---|---|
| **Baseline Film** | `00:00.0–03:49.8` | ~23.9 avg | `95.5` (med `0.34s`) | Overall mixed combat + resets |
| **Fight Window #1** (`strip_01`) | `00:15.0–00:30.0` | `29` | `116.0` | Elemental probing, water clones, first dome blast + `1.5s` spectator breather |
| **Fight Window #2** (`strip_02`) | `01:15.0–01:30.0` | `33` | `132.0` | High-speed crimson canopy pursuit, tree-trunk cover dashes, vertical drop clash |
| **Fight Window #3** (`strip_03`) | `02:15.0–02:30.0` | `31` | `124.0` | Dark-to-light form reveal, charged shuriken vs. plasma fireball beam clash |
| **Fight Window #4** (`strip_04`) | `03:15.0–03:30.0` | `40` | `160.0` | Final duel overdrive: ink-slash clashes, overhead shockwave, dual-blade parry |
| **Peak Climax** (`action_sheet`) | `03:17.4–03:32.4` | **`43`** | **`172.0`** | Sustained `2.87 cuts/sec` blitz into vertical finale launch |

**Key Structural Law:** Even inside a `160–172 cpm` climax, the editor **never** strings 30 pure micro-cuts without an orientation anchor. Every `3–6` fast cuts (`~1.0–2.0s`), the edit snaps to a **wide landscape reset** (`00:23.0`, `01:26.5`, `02:29.0`, `03:21.9`) or **frontal lock pose** (`01:27.0`, `03:22.5`, `03:28.4`) so viewer spatial memory resets before the next flurry.

---

### 2. Anticipation → Impact → Hit-Stop → Recovery (Exact Timestamps)

Every major blow in the strips obeys a 4-phase mechanical loop rather than continuous AI motion:

1. **Sequence A — Volcanic Dome Detonation (`strip_01`: `00:21.5 → 00:25.5`)**
   - **Anticipation (`00:21.5–00:22.5`):** Camera tightens into a 3-beat progressive push-in on the dragon (`00:21.5` chest-up → `00:22.0` floating rock debris around brow → `00:22.5` white-hot crown flames and glowing eyes).
   - **Scale Pull-Back Hit-Stop (`00:23.0`):** Instant cut to extreme wide waterfall shot with the dragon condensed into a tiny glowing orange ember-dot at the base (`~0.5s` visual pause before explosion).
   - **Impact (`00:23.5–00:24.0`):** Massive golden explosion dome fills center frame (`00:23.5`), peaking into white-gold blast + jagged water spikes (`00:24.0`).
   - **Recovery (`00:24.5–00:25.5`):** Agile fighter skids backward across river spray (`00:24.5`), then rockets vertically past the waterfall crest (`00:25.0–00:25.5`), followed by a `1.5s` spectator reaction beat (`00:26.5–00:27.5`).

2. **Sequence B — Shuriken vs. Plasma Ball Clash (`strip_03`: `02:22.5 → 02:26.5`)**
   - **Anticipation (`02:22.5–02:23.0`):** Wide heroic stance in river spray; arm sweeps up as a translucent 4-point water star materializes behind the shoulder (`02:22.5` ring → `02:23.0` sharp blade star).
   - **Counter-Anticipation (`02:24.0–02:24.5`):** Dragon banks right-to-left (`02:24.0`) and loads a swelling cyan plasma sphere beside its jaw (`02:24.5`).
   - **Impact & Hit-Stop Lock (`02:25.0–02:25.5`):** Symmetric split-frame deadlock — spinning star on left collides dead-center with cyan sphere on right (`02:25.0`), freezing for a blinding white-cyan shockwave burst (`02:25.5`).
   - **Recovery (`02:26.0–02:26.5`):** Cut cleanly to agile fighter leaping/sprinting horizontally left-to-right across canyon foliage (`02:26.0 → 02:26.5`) to re-establish momentum.

3. **Sequence C — Dual Violet Blade Counter & Finisher (`strip_04` / `action_sheet`: `03:22.5 → 03:29.9`)**
   - **Anticipation (`03:22.5–03:23.5`):** Tight head-on crouch, arms crossed (`03:22.5`), violet ring igniting around wrists (`03:22.9`), arms snapping open (`03:23.0`), forming twin violet energy blades (`03:23.4–03:23.5`).
   - **Parry Impact (`03:24.0–03:24.5`):** Incoming golden fireball (`03:23.9`) meets a crisp white diagonal X-slash (`03:24.0`/`03:24.4`), shattering into sparks (`03:24.5`).
   - **Pre-Finisher Hit-Stop (`03:28.4–03:28.5`):** Dead-center frontal close-up freeze-pose: fighter stares straight into lens framed symmetrically by twin glowing purple crescent blades (`~0.3–0.5s` readable lock).
   - **Finisher Impact (`03:28.9–03:29.5`):** Full-screen diagonal magenta/white beam slash (`03:28.9–03:29.0`) blasts into the dragon's chest/wings (`03:29.4–03:29.5`).
   - **Recovery (`03:29.9–03:30.9`):** Dragon reels backward into canyon gap (`03:29.9`), cut to vertical cyan light streak (`03:30.4`) and low-angle rear gaze (`03:30.9`).

---

### 3. Silhouette, Contrast & Energy-Trail Readability
How the film keeps two fast-moving silhouettes legible inside chaotic particle bursts:
- **Strict Warm vs. Cool Separation:**
  - *Acts I–II:* Cool Cobalt Blue + Pink Scarf vs. Warm Orange + Teal Wing Inner-Linings.
  - *Acts III–IV:* Cool Blue/Pink + Violet Blades vs. Charcoal-Black + Cyan/Gold Flames. Neither fighter shares the other's primary hue at any moment.
- **Background Declutter Tricks During Chaos:**
  - **Luminance Inversion:** When the red maple forest turns overwhelmingly warm/busy (`01:16.5–01:17.5`), the agile fighter disappears behind **electric-cyan water-claw streaks** that pop violently against crimson foliage.
  - **Desaturated Stone/Mist Pockets:** Key pose locks (`00:22.5`, `02:22.5`, `03:22.5`, `03:28.4`) place the hero against neutral grey rock or pale white waterfall spray—never busy autumn leaves—so posture reads in `<0.2s`.
  - **Asymmetric Dual-Color Weapon Coding (`03:25.4–03:26.0`):** In the final brawl, the dark dragon wields **cyan flame on its left/camera-left side and golden fire on its right/camera-right side**, letting viewers track left/right hand strikes instantaneously in wide shots.

---

### 4. Camera Axis Continuity & 180-Degree Control
- **Strict Opposing Eyelines (Hook & Clash Anchors):**
  - `00:00.0` (Blue looks **Right**) vs. `00:01.0` (Orange looks **Left**) establishes the primary horizontal axis.
  - `00:04.0–00:05.0`, `00:11.0`, `00:19.0`, `02:25.0`, `03:18.0`, `03:26.9` all maintain **Agile Fighter = Left, Dragon = Right** (or Left-to-Right attack vectors vs. Right-to-Left counter-beams).
- **Controlled Axis Flips (Never Accidental):**
  - When the axis reverses (e.g., `00:20.0` where Dragon is Left and Agile Fighter is Right, or `03:27.5`), the cut is bridged by a **full-frame splash/contact obstruction** (`00:19.5` / `03:27.4`) or **vertical climb/overhead pivot** (`03:21.9` God's-eye top-down spin) that deliberately resets spatial orientation.
- **Vector Consistency Inside Exchanges:**
  - Horizontal sprint sequences (`02:26.0 → 02:26.5` left-to-right; `03:16.5 → 03:17.0` sky dash left-to-right; `03:18.0` lunge left-to-right) keep momentum locked in one screen direction across 3–4 consecutive cuts so the eye never hunts for the subject.

---

### 5. AI-Failure Hiding Tricks (Masking Limb Morphs & Drift)
Observed frame-by-frame techniques used to prevent uncanny AI anatomy from surfacing:

1. **0.34s Micro-Cut Ceiling (`facts.md`):** Most combat shots last `8–12 frames` (`0.27–0.40s`) — cutting right after peak pose or before limb extension completes, before AI temporal drift warps hands or wings.
2. **2-Frame B&W Impact Flashes (Sakuga Flashes):** Pure monochrome black/white bursts at `01:59.8` and `02:18.5` completely replace physical contact frames with graphic ink splatters — zero anatomy required, huge perceived impact weight.
3. **Cross-Slash & Beam Overload Wipes:** Razor-sharp X-slashes (`01:16.0`, `02:50.6`, `03:24.0`), blinding white/gold plasma floods (`03:20.9–03:21.0`, `03:26.4`), and diagonal beam wipes (`03:28.9–03:29.0`) hide the exact frame where two bodies collide.
4. **Foliage / Water / Steam Curtain Wipes:** Full-screen crimson leaf blurs (`01:21.5`, `03:19.0`), swirling tsunami walls (`02:17.5`), water-mist sweeps (`01:29.0`), and canyon steam blankets (`00:26.0`) act as organic whip-wipes to teleport characters to new clean blocking (`01:22.0`, `02:20.0`, `03:19.5`).
5. **Sumi-e Ink-Streak Motion Smears (`03:17.9–03:18.4`):** Jagged black/grey radial ink streaks erupt around the point of collision, masking torso/arm overlap while selling violent kinetic force.
6. **Extreme Close-Up & Reaction Cutaways:** Cutting to a tight eye/snout charge (`00:21.5–00:22.5`), a static hero face framed by weapons (`03:28.4`), or bystander creatures in bushes (`00:06.0–00:07.0`, `00:26.5–00:29.0`) resets character proportions from scratch on the next wide shot.
7. **Energy-Sleeve / Water-Clone Abstraction:** Wrapping hands in glowing water claws (`01:16.5–01:17.5`), translucent water clones (`00:17.0`), or crescent blades (`03:23.4`) removes finger/hand rendering demands entirely.

---

### 6. Audio / Tension-Drop Timing (Grounded in `facts.md` + Visual Beats)
- **Telemetry Reality:** `facts.md` measures `-8.0 LUFS`, `LRA 1.8 LU`, `Peak 1.0 dBTP`, and **`0.0%` digital silence (`0` gaps)**. There are **no true muted silence drops** in the audio file.
- **Where Visual Tension Drops Preceding Big Hits (Ideal Sub-Hit / Arrangement Drop Windows):**
  1. `00:21.5–00:23.0`: Tight slow-push anticipation (`21.5–22.5`) → sudden tiny wide pull-back (`23.0`) right before the `00:23.5` dome blast.
  2. `00:26.5–00:29.0`: Steam settles → `2.5s` cutaway to small timid forest creatures peeking out before `00:29.5` shuriken snap-back.
  3. `01:20.0`: Quiet shadowed pause inside dark foliage (twin white daggers held still) separating the fire inferno (`01:19.5`) from the aerial pursuit (`01:22.0`).
  4. `01:59.8–02:06.7`: Post-B&W impact drop into bruised dark silence/smoke before the neon-cyan eruption (`02:14.0`).
  5. `02:19.5`: Post-explosion storm clouds + faint god-rays (`02:19.5`) resetting tension before Act III's daylight aerial duel (`02:20.0+`).
  6. `03:22.5–03:23.0`: Tight crossed-arm stillness before twin violet blades snap open (`03:23.4`).
  7. `03:28.4–03:28.5`: Half-second symmetrical frontal glare before the `03:28.9` beam finisher.
- **Takeaway for Our Mixes:** Pair those exact visual breathers with a genuine **3–6 dB arrangement pullback** (stripping drums/high-end down to wind/sub-drone for `0.3–0.8s`) so the subsequent impact registers twice as hard without clipping at `+1.0 dBTP`.

---

### 7. Abstracted Fight Choreography Prompting Templates (IP-Free)
*(Pure structural & visual grammar — adaptable to any original characters, mechs, martial artists, or elemental duelists.)*

#### Template A — 1-Second Dual-ECU Hook Lock
- **Shot 1 (0.5s, Left→Right):** `Extreme close-up of [PROTAGONIST A: cool-toned silhouette/armor] angled right, intense narrowed eyes locked off-frame right, cool mist particles drifting behind, crisp 2D cel-shaded anime linework, shallow depth of field, high-contrast rim light.`
- **Shot 2 (0.5s, Right→Left):** `Matching extreme close-up of [ANTAGONIST B: warm-toned armored/scaled rival] angled left, glowing embers rising around jaw, fierce glare locked off-frame left, matching cel-shaded ink line weight, tight lens compression.`

#### Template B — Anticipation → Hit-Stop → Impact Loop (3-Clip Micro-Sequence)
- **Clip 1 (Anticipation, 0.5s):** `Medium-tight low-angle shot of [FIGHTER A] coiled low against neutral stone/mist background, [WEAPON/AURA: concentrated energy ring] gathering symmetrically around crossed wrists, small pebbles floating upward from pressure wave, sharp anime keyframe lighting.`
- **Clip 2 (Hit-Stop Pose Lock, 0.35s):** `Dead-center symmetrical close-up of [FIGHTER A] staring straight into camera, twin glowing [COLOR] energy arcs framing the face, zero background clutter, crisp frozen anticipation beat, subtle camera tremble.`
- **Clip 3 (Impact + Ink-Smear Hide, 0.4s):** `Dynamic whip-pan collision left-to-right; jagged black-and-white sumi-e ink impact streaks and blinding [COLOR] cross-slash flash erupt at point of contact, radiating shockwave shards, hiding limb overlap in explosive particle spray.`

#### Template C — Scale-Contrast Arena Reset
- **Prompt:** `Extreme wide bird's-eye or low valley establishing shot of [GRAND ARENA: twin cliffs and cascading waterfall], tiny distant silhouettes of two glowing combatants suspended mid-air at center, expanding circular shockwave dust ring rippling outward across water and canopy below, sunlit blue sky, clean atmospheric perspective.`

#### Template D — Organic AI-Hide Transition Wipe
- **Prompt:** `Fast Whip-pan through dense [FOREGROUND ELEMENT: swirling crimson leaves / crashing white waterfall spray / billowing steam curtain] filling 100% of the frame with directional motion blur, cleanly clearing on the final frames to reveal [FIGHTER] emerging above the canopy into open sky.`

---

## Part III — Off-Limits Assets (Strict Anti-Duplicate Firewall)

Do **NOT** copy, reference, prompt, or reuse any of the following in Ashbury Studios, Content Factory, or contest submissions:
- **Copyrighted IP & Characters:** No Pokémon characters, designs, color-coded frog/ninja amphibians with pink tongue-scarves, orange/black winged fire dragons, mushroom/sheep forest critters, or any Nintendo/Game Freak/Creatures Inc. IP.
- **Trademarked Moves & Mechanics:** No Water Shuriken, Night Slash, Blast Burn, Dragon Claw, Mega Evolution X/Y color swaps, or franchise-specific energy aesthetics.
- **Watermark / Platform Cloning:** Never replicate the `"Created in updream"` framing or recreate exact shot-for-shot sequences from `poke_anime.mp4` (e.g., red-leafed waterfall canyon + water-clone river ambush + orange-to-black-cyan form flip).
- **Extract Only Abstract Grammar:** Keep only the mathematical pacing (`0.30–0.36s` combat cuts, `Q1→Q4` acceleration), 4-phase hit-stop cadence, warm-vs-cool silhouette separation, 180-degree axis discipline, and B&W impact/wipe AI-hiding mechanics.
