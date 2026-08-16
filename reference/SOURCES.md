# Reference photographs — provenance and licences

Every photograph in this directory comes from Wikimedia Commons and is redistributed here under its own licence. Nothing in `reference/` enters the rendered page: the world is entirely procedural and the published build loads no external asset. These images exist only as the measurement bar the build is judged against.

## The photographs

| file | subject | author | licence | source |
|---|---|---|---|---|
| `bar-composition-overlook.jpg` | the whole cove from the cliff top | dronepicr | CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:Panagiotis_Schiffswrack_am_Navagio_Strand_(44652900570).jpg) |
| `bar-wreck.jpg` | the wreck, recent state, from the water | Badgernet | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Navagio_Beach_Shipwreck.JPG) |
| `bar-wreck-earlier.jpg` | the wreck in **2008**, the state the model is built to | Eri.papa | CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Nauagio2008.jpg) |
| `bar-water-shore.jpg` | the water from the beach | not stated on the file page | CC BY 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Navagiowaters.JPG) |
| `bar-cliff-face.jpg` | the cliff north of the cove, base and caves | Mickey Løgitmark | CC BY 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Cliffs_to_the_north_of_Shipwreck_bay_-_panoramio.jpg) |
| `bar-cove-2007.jpg` | the cove from the sea, 2007 | Adam Wernström | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Shipwreck_Beach_Zakynthos_2007_by_BigAdam.jpg) |
| `bar-wally-esense.jpg` | *Esense*, a Wally sloop — the yachts' design-language bar | Jordiferrer | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Port_of_Barcelona_-_Esence_(ship,_2006)_03.JPG) |
| `bar-wally-esense-2.jpg` | *Esense*, rig and spars | Jordiferrer | CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Port_of_Barcelona_-_Esence_(ship,_2006)_01.JPG) |

## The crops in `crops/`

Each is a magnified rectangle of one photograph above, made because a characteristic asserted from a full frame is a guess — the lead's own readings were wrong three times when taken that way. They are **derivative works** and carry their parent's licence, share-alike included.

| crop | parent | author, licence |
|---|---|---|
| `bar-backbeach-vegetation.png` | `bar-composition-overlook.jpg` | dronepicr, CC BY 2.0 |
| `bar-wallface-bare.png` | `bar-composition-overlook.jpg` | dronepicr, CC BY 2.0 |
| `bar-cliff-base-caves.png` | `bar-cliff-face.jpg` | Mickey Løgitmark, CC BY 3.0 |
| `bar-cliff-wall-2008.png` | `bar-wreck-earlier.jpg` | Eri.papa, CC BY-SA 4.0 |
| `bar-cliff-wall-recent.png` | `bar-wreck.jpg` | Badgernet, CC BY-SA 3.0 |
| `bar-shore-edge.png` | `bar-wreck.jpg` | Badgernet, CC BY-SA 3.0 |

## Which photographs may be used for what

Settled by measurement, and binding on every component:

- **Colour comes only from `bar-wreck.jpg` and `bar-wreck-earlier.jpg`.** Both are ungraded and they corroborate each other closely — sunlit rock `B/R` 0.758 against 0.754, water 2.179 against 2.290, dry sand (221,213,196) against (221,219,210).
- **`bar-composition-overlook.jpg` and `bar-cliff-face.jpg` are void for colour.** The first returns a crushed red channel on water; the second returns purple-blue shadows on rock. Both remain valid for form, layout, proportion, scale and the placement of vegetation.
- **`bar-cove-2007.jpg` is void for colour** — sunlit rock returns `B/R` 1.044, cool, because the cove is seen at distance through aerial perspective. Valid for the cove's form and the cliff's bedding.

The measured values themselves live in `BAR-PALETTE.md`.

## The working pool

The download also produced a larger pool of candidates that were inspected and not used. It is not tracked in this repository — only the eight photographs above and their crops ship, because those are the ones the build actually measures against.
