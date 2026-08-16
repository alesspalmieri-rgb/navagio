# CONVENTIONS — shared invariants

Every builder obeys these. The lead owns this file. Round 1 and 2 of the water pilot produced most of them; the geometry section is derived from `reference/bar-composition-overlook.jpg` and `reference/bar-cliff-face.jpg`, not from imagination.

## World geometry — the amphitheatre, pinned

The single failure of rounds 1 and 2 was shape: the massing came out as two convex domes around a turquoise slab, and the site read as an open bay. The photographs show something else. Match this.

- Units are metres. Sea level is exactly `y = 0`.
- The cove opens west-northwest. `−Z` points out through the mouth toward the open Ionian; `+Z` points inland toward the beach and the back wall.
- **Beach**: a crescent about 200 m along the shoreline, 40–60 m deep from waterline to the foot of the rock at its widest, tapering to nothing at both ends.
- **Back wall**: rises from the back of the beach to `y ≈ 200` over a horizontal **footprint** of 60–120 m, measured from the foot line to the deepest point of the basal recess. This figure is not the rim's own set-back: an overhanging section puts its rim closer to the beach than its recess, so reading the figure as a rim offset makes "overhanging" unreachable. The back rim's mean now runs to 208 m and its peak to 220 m, which is what "highest and continuous" costs against a nominal 200. Height above the beach is roughly equal to the beach's length. The wall is **concave in plan**, curving around the beach, and its section runs vertical to overhanging above a basal recess. Concave *in section* was the wrong word in v1 and contradicted the overhang; the overhang is what the photographs show.
- **The back rim is the highest part of the enclosure and it is continuous.** It never dips into a saddle behind the beach. In `bar-composition-overlook.jpg` no rim is visible above the sand at all — the face runs out of the top of the frame. A rim that sags over the crescent and opens a V of sky is a failure, whatever the measured metre height, because apparent height is what the bar is judged on.
- **Rock enters deep water directly on the north side and at both headland tips.** No bright shallow collar or pale shelf may hug a cliff base outside the crescent. In the photographs the north wall and the tips drop into saturated blue.
- **The talus apron is darker than the walls**, being scrub on collapsed material. An apron paler than the limestone inverts the tone relationship the photographs show.
- **South headland**: extends seaward 150–200 m, near-vertical outer face, inner face in shade for most of the morning, tip standing in deep water.
- **North wall**: meets the water directly with a basal undercut and sea caves. No beach on that side.
- **Mouth**: 200–250 m between headland tips. The open-sea horizon is visible through it.
- **Talus fan**: a vegetated apron of collapsed material at the back of the beach, greener and flatter than the walls.
- **Beach surface exists only inside the crescent.** Everywhere else rock meets water directly. A sand or shingle plane that continues around the headlands or past the mouth is a failure, and so is a beach whose seaward edge is a straight line.

### Silhouette test, v2

The v1 test asked only that rock fill the frame. That is a metric a builder satisfies by putting the camera inside a cliff, which is what happened in round 3: the `cove-basin` framing reported 59–77 % rock coverage as a pass and rendered a single pale rock face edge to edge. Coverage alone is void.

A wide framing passes only when **all** of these hold, counted in pixels and asserted in code:

- rock between **45 % and 75 %** of the frame;
- water at least **15 %**;
- sky at least **8 %** — **on framings that carry no beach only**. Round 5 proved over a 4860-point search of position, aim and fov that this clause and "no rim visible above the sand" are jointly unsatisfiable on any framing containing the crescent: the crescent's rim is the most distant part of the enclosure from every legal camera, so it always has the lowest apparent elevation, so any sky in such a frame sits over the crescent. Every passing candidate had `skyOverBeachPx ≥ 0.052`; every candidate under 0.02 failed the rock or water clause. The sky quota therefore lives on `mouth` and `deep-basin`, which carry 18–19 % of sky and no beach. Beach-bearing framings report `skyOverBeachPx` and minimise it.
- the camera at least **8 m** from any geometry, tested by raycast along the view direction and by a sphere check around the camera position;
- the rock's **rim** visible against sky in at least one wide framing, so height is readable;
- every framing contains, by pixel count, each element its name promises, asserted programmatically rather than judged.

A framing that fails any clause is not registered.

## Colour

### A tint may move a ratio inside its band — ruled 2026-08-16

The standing rule was that nothing may move a measured colour ratio beyond what a **new object** occludes. It was written to catch silent regressions and it worked. Round 32 then showed it blocking eight items — guano streaks, calcite runs, orange lichen, honeycomb weathering, rust bleeding onto the pebbles, salt-crusted patches, rust-stained stones in the hull's lee and the anchor-chain scar — all of which clear a pixel on at least one framing and cost **zero draw calls and zero triangles**, because each is an albedo term on a surface that already exists.

The rule protected the wrong thing. **It protects the band, not the number.** A tint may move a measured ratio when all three hold, each proven in the round:

- the ratio stays **inside its band** in `BAR-PALETTE.md` after the change;
- the movement is **confined to the feature's own footprint**, proven by ablating that feature alone and showing every other key returns bit-identical;
- the feature's coverage is reported per framing, so a later round can see what it cost.

A tint that takes a ratio outside its band, or that moves a key outside its own footprint, is still a regression and is still forbidden.

Every colour in the world comes from `reference/BAR-PALETTE.md`, which carries measured values from the one reference photograph whose numbers survive inspection, plus the ratios that survive exposure differences. No component invents a tone, and no component takes a colour from `bar-composition-overlook.jpg` or `bar-cliff-face.jpg` — both are graded and void for colour while remaining valid for form.

Load-bearing consequences:
- Rock is **warm at every light level**: `B/R ≤ 0.80` lit or shaded. Shadow on limestone does not turn it blue.
- Sunlit limestone is **about half the luminance of the dry sand** in front of it, ratio 0.527. A wall brighter than the beach is wrong.
- The wet sand band is a **subtle** darkening, wet/dry luminance 0.924.
- Foam is a desaturated brightening, not white, and is less blue than the water under it.

### The lit topside band, and why the excursion boat is left outside it — decided 2026-08-16, closed

`__navFleetColour` measures the excursion boat's lit topside at **217.8** (round 30) / **218.7** (round 31, same handle, its own dwell-centre clock) against the band's **214.4** ceiling — 1.6 to 2.0 % over. The kaiki sits on the line at 214.5. The other hulls are inside. **The decision is to leave it, and this section exists so a later round does not reopen it.**

The reasoning, in the order it binds:

- **The only lever left is `FGAIN`, and `FGAIN` is a contract.** Round 30 measured three others — the topside albedo, the specular term and the env-map gain — and reverted all three, because each moved a hull that was already in band or moved a surface that is not a hull. What remains is the **1.40 π conversion**, which the *Hand-written shaders* section above makes a shared shading convention: the cliff, the wreck and the Wallys all run through it and all currently sit inside their own bands. Pulling 2 % off one hull by moving `FGAIN` moves every one of them by 2 %, which trades one reading outside a band for four inside one moved toward its edge. **Do not touch `FGAIN` for this.**
- **The band is thinner evidence than the reading it is failing.** `BAR-PALETTE.md`'s 191.8–214.4 comes from **three boxes on one photograph**. Three samples of one exposure of one hull, in one light, is not a distribution: it has no width to speak of, and 214.4 is the largest of three numbers rather than a ceiling anybody measured. A rendered hull 1.6 % above the largest of three samples is inside the sampling error of the band, and treating it as a defect gives the band an authority its own construction does not support.
- **The failure mode of "fix it anyway" is worse than the failure.** Every remaining route to −2 % on this one hull is a per-object exception: a hull-specific albedo, a hull-specific gain, or a clamp. All three make the fleet's shading stop being one model, and the project has already paid for that once — the round-8 finding that a captured frame did not come from the code under test cost two rounds precisely because a measurement and the thing it measured had drifted apart.

What a later round may legitimately do: **widen the evidence, not the shading**. If more measured topsides can be recovered from the reference set, re-derive the band from them and re-read the hulls against it. Until then this reading is recorded as **known, measured and accepted**, and a report that lists it as an open defect is re-litigating a closed decision.

## Light
### Afternoon, sun in the west — decided 2026-08-13, and it supersedes the brief

`BRIEF.md` specifies late morning with the sun in the SSE. That is **geometrically incompatible with the reference photographs** and is overridden on time of day only; the brief's weather, mood and staging stand.

The cove opens WNW, so the inner face of the back wall points seaward, WNW. A SSE sun can never light it: measured at azimuth 152° / altitude 66°, the back wall above the apron rendered at luminance **48.2** against dry sand at **221.0**, while in `bar-wreck-earlier.jpg` and `bar-wreck.jpg` that same wall is brilliant white. Every reference photograph is an **afternoon** photograph. The hero object was reading as a dark hull against a dark wall, and no component could fix that from inside its own scope.

- Sun **azimuth 265°, altitude 45°**; direction to sun `(−0.3265, +0.7071, −0.6272)`. Measured `N·L`: back wall inner face **0.582** over 37,743 m², wreck seaward plating **0.522** over 71.6 m².

  The requirement is what binds — `N·L ≥ 0.5` on both surfaces — and "azimuth WSW" was a compass guess that **contradicts it**. The wreck's seaward plating faces bearing 304°, so at altitude 45° it admits azimuths 259°–349° only; the worked vector `(−0.5, +0.71, −0.5)` is azimuth 247.5° and measures 0.367 on the wreck. 45° is also the wreck's ceiling: at 46.5° its plating falls to 0.489.
- **Shadows fall inland and toward the north**, bearing 85°, one metre of shadow per metre of height. The direction was right and the inference from it was wrong: the caster stands at the cove's **southern** edge, so the shadow covers the southern third of the crescent — measured, fully shaded over `x ∈ [−108, −74.5]`, 34 m of the 196.3 m shoreline — and the **northern** part is what stays fully lit. Beach lit fraction **0.859**. The south headland's inner face reads `fracLit` 0.052, in shade as required.
- **"Brilliant white" is a description, and the ratio is the measurement.** The reference wall looks brilliant beside darker surroundings and measures at about half the dry sand's luminance. Where the two disagree the ratio wins: the wall lands at **0.570** of the dry sand, mid grey-tan. Delete the word white from any future reading of this section.
- Faces that now live on sky and bounce are the ones pointing inland, ESE — the outer sides of the back wall and the headlands' landward flanks.
- Two v1 claims were geometrically impossible even for the old SSE sun and stay withdrawn: that the eastern inner wall is lit, and that the shadow wedge falls on the *southern* part of the beach.
- Every colour ratio in `BAR-PALETTE.md` must be re-measured in this light. Sun visibility marching, bounce fills and the shadow bake were all tuned for SSE and are expected to need rebalancing, not deletion.

## Single-owner rules
- `WaterSurface` owns the sea surface mesh, its shader and all surface uniforms.
- `Renderer` owns tone mapping, exposure, output colour space and DPR clamping.
- `SkyLight` owns sun and ambient position, intensity and colour.
- `SeaFloor` owns the submerged bed geometry and material.
- `Cliffs` owns all rock above and below water, and the beach surface.
- Layer membership is declared in this file, not owned by the component. See below.

## Reflection layer — lights included
`__navReflectLayer = 2`. Everything the reflection needs joins layer 2, **lights included**: `sun.layers.enable(2)` and `hemi.layers.enable(2)`.

Three tests `object.layers.test(camera.layers)` in `projectObject` for lights exactly as for meshes, so a camera restricted to layer 2 collects no lights and every lit material in that pass renders **black**. In round 1 this was the cause of both the black shore-foam band and the missing deep-water reflection.

**The cliff stays on layer 2.** Round 3 measured that flat Schlick still runs at 30–60 % on grazing views of the basin, so the wall image survives the revert, and asked whether to drop the cliff from the reflection. Lead decision: keep it. At grazing incidence a real water surface does reflect the wall, and removing it trades one wrong answer for another. The requirement is that the reflection be **broken by surface roughness** so it never resolves as a smooth mirror, and that the water's own body colour dominate at every view steeper than grazing. `bar-cliff-face.jpg` shows deep water with chop under a 200 m wall carrying no coherent wall image — broken, not absent.

## Hand-written shaders
- Every hand-written fragment shader includes `<tonemapping_fragment>` and `<colorspace_fragment>`. Three injects no output transform into a custom `ShaderMaterial`, so without them the shader writes linear radiance into an sRGB buffer, everything above 1.0 clips flat and exposure has no effect. Verified in round 2: inside render targets the two includes are a correct linear no-op, and adding a manual decode instead darkens dark reflections about threefold.
- Hand-written shading that starts from irradiance omits the `1/π` diffuse factor. Scene lights feeding three's built-in materials need a ~π factor to match. Declare which convention a component uses.

## Rendering
- One `WebGLRenderer`. `setPixelRatio(Math.min(devicePixelRatio, 2))`.
- ACES filmic tone mapping, `SRGBColorSpace` output, exposure set once in `Renderer`.
- Everything procedural. No external assets, no network textures. The reference photographs never enter the page.
- Import map pins `three` and `three/addons/` to one version; imports go only through those names.
- Repeated geometry goes through `InstancedMesh`.

## Performance budget

- **The gate is frame cost, and fps is a smoke test.** Round 14 established that this host swings the *same build* between 15 and 37 ms as a screen-sharing agent at ~50 % CPU comes and goes, and that in a quiet window the build the lead had just measured at 40 fps read **60 / 58 / 60 / 61**. A bare fps number with no stated condition is not evidence: the lead inserted a whole round on one.
- Quote frame cost from a **bracketed A–B–A run on one tab**, and state the bracket's own drift. Round 14's brackets drifted 0.05–8.1 %, so a claimed saving under 8 % needs the bracket to prove it.
- Because fps is vsync-quantised it is a step function of cost: a framing sitting *on* the 16.7 ms line flips between 60 and 30 with the host's mood. `mouth` and `yacht-large` sit there.
- Target: **≤ 16.7 ms per frame at 1440×841** measured that way. Zero console errors and zero shader warnings.
- Current state to protect: **11 draw calls, 462,654 triangles**.
- Two costs that are not what they look like, both measured on this build: rasterising the cliff's 18,038 triangles and its stock material shading are **≤ 0.1 ms each**, so 100 % of the cliff's cost is the injected field; and the injected block **present but never executed** costs 4.79 ms on `back-wall`, which is static register footprint and occupancy rather than work, so shaving operations cannot reach it.
- Levers measured and found not to pay: a real depth prepass returns 0.06–0.58 ms because Apple's tile-based hidden-surface removal already does it; sharing hash stages across octaves saves three multiplies and costs three adds; the water's caustics and bed march are already gated.

## Camera and capture
- **The clamp must not relocate any registered preset.** Current value `maxPolarAngle = 2.95`. The v1 wording `≥ π/2` was the wrong invariant: `1.70` is only 0.13 rad past π/2 and still silently relocated any framing that looks up a 200 m wall, which is most of them. Every preset asserts the position it actually reached.
- `__navPreset(name)` resolves only when the move has finished, and every preset verifies the position it reached. **It is unusable inside a builder**: the browser pane suspends `requestAnimationFrame` whenever it is not front-most, the tween never advances, and every awaited call times out. A synchronous `__navPresetNow(name)` that writes the camera and returns must exist beside it, and every measurement handle must drive its own render rather than waiting for the loop.
- Every component registers its own **close-up** presets. Wide presets do not show what a bar asks about.
- **Capture audit, mandatory.** Before each screenshot, read a fixed set of canvas pixels **in the same task as the draw**, then read the same coordinates from the PNG. A nonzero difference on static surfaces invalidates the capture and the round. Use static surfaces only: water and foam move between the readback and the screenshot.

  **Select the static points empirically, never by assumption.** Read a grid twice, a second or more apart, and keep only the points whose value is identical in both. On the `yacht-large` framing 48 of 54 grid points were static and six were not — water and swinging hulls — and an audit on hand-picked points returned a total difference of 279 across fifteen channels, which looks exactly like a broken capture and was a broken sampling method. On the same frame, twelve empirically-static points returned zero.

  The robust way to take the reading is to **wrap `renderer.render`** so it happens immediately after the draw call. A `requestAnimationFrame` registered from outside the loop is ordering-dependent and can return all zeros: an app that re-registers at the end of its own callback will always run before a later registration, so the read lands on the already-presented buffer. It happened to work from the lead's console and returned all black inside a builder. Wrap the render.

  Round 8 established that the canvas-to-PNG transform is the **identity**: 96 rectangles spanning luminance 25–200, maximum deviation 0.005 of one 8-bit level. It also established that `runs/round-07-lead/back-wall.png` has a frame mean of (133.1, 140.8, 139.6) while the same commit renders that framing at (83.0, 83.1, 71.6) — mean absolute difference 62.7 across the frame, warm rendered as cool. The captured frames of at least one round did not come from the code under test, and the blind critic's colour verdicts for those rounds are void. Structural verdicts are unaffected, because geometry does not move with render state. Without this audit the failure is silent, and it cost this project two rounds of colour work.
- A component with time-varying behaviour is judged on three frames at least three seconds apart, and must stay representative at that sampling. A phenomenon that occupies under 5 % of its own cycle will be missed and will be scored as absent.
- `window.__nav = { fps, drawCalls, triangles, ready }`, `ready` true only after 60 rendered frames.
- **Three handles the measurement path needs and did not have**, each found by a builder losing time to its absence:
  - `__navSize(w, h)` — or an `onResize` that falls back to 1440×841. A hidden pane reports `innerWidth` 0, so the drawing buffer is **0×0** and every handle silently measures an empty frame.

    **A synthetic resize after load is not sufficient, and this is a live trap.** `onResize()` sets `camera.aspect = 0/0 = NaN`, and the yachts' env map is baked **once at build time** through `renderReflection()`, which copies the main camera's aspect into the mirror camera. A build that loads in a hidden pane therefore bakes its cube through a broken target, and **every hull colour reading in that session is void**. Proven on unchanged code: 27 keys differ between a 0-width load and a 1440×841 load, all of them hull colour, while the other 596 are identical and two consecutive calls on one load are bit-identical. **The pane must be sized before the module builds.**
  - `__navTick(dt)` — the render loop cannot be driven from a builder at all: `requestAnimationFrame` stays suspended even with the pane visible. Round 16 verified the fly loop end-to-end on **7 frames** it got by luck from a screenshot call.
  - a `reason` field on `clearanceOf`. Its `inside` flag conflates four causes and one is radius-dependent: `bedClearance` returns −1 when the bed is above the camera anywhere within `cap`, so a legal camera 1.2 m off the bottom of a bowl reads `inside: true` at cap 12 and a valid clearance at cap 3.6. Reading `insideRock` alone today needs the discriminator `inside && cliff === 0 && bed === 0`.
- **Close every browser tab you open.** Round 16's absolute frame costs are void because six tabs were live on the same origin, adding roughly 20 ms to every frame; the framing search took 106–111 s against 8.4 s. Only same-window references transferred, and only as ordering.
- Debug handles `__navWater`, `__navCamera`, `__navControls`, `__navScene`, `__navRenderer`, `__navFloor` are the lead's capture path. No builder removes them. In round 1 they were the only way to establish that the foam band existed and was rendering black.

## Builder reporting
A builder reports as verified only what a machine verifies: frame rate, draw calls, console output, instrumentation state, preset positions. Appearance is never a builder's claim — in round 1 a builder reported a working foam band that was rendering black on screen.
