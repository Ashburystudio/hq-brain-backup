# Cinema Reference Study — `World of Warcraft: Wrath of the Lich King Cinematic Trailer` (`cinema-ref-wow-wotlk`)

## Header Telemetry & Method
- **Title:** `World of Warcraft: Wrath of the Lich King Cinematic Trailer` (**NON-AI CGI masterwork reference**)
- **Channel / Upload / URL:** `World of Warcraft` | `2010-01-23` | https://www.youtube.com/watch?v=BCr7y4SLhck | `27,623,137` views / `247,014` likes (`0.89%` L/V)
- **Method:** `frames + FFmpeg telemetry + deterministic audio-sync/band-split + YouTube VTT/metadata (no subjective waveform/music listening)`
- **Spec:** `03:21.5` (`201.48s`) | `854x480` (`16:9`) | `24.0 fps` | `8.78 MB`
- **Cuts & Shot Lengths:** `6` cuts (`7` shots) at `0.28` (`15` at `0.16` — `9` soft dissolves/whiteout transitions) · **`1.8 cpm`** · min `0.16s` · **med `23.55s`** · mean `28.78s` · p90 `60.67s` · **max `69.42s`**
- **Quartile Curve (`Q1→Q4`):** `Q1 (00:00.0–00:50.4)`: **`0c / 0.0 cpm / med 50.37s`** → `Q2 (00:50.4–01:40.7)`: `4c / 4.8 cpm / med 11.12s` → `Q3 (01:40.7–02:31.1)`: `1c / 1.2 cpm / med 25.18s` → `Q4 (02:31.1–03:21.5)`: **`1c / 1.2 cpm / med 25.19s`**
- **Peak 15s Window:** `01:15.2–01:30.2` (`3` cuts)
- **Audio:** `-18.1 LUFS` · `LRA 12.0 LU` · Peak `-1.0 dBTP` · Silence `10.54s` (`5.2%`, 2 gaps) · Energy-mean: Full `-21.9` / Sub `<140Hz` `-25.8` / Mid `300–3k` `-26.3` / High `>3.5k` `-39.1 dBFS` · **`Mid−Sub = -0.5 dB`** (`19/37` Sub-Dominant active windows)

---

## 7-Lens Cinema Short Autopsy

### 1. `0–15s` Hook & Dread Restraint (`hook_sheet.jpg`)
- Opens on `#000000` black (`00:00.0`) into an ESRB `TEEN` card (`00:01–00:05`) during `9.15s` of sub-threshold quiet (`00:00.00–00:09.15`, min `-120.0 dBFS`), then slowly reveals the gold-ember `BLIZZARD ENTERTAINMENT` emblem (`00:07–00:13`) before fading to black (`00:14.0`).
- Zero fast-cut hook: trusts deliberate silence and slow metallic-light emergence before the first story frame arrives after `00:15`.

### 2. Story Spine, Visual Subtext & Verified Transcript (`beats_sheet.jpg` + `transcript.txt`)
- **Ironic Contrapuntal Spine:** Every benevolent paternal blessing in King Terenas's voiceover is synchronously falsified by dark necromantic imagery on screen:
  - **Act I (`00:00–00:50.4`, `Q1: 0.0 cpm`):** Slowly pushes onto the Lich King seated on an ice-blue cavern throne (`00:17.2–00:28.7`) as VO begins (`[00:18–00:28]`: *"my son the day you were born the very forests of lordon whispered the name arthus"* — ASR spelling of *Lordaeron* / *Arthas*). Pure `#FFFFFF` blizzard flash (`00:34.5`) dissolves into a lone cloaked figure trudging across endless snow (`00:40.2–00:57.5`).
  - **Act II (`00:50.4–01:40.7`, `Q2: 4.8 cpm`):** Gauntleted hand beside frozen glacial eye (`01:03.2–01:09.0`) → Lich King stands framed by jagged peaks as VO declares (`[01:16–01:23]`): *"my child I watched with pride as you grew into a weapon of righteousness"* → slow hilt draw (`01:19.7–01:24.2`) → extended runeblade (`01:24.7–01:32.0`) while VO urges (`[01:34–01:49]`): *"remember our line has always ruled with wisdom and strength and I know you will show restraint when exercising your great power"*.
  - **Act III (`01:40.7–02:31.1`, `Q3: 1.2 cpm`):** Wide solitary shot plunging sword into the glacier (`01:55.0`) → radial cyan ice fracture (`02:00.7`) → storm-mist veil (`02:12.2`) parting to reveal an undead frost wyrm rising from the chasm (`02:17.9–02:35.2`).
  - **Act IV (`02:31.1–03:21.5`, `Q4: 1.2 cpm`):** Frost wyrm swoops over a marching horde of skeletal/undead legions (`02:40.9–02:52.4`) directly under the ironic climax (`[02:41–03:02]`): *"but the truest Victory my son is stirring the hearts of your people I tell you this for when my days have come to an end you shall be king"* → dead-center ECU of horned skull-helm & glowing cyan eyes (`03:03.9`) → title card (`03:09.7–03:15.4`) → `7.3s` digital silence (`03:14.20–03:21.50`, `-120.0 dBFS`).
- **VTT Hallucination / Artifact Flag:** `[00:48] near` and `[02:09] now` are isolated ASR fragments amid wind/score; `[02:31] [Applause]` is an auto-caption hallucination triggered by roaring storm/orchestral swell (`-19.7 dBFS`). Excluded from story interpretation.

### 3. Cinematography, Lighting & Color Arc
- **Monochrome Ice-Blue + Electric Cyan Practicals:** Entire 3-minute world stays locked inside slate-blue glacier/storm tones, reserving saturated electric cyan strictly for necromantic power (throne glow `00:17.2`, eyes `01:15.2`/`03:03.9`, cracking ice `02:00.7`, frost wyrm `02:29.4`).
- **Visual Shielding & Centered Gravitas:** The protagonist's face remains 100% masked beneath the horned skull-helm (`0%` bare skin); emotion is carried entirely by posture, sword-draw silhouette, and the final dead-center eye-slot ECU (`03:03.9`).

### 4. Editing Rhythm & Pacing Math
- **Ultra-Slow Dissolve Architecture (`1.8 cpm`, med `23.55s`, max `69.42s`):** Holding `0` hard cuts in the first `50.4s` (`Q1`) and only `1` cut each in `Q3` and `Q4` forces patience and mythic weight. The `2.5×` jump from `6` cuts (`0.28`) to `15` cuts (`0.16`) reflects soft dissolves, `#FFFFFF` blizzard flashes (`00:34.5`), and mist wipes (`02:12.2`) rather than percussive jarring cuts.

### 5. Audio Dynamics & Sync Profile (`audio_sync.md`)
- **Balanced Spectral Floor (`Mid−Sub = -0.5 dB`):** Unlike sub-crushed modern action trailers, Sub (`-25.8`) and Mid (`-26.3`) sit nearly level globally (`19/37` Sub-Dominant active windows), letting the warm spoken monologue occupy `300–3kHz` cleanly without muddying, while highs remain restrained (`-39.1 dBFS`). Sub surges selectively at mythic reveals (`00:40–00:50` `-8.0 dB`, `01:25–01:35` `-7.3 dB`, and `03:10–03:15` `-12.7 dB` post-title tail).
- **Anti-Sync Prestige Cutting (`0.0%` within `±150ms`, median offset `562.5 ms`):** Cuts deliberately float around musical phrases and VO breaths rather than snapping to drum transients; only `01:15.17` (`-183 ms` ahead of Sub onset) and `01:29.46` (`+158 ms` after `-17.7 dBFS` Full+Sub sword-point hit) sit near onsets.
- **`+17.4 dB` Macro Climb (`LRA 12.0 LU`):** `-30.8 dBFS` (`00:10–00:15`) → `-13.4 dBFS` (`02:50–02:55`, frost wyrm + undead army reveal).

### 6. Directorial Craft → AI Filmmaking Translation
1. **Narrate the Moral Opposite of the Visuals:** Pair a warm, dignified, unhurried paternal VO with cold, solitary, destructive visuals; let the collision between text and image generate tragedy without melodrama.
2. **Use Environmental Whiteouts (`#FFFFFF`) & Mist Wipes for Time/Scale Jumps:** In cold/bright biomes, a `1s` blizzard whiteout (`00:34.5`) or mist wall (`02:12.2`) bridges discontinuous AI locations as cleanly as a `#000000` blackout.
3. **Hold Long Slow Vectors Over `0`-Cut Dissolves:** Keep camera moves singular and glacial so `20s+` effective beat holds (assembled via slow-dissolved `5s` AI clips) feel intentional and monumental.

### 7. Emotional / "Chills" Forensics
1. **Tragic Irony Escalation:** Hearing a father bless his son's `"restraint"` and `"hearts of your people"` (`01:45–02:44`) while the son literally raises an undead dragon and corpse army (`02:29–02:52`) weaponizes nostalgia against horror.
2. **Vertical-to-Horizontal Scale Unlock (`02:00.7 → 02:35.2 → 02:52.4 → 03:03.9`):** Plunging the sword breaks the ice floor, lifting a towering frost wyrm overhead, widening to an endless marching horde, then snapping right back to a silent eyes-only ECU on `"you shall be king"`.

---

## Peak Set-Piece Lens (`action_sheet.jpg`, `01:15.2–01:30.2`, `3` cuts)
- **Slow-Motion Weapon Reveal (`01:15.2–01:29.7`):** Low-angle Lich King silhouette under storm clouds (`01:15.2–01:19.2`, VO `"weapon of righteousness"`) → tight ECU gauntlet gripping & slowly drawing the ornate skull-hilted runeblade across frame (`01:19.7–01:24.2`) → wide cut raising the sword (`01:24.7–01:25.7`) → dramatic frozen pause (`01:26.2–01:29.2`) → crisp horizontal blade extension (`01:29.7`) synchronized near the `01:29.30` Full+Sub hit (`+11.2 dB` jump).

---

## Strict Delta Audit
### Already Covered / Disregard
- Visual Shields, `Q1` long hold, `Q4` deceleration, double-meaning dialogue, afterimage silence tail (`03:14.20–03:21.50`), `+17 dB` macro climb (`P-024`, `P-032`–`P-036`).

### Net-New Process Upgrades
1. **Synchronous Ironic Eulogistic Spine (Beat-by-Beat Visual Refutation):** Structuring an entire piece so every noble, loving line of VO is literally falsified on-screen at the exact beat it is spoken (`01:16–03:03`), carrying tension with **`0.0%` cut-to-onset sync** (`med 562.5 ms`) and level `Mid−Sub` (`-0.5 dB`) voice clarity.
2. **Blizzard Whiteout (`#FFFFFF`) & Mist-Veil Dissolve Bridges (`00:34.5`, `02:12.2`):** Bright-biome environmental alternatives to blackouts for bridging huge location/scale leaps (`9` soft transitions between `0.16` and `0.28` cut thresholds).
3. **Lone-Antihero → Terrain-Fracture → Kaiju → Horde → Eyes-ECU Escalation:** Holding `~2` minutes on one solitary masked figure before shattering the ground plane (`02:00.7`) to unlock vertical monster scale (`02:35`) + horizontal army scale (`02:52`), then collapsing back to an ECU helm (`03:03.9`) on the final noun.

---

## Off-Limits IP
Blizzard Entertainment / World of Warcraft lore, Arthas Menethil, King Terenas Menethil II, Lich King armor / Helm of Domination, Frostmourne, Sindragosa, Lordaeron, `Wrath of the Lich King` logo/title, and official Blizzard cinematic footage.
