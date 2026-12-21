# Cinema Reference Study — `StarCraft II: Legacy of the Void` (`cinema-ref-sc2-lotv`)

## Header Telemetry & Method
- **Title:** `StarCraft II: Legacy of the Void Opening Cinematic` (**NON-AI studio CGI benchmark**)
- **Channel / Upload / URL:** `StarCraft` | `2015-09-13` | https://www.youtube.com/watch?v=M_XwzBMTJaM | `22,510,688` views / `196,133` likes (`0.87%` L/V)
- **Method:** `frames + FFmpeg telemetry + deterministic audio-sync/band-split` | **Transcript:** `unavailable (offline sandbox; zero dialogue invented)`
- **Spec:** `03:18.1` (`198.07s`) | `854x480` (`16:9`) | `24.0 fps` | `12.69 MB`
- **Cuts & Shot Lengths:** `42` cuts (`43` shots) at `0.28` (`79` at `0.16`) · **`12.7 cpm`** · min `0.16s` · **med `1.21s`** · mean `4.61s` · p90 `17.07s` · **max `44.37s`**
- **Quartile Curve (`Q1→Q4`):** `Q1 (00:00.0–00:49.5)`: **`1c / 1.2 cpm / med 24.76s`** → `Q2 (00:49.5–01:39.0)`: `6c / 7.3 cpm / med 7.58s` → `Q3 (01:39.0–02:28.6)`: **`30c / 36.4 cpm / med 0.59s`** → `Q4 (02:28.6–03:18.1)`: `5c / 6.1 cpm / med 7.29s`
- **Peak 15s Window:** `01:47.0–02:02.0` (`21` cuts)
- **Audio:** `-9.6 LUFS` · **`LRA 12.2 LU`** · Peak **`+2.2 dBTP`** *(master AI output `<= -1.0 dBTP`)* · Silence `10.7s` (`5.4%`, `3` gaps) · Energy-mean: Full `-12.0` / **Sub `<140Hz` `-13.6`** / Mid `300–3k` `-19.7` / High `>3.5k` `-27.7 dBFS` (`Mid−Sub = -6.1 dB`)

---

## 7-Lens Cinema Autopsy

### 1. `0–5s` Hook & Brand Wrapper (`hook_sheet.jpg`)
- `00:00.0–00:06.15` holds an ESRB rating slate in `-120.0 dBFS` silence, followed by Blizzard's blue plasma-flare logo animation (`00:07.0–00:14.0`) and a `1.0s` quiet drop (`00:17.10–00:18.10`, `-47.9 dBFS`).
- The **narrative hook (`00:18.25`, `+200 ms` behind `-36.4 dBFS` `+7.6 dB` entrance)** opens on an unbroken **`44.37s` sweeping aerial approach** across jagged alien spires and ruined golden-hour plains (`00:18.4`). Note for AI shorts: strip legacy `17s` studio slates and start directly on the `00:18.25` monumental fly-in.

### 2. Story Spine & Visual Subtext (`beats_sheet.jpg`)
- **Act I (`00:18–00:49.5`, `Q1: 1c / 1.2 cpm`):** One continuous `44.37s` aerial fly-in establishes ancient scale and the outnumbered Protoss reclamation force advancing across dusty ruins.
- **Act II (`00:49.5–01:39.0`, `Q2: 6c / 7.3 cpm`):** Close-quarters blade-and-swarm clash (`01:02.8–01:03.5`) → sky-high cyan orbital warp beam (`01:12.8`, `-8.0 dBFS` window peak `01:10–01:15`) → lone golden warrior holding the ruined ridge against amber dusk (`01:17.9–01:25.5`).
- **Act III (`01:39.0–02:28.6`, `Q3: 30c / 36.4 cpm / med 0.59s`):** Desperate psionic fusion—three High Templar merge inside a blinding lightning vortex into a towering Archon (`01:47.2–01:57.7`) → cyan plasma shockwave sweeps the dusk battlefield (`01:58.1–02:19.5`) → double white-cyan flash bloom (`02:21.7–02:23.4`) → **`4.0s` quiet drop (`02:23.80–02:27.80`, `-58.0 dBFS`)** as a crimson/blue warp ring hovers over the exhausted lone warrior (`02:23.7`).
- **Act IV (`02:28.6–03:18.1`, `Q4: 5c / 6.1 cpm / med 7.29s`):** Vertical blue warp-pylon anchors the ridge (`02:42.2`, `02:43.38` `-4.3 dBFS`) → **reinforcements drop down vertical light pillars (`02:55.9`)** charging beside the hero (`02:57.96` `-42 ms` sub hit) → `4.95s` `-120.0 dBFS` black tail (`03:13.15–03:18.10`).

### 3. Cinematography, Lighting & Color Arc
- **Macro-Faction Color Polarity:** Opposing forces are instantly readable even at `0.59s` median cuts because **Amber/Gold Dusk + Ochre Dust** (terrestrial ruin / biological Zerg mass) directly collides against **Electric Cobalt/Cyan Plasma** (Protoss psionic shields, Archon, warp pillars).
- **White-Out Energy Bloom Transitions (`01:47–01:48`, `01:49.5`, `01:57.5`, `02:21.7`):** Instead of dark cuts, blinding cyan-white full-frame blooms bridge multi-body transformation and massive energy releases seamlessly.
- **Vertical Anchor Composition (`01:12.8`, `02:42.2`, `02:55.9`):** Hope and reinforcement always arrive vertically from the sky (blue beam / pylon / warp columns) bisecting a horizontal amber ground plane.

### 4. Editing Rhythm & Pacing Math
- **Extreme `30×` Quartile Acceleration (`1.2 cpm → 36.4 cpm`):**
  - `Q1` holds `1` cut (`med 24.76s`, `max 44.37s`) to earn planetary/architectural scale.
  - `Q2` steps up gently to `7.3 cpm` (`med 7.58s`) as ground combat begins.
  - **`Q3` explodes 30× to `36.4 cpm` (`med 0.59s`, `21` cuts in `01:47–02:02`)** during the Archon fusion and shockwave rout.
  - `Q4` decelerates back to `6.1 cpm` (`med 7.29s`) so the pylon warp-in and charge land heroically.

### 5. Audio Dynamics, Sub-Dominant Floor & Sync (`audio_sync.md`)
- **Constant Sub-Dominant Floor (`38/38` active 5s windows, `100%`):** `Mid−Sub = -6.1 dB` mean, widening to `-12.3 dB` at the `01:10–01:15` `-8.0 dBFS` warp-beam peak and `-15.1` to `-16.5 dB` during `00:05–00:20` low rumble.
- **`+23.1 dB` Active Span:** `-31.1 dBFS` (`03:10–03:15`) vs `-8.0 dBFS` (`01:10–01:15`).
- **Extreme Bloom-Driven Sync Scarcity (`±100ms` only `4.8%` | median offset `1016.5 ms`):** Only `2` cuts in the entire film hit within `±100ms` (`01:51.50` `-50 ms` sub hit; `02:57.96` `-42 ms` charge hit), while `c16=79` vs `c28=42` reflects continuous swirling lightning/whiteout dissolves rather than dry frame-hard cuts.
- **Pre-Payoff `4.0s` Quiet Drop (`02:23.80–02:27.80`, `-58.0 dBFS`):** Empties the acoustic field right after the flash-bloom so the `02:42.2` pylon activation (`-4.3 dBFS` onset at `02:43.25`) delivers maximum relief.

### 6. Directorial Craft → AI Filmmaking Translation
1. **Use White-Out Energy Blooms to Hide AI Morphs:** When transforming characters or unleashing supernatural blasts, ramp glow/exposure to `100%` white-cyan for `0.5–1.0s` (`01:47–01:48`, `01:57.5`) and cut inside the bloom rather than morphing limbs directly.
2. **Assign Strict Color Polarity to Combatants:** Give Side A cool cyan/blue light sources and Side B warm amber/dust so fast `0.5s` action cuts never confuse viewer spatial orientation.
3. **Hold `Q1` Wide Scale Before `Q3` Hyper-Cuts:** Earning `1–2 cpm` patience in Act I makes a `30+ cpm` Act III climax feel epic rather than chaotic.

### 7. Emotional / "Chills" Forensics
1. **Three-into-One Sacrificial Fusion (`01:48.5–01:57.0`)** punctuated by the `01:51.50` (`-50 ms`) sub lock.
2. **`4.0s` Exhausted Quiet Drop (`02:23.8–02:27.8`)** right before the lone survivor plants the beacon.
3. **Vertical Light-Pillar Reinforcement Charge (`02:55.9`, `02:57.96` `-42 ms`)** resolving isolation into unstoppable unity.

---

## Peak Set-Piece Lens (`action_sheet.jpg`, `01:47.0–02:02.0`, `21` cuts)
- `1.0s` white-cyan flash curtain (`01:47.0–01:48.0`) → three armored figures channeling arcs (`01:48.5–01:49.0`) → flash cut (`01:49.5`) → spiraling plasma vortex collapsing bodies inward (`01:50.0–01:53.5`) → towering lightning Archon emerges against warm dusk ruins and charges palm (`01:54.0–01:57.0`) → full-frame whiteout blast (`01:57.5`) → cyan plasma tidal wave sweeping amber hillside (`01:58.0–01:59.5`) → colossal horned beast tumbling through heavy dust (`02:00.0–02:01.5`).

---

## Strict Delta Audit
### Already Covered / Disregard
- `Q1` long hold & `Q4` deceleration, Constant Sub-Dominant Floor (`-6.1 dB`), Sync Scarcity, ground-physics dust/weight inserts (`02:00.0–02:01.5`), blackout/quiet pre-impact dips (`02:23.8–02:27.8`), Visual Shields (armored/psionic silhouettes).

### Net-New Process Upgrades
1. **Extreme `30×` Quartile Acceleration (`1.2 cpm → 36.4 cpm`, `med 24.76s → 0.59s`):** Combining a `44s` unbroken aerial opener with a `21`-cut/`15s` climax creates massive dynamic range without mid-film bloat.
2. **White-Out Energy Bloom Morph Bridges (`01:47–01:48`, `01:49.5`, `01:57.5`, `02:21.7`):** Overexposed `#FFFFFF`/cyan energy blooms (`4.8%` `±100ms` cut-sync; `c16=79` vs `c28=42`) seamlessly hide character fusion/transformation cuts under swelling continuous audio.
3. **Macro-Faction Color Polarity (`Amber Dusk` vs. `Cobalt/Cyan Psi`):** Hard-coding opposing armies to warm vs. cool light sources keeps `0.59s` melee cuts instantly readable.
4. **Vertical Beacon-to-Reinforcement Payoff (`02:42.2 → 02:55.9`):** Resolving a lone-survivor crisis by bisecting the horizontal horizon with vertical light-shaft drops.

---

## Off-Limits IP
Blizzard Entertainment / StarCraft II lore, Protoss / High Templar / Archon / Zerg / Ultralisk designs, Khaydarin pylons, Aiur, and Blizzard logos/cinematic footage.
