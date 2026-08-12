# CONVENTIONS — delta da unire dopo il round 2

Otto invarianti che il round 1 ha reso necessarie. Le prime sei vengono dal builder, le ultime due sono decisioni del lead. Non unire durante un round in corso.

## Sole — correggere l'incoerenza geometrica
La v1 dichiarava sole SSE **e** «pareti nord ed est illuminate». Sono incompatibili: la faccia interna della parete di fondo guarda `−Z`, quindi con sole SSE è necessariamente in ombra.

- Azimut: SSE. Altitudine: **66°**, fissata. Sotto i 57° una parete di 200 m getta 130 m di ombra e copre metà bacino, togliendo il sole diretto che caustiche e piattaforma luminosa richiedono.
- In luce: parete settentrionale e piattaforma. In ombra: parete di fondo, più il cuneo d'ombra sul ghiaieto meridionale.

## Footprint delle masse condivise
`Cliffs`, `SeaFloor` e `WaterSurface` devono concordare su questi valori, che la v1 lasciava liberi mentre fissava rim e battigia:

- base della falesia di fondo a `z ≈ 189`, che lascia ~65 m di berma asciutta;
- rim posteriore più basso del rim laterale, altrimenti la sua ombra copre l'intera piattaforma.

## Shader scritti a mano — trasformazione di output obbligatoria
Three non inietta alcuna trasformazione di output in uno `ShaderMaterial` scritto a mano: lo shader scrive radianza lineare in un buffer sRGB, tutto sopra 1.0 clippa piatto e l'esposizione non ha alcun effetto.

Ogni fragment shader scritto a mano **deve** includere `<tonemapping_fragment>` e `<colorspace_fragment>`. Dentro i render target diventano correttamente un no-op lineare.

## Unità di luce
Lo shading scritto a mano che parte dall'irradianza omette il fattore diffuso `1/π`. Le luci di scena che alimentano i materiali built-in di three vanno moltiplicate per ~π per corrispondere allo shading di un componente. Chi scrive shading proprio dichiara quale convenzione usa.

## Controlli camera — i preset sono il percorso di cattura
`maxPolarAngle` sotto `π/2` rilocaziona silenziosamente qualunque preset la cui camera stia sotto il proprio target: nel round 1 il preset `waterline` è atterrato a `y = 36.7` invece di `1.55`. Tenere `maxPolarAngle ≥ π/2`, e ogni preset verifica la posizione raggiunta.

## Layer di riflessione — **luci incluse**
`__navReflectLayer = 2`. Tutto ciò che serve alla riflessione entra nel layer 2, **luci comprese**.

Three testa `object.layers.test(camera.layers)` in `projectObject` per le luci esattamente come per le mesh: una camera ristretta al layer 2 non raccoglie né la direzionale né la hemisphere, quindi ogni materiale illuminato in quel passo va **nero**. Nel round 1 era questa la causa della banda di schiuma nera e del riflesso assente in acqua profonda — la mesh delle falesie entrava nel target, senza luce. Fissare `sun.layers.enable(2)` e `hemi.layers.enable(2)`.

Corollario: `SkyLight` ha proprietà esclusiva delle luci, e questo fix la tocca. La proprietà esclusiva vale su posizione, intensità e colore; l'appartenenza ai layer è dichiarata qui.

## Cattura — invarianti nuove
- Ogni componente registra le proprie **inquadrature ravvicinate** come preset. I preset larghi non mostrano ciò che la barra chiede.
- `__navPreset(name)` risolve solo a movimento concluso.
- Un componente con comportamento temporale è giudicato su **tre frame a ≥ 3 s di distanza**. Deve restare rappresentativo a quel campionamento.

## Handle di debug — restano
`__navWater`, `__navCamera`, `__navControls`, `__navScene`, `__navRenderer`, `__navFloor` sono il percorso di cattura e di verifica del lead. Nessun builder li rimuove. Nel round 1 sono stati l'unico modo per stabilire che la banda di schiuma esisteva e renderizzava nera.
