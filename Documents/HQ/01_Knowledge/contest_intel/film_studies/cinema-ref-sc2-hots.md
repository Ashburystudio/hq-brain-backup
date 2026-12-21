# Cinema Reference Study — `StarCraft II: Heart of the Swarm` (`cinema-ref-sc2-hots`)

## Header Telemetry & Method
- **Title:** `StarCraft II: Heart of the Swarm Opening Cinematic` (**NON-AI studio CGI benchmark**)
- **Channel / Upload / URL:** `StarCraft` | `2013-01-22` | https://www.youtube.com/watch?v=MVbeoSPqRs4 | `45,435,311` views / `315,172` likes (`0.69%` L/V)
- **Method:** `frames + FFmpeg telemetry + deterministic audio-sync/band-split` | **Transcript:** `unavailable (offline sandbox; zero dialogue invented)`
- **Spec:** `02:55.3` (`175.31s`) | `854x480` (`16:9`) | `24.0 fps` | `7.37 MB`
- **Cuts & Shot Lengths:** **`10` cuts (`11` shots) at `0.28` vs `30` cuts at `0.16`** (`3.0×` divergence) · **`3.4 cpm`** · min `0.75s` · **med `4.0s`** · **mean `15.94s`** · **p90 `44.38s`** · **max `52.37s`**
- **Quartile Curve (`Q1→Q4`):** `Q1 (00:00.0–00:43.8)`: `1c / 1.4 cpm / med 21.91s` → `Q2 (00:43.8–01:27.7)`: `1c / 1.4 cpm / med 21.91s` → `Q3 (01:27.7–02:11.5)`: **`7c / 9.6 cpm / med 1.67s`** → `Q4 (02:11.5–02:55.3)`: `1c / 1.4 cpm / med 21.91s`
- **Peak 15s Window:** `01:27.3–01:42.3` (`7` cuts — `70%` of all `0.28` cuts in one 15s burst)
- **Audio:** `-14.4 LUFS` · **`LRA 12.4 LU`** · Peak **`+0.5 dBTP`** *(cleanest mastering headroom of all 4 references)* · Silence `14.38s` (`8.2%`, `3` gaps) · Energy-mean: Full `-17.7` / **Sub `<140Hz` `-19.5`** / Mid `300–3k` `-25.4` / High `>3.5k` `-32.5 dBFS` (`Mid−Sub = -5.9 dB`)

---

## 7-Lens Cinema Autopsy

### 1. `0–5s` Hook & Legacy Wrapper (`hook_sheet.jpg`)
- `00:00.0–00:08.45` opens on a silent ESRB `T` rating card (`-120.0 dBFS`), transitioning through dark city lights (`00:09.0`) into Blizzard's blue plasma logo (`00:10.0–00:14.0`) and a quiet `3.45s` breath (`00:19.10–00:22.55`, `-87.1 dBFS`).
- The cinematic proper launches at `~00:25.0` with a sweeping, continuous aerial drift across a smoking, desaturated concrete metropolis (`beats_sheet.jpg`).

### 2. Story Spine & Visual Subtext (`beats_sheet.jpg`)
- **Act I (`00:25–00:55`, `Q1: 1c / 1.4 cpm`):** Continuous camera fly-through from ruined skyline (`00:25.0`) straight through a shattered cockpit (`00:30.0`), banking past colossal alien tentacles/leviathan hulls (`00:35.0–00:50.0`) down to street level (`00:55.0`).
- **Act II (`00:55–01:27.3`, `Q2: 1c / 1.4 cpm`):** Seamless ground-level tracking alongside heavy mechanized walkers, infantry, and tanks rolling into an overcast plaza (`01:00.0–01:25.0`), building dread via scale and engine rumble rather than cutting.
- **Act III (`01:27.3–02:11.5`, `Q3: 7c / 9.6 cpm / med 1.67s`):** Swarm eruption (`01:27.3–01:42.3`, `action_sheet.jpg`)—heavy tank barrel revealed behind orange blast curtain (`01:27.3–01:28.3`), colossal Ultralisk smashing through Marines amid pyroclastic fireballs (`01:31.8–01:41.8`), ending in an **orbital/nuclear whiteout flash (`02:05.0`, `-12.6 dBFS` window peak at `02:00–02:05`)**.
- **Act IV (`02:11.5–02:55.3`, `Q4: 1c / 1.4 cpm / med 21.91s`):** Smoke clears to reveal Sarah Kerrigan silhouetted atop a ruined tower (`02:10.0–02:15.0`) → **scale-collapse dissolve into her waking in a dark containment lab (`02:20.0–02:35.0`, audio plunging `-20.2 dB` to `-32.8 dBFS` at `02:30–02:35`)** → purple-lit `STARCRAFT II: HEART OF THE SWARM` title (`02:45.0–02:50.0`) and `4.05s` silent tail (`02:51.30–02:55.35`, `-120.0 dBFS`).

### 3. Cinematography, Lighting & Color Arc — Explaining `10` Cuts (`0.28`) vs `30` (`0.16`)
Why does a `02:55` blockbuster cinematic register only **`10` hard cuts at `0.28`** (`mean 15.94s`, `max 52.37s`) while showing **`30` transitions at `0.16`**?
1. **Desaturated Slate-Grey Tonal Compression (`00:25–02:15`):** Over `85%` of the film stays inside a tight monochrome ash/concrete/fog palette (`beats_sheet.jpg`). Without stark hue or exposure jumps between shots, subtle camera transitions stay below `0.28` luminance-histogram thresholds.
2. **Sweeping "Oner" Architecture + Occlusion Stitching (`Q1/Q2/Q4` at `1.4 cpm`):** Extended `20–52s` camera journeys glide through cockpit frames (`00:30.0`), fog banks, and foreground armor/machinery, registering as `0.16` local motion/dissolve shifts instead of hard scene breaks.
3. **Pyroclastic Fire & Flash-Bloom Curtains (`01:27.3`, `01:31.8`, `01:33.8`, `01:37.3`, `02:05.0`):** Rather than sharp picture-to-picture cuts, orange fireballs and the `02:05.0` whiteout dissolve bridge shots organically.

### 4. Editing Rhythm & Pacing Math
- **Focal Burst Architecture (`1.4 → 1.4 → 9.6 → 1.4 cpm`):**
  - `70%` (`7 / 10`) of the entire film's hard cuts fire inside a single **`15s` explosion (`01:27.3–01:42.3`)**; the remaining `160s` contain just `3` hard cuts (`Q1`, `Q2`, `Q4` = `1` cut each, `med 21.91s`).
  - Compressing all aggressive cutting into one sudden eruption makes the surrounding `44–52s` panoramic glides feel hypnotic and colossal.

### 5. Audio Dynamics, Sub-Dominant Floor & Sync (`audio_sync.md`)
- **Constant Sub-Dominant Floor (`33/33` active 5s windows, `100%`):** `Mid−Sub = -5.9 dB` mean, deepening to `-10.5 dB` at the `02:00–02:05` `-12.6 dBFS` detonation peak and `-13.4` to `-16.8 dB` during the `02:45–02:55` title tail.
- **`+20.2 dB` Active Span (`LRA 12.4 LU`, `+0.5 dBTP` clean headroom):** `-12.6 dBFS` battle peak (`02:00–02:05`) collapses `-20.2 dB` to `-32.8 dBFS` (`02:30–02:35`) for the intimate lab awakening.
- **Focal-Burst Cut Sync (`±100ms` `30.0%` | `±150ms` `40.0%` | median `467.0 ms`):** `3` of the `10` hard cuts lock tightly inside the `15s` battle peak: `01:27.29` (`-8 ms` Full+Sub `+8.4 dB`), `01:35.38` (`+75 ms` Sub `+6.9 dB`), and `01:37.21` (`-92 ms` Sub `+6.5 dB`).

### 6. Directorial Craft → AI Filmmaking Translation
1. **Use Tonal Compression to Stitch AI Clips Seamlessly:** Locking a sequence to a narrow slate-grey/fog palette plus foreground smoke/armor wipes drops harsh cut perception by `3×` (`c28=10` vs `c16=30`), creating the illusion of a single continuous `50s` camera shot from `4–5s` AI generations.
2. **Hoard Hard Cuts for One `15s` Focal Burst:** Keeping `Q1/Q2/Q4` at `1–2 cpm` gives a short `7`-cut combat burst (`01:27–01:42`) overwhelming impact without exhausting the viewer.
3. **Collapse Scale via Whiteout + `-20 dB` Acoustic Drop (`02:05 → 02:30`):** Dissolving an apocalyptic blast straight into a quiet close-up (`-32.8 dBFS`) delivers instant narrative twist authority.

### 7. Emotional / "Chills" Forensics
1. **Cockpit-to-Leviathan Continuous Reveal (`00:30–00:50`)** establishing unstoppable biological scale.
2. **Zero-Warning `-8 ms` Blast Eruption (`01:27.29`)** snapping a `52s` slow build into kinetic hell.
3. **Whiteout-to-Lab Twist (`02:05 → 02:30`, `-20.2 dB` drop)** reframing city-wide annihilation as a single waking vision.

---

## Peak Set-Piece Lens (`action_sheet.jpg`, `01:27.3–01:42.3`, `7` cuts)
- Full-frame orange blast curtain (`01:27.3`) → heavy siege tank cannon elevation (`01:27.8–01:28.3`) → high-angle urban street flooded by Zerg swarm (`01:28.8–01:31.3`) → sweeping fireball wipe (`01:31.8`) → colossal Ultralisk emerging behind tank explosion (`01:32.3–01:33.3`) → vertical flame wall (`01:33.8`) → roaring Ultralisk charging Marines (`01:34.3–01:34.8`) → Marines firing from street level (`01:35.3–01:36.3`) → secondary detonation & Ultralisk rampage (`01:36.8–01:38.3`) → desperate close-range rifle fire & Marine knockback (`01:38.8–01:41.8`).

---

## Strict Delta Audit
### Already Covered / Disregard
- `Q1` long hold, `Q4` deceleration, smoke/fire curtain wipes (`01:27.3`, `01:31.8`), Constant Sub-Dominant Floor (`-5.9 dB`), Misdirection Plants (dream reveal), pre-cut `1–3` frame lead (`-8 ms`, `-92 ms`), Visual Shields (Terran visor helmets).

### Net-New Process Upgrades
1. **Tonal-Compression "Oner" Stitching (`c28=10` vs `c16=30`, `mean 15.94s`, `max 52.37s`):** Compressing `85%+` of runtime into a desaturated slate-grey/fog palette with foreground occlusion passes turns discrete shots into a perceived single-take camera sweep.
2. **Focal-Burst Cut Budgeting (`70%` of hard cuts inside one `15s` window):** Holding `1.4 cpm` across `Q1`, `Q2`, and `Q4` (`1` cut each) while concentrating `7` hard cuts into `Q3` (`01:27.3–01:42.3`) produces extreme structural contrast at minimal edit count.
3. **Whiteout-to-Intimate-Awakening Scale Collapse (`02:05.0 → 02:20–02:35`, `-20.2 dB` drop):** Using an apocalyptic flash-bloom to dissolve directly from macro city destruction into an isolated close-up reframes the preceding battle as internal premonition.

---

## Off-Limits IP
Blizzard Entertainment / StarCraft II lore, Sarah Kerrigan, Terran Marine/Siege Tank designs, Zerg Ultralisk/Leviathan designs, `STARCRAFT II` logos, and Blizzard cinematic footage.
