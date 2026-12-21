# Shot list: 01-desert-short, "The Seam" (v2)
**1080p native build** (1080×1920, 9:16, **25 fps**). 4 clips, 3 cuts, 25 generated seconds. **Magi-2 Sound off on every generation.** Grain and light halation are added by 09 in the finish. Full cards, locks and guardrails: `shot-cards.md` and `blueprint.md`.

| Clip | Master frames | Frames | Time (s) | Generate | Job | Size / angle / move | Lens / DOF | Composition | Light dials (dir / quality / ratio / falloff) | Action | Sound |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0–111 | 112 | 0.00–4.48 | 5 s | ask what the line is | extreme wide / low / very slow push-in | ~18 mm / deep | line x 50, horizon y 78, rock lower left | back / soft, hard line / 8:1 / fast | sand skims, haze drifts | wind, skimming sand |
| 2 | 112–236 | 125 | 4.48–9.48 | 5 s, start + end frame | put a body in the space | extreme wide / low / static | ~18 mm / deep | walker x 14 to 30, side-on while walking toward the blade; ends stopped, turned away | back / hard blade, soft haze / 8:1 / fast | walker walks, then comes to a stop, turning away | footfalls (last on 236), cloth |
| 3+4 | 237–486 | 250 (220 live + 30 hold) | 9.48–19.48 | 10 s, start + end frame | plant the thread, then turn sky to stone | extreme wide / low / locked | ~18 mm / deep | fall axis x 75–77: hazy visible y 39–60 (top starts near x 69), cleared lip y 43 to foot fan y 74; notch x≈76; walker standing back-on at x 36; wall lock | back / soft, then hard rim / 4:1 haze, 8:1 ground and rim | haze drifts off; pour ends; 1.2 s hold | pour, one unbroken thinning, silence |
| 5 | 487–599 | 113 | 19.48–24.00 | 5 s, start + end frame | smallness; take the answer away | widest / low / static | ~18 mm, farther back / deep | gap x 50; walker x 45, still, back to camera; ledge y 51–55 from x 56 (derived) | back / soft / 8:1 / fast | haze closes until only the line is left; 16-frame fade | wind returns, falls away |

**Total: 112 + 125 + 250 + 113 = 600 frames = 24.00 s.**

## Frame chart (frames counted from 0; a cut frame is the first frame of the incoming clip)
| Master frame | Time (s) | v1 nominal (s) | Event |
|---|---|---|---|
| 0 | 0.00 | 0.0 | picture and wind from the first frame |
| 112 | 4.48 | 4.5 | **cut 1→2** |
| 236 | 9.44 | new | walker comes to a stop; **last footfall** |
| 237 | 9.48 | 9.5 | **cut 2→3+4**; pour enters; walker already standing |
| 282 | 11.28 | 11.3 | skimming sand eases down (sound only; no picture event) |
| 337 | 13.48 | new | **earliest tolerated:** no stone may be legible before this (clip frame 100). A floor, not the aim |
| 362 | 14.48 | 14.5 | **target:** haze starts to leave. **No cut** |
| 420 | 16.80 | new | thread polarity crossing complete (about) |
| 437 | 17.48 | 17.5 | wall fully readable (target 437 is also the limit); pour still clearly running; taper starts (about) |
| 450 | 18.00 | new | pour tapered out (about) |
| 456 | 18.24 | | last live frame; the held frame; **nothing mid-flight** |
| 457–486 | 18.28–19.48 | 18.3–19.5 | **hold: 30 frames = 1.20 s**, silent |
| 487 | 19.48 | 19.5 | **cut 3+4→5** |
| 572 | 22.88 | 22.9 | only the line left (target) |
| 584–599 | 23.36–24.00 | | **16-frame fade to ground = 0.64 s** (R-004 range 12–20) |
| 600 | 24.00 | 24.0 | end |

**Named conflict, resolved:** at 25 fps, 4.5, 9.5, 14.5, 18.3 and 19.5 s fall on half-frames, so whole frames and unchanged seconds cannot both be exact. Each of these points sits **0.02 s (half a frame) early**. The shift is the same on picture and sound, the hold stays exactly 1.20 s, the 10 s take stays exactly 250 frames, and the total stays 24.00 s. These match the frame numbers in `plan.md`.

## Shot 1 trim (decided at K4)
Let **T** = frames removed from shot 1's tail, 0 to 24. Shot 1 then runs 112 − T frames (88–112, or 3.52–4.48 s). **Subtract T from every master frame from 112 onward**, picture and sound alike. The piece runs 600 − T frames: 24.00 s down to 23.04 s. At T = 24: cuts at 88, 213 and 463; last footfall 212; S2 ease-down 258; earliest tolerated stone 313; haze target 338; polarity done 396; pour taper 413–426; held frame 432; hold 433–462; fade 560–575; end 576. Clip frames inside each generation do not change.

## If the chosen take times differently
The cuts, the hold, the fade and the last footfall (236) stay on this chart. 08 and 09 move only the earlier steps, the haze-linked sound, the pour taper and similar action syncs to the take, inside the limits in the Shot Cards.

## Fallback only (two shots)
Fallback 3 is master 237–361 (125 frames). Fallback 4 is 362–486 (95 live + 30 hold). This adds a cut at frame 362 (14.48 s), which makes 5 clips and 4 cuts. All other frames are unchanged.

**Keyframe order for 07:** (1) clear-wall master, which is the 3+4 end frame; (2) the 3+4 hazy start; (3) shot 5's start and end frames; (4) shot 1's start frame and shot 2's start and end frames. Run the concealment test on every hazy still and lay all of them side by side before K2. The part-clear still is made only if the fallback is called.
