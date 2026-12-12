+++
title = "NVIS och antenner för närområdet"
url = "/krissamband/nvis/"
description = "Så täcker en låg dipol på 80, 60 och 40 meter Dalarna och stora delar av Sverige: vad NVIS är, val av band dag och natt, antennhöjd, praktiska antenner och tips för portabelt."
weight = 10
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
+++

När mobilnät och internet inte fungerar är det sällan DX jag behöver. Det jag behöver är en pålitlig förbindelse inom Dalarna och till närliggande delar av Sverige. För det passar kortvåg på de låga banden, med en antenn som strålar brant uppåt i stället för mot horisonten. Det kallas NVIS. Den här sidan förklarar vad det är, hur jag väljer band och hur en enkel, låg antenn kan sättas upp, särskilt när jag är ute portabelt med QRP och mest kör CW.

Sidan hör ihop med [E-post](/krissamband/epost/) och [Chatt](/krissamband/chatt/), som beskriver vad man gör över förbindelsen, med [Reservkraft](/krissamband/reservkraft/), som beskriver strömmen, och med [Frekvenser och passningstider](/krissamband/frekvenser/), som beskriver var och när man lyssnar.

## Vad är NVIS?

NVIS står för *Near Vertical Incidence Skywave*, på svenska ungefär rymdvåg med nästan lodrät infallsvinkel. Signalen skickas nästan rakt upp, reflekteras i jonosfären och kommer ner igen i ett område runt sändaren, ungefär som under ett paraply. Det är vanlig rymdvåg, men med en antenn och ett band som valts för att täcka närområdet i stället för långa avstånd.

På högre band, som 20 meter, går signalen upp i en flackare vinkel och landar först långt bort. Närområdet hamnar då i en tyst zon där ingen hör en. På de låga banden, och med en antenn som strålar högt, fylls den zonen i. Jag beskriver bakgrunden, och varför en frekvens bara studsar tillbaka om den ligger under jonosfärens kritiska frekvens, på sidan [MUF och jonosfären](/om/amatorradio/muf-och-jonosfaren/).

### Hur långt når det?

Källorna anger inte exakt samma siffra:

- En studie från Radiocommunications Agency Netherlands och Twente-universitetet utgår från ett sammanhängande täckningsområde med minst 150 km radie runt sändaren, på frekvenser mellan ungefär 3 och 10 MHz. Studien räknar med 100 W och en halvvågsdipol.
- Wikipedia sammanfattar användbar räckvidd som 0–650 km (0–400 engelska mil).

Jag räknar därför försiktigt med några hundra kilometer och hoppas inte på mer. Hur långt det räcker en viss dag beror på frekvens, tid på dygnet, solaktivitet och antenn.

Avstånden nedan är fågelvägen från Borlänge och har räknats ut av mig från ungefärliga koordinater, så de är avrundade och bara en fingervisning:

| Ort | Avstånd från Borlänge (ungefär) |
| --- | --- |
| Falun | 20 km |
| Mora | 75 km |
| Sälen | 140 km |
| Karlstad | 165 km |
| Flen (SK5UM) | 170 km |
| Särna | 180 km |
| Stockholm | 195 km |
| Sundsvall | 235 km |
| Oslo | 265 km |
| Östersund | 300 km |
| Göteborg | 365 km |
| Umeå | 450 km |
| Malmö | 560 km |

Hela Dalarna ligger inom ungefär 250 km från Borlänge (Grövelsjön i norr är ungefär så långt bort). Stockholm, Göteborg, Östersund och Sundsvall ligger inom några hundra kilometer, medan Malmö och Umeå hamnar vid kanten av det som NVIS kan klara. Kiruna, på drygt 850 km, ligger utanför.

## Vilka band och varför?

NVIS fungerar bäst på de låga banden, där frekvensen ligger under jonosfärens kritiska frekvens men ändå är hög nog att inte dämpas för mycket av de lägre skikten. I praktiken blir det frekvenser mellan ungefär 2 och 10 MHz, och för mig:

- **80 m** (3,5–3,8 MHz i Sverige). Det är kvälls- och nattbandet.
- **60 m** (5,3515–5,3665 MHz). Det ligger mellan de två andra. I Sverige är högsta effekt 15 W e.i.r.p. ([PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/), 46 §), vilket räcker gott för QRP men inte lämnar utrymme för mer effekt.
- **40 m** (7,0–7,2 MHz). Det är dagbandet.

### Dag och natt

Tumregeln från Dean Straw, N6BV, i QST är 40 m på dagen och 80 m på natten. Wikipedia anger samma sak för mellanbreddgrader: ungefär 3,5 MHz på natten och 7 MHz på dagen. Vid låg solaktivitet kan 160 m (1,8 MHz) behövas en vinternatt.

| Tid | Band att börja med | Varför |
| --- | --- | --- |
| Dag | 40 m (7,0–7,2 MHz) | Jonosfären är tätare och reflekterar högre frekvenser. 80 m dämpas mycket på dagen. |
| Mellantid, till exempel gryning och skymning | 60 m (5,3515–5,3665 MHz) eller växla mellan 40 och 80 m | Kritiska frekvensen sjunker och stiger, så bästa band byts. |
| Kväll och natt | 80 m (3,5–3,8 MHz) | Kritiska frekvensen sjunker, 40 m kan då gå över huvudet på närområdet. |
| Vinternatt, låg solaktivitet | 80 m, ibland 160 m | Kritiska frekvensen kan sjunka under 3,5 MHz. |

Wikipedia rekommenderar att man väljer en frekvens ungefär 15 % under den kritiska frekvensen. Det är samma tanke som 85 %-regeln på MUF-sidan. Den som vill kolla aktuell kritisk frekvens kan titta på jonosondsdata och kartor för Europa, men tumregeln ovan räcker långt.

Två IARU-frekvenser för nödtrafik ligger just på de här banden: 3 760 kHz på 80 m och 7 110 kHz på 40 m. Se [Frekvenser och passningstider](/krissamband/frekvenser/).

## Antennens höjd

För NVIS gäller något som känns bakvänt: en låg antenn är bra. Den vågräta antennen ska sitta ungefär 0,1–0,25 våglängder över marken. Då reflekteras en stor del av energin från marken och går uppåt, vilket är precis vad NVIS vill ha. En hög antenn, som är bra för DX, strålar för flackt.

Wikipedia anger höjden 1/20 till 1/4 våglängd och att ungefär 1/5 är bäst vid sändning. Den holländska studien kom fram till en optimal sändarhöjd på 0,18–0,22 våglängder över jordbruksmark och uppmätte en förlust på 12 dB när antennen sänktes till 0,02 våglängder. För mottagning såg de ett optimum nära 0,16 våglängder, och 2–7 dB sämre signal-brusförhållande när den sänktes till 0,02.

Det här blir höjderna för mina band. Våglängden är uträknad som 300/f, och halvvågsdipolens längd som ungefär 143/f meter. Längden är en startpunkt som måste trimmas på platsen.

| Band | Exempelfrekvens | Våglängd | Höjd 0,1–0,25 λ | Halvvågsdipol (ungefär) |
| --- | --- | --- | --- | --- |
| 80 m | 3,6 MHz | 83 m | 8–21 m | 40 m |
| 60 m | 5,36 MHz | 56 m | 6–14 m | 27 m |
| 40 m | 7,1 MHz | 42 m | 4–10 m | 20 m |

Dean Straws siffror är mer jordnära. Han räknar för portabelt bruk med en tvåbands dipol för 80 och 40 m som hängs högre än ungefär 3 m, eller en inverted V med centrum på ungefär 6 m. Fast räknar han med ungefär 9 m för en 40 m-dipol och ungefär 18 m för en 80 m-dipol. En dipol 0,6 m över marken var enligt hans beräkningar ungefär 9 dB sämre än en inverted V med centrum på 6 m.

Det betyder att det är värt att få upp tråden några meter, men att det inte behöver vara perfekt. Är man tvungen att vara lägre är det bättre att vara på 2–3 m än på 0,5 m.

## Praktiska antenner

- **Låg dipol eller inverted V.** Det är den enkla lösningen. Inverted V behöver bara en mast i mitten, och ändarna lutar ner mot marken. Ett par vågräta trådar fungerar bra så länge de inte sitter alldeles vid marken.
- **Tvåbandsdipol för 80 och 40 m.** Straw räknar med en sådan för portabelt bruk. Poängen är att man kan växla mellan dag- och nattband utan att byta antenn.
- **Lodrät piska.** Den är sämre för NVIS, eftersom den har ett nollställe rakt upp. Den holländska studien nämner att bilpiskor presterar dåligt för NVIS av just det skälet.
- **Bredbandiga antenner med motstånd.** Straw berättar att motståndsbelastade T2FD-antenner ofta strålade för lite på 40 och 80 m efter orkanen Katrina, och att enkla tvåbands inverted V fungerade pålitligare.
- **Reflektortråd under dipolen.** En tråd på marken under antennen kan ge några dB extra, enligt Wikipedia mellan ungefär 2 och 6 dB beroende på källa. Det är en förbättring att fundera på om marken är dålig, men inte ett måste.

### Chameleon-antennerna

Jag har Chameleon CHA LEFS4010, CHA LEFS8010 och CHA Feather, och de är gjorda för portabelt bruk. Om en sådan antenn fungerar bra för NVIS beror på hur den hängs, inte på namnet: det är den vågräta tråden på låg höjd, i storleksordningen tabellen ovan, som gör jobbet. Vilka band och uppsättningar varje modell är gjord för står i tillverkarens manualer. Jag redovisar inga egna mätningar här och påstår därför inget om hur de presterar för NVIS. Läs mer om vad jag har på sidan [Utrustning](/about/utrustning/).

## Tips för portabelt

- **Bestäm band före avfärd.** Titta på tiden på dygnet och välj 40 m på dagen och 80 m på kvällen. Har du en tvåbands dipol kan du växla på plats.
- **Räkna ut tråden hemma.** Använd tabellen ovan som start, klipp lite för långt och trimma på plats. En inverted V blir något kortare än en vågrät dipol.
- **Få upp centrum några meter.** En glasfibermast på ungefär 6 m räcker för att komma upp till nivån Straw räknar med portabelt. Träd, stolpar och staket fungerar också.
- **Håll ändarna utom räckhåll.** Ändarna på en låg dipol sitter nära marken. Straw varnar för att en alldeles låg antenn lätt blir en snubbeltråd, och att det kan ge RF-brännskador om man rör vid den under sändning. Markera ändarna och spänn dem i bandslingor som syns.
- **Matning och brus.** Lägg matarkabeln så att den inte hänger i antennen, och sätt gärna en strömdämpare (mantelvågsspärr) vid matningspunkten. Placera antennen bort från hus och elektronik. Brus är ofta det som begränsar på de låga banden, och det gäller att ha en tyst plats. Batteridrift är ofta tystare än nätaggregat, se [Reservkraft](/krissamband/reservkraft/).
- **QRP.** Siffrorna ovan räknas med 100 W. Med QRP har jag mindre marginal, så antennhöjd och tyst plats betyder mer. CW med smalt filter hjälper mot bruset.
- **Båda ändar behöver NVIS.** Wikipedia påpekar att det är stor skillnad om också motstationen har en NVIS-antenn. Kom därför överens i förväg om band och tid, se [Frekvenser och passningstider](/krissamband/frekvenser/).
- **Prova i förväg.** SSA:s JS8Call- och Winlink-övningar på 7 110 kHz är ett tillfälle att höra hur 40 m fungerar inom Sverige. SK5UM i Flen, ungefär 170 km från Borlänge, är ett exempel på en Winlink-station inom NVIS-avstånd, se [E-post](/krissamband/epost/). Kontrollera aktuell gateway-lista innan du räknar med den.

## Se också

- [Frekvenser och passningstider](/krissamband/frekvenser/)
- [Familj och grannar](/krissamband/familj-och-grannar/)
- [E-post](/krissamband/epost/) och [Chatt](/krissamband/chatt/)
- [Reservkraft](/krissamband/reservkraft/)
- [Komradio](/krissamband/lathundar/komradio/)
- [MUF och jonosfären](/om/amatorradio/muf-och-jonosfaren/)
- [Lathundar](/krissamband/lathundar/)
- [Krissamband, översikt](/krissamband/)

## Källor

- Dean Straw, N6BV, [What's the Deal About NVIS?](https://www.arrl.org/files/file/QST%20Binaries/Straw1205.pdf), QST, december 2005. Tumregel dag och natt, höjder för portabelt och fast, varning för mycket låga antenner, erfarenheter efter Katrina.
- B. A. Witvliet m.fl., [Near Vertical Incidence Skywave Propagation: Elevation Angles and Optimum Antenna Height for Horizontal Dipole Antennas](https://doi.org/10.1109/MAP.2015.2397071), IEEE Antennas and Propagation Magazine, februari 2015. Täckning med minst 150 km radie, optimal antennhöjd, förlust vid låg antenn.
- Wikipedia, [Near vertical incidence skywave](https://en.wikipedia.org/wiki/Near_vertical_incidence_skywave). Räckvidd 0–650 km, frekvensval, antennhöjd 1/20–1/4 våglängd, reflektortråd.
- PTS, [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/), 46 §: 60 m-bandet 5,3515–5,3665 MHz, 15 W e.i.r.p.
- Avstånden från Borlänge är egna beräkningar med storcirkelformeln från ungefärliga koordinater.
