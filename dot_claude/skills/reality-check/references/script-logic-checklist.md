# Pre-Production Script & Shotlist Logic Checklist (Gate R1)

Walk every scene and Shot Card against these 6 domains **before** `blender-previs` or AI generation.

## 1. Spatial Geography & Lane/Traffic Rules
- **Consistent map**: Does every character/car know where North/East/Left/Right is? If Character A drives left-to-right on screen, don't cut to them driving right-to-left without a turn or neutral shot.
- **Traffic & road sanity**: Are cars in the right lane for the country/setting? Do traffic lights face oncoming traffic rather than sideways or backwards? Are intersections physically traversable?
- **Interior vs. exterior**: Do windows/doors face the direction implied by the exterior establishing shot?

## 2. Time-of-Day & Lighting Consistency
- Every scene header must lock `TOD` (`DAY`, `DUSK`, `NIGHT`, `INTERIOR DARK`).
- Strip contradictory light words inside scene action & AI prompts (`sunlight`, `blue sky`, `golden rays` inside a `NIGHT` scene; `pitch black` in a `MIDDAY` scene).
- Check practical light sources: if a car's headlights are off, what illuminates the night road ahead?

## 3. Solid-Boundary & Physical Interaction Rules
- **No magic clipping**: Can a hand reach an object without first rolling down a window or opening a door? Never prompt "arm reaches through windshield" or "walks through closed glass".
- **Seat/cabin constraints**: A driver sitting inside a sedan cannot stand up or twist 180° unnaturally without exiting or shifting properly.

## 4. Object Permanence & Continuity State
- Track **hero props** (keys, phone, weapon, bag, glass): where was it last set down, and which hand holds it?
- Track **damage & weather states**: wet clothes stay wet until dried/changed; shattered glass or a bruised cheek stays broken/bruised in subsequent scenes unless healed/repaired.

## 5. Cause-and-Effect & Character Knowledge
- No character reacts to information they haven't witnessed or been told yet.
- Travel times, reloads, and physical actions fit the story timeline (no instant teleportation from downtown to desert between continuous cuts).

## 6. Escalation to `blender-previs`
Flag any shot for mandatory `blender-previs` 3D blocking (`outline` + `clay` + `depth` or `keyframes`) when it involves:
- Vehicles, lanes, intersections, traffic lights, or interior-to-exterior car shots
- Characters passing objects through doorways/windows or touching fixed surfaces
- Mirrors/reflections or complex multi-character over-the-shoulder blocking
- Camera moves (`dolly`, `orbit`, `crane`) where background perspective drift would look fake
