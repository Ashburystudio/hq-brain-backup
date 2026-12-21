# Creator Workflows & Production Stacks — Web Research Dossier

- **Retrieval Date:** `2026-12-18`
- **Method:** Targeted `search_web` sweep of creator interviews, official YouTube credits, festival disclosures, and technical breakdowns, cross-checked against `01_Knowledge/contest_intel/seen_entries_registry.csv`.
- **Verification Policy:** Only tools, metrics, and workflows directly observed in cited sources are listed as verified. Any pipeline layer (LLM, image gen, video gen, consistency method, voice/SFX/music, NLE/grading/upscaling) without a public creator disclosure is explicitly marked **`not publicly verified`**. Where `search_web` returned Google grounding redirect URLs without printing a canonical article URL, the exact observed redirect URL and domain are preserved alongside any verified canonical URLs.

---

## Quick-Reference Matrix (Verified vs. Unverified)

| Creator | Film | Verified Stack Highlights | Consistency / Core Pipeline | Missing / `not publicly verified` |
|---|---|---|---|---|
| **Nikolay Shestak** (`@shestak_film` / `@shestak`) | *The First Honest Day* | ChatGPT, Claude, Midjourney, Seedream, Seedance, Suno, SYNCMER (human Russian dub), DaVinci Resolve, Dehancer | "Stills-first" anchor frames; selective 3–4s re-renders | Specific prompt parameters/settings |
| **Nikolay Shestak** (`@shestak`) | *Cupid* | Higgsfield AI, Seedance (action/motion) | Higgsfield action contest pipeline | Per-film audio/voice/NLE breakdown for *Cupid* specifically (`not publicly verified`) |
| **Nikolay Shestak** (`@shestak`) | *And first place and $200,000 goes to…* | Higgsfield AI (Talent Contest entry) | Meta-satire contest entry | Per-film tool credits, voice/NLE breakdown (`not publicly verified`) |
| **Purga Studio** (`@nue_nue`) | *Listen to Meh* | Higgsfield Cinema Studio (Soul Cinema / Seedance), DaVinci Resolve, Blender | "Assets-first" multi-angle sheets; 1,150+ gens (~20:1 ratio); dialogue-free | Specific external SFX/music tool names (`not publicly verified`) |
| **AIST** (`AISTLabs` / `@aist`) | *Fukushima* | Higgsfield, Seedance 2.5 & 2.5 Edit (frame-locking), Seedream 5.0 Pro, GPT Image 2.5, Nano Banana 2, Blender | 3D blockouts; 1,500+ location assets; 3,104 gens → 17 clips; audio bridges | Specific NLE/DAW/voice tool names (`not publicly verified`) |
| **Muhannad Nassar (`@mrabujoe`) & Simon Meyer** | *Grandma vs Wasp* | Higgsfield Cinema Studio, SOUL 2.0 / Soul ID, traditional NLE | 1-week remote sprint; SOUL 2.0 face/wardrobe lock | Specific NLE name, external audio/SFX/music tools (`not publicly verified`) |
| **Zack Murray** (`@zackmmurray`) | *The Field Agent* | Higgsfield workspace, Nano Banana Pro (~47%), Seedance 2.5 (~44%), traditional editing suite | ~900 gens; reused character sheets, env nodes & start frames | Specific NLE name, voice/SFX/music tools (`not publicly verified`) |
| **Abhik Banerjee** (Tamasha Studios + Rollsound Studios) | *Sitara* | Rollsound Studios (audio collaboration) | Human-first narrative focus | Specific AI image/video/LLM/voice/NLE tool stack (`not publicly verified`) |
| **The Dor Brothers** | *APEX* | Seedance 2.0 (ByteDance / Volcano Engine) | 24-hour production sprint (3m15s) | Specific consistency setup, voice/SFX/music, NLE/upscaler (`not publicly verified`) |
| **James Drake** (`JamesDrakeTV`) | *The Little Prince* (104M+ views; prompt notes 55M) | Midjourney, Runway, ElevenLabs, Adobe Photoshop, After Effects, Premiere Pro, Audition | Per-planet art-movement styling (Cubism, Impressionism, Baroque) + watercolor | Exact shot count / generation ratio (`not publicly verified`) |
| **Max Barskih** | *Reset* | Higgsfield AI (sole crew), color correction by Kostiantyn Semerei | Slow-burn pacing holding frame presence | Specific Higgsfield sub-models, audio/voice tools, NLE software (`not publicly verified`) |
| **Mostafa Disha** | *Leviathan* | Higgsfield AI, DaVinci Resolve | Higgsfield generation + Resolve tension sound layering | Specific Higgsfield sub-models, voice/SFX/music generators (`not publicly verified`) |
| **John C. Martin II** | *RUS-T* (*Rust-T*) | Reallusion Character Creator 5 + Headshot 2, iClone 8, Reallusion AI Studio, Nano Banana, Seedance, Adobe Premiere Pro | 3D-to-AI: sculpt AI Actor → 3D lens/blocking in iClone → 3D-guided gen | Specific voice/SFX/music tools (`not publicly verified`) |
| **Luis Romero Rubio** (`Hasbroki`) | *OTTO* | Higgsfield Global Film Festival ecosystem (noted minimal reliance on 3D like Blender) | Submitted via Higgsfield Global Film Festival | Specific image/video models, audio/voice tools, NLE/upscalers (`not publicly verified`) |
| **Robert Gaudette** | *A Face Only a Mother Could Love* | Midjourney, Runway, ElevenLabs, Suno AI | Character sheets + strict "Behavior Test" QC + 2–3s storybook cuts | Specific NLE software (`not publicly verified`) |
| **Ernest Desumbila** (Artificial Fried Chicken) | *Looking 4 Perseida* | GPT, Google Nano Banana Pro, Seedance 2.5, Magnific AI, ElevenLabs, Suno Music | Multi-artist VFX/compositing + human audio mix/edit/grade | Specific NLE/compositing/grading software (`not publicly verified`) |
| **Jiaze Li** (`DiDi_OK`) | *Candy* | Seedance 2.5 (via BytePlus / Dreamina) | Multi-image reference consistency for characters, props, locations | Specific LLM, voice/audio, NLE software (`not publicly verified`) |

---

## Detailed Creator & Film Breakdowns

### 1. Nikolay Shestak (`@shestak_film` / `@shestak`)

#### A. *The First Honest Day* ($450,000 Grand Prix, Astana AI Film Festival 2026)
- **Verified Tools & Stack:**
  - **Writing & Concept:** ChatGPT, Claude.
  - **Image / Anchor Stills:** Midjourney, Seedream.
  - **Video Generation:** Seedance.
  - **Audio / Voice / Music:** Suno (original song/music, e.g., *"Leave the Light On"* by The Honest Men); **SYNCMER** professional actor-led Russian dubbing (Olga Verbitskaya, Anatoly Fechin, Victoria Babanova, Dmitry Shandro).
  - **Post-Production:** DaVinci Resolve (editing/assembly of ~20-minute film), **Dehancer** (film emulation, grain, color grading to mask digital AI artifacts).
- **Consistency & Workflow Pipeline:**
  - **"Stills-first" method:** Composes static anchor frames first to lock character continuity, lighting, framing, and voice references before animating motion.
  - **Selective re-rendering:** Rather than re-rolling an entire 10–30s generation when a hand or transition glitches, isolates and regenerates only the broken 3–4s chunk.
  - **Moral-fable visual hook:** Characters physically transform based on morality/lies, tying narrative rules directly to visual transformations.
- **Not Publicly Verified:** Exact Midjourney/Seedance prompt templates, credit spend, or generation-to-cut ratio.
- **Sources (retrieved `2026-12-18`):**
  - YouTube full film: `https://www.youtube.com/watch?v=VsRYr4tvJr8`
  - Credits & stack (`scoop.it`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHvqgOfGJGj1XB79M_97Xjg5_3B66J-o4gSE3KRgavpgVJE1qRQ2Gv8MdNKtTHPd1n75JnIGbGzsCJW6nk3wKBZ21kgGPJxqP6t9OMUv5Xy2jG96E-QcerhdBmUW0azoRM2W-2CHCqt_p7B78Q3DlcXCqY5RgJ1dJ8Dn_bHvHooHTZ4WxhHTpjl6IdufjjgQvFo2lDwSbSdk3_x2uZHzaFScE0HeLu1utcFFk1QBlATgejwuVEpYBAoXgseKhdRPWp8Xa7HH5l7V6h2fRLKxnX1E8WBUePmEvkVswW1UcCekQ==`
  - Workflow interview/breakdown (`aimotiontools.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGd2W1FmGmcVmv_7kfMphHKXD9T39v1jQkqALO0cEP56SwOZUw5QX5N7WRG7gFqfDYBGTu_FGrMsuyL7fmYJk-bdvMpKJkDNXQtwf2-PrVLkIwhffRFHPUljEu-EiRyy0ixH6lXwHVi0fUlaT3t`
  - Podcast/interview (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGD9pw2hrfvr_tAi5uA8fhZSg6bb1kAP6gzj4MeOCJf0Yb8K0KImsb410T7O_2QbiMCNaoqFLNj_POGDsb1Ka73rMrR549gDwB7Bb71y3jGPC_UPnH3zxGaE8NSGLrZKPRR`

#### B. *Cupid* ($100,000 2nd Place, Higgsfield Make Your Action Scene)
- **Verified Tools & Stack:** **Higgsfield AI** (action sequencing, motion control), **Seedance** (video generation/transitions).
- **Not Publicly Verified:** Dedicated shot-by-shot image, voice/sound, or NLE credit list specific to *Cupid* (distinct from Shestak's general pipeline above).
- **Sources (retrieved `2026-12-18`):**
  - Contest submission: `https://higgsfield.ai/contests/make-your-action-scene/submissions/39ddd863-f62c-48da-bd96-e0c908ed7302`
  - Breakdown (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFPeRle16tcZ50cyvuFFMyUSdvQwFsqIE3t0F6i6Z_VZ0u9w3LR1MBLZ9egBGlJdRuOjK-QV_YXYuw3tvMnmige9ouFUbTIgDtj2mLbpjO0-fNnxbHSDNZeaWEMtR7Srgk=`

#### C. *And first place and $200,000 goes to…* ($100,000 3rd Place, Higgsfield Talent Contest)
- **Verified Platform:** **Higgsfield AI** Talent Contest entry (meta-satire on AI film contests).
- **Not Publicly Verified:** Per-film tool breakdown, voice/sound setup, and NLE details specific to this individual entry (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Project page: `https://higgsfield.ai/@shestak/projects/and-first-place-and-200-000-goes-to`
  - Context (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwboAqZLHjvZuSUFvnTdsFhFAdKv7ycevg8RotY8qiUB56D1mkHHcTY0fTSjpp0EZ_guzmSn27jn54fc7YrRPa94CbFB2KTZH6kXAFLCME2KCrnoAQuMJYlA1W4rDjCvB9`

---

### 2. Purga Studio (`@nue_nue` — Martín Montes de Oca, Manuel Montes de Oca, Bautista Vidal, Joaquín Iraola)

#### *Listen to Meh* ($500,000 1st Place, Higgsfield Global Film Festival)
- **Verified Tools & Stack:**
  - **AI Image & Video:** **Higgsfield Cinema Studio** (using native Higgsfield image/video models such as *Soul Cinema* / *Seedance* variations; festival rules mandated all AI visuals be generated inside Higgsfield, and the backend project was made public).
  - **Post-Production & Hybrid Touch-ups:** **DaVinci Resolve** (editing, timing, shot stitching, color grading), **Blender** (hybrid touch-ups / spatial compositing per AWN).
- **Consistency & Workflow Pipeline:**
  - **"Assets-first" pipeline:** Built multi-angle character sheets and reference packs for the gaucho and the black sheep, plus locked rural Pampas farmhouse/location textures before generating narrative shots.
  - **Scale / Selection Ratio:** **1,150+ generations** behind ~340 finished seconds (~5 min) — roughly a **20:1 generation-to-finished-film ratio**.
  - **Dialogue-Free Strategy:** Completely skipped AI lip-sync and spoken dialogue, relying on physical comedy, observational wide framing, and a warm-to-cold storm color arc.
- **Not Publicly Verified:** Specific external sound-design / SFX / music software names (`not publicly verified` — jury praised the sound design, but no specific audio AI tool like Suno/ElevenLabs was verified as used by Purga Studio).
- **Sources (retrieved `2026-12-18`):**
  - AWN article: `https://www.awn.com/news/argentinas-listen-meh-wins-500k-higgsfield-ai-film-prize`
  - Higgsfield project: `https://higgsfield.ai/@nue_nue/projects/listen-to-meh`
  - Generation stats (`aimotiontools.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMFTNoLnYO3X_LGQFnpWqsUebbw0XdqhZTgOupMiuN93xUCRIQZAQg4eSOV56LwXlip4LC4rnNX1CH3fsU7V9eED784yPcOycWIjcgEcKM71z-IKSSaUE-thF2cabjxY_HrltWi9hdoewYp917RUOTKQ==`
  - Higgsfield breakdown: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhYbhExAZjtGr0gz4lOZKM0BzW-kbvgctYMOZgplinPGa4wOmJ3vdCRu1NntSmJjSFS_IGqpVKCpb84yMTwmTSHpi1vdmP6cxDq2YlrATloD-5zxA5jkCDM82q9zVXDQIMiwn7giQgF14PXdhqNax_clUpgzntU_dgxUSJmx7pKqw=`

---

### 3. AIST (`AISTLabs` / `@aist`)

#### *Fukushima* ($200,000 2nd Place, Higgsfield Global Film Festival)
- **Verified Tools & Stack:**
  - **3D Pre-Vis / Blockouts:** **Blender** (spatial layouts, control room floors, camera trajectories prior to AI passes).
  - **Image Assets & Reference Frames:** **Seedream 5.0 Pro**, **GPT Image 2.5**, **Nano Banana 2**.
  - **Video Generation & Frame-Lock Editing:** **Seedance 2.5** and **Seedance 2.5 Edit** (inside the Higgsfield ecosystem).
- **Consistency & Workflow Pipeline:**
  - **Asset Management Scale:** Out of **3,104 total generations** in the public Higgsfield project, **17 final clips** (longest ~30s) made the ~3-minute "one-shot" cut. The **locations folder alone held 1,500+ assets** with strict naming and reference tags for rooms, panels, props, and character roles.
  - **Targeted Frame-Lock Regeneration (`Seedance 2.5 Edit`):** Locked stable frame boundaries and regenerated only failing middle frames (e.g., locking frames `1–49` and `121–168` in a 7s clip while regenerating `50–120`).
  - **Physical & Documentary Prompting:** Explicit physical cues—camera operator standing on a violently shaking floor, human breathing and panic—to break AI "smoothness."
  - **Seamless Stitch & Sound Bridges:** Cuts masked via match-action framing plus escalating audio bridges (room tone, alarms, low-end rumble).
- **Not Publicly Verified:** Specific NLE software, DAW, and voice/SFX tool names (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Pipeline breakdown (`bottlerocketcontent.com`): `https://bottlerocketcontent.com/ai-film-fukushima-won-200000-at-higgsfield-the-pipeline/`
  - Higgsfield project: `https://higgsfield.ai/@aist/projects/fukushima`
  - Model list (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzShQEV2Rveeb5yqd1klqRH3lI8eaYM1gpHmJGYnOAIJ3eo1xibTcVG8FMgx6P0gwBhv-Fbtbkvp6BSFb1NK26TadHIudKvrFX2L14MzJW7gSb7BBdbH26kXOC7p5iwcM=`

---

### 4. `mrabujoe` (Muhannad Nassar & Simon Meyer)

#### *Grandma vs Wasp* ($150,000 1st Place, Higgsfield Make Your Action Scene)
- **Verified Tools & Stack:**
  - **Video Generation:** **Higgsfield Cinema Studio** / Higgsfield action video models.
  - **Character Consistency:** **SOUL 2.0 / Soul ID** (locking the grandmother's face and wardrobe across high-speed action cuts).
  - **Post-Production:** Traditional NLE editing for comedic timing, pacing, sound design, and music mixing.
- **Workflow Pipeline:**
  - **1-Week Remote Sprint:** Directed remotely across Detroit (Nassar) and Germany (Meyer) during the final week before submission; relied on a tightly scoped single-location comedic escalation premise.
- **Not Publicly Verified:** Specific NLE software name, external image generator (if any), and specific voice/SFX/music tools (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Contest submission: `https://higgsfield.ai/contests/make-your-action-scene/submissions/4132edf8-f419-4e26-92c3-b2ce344b9592`
  - Higgsfield feature (`higgsfield.ai`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFGBfWkoC2XbfrhV424azvena4OK91ldgbXIG6a1VL_Zo5KkEWzpPER735sAoUIBf2vV_LT-FIIVn3HEXPHUdRI2X0Sx9TItr8EnNwAhx6kzbXn77Fiv8fxBaa5DCfa42iBH1lqA==`
  - Production context (`aifilmmakersdirectory.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4V_OQxwh1lk1eHExwn86YEilGJJ_FrpJi8SxTcxMVXp7RGlR56-BF1TW5sEo1AIoc0zv6AsGvAQbCtKZixgUzW6-7jJb7lw7IL_xc_v5HpZGxRPmkX9sIFuimyvNjmJ79ceAk0H3UpVznlBiJgttbBKVkn-2AN0sezCiqL_-e7eLgvpQ37dTYpCAzEXWxzyk-2-lqpGrhF9S7kpdFGQRefg==`

---

### 5. `zackmmurray` (Zack Murray)

#### *The Field Agent* ($100,000 3rd Place, Higgsfield Global Film Festival)
- **Verified Tools & Stack:**
  - **Workspace & Core Stack:** **Higgsfield AI** project workspace.
  - **Image / Framing (~47% of generations):** **Nano Banana Pro** (stylized image generation, start frames, character aesthetics).
  - **Video / Motion (~44% of generations):** **Seedance 2.5** (motion generation, camera movement, action sequences).
  - **Post-Production:** Traditional editing suites alongside Higgsfield native tools to layer dialogue, sound design, and James-Bond-pastiche pacing.
- **Consistency & Workflow Pipeline:**
  - Nearly **900 total generations** for a 6+ minute short; reused character sheets, environment reference nodes, and specific start frames inside the Higgsfield workspace.
- **Not Publicly Verified:** Exact NLE name, voice synthesis tool, and music/SFX generator names (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Skyfable breakdown: `https://skyfable.ai/blog/ai-film-festivals-2026-winners-prizes-and-2027-deadlines`
  - Higgsfield project: `https://higgsfield.ai/@zackmmurray/projects/@id__ccd279bf-4e96-47a5-b127-d366babaaceb`
  - Post/audio context (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvBuQduB08YTMUapPMSBX08YvGOHzLxayynh11Csx8tipDi7aKekiPI_G1LsILzmR27-i-D9uZhhR6H-AIam4ZHixVbBDKoWwK4XEQWzETewXakO_mpMDgMArW2x3FvgFE`

---

### 6. Abhik Banerjee (Tamasha Studios & Rollsound Studios)

#### *Sitara* ($200,000 2nd Place, Astana AI Film Festival 2026)
- **Verified Facts & Credits:**
  - Directed by **Abhik Banerjee** via **Tamasha Studios**, in association with **Rollsound Studios** (audio collaboration). Won 2nd place ($200,000) out of 8,067 entries from 125 countries at AAIFF 2026.
  - Public interviews emphasize narrative, character dignity, and emotional depth over tech demos, combining Indian storytelling with AI visuals, VFX, animation, and live-action elements.
- **Not Publicly Verified:** Specific AI image generators, video models, LLMs, voice tools, consistency pipeline, and NLE software are **`not publicly verified`** (Tamasha Studios has not publicly disclosed an itemized tool stack; generic articles only describe standard industry stacks).
- **Sources (retrieved `2026-12-18`):**
  - `entrackr.com`: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGt5qW9BelXbYlKv0Jwxt3y1ldH5BP2rJZ8OdmVYISf8jIrg9GkUGgITLzkozHT-2rRxpw_N7eD7MscmD5GvF7qgjQM4D1svw5jJYZDQjMc4I4P7NaDSaklyVd9w-oj46XbUO-7itxwb-PKJHn9Tab_sL0-AH4nGgtvRfgiNbX7YpoUv28KghyDQrkBTXgNJ_tegjD5WK5vYYmJ`
  - `tryplox.com`: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDPoykRmJSMiE54DfIe4ACz7Lcbn1QxC1hxte3PPZxg5Qg86IoTjKyL8YuWDjr0h7JkFTLY76V5DZqP3dPc3YGd5aTkQ0QoJdWjtAusyw7wM0Kn2CpOEdy2zvwKFQqRcxa-5e5-iCEX5bngPA_sF_WcLfxsreZlyou86-kBTHyAA==`

---

### 7. The Dor Brothers

#### *APEX* (20M+ views in 48h, released Feb 16, 2026)
- **Verified Tools & Stack:**
  - **Video Generation:** **Seedance 2.0** (Volcano Engine / ByteDance).
  - **Production Speed:** 3-minute 15-second disaster/action short produced in **one day (24 hours)**.
- **Not Publicly Verified:** Specific image/keyframe generator, character consistency method, voice/SFX/music tools, NLE software, and upscaler used by The Dor Brothers on *APEX* (`not publicly verified` — third-party blogs discuss Seedance 2.0's general capabilities rather than a confirmed Dor Brothers shot breakdown).
- **Sources (retrieved `2026-12-18`):**
  - Official studio site: `https://thedorbrothers.com`
  - `seedance2video.io` breakdown: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuSqh79fQyHqjysX0QDYT10Ab6aOYZYl7Rvdg-3YR_XFIG3wunKACWNmTc0yCTkqYTWbAdR5pNSphu4m0PvF4F_DVJJtSFtztnVuBGLdiGLpEboaZue1JQii7k01HymfLj-h4uBM9K0JzPp7kggsP2EYOGZ5LepZVDm8aU9ZVrUjTHasPm`

---

### 8. James Drake (`JamesDrakeTV` / `@JAMESDRAKETV`)

#### *The Little Prince* AI Short Film (104M+ views; note user prompt cites 55M views)
- *Disambiguation:* Separate from `@Saccc_c`'s 16-day WebGPU 3D *Little Prince* game (Claude Opus 5.5, Tripo AI, Blender, Unity). The viral AI short film is *THE LITTLE PRINCE Short Film* by **JamesDrakeTV** (104M+ views on YouTube; won Best Short Animation at SIAFF).
- **Verified Tools & Stack:**
  - **Visuals / Keyframes:** **Midjourney** (cross-pollinating hyper-real photography backdrops with storybook watercolor).
  - **Video Motion:** **Runway** (with Kling/Seedance also referenced in secondary coverage of the channel's toolkit).
  - **Voiceover:** **ElevenLabs**.
  - **Post-Production / Compositing / Audio Mix:** **Adobe Photoshop** (retouching/compositing), **Adobe After Effects** (VFX/stabilization), **Adobe Premiere Pro** (timeline edit), **Adobe Audition** (sound mixing).
- **Consistency Strategy:** Each planet/encounter was styled after distinct art movements (Cubism, Impressionism, Baroque) paired with watercolor textures, turning stylistic shifts into deliberate art direction while masking minor AI drift.
- **Not Publicly Verified:** Exact generation count, prompt text, or credit budget (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Creator site: `https://jamesdraketv.com`
  - Pipeline write-up (`devpost.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_Rz8RaMzYMLJqpnWC4j4en3Kk0E3ZgF08dhAJ9GRB46V_E5l4AdsiBC2i4KPq92qO03-q-Vqeq2d0GLnvW5iLcjzm9_y8aDpuDHKevEwx2S8rjaQXSeb0EjQ9z9EjtOjJD7PC`
  - `slopflix.tv`: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHv0YxJsdhLxTa38R4-ORE26EDf-9zuvuWkf7Bz0o0uaLGC13YUFKezE_A_qUkam5WxKAdJnr8S_ROhkoeSFMo4lWkytwmwakyzgdXMb3wib0rRU6Q9isHNem7bwSY=`

---

### 9. Max Barskih

#### *Reset* (~1.9M–2M views on YouTube, Higgsfield Film Festival)
- **Verified Tools & Credits:**
  - **Platform:** **Higgsfield AI** (submitted to Higgsfield Film Festival; Barskih acted as sole director/editor/crew).
  - **Color Grading:** Human color correction credited to **Kostiantyn Semerei**.
  - **Pacing Strategy:** Deliberately slow-burning pacing holding character presence/silence rather than rapid cuts.
- **Not Publicly Verified:** Specific underlying video/image model names inside Higgsfield, specific voice/audio generators, and specific NLE/grading software (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - YouTube credits/description (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwfppCD9WjAKPd1tj_1FT5AIQFOvPSyBQyM20YeTvSc9XvZaDDgM-AGWG9V_I0kivQouFSeaKVq7aIumGTcn62xLsfeSO5nBkvwRcVBFPsKbaaU_CZp2QX8iB5souMzLdK`
  - View count ref (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEaej2QlS0TqGk8_Rled1z0FVLjnbN4udDJUFGtJQD1sXzXliBSgDf2cFAP4MEh2UMZSLKqejegCMKUUZgr-vM0rEjG4pKggZnAp1HAD8U0MKWbLNjdBwbEmyoRN3s7XBA=`

---

### 10. Mostafa Disha

#### *Leviathan* (4.2M+ views on YouTube, Higgsfield Talent Contest)
- **Verified Tools & Stack:**
  - **AI Video/Visuals:** **Higgsfield AI** (`higgsfield.ai`) for shot generation, character consistency, and creature-thriller motion.
  - **Post-Production:** **DaVinci Resolve** (editing, pacing, submarine/cruise-ship intercutting, sound design assembly).
- **Not Publicly Verified:** Specific sub-models used inside Higgsfield, and specific voice/SFX/music tools (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - YouTube credits (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH233tNDRiMhzaBdIIyFZ6EdzI05rwUEOuhgkWBdhqFpbjfZe6s2iJyKCcx5IAAi9bQIjFZdiPh3nDnaNUdfpjG7VWsFn8cKwEnMKETL6aE9tiAZgxQIHRz8XzYKT8w6Q7O`
  - Views ref (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPX5S617gsB_SiGtEQugq7RNbg0MToPvL2RtTf9AJLgPgdrpvJFW8XZYh0J0bz_2AlazQu8zoLT_t2FJJa85s3mX0ZYIrc3AQyXir9fbHzz3rZdzoMq49IjvNCQr0UFuk=`

---

### 11. John C. Martin II & Luis Romero Rubio (`Hasbroki`)

#### A. *RUS-T* (*Rust-T*) — John C. Martin II (NY Short Animation Film Festival)
- **Verified Tools & Stack:**
  - **3D Character Sculpt & AI Actor:** **Reallusion Character Creator 5** + **Headshot 2** (saved as reusable AI Actor).
  - **3D Pre-Vis, Blocking & Camera Control:** **iClone 8** (virtual set layout, motion blocking, exact focal lengths e.g. 20mm/35mm/50mm).
  - **3D-Guided AI Pipeline:** **Reallusion AI Studio** → **Nano Banana** (stylized image pass guided by 3D viewport) → **Seedance** (video animation preserving iClone camera moves).
  - **Post-Production:** **Adobe Premiere Pro** (assembly, color grading, sound design).
- **Not Publicly Verified:** Specific voice synthesis or music generation tools (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Breakdown (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHSgVPOcVhemoxqAKZt-Sdaw7JleyqE0YQaeRALTHmYKQewaOaT7eQQeGZmsKnsEZImrFNTkEaAAmihW503Yso4Md54iYkljxbV2HMv6IZBcOOHeFgUjeiu46b24_m1qQ==`
  - Lens/Headshot detail (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHegYlQtOC7RQ0F9-sDAsKpZEHr7WXXyD0vX7LeeGxgAzDwhJmkG8uamVqf8ABZOpyrUc6aRntu63IiviQ5TxVLx0a1Ja-iQceFdsgC0ySBe22-RJGNUAzbCrIjXcIcjN-Wjx7TQ-dd`

#### B. *OTTO* — Luis Romero Rubio (`Hasbroki`, Higgsfield Global Film Festival)
- **Verified Facts:** Submitted to **Higgsfield Global Film Festival**; coverage notes Hasbroki achieved character/narrative execution without heavy reliance on traditional 3D software like Blender.
- **Not Publicly Verified:** Specific image/video sub-models, voice/audio tools, upscalers, and NLE software (`not publicly verified` — secondary write-ups only describe generic festival-era workflows).
- **Sources (retrieved `2026-12-18`):**
  - `youtube.com`: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOrI0C-2_AT2nDSNKRUFyo2j8Z7BLeRnsCSeMHkNRAFVr8tiU7ztOIKw__NV5sPfQHHwB3Q0-Q0vmUx84jeJqk3OzkXehEooG_4G4frTAi1EKXvkNhHICy2cVgAYeGzvcb`
  - `cordobaplay.com.ar`: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEoKFa520Edh5E4DitBshXD0j1lJFqc1qpHp0n6DSUTY6BWGIVnLwxoTBRRukDurNrIGhbL0OeD-ZGI9-gcOyUsZpsa_j0qTtmF4g4pj_nJ8S-VAxhhigPc11L4hkiHiz7wm07T4saaLGeqCgglN1f_XAfJFX6vjRvJGw==`

---

### 12. Robert Gaudette, Ernest Desumbila & Jiaze Li (`DiDi_OK`)

#### A. *A Face Only a Mother Could Love* — Robert Gaudette (Runway AIFF Grand Prix; Reply AIFF Venice 1st)
- **Verified Tools & Stack:**
  - **Image / Character Consistency:** **Midjourney** (comprehensive character sheets locking Marcel Dupont's facial deformity, wardrobe, and Parisian palettes).
  - **Video Generation:** **Runway**.
  - **Voiceover:** **ElevenLabs** (calm, deadpan, empathetic literary narration).
  - **Music / Score:** **Suno AI** (worn-in, slow melancholic accordion score).
- **Consistency & Editing Method:**
  - **"Behavior Test" QC:** Discarded visually strong renders whenever Marcel's physical movement or mannerisms drifted out of character.
  - **Short Storybook Cuts:** Cut every ~2–3 seconds to prevent long-shot AI degradation while creating a Wes-Anderson-style fable rhythm.
- **Not Publicly Verified:** Specific NLE software used for assembly (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - YouTube film: `https://www.youtube.com/watch?v=UeX7yTc5zgY`
  - AI Motion Tools breakdown: `https://aimotiontools.com/a-face-only-a-mother-could-love-robert-gaudette/`
  - Curious Refuge gallery: `https://curiousrefuge.com/ai-film-gallery/a-face-only-a-mother-could-love`

#### B. *Looking 4 Perseida* — Ernest Desumbila / *Artificial Fried Chicken* (`#SpecialForAAIFF`)
- **Verified Tools & Credits:**
  - **Concept & Character Design:** **GPT** + **Google Nano Banana Pro** (Ernest Desumbila).
  - **Video Generation & VFX Base:** **Seedance 2.5** (directed by Ernest Desumbila; VFX/compositing by Juan Gorospe, Guillem Maresma, Yukio Montilla).
  - **Upscaling & Texture:** **Magnific AI**.
  - **Voice Generation:** **ElevenLabs** (implemented by João Teixeira).
  - **Music & Audio:** **Suno Music** (original lyrics by Desumbila, alongside tracks by Detroit Dolphins, Chrome Horses, Elias Goku Vesper); sound design & editing by João Teixeira; final mix by Llorenç Peris; color grading by Ernest Desumbila.
- **Not Publicly Verified:** Specific NLE, compositing, or grading software names (`not publicly verified`).
- **Sources (retrieved `2026-12-18`):**
  - Official YouTube credits (`youtube.com`): `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhzFiPx-o8w3K_sMtBFPQmxK9Ixh5QXHBTKc_IyW7tpixKbC-AxaKK5ATWd-WwpjgkhwlPcxEuf6zM4f6m42gXglCHr6iQ0v5Zx542G98BE-xW19mBKdTMwn2asjc9WBVc`

#### C. *Candy* — Jiaze Li (`DiDi_OK`)
- **Verified Tools & Stack:** **Seedance 2.5** (via **BytePlus / Dreamina** ecosystem), using multi-image referencing for character sheets, deadpan expressions, props, and recurring location blocks.
- **Not Publicly Verified:** Specific LLM, voice/SFX/music tools, and NLE software (`not publicly verified` publicly for *CANDY*).
- **Sources (retrieved `2026-12-18`):**
  - YouTube film: `https://www.youtube.com/watch?v=fB_wr-FheSk`
  - `curiousrefuge.com`: `https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYoQMHVA6rsa4iRAVuEgW9mmDloq76CBrP3t0mhgsgYsCHIsmlmjgIqHQ50JrgefzJgQy8kOJ1RFC8zo9EfCaev-NgJ0Hj5olBwZNewbvXZ2QRtF23A5BryfumaXsBuuK0_-BitwNOXBUT2axW9fmJTuxd`

---

## Top Cross-Creator Craft & Pipeline Lessons
1. **Stills-First / Assets-First Locks Beat Prompt-and-Pray:** Purga Studio (*Listen to Meh* — 1,150+ gens, ~20:1 ratio), AIST (*Fukushima* — 1,500+ location assets, 3,104 gens → 17 clips), Zack Murray (*The Field Agent* — ~900 gens, 47% Nano Banana Pro / 44% Seedance 2.5), and Nikolay Shestak (*The First Honest Day*) all lock character sheets, environment packs, and start frames *before* video synthesis.
2. **3D Viewport Blocking Eliminates Camera/Spatial Drift:** AIST (*Blender* blockouts) and John C. Martin II (*Character Creator 5 + iClone 8 + AI Studio* with exact 20/35/50mm lenses) treat 3D pre-vis as a structural ControlNet for AI video.
3. **Selective Frame-Locking & Micro Re-Renders Save Budget:** AIST used *Seedance 2.5 Edit* to freeze good frame ranges (`1–49`, `121–168`) and regenerate only broken middle frames (`50–120`); Shestak isolates broken 3–4s chunks instead of re-rolling whole clips.
4. **Audio & Edit Rhythm Disguise AI Limits:** *Listen to Meh* bypassed lip-sync via silent physical comedy; *A Face Only a Mother Could Love* used 2–3s storybook cuts + Suno accordion + ElevenLabs narration; *The First Honest Day* used human actors (**SYNCMER**) + **Dehancer** film emulation; *Fukushima* masked cuts with match-action + alarm/rumble audio bridges.
5. **Traditional Post-Production Is Universal:** Every top winner with disclosed post-production finishes outside the AI generator—most commonly **DaVinci Resolve** (+ **Dehancer**), **Adobe Premiere Pro / After Effects / Audition**, and **Magnific AI** for texture/upscaling.
