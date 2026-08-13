# BAR — the cliff's surface

## Bars

- **Form**: `bar-cliff-face.jpg` for the base — undercuts, cave mouths, the algal band — and for vertical gullies and bedding. `bar-cove-2007.jpg` for bedding at distance. `bar-composition-overlook.jpg` for the walls' plan and for rockfall.
- **Texture and colour at close range**: `bar-wreck-earlier.jpg`. Its wall behind the hull is the surface a viewer sees from `wreck-side` and `back-wall`.
- Magnified crops: `crops/bar-cliff-wall-2008.png`, `crops/bar-cliff-base-caves.png`, `crops/bar-cliff-wall-recent.png`.

## The measured target, and it is the whole point

Luminance statistics over the crops above — standard deviation, and **local edge energy**, the mean of `|∂L/∂x| + |∂L/∂y|` halved:

| crop | sd | **edge** | mean |
|---|---|---|---|
| bar, 2008 wall behind the hull | 22.4 | **11.22** | 127.7 |
| bar, cliff base with caves | 46.1 | **14.34** | 133.4 |
| bar, recent wall, softer photograph | 18.8 | **4.84** | 104.5 |
| ours, `cove-basin` wall | 15.6 | **0.42** | 126.3 |
| ours, `wreck-side` wall | 20.0 | **0.36** | 124.3 |

Our tonal **spread** is nearly in range and our mean luminance is within four levels of the bar. The defect is entirely at small scale: **local edge energy is 25 to 30 times too low.** The rock carries broad bands and no surface.

**Target: edge ≥ 4.8 at the same mean luminance and an sd no higher than 30.** Reaching 11 on the framings that see the wall close — `wreck-side`, `back-wall` — is the goal. Report the measured triple for every framing that contains rock.

An sd that climbs far past 30 while edge stays low means broad blotching, which is the wrong answer. Edge is the number that matters.

## Form, from the photographs

- **Bedding**: near-horizontal strata, visible as tonal banding and as small ledges and recesses, subordinate to the massive faces.
- **Vertical gullies and fluting**: solution runnels down the faces, the dominant read at middle distance, cutting across the bedding.
- **Basal undercut and cave mouths** on the north wall, with the recess dark and its floor at or below the waterline.
- **Algal band** at the waterline: a narrow greenish-teal stain on the rock where it meets the water.
- **Ochre and grey staining** in patches on the upper faces, warm, following drainage lines.
- **Rockfall**: pale fresh scars on the faces, and angular talus at the corners where it reaches the water.
- **Isolated shrub specks** in crevices at a few percent coverage. Never a band, never a rim cap. Deliberately unbuilt in round 7 because a 1 m shrub at 150–300 m is sub-pixel and can only alias — build them only where a registered framing resolves them.

## What detail must not break

Every one of these is measured and currently passing. Adding surface contrast is the classic way to lose them.

- Rock `B/R` ≤ 0.80 lit and shaded; sunlit limestone at 0.53–0.58 of dry sand.
- No upward-facing sunlit ledge: base-zone widest upward-facing surface **0 m** at all eight stations, wall step 2.20–3.27 m at 72.5–75.5°. A bedding ledge is an upward-facing surface — this is the trap.
- Collar band max 3.25 m, mean 1.32 m.
- Rim continuity: local minimum 3.96 m, apparent dip 2.23°.
- `wallOverBeach` 0.873 at `cove-basin`, `skyOverBeachPx` 0.0597.
- 10/10 framings registered, drift 0.0000 m.
- 9 draw calls, 440,986 triangles, 60 fps at 1440×841 with focus, zero console errors.

## Method

Crop, magnify and draw the sample box back onto the image before asserting anything, and prefer a ratio or a statistic to an adjective. Measure colour in the same task as the draw by wrapping `renderer.render`, and cross-check against a written PNG on static surfaces.
