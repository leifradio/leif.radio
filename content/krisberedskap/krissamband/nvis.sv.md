+++
title = "NVIS och antenner för närområdet"
url = "/krisberedskap/krissamband/nvis/"
aliases = ["/krissamband/nvis/", "/krisberedskap/nvis/"]
description = "Så täcker en låg dipol på 80, 60 och 40 meter Dalarna och stora delar av Sverige: vad NVIS är, val av band dag och natt, antennhöjd, praktiska antenner och tips för portabelt."
weight = 10
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

När mobilnät och internet inte fungerar är det sällan DX jag behöver. Det jag behöver är en pålitlig förbindelse inom Dalarna och till närliggande delar av Sverige. För det passar kortvåg på de låga banden, med en antenn som strålar brant uppåt i stället för mot horisonten. Det kallas NVIS. Den här sidan förklarar vad det är, hur jag väljer band och hur en enkel, låg antenn kan sättas upp, särskilt när jag är ute portabelt med QRP och mest kör CW.

Sidan hör ihop med [E-post](/krisberedskap/krissamband/epost/) och [Chatt](/krisberedskap/krissamband/chatt/), som beskriver vad man gör över förbindelsen, med [Reservkraft](/krisberedskap/reservkraft/), som beskriver strömmen, och med [Frekvenser och passningstider](/krisberedskap/krissamband/frekvenser/), som beskriver var och när man lyssnar.

## Vad är NVIS?

NVIS står för *Near Vertical Incidence Skywave*, på svenska ungefär rymdvåg med nästan lodrät infallsvinkel. Signalen skickas nästan rakt upp, reflekteras i jonosfären och kommer ner igen i ett område runt sändaren, ungefär som under ett paraply. Det är vanlig rymdvåg, men med en antenn och ett band som valts för att täcka närområdet i stället för långa avstånd.

På högre band, som 20 meter, går signalen upp i en flackare vinkel och landar först långt bort. Närområdet hamnar då i en tyst zon där ingen hör en. På de låga banden, och med en antenn som strålar högt, fylls den zonen i. Jag beskriver bakgrunden, och varför en frekvens bara studsar tillbaka om den ligger under jonosfärens kritiska frekvens, på sidan [MUF och jonosfären](/om/amatorradio/muf-och-jonosfaren/).

### Hur långt når det?

Jag räknar försiktigt med några hundra kilometer och hoppas inte på mer. Hur långt det räcker en viss dag beror på frekvens, tid på dygnet, solaktivitet och antenn.

{{< figure src="/img/nvis-karta-sv.svg" alt="Karta över Sverige med tre ringar runt Borlänge på 150, 300 och 500 km: sämre, normalt och bra läge för NVIS" >}}

Avstånden nedan är fågelvägen från Borlänge:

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

Hela Dalarna ligger inom ungefär 250 km från Borlänge. Stockholm, Göteborg, Östersund och Sundsvall ligger inom några hundra kilometer, medan Malmö och Umeå hamnar vid kanten av det som NVIS kan klara. Kiruna, på drygt 850 km, ligger utanför.

## Vilka band och varför?

NVIS fungerar bäst på de låga banden, där frekvensen ligger under jonosfärens kritiska frekvens men ändå är hög nog att inte dämpas för mycket av de lägre skikten. I praktiken blir det frekvenser mellan ungefär 2 och 10 MHz, och för mig:

- **80 m** (3,5–3,8 MHz i Sverige). Det är kvälls- och nattbandet.
- **60 m** (5,3515–5,3665 MHz). Det ligger mellan de två andra. I Sverige är högsta effekt 15 W e.i.r.p. ([PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/), 46 §), vilket räcker gott för QRP men inte lämnar utrymme för mer effekt.
- **40 m** (7,0–7,2 MHz). Det är dagbandet.

### Dag och natt

Tumregeln är 40 m på dagen och 80 m på natten. Vid låg solaktivitet kan 160 m (1,8 MHz) behövas en vinternatt.

| Tid | Band att börja med | Varför |
| --- | --- | --- |
| Dag | 40 m (7,0–7,2 MHz) | Jonosfären är tätare och reflekterar högre frekvenser. 80 m dämpas mycket på dagen. |
| Mellantid, till exempel gryning och skymning | 60 m (5,3515–5,3665 MHz) eller växla mellan 40 och 80 m | Kritiska frekvensen sjunker och stiger, så bästa band byts. |
| Kväll och natt | 80 m (3,5–3,8 MHz) | Kritiska frekvensen sjunker, 40 m kan då gå över huvudet på närområdet. |
| Vinternatt, låg solaktivitet | 80 m, ibland 160 m | Kritiska frekvensen kan sjunka under 3,5 MHz. |

Två IARU-frekvenser för nödtrafik ligger just på de här banden: 3 760 kHz på 80 m och 7 110 kHz på 40 m. Se [Frekvenser och passningstider](/krisberedskap/krissamband/frekvenser/).

## Antennens höjd

För NVIS gäller något som känns bakvänt: en låg antenn är bra. Den vågräta antennen ska sitta ungefär 0,1–0,25 våglängder över marken. Då reflekteras en stor del av energin från marken och går uppåt, vilket är precis vad NVIS vill ha. En hög antenn, som är bra för DX, strålar för flackt.

Det här blir höjderna för mina band. Längden är en startpunkt som måste trimmas på platsen.

| Band | Exempelfrekvens | Våglängd | Höjd 0,1–0,25 λ | Halvvågsdipol (ungefär) |
| --- | --- | --- | --- | --- |
| 80 m | 3,6 MHz | 83 m | 8–21 m | 40 m |
| 60 m | 5,36 MHz | 56 m | 6–14 m | 27 m |
| 40 m | 7,1 MHz | 42 m | 4–10 m | 20 m |

## Praktiska antenner

- **Låg dipol eller inverted V.** Det är den enkla lösningen. Inverted V behöver bara en mast i mitten, och ändarna lutar ner mot marken. Ett par vågräta trådar fungerar bra så länge de inte sitter alldeles vid marken.
- **Tvåbandsdipol för 80 och 40 m.** Poängen är att man kan växla mellan dag- och nattband utan att byta antenn.
- **Vertikal.** Den är sämre för NVIS, eftersom den har ett nollställe rakt upp.
- **Bredbandiga antenner.** Antenner som klarar flera band utan att man byter tråd, till exempel Chameleon-antennerna nedan. Praktiskt när man växlar mellan dag- och nattband.
- **Radial under dipolen.** En tråd på marken under antennen kan ge några dB extra. Det är en förbättring att fundera på om marken är dålig, men inte ett måste.

### Chameleon-antennerna

Jag har Chameleon NVIS, CHA LEFS4010, CHA LEFS8010 och CHA Feather, och alla är gjorda för portabelt bruk. Chameleon NVIS är gjord just för det här. Läs mer om vad jag har på sidan [Utrustning](/om/utrustning/).

## Tips för portabelt

- **Bestäm band före avfärd.** Titta på tiden på dygnet och välj 40 m på dagen och 80 m på kvällen. Har du en tvåbands dipol kan du växla på plats.
- **Klipp antennwiren hemma.** Använd tabellen ovan som start, klipp lite för långt och trimma på plats. En inverted V blir något kortare än en vågrät dipol.
- **Få upp centrum några meter.** En glasfibermast på 6–10 m räcker bra för 40 och 60 m. På 80 m vill antennen gärna sitta lite högre, ungefär 8–21 m enligt tabellen ovan, men en lägre höjd fungerar som kompromiss. Träd, stolpar och staket fungerar också.
- **Håll ändarna utom räckhåll.** Ändarna på en låg dipol sitter nära marken. Markera gärna ändarna så ingen snubblar på dem.
- **Matning och brus.** Lägg matarkabeln så att den inte hänger i antennen, och sätt gärna en choke på antennsidan. Placera antennen bort från hus och elektronik. Brus är ofta det som begränsar på de låga banden, och det gäller att ha en tyst plats. Batteridrift är ofta tystare än nätaggregat, se [Reservkraft](/krisberedskap/reservkraft/).
- **QRP.** Med QRP har jag mindre marginal än en vanlig station på 100 W, så antennhöjd och tyst plats betyder mer. CW med smalt filter hjälper mot bruset.
- **Prova i förväg.** SSA:s JS8Call- och Winlink-övningar på 7 110 kHz är ett tillfälle att höra hur 40 m fungerar inom Sverige. SK5UM i Flen, ungefär 170 km från Borlänge, är ett exempel på en Winlink-station inom NVIS-avstånd, se [E-post](/krisberedskap/krissamband/epost/). Kontrollera aktuell gateway-lista innan du räknar med den.

## Se också

- [Frekvenser och passningstider](/krisberedskap/krissamband/frekvenser/)
- [Familj och grannar](/krisberedskap/familj-och-grannar/)
- [E-post](/krisberedskap/krissamband/epost/) och [Chatt](/krisberedskap/krissamband/chatt/)
- [Reservkraft](/krisberedskap/reservkraft/)
- [Komradio](/krisberedskap/krissamband/lathundar/komradio/)
- [MUF och jonosfären](/om/amatorradio/muf-och-jonosfaren/)
- [Lathundar](/krisberedskap/krissamband/lathundar/)
- [Krissamband, översikt](/krisberedskap/krissamband/)
