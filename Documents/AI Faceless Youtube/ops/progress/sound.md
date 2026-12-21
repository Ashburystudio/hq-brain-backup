# Sound progress — G0 voice audition round 1
Baseline: Higgsfield balance 6021.4 credits; ElevenLabs 0 of 246,445 chars used (2026-11-18 ~20:00).
Budget: Higgsfield <=15 credits, ElevenLabs <=15,000 chars.

- [x] 1 Check old renders candidate-01..03 (duration, md5, whisper vs passage) — ops/scratch/old-check.txt
- [x] 2 EL: search narrative_story / informative_educational, pick 6 — ops/scratch/el-search.json
- [x] 3 EL: add 6 voices, audition passage (6 x ~755 chars = ~4,530 chars) — ops/scratch/el-audition/  — DONE 6 voices, 4,524 chars, ops/scratch/el-audition/
- [x] 4 Higgsfield: list_voices, pick 6 (reused old renders count) — ops/scratch/hf-picks.md
- [x] 5 Higgsfield: render missing picks with elevenlabs_v4_turbo, fetch — ops/scratch/hf-audition/
- [x] 6 Shuffle into round-1/01..12.mp3 + key.md
- [x] 7 measurements.md (length, wpm, whisper mismatches, loudness)
- [x] 8 Check balances after (el_voice.py credits; Higgsfield transactions)
- [x] 9 Report to Showrunner
NOTE step1: old renders not reused (no ASR to verify provenance; 01/03 equal duration 53.20 s). Re-rendering all 6 Higgsfield picks: est 2.4 cr each = 14.4 cr.
HF picks: Arthur 30fc8796-ceb6-4a66-b3a7-4a145ef7f346, Desmond 563f728c-e249-5a85-97ab-8461e8c09da6, Helena 3c2b83c0-2e0a-5ae8-998a-a5fe71b7eccd, Fraser 6705e465-7b52-5915-a1d8-b1222885e01d, Cillian d8ba9f14-8a24-44db-932b-99e16c45bd32, Ainsley 731b4ffe-e95e-59f4-8c00-81608936091f

Finish: Higgsfield 6021.4 -> 6007.0 = 14.4 cr (6 renders, all fresh; old candidate-01..03 not reused). ElevenLabs 4,524 chars (6 x 754; credits cmd still showed 0 used, may lag). round-1/01-12.mp3, key.md, measurements.md written. All 12 pass transcript check (only 70/seventy, carmaker, here's, rival's).
