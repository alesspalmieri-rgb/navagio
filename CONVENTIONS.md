# CONVENTIONS — shared invariants

Every builder must respect these. The lead owns this file and appends to it whenever a round exposes a shared assumption.

## World
- Units are metres. Sea level is exactly `y = 0`.
- The cove opens to the west-northwest. `-Z` points out through the mouth toward the open Ionian; `+Z` points inland toward the shingle berm and the back wall.
- Cove basin footprint is roughly 240 m across at the mouth and 200 m deep. Cliff rim reaches `y ≈ 200`.
- The shingle berm meets the water in a steep bank between `z = +120` and `z = +135`.
- Sun is high in the south-southeast at late morning. The inner (northern and eastern) walls are lit; a cliff shadow wedge still lies over the southern shingle and near water.

## Single-owner rules
- `WaterSurface` owns the sea surface mesh, its shader and all surface uniforms. No other component writes to them.
- `Renderer` owns tone mapping, exposure, output colour space and DPR clamping. No other component changes them.
- `SkyLight` owns the sun position, ambient/hemisphere light and fog. Anyone needing a different look asks the lead to change it here.
- `SeaFloor` owns the submerged bed geometry and its material.

## Rendering
- One `WebGLRenderer`. `setPixelRatio(Math.min(devicePixelRatio, 2))`.
- ACES filmic tone mapping, `SRGBColorSpace` output, exposure set once in `Renderer`.
- Everything procedural. No external assets, no textures loaded over the network.
- Import map pins `three` and `three/addons/` to one version; imports go only through those names.

## Performance budget
- 60 fps at 1440x900 on an M-series laptop, measured over 5 s after the scene settles.
- Zero console errors and zero shader warnings on load.
- Repeated geometry goes through `InstancedMesh`.

## Instrumentation the loop depends on
- `window.__nav` must expose `{ fps, drawCalls, triangles, ready }`.
- `ready` flips to `true` only after the first 60 frames have rendered, so the capture step never photographs an unsettled scene.
- `window.__navPreset(name)` moves the camera to a named preset and resolves when the move has finished.
