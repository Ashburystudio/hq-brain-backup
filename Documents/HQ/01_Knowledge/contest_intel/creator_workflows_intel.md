# Creator Workflows & Verified AI Film Stacks (`creator_workflows_intel.md`)

> **Full citations, URLs & notes:** See [`film_studies/_creator_workflows_web_research.md`](film_studies/_creator_workflows_web_research.md) (retrieved `2026-12-18`). Anything not publicly disclosed by the creator is marked `—` (`not publicly verified`).

## Quick-Reference Matrix
| Creator | Film (Outcome) | Image / 3D Lock | Video Engine | Audio / Voice | Post / Finish | Gen Ratio / Notable Trick |
|---|---|---|---|---|---|---|
| **Nikolay Shestak** (`@shestak_film`) | *The First Honest Day* (`$450k`) | Midjourney, Seedream | Seedance | Suno + SYNCMER real human dubs | DaVinci Resolve + **Dehancer** | Stills-first anchors; surgical 3–4s re-renders |
| **Purga Studio** (`@nue_nue`) | *Listen to Meh* (`$500k`) | Higgsfield Soul Cinema, Blender | Higgsfield Cinema Studio / Seedance | Dialogue-free *(SFX tool —)* | DaVinci Resolve | **1,150+ gens (~20:1)**; multi-angle asset sheets |
| **AIST** (`@aist`) | *Fukushima* (`$200k`) | Seedream 5.0 Pro, GPT Image 2.5, Nano Banana 2, **Blender** | Seedance 2.5 & **2.5 Edit** | Audio bridges *(tool —)* | — | **3,104 gens → 17 clips (~180:1)**; **frame-span locking** (fix mid-clip only!) |
| **M. Nassar (`@mrabujoe`) & S. Meyer** | *Grandma vs Wasp* (`$150k`) | Higgsfield **SOUL 2.0 / Soul ID** | Higgsfield Cinema Studio | — | Traditional NLE | 1-week remote sprint; `0.88s` med cuts |
| **Zack Murray** (`@zackmmurray`) | *The Field Agent* (`$100k`) | Nano Banana Pro (`~47%`) | Seedance 2.5 (`~44%`) | — | Traditional NLE | **~900 gens**; reused char/env nodes & start frames |
| **Abhik Banerjee** (Tamasha Studios) | *Sitara* (`$200k`) | — | — | Rollsound Studios (audio collab) | — | Human-first narrative craft |
| **The Dor Brothers** | *APEX* (`20M/48h X`) | — | **Seedance 2.0** | — | — | **24-hour sprint**; polarizing social wrapper |
| **James Drake** (`JamesDrakeTV`) | *Little Prince* (`104M`*) | Midjourney, Photoshop | Runway | ElevenLabs | AE, Premiere, Audition | Per-planet art-movement style lock (*likely paid ad boost: 0.0017% likes*) |
| **Max Barskih** | *Reset* (`2.0M`, `1.14%` likes) | Higgsfield AI | Higgsfield AI | — | Kostiantyn Semerei color grade | Solo crew; slow-burn `3.04s` med |
| **Mostafa Disha** | *Leviathan* (`4.29M`) | Higgsfield AI | Higgsfield AI | Tension sound layering | DaVinci Resolve | Double-meaning radar/curfew twist |
| **John C. Martin II** | *RUS-T* (`1.26M+`, NYSAF) | **CC5 + Headshot 2 + iClone 8** (20/35/50mm), Nano Banana | Reallusion AI Studio, Seedance | — | Adobe Premiere Pro | 3D-to-AI actor sculpting & lens blocking |
| **Luis Romero Rubio** | *OTTO* (`760k+`) | Higgsfield ecosystem | Higgsfield ecosystem | — | — | Minimal 3D; LED visor face + simulation twist |
| **Robert Gaudette** | *A Face Only a Mother...* | Midjourney | Runway | ElevenLabs + Suno accordion | — | Strict **"Behavior Test" QC** + `2–3s` storybook cuts |
| **Ernest Desumbila** | *Looking 4 Perseida* (`$50k+`) | GPT, Nano Banana Pro, **Magnific AI** | Seedance 2.5 | ElevenLabs + Suno Music | Multi-artist VFX/comp/mix/grade | Visor-slit hero; brutal Q4 slow-down |
| **Jiaze Li** (`DiDi_OK`) | *Candy* (`$32k+` Venice) | Multi-image ref sheets | Seedance 2.5 (BytePlus/Dreamina) | — | — | Ensemble vignettes defeat single-hero drift |

## Top 4 Repeatable Pipeline Patterns Across Winners
1. **Assets-First / Stills-First Locking:** Every major winner locks character turnarounds, location packs, and start frames *before* rolling video — budget **`~20:1`** generation ratio for hero contest shorts.
2. **3D Blocking Eliminates Spatial Drift:** `Blender` (`Fukushima`, `Listen to Meh`) and `Character Creator 5 + iClone 8` (`RUS-T`) feed exact camera lenses/geometry into AI video models.
3. **Selective Frame-Span Editing Saves Credits:** Use `Seedance 2.5 Edit` frame-locking (freeze good frames `1–49` & `121–168`, re-render only `50–120`) or isolate broken `3–4s` beats (`Shestak`) instead of scrapping full clips.
4. **Human Post-Production Finish Is Universal:** Zero raw-gen winners — every disclosed flagship exits into `DaVinci Resolve (+ Dehancer)` or `Premiere Pro / After Effects` + `Magnific AI` + intentional audio dynamics.
