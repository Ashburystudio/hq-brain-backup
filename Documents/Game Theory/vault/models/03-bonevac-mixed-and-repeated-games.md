# M-03: Mixed & Repeated Games (Dr. Daniel Bonevac, Lectures 5–6; Axelrod)

## Mixed Strategies & Competitive Deception
- **When to Mix:** In coordination/cooperation, be predictable. In pure competition/deception (sports, pricing, warfare, bluffing), predictability lets rivals exploit their best response—mix pure strategies probabilistically.
- **Indifference Principle:** Optimal mixed probabilities are those that make the *opponent* indifferent among their pure options (`E[P2|C1] == E[P2|C2]`). Run `gt_tools.py solve2x2` to compute exact `(p, q)` rather than guessing.

## Repeated Games & The Shadow of the Future
- **Hobbes vs. Locke (One-Shot vs. Iterated):** One-shot interactions incentivize defection (Bonevac's *Las Vegas Strip* vs. *neighborhood locals* contrast: tourists leave, so exploitation pays; locals interact repeatedly, so reputation enforces niceness).
- **Shadow of the Future:** When players expect high probability of future interaction (`discount factor` high) and remember past behavior, mutual cooperation becomes a sustainable equilibrium.
- **Axelrod's Tit-for-Tat (Why "Niceness" Wins Repeatedly):**
  1. **Nice:** Never defect first.
  2. **Retaliatory:** Punish defection immediately (never be a doormat).
  3. **Forgiving:** Return to cooperation once the rival returns (avoids endless blood feuds).
  4. **Clear:** Simple, predictable rules rivals can read easily.

## Forecasting Rule
- Check if the interaction is **one-shot / endgame** (lame-duck CEO, dying company, anonymous market -> expect defection!) vs. **repeated with high visibility** (oligopolies, ongoing vendor/ally ties -> expect conditional cooperation/Tit-for-Tat).
