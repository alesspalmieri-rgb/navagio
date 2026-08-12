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

**Build** — 66 min, 317k token, 207 tool call. Causa radice del nero trovata e profonda: `reflCam.layers.set(REFLECT_LAYER)` affamava di luce il passo di riflessione, perché three testa i layer delle **luci** contro quelli della camera in `projectObject`; la falesia entrava nel target non illuminata, cioè nera, e il Fresnel della battigia tirava dentro quel nero. Lo stesso bug spiegava il riflesso assente in acqua profonda. Rimosso anche l'hack del frustum obliquo in favore di un clip plane in world space. Glitter ricostruito con GGX anisotropo. Sette preset registrati.

**Barra sostituita a metà round** — installate quattro foto reali da Wikimedia Commons e riscritta `BAR-water.md`. Le foto hanno falsificato quattro affermazioni della barra scritta del round 1, ora dichiarate void: linea navy netta, bassofondo lattiginoso e opaco, riflessi verde smeraldo delle falesie in acqua profonda, banda di glitter come requisito. **Due dei cinque punti del gap del round 2 inseguivano quelle invenzioni**, e il builder ha chiuso prima che riuscissi a correggerlo.

**Capture** — 7 preset, di cui tre frame di battigia a 3,4 s. 60 fps, 7 draw call, console pulita.

**Verdetto critico acqua** — `bar_wins`. Sintomo: due lastre opache che si incontrano su un gradino netto, fondo invisibile attraverso il bassofondo, nessuna lace bianca. 12 fail su 13 voci. Il round 2 ha **peggiorato** trasparenza e acqua profonda, nella direzione esatta che la barra inventata chiedeva.

**Verdetto critico mondo** (nuovo, introdotto in questo round) — `bar_wins`. Sintomo: la roccia legge come due cupole basse e arrotondate attorno a una lastra turchese, quindi il sito legge come baia aperta o piscina murata invece di anfiteatro calcareo su tre lati. Nessuna parete di fondo. Rapporto altezza parete / larghezza acqua stimato tra un decimo e un quarto, contro circa uno a uno nelle foto. Cinque inquadrature su otto non consegnano quello che promettono.

**Verifica del lead** — confermato sull'artefatto: le falesie sono due cupole, la parete di fondo non esiste, il piano di terra è grigio piatto. Il mondo era rotto dal round 1 e nessuno lo giudicava.

## Round 03 — CoveMassing

**Build** — 59 min, 371k token, 192 tool call. Anfiteatro rifatto con numeri misurati via `__navMeasure()`: battigia 200,1 m, profondità spiaggia 58 m, parete di fondo media 202,8 m su 61-68 m di corsa, sporgenza 13,7 m su 96 m di salita, bocca 242,9 m tip-to-tip, promontorio sud 190 m verso il mare, notch basale 6,5-13,5 m con tre grotte sul lato nord. Revertiti i due termini costruiti sulla barra inventata. Corretta la pendenza dell'apron batimetrico da 32° a 51°, altrimenti un collare turchese di ~15 m avvolgeva i promontori. Guadagno 1,40 sul materiale roccia come conversione π dichiarata, più fill di rimbalzo sulla parete controsole. `maxPolarAngle` 1,70 → 2,95.

**Verdetto critico mondo** — `bar_wins`. Sintomo: il fotogramma che porta il nome della conca intera è una superficie pallida convessa da bordo a bordo senza spiaggia, bacino né rim, e ogni inquadratura a livello acqua mostra una mensola bianca piatta che circonda la roccia dove le foto mostrano roccia che entra diretta in mare.

**Verifica del lead** — confermato. `cove-basin` ha la camera dentro il promontorio sud. La spiaggia è un piano bianco puro con bordo rettilineo. In positivo, confermato anche il miglioramento: chiusura reale, concavità, notch basale visibile, e la **trasparenza dell'acqua è tornata** dopo il revert — nel bassofondo si legge la struttura del fondo attraverso la superficie.

**Causa del fallimento di inquadratura, ed è mia** — il test di silhouette che avevo scritto premiava la copertura di roccia nel fotogramma. È una metrica che si soddisfa mettendo la camera dentro una falesia, ed è esattamente quello che è successo: il builder ha riportato 59-77 % di copertura come pass, in buona fede e con i numeri. Test riscritto in v2 con clausole congiunte su acqua, cielo, distanza minima della camera dalla geometria e rim visibile.

## Round 04 — CoveMassing, inquadrature e spiaggia

**Build** — 54 min, 365k token, 196 tool call. Test di silhouette v2 implementato come **id pass**: secondo render della stessa scena con materiali flat-id in un target 320×187, cielo / loft falesia con attributo `aRim` / seafloor diviso da `aBeach` / superficie acqua con lo stesso displacement e lo stesso `discard`. Id scritti raw, readback esatto, nessun threshold sul colore. 20 candidati su 479 respinti sulla clausola di distanza prima di qualunque render. Deriva di posizione 0,000 m su tutti gli 8 preset.

Ha misurato il rapporto **anche sulla foto della barra**: `wallOverWater` 0,406 nostro contro ≈0,40 su `bar-cliff-face.jpg`. Colore della sabbia portato sui numeri della foto: asciutta (242,239,229) contro (243,236,222), banda bagnata (209,202,179) contro (200,185,165).

Anello bianco: quattro meccanismi trovati e rimossi, il principale era il notch stesso — un recesso di 6,5 m a 7 m sopra l'acqua lasciava una cornice illuminata di 9 m a 20° su calcare pallido attorno a ogni metro bagnato di roccia.

Riflesso: il jitter del round 3 valeva **0,71 px** su un target da 1024, 130-170× troppo poco, quindi ogni frammento campionava a punto una parete ombreggiata. Corretto a 117 px, con differenza misurata 2,15× a luminanza media invariata.

**Verdetto critico mondo** — `bar_wins`, da 6 fail a 3. Passano ora chiusura, roccia-in-acqua sul lato nord, promontorio sud, colore della spiaggia, bocca, assenza di cupole, assenza di piani piatti, e il movimento della risacca.

Sintomo: il rim scende in una **sella bassa dietro la sabbia**, la parete sopra la spiaggia sta a sette decimi della lunghezza della spiaggia e il cielo si apre a V sulla mezzaluna, mentre le foto mostrano una faccia continua che esce dall'alto del fotogramma senza rim visibile.

Fail residui: sella del rim, **tono dell'apron invertito** (più pallido delle pareti invece che più scuro), e un **collare chiaro di bassofondo che abbraccia ogni base di falesia**, comprese le punte dei promontori verso il mare.

**Verifica del lead** — confermati tutti tre sull'artefatto.

**Errori miei corretti in `CONVENTIONS.md`** — la direzione delle ombre: con sole SSE le ombre cadono a NNW, quindi il cuneo d'ombra sulla parte *meridionale* della spiaggia era geometricamente impossibile, come «concavo in sezione» contraddiceva la sporgenza. Trovati dal builder, fuori dal suo gap.

## Stato

Pilota chiuso a due round su tre. Il terzo girerebbe sullo stesso protocollo e non testa niente di nuovo. Le conclusioni stanno in `PROTOCOL-v2.md` e in `CONVENTIONS-delta.md`.

Costo totale builder: 144 minuti di parete, 735k token, 429 tool call, per un componente su nove.
