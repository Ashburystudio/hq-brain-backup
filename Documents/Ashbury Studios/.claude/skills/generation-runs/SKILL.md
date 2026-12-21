---
name: generation-runs
description: Image/video generation: estimate first, stills before motion, prompt pattern, take log, credit cap.
---

# Generation runs

## Before spending anything
1. Confirm the film has a G1 cap (and G2 approval for video). Check `brief.md` and `packets/`.
2. Estimate the run's cost with the tool's estimate function when it has one. Otherwise use the last three films' take logs (`films/*/takes/take-log.csv`): credits per finished second.
3. Add the estimate to the running total. If it would pass the cap, stop and ask through 00.

## Order
**Stills first, then motion.** Lock each shot's frame as an image (image-to-video keeps the look). Video from text alone is for tests only.

## Image model (default)
Stills, start frames and hero frames: **Nano Banana Pro** (`nano_banana_pro`) at 2k (2 credits; 9:16 for vertical). 4k (4 credits) only when Robert asks. No Soul or other image model unless Robert names one or the brief's Look line gives the reason; 14's clone work keeps its own setup. Feed it up to 14 references (the hero still, the location master) for consistency.
**Tries:** one image per call (count 1), looked at before the next. At most 5 tries per still, generations and edits together (an edit uses the same model with the best take as the reference). Still not right: the prompt or the plan is wrong; send it back to 05 or 06, don't roll again.

## Ashbury prompt pattern
Write prompts in this order, plain and concrete:
1. **Subject:** the object, exact (materials, finish, details: "steel GMT watch, black dial, brushed bracelet, red 24-hour hand").
2. **The one light:** the source, direction, hardness ("a single hard shaft of light from camera left, everything else in darkness").
3. **Depth:** "fine particulate in the air catching the light," "thin fog."
4. **Camera:** lens and move from the shot list ("100mm macro, slow push-in").
5. **Look:** "deep black with cool green in the shadows, soft highlight roll-off, slight halation, fine 35mm grain, neutral metal."
6. **Motion (video):** what moves and how slowly ("the light travels slowly across the dial; camera holds").
7. **Avoid:** "no extra lights, no glow, no lens flare, no text, no logo, no hands, no reflections of a studio."

Save each prompt in `takes/prompts/<shot>-t<take>.txt`. Ashbury rules win over any prompting skill you use.

## Consistency locks
- One reference image of the hero object per film (`shots/style-frames/hero-ref.png`), used in every shot where the tool allows a reference.
- Fixed wording for the object, light, and look. Copy it; don't paraphrase between shots.
- If the tool supports seeds or saved characters or elements, record their IDs in the take log.

## Take log (`takes/take-log.csv`)
Columns: `date,film,shot,take,tool,model,type,prompt_file,ref_ids,credits,result_path,status,notes`
`status`: `select`, `retake`, `reject`. Log every take, including failures. Rejected takes stay on disk.

## Selecting
Make one contact sheet of the candidates (`py ops/contact_sheet.py films/<film>/takes/<shot>`) and review that, not each full frame. Send candidate takes to 06 for pass, retake, or cut (shot-design skill). Max three retakes per shot before you raise it with 06: the prompt or the plan is wrong, not the luck.

## Tool output
Generators return long JSON. Keep only what the take log needs (job ID, file path, credits). Wait for jobs with the tool's own wait or batch call instead of polling over and over, and never list your whole generation history.

## Cap
At 80% of the cap: report the total and what's left to make. At 100%: stop. Never start a run you can't finish under the cap.

## Never
Real people's likeness (except Robert's clone, which only 14 uses), real brand logos or packaging, copyrighted characters, publishing or sharing anything inside the tool.
