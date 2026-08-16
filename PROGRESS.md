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

## Round 05 — sella del rim, collare, tono dell'apron

**Build** — 74 min, 462k token, 255 tool call.

Sella: la scala di sezione del round 4 metteva il set-back più profondo al 33 % della corsa al 19 % della salita e portava il rim a 0,913, quindi l'ultimo quarto della faccia rientrava di **41,6 m** e gli ultimi 12 m di salita correvano a 10-30°. Corona di 30 m sulla mezzaluna con gate ad **arco** — tenuto piatto non produceva curvatura e il rumore residuo stampava comunque un minimo locale di 7,8 m. Risultato: minimo locale nel profilo della mezzaluna da 10,4 m a **3,96 m**, inclinazione dell'ultimo 20 % della salita da 10-30° a **84,6-85,9°**, `wallOverBeach` da 0,665 a **0,899**, `skyOverBeachPx` da 0,1003 a **0,0581**.

Collare: non era l'apron. `bedSmooth` parametrizzava la piattaforma su `waterlineZ(x) − z`, e `waterlineZ` è definita per ogni x, quindi la piattaforma di 4,4-5,9 m che appartiene davanti alla spiaggia correva **attraverso tutta la cala** — 5,0-5,7 m di profondità per 100 m a sei metri dalla parete meridionale. Larghezza massima della banda sotto i 6 m alle basi di falesia fuori dalla mezzaluna: da **239,5 m a 2,0 m**. Trovata anche una seconda banda che il round 4 aveva mancato: il morso delle grotte lasciava una superficie di 11 m rivolta in alto a 17°, al sole, su calcare pallido, a ogni bocca di grotta.

Tono dell'apron: il materiale roccia **non aveva alcun termine di visibilità del sole**, quindi ogni superficie rivolta in alto prendeva sole diretto non occluso. L'apron a 34° dava N·L = 0,582 contro 0 della parete che guarda a ponente: sette volte di luce diretta a favore dell'apron, e nessun albedo poteva invertirlo. Aggiunto `sunVisAt` marciato per vertice. Rapporto di luminanza apron/parete: da >1 a **0,516**, contro **0,50** misurato sulla fotografia.

**Verdetto critico mondo** — `bar_wins`. 8 pass, 5 fail. Passano ora anche il rapporto altezza/lunghezza spiaggia (parete 430 px su spiaggia 440 px, cioè 1:1 come la panoramica), la parete di fondo continua, l'assenza di cupole, la roccia che entra in acqua e tutte e sette le inquadrature.

**Tre regressioni su caratteristiche che passavano al round 4**: grotte e sottoscavo sul lato nord (il fix del cuneo luminoso alla base ha appiattito le bocche di grotta), promontorio sud (da «braccio lungo, quasi verticale» a «moncone corto e arrotondato, illuminato»), banda bagnata e lace di schiuma sulla battigia. Più due fail non regressivi: apron troppo ripido e rim del tutto spoglio, e piani piatti dei plateau fuori dalla cala.

**Il critico di mondo è il gate di regressione.** Ririscorando tutte e sette le caratteristiche a ogni round, ha intercettato le tre regressioni senza che servisse un critico dedicato. Costa meno e vede di più. Da mettere in `PROTOCOL-v2.md`.

**Quarto errore mio, dimostrato** — la clausola `cielo ≥ 8 %` e «nessun rim visibile sopra la sabbia» sono congiuntamente insoddisfacibili su qualunque inquadratura che contenga la mezzaluna, provato su 4860 candidati. Il rim della mezzaluna è l'elemento più distante da ogni camera legale, quindi ha sempre l'elevazione apparente più bassa. Clausola spostata sulle inquadrature senza spiaggia. Eliminato anche `CONVENTIONS-delta.md`, che conteneva ancora «rim posteriore più basso del rim laterale» — l'inverso dell'invariante attuale, e probabile origine del taglio di 64 m del round 2.

## Round 06 — correzione della barra a metà round

Alessandro, guardando la foto campione, ha contestato la vegetazione. Verificato ingrandendo due regioni con PIL invece di rileggere il fotogramma intero:

- la parete sopra la spiaggia è **calcare nudo**; la vegetazione sulle facce sono macchioline isolate in fessura, singoli cespugli a pochi percento di copertura;
- **nessun rim vegetato è visibile** in quella fotografia;
- quello che esiste è a terra dietro la sabbia: fascia di macchia verde scura al piede della parete, davanti una zona stippled di arbusti bassi su ghiaia pallida. Bassa, larga, poco inclinata, e genuinamente più scura del calcare.

Quindi «cappello di arbusti lungo il rim» in `BAR-world.md` caratteristica 6 era una mia invenzione, il fail «rim entirely bare» del critico del round 5 scoreava contro quella invenzione, e io l'avevo inoltrata al builder del round 6 come istruzione 4. Corretti la barra e il gap; istruzione ritirata a metà round via messaggio all'agente.

**Terza occorrenza dello stesso errore.** Round 1-2: linea navy netta, bassofondo lattiginoso, riflessi smeraldo, banda di glitter. Round 3-5: test di silhouette Goodhart-abile, geometria del sole, sezione contraddittoria, clausola cielo insoddisfacibile. Round 6: cappello di arbusti. Il pattern non è la barra scritta contro la barra fotografica — è che **una caratteristica asserita guardando il fotogramma intero è una congettura**. La foto è 1920×1280 e la cala ne occupa una frazione. Regola aggiunta alla barra: ritagliare e ingrandire la regione di cui parla una caratteristica prima di scriverla e prima di scoreare contro di essa.

## Round 07 — colore misurato

**Build** — 60 min oltre un 529 che ha ucciso il primo tentativo a metà, 486k token. Ripreso lo stesso agente dal transcript invece di rilanciarlo, con lo stato verificato dal lead in mano.

Bersagli della palette, misurati dal builder in canvas readback: roccia B/R **0,688-0,798** su ogni faccia (round 6: 0,979 al sole, 1,055 in ombra); calcare al sole / sabbia asciutta **0,531** contro bersaglio 0,527 (round 6: 0,898); bagnato/asciutto **0,927** contro 0,924 (round 6: 0,803); schiuma B/R ÷ acqua B/R **0,71** contro 0,702.

Bordo rettilineo del cuneo turchese: era `z = waterlineZ(x) − edgeT(x)`, con lunghezze d'onda 532 m e 206 m che si cancellavano contro la parabola della battigia sugli 85 m che una camera di bacino vede. Fit a una retta peggiorato **30 volte**.

Foschia esonerata dalla misura: `FogExp2` dà 0,00225 a 250 m, sotto un quarto di percento dentro la cala. Il «grigio nebbioso» del round 6 era la spalla ACES più un fill neutro freddo. Ora la parete lontana è **più** satura della vicina.

Gradino riga 7→8: da 4,02-5,97 m rivolti in alto a 48,6-54° a **2,20-3,27 m a 72,5-75,5°**. Sopravvissuto a tre round di lavoro sul collare perché `__navBase` si fermava alla riga 8.

Due bug d'infrastruttura trovati e sanati: `idResize` leggeva `camera.aspect`, quindi la ricerca delle inquadrature girava a qualunque aspect il modulo eseguisse — caricato a 1,056 e catturato a 1,7122, `mouth` falliva la clausola roccia e non registrava mai, **e ogni frazione di clausola apparteneva a un fotogramma che nessuno vedeva**. E `GLSL_COMMON` viene compilato nei vertex shader, quindi `fwidth` lì dentro uccideva silenziosamente il materiale id dell'acqua e azzerava ogni conteggio di pixel d'acqua nella ricerca.

**Verdetto critico mondo** — `bar_wins`. Sintomo: ogni superficie di roccia è un campo grigio liscio attraversato da bande orizzontali larghe, **senza modulazione a piccola scala** — energia di bordo locale 1,2-1,9 contro 12-29 delle fotografie — dove le foto mostrano pietra calda modulata a ogni scala.

**Conflitto di misura, non risolto e importante.** Il critico misura sui PNG numeri incompatibili con quelli del builder sulla stessa scena: roccia al sole B/R **0,99** contro 0,78, parete/sabbia **0,68** contro 0,53, bagnato/asciutto **0,82** contro 0,927, schiuma **(243,243,243)** contro una lace desaturata. Il builder legge il canvas, il critico legge lo screenshot. Un tentativo di leggere gli stessi pixel con `readPixels` fuori dal loop di render ha restituito nero, perché senza `preserveDrawingBuffer` il buffer è già presentato.

**Conseguenza di protocollo**: il giudice guarda il PNG, quindi la conformità va misurata sul PNG. Un builder che misura il canvas misura una cosa che il giudice non vede mai.

## Errore di sequenza del lead

Sette round su massing e colore, e il **relitto non è mai partito**. Ogni round chiudeva difetti e ne apriva di nuovi sullo stesso componente, e io ho continuato a nutrire il componente che aveva un critico attivo. Il loop genera lavoro indefinitamente su qualunque cosa gli si punti addosso; decidere quando smettere resta lavoro del lead, e non l'ho fatto.

Il relitto è l'oggetto che rende il posto riconoscibile, ha la sua fotografia ed è **la stessa che regge la palette**, quindi costruirlo porta la questione del colore sull'unica superficie i cui numeri sono affidabili. Prossimo round: relitto.

## Round 08 — il relitto, stato 2008

**Build** — 70 min, 412k token, 246 tool call.

Scala derivata, non stimata: la figura in piedi accanto alla poppa misura 49 px per 1,72 m di statura → **28,2 px/m**; ruota di prua a x 586, estremità di poppa a x 1512 → 926 px → 32,8 m. Assunta **LOA 34,0 m**, banda media dei ±3 m che l'assunzione di statura copre. Baglio 6,2 m dalla pianta della panoramica, L/B 5,5. Il relitto è il **17,3 %** della battigia della mezzaluna. Altezze sulla stessa scala: ponte alla cerniera 4,05 m, ponte di poppa 5,32 m, cima del fumaiolo 7,78 m, testa d'albero 17,9 m, fascia dei finestrini 4,15-5,00 m, passo delle ordinate 0,46 m.

Costruito: fianchi continui fino all'insellatura, falchetta con candelieri, tuga del verricello a proravia, stiva aperta con **16 ordinate** contabili, lamiere squarciate, cassero con **7 vere aperture** tagliate nel fasciame, fumaiolo teal, albero inclinato 3° con il picco, battagliolucci, lettere e graffiti. Schiena rotta con prua più bassa, portata dalla curva d'insellatura stessa. 7.212 triangoli.

**Il conflitto di misura del round 7 è risolto, e la mia diagnosi era sbagliata.** La trasformata canvas→PNG è l'**identità**: 96 rettangoli, deviazione massima 0,005 di un livello a 8 bit. Non c'era spazio da convertire, quindi la regola «misura sul PNG» che avevo dedotto poggiava su una premessa falsa.

La causa vera: **il critico ha giudicato un render diverso da quello che il codice produce.** `runs/round-07-lead/back-wall.png` ha media (133,1 · 140,8 · 139,6); lo stesso commit rende quell'inquadratura a (83,0 · 83,1 · 71,6). Differenza media assoluta 62,7, caldo reso freddo.

**Verificato dal lead con un audit diretto**: otto pixel letti dentro il loop di render e gli stessi otto letti dal PNG catturato — **differenza zero su 24 canali**, due volte, su `back-wall` e su `wreck-side`, con media di fotogramma (82,3 · 82,2 · 70,8) che corrisponde al codice. Il percorso di cattura è sano ora; quello del round 7 non lo era.

**Conseguenza**: i verdetti di colore dei round in cui la cattura era compromessa sono **nulli**, e i round 6 e 7 hanno speso circa 900k token a inseguire un difetto che stava nella mia cattura, non nel mondo. I verdetti strutturali restano validi, perché la geometria non si muove con lo stato di render. Audit di cattura reso obbligatorio in `CONVENTIONS.md`.

Un effetto reale sopravvive e il builder ci ha costruito contro: dentro un fotogramma corretto B/R sale con la luminanza perché ACES desatura salendo — 0,835 a luminanza 25-50, 0,976 a 150-200, 0,988 sopra 200 — e un campione «bianco» a occhio restituisce esattamente **(243,243,243)**, il plateau clippato, che è il numero della schiuma del critico alla cifra. Quindi **una media mascherata dentro banda non è un componente dentro banda**, e la soluzione è stata spostata su box a occhio.

**Altri due risultati**: `back-wall` non asserisce più, **tiene** — un latch riafferma l'inquadratura dopo ogni `controls.update()` e `__navPreset` verifica tre fotogrammi dopo invece che nello stesso tick; 40 chiamate in sequenza, deriva 0,0000 m, e un calcio deliberato di 1,69 m intercettato e corretto in un fotogramma. E `side: DoubleSide` su un materiale **trasparente** costa **due** draw call, perché three rende prima le facce posteriori: `FrontSide` sull'ombra di contatto ha portato il relitto da 3 a 2.

9 draw call, 440.986 triangoli, 60-61 fps con focus, console pulita, 10/10 inquadrature registrate.

## Round 09 — luce del pomeriggio

Decisione dell'utente dopo aver visto il relitto contro una parete nera. **55 min, 414k token.**

Sole `az 265° / alt 45°`, direzione `(−0,3265 · +0,7071 · −0,6272)`. `N·L` misurato: parete di fondo **0,582** su 37.743 m², fasciame a mare del relitto **0,522** su 71,6 m².

**Tre mie invarianti corrette dalla misura.** «Azimut WSW» era insoddisfacibile: il fasciame a mare guarda a bearing 304°, quindi a 45° ammette solo 259°-349°, e il mio vettore d'esempio a 247,5° dava 0,367 sul relitto. La direzione delle ombre era giusta e la mia inferenza no: il caster sta al bordo **sud**, quindi l'ombra copre il terzo meridionale della mezzaluna, 34 m su 196,3, e la parte **nord** è quella che resta illuminata — 381 transetti, frazione illuminata della spiaggia 0,859. E «bianco accecante» contro rapporto 0,527 non possono valere insieme: ha seguito il rapporto, parete a **0,570** della sabbia asciutta.

Rapporti della palette nella luce nuova: roccia B/R illuminata **0,713-0,760** e in ombra 0,559-0,680; calcare al sole / sabbia asciutta **0,570** sul close-up della parete; bagnato/asciutto **0,927** su `shore-band`; schiuma meno blu dell'acqua su 12 campioni su 12; ruggine, sei rettangoli a occhio, luminanza **57,2-64,1** e B/R **0,633-0,684**, tutti dentro banda su entrambi gli assi.

**Il blocco vero era il caster hull.** `cTop` è la silhouette monotona, e il run del rim è minore di quello del recesso — è cosa significa strapiombare — quindi marciando verso mare dalla faccia stessa della parete risponde col rim e riempie il recesso con 200 m di roccia solida: sole spostato e caster invariato dava `meanSunVis` **0,072** sulla parete di fondo. Risolto con una regola dichiarata: una superficie non è mai ombreggiata da roccia non più alta della propria silhouette locale.

Penumbra convertita invece di trasportata: una penumbra è una larghezza a terra `s0·p/(tan α + p)`, quindi 0,42 valeva 15,5 m a 66° e sarebbe valsa **65 m** a 45°.

**La ricetta dell'audit che avevo scritto non funziona in generale**: un `requestAnimationFrame` registrato da fuori gira **prima** della callback dell'app, perché l'app si ri-registra alla fine della propria, quindi legge il buffer già presentato e restituisce zeri. Dal mio console ha funzionato per ordine fortunato, dentro un builder ha dato tutto nero. Corretta in `CONVENTIONS.md`: si avvolge `renderer.render`.

Preservato: ogni numero strutturale identico contro `HEAD`, con due eccezioni intenzionali (`wreck.sunVisMin` 0 → 0,05 e offset dell'ombra di contatto 2,37 → 5,32 m, spazzata invece che traslata perché 5,32 m è quasi tutto il baglio). 10/10 inquadrature, deriva 0,0000 m su 20 chiamate, 9 draw call, 440.986 triangoli, 60-61 fps con focus, console pulita.

**Cattura del lead auditata**: differenza zero su 24 canali su `wreck-side`, media di fotogramma (134,2 · 129,4 · 112,4).

## Round 10 — CliffSurface, parziale e già a bersaglio

Il builder è morto su un 529 mentre pianificava di tagliare il costo di 7,5 ms su un budget di 16,7 ms. Lavoro su disco al commit `4e3b74d`, +570 righe, **tutto shader**: 9 draw call e 440.986 triangoli invariati.

Misurato dal lead con audit di cattura a differenza zero, ritaglio della parete su `cove-basin`: **edge da 0,42 a 9,29** contro 11,22 della fotografia e soglia 4,8; sd 27,0 sotto il tetto di 30; media **127,7 contro 127,7** della foto. 60 fps su sei campioni con focus, 10/10 inquadrature, console pulita.

**Il profilo multi-scala ha smentito la mia lettura a occhio.** Avrei detto mottling a frequenza singola; misurando l'energia di bordo a dimezzamenti successivi:

| downsample | 1× | 2× | 4× | 8× | 16× |
|---|---|---|---|---|---|
| foto 2008 | 5,95 | 9,78 | 10,63 | 9,46 | 8,45 |
| nostro | 9,31 | 11,74 | 13,14 | 12,17 | 9,21 |

La forma corrisponde — picco a 4× su entrambi — quindi non manca struttura a grande scala: c'è il 10-30 % di contrasto in eccesso a tutte le scale. Correzione giusta: abbassare l'ampiezza di un quarto tenendo la forma.

Resta polish: quel quarto di contrasto, le scanalature verticali che leggono come graffi invece che come solchi scolpiti, e il bordo superiore duro dell'apron.

**Tre 529 consecutivi** (round 7, round 10, round 10b). Il primo tentativo del round 10b è morto prima di scrivere, albero pulito, nessuna perdita. Il transcript del round 10 non esisteva più, quindi non riprendibile come il round 7: lanciato un builder nuovo con lo stato già misurato in mano, che su questo progetto vale 20-30 minuti di fase di misura risparmiati.

## Round 11 — due Wally all'ancora

Richiesta dell'utente. Barra: `bar-wally-esense.jpg`, cioè *Esense*, un Wally vero da 143 piedi, quindi la barra governa linguaggio e proporzioni e le misure sono quelle dell'utente — 12,2 m e 18,3 m.

Colore verificato ridisegnando i box: tre su otto presi dal fotogramma intero erano fuori posto. Scafo lucido **(37,45,45)**, luminanza **43,3**, B/R **1,216** — più scuro della ruggine del relitto e l'**unica superficie fredda** in un mondo dove ogni valore di roccia e sabbia è caldo a B/R ≤ 0,93.

Riordino deliberato: la falesia è a bersaglio e il resto è polish, le barche sono una richiesta esplicita, il file è libero.

## Round 11 — due Wally all'ancora, costruiti

**100 min, 537k token, 278 tool call.**

Dimensioni: 12,20 / 3,60 / 2,30 m e 18,30 / 4,90 / 3,30 m; alberi 17,50 e 25,50 m sul ponte; bordo libero a poppa 0,90 e 1,10 m. Frazione del relitto **0,359 e 0,538** contro 0,36 e 0,54 di specifica; albero del grande a 0,1294 del rim contro «circa un ottavo».

Posizioni con acqua sotto la chiglia **2,13 m** e **1,67 m**; catenaria risolta a scope 4:1, ingresso in acqua 2,87 e 2,25 m avanti al musone, 37,8° e 37,5° al musone.

**I primi ormeggi sono falliti sulla luce, non sulla profondità.** Scelti a x = −86 e −95 sulla sola batimetria, tornavano con visibilità del sole **0,000 su tutti i 6.844 vertici**: la parete meridionale ombreggia ogni stazione di piattaforma a x ≤ −68. L'oggetto più scuro della cala, non illuminato, contro una parete non illuminata. Spostati a nord.

Colore risolto, non scelto: scafo media **(37,45,45) lum 43,6 B/R 1,210** contro (37,45,45) / 43,3 / 1,216 della barra. Boma B/R **1,089** contro 1,090. E una scoperta che vale oltre questo componente: **un albedo è risolto solo contro un'inquadratura dichiarata** — spostando la camera da 54 m/fov 28 a 30 m/fov 50 la media dello scafo è caduta a (34,42,42), perché il livello di un clearcoat scuro dipende dall'angolo da cui lo guardi. Ha risolto due volte.

Ha anche **riverificato la barra da solo**: 2 box su 8 fuori dalla superficie che nominavano, scartati.

Riflessione: env map bakeata **una volta** con `PMREMGenerator` da una cube camera a 256 fra i due ormeggi, cablata solo al termine speculare — **0 draw call per frame**. A intensità 1,35 lo specchio si mangiava lo scafo: con albedo a zero il fianco leggeva ancora (0,28,35) e B/R 4,7, perché il riflesso lì è piattaforma turchese e cielo e non contiene rosso. Specchio sull'acqua via layer 2, misurato A/B: sotto lo scafo l'acqua perde 7,0 e 9,7 di luminanza, il controllo lontano 0,7 e 0,3.

Movimento su tre frame a 3,5 s: la **testa d'albero spazza 1,351 m mentre il punto d'ancora si muove di 12 mm**. Ruota sull'ancora, non trasla.

Costo: **11 draw call, 462.654 triangoli**, e 10.834 triangoli portano due scafi, due armi, tutte le ferramenta e due catene in **una geometria unica con un materiale** — due matrici di modello come uniform selezionate per vertice, quindi yaw, rollio, beccheggio e sollevamento indipendenti non costano una seconda chiamata. 8,3-12,4 ms per frame su cinque inquadrature, tutte dentro 16,7. 12/12 inquadrature registrate.

**Regola dichiarata che vale per tutti i round futuri**: una camera scelta prima che un oggetto esistesse non viene ri-scelta da quell'oggetto. Il grande costava a `deep-basin` lo 0,98 % dei pixel e ne avrebbe spostato la camera da z 58 a z 30 per nient'altro che la propria comparsa. Otto inquadrature su dieci restano invariate anche contandolo.

**Due errori di processo miei.** Ho usato `git add -A` mentre un builder scriveva, e il commit `c8dac48` ha catturato il suo `index.html` a metà più un file temporaneo di A/B; rimosso e messo in `.gitignore`. E l'audit di cattura è fallito con diff 279 perché avevo scelto i punti a mano su superfici in movimento: 48 punti su 54 di una griglia erano statici, i sei restanti erano acqua e scafi che oscillano. Con dodici punti **selezionati empiricamente** — letti due volte a 1,4 s e tenuti solo gli invarianti — diff zero. Convenzione corretta.

## Giudizio — cinque critici ciechi sullo stato del round 11

Set di dodici fotogrammi più cinque ritagli, cattura auditata a differenza zero su quattordici punti selezionati empiricamente. **Cinque verdetti su cinque: `bar_wins`.**

### Acqua — il più severo, 12 fail su 13
Tinta bloccata fra 181 e 188 senza rampa, dove la foto spazza 149→195; valore medio **72,8 contro 89,5** della barra, cioè acqua troppo scura; il confine turchese/navy **scalinato** — passo medio 6,3 px, il 24 % dei passi ≥ 3 px, sedici tratti piatti ≥ 6 px; piattaforma **opaca** senza tessitura di fondo (std di dettaglio 6,28 contro 11,79); caustiche che **non sfumano** (11,2 al bordo, 11,9 in primo piano, mentre la foto scende 11,0→3,8); lace di schiuma da 3,4 px a 0,3 px contro 4-18 px continui della foto; nessuna banda bagnata; acqua profonda sotto parete **quasi nera**, rgb(7,41,67) valore 26 contro 88,7.

### Falesia — la mia metrica è stata Goodhartata di nuovo, ed è la quarta volta
`edge` supera 4,8 su tutte le inquadrature e sfonda l'obiettivo 11 sulle vicine. Ma la **decomposizione band-pass** dice dove sta l'energia: `band1/(band32+band64)` vale **1,8-2,6 contro 0,38-1,14** di ogni ritaglio della barra. È tutta a 1-2 px. La banda 2-10 m che nelle fotografie porta sproni, scaglie, micro-cornici e fessure d'ombra è **vuota**, e il mid-scale che abbiamo è l'ombreggiatura della conca più una pettinatura anisotropa del rumore (gy/gx 1,45-1,51 contro 1,01-1,18).

Più: stratificazione come **pinstripe continue di un pixel** — 26-58 righe sottili a piena larghezza contro 0-3 della barra; nessuna banda algale (G/R 0,86-0,92 contro 1,28-1,40); nessuna macchia ocra su linee di drenaggio; nessuna cicatrice di crollo né talus; e un **sawtooth regolare** alla giunzione parete/sabbia.

### Mondo
La conca legge come una fossa a raggio costante con rim livellato; il promontorio sud come due lastre simmetriche smussate; l'apron come un **prato rasato** arginato al piede invece che macchia che si dirada su ghiaia; plateau piatti fuori dalla cala; e `wreck-side` non consegna quello che il nome promette.

### Relitto
Bordo libero su lunghezza **0,12-0,15 contro 0,074-0,10** della foto: un terzo troppo profondo, quindi tozzo. Nessuna cerniera: legge come uno scafo continuo a insellatura regolare appoggiato in piano, senza schiena rotta. Base tagliata piatta con sfocatura grigia invece di chiglia più ombra. Lettere come blocchi bianchi, graffiti come quadrati rossi identici. Passano invece pettine di ordinate, finestrature, fumaiolo, albero (0,52 della lunghezza contro 0,51 della foto) e vernice teal.

### Wally
I fianchi **non riflettono**: deviazione standard 2-5 contro 18 della barra, e niente sotto gli scafi. La catena è un **bastone rigido rettilineo** che non rompe la superficie. La piccola legge circa 8 m invece di 12,2: rapporto apparente grande/piccola 2,23-2,74 contro 1,50 richiesto. Albero della piccola grigio chiaro (luminanza 105) invece che carbonio. Boma sottile e nudo, puntato in alto, senza copertura. Ruote del timone al 13-14 % della lunghezza, cioè circa 2,4 m di diametro.

## Round 12 — acqua, e due premesse del critico smontate

**70 min, 417k token.** Cattura auditata a **differenza zero su 1848 canali** — 8 inquadrature × 77 punti statici selezionati leggendo ogni griglia due volte — e ogni statistica dell'acqua binata sulla **profondità propria dell'acqua** invece che su una riga dello schermo, tramite una mappa di profondità nuova.

**Il builder ha rimisurato la barra prima di lavorare, e due numeri del critico non esistono.** L'acqua di `bar-wreck.jpg` ha tinta p10-p90 fra **197,8° e 201,4°, ampiezza 3,6°**; quella del 2008 3,1°. **Nessuna delle due fotografie valide contiene una spazzata 149→195.** Il critico aveva misurato fotogrammi interi comprensivi di sabbia e cielo. E il bersaglio di luminanza 88,7 per l'acqua profonda viene da `bar-cliff-face.jpg`, che la barra stessa dichiara nulla per il colore.

E ha trovato la cosa che conta di più: la scala reale in quelle fotografie è una **scala di saturazione a valore costante** — sat 34,3→58,1 dalla battigia al primo piano con valore fermo fra 87,2 e 91,5 — mentre la nostra era una scala di valore a saturazione quasi costante. Convertire l'una nell'altra era il round.

Risultati, prima → dopo, con il bar a fianco: tinta mediana 185,6 → **196,5** (bar 199,8); valore medio 72,1 → **83,3** (bar 89,4); il crollo di valore su 0,3-40 m da 57,6→21,2 ora tiene **54,0→50,6**; contrasto piattaforma/profondo su `overhead` 44,3 → **24,4** punti; passo massimo per pixel dentro l'acqua 20,39 → **9,80**; acqua profonda 29,4 → **60,2**, cioè 2,1×; schiuma sui tre frame 7,31/1,69/7,62 → **22,46/11,38/3,08** px, presente su 13/13 e 13/13 e 11/13 colonne.

Movimento: periodo 7,50 → 13,0 s, quindi 3,5 s passano da 168° a 97° di fase e la risacca legge **avanzata, picco, ritiro** con circa 0,8 m di corsa della battigia invece di jitter incoerente. La continuità della lace è stata spostata dal gate sul tasso a una zattera di bolle la cui età corre sull'orologio del fronte: quel ritardo valeva 2,43 rad su due metri d'acqua e chiudeva la finestra proprio ai frammenti per cui esisteva.

**Due cose aperte che ha dichiarato invece di nascondere.** L'estinzione del blu a 0,0205 porta la tinta p90 di `overhead` a 224,8 e il mare esterno a 218,9, oltre i 214,4 di qualunque fotografia. E ha causato una regressione sulle Wally: lo scafo passa da B/R 1,210 a **1,400**, perché l'env map è bakeata una volta dal mare e un mare più blu fa un clearcoat più blu. Va risolta nel round delle barche, che è già in coda.

**Costo per frame**: sei inquadrature su dodici erano **già sopra 16,7 ms su HEAD** con lo strumento sincrono del builder, quindi il budget non è qualcosa che questo round ha rotto, e i 8,3-12,4 ms riportati dal round 11 non sono riproducibili là. La mia lettura con focus resta 60 fps.

## Round 13 — falesia, lo spettro dentro la banda della barra

**83 min, 456k token.** Anche qui **i numeri del critico non sono riproducibili**: quattro definizioni candidate testate sui ritagli della barra, nessuna restituisce insieme i suoi valori. Il builder ha definito la misura, l'ha calibrata sui ritagli — la sua formula rende 10,82 / 13,94 / 4,80 contro i 11,22 / 14,34 / 4,84 dichiarati in `BAR-CLIFF.md`, entro il 4 % — e ha costruito `__navBands`, `__navPinstripe`, `__navHue`.

**La barra rimisurata dice che la forma dello spettro è il bersaglio**: piatto o con picco a media scala, ogni banda fra 2 e 64 px dentro un fattore due, e **il picco mai a un pixel**.

Risultato: `R = band1/(band32+band64)` da 0,46-1,64 a **0,38-0,73** contro 0,47-0,94 della barra; `dR` da 0,46-1,81 a **0,43-0,89** contro 0,39-0,61. Le bande 32 e 64 salgono dove serviva: back-wall 10,17/13,91 → 13,66/16,16, deep-basin 7,67/10,05 → 13,81/13,71.

**Il meccanismo.** Il campo del round 12 aveva ampiezza ∝ λ^0,66, quindi pendenza ∝ λ^−0,34: misurata 0,265 a 4,6 m e **1,088** a 0,072 m, cioè quattro quinti della modulazione venivano dall'ottava che capitava al limite di fade a 2,2 px. `edge` era raggiungibile da **una sola ottava**; uno spettro no. Sostituito da nove ottave da 32 m a 0,125 m a **pendenza uguale**, che è scale-free e atterra piatto sia a 4,4 px/m sia a 2,0 px/m. E il mid-scale viene da **gradini** — scaglie con discontinuità di bordo, corse di strato con offset di quota, costole, fessure — non da più rumore.

**La pettinatura non era della superficie.** Azzerando ogni uniform di CliffSurface, `back-wall auto2` restituisce gy/gx **2,917**: sono le trenta righe orizzontali piatte del loft. Il campo quella scatola la **riduce** a 1,58.

**Due bug trovati dalla misura**: `onBeforeCompile` gira più di una volta, e nuovi `Vector4` a ogni giro lasciavano `userData` puntato alla copia del programma precedente — **cinque sweep dal vivo restituivano risultati identici byte per byte**, cioè non facevano nulla. E `hMid` divideva per la somma dei pesi invece della norma quadratica, quindi allargare lo spettro tagliava l'albedo di 1/√N e `wreck-side` cadeva a band1 3,98, sotto la soglia.

Banda algale **G/R 1,313-1,424** contro 1,28-1,40 della barra. Pinstripe: overhead 28→13, deep-basin 4→0, waterline 1→0, e peggio su tre inquadrature che vedono una striscia di parete alta poche decine di pixel. `baseZoneUpFacingM` **0,00 su undici stazioni**, comprese tutte e sei le bocche di grotta. Acqua byte-identica, schiuma identica, relitto e barche intatti.

**Sawtooth non affrontato**: è la spaziatura delle stazioni del loft agli angoli della mezzaluna, cioè geometria, e il gap chiedeva shader.

**Due miei numeri stantii**, trovati dal builder: `wallOverBeach 0,873` e Wally `B/R 1,400` non corrispondono a quello che HEAD rende — 0,891 e 1,488. Li stavo trascinando avanti da prima del round 12.

## Round 14 — budget di frame

Il round 13 ha centrato la qualità e **rotto il frame rate, e l'ha dichiarato**. Misurato dal lead con focus a 1440×841: `mouth` **40-41**, `yacht-large` **39-40**, `cove-basin` 47-49, `deep-basin` 47-48, `back-wall` 51-53, `wreck-side` 57-60. **Cinque inquadrature su sei sotto i 60.**

Round di prestazioni inserito prima di continuare la coda: correggere relitto e barche sopra un mondo a 40 fps peggiora solo il problema. Leva già identificata dal builder: circa **140 hash** contro i 100 del round 12.

## Ordine delle correzioni

Sequenziale, perché tutti scrivono `index.html`: acqua → mid-scale della falesia → proporzioni e cerniera del relitto → riflessi, catena e scala delle Wally.

## Prossimo componente

`CliffSurface`. Con la luce a posto, il difetto dominante è quello che il critico misurava dal round 7: la roccia non ha **modulazione a piccola scala** — energia di bordo locale 1,2-1,9 contro 12-29 delle fotografie. Sono gusci lisci con banding di quad. È l'unico componente eroe mai schedulato.

## Stato

Pilota chiuso a due round su tre. Il terzo girerebbe sullo stesso protocollo e non testa niente di nuovo. Le conclusioni stanno in `PROTOCOL-v2.md` e in `CONVENTIONS-delta.md`.

Costo totale builder: 144 minuti di parete, 735k token, 429 tool call, per un componente su nove.


---

# Rounds 15–31 — reconstructed from the commit record

The lead stopped updating this file at round 14 and the build ran to 31. A closing paper audit found that gap and could only read rounds 15–31 from commit bodies. This section closes it. One line per round: what it did, and the finding worth keeping.

| # | component | the finding |
|---|---|---|
| 15 | Wreck proportions | The critic's 40 px figure measurement refuted: shoulder-to-sole alone spans 43.5 px. Freeboard was 1.25–1.36× too deep at four stations because heights were read off image y without dividing by each station's own px/m — and the photograph's ratio varies 1.6:1 along the hull, so one number misleads. |
| 16 | FlyCamera | `insideRock()` and the cliff mesh disagree: the analytic monotone hull stands metres inland under overhangs, and from inside a thin lofted sheet, pushing to the nearest point crosses to the other side. 52 boosted flights, 0/52 resting inside rock. |
| 17 | Yachts | A quarter of both drafts was missing (−1.744 m against a stated 2.30), and under-keel clearance had been reported against the stated figure. The small boat's apparent shortness is projection: 17° off end-on projects 3.59 m of 12.2. |
| 18 | Conditions panel | `__navRegress()` — 520 keys in one call. Re-bake measured at 56 ms against the lead's quoted 493, because the sky-visibility loop does not depend on the sun and was split out. |
| 19 | Activity density | With incommensurate periods two crossing loops eventually coincide, so no phase assignment saves them: one period, phases solved by coordinate descent. |
| 20 | Polish | At 93.6 m off the beach the best scope available anywhere in the cove is 2.46:1 — the 6 m contour never reaches. And the sawtooth is not tessellation: the chord error is 0.17 px, and the periodogram finds `talusAt`'s own two sines. |
| 21 | Yaw and talus | The lead's revert cost the scope: 3.99:1 → 1.37:1, anchor from 6.01 m to 17.50 m down the drop-off. Recorded as the trade it is. |
| 22 | `yacht-large` framing | The side was solved from the sun and the offset was four literals, three abaft the beam. Round 17's albedo needed no re-solving — it lands within one 8-bit level once the framing is right. |
| 23 | Fish | Submerged objects composited into the water before the Fresnel. Proven on a handle the builder did not write: the small yacht's underwater hull went from luminance 71.1 (sd 62.6) to 22.1 (sd 11.7). |
| 24 | Snorkellers | Every metre of every route re-walked at 1 m: 1,024.7 m, 0 failing metres. `active: 0` was the density gate, not a broken spawn — the lead's own verification criterion required it. |
| 25 | Living layer visible | Seven zero-pixel fish readings become none. The fin was two independent defects: a split plane 0.168 m below the real surface, and a refraction warp over-stating depth sixteenfold. |
| 26 | Small craft, crew, turtle | A 4.3 m kayak cuts the corner its stem rounded — the centreline held 40.3 m of exclusion while the swept hull held 38.69. And every registered camera was a function of the fleet's schedule. |
| 27 | Below the surface | Both causes were misattributed: the collapse was the near plane (2.3° of depression at +0.02 m), and the sky under the sea was the gap below the horizon where the seafloor mesh ends. `gl.finish()` does not finish in a hidden pane — every frame cost quoted from one is void. |
| 28 | Vegetation, housekeeping | Tree spurge declined because it is summer-deciduous: at this hour the coppery dome does not exist. Under `flatShading` three takes the normal from screen derivatives and does not flip it by `gl_FrontFacing`, so a reversed winding lit every plant from inside. |
| 29 | Rain, caustic coupling | The wake's Laplacian derived rather than modelled — both phase gradients have magnitude exactly `B.w`. Water mean luminance 177.884 on against 177.889 off: it redistributes light and adds none. |
| 30 | The fleet rebuilt | Counted from the photograph at 6–14×: the kaiki exists and is painted white, not varnished teak. Three latent bugs that would have broken silently on any roster change. |
| 31 | Six declared items | The brief's rainbow over the mouth is unreachable at every hour the panel reaches: the primary crown stands at −2.6° and the secondary behind 200 m of rock. |

## The closing audit

A blind paper audit of `BRIEF.md` against this record: **82 delivered, 14 partial, 11 declined with a measured reason, 44 missing.** Its own two caveats: this file stopped at round 14, so rounds 15–31 were readable only from commits; and round 31's six items are named nowhere, so six closures could not be attributed.

Part of the missing list is a documentation failure rather than a build failure — round 28 built eight species and the record names one. The remainder is real and is round 32's gap.
