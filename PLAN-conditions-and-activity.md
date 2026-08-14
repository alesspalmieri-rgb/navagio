# PLAN — Conditions and Activity controls

Scheduled, not built. Both are in `BRIEF.md` already and were never scheduled; this file pins the decisions so the eventual gap is short.

## Sequencing

Wreck → **FlyCamera** → **Conditions** → **Activity** → rain, if wanted, as its own round.

---

## FlyCamera — free movement along every axis

Requested directly, and it goes beyond `BRIEF.md`, which asks only for orbit, pan and zoom with a reset. It is worth the addition: a cove this size is a place to move through.

### What it is
A fly camera alongside the existing orbit camera, not replacing it. Keyboard for translation in view space — forward, back, left, right — plus a dedicated pair for up and down, a speed modifier, and mouse-look on drag. The twelve framings stay: they set the camera, and the first input hands control to the pilot. Escape or a reset returns to `cove-basin`.

### Two things it collides with in this build, and the decisions

**The `held` latch.** Round 8 replaced preset *asserting* with *holding*: a latch re-asserts the framing after every `controls.update()` and releases only on a genuine `pointerdown`, `wheel`, `touchstart` or `keydown`. Fly input is keydown and pointerdown, so it releases the latch by construction. Verify it rather than assume it.

**`maxPolarAngle = 2.95`.** A fly camera has no spherical target, so the clamp does not apply to it; it must still apply when control returns to orbit. Do not remove it.

### Collision — decided, not asked
- **Rock and hulls: soft collision.** Push the camera out along the surface normal rather than stopping it dead. The primitives already exist and are used by the framing search: `insideRock()` analytic, exact point-to-triangle distance over the 13,878 cliff triangles, a bed-height disc, and `viewClearance` with sphere checks inflated by each yacht's swing reach. Reuse them; do not write new ones.
- **The water surface: free passage.** Going under is the point — `BRIEF.md` asks for an underwater-through-surface view as one of its named camera positions.
- **The seabed: soft collision**, same treatment as rock.

### The consequence that must be stated before the round starts
**Going below the surface will look wrong, and that is not a bug in the fly camera.** The water shader is written for viewing from above: it computes a refracted view ray into the bed, a bed-coupled scattering term and a Fresnel mix toward a sky reflection. Seen from below there is no sky above the surface, the attenuation runs the wrong way, and nothing renders the volume between the camera and the surface. A true underwater camera needs the surface shaded from beneath, in-scattering along the view ray, no sky, and caustics on the bed seen without the surface between. **That is its own round**, and until it exists the fly camera should either be soft-limited a little above `y = 0` or allowed under with the defect declared.

Decision: **allow it under, and log the defect**, because the alternative hides a capability the brief asks for behind a fence.

### Performance
Flying close to a wall is the worst case for the cliff field, and round 14 measured that the injected block is **100 %** of the cliff's cost — 4.00 of 5.39 ms on `back-wall`, 11.5 of 18.3 on `yacht-large`, with 4.79 ms of it being static register footprint that no amount of shaving reaches. A camera two metres from rock that fills the frame has never been measured. Measure it, bracketed A–B–A, and if it breaks the 16.7 ms gate then distance-based level of detail on the field is the lever, not cutting quality at range.

### What a critic can and cannot judge here
Nothing photographic. This is a control, so its verifiers are behavioural and numeric: every axis reachable, no axis inverted, the latch released on first input, the clamp intact on return to orbit, no camera position that penetrates rock or a hull, and the frame cost at the worst case.

Conditions comes first because Activity's fleet has to weathervane to whatever wind Conditions produces, and building the fleet against a fixed wind would mean rebuilding it.

---

## Conditions

### Wind — cheap, and the coupling is the point
The water already carries swell components with direction and a chop field with rotating directions. Expose amplitude and direction as uniforms and re-derive the swell's entry bearing at the mouth. Every anchored vessel weathervanes: bow to wind, and the yaw wander's amplitude scales with wind. A fleet all lying the same way is itself a strong realism cue, and it is free once the coupling exists.

### Time of day — feasible, needs a re-bake
The water follows for free: round 9 verified that caustic focusing, glitter and the specular band all read `uSunDir` and track it. The rock does not. Sun visibility is a per-vertex attribute marched at build time, and the `y = 0` shadow field is a texture marched against the cliff-top silhouette hull. Both must be re-baked on slider release, never per frame. Measured bake cost **493 ms**; the 8.4 s framing placement is not involved in a light change.

**The cost that must be stated in the UI's own terms.** The whole palette was solved *for* azimuth 265° / altitude 45°. Round 9 had to re-solve the limestone albedo, the apron, the wreck's albedos and the wet-sand multiplier just to move the sun once. So the measured ratios hold **exactly at one hour only**.

Decision: keep the reference hour as the default and let other hours be physically derived and unverified. The alternative — driving albedos and exposure from the sun angle — is more work and still unverifiable, because we have photographs of one hour.

### Weather
- **Cloud cover** is cheap: the ratio of sun irradiance to sky irradiance, softer shadows, less saturation, more haze. The water reacts on its own, because caustics and glitter are computed from the sun terms and die as the sun is veiled. Nothing needs to switch them off.
- **Rain** is its own round: particles, impact rings on the surface, wetted surfaces with changed reflectance, reduced visibility. The brief's "an hour after a summer squall" makes a wet aftermath coherent with the world.

### Also in the brief's control list
Water clarity and caustic strength, swell height, tide depth. Tide moves the waterline, which moves the beach's depth, the swash band and every anchored vessel's depth under the keel — check it against the shelf's 4.4–5.9 m.

---

## Activity

### What the slider does
From **zero** to a crowded cove, with boats of several sizes. `BRIEF.md` states the constraint and it governs: *"The activity slider controls how many journeys occur, not whether the world is alive; never populate the basin with unmoving boats, swimmer blobs or identical looped fish."* Density adds **journeys**, not parked ornaments.

**Zero must be a real state**, and it is probably the most beautiful one: an empty cove with the wreck, no orphaned rodes, no residual wakes, nothing left behind.

### The fleet's bar
`bar-composition-overlook.jpg` shows the actual fleet, and it is **white fibreglass excursion boats, RIBs and small tenders** — not varnished teak caiques, which was an error in the original brief and is already corrected. Crop and magnify that photograph before building, and take colour from a verified box: the palette's method applies, and the overlook is void for colour, so hull whites must come from `bar-wreck.jpg`'s sand-and-foam range or from a second ungraded photograph found for the purpose.

### Constraints the fleet inherits
- The shelf is 4.4–5.9 m deep. Small boats anchor in close; nothing anchors over the rockfall exclusion under the cliff base; hulls must not intersect each other or the wreck's landing.
- All anchored hulls weathervane to the Conditions wind, together.
- Instanced: one `InstancedMesh` per hull type with shared fittings. Draw calls today are **9**; a fleet that costs more than two or three is wrong.
- LOD: at full density most hulls are 50–200 m out and small in frame.

### The staging limit, and it is a decision not an oversight
Real Navagio in season is a boat queue, and `BRIEF.md` forbids exactly that: *"do not turn this into the peak-season boat queue or a beach-club scene."* So the slider's maximum stops **below** real-life crowding. The photographs win on form and the brief wins on staging, and this is staging.

### The Wally toggle
Separate from the density slider, as requested. The two Wallys are named hero craft with their own bar (`BAR-YACHTS.md`) and their own fidelity; the density fleet is generic and instanced. The toggle adds and removes them without touching the fleet, and at density zero with the toggle on the cove holds the wreck and two Wallys and nothing else.

---

## What the loop cannot judge

Blind critics compare against photographs, and the photographs are of **one hour and one weather**. Every state away from the default has no bar. The loop verifies the default configuration; the rest is physically derived and unverified. Do not ask a critic to judge a sunset — it will answer about a mid-afternoon.
