# Game Theory Forecaster

A standalone forecasting engine combining classical game theory (Dr. Daniel Bonevac, Schelling, Dixit & Nalebuff, Axelrod), structural macro-history (Prof. Jiang Xueqin's *Predictive History*, Asimov's *Foundation*), selectorate incentives (Bueno de Mesquita), behavioral irrationality (Kahneman, Thaler, Voss), and Tetlock *Superforecasting* with Brier-scored receipts.

---

## Folder Map
- `vault/INDEX.md` — Compact directory of all 10 Mental Model Cards (`M-01`–`M-10`)
- `vault/models/` — Distilled `<= 40`-line framework cards (Bonevac L1–L8, Jiang, Asimov, Schelling, Selectorate, Behavioral, Warfare/Superforecasting)
- `vault/CALIBRATION_LESSONS.md` — Post-mortem lessons appended as predictions resolve
- `scripts/gt_tools.py` — Stdlib Python 2×2 Nash equilibrium solver & immutable Brier ledger CLI
- `ledger/predictions.csv` — Timestamped, immutable prediction ledger (ready for Prediction #1)
- `Dr Daniel Bonevac/` — Original lecture transcripts (`lecture 1.txt`–`lecture 8.txt`, untouched)
- `BOT_PROFILE.md` — Standalone OpenMausBot setup reference

---

## Quick CLI Commands
```powershell
# Solve a 2x2 game (Prisoner's Dilemma example)
python scripts/gt_tools.py solve2x2 --p1 "-1,-3;0,-2" --p2 "-1,0;-3,-2" --rlabels "Quiet,Confess" --clabels "Quiet,Confess"

# Log a new prediction
python scripts/gt_tools.py log --arena "tech-business" --question "Will X happen by Y?" --deadline "2027-03-01" --prob 0.68 --game-type "Chicken" --players "Company A vs Company B" --tripwires "Announcement Z (+15%), Lawsuit W (-20%)" --benchmark-source "Polymarket" --benchmark-prob 0.55

# Resolve a prediction and check Brier score
python scripts/gt_tools.py resolve --id GT-001 --outcome 1 --note "Cooperation held due to repeated-game retaliation threat."
python scripts/gt_tools.py scoreboard
```
