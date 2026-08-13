# BAR — measured colour

Every colour in the world comes from here. No component invents a tone.

## Which photograph is the colour bar, and why only one

Sampling all three photographs and **verifying every sample box by drawing it back onto the image** produced this:

- `bar-composition-overlook.jpg` — the water samples return `R = 0` and `R = 1`. A crushed red channel is grading, not water. **Void for colour.** Valid for form, layout, proportion, scale and the placement of vegetation.
- `bar-cliff-face.jpg` — shadowed rock faces return `B/R = 1.26–1.34`, purple-blue, and the open water returns an electric `(34, 85, 166)`. **Void for colour.** Valid for form: basal undercuts, cave mouths, the algal band at the waterline, and scrub along the plateau rim of the coast outside the cove.
- `bar-wreck.jpg` — all eight sample boxes verified on the image, all numbers physically plausible, warm and internally consistent. **This is the colour bar.**
- `bar-wreck-earlier.jpg` (2008) — **second ungraded photograph, and it corroborates the first.** Sunlit rock `B/R` **0.754** against 0.758, water `B/R` 2.290 against 2.179, dry sand (221,219,210) against (221,213,196), rust (76,64,53) and (69,50,36) inside the same dark warm range. Two independent photographs agreeing on the rock's hue make that number founded rather than a single sample. Its rock/dry-sand luminance is 0.577 against the other's 0.527, so **treat 0.53–0.58 as the target range** rather than a single value.
- `bar-cove-2007.jpg` — checked and rejected for colour: sunlit rock returns `B/R` **1.044** and shaded rock 1.179, cool, because the cove is seen at distance through aerial perspective. Valid for the cove's form and for the cliff's bedding.

## Measured values, `bar-wreck.jpg`, median of a verified box

| region | sRGB | hex | B/R | G/R | luminance |
|---|---|---|---|---|---|
| limestone, sunlit face | (124, 111, 94) | `#7c6f5e` | **0.758** | 0.895 | 112.5 |
| limestone, shaded undercut | (121, 111, 97) | `#796f61` | 0.802 | 0.917 | 112.1 |
| sand, dry | (221, 213, 196) | `#ddd5c4` | 0.887 | 0.964 | 213.5 |
| sand, wet band | (202, 197, 187) | `#cac5bb` | 0.926 | 0.975 | 197.3 |
| water, cyan shallow foreground | (106, 189, 231) | `#6abde7` | 2.179 | 1.783 | 174.4 |
| foam lace | (149, 204, 228) | `#95cce4` | 1.530 | 1.369 | 194.0 |
| hull rust, midships hold | (46, 37, 36) | `#2e2524` | 0.783 | 0.804 | 38.8 |
| hull rust, aft house | (69, 49, 44) | `#45312c` | 0.638 | 0.710 | 52.9 |

## The ratios, which survive exposure differences and are the real targets

- **limestone / dry sand luminance = 0.527.** Sunlit limestone is about half as bright as the dry sand in front of it. A wall brighter than the beach is wrong.
- **limestone is warm: B/R = 0.76.** This is the single most-violated number in the build so far — rendered walls have been reading grey-blue. Blue over red below 1.0 for every rock surface, lit or shaded.
- **shaded rock stays warm: B/R = 0.80.** Shadow on limestone does not turn it blue. Sky-lit rock still carries the stone's own hue, because bounce off adjacent pale rock and sand dominates over sky.
- **wet / dry sand luminance = 0.924, and wet is *cooler* by ratio, B/R 0.926 against 0.887.** The wet band is a subtle darkening, not a strong one. Earlier rounds targeted 0.83–0.85 from a graded photograph and built a band that reads as a hard tan stripe.
- **foam / water luminance = 1.11, and foam is *less* blue than the water it sits on**, B/R 1.53 against 2.18. Foam is not white: it is a desaturated brightening.
- **rust is dark**, luminance 39–53 out of 255, and warm, B/R 0.64–0.78. Rust reads as a dark warm mass, not as orange.

## Vegetation, from `bar-composition-overlook.jpg` at magnification

Placement and distribution only; the tones above govern colour.

- A dense dark thicket band at the foot of the wall, behind the sand.
- In front of it a **stippled zone of countable individual tufts on pale gravel**, thinning gradually into clean sand. This gradient is what makes it read as scrub rather than as paint.
- The wall **faces above the beach are bare**, carrying only isolated specks in crevices at a few percent coverage.
- No vegetated cap on the cove's own rim.
- Scrub along the plateau rim of the coast **outside** the cove is real and appears in `bar-cliff-face.jpg`.

## Method, and why it is in this file

Two rounds of colour work were spent against numbers taken from graded photographs, and one bar claim reached a builder because it was asserted from a full frame in which the region was two hundred pixels wide. Before any colour or any small feature enters a bar: crop the region, magnify it, draw the sample box back onto the image, confirm it lands where intended, and prefer a ratio to an absolute value.
