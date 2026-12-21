# Faceless business-history channel: 21 skills for Claude Code

Drop the `.claude/skills/` folder into the root of the Claude Code project, next to `.claude/agents/`. Each bot loads its skills through the `skills:` field in its agent file. Skills are loaded in full when the subagent starts, which is why each `SKILL.md` is kept short and the longer material lives in `references/`, `templates/` and `scripts/`.

## Install

1. Copy `.claude/skills/` into the project root.
2. **Basics** on the machine that runs the bots: Python 3.10+, FFmpeg 6.1+ (with `ffprobe`), `pip install pillow` (power-map stills and contact sheets).
3. **Motion graphics (Remotion):** Node 18+, then once: `cd .claude/skills/edit-and-finish/remotion && npm install`. The first render downloads Remotion's headless browser; to use an installed Chrome instead, set `REMOTION_BROWSER` to its path. Free for individuals and companies of up to 3 people, commercial use included.
4. **Narration (VoiceStudio):** install the VoiceStudio desktop app, then add the VoxCPM2 engine (Model Catalogue, or `pip install "voxcpm>=2.0.3"` in VoiceStudio's Python). **Don't use its default OmniVoice engine for the channel: its weights are non-commercial.** The narration script refuses it. VoiceStudio must be open when Sound records (it serves `http://127.0.0.1:3900`). Fallback: ElevenLabs through the Higgsfield MCP.
5. **Caption timing (Whisper):** in VoiceStudio, set the speech-recognition engine to a Whisper model (faster-whisper large-v3). Or `pip install faster-whisper` and the script uses it directly.
6. **Sound effects:**
   - earshot (signature kit): `uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"`, then `earshot doctor --fetch`.
   - Real SFX (placement): `git clone https://github.com/Clipwing/skills.git clipwing-skills`, copy `clipwing-skills/skills/real-sfx` into the skills folder the Sound bot uses, then `python scripts/setup.py check` from inside it.
   - Openverse: nothing to install and no key. `sound-recipe/scripts/openverse_sfx.py fill --root library/sfx` builds the starter library.
   - Then register the libraries with Real SFX (`sound-recipe` section 4, "Set up once").
7. **Research map (Graphify):** `uv tool install "graphifyy[pdf]"`, then `graphify install`. Local only; don't sign up for Graphify Cloud.
8. **YouTube API key:** set `YT_API_KEY` once as an environment variable (never in a file). Then the Scout runs `topic-scoring/scripts/yt_purge.py topics episodes --apply` every week; YouTube allows API data to be kept 30 days at most.
9. In each bot's `.claude/agents/<bot>.md`, list its skills in the frontmatter, for example:
   ```yaml
   ---
   name: script-critic
   description: Scores each narration script against the rubric ...
   tools: Read, Write, Bash, Grep, Glob
   skills:
     - script-review-rubric
     - retention-playbook
     - show-bible
     - legal-and-fairness
   ---
   ```
   - Every bot that runs a script needs the `Bash` tool. Sound also needs the real-sfx skill.
   - Production, Sound and the Visual Director also need the Higgsfield MCP tools.
   - Don't set `disable-model-invocation: true` on these skills. Skills with that flag can't be preloaded into subagents.
10. The Showrunner runs as the main session: put `pipeline-ops`, `approval-packet` and `legal-and-fairness` in the project's `CLAUDE.md`, or just let it load them. Then start with:
   `python3 .claude/skills/pipeline-ops/scripts/episode.py init 01 porsche-vw --structure heist --type evergreen`

## What's in it

| Skill | Bots | Supporting files |
|---|---|---|
| show-bible | Architect, all creative bots, QA | `templates/show-bible.md` (the locked decisions are already filled in) |
| pipeline-ops | Showrunner | `scripts/episode.py`: status, gates, loop limits, credit cap, kills |
| approval-packet | Showrunner | — |
| retention-playbook | 8 bots | — |
| legal-and-fairness | 7 bots | Your draft, kept as written, plus Shorts rules and a dated check that matters are resolved |
| topic-scoring | Scout | `scripts/score_topic.py`, `scripts/yt_outliers.py`, `scripts/yt_purge.py` (30-day rule), an example candidates file |
| original-research | Researcher, QA | `templates/factsheet.md`; Graphify for mapping the source pile |
| retention-scriptwriting | Writer | `scripts/script_check.py`, the automated script and legal gate |
| script-review-rubric | Script Critic | Uses `script_check.py` |
| shot-design | Visual Director | `scripts/powermap.py`, the prompt templates and the power-map schema |
| generation-production | Production | `scripts/contact_sheet.py` (G3 keyframe sheets) |
| sound-recipe | Sound, Editor, Shorts Editor | `scripts/vs_narrate.py` (VoiceStudio narration), `scripts/build_narration.py` (joins it, writes `timing.json`), `scripts/openverse_sfx.py` (sound library + credits), `scripts/make_cues.py` (sound cues for Real SFX) |
| edit-and-finish | Editor | `remotion/` (motion-graphics templates), `scripts/render_motion.py` (animated maps and cards + sound cues), `scripts/assemble.py` (rough cut), `scripts/whisper_words.py` + `scripts/make_srt.py` (captions) |
| cut-review-rubric | Edit Critic | `scripts/cut_check.py` (spec, loudness, pacing, dead air, contact sheets) |
| shorts-and-reels | Shorts Editor | `scripts/render_short.py` (9:16 Short with vertical maps/cards and Whisper captions) |
| packaging | Packaging Lead, Writer, QA | — |
| originality-and-compliance | QA | `scripts/similarity_check.py` (last-5 check) |
| post-mortem | Analyst and others | `scripts/retention_dips.py` (maps retention dips to script lines and shots) |
| competitor-watch | Trend & Competitor Analyst, Scout | Reuses `topic-scoring/scripts/yt_outliers.py` |
| outlier-teardown | Trend & Competitor Analyst, Writer, Packaging Lead | Higgsfield video analysis |
| image-prompter-2 | Visual Director | Owner's skill. Photoreal image prompts: only for the rare PHOTOREAL shots (max 3, never people), never for graphic-novel keyframes |
| cinematic-video-director | Visual Director, Production | Owner's video-prompter-2 skill. Image-to-video motion prompts for ANIMATED and WOW shots and the style test; always no sound |
| ffmpeg-skill | Editor, Shorts/Reels Editor | Owner's skill, with its scripts and references. Needs FFmpeg 6.1+ and Python 3.10+ |
| humanizer | Writer, Script Critic, Packaging Lead, Shorts Editor | Installed from github.com/blader/humanizer (v4.0.0, MIT). Its "add a specific detail" step is switched off by the channel's skills: no new facts outside the fact sheet |
| virality-testing | Trend & Competitor Analyst, Packaging Lead, Analyst | Higgsfield Virality Predictor; YouTube A/B Testing |

How the files connect: the script format, which uses block IDs, tags and fact IDs, is read by the script checker, the narration builder, the captions maker, the rough-cut assembler and the similarity check. `timing.json` from Sound sets the timing of picture, captions and chapters. `render_motion.py` renders each map and card at its real length and writes `events.json`, the frame-exact moments that become sound cues, so the sound effects follow the animation. `words.json` (Whisper timing, script spelling) drives the captions of both the episode and the Shorts. The edit decision list (`rough-vN_edl.csv`) lets the Shorts renderer find map shots and lets the Analyst link a retention dip to the exact shot.

## Testing report

**Actual execution, on synthetic data in a Linux sandbox with FFmpeg 6.1.1 and Pillow 12:**

| Script | Test | Result |
|---|---|---|
| episode.py | Init 3 episodes, stage changes, gates, 4 script rounds, shot tries, credit check under and over the cap, kill, bad stage name | Pass. Exit code 3 at the 4th round, exit 2 over the cap, kill logged |
| script_check.py | A compliant 1,790-word script, and a copy seeded with 4 errors | Pass. The clean script passed. The seeded copy failed with the banned phrase, the quote from a non-quote row, the allegation without its outcome and the missing wow tag all caught. Misplaced turns were caught too |
| score_topic.py | 3 candidates: rotation clash, no outlier data, filter fail | Pass |
| yt_outliers.py | Canned API responses | Pass. Shorts and uploads under 7 days old are left out of the median. **Not tested against the live API** (no network here) |
| powermap.py | 6 nodes and 2 states, in 16:9 and 9:16 | Pass after two fixes: lines now avoid labels, and the legend wraps on vertical maps. Warns about crowded nodes and lines without a fact ID |
| contact_sheet.py | Mixed PNGs | Pass. It replaced an ffmpeg labelling command that didn't work on this build |
| build_narration.py | WAV and MP3 blocks with beat gaps | Pass. Timing is within 0.05 s |
| Mix recipe (sound-recipe) | Ducking, two-pass loudnorm, then measuring | Pass: −14.2 LUFS, −6.9 dBTP |
| assemble.py | Clip, still, map, text card, missing media | Pass after a fix: text cards now read from a file, because `%` and `:` broke the inline text |
| make_srt.py | 3 blocks | Pass |
| cut_check.py | A 62 s cut with frozen stretches, 3 s of silence and low loudness | Pass. Every problem was flagged and the timestamped contact sheet looks right |
| similarity_check.py | Repeated structure, title pattern, thumbnail style, script and keyframe | Pass after a fix to how the share of repeated phrases is calculated |
| retention_dips.py | Synthetic retention curve | Pass. A spike that ends can also show up as a dip, which the Analyst judges |

**Added in this update (executed in the same sandbox, plus Node 22, Remotion 4.0.544, Chrome 153):**

| Script | Test | Result |
|---|---|---|
| Remotion templates + render_motion.py | Test episode with 2 map states, a number card and a quote card, rendered at the shot lengths from `timing.json`; frames inspected | Pass after a fix: labels on two lines between the same pair of nodes overlapped, so parallel lines are now spaced and their labels sit on each side. Re-runs skip unchanged shots; a line without a fact ID is warned about |
| assemble.py (refactored) | Uses the Remotion renders for map and text shots, falls back to still/plain cards | Pass; the old test episode still builds the same way |
| vs_narrate.py | Against a stand-in server that mimics VoiceStudio's API | Pass: refuses OmniVoice and `tts-1` (exit 3), reports a missing voice and VoiceStudio not running (exit 2), applies respellings ("Piëch" → "Peeh-ch"), flags pace. **Not run against the real VoiceStudio app** |
| whisper_words.py + make_srt.py --words | Transcript where Whisper misheard "Piëch" as "peach" and "VW" as "v w" | Pass: 89% matched, captions keep the script's spelling with Whisper's timing. **Whisper itself not run here** (no model download in the sandbox) |
| openverse_sfx.py | Live Openverse searches; licence filter; catalog and credits from a stand-in library | Search pass (live). Downloads from Freesound's file server were blocked by this sandbox's network rules, so the download step was only run in dry-run; credits correctly separate CC BY, CC0 and channel-made files and flag unrecorded ones |
| make_cues.py → Real SFX | Cues from the test animations, placed by the real Real SFX scripts on the test cut with a stand-in library | Pass after two fixes: impact sounds now sit on the frame an element lands (Real SFX confirmed "the list belongs to this render", median offset 30 ms), and coin sounds are filed so Real SFX recognises them. Real SFX produced the SFX track, report and self-critique |
| render_short.py | 6 s range with stacked footage, vertical map, vertical cards, hook and captions | Pass after a fix: captions moved into their own band so they don't cover vertical-map labels; vertical maps get larger type |
| yt_purge.py + yt_outliers/score_topic markers | Fresh and 2-month-old API rows; marked backlog; an unmarked topic card | Pass: expired rows and sections removed, fresh kept, unmarked numbers flagged |

**Not tested:** the bots running these skills inside Claude Code or MausBot; real Higgsfield generation; real VoiceStudio and Whisper models; real Openverse downloads; earshot kit rendering; Graphify on real PDFs; a real YouTube Studio export; Windows paths. The first real episode is the true end-to-end test.

## Quality score (simulated and partly executed, not production-verified)

| Category | Score | Notes |
|---|---|---|
| Task effectiveness | 23/25 | Every bot has a method, a file contract and a finish line; motion graphics, narration, captions and sound placement are now automated end to end |
| Accuracy and reliability | 17/20 | The main gates are measured by scripts. Model names, licences and API terms drift, so the skills tell the bots to re-check them |
| Instruction quality | 13/15 | Short `SKILL.md` files; sound-recipe is now the longest (it covers three tools) |
| Edge-case resilience | 12/15 | Licence guards, stale API data, missing renders, unreachable VoiceStudio all handled; several external tools are untested on your machine |
| Platform compatibility | 8/10 | Claude Code skill format; Windows and MausBot not run yet |
| Efficiency and maintainability | 9/10 | Renders and sound cues are cached and regenerated from data |
| Output consistency | 4/5 | Fixed file formats everywhere; one signature sound kit and one motion template |
| **Total** | **86/100** | |

## Maintenance

- To change a channel decision, change `bible/show-bible.md` (through a G0-style packet), not the skills.
- If you change the retention targets, update `retention-playbook` and the thresholds in `script_check.py` (reengage targets, 1,700–2,200 words) and `cut_check.py` (5 s / 8 s limits).
- If you change the legal rules, update `legal-and-fairness`, and update `script_check.py` if the rule can be checked mechanically.
- If you change the script format, update `retention-scriptwriting`, then re-run the tests for `script_check.py`, `build_narration.py`, `make_srt.py` and `similarity_check.py`, which all read it.
- The power-map look comes from the palette and font in `06-powermap.json`. Animated maps and cards: `edit-and-finish/remotion/src/` (`PowerMap.tsx`, `Cards.tsx`, `ShortFrame.tsx`); still maps: `powermap.py`. Change the animation timing in `render_motion.py` (`map_schedule`), which also sets the sound cues.
- Which sound plays for which moment: `EDGE_SOUND` in `render_motion.py` and the beat rules in `sound-recipe/scripts/make_cues.py`. The channel's signature sounds: `bible/sound-kit.json` (a bible change).
- Narration engine or voice: the bible, plus the licence guard list in `vs_narrate.py` if you add engines.
