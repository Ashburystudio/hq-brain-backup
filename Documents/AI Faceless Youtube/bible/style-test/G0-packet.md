# G0 Packet: channel setup (draft, not ready to send)

**Updated:** 2026-11-18 · Replaces the earlier draft that recommended Style A. That draft was wrong: the owner picked Style I.

| G0 item | Status |
|---|---|
| **Visual style** | **I (Noir round-heads), the owner's pick.** Rules: `I-lock-rules.md`. Waiting only on the motion test below. |
| Narrator voice | **Pick: G1, deep British narrator** (ElevenLabs Voice Design, account-private, voice `AWg8RoYjE6H0HAhqv6kA`, eleven_v4_turbo, stability 0.5, similarity 0.75, style 0, speed 1.0; owner, by ear, blind, 2026-11-19). **Backup: G4, calm US storyteller** (`1UGUz9RkNRzfGd6pbpT7`, same settings). Both are in our ElevenLabs account, so neither can be withdrawn. Audition history: round 1 winner was shared voice #03 Zane (`G4MBEL8urIiRY12lcDzS`, 730-day notice if withdrawn), #10 Grant second; round 2 per `ops/briefs/G0-voice-round-2.md`, files in `bible/voice-auditions/round-2/matched/` (key.md). Zane is no longer the narrator. |
| Channel name | **Moat & Dagger** (owner's pick, 2026-11-18). Handle `@moatanddagger` on YouTube and Instagram (claimed by the owner on both, 2026-11-18). Tagline draft: "How business power is won, stolen and defended." Never use "Sovereign Strategies" or any other name. |
| Palette | **"Moat and blood" (owner's pick, 2026-11-18).** Ink #14110F (shadows, outlines, backgrounds, ~45%), parchment #F2E8D5 (heads, paper, all text, ~30%), oxblood #A3262A (attackers, danger, "the dagger", ~12%), brass #C9A227 (money, wins, highlights, ~8%), moat teal #2E6E6A (defenders, "the moat", ~5%). Power maps and defense lessons colour-code attack = oxblood, defense = teal, money = brass. Text on dark backgrounds is only parchment or brass (oxblood 2.6:1 and teal 3.2:1 on ink are too low for text); oxblood and teal are for shapes, arrows and markers. |

## Why I (and how its weak spots are handled)
On the lock-test numbers, I scored lower than A and G (39/50 against 45 and 43, before the motion test). The owner chose it anyway because it's the most distinctive look in the lane, and its deadpan contrast (serious noir world, very simple round heads) gives the channel its own humour. The scorecard's two risks have fixes:
- **Crowd drift** (3 of 25 figures grew a nose or a hairline): crowds are built from approved library cut-outs rather than generated. Every image gets 2 references plus a face-rule check and edit-pass fixes (`I-lock-rules.md`, sections 2–4).
- **Motion flicker** (halftone under a push-in): still untested. That is the only check left for style.

## Motion test (Style I only; A and G are dropped)
- Editor: one 5-second LAYERED push-in in Remotion (`Layered.tsx`). Use the `lock-test/I/exec-cutout.png` exec cut-out over an I background plate, with parallax, an idle loop and a smoke FX layer. **No Higgsfield credits.**
- v1 (`motion-test.mp4`) failed: the cut-out copy was broken so the executive never appeared, and the plate was over-blurred. v2 per `ops/briefs/G0-motion-test-v2.md` (2K upscales, light blur, slow 8% and fast 15% push).
- **v2 result (2026-11-18):** `motion-test-v2-slow.mp4` (8%) and `-fast.mp4` (15%). Sharp, executive visible, no halftone shimmer found. Weak spot: the cut-out looks pasted on (flat-lit, same red as the crowd, standing over seated people); fixed by the new compositing rules in `edit-and-finish` section 0 (darker plate, rim light, contact shadow, scale, contrasting suit colour). Default push: slow; fast for emphasis beats. Owner to watch both.
- Output: `lock-test/I/motion-test.mp4` plus measurements only (flicker or halftone shimmer frames, if detectable). The owner judges the look by eye.
- If it flickers, the Editor tries a softer halftone or less push before anyone thinks about changing style.

## Evidence
`scorecard.md` · `lock-test-scorecard.md` · `contact-sheet.png` / `contact-sheet-2.png` · `lock-test/contact-sheet.png` · `lock-test/generation-log.md` (100 credits spent on style tests in total)

## The owner will be asked at G0
APPROVE style I + the chosen voice + name + palette → the Channel Architect writes `bible/show-bible.md`. Or reply CHANGE: / KILL.
