# BAR — the fleet, the boats that are not Wallys

## Why this file exists

Requested directly: the non-Wally boats must be **much better built and of several distinct types**. Today there are three fleet hulls at **1,060–1,424 triangles** each plus two small craft, against **8,794** for the wreck and **11,962** for the two Wallys. They read as silhouettes with fittings, and they are the weakest objects in the cove.

## The bar, and its one hard limit

`reference/bar-composition-overlook.jpg` is the only photograph that shows the actual fleet at this cove. **Crop and magnify it before asserting anything** — the lead's own first reading of this photograph, made from the full frame, was wrong about the vessel types, and three of eight sample boxes taken the same way landed off their named surface.

That photograph is **void for colour** — its water returns a crushed red channel. Hull whites and every other tone come from `bar-wreck.jpg` and `bar-wreck-earlier.jpg`, the two ungraded photographs, exactly as `BAR-PALETTE.md` prescribes. The fleet's current white was solved that way and is in band; keep the method.

## What the photograph is to settle

The lead recorded early that the real vessels are *"white fibreglass excursion boats, RIBs and small tenders, not varnished teak caiques"*, correcting the brief. **Verify that at magnification rather than inheriting it.** Both are plausible at this cove: converted wooden *kaikia* work the Ionian tourist trade alongside white GRP day boats. Count what is actually there, by type, and let the count drive the roster.

## Types the roster should carry

Several genuinely distinct hulls, not one hull at three scales. What the site supports:

- **Excursion boat**, 12–16 m: open deck, rows of bench seats, a long sunshade on posts, a wheelhouse forward, a boarding gate in the rail, a liferaft canister, tyres or fenders over the side.
- **Traditional kaiki**, 8–14 m, if the photograph shows one: full-bodied wooden hull with a curved stem, painted topsides over a boot-top, a small deckhouse aft, a mast used as a derrick.
- **Hard-top motor cruiser**, 10–14 m: flybridge or hard top, raked windscreen, side decks, a bathing platform aft.
- **Large RIB**, 7–9 m: tubes with rubbing strakes and D-rings, centre console, A-frame, jockey seats, a big outboard or two.
- **Small runabout / tender**, 5–7 m: open, console or tiller, single outboard, a boarding ladder.

## What "much better built" means, concretely

Each hull carries the things the eye reads at 30–80 m, which is where these boats sit from the registered framings:

- a real sheer line and hull flare, a chine or a turn of bilge, a rubbing strake;
- topsides with a boot-top and an antifouling band below it;
- guardrails on stanchions, cleats, fenders hanging over the side;
- a windscreen with a frame, a canopy with visible posts and a slack in the canvas;
- seating, a boarding ladder, a helm position with a wheel;
- an outboard with a leg, a cowling and a trim angle, or an exhaust for an inboard;
- a name on the transom and a Greek ensign, at the scale the framings resolve.

Anything that resolves at under a pixel from every registered framing is not worth a triangle — round 7 declined face specks on exactly that arithmetic and round 15 reversed a similar decline once the numbers said otherwise. **Compute the pixels-per-metre at the framings that actually see each boat and let that decide.**

## Constraints

- **Instanced, and shared.** The whole fleet costs 3 draw calls today. A roster of five or six types must not cost more than five, and a type with two instances must not cost two calls.
- Triangles: the wreck is 8,794 and carries the frame at close range. A fleet hull seen at 30–80 m earns **2,000–5,000**, not 1,060 and not 12,000.
- Every existing invariant holds: the anchoring depths on the 4.4–5.9 m shelf, the 40 m rockfall exclusion, the swept-hull clearance that round 26 found a kayak violating while its centreline passed, the journey machinery, the weathervaning, and the wake gate at 0.35 m/s.
- Speeds stay in the band round 28 set: **9–11 knots** cruising for an excursion boat, under that for a tender.

## Verification

Pixels per metre at the framings that see each boat, a pixel count per type with the mesh hidden and shown, the roster's own clearance sweep re-run, and the draw-call and triangle cost per type. No blind image critique is possible against a photograph this small — judge the roster against the count in the photograph and the fidelity against the pixels-per-metre arithmetic.
