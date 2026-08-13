# PLAN — Conditions and Activity controls

Scheduled, not built. Both are in `BRIEF.md` already and were never scheduled; this file pins the decisions so the eventual gap is short.

## Sequencing

Yachts → cliff polish → **Conditions** → **Activity** → rain, if wanted, as its own round.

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
