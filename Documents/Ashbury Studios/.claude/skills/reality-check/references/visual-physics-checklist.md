# Post-Render Visual & Motion Reality Checklist (Gate R2)

When inspecting `stills_sheet.png`, `strip.png`, or `cuts_sheet.png` via `read_file`, check every tile systematically against these 7 failure modes:

## 1. Solid-Object Clipping & Anatomy (`P0`)
- Limbs, hands, steering wheels, cups, or bags passing *through* windshields, car roofs, closed doors, tables, or walls.
- Characters' feet sinking below floor plane or floating above ground/chair seats.
- **Natural neck yaw limit (`P0`)**: When a seated character's shoulders remain facing forward, head rotation MUST stay anatomically comfortable (`≤ 35–45°`, subtle glance) — NEVER a rigid 80–90° side profile that looks neck-breaking without torso rotation.

## 2. Vehicle, Traffic & Architecture Orientation (`P0`)
- **Wrong-way fixtures & 3D mast arm axis alignment**: Traffic lights facing perpendicular/away from the road they control; road signs backward or mirrored gibberish; lane arrows pointing against traffic flow. Verify each mast arm projects over the **active travel road** the waiting cars sit on, NOT sideways across the perpendicular cross-street. When a wide camera looks down the perpendicular road (e.g., looking West with cars facing each other on the N-S road), both mast arms MUST be strongly foreshortened along the camera Z-axis (left pole arm projecting forward toward camera over the south lane; right pole arm receding away from camera over the north lane) — cross-check directly against the Blender 3D previs control render.
- **Single-arm hardware consistency**: Signal mast arms must match the project's locked single curved tubular arm design—reject hallucinated 2nd diagonal support braces/struts not present in peer shots.
- **Oncoming hero-vehicle driver occupancy**: Occupied hero vehicles parked across an intersection MUST visibly show their driver seated on the correct US LHD driver side (viewer's **right** side of an oncoming windshield)—reject empty ghost cars.
- **Far-side signal pole placement**: At a US intersection, a driver looking forward faces the signal pole standing on the **FAR** side across the crosswalk/crossroad—NEVER on the near side right beside the driver's window or before the crosswalk.
- **Traffic signal consistency & distant scale discipline**: Exact pole count matches the scene/junction map (no phantom 3rd signal); mast arms have realistic length, realistic overhead clearance height, and point over the correct lanes; signal housings preserve the project's locked section count (e.g., 4-section) with evenly spaced, un-squished lenses; measure distant signal housing height relative to windshield height (`~12–16%` at ~20–25 m, matching approved peer OTS shots — reject bloated heads `>20%` and NEVER pass macro close-up refs into wide/OTS prompts); directional arrow lenses light ONLY the crisp arrow icon against a dark black lens background (never a flooded solid neon disc), and multi-lens phases (e.g., green circle + green arrow) match the exact spec.
- **Lane & solid stop-bar discipline**: Cars must sit strictly in their proper travel lane (US right-hand side; never wrong side of road or straddling centerlines) and clearly (~1 m) **behind** a continuous **SOLID** white stop bar while waiting (never dashed stop bars; never tires/bumpers touching or past the bar).
- **Cross-shot shoulder/sidewalk, bare intersection box & symmetrical markings**: Intersection shoulder treatment (e.g., bare rural desert asphalt meeting sand directly with zero sidewalks, matching peer shots) MUST be consistent across every shot at that location—reject orphan square sidewalk islands or mismatched sidewalks. Dashed centerlines on a straight through-road MUST appear symmetrically on BOTH near (foreground) and far (horizon) approaches and stop cleanly at the bare intersection box. Reject stray white painted lines hugging road edges/curbs, random L-shaped foreground paint boxes, or hallucinated extra concrete paths branching behind poles.
- **Sightline plausibility**: Side/rear-angled close-ups must NEVER hallucinate traffic lights in the background where no pole exists in the 3D scene map.
- **Automotive mechanics & relative vehicle scale**:
  - **Seatbelt anchor geometry**: On US left-hand-drive vehicles, the driver's shoulder belt MUST descend from the outer B-pillar over the driver's **left** shoulder (viewer's **right** when looking at the driver from outside the windshield) down to the right hip — NEVER from the passenger/center side.
  - **Windshield wipers**: Both blades must park parallel in the same sweep direction (never crossed/opposing or floating off glass).
  - **Relative vehicle scale**: Cross-traffic vehicles (full-size pickups, semis, sedans) must match realistic real-world proportions relative to the hero vehicle (block "mini/toy truck" scale errors as `P0`).
  - **Script-locked cabin props**: Every visible cabin prop (candles, moving boxes, mugs) must be authorized for that specific shot; stray unrequested candles or anachronistic boxes are `P0`.
- **Impossible vehicle parts**: Asymmetric headlights, 3 wheels on one side, steering wheel on both sides or missing.

## 3. Motion Direction & Physics (`P0`)
- Walk `F01 -> F02 -> F03 ...` in `strip.png`:
  - **Backwards driving**: Vehicle shifts toward its taillights relative to static background poles/curbs (when script calls for driving forward).
  - **Moonwalking / sliding**: Legs walk forward while background slides forward (or feet glide on pavement without stride contact).
  - **Gravity & momentum**: Dropped objects hovering, liquids flowing upward, hair/cloth blowing opposite to wind/speed direction.

## 4. Night / Day, Style Lock & Directional Lighting Integrity (`P0`)
- **Project animation style lock (`P0`)**: Every generated frame MUST match the project's locked visual rendering style (e.g., stylized 3D animated short film matching approved peer stills — reject photorealistic/live-action drift; never include `"35mm film photograph"` or `"live-action"` keywords in stylized animated prompts).
- **Night specular & daylight leak discipline**: Bright sky, sunlit building tops, or warm afternoon light bleeding into top corners (`top_left` / `top_right`) of a night shot (cross-check `lighting-audit --expected-tod night`), as well as unmotivated bright white moonlight glare / harsh specular highlights on top of dark matte traffic light housings at night.
- **Directional light source physics**: Colored practical/signal spill (e.g., green traffic light) may ONLY hit surfaces facing the light source — flag colored light coming from empty dark sky on the opposite side as `P0`.
- **Conflicting shadows**: Left-side shadows on hero and right-side shadows on background trees/cars under a single sun/streetlamp.
- **Abrupt exposure flicker**: Shot suddenly brightens from night to dusk mid-clip (`SUSPECT_LIGHTING_FLICKER_OR_SHIFT`).

## 5. Reflections & Mirrors (`P0` / `P1`)
- Rearview/side mirrors or puddles showing a sunlit sky in a night scene, or a missing/impossible reflection angle.

## 6. Anatomy & Object Integrity (`P0`)
- Extra/bent-backward joints, 3rd arm, face morphing mid-clip, held prop mutating into another object between `F03` and `F08`.

## 7. Cut-to-Cut Continuity (`P1`)
Walk every `CUT BEFORE | CUT AFTER` row in `cuts_sheet.png`:
- **180° rule / screen direction**: Subject or car moving right before cut should not suddenly travel left after cut without a neutral/turn shot.
- **State continuity**: Prop hand, wardrobe, blood/wetness, window open/closed, and headlight state match across the cut.
- **Color/TOD continuity**: Adjacent shots in the same scene share shadow hardness, color temperature, and black levels.

## 8. Salvaged Clips, Glass/Cabin Physics, Steering/Horn Geometry & Blinker Lifecycle (`P0`)
- **Zero un-audited legacy/salvaged clips (`P0`)**: EVERY clip entering an edit — including reused/salvaged clips from earlier runs — MUST pass Gate R2b (`extract-video` 8-frame strip + `read_file` visual check) before assembly.
- **Closed-glass pass-through (`P0`)**: Flag any thrown object, pizza box, hand, or prop passing *through* a closed front windshield or rolled-up side window. Open side windows are mandatory whenever objects are handed into a cabin.
- **Ghost vehicle drift / unmotivated reverse (`P0`)**: Parked/unoccupied cars must stay locked to their stop line across `F01–F08`; flag any empty vehicle creeping forward or reversing out of frame by itself.
- **Steering-wheel / horn perspective inversion (`P0`)**: From an exterior-through-windshield camera looking IN at a driver, the viewer sees the **back/top edge** of the steering wheel and the **back** of the driver's hand/forearm — NEVER the front horn pad facing out toward the windshield with the driver's exposed palm facing the camera.
- **Baked-lit static turn signals & POV cabin acoustics (`P0`)**: When script continuity calls for an active turn signal, verify the bulb genuinely cycles **DARK/OFF -> BRIGHT/ON** (not a permanently lit static orange dot), and verify interior POV cabin audio matches the **cabin the camera is inside**.
- **Style-motion cohesion (`P0`)**: Flag jerky stop-motion / claymation frame stepping on smooth stylized 3D animated clips (`08`).
