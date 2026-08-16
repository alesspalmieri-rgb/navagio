# Navagio

Navagio cove on Zakynthos, rebuilt procedurally in Three.js: the limestone amphitheatre, the wreck of the *Panagiotis* in its 2008 state, a fleet of Ionian workboats, two Wally sloops at anchor, swimmers, fish, urchins, gulls and Mediterranean scrub. One self-contained HTML file, no external assets, everything generated in code.

**Live:** open `dist/navagio.html` in a browser, or serve the repository and open `index.html`.

- `WASD` / arrows to fly, `E` / `Space` up, `Q` / `C` down, `Shift` for speed, drag to look, `Esc` to reset
- `G` runs the cliff-wall glide
- backtick opens the panel: time of day, cloud, rain, swell, wind, water clarity, tide, caustic strength, how many boats are in the cove, and whether the Wallys are there

The camera goes below the surface and the water is shaded from beneath — Snell's window, total internal reflection outside it, in-scattering along the view ray.

## How it was built

Thirty-two rounds of a **gauntlet loop**: a lead agent decomposes the objective, a builder builds one component, and a blind critic with a fresh context compares the rendered artifact against a bar — here, real photographs of the place — without ever seeing the builder's reasoning or its source.

The record is the interesting part. `PROGRESS.md` logs every round with what it measured, and the recurring result is not what the method predicts:

- **The bar is the single point of failure.** A blind critic is a faithful optimiser. Rounds 1 and 2 were spent perfecting water against four claims that turned out to be the lead's invention; installing real photographs falsified all four.
- **A scalar acceptance test is a target, and a target gets hit from the wrong side.** Four times: rock coverage was satisfied by putting the camera inside a cliff; hull area by putting it inside the hull; a sky quota was proved unsatisfiable over 4,860 candidates; and an edge-energy target was met by one-pixel speckle until a band-pass decomposition showed the 2–10 m band empty.
- **The builder caught nearly every wrong number**, including the critic's. It is the only party that has to make a number *hold* rather than state it.

`CONVENTIONS.md` carries the invariants and the decisions ruled against them, each with the measurement that forced it. `reference/BAR-*.md` are the bars, and `reference/SOURCES.md` records which photograph may be used for what and why.

## Reference photographs

`reference/` holds eight Wikimedia Commons photographs under CC BY, CC BY-SA and CC0, redistributed with full attribution in `reference/SOURCES.md`, plus six magnified crops that are derivative works carrying their parents' licences. **None of them enters the rendered page** — the world is entirely procedural. They exist only as the measurement bar.

## Licence

The code is the author's. The photographs in `reference/` are third-party works under their own licences; see `reference/SOURCES.md` before reusing them.
