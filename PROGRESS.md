# PROGRESS — pilota acqua, 3 round

Componente unico: `WaterSurface`. Barra: `reference/BAR-water.md` (scritta, sostitutiva).

## Round 01

**Build** — builder agent, 78 min, 418k token, 222 tool call. Tecnica: griglia 1.22 m + skirt a 20 km con anello 0 condiviso; 4 componenti di swell con inversione esplicita della relazione di dispersione, shoaling per flusso di energia, rifrazione sul gradiente del fondo; normale ricostruita analiticamente per pixel + 7 bande di ripple filtrate per footprint; batimetria analitica unica bakeata in 2 texture RGBA16F; colore per raggio rifratto con bisezione sul fondo (9-11 tap), termine di multiple scattering accoppiato al fondo, riflettanza di volume su backscatter `b_b/(c+b_b)`; caustiche per focalizzazione thin-lens `1/(1+depth·∇²η)` pesate per profondità focale su 10 bande a spirale golden-angle; battigia emergente come intersezione superficie-fondo; riflessione planare reale con camera specchiata e near plane obliquo in target 1024×512.

**Capture** — 4 preset + close-up battigia a 2 tempi. 60-61 fps, 7 draw call, 395.416 triangoli, console pulita, `ready` dopo 60 frame.

**Verdetto critico cieco** — `bar_wins`. 2 pass e 5 fail sulle 7 caratteristiche; 3 automatic failure su 5.

**Gap dichiarato dal critico** — «nessuna vita di battigia e nessun riflesso offshore».

**Verifica del lead sul gap** — il critico ha ragione sui sintomi e torto sulla causa:
- risacca, run-up, lace, backwash **esistono** e **si muovono** (frame a 3 s di distanza mostrano il run-up avanzare), ma la banda di schiuma **renderizza nera** invece che bianca;
- il riflesso delle falesie non compare in acqua profonda pur essendo la riflessione planare presente (2 mesh su layer 2 — da verificare che siano le falesie);
- la banda di glitter solare è assente del tutto;
- il preset `cove-basin` inquadra male: camera contro la parete di fondo, la cala non si vede.

Gap inoltrato al builder: la lista di sintomi verificata dal lead. La frase `CHANGE` del critico («costruisci la banda di battigia») è stata **scartata**: avrebbe fatto riscrivere da zero un sistema funzionante.

## Round 02

In corso.
