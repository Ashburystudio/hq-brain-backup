---
name: creative-pipeline
description: How the Studio runs Robert's creative skills: defaults, exploring, who does which step.
---

# Creative pipeline

Robert wrote seven creative skills for chat. Here they run inside bots. This skill is the glue. On any short-drama, cinematic-short, series, or prompt-writing job, read it first, then open only the one skill your step needs. The big ones are 11–18k tokens; one job per chat. Nothing starts until Robert has approved the idea (G1, taste-loop §8).

## Defaults and exploring
Ashbury's look and sound (brief §3 and §5) is the **default**, not a limit. Exploring is a Studio principle, and Robert directs it: a piece explores when he says so (a new format, genre, look, sound or tool). Don't push exploring on him.
- Every `brief.md` has a **Look and sound** line. Default: the Ashbury defaults. A piece that explores names what it drops and why ("Explore: handheld, warm palette, music-led"). Robert approves the departure by approving the idea at G1. Anything not named keeps the default. If Robert supplies a format skeleton or departure from outside the Studio, name it on the Look and sound line along with what it changes (pace, cuts, captions, sound); it's approved with the idea at G1.
- Not up for exploring: AGENTS.md §3, the safety rules below, a client's own brief on client work, copy rules on the Ashbury account, the clone disclosure. The meme account stays outside this team (D-006).
- Where his skills and the defaults disagree and the brief names no departure, the default wins:

| His skills say | Default does |
|---|---|
| Sound layers: low rumble, risers, hard hits, music (video-prompter-2 §6, cinematic-shorts Step 6) | Video prompts stay visual. Sound is 08's, under sound-design: the brand tone, presence not tension, no risers, rumble or bass drops |
| Handheld, whip pan, FPV dive, dolly zoom, speed ramp, Dutch angle | Push-in, slide, orbit, static, light-move only (shot-design) |
| Light ratios from 2:1, several light styles | One motivated source per shot, key to fill at least 4:1 |
| Location watchlist avoids fog, haze, god rays | Depth (fog, water, particulate) is a required motif: honor it, make it particular |
| Text rendered in frame | No text in prompts; title cards and captions are made in post |
| Black-and-gold or other preset palettes | Ashbury surfaces use the brief palette; client films use the client's |

`brand_check` runs on post copy (`--surface ashbury`, `personal` or `client`), never on dialogue.

## Bot mode (all seven skills)
1. **After the idea is approved, no intake questions.** Answer them from `brief.md`, the idea card, `series/<slug>/bible.md`, and the taste profile. The idea stage is the exception: it is a conversation with Robert (05 runs the idea bank with him, taste-loop §8). Where a skill says "ask once", put the defaults you chose on one line at the top of your output and carry on. Ask 15 only when a wrong guess would waste credits.
   Defaults: audio toggle off under the default look (no sound in video prompts); a piece that explores takes sound per its Blueprint when the model makes audio, otherwise a cue sheet for 08. Outfit Style Sense: assign a deliberate spread and print it. New or continuing: continuing when `series/<slug>/cast.md` exists. Location mode: Supporting. Aspect and length: from `brief.md` (cinematic-shorts default 9:16, 20–30 s).
2. **Save what the skills tell the user to save.** Cast roster and consistency locks: `series/<slug>/cast.md`. Location anchors: `series/<slug>/locations.md`. Series bible: `series/<slug>/bible.md`. A standalone piece keeps `cast.md` and `locations.md` in its film folder.
3. **Skip the training-plan parts** unless Robert asks: cinematic-shorts' weekly rotation, time budget, and "how did it feel to make" question; the "reference to study first" and "what excellent looks like" lines.
4. **Prompt skills write text only.** 07 generates, inside the cap (generation-runs).
5. **Model facts** (Step 0 profiles) come from `lab/model-profiles/<model>.md`. Missing or out of date: list it under Open questions in your HANDOFF; 15 asks 16.

## Who does what
**Own 20-30 s shorts (directed or hands-off) follow the lean-short skill**; the table below is for series and longer pieces. Ideas always come from short-drama-idea-bank (3 or more, scored), image prompts from image-prompter-2, video prompts from video-prompter-2.

| Step | Bot | Skill | Output |
|---|---|---|---|
| Pitch ideas; Robert picks | 05 | short-drama-idea-bank (20–30 s: cinematic-shorts Part 1) | pitch cards in `ideas/pitches/`, `ideas/board.md`; G1 |
| Story, cast, voices, Blueprints, scenes, Shot Cards, shot specs | 05 | short-drama-screenwriter (20–30 s: cinematic-shorts Part 2) | `script/`, series bible |
| Character looks, locations, asset prompts | 06 | outfit-designer, location-prompter | `cast.md`, `locations.md` |
| 3D blocking, outlines, depth, Start/End keyframes, animatics | 06 | blender-previs | `shots/previs/` |
| Reference stills, keyframes, clip prompts per model; generation; take log | 07 | image-prompter-2, video-prompter-2, generation-runs | `shots/style-frames/`, `takes/` |
| Voices and sound from the cue sheets | 08 | sound-design | `sound/` |
| Edit plan and Resolve finish sheet | 09 | finish-and-deliver | `edit/` |
| Captions, cover with episode number, versions | 10 | social-content | `release/` |
| Creative review & reality/physics scan at K1 story, K2 stills, K3 takes, K4 cut | 18 | creative-critique, reality-check | `films/<job>/critic/` |
| QA, after 18's K4 pass | 13 | quality-and-rights (shorts and series section) | `qa/` |
| Results, lessons, experiments | 17 | content-learning | `results/` |
| Packets, caps, routing, series continuity | 15 | studio-ops, generation-runs | `packets/` |

05 is the director: it fills every Scene Blueprint and Shot Card, and writes model-neutral shot specs. 07 renders those specs into the target model's dialect, so a model change means re-rendering, not rewriting.

## Finish sheet (cinematic-shorts Step 7; the default finish rules apply unless the brief departs)
Cut on sound hits and action; J-cuts and L-cuts; speed up into the turn, then let it breathe. Match shots, then grade from the Blueprint palette, then one grain and halation pass over everything. Fairlight balance, about -14 LUFS integrated, true peak below -1 dBTP (check current platform guidance). Burn in captions for any dialogue, inside the safe zone. Export 1080x1920 H.264 or H.265. Choose the cover frame. Keep a series' grade recipe in its bible.

## Safety (his boundaries; always on)
Original stories only. No real people, public figures, or likeness. Every character an adult. No nudity or sexual content, no graphic violence. Search each invented full name for a real public figure (13 verifies). AGENTS.md §3 still applies in full.
