# Project Handoff Baton (`HANDOFF.md`)

- **Last Model & Timestamp:** Claude Opus 5.6 · 2026-12-23
- **Active Venture / Folder:** Content Factory · `productions/standalone/christmas_gift_test`
- **Phase / Gate:** COMPLETE. `robert_kaye_christmas_final.mp4` (69s) approved as final by Robert, 2026-12-23

## 1. Completed
- Intake answered. Film is about Robert and Kaye, for Kaye. Photos in `refs/` (private: never use in ads, samples or a public page without both people's OK).
- `SCRIPT.md` v4: every line approved by Robert (line 6 = option B). Pets: Archie, Finn, Brock, Bane.
- Character sheets in `stills/sheets/` (Nano Banana 3, 2K). Higgsfield job ids (use as image references):
  - robert_a `39a77dab-8ca3-4191-99fa-28b60c746e31` · robert_b `aa0d3a23-c97e-49a0-a2a4-4df9f38815ef`
  - kaye_a `b3c94502-0fb1-42f8-9ed6-68c0d16eb494` · kaye_b `a77a6267-ebc6-4616-9a72-0d730dcae538`
  - cat_black `067f552f-7966-4a75-b39d-7bd480e72d15` · cat_smoky `e994b416-8558-4ec0-aea4-e2f338a88e47`
  - Brock v5 `40a3646e-b6c9-4847-932f-f0c9178e4999` (original v2 face and height, slightly more toned; Robert rejected v4a: bulldog face, too short) · Bane v3 `b7fb53f3-4a42-4c13-9da4-fd1eeba53486` (v1, v2 rejected: mask too light)
- Test stills in `stills/`: `shot05_date_v1.png` (superseded by v2), `shot11_family_v2.png` (superseded by v5).
- Look came out as painted storybook with ink outlines, not 3D, even when 3D was asked for. Consistent across all sheets and stills.
- Brock: attach sheet v5. Original face, tall upright ears, same height, slightly toned. No jowls or bulldog features.
- Stills for shots 1-11 in `stills/` (shot 12 reuses shot 11). Job ids:
  - 01 v2 lodge `61ec8de9-76c7-4149-a1b2-5f5e0cd40493` · 02 `9b405875-7fd1-4389-aa36-a52823e85e75` · 03 `ae4b4c28-404a-4961-b107-bd20d93037b3` · 04 `d7e357ea-7e70-4cff-ad2b-88e600d1d064`
  - 05 v2 `ecb201ec-33b0-4488-812d-7b0b91187bdd` (v1 had stray rings and garbled tattoo text) · 06 `2f6a8400-7c91-4d14-8169-75fc42e21e7c` · 07 `47e0a76b-66fe-45fa-98d8-c1636edb1243`
  - 08 v2 `62e635f7-e6a7-499c-a3f3-3d53b79c1f0a` · 09 v3 `c6f0a1a9-6393-41e9-a971-e40151db937e` · 10 v2 `46e9e4f8-93fe-4988-a5fd-cbc2d56c88f6` · **11 = `shot11_family_v12.png`, uploaded as `9a75cfd6-2f77-44c4-bc0d-52f52c2cfd31`** (Brock's head enlarged 28% locally: the AI would not do it); **12 = crop of it, `shot12_close_v1.png`, `fba2a874-b072-4aa7-b56d-1cf419df3779`** (AI edit + good faces blended back locally; upload before animating). Every AI edit of this group shot drifts someone's eyes or markings: check all six faces each time.
- Animation test on shots 6 and 7 (`previs/`, 5s, start image): Kling 3.0 Turbo 1080p = sharper, more expressive, but a sudden zoom at 1.7s in shot 7 when asked for a push in. Seedance 2.6 Flash 720p = smoother, softer picture. Recommended: Kling with a static camera, slow zooms added in the edit.
- Clips in `clips/` (Kling 3.0 Turbo 1080p, static camera, start image; 2 credits per second). Shot 4 redone because Kaye's smile faded; shot 8 redone at 8s to fit its line. Shot 9 redone from `shot09_brock_far_v1.png` (`ebf2e010-374b-49c8-a11e-6ed3287078ca`): v1 had Brock running in place because the camera tracked him. For runs: start the subject far away, lock the camera, say "growing larger".
- Narration `audio/vo01-12.mp3` (Eleven v4, voice "Arthur"), music `audio/music.mp3` (ElevenLabs Music v2.5, original).
- `assemble.py` builds the whole film from `clips/` + `audio/`: `py assemble.py <out.mp4>`. Scene lengths and voice timing are the tables at the top.

## 2. Locked Decisions
- 350-credit hard cap (Robert approved 2026-12-23).
- Personal gift and dry run for the Valentine's product (`G-001a` -> `G-001c`). No Christmas selling, no ad spend.
- 60s, 16:9, narration only, painted storybook style (Robert chose it over 3D, 2026-12-23). Last line: "Merry Christmas."
- All six (Robert, Kaye, two black cats, dog, husky who passed away) together in one shot, in a mountain/forest/lake setting.

## 3. Exact Next Step
None for this film. For the Valentine's test (`G-001c`), start from `FILM_TEMPLATE.md` section 6 (results and lessons) and reuse `assemble.py`.
