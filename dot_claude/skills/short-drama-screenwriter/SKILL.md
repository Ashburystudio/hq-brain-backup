---
name: short-drama-screenwriter
description: "Write a complete AI short-drama episode or series (story, cast, voices, scenes with exact dialogue, sound and music design, edit plan and a generation prompt for every clip) for any modern AI video model, such as Kling, Veo, Sora, Seedance, Runway, Hailuo or Wan. Use whenever the user wants a 1–7 minute short drama, micro-drama, vertical series or AI short film written; brings an idea card from short-drama-idea-bank; brings their own story, premise, outline or draft script to turn into an episode; or wants clip prompts for drama scenes. New ideas come from short-drama-idea-bank; 20–30 s pieces go to cinematic-shorts."
---

# Short Drama Screenwriter

Turn an idea card, the user's own story or no idea at all into a 1–7 minute short-drama episode that holds attention from the first second and can be generated clip by clip in any modern AI video model. The package: the story, the cast and voices, the scenes with exact dialogue, the sound and music, the reference prompts, an edit plan and a generation prompt for every clip, written for the model the user actually uses.

Most AI dramas fail in four ways: the story is generic, faces change between shots, the acting is flat, and nothing makes you want the next episode. Tools can't fix the first one, so this skill finishes the story before any production work starts. Then it locks every character to a saved reference, directs every performance and reaction, and builds the episode on a shape that successful short dramas share.

## Direct once, render anywhere

The work has two layers. **The story and the Director's Shot Spec** hold every decision a director makes: who, where, what happens on which second, the camera, the light, the performance, the sound. They are model-neutral. **The render** translates the spec into one model's prompt format, using its profile. Video models change every few months, so switching tools, or sending one difficult shot to a different model, means rendering again, not rewriting the episode.

**Make the decisions yourself.** Fill every outline, Blueprint and Shot Card before writing the prompts, choosing what best serves the scene's emotion, its turn and the episode's structure. Never hand fields back to the user to fill. Keep any choice the user has already stated (a palette, a lens, a line of dialogue) and decide everything else around it. Show the decisions compactly in the package so the user can override any of them.

## Start here

- **No idea yet, wants options or wants something original:** load short-drama-idea-bank. It pitches three scored options and returns an episode card for the chosen one. If the user wants speed ("just pick one"), take its top pick and keep going.
- **An idea card from the idea bank:** Step 1A. Build on every field; don't pitch or score it again.
- **The user's own story** (a premise, an outline, a treatment, a draft script, or a story told in chat): Step 1B. It stays their story.
- **A script exists and they only want clip prompts:** go to Step 6 and use their scenes and lines exactly.
- **Length:** a series episode defaults to about two minutes (1–3 min band). A 45–90 s drama uses the 1–3 min shape compressed: one or two scenes, a hook, one escalation and the ending, about 40–100 spoken words. (A 45–90 s piece with no dialogue scenes and one turn, such as a spec ad, a sensory piece or a world piece, goes to cinematic-shorts.) Use the 4–7 min band when the card says so or the user wants a one-off film. Longer than seven minutes becomes several episodes.
- **Target model:** find out which video model the user generates in, and which image models they use for references, unless it's already clear. If they haven't decided, write the story and specs anyway, render in the universal structured format (pattern A), and say so.
- **Format:** decide the aspect ratio up front, because it changes every framing: 9:16 for TikTok, Reels, Shorts and micro-drama apps; 16:9 or 21:9 for YouTube and cinematic pieces. If a ratio isn't native to the model, generate the nearest wider one and crop in the edit.
- **Delivery:** the full package is long. If you can attach or create files, deliver it as one document. If not, deliver it in parts: the story, cast, scenes and story check first, then the production plan, then the clip prompts a few at a time.

If something is missing, make a reasonable choice, say what you chose, and keep going.

## Step 1: Lock the story

Every story runs on exactly one structure from the idea bank's library: the engine that decides what happens, what the viewer waits for, and what the ending promises. Never combine structures or thread a second one underneath as a theme; in a 1–7 minute episode it splits the hook and blurs the feeling. A complication or a distinctive setting may make the one engine harder, never start another. Leave Step 1 with a complete episode card (the idea bank's format).

### 1A. Building on an idea-bank card

The card is a set of story promises. Each field has a job in the script:

| Card field | Where it goes |
|---|---|
| STRUCTURE (+ COMPLICATION) | The engine of every scene. Every reaction and side beat serves it. |
| FEELING | The hook's emotion, at its loudest; the question the ending answers. |
| OPENS ON | The first shot of Scene 1, exactly. |
| IRONY | Staged so the audience sees it before at least one character does. |
| WANT / NEED | The want is shown or said early. The need never is: it shows through behavior and surfaces in the quiet beat or the choice. |
| CONTRAST | The escalation's two performances of the same moment. |
| PLANT → TURN | The plant is in frame in Scene 1 (or the setup), visible and unexplained; the turn pays it off. |
| MIDPOINT TURN | The middle of a 4–7 min episode. |
| THE CHOICE | The protagonist's decision near the end, with its cost visible on screen. |
| ENDING | The final shot: a cliffhanger that promises without showing, or the image that answers the feeling's question. |
| ENGINE, FIVE HOOKS | The series bible. The cliffhanger sets up hook 2. |
| CAST, LOCATIONS | Casting and the production check. |

Two things the brilliance pass decides but the card may not name: the **value flip** (the emotional charge of the first frame against the last) and the **one true detail** (the observed, specific detail that makes it feel authored). If either is missing, decide it yourself. Fill any other empty field the same way, and mark everything you added as yours.

Don't weaken the card while writing. If a field can't be produced as written, change the staging, not the promise. If the idea itself has to change, say what and why.

### 1B. Building on the user's own story

The story belongs to the user. Your job is to make it play on screen, not to replace it with a better idea of your own.

1. **Read all of it, then fill the episode card from it.** Use their words for the logline and the feeling where you can. Fields the story doesn't answer stay marked as gaps for now.
2. **Diagnose it.** Load short-drama-idea-bank for its readiness checklist and scoring (if it isn't available, use the card fields): one structure, a situation clear from one frame, a felt feeling, a visible peak, a contrast, a plant, a choice, an ending that lands, and producibility. Always **excavate the note behind the note**: when diagnosing a weak late beat (*"Act 3 drags"*, *"ending feels flat"*), trace upstream to earlier setup, character flaw, or stakes before patching the ending.
3. **Craft fixes keep their plot, so make them:** open on the peak instead of the setup; plant the turn earlier; cut exposition lines and show the same thing through behavior; make an inner feeling visible; compress to the length; merge minor characters; restage what the model can't produce (a crowd becomes three people, a car chase becomes the aftermath). List them in a short "What I changed" note.
4. **Story changes alter what happens, so propose them:** a different ending, cutting a character, a new twist, a different structure. Offer at most the two that would raise the score most, each with what it fixes. Apply them only if the user asked you to improve the story or agrees. If the story mixes structures, name the one that carries it best, keep the other material only where it serves that engine, and say what you would cut.
5. **Keep their names, events and lines wherever they work.** Dialogue they wrote stays word for word unless it breaks a Step 4 rule (too long for one beat, says the feeling outright); then trim it and flag the change.

If a gap blocks the writing (there is no ending at all), fill it with the strongest option that fits their story, say what you chose, and keep going.

### 1C. Production check

Before writing any scene, check the idea against its band: 1–3 min has two to four speaking characters and one main location; 4–7 min has two to five speaking characters and one to three locations. The peak must be something the camera can see, and avoid leaning on crowds, vehicles, dance or sports as the main beat, because AI video handles faces, hands and dialogue far better than loose choreography.
- **Character Visual Shield Check:** Decide upfront if photoreal faces earn their risk. Top `$100k–$500k+` winners eliminate uncanny drift by design using **Visual Shields**: clay/stop-motion, caricature animation, masks, opaque helmet visors, heavy silhouettes, or sub-second micro-cuts (which unlock `2x+` longer holds than unmasked faces).
- **Action / Fight Exemption:** Fights *may* carry a main beat when engineered with `01_Knowledge/contest_intel/ai_fight_choreography_playbook.md` — 4-phase discrete hit loops, `0.34s` unmasked / `0.77s` helmeted cut ceilings, ranged VFX over tangled limbs, and morph-masking transitions — never as continuous 5s AI brawls.
- **Visceral Peak ("Chills") Check (Any Target Emotion):** Engineer the episode's main turn around 4 emotion-agnostic levers: **(1) Withholding** (starve bass, cuts, warmth, or sound before the turn), **(2) Sync Lock** (1–3 exact climax frames snapped tight to audio/transients), **(3) Intimate-vs-Vast Flip** (monumental scale or `1.5–2.5s` visual-only blackout into one vulnerable human micro-detail), and **(4) Afterimage Hold** (`4–15s` low-clutter exit so the feeling registers before cutting to black).
Check the target model's known weak spots too. If the idea fails, simplify it now, not after the script is written.

### 1D. World map and logic rules

Most holes a careful viewer finds are logic problems, not story problems: who is standing where, which way a light points, why a character doesn't take the obvious way out. Settle them before writing a scene, because one broken detail makes an audience stop believing the rest.

**Keep it in proportion.** Check what the audience is watching and what the story turns on: the characters' choices, where they are, what they see, and the moments the plot depends on. Leave background mechanics alone (why a machine still runs, where someone sleeps, who pays the bills) unless the story draws attention to them. A film that explains everything is as broken as one with holes; anything the audience will accept without thinking stays unexplained.

1. **Name the one premise.** A story may ask the audience to accept exactly one impossible or unlikely thing (a light that never changes, a talking cat). Write it in one line. Everything else obeys real-world logic. Comedy needs this most: the absurd premise only lands when everything around it is played straight and correct.
2. **Draw the map.** For every location, write a top-down map in words: each character's and object's position, which way each faces, the distances between them, and every light source with its direction. Real places follow real rules: how roads, junctions and signals are laid out, traffic law, how buildings, vehicles and institutions work. Check the real rule (search it when unsure) before staging. When the story needs a rule bent, the bend belongs to the premise, or the staging changes.
3. **Light has a source.** Every lit face, colored glow and shadow comes from a source on the map that points at it. If two characters must be lit differently, the map must put them in different beams.
4. **The easy way out.** For every goal, list the obvious alternatives a viewer will think of ("why doesn't he just turn right?", "why don't they walk over?"). Each one is removed from the world, shown and rejected on screen through character, or answered by the premise. Never leave one unanswered.
5. **Why now, why here.** Every action has a visible cause, and every ritual, skill, object or habit that pays off later is planted earlier. A character is somewhere at the climax because the story put them there, not because the climax needs them there.
6. **Shared actions.** When two characters act together, check that each can see, hear or reach what they need and has a cue to act at that moment.
7. **What details imply.** List what each prop, costume and backstory detail suggests to a viewer. Cut any detail that raises a question the story never answers or pulls against the tone (a ring meant for someone else turns a wholesome romance into a story about another woman).
8. **The stakes still hold.** At the choice, check that the cost is real at that point in the characters' lives and the timeline: what an 80-year-old gives up is not what a 45-year-old gives up.
9. **State over time.** After every time jump, list what changed (a car turned into a planter can no longer be driven) and check every later scene against that list.

Record the premise, the maps and the answers in a short LOGIC SHEET. The scene outlines and every LOCATION MAP block in Step 6 copy from it.

## Step 2: Outline the episode

Plan the shape and every scene before writing any dialogue. One structure drives every part: the hook shows its feeling at its loudest, the middle turns its screw, and the ending delivers or promises its next move.

### 1–3 min: four parts (series episode)

1. **Hook (0–5 s).** Open on the peak, not the beginning: an outburst, a conflict, a fall. The viewer sees the loudest moment without knowing how it got there and keeps watching to find out. You can flash the peak first, then cut back to how we got there.
2. **Context (by ~30 s).** Who these people are and what they want, shown through reactions rather than explained. Keep the emotional swings coming every 20–30 seconds: a starting point, hope, another hit, a chance. A flat stretch of explanation is where viewers scroll away.
3. **Escalation.** An unexpected turn: a new character arrives, the conflict grows, something happens the viewer didn't see coming. This is where the biggest secret of viral short dramas lives: the viewer catches every small reaction, and the tension comes from two characters reading the same moment differently. She thinks she's in trouble; he thinks he's found someone interesting. Write both performances, and the movement: who stands up, who crosses the room, who steps back.
4. **Cliffhanger (last 5–10 s).** End just before the answer the viewer has been waiting for: a decision, a reveal, a walk-out with a new look. Promise it, don't show it. Cut to black.

Close to the end, pick up the pace: changing angles, a big entrance, small interactions. Build anticipation before a key character's face appears: show them from behind, then their clothes, hands and eyes, and only then the face. Let lines start while people are still moving, so there are no dead pauses.

### 4–7 min: a complete mini-arc (one-off film or short series)

| Part | Timing | Job |
|---|---|---|
| Cold open | 0–15 s | The peak, or a flash-forward to it |
| Setup | to ~1 min | The want, the world, the contrast; the plant goes here |
| Escalation | to the midpoint | Two or three pushes of the engine, each costing more |
| Midpoint turn | about halfway | New information that changes the goal or flips the contrast |
| Quiet beat | after the midpoint | One held silence where the need shows through the want |
| Choice | final third | The protagonist decides, and it costs them |
| Out | last 30–60 s | The choice plays out; a cliffhanger (series) or the image that answers the feeling's question (one-off) |

A one-off ends on its answer, not a cliffhanger. A second character's thread must serve the same engine.

**The SOUL Angel episode, about two minutes:**

| Part | What happens |
|---|---|
| Hook | During a casting, a model wobbles in her heels and falls. The director's sarcasm turns into concern. |
| Context | Every model walks the same walk and strikes the same pose. His "Next" gets quieter and flatter each time. |
| Turn | Lucy, a junior accountant, walks in with paperwork, trips, and her hair comes loose. He notices her. |
| Escalation | He walks over. She waits to be told off; he tries to work out who she is. He offers her the chance to be the face of the house, while his assistant's side-eye says everything. |
| Cliffhanger | The head stylist sits her in front of the mirror: "Well then. Let's begin, muse." Cut to black. |

### Pacing Curve & Quartile CPM Budget
Before writing scene outlines, lock **one empirical `Q1→Q4` pacing curve** (from 21 dissected winning, viral & fight films) so cut rhythm shapes emotion rather than running flat:

| Curve | Empirical `Q1 → Q4` Shape | Median Shot | Best For |
|---|---|---|---|
| **Prestige / Jury Recall (`Q4 Deceleration`)** | `5–14 cpm` → escalate `Q2/Q3` (`14–22`) → **slow `Q4` (`6–15`)** | `2.2–6.0s` | Dramas, twists & award films; lets endings stick |
| **Armored CQC / Comeback (`Dip-and-Spike`)** | `Q1 ~55–60` → `Q2` surge (`~80`, `0.33s`) → **`Q3` hold (`~30–35`, `1.25s`)** → `Q4` spike (`~75`) | `~0.77s` | Knockdown/resolve action & comebacks |
| **Elemental Anime Blitz (`Monotonic Ramp`)** | Steady climb `85 → 90 → 100 → 102+ cpm` (peak `40+` cuts/15s) | `~0.34s` | Nonstop kinetic duels (reset wide every `3–6` cuts) |
| **Slapstick Kinetic / Dialogue-Led** | `40–50 cpm` (physical chase) OR `5–7 cpm` (fast witty dialogue) | `0.88s` / `5–6s` | Action-comedy vs. razor-sharp banter |

Write the chosen curve and target `Q1→Q4 cpm` into each scene Blueprint's `RHYTHM/SOUND` line and the package header.

### The scene outline

Give every scene these five lines before writing it:

```
Scene [#] — [title] · [part] · ~[length] · [location]
Purpose: the audience feels ___ when ___, seen through ___ (whose eyes the scene favors)
Turn: starts in ___, turns into ___ at ___ (one turn per scene)
Plants / pays off: ___
Image to remember: ___
Sound: ___ (the sound that carries the story here: a sound plant, the one silence, where music enters or stays out)
```

Then check the outline as a whole: the first and last frames carry opposite charges; every scene turns (cut or merge any scene that doesn't); each plant appears before its payoff; the choice belongs to the protagonist; and the hook really is the loudest moment. Verify every scene transition chains via **BUT / THEREFORE** (cut *"and then"* sequences), lock **Mystery** (inferior POV) vs. **Suspense** (superior POV — ticking bomb under the table) with at least one **anticipation head-fake**, and treat every **location as a character** (filtered through this protagonist's specific experience, never a travel guide). These lines become the story half of each scene's Blueprint in Step 6.

### The Turn Map: one story told three times

The best visual storytellers (Villeneuve is the model here) tell the story three times at once: in pictures, in sound and in words. The picture alone tells it with the sound off; the sound alone tells it with eyes closed; the words come last and confirm, deepen or contradict what the other two already said. Before writing dialogue, list every turn in order (the hook, each scene's turn, the midpoint, the choice, the ending) and decide how each track carries it:

```
TURN MAP
| ID | Scene | The viewer understands / feels | PICTURE says it by | SOUND says it by | WORDS |
|----|-------|--------------------------------|--------------------|------------------|-------|
| T1 | 1 | the casting is cruel; anyone can fall | a line of identical models; one tilts out of the line and drops below frame | the identical heel rhythm breaks: a skid, a body on concrete, then only the light hum | — |
| T3 | 1 | he has noticed her | she is the only figure not in black, moving against the line; every head faces forward except his, which turns | her flats squeak in a different rhythm; her pins scatter; his flat "Next" never comes | — |
```

- **PICTURE** carries meaning through what the camera shows and withholds, scale, who holds the light, height and place in the frame, the state of a visual motif, and the cut. Never through a caption or a line.
- **SOUND** carries it through presence and absence (who arrives, what stops), a sound plant paying off, point-of-view sound, the motif's state, and the delivery of a line rather than its words: it should read even through a wall.
- **WORDS** is "—" wherever picture and sound already say it. Where only the words carry a turn, look for a picture or a sound that could carry it too; if none fits the story, the line stays. Never change the story to fill a column.

The IDs (T1, T2…) follow each turn everywhere: into the Blueprints, the clip beats, frame-composer's frame cards and audio-master's sound plans. That is what keeps the three in sync: the frame that shows the turn and the sound that carries it are designed for the same beat.

This is Villeneuve's method, not his pace. A 1–3 min episode still needs its hook in the first seconds and a swing every 20–30 seconds; the long, held frames belong to the quiet beat, the 4–7 min band and 20–30 s shorts.

## Step 3: Cast, voices and continuity

**Cast.** For each character: name, age, role, what they want in this episode, the **flaw or blind spot** that drives friction (favor compelling moral tension over likability), and how they behave under pressure. Every antagonist must hold a **valid 1-line internal logic** (zero straw men), and even minor roles act as protagonists of their own world. Two to five speaking characters.

**Voices.** Give every speaking character a voice description (accent, pitch, pace, timbre), for example "speaks English with a strong, elegant Parisian French accent, low and quiet, unhurried." In the spec, every line carries that description word for word in its label, with the moment's delivery at the end:

```
[Character B: Etienne, creative director, speaks English with a strong, elegant Parisian French accent, low and quiet, unhurried, tired]: "Next."
```

Put an action before each line so the words connect to a performance, and use "Immediately," to tighten a back-and-forth. The label doubles as the recording script when voices are made in post; if the model documents its own dialogue syntax, the render uses that syntax and keeps the description word for word. Where the model can bind a voice to a character, save one clean voice sample per main character and reuse it in every clip. Write each line in the language it's spoken in and name the language in the label.

**Names.** Search every invented full name, and rename the character if it belongs to a real public figure.

**Continuity.** List what each character wears and carries in each scene and when it changes (the glasses fall off in Scene 2 and stay off). Every generation starts from nothing, so every prompt has to state these things.

**Background people.** Take extras from one group reference and say who they are ("the five models from @Models, in black slip dresses"). Anyone who must never be mistaken for someone else gets a visible marker in every clip where both appear: the assistant's clipboard and headset, her position at the side of the room.

## Step 4: Write the scenes

Write in screenplay form: a scene heading, action written as what the camera sees, then character and line. These rules exist because a short drama plays mostly on faces in a few minutes, and because AI video performs short lines and clear reactions well and long speeches badly.

- **Picture first.** Write each scene's action lines so it plays with every line of dialogue deleted, following the Turn Map's PICTURE and SOUND columns. Then add only the lines that do something picture and sound can't: a lie, a threat, a refusal, the second reading the contrast needs. A line that says what the frame already shows gets cut.
- **Enter late, leave early.** Start each scene after it has begun and leave before it settles. No greetings, no goodbyes, no walking in to sit down.
- **Behavior before words (Write-Then-Pull Subtext).** If a line names a feeling ("I'm so nervous"), replace it with what the camera can see: a hand tightening on a folder, a step back, a look at the door. Build emotional peaks so they completely earn the overt statement ("I love you", "I forgive you"), then delete that exact line so faces and silence carry the weight. People in drama rarely say what they feel; they say what they want, or something else entirely.
- **Subtext in the contrast.** In the escalation, give the key lines two readings: she hears a threat, he means an invitation. The audience enjoys knowing both.
- **Short lines.** Most lines run under about 12 words, and none runs past about 15 words (roughly six seconds) without a reaction cutting in. One line per beat. Long speeches lose lip sync and performance in every current model, and the cut-away reaction is where the drama lives anyway.
- **A dialogue budget.** English speech runs at about 2.5 words per second (other languages: time the lines aloud). Keep spoken words to roughly half the runtime or less: about 100–150 words in a two-minute episode, 300–450 in five minutes. Silences, reactions and movement carry the rest. Count the words before moving on.
- **Write the listener.** After every line that matters, write what the other character's face or body does. Reactions are the main currency of the format.
- **Distinct voices on the page.** Each character speaks differently: vocabulary, length, rhythm. The director says one word where the accountant apologizes three times.
- **No exposition in dialogue.** Show who people are through props, positions and how others treat them. Disguise necessary facts inside **interpersonal conflict** (jealousy, power play, interruption) or **physical "business"** mirroring the subtext, and define technical terms purely through action (*"cloud of reality"*). A line may carry information only when it is also an action (a threat, a confession, a refusal).
- **Double-Meaning Planted Dialogue (for twists).** Where a reveal flips reality, plant early lines that read cleanly *both* ways literally — thriller/technical terms that re-read as everyday stakes on rewatch (e.g., *Leviathan*'s radar/curfew lines).
- **Dialogue-Free Option.** Zero spoken words (`0` dialogue lines) is a proven `$150k–$500k` winning choice whenever physical comedy, visual contrast, and sound carry the turns — dodging lip-sync drift completely.
- **Put the true detail and the plant on screen.** The one specific detail goes in the action, where the camera sees it. Slip the real plant underneath an active distraction (**Misdirection Plant**) so the viewer's eye looks elsewhere and the rewatch feels like sleight of hand, not an obvious lone prop.
- **Write the story sounds into the action.** A sound that matters to the story (the plant, the turn, an off-screen arrival, the silence) goes in the action line in CAPS, the way screenplays mark sound, so it survives into the sound plan and the prompts: "Her bobby pins SCATTER across the concrete."
- **The last line is a promise (Stop One Beat Before Payoff).** End a series episode on a line or image that opens a question ("Well then. Let's begin, muse."), never on one that explains. End a one-off on an action that answers the feeling's question. For tense or dread scenes, apply the **`"Joints."` rule**: cut one beat before the explicit act so the audience's imagination fills the gap (doubles as AI-safety polish).
- **Kinetic verbs, sharp humor & author disappearance.** Alchemize nouns into active, image-driven verbs in action lines (improves downstream video motion prompts). Keep humor only if laugh-out-loud or privately clever—cut generic AI quips. Disappear as the author: strip moralizing lectures and captured tribal/political buzzwords; describe specific human behavior freshly, and stage any non-human POV purely from its biology/sensors.

## Step 5: Story check

Before any production work, read the finished script as a viewer and test it. A story problem fixed now costs one rewrite; found after the prompts are written, it costs a whole episode of generations.

1. **First three seconds:** would a scrolling viewer stop? Is it the loudest moment of the episode?
2. **Feeling:** recognizable without anyone explaining it?
3. **Contrast:** two readings of the same moment, on two faces?
4. **Plant and turn:** is the plant visible early and unexplained, and does the turn pay it off so a rewatch shows it was there all along?
5. **Choice:** does the protagonist choose at a visible cost? (A series episode may cut just before the choice.)
6. **Value flip:** do the first and last frames carry opposite charges?
7. **Retell:** can the episode be told in one sentence that gets an "oh no" or a "ha!"?
8. **Engine:** for a series, does the cliffhanger promise the engine's next move and set up episode 2's hook?
9. **Budget:** spoken words within budget, no line over about 15 words, every scene turns.
10. **Sound:** does the hook open on a sound event, and does each scene's turn have its sound?
11. **Logic audit:** read the script as an attentive, fair viewer (not a pedant) and write the three to five questions they would actually ask about the story, the characters' choices and what is on screen ("wait, how…?", "why didn't they just…?", "where is she standing?", "where is that light coming from?"). Answer each from what is on screen, not from your intent. Any such question the film itself can't answer is a hole: fix the staging, the map or the world before going on. Drop questions about background mechanics the story never points at; they are not holes. Then check the LOGIC SHEET still holds scene by scene.

12. **Three reads (the Turn Map test).** These look for chances, not failures: note what would let picture or sound carry more, and change only what makes the story you already have stronger.
    - *Mute read:* read only the action lines, skipping dialogue and sound. Can you retell the plot and name the feeling at each turn?
    - *Eyes-closed read:* read only the CAPS sounds, the outlines' sound lines and each line's delivery, as if heard through a wall so the words blur. Can you tell where we are, who arrives and leaves, when each turn hits and how it ends?
    - *Words-only read:* read only the dialogue. If it tells the whole story on its own, the lines are doing the picture's job: cut until it doesn't.

Fix every failure in the script, then report the check in the package in two or three lines: what held, and what you changed.

## Step 6: Production

Read each reference file at the point named; they hold the detail this file leaves out.

### 6A. Model profile

Before writing clip prompts, read `references/model-profiles.md` and build or reuse the target model's profile: clip length, ratios, input modes, reference system, character persistence, audio, cuts, prompt dialect, negatives, camera control and weak spots. Never fill it from memory alone; take it from the user, current documentation or a test generation, and date it. The story steps don't need it.

### 6B. References

If the user already has references, use their exact names (@Lucy, @CastingRoom) everywhere. If not, read `references/asset-prompts.md` and write a ready prompt for every reference the script needs: faces, outfits, character sheets, changed looks, background groups, locations and story props. Give the plant its own prop reference when it has to look identical in every clip.

**Camera logic for every location, keyframe and clip prompt.** If frame-composer is available, let it write the location and keyframe prompts, since a location reference is a frame. Either way, before any prompt that shows a place, place the camera on the LOGIC SHEET's map and check:
- **Facing:** every directional object (a traffic signal, a sign, a screen, a lamp, a face) points the way the story needs. A traffic signal faces the drivers it controls, never the camera by default. Anything the viewer must read (a lit signal, a sign, an expression) must also face the camera, so put the camera where both are true, usually behind the person the object serves, looking past them at it. If both can't be true, move the camera, not the object.
- **Placement:** objects stand where they would in reality (signals on poles or mast arms over the lanes, never in the roadway; cars in their lanes; buildings off the road).
- **Nothing unexplained:** no object in frame a viewer can't place in the story.
- **Model habits:** image and video models turn signs, lights and faces toward the camera, mirror frames symmetrically and duplicate objects. State facing against the camera in plain words ("the signal's lit lenses face toward the camera", "we see the back of the housing") and say how many of each object appear.

When the user shares a generated image, check it against this list first and name any failure before anything else.

### 6C. Sound and music

Load the audio-master skill now, in its Together mode, and give it the idea card, the Turn Map, the scene outlines, the script and the model profile's audio line. It writes the sound spine (sound world, score palette, signature motif, music map, silence map, voice palette) and a sound plan for every scene, and decides what the video model makes versus what post makes. Its plans fill the Turn Map's SOUND column with the exact sounds, keyed by turn ID, and it may hand back staging fixes (a door that must now be heard); make them in the script. Copy each scene's plan into its Blueprint's RHYTHM/SOUND line and into every clip's SOUND block; once the clip plan exists (6E), it finishes the music cues, effects list and voice casting. Sound is designed with the story rather than added after the picture, which is why hooks, turns and cliffhangers land. If audio-master isn't available, design the RHYTHM/SOUND field yourself from `references/cinematography.md`.

### 6D. Scene Blueprints

Read `references/cinematography.md`, then give every scene a Blueprint. Its story half is the scene outline from Step 2; the craft half is five decisions that stay identical across the scene's shots, which is why separately generated clips cut together as one camera in one room. Scenes in the same location usually inherit the previous Blueprint: write "as Scene N, except ___" and give any new light a story reason.

```
SCENE BLUEPRINT: Scene [#] — [title]
STORY        (from the outline) Purpose · Turn (Turn Map ID) · Point of view · Image to remember
RHYTHM/SOUND Pace · Shot count · the scene sound plan from 6C (bed · foley · story sound · hard effect · score cue · low end · the one silence)
COLOR        2–3 colors · Harmony · 60-30-10 · Warm or cool
LIGHT        One style · One source, placed on the map · Atmosphere (0–1)
LOOK         Aspect · Lens family · Film or camera look
RULES        Line side · Screen direction · Light side · The ONE rule broken, and why
STYLE BLOCK  one phrase: environment, lens, light, palette, look, emotion
WHY          one line per decision
```

### 6E. Clips and Shot Cards

Split every scene into clips within the model's length limit.

- **One beat every five to eight seconds** is the reliable range across current models. Each beat holds one action, one framing and one camera behavior. Every extra beat is another place for a face to drift; models with short maximum lengths get one beat per clip.
- **One clip per scene** when the scene fits the model's maximum length. If the model cuts on its own inside long clips, either script the cuts at stated seconds or write "long take: one continuous shot, the camera never cuts."
- **An insert clip** for any moment that needs special treatment (a fall in slow motion, a phone screen, the plant in close-up). When a scene works except for one moment, fix that moment with an insert instead of regenerating the scene.
- **Keyframes** when exact frames matter or the model lacks multi-image references: references decide who stays the same, keyframes decide exactly what a frame looks like. Keep the change between keyframes small; day to night is two clips.
- **Across a cut,** end clip A on a clean frame and use it as clip B's start frame where the model accepts one; otherwise cut on the action, so a small mismatch hides inside the motion.
- **A one-shot new location** doesn't need its own image: use the main location for style only ("@CastingRoom sets the lighting and color style only; the space is the corridor described below").
- **Mixed models:** one episode can use different models for different clips. Note the model per clip, match color shot to shot in the grade, then put one grain and halation pass over the whole episode.

Each beat gets a Shot Card of five decisions: its job (what only this beat does, often whose face carries the moment), size, angle and movement, the lens and depth of field, a composition note, and the four light dials. Give each beat one line in the package; add a "why" only where a choice departs from the Blueprint or breaks a rule. Options and starting points are in `references/cinematography.md`.

Tag every beat that carries a turn with its Turn Map ID, and name beats by clip and beat (Clip 3 · Beat 2): that address is shared by the keyframe, the clip and the sound cue.

**Keyframes.** If the frame-composer skill is available, load it now that the beats exist, and give it the Turn Map, the logic sheet's maps, the Blueprints and the beat list. It designs every keyframe as a composed frame and the keyframes as one sequence that tells the story with the sound off, then writes each still prompt. Its frame cards replace the Shot Cards' composition and light notes, and it uses each Blueprint's STYLE BLOCK word for word instead of writing its own. Without it, write the stills from `references/rendering.md`.

End the plan with a generation and edit order table: every clip in order, its model, length, entry mode (multi-reference, start frame, keyframes, text) and how it's used in the edit.

### 6F. Shot spec and render

Read `references/rendering.md` before the first clip prompt. It defines the spec's blocks (SPEC LINE, SCENE CONTEXT, ACTIVE REFERENCES, LOCATION MAP, FIRST FRAME, FORMAT MODE, OPTICS and CAMERA, BEATS, PERFORMANCE, PHYSICS, LIGHTING, PACING, SOUND, POSITIVE LOCKS), the four render patterns, the master order for keyframe stills, the SETUP line and the sound cue sheet. If a prompt-writer skill exists for the target model, render with it and give it the spec as input.

These rules hold in every model:

- Write what the camera can see. "She freezes, her hand tightens on the folder, her eyes drop to the floor" works; "she feels anxious" doesn't.
- Phrase locks as what should happen. Keep negatives to the few the profile says the model respects ("No subtitles.", "No background music.").
- One action, one camera behavior and one job per beat.
- **Don't rush.** AI video defaults to rushing: actions finish in a second, reactions get skipped and holds get cut. Counter it on every beat unless the scene is deliberately fast (a chase, a comic quick cut, panic) and its Shot Card says so. Play actions at real-world speed and say so in the prompt ("at real-time speed, unhurried"). Give every decision a build-up first (a hesitation, a look, a small physical tell) and every emotional turn a landing after: hold the reaction two to three seconds once it lands, longer for moments that change a life. Let stillness play; a held moment where nothing happens is a beat, not dead air. Keep mechanical things at their real timing (a blinker flashes about 85 times a minute, a door takes the time a door takes). Generate clips with head and tail beyond the beat and trim in the edit. When the runtime is tight, cut a lesser scene rather than shorten a key beat, and plan 10–15% runtime slack in the outline for beats that need more time once they are seen.
- Repeat every character's short identifier in every beat, and never describe again what a reference already shows.
- Light style, source and palette never change inside a scene unless an event in the scene changes them.
- Match the prompt's length to the clip: an insert needs a few lines, a dense dialogue clip far more, within the model's limit. Drop any block that doesn't change the result.

**Video prompts with video-prompter-2.** When the video-prompter-2 skill (its file calls it cinematic-video-director) is available and a clip starts from a keyframe, write the clip prompt with it. Give it the clip's spec and the model profile: mode, scope (single shot or sequence), the beat's emotion and turn, the active references, the dialogue lines in label format, the POSITIVE LOCKS, and only the in-clip sounds audio-master assigned ("No background music." unless the plan puts music in the clip). It writes the camera, performance, physics and light in the target model's dialect and carries the references, lines, sound and locks word for word. Without it, render with the patterns in `references/rendering.md`.

With all this in each prompt, generating a clip takes one sentence ("Generate scene 2 with the approved prompt and our saved assets"), and a failed take needs one targeted change, not a rewrite.

### 6G. Sync check

Before generating, read the Turn Map row by row against the package (if you came straight to Step 6 with the user's script, build the map from it first). Each turn points to one clip and beat, the keyframe for that beat, and the sound event that lands on it (the scene plan's story sound or hard effect, or a cue's sync point). A turn with no sound or no frame on its beat gets one now, while it costs a line, not a generation. Add the clip · beat column to the map: it is the sync sheet the edit and the conform pass work from.

## Step 7: Generate and revise

Generate one clip at a time with its references attached and its SETUP applied, and review each before moving on.

- **Draft, then final:** use a fast or cheap tier, if the model has one, to test blocking and timing, then render the approved prompt at full quality. Where the model can finalize an approved draft at a higher resolution (Seedance 2.5's draft mode on Higgsfield, for example), finalize that draft instead of generating again: a new generation is a new performance, with new timing and new native audio.
- **Check the take against its Shot Cards and Blueprint:** did each beat do its job? Did the model fall back to flat light? Did the light side or the 180-degree line flip between clips?
- **Name the problem in plain words** (the fall looks fake, the accent came out American, captions appeared), change only what's broken, and generate again. Precise direction beats general notes: "a soft French 'r', calm at first and more frustrated as the casting goes on" fixes an accent; "make the accent better" doesn't.
- **If a defect repeats across takes,** the prompt or the references are the problem, not luck: change the approach. If one model can't do a shot type at all, render that clip's spec for a model that can and match it in the grade.
- **Excavate the note behind the note:** When a late scene feels flat or dragging in the cut, check earlier setup, character flaw, or stakes before only regenerating late clips.
- **Watch the rough cut twice:** once muted, once with eyes closed. A turn that doesn't read gets its fix in the medium that failed: an insert, a reveal wide or a reaction for the picture; an off-screen sound, a hit or a silence for the sound.
- **When the edit locks,** run audio-master's conform pass: it moves every cue from beat timing to the real timecode, fits the music to the cut, and mixes.
- **Fix the edit, not just the clip:** a take that's 90% right can often be saved with an insert, a cut on action, or a reaction shot over the bad moment.

## Output template

Return the package in this order:

````
# [TITLE] — Episode [N]: screenplay and video prompts
Format: [aspect ratio] | Length: [about N min] | Clips: [N] | Pacing Curve: [Q1→Q4 cpm / med shot] | Visual Shield: [none / style] | Voice Mode: [silent / AI VO / human VO]
Target model(s): [video model and version; image models for references]
Idea card: [the full episode card; fields you added are marked "(added)"]

## Story check
[Two or three lines: what held, what you fixed. For the user's own story, also "What I changed" and up to two proposed story changes.]

## Turn Map
[One row per turn: ID, scene, clip · beat, what the viewer understands, PICTURE, SOUND, WORDS.]

## Logic sheet
[The one premise; a few lines of map per location (positions, facing, light sources and their directions); each skeptic question with the answer the film gives.]

## Plot
[One paragraph: the situation, the turn, where the episode ends.]

## Cast
- **[NAME]**: [age, role, want, behavior under pressure]. Voice: [accent, pitch, pace, language; how it changes].

## Continuity
[Looks, outfits, props and state changes, scene by scene.]

## Screenplay
### Scene 1 — [Title] ([part])
**INT./EXT. [PLACE] — [TIME]**
[Action, written as what we see.]

**[CHARACTER]**
[Line.]

[...every scene... · Spoken words: N (budget N)]

## Model profile
[The capabilities that shape this episode, and their source: user, docs or test.]

## References
| Name | Use |
|---|---|
| @[Name] | [who or what it locks, in which scenes] |

## Asset prompts
[Only if references don't exist yet: one ready prompt per reference, with its model, ratio and final name.]

## Scene Blueprints
[One per scene, in the template; "as Scene N, except ___" when inherited.]

## Sound and music
[From audio-master: sound spine, scene sound plans, audio script, music cues with prompts, effects list, voice casting, in-clip versus post, mix notes.]

## Keyframes
[From frame-composer: the sequence plan and image system, then per frame (named Clip · Beat): the frame card, its scores, the still prompt and the references to attach.]

## Generation and edit order
| # | Clip | Model | Length | Mode | Use in the edit |
|---|---|---|---|---|---|

## Video prompts
### Clip 1 — Scene 1 — [Name] ([length] s)
SHOT CARDS: one line per beat: job · size/angle/move · lens/DOF · composition · dials (· why, where it departs)
SETUP — [model · duration · aspect · mode · references · audio]
[rendered prompt in a code block]
[SOUND CUE SHEET, if sound is made in post]
````

If the user may switch models later, add the shot specs themselves in an appendix, so a new render never starts from an old model's prompts.

## Planning a series

When the user wants a series, read `references/series.md` before writing episode 1: arcs, the engine at rising stakes, front-loaded hooks and paywall placement, the series bible, production reuse and model changes mid-series. The idea bank's series stress test checks whether the engine can last at all.

## Boundaries

These keep the work publishable and keep generations from failing content checks in any model:

- Write original stories. Borrow structures and feelings from existing shows, never plots, characters, names or dialogue. When the user's own story closely follows an existing show, say so and change the copied parts.
- No real people or celebrities as characters, and no imitation of a real person's likeness.
- Keep it platform-safe. Romance plays out through looks, touches and near-misses, with no nudity or sexual content. Every character is an adult. No graphic violence.