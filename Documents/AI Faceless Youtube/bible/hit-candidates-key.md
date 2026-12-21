# Hit candidates: defect pass key (audio only, no picture)
File: `bible/hit-candidates-audition.wav` (6.0 s, 48 kHz). Six real recordings in order, about 0.9 s of silence between them. No candidate is in the kit. `pro_impact/deep` stays rejected.

**The question for the owner (three things only):**
1. Does it sound **real**, not synthetic or sci-fi (wood, paper, felt)?
2. Is it **clean**: no click, hiss, distortion, abrupt cut, and **one event only** (nothing rattling or dropping after it)?
3. Is it unobtrusive on first listen?

Anything that fails any of the three is out. Anything that passes is **usable, not chosen**; the picture pass comes after.

| # | In the file at | Name | What it is (title on the source page) | Creator | Licence | Landing page | Length | Centroid / energy under 250 Hz |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 s | `hitc1_drop05.wav` | "drop05.wav", an object dropped | newagesoup | CC0 1.0 | https://freesound.org/people/newagesoup/sounds/339365 | 0.27 s | 174 Hz / 91% |
| 2 | 1.17 s | `hitc2_desk-thud.wav` | "Desk Thud.wav" | JWMalahy | CC0 1.0 | https://freesound.org/people/JWMalahy/sounds/146977 | 0.36 s | 274 Hz / 75% |
| 3 | 2.43 s | `hitc3_pillow-hit.wav` | "Medium Pillow Hit.wav", the soft, felt-like one | saturdaysoundguy | CC0 1.0 | https://freesound.org/people/saturdaysoundguy/sounds/388031 | 0.30 s | 353 Hz / 58% |
| 4 | 3.63 s | `hitc4_book-snap.wav` | "book_snap_shut.wav", a book snapped shut | j1987 | CC0 1.0 | https://freesound.org/people/j1987/sounds/573198 | 0.17 s | 589 Hz / 43% |
| 5 | 4.70 s | `hitc5_gavel-desk.wav` | "Gavel on wooden desk", one strike (the file has two; the second is kept) | Aerny | CC0 1.0 | https://freesound.org/people/Aerny/sounds/618138 | 0.19 s | 657 Hz / 2%, the brightest |
| 6 | 5.79 s | `hitc6_thud1.wav` | "Thud1.wav" | JWMalahy | CC0 1.0 | https://freesound.org/people/JWMalahy/sounds/146981 | 0.20 s | not measured (centroid) |

All six are CC0: no credit line is needed. Source records are in `library/sfx/openverse/credits.csv`: the original download and a row for each trimmed file. The trimmed files are in `library/sfx/openverse/impact/` as `hitc1_…` to `hitc6_…`, and the untrimmed downloads are beside them.

**Handling:** each is cut to one event with a 2 ms fade-in and a short fade-out, mono, 48 kHz, peak at −1.0 dBFS, all under 0.4 s. All six are at the same peak, so loudness differs by character (the thud sounds are fuller, #4 and #5 are shorter and brighter). Three sources (#1, #4, #5) decoded with peaks above 0 dBFS, so they were already hot at the source; I limited them when normalising.

**Checks I ran (cannot hear):** `earshot sfx check` says "clean" for all six. I checked the envelope of each: no later rise inside the trimmed length. Not checked: whether any of them sounds real or pleasant.

**Rejected while sorting, and why:** book close "Book Close" and "bkClose" (two events: cover, then a second thud), "One Heavy Thud" (several secondary events), the stamp sounds (bright and clicky), the metal pipe hit (not wood), and the loud book slam (peaked, bright; centroid about 3.3 kHz).

**Not found:** no search result for "ledger book slam", "heavy book close", "leather book drop" (nothing leather-specific), or "felt thud" that was usable. Drawer slam failed (server error 500) and a gavel result failed (429). No CC BY file was needed.

**Likely to be judged "too short":** #4 (0.17 s) and #5 (0.19 s) may feel more like a click than a hit. #1 to #3 are the lowest and most "felt".
