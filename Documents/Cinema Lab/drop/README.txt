Drop any reference film clip, commercial, or AI test render here (`.mp4`, `.mov`, `.m4v`, `.webm`).

Optional: add a `.txt` note with the exact same filename (e.g., `spot.mp4` + `spot.txt`) containing:
- Creator / director & source link
- What you want analyzed (pacing, lighting/look, audio dynamics, why it feels cinematic or why it failed)

Then tell **Cinema Architect**: "Analyze what's in drop/."
It will run `py ops/clip_analyze.py drop/<file>`, extract contact sheets, shot-length pacing, and `ebur128` audio loudness/dynamic range, and move the clip here into `done/`.
