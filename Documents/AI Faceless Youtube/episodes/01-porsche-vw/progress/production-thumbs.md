# Production — thumbnail base images S1–S3 (Episode 01)

Brief: Showrunner, 2026-11-19 15:35 PT (owner approved). HARD CAP 30 credits for this job. Stop and report at the cap. No purchases.
Source: `02-packaging-concepts.md` (revision 2), estimate `09-thumbnail-base-estimate.md`.

## Steps
- [x] 1. Write the 30-vs-18 arithmetic (below) — episodes/01-porsche-vw/progress/production-thumbs.md — 15:38
- [x] 2. Read bible style block, face rule, reference sheets; re-check model + price — nano_banana_2_1 ok (16:9, 2k), 2 cr/img — 15:44
- [x] 3. Write the three prompts — `13-package/thumbnail-base/prompts.md` — 15:45
- [x] 4. Cap check (`episode.py credits --check`) + loop counters, generate batch of 3 (try 1) — check ok 6/800; jobs d663fb22, ea2b73af, ea9f2682 — 15:48
- [x] 5. Save S1/S2/S3 try 1 with fetch_media.py, log rows (generation-log.csv + credit log) — 13-package/thumbnail-base/S1_t1.png S2_t1.png S3_t1.png (2752x1536); +6 cr logged — 15:50
- [x] 6. QC each frame (text/logos/faces/face rule/style); fix or retry within the 30 cap — all three pass first try (S1 face rule 0 breaks; no text/logos/numbers; palette ok); 0 fixes, 0 retries — 15:53
- [x] 7. Final files `13-package/thumbnail-base/S1.png S2.png S3.png` + transactions backstop — S1.png S2.png S3.png (2752x1536); transactions: 3 x -2 at 23:37:20Z = 6 cr, matches log — 15:54
- [x] 8. Report to Showrunner — this report — 15:55

## Step 1 — how 30 was reached when 3 × 3 × 2 = 18

The owner's 18 is right for **tries only**: 3 concepts × 3 tries × 2 credits = 18.
The extra 12 come from one rule that only applies to S1 (the only frame with a person):
the bible/face-rule process fixes a face-rule failure with an **edit pass** first (max 2 edit passes per try, then a full retry), and each edit pass costs the same 2 credits as a generation.

```
S2 (no people), worst:  3 tries × 2 cr                         =  6
S3 (no people), worst:  3 tries × 2 cr                         =  6
S1 (1 person),  worst:  3 tries × (1 generation + 2 edit passes)
                      = 3 × 3 images = 9 images × 2 cr         = 18
                                                               ----
Total worst case                                                  30

Tries-only worst case (no edit passes): 6 + 6 + 6               = 18
Extra 12 = S1's edit passes: 3 tries × 2 edit passes × 2 cr      = 12
```

So 30 is the honest absolute worst case under the current rules, but it needs S1 to fail the face rule on every try and every edit.
**Working estimate: 18** (realistic worst for tries). Best case: 6. The cap stays 30; I stop and report at 30.

## Result
Spent **6 credits of the 30 cap** (24 unused); episode 01 now 6 / 800. All three passed on the first try with no edit passes.
Note for the Packaging Lead: each frame has a thin parchment panel border (from the style); crop it or keep it as a frame.
