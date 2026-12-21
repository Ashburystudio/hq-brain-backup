# Animation & Audio Rules — Remotion Explainer Edit

## 1. Visual Refresh Cadence
- Target a clear visual change, layer reveal, highlight shift, or scene transition every **`0.5–1.0s`**.
- **Zero Dead Frames:** Cut or animate out any beat that holds static without communicating new information.
- Vary scene archetypes back-to-back so consecutive beats never feel like identical slides.

## 2. Motion Physics & Transitions
- Use Remotion `spring()` with snappy, damped ease-out behavior (no sloppy rubbery bounce) for card entrances, node reveals, and icon pops.
- Prefer clean directional wipes, scale-ins from `0.94 -> 1.0`, opacity fades, and crisp mask reveals over flashy stock transitions.
- Anchor attention on **one** moving focal element per moment — secondary context stays still or dims slightly (`35–50%` opacity).
- Respect `remotion-best-practices` for deterministic frame-based interpolation (`useCurrentFrame()`, `interpolate()`, `spring()`) — never use CSS transitions or timers.

## 3. Mandatory Approval & Audio Gates
1. **Preview-Still Gate:** Render representative still frames of key beats before compiling the full draft video. Fix clipping, overlaps, and readability issues in stills first.
2. **Timestamped `cue_sheet.md`:** Before final render, produce a `cue_sheet.md` table mapping every visual event to sound design:

| Timestamp | Visual Event | Layer | SFX Cue | dB Target |
|---|---|---|---|---|
| `00:00.0` | Opening card snap-in | Primary | Soft low-end thump + subtle whoosh | `-12 dB` |
| `00:01.2` | UI toggle / node highlight | Detail | Crisp mechanical tick / click | `-18 dB` |

3. **Loudness & Headroom Standard:**
   - Master explainer/Reel exports at **`-14` to `-17 LUFS`** integrated loudness.
   - Keep true peak strictly **below `-1.0 dBTP`** (zero clipping).
   - Keep voiceover cleanly intelligible above subtle UI ticks, whooshes, and tension risers (`-6` to `-10 dB` bed separation).
