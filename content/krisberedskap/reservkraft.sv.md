+++
title = "Reservkraft"
url = "/krisberedskap/reservkraft/"
aliases = ["/krissamband/reservkraft/"]
description = "Reservkraft för amatörradio: strömförbrukning, energibudget, LiFePO4-batterier, solceller, kontakter, generator och tumregler för krissamband."
weight = 3
summary = "Strömförbrukning, energibudget, LiFePO4-batterier, solceller och hur länge min reservkraft räcker."
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

{{< reservkraft-meters left="/img/matare-sv.svg" leftAlt="Reservkraftmätare med nålen på 30 dagar" right="/img/matare-forlaggning-sv.svg" rightAlt="Förläggningsmätare med nålen på 34 dagar" caption="Min egen beredskap just nu: reservkraft för cirka 30 dagar och förläggning för cirka 34 dagar. Mat och vatten finns på [Hemberedskap](/krisberedskap/hemberedskap/)." >}}

En radio som går på 12 V kan fortsätta fungera när elnätet och mobilnäten ligger nere. Det är en av anledningarna till att radioamatörer har en plats i krisberedskapen. Men det förutsätter att strömförsörjningen är genomtänkt och testad i förväg. Den här sidan samlar det jag tycker är bra att veta om reservkraft för amatörradio. För hur man sedan kommunicerar finns sidorna [E-post](/krisberedskap/krissamband/epost/) och [Chatt](/krisberedskap/krissamband/chatt/).

## Varför reservkraft?

Vid ett längre strömavbrott slutar det mesta som är beroende av el att fungera, och efter ett tag även mobilnät och internet. En portabel eller hembyggd radiostation som drivs från ett batteri är då oberoende av elnätet. QRP-radioapparater drar lite ström, så ett måttligt batteri räcker länge. Det gör det möjligt att skicka meddelanden, lyssna på information och hålla kontakt när annat inte fungerar.

## Strömförbrukning

Hur länge ett batteri räcker beror på hur mycket utrustningen drar, och det skiljer mycket mellan mottagning och sändning. Här är tillverkarnas egna uppgifter för några av mina radioapparater:

| Radio | Mottagning | Sändning |
| --- | --- | --- |
| Elecraft KX2 | 150 mA typiskt (belysning och förförstärkare av, ingen signal), ned till 135 mA | 1–2 A typiskt |
| Icom IC-705 (13,8 V) | 0,3 A i standby, 0,5 A vid max ljud (typiskt) | mindre än 3 A vid 10 W |
| Lab599 TX-500MP | upp till 100 mA (med belysning, utan förförstärkare, ingen signal) | 1–3 A |
| Kenwood TH-D75 (13,8 V) | 155 mA med brusspärren stängd, 260 mA vid märkuteffekt på ljudet | 1,4 A på hög effekt (5 W) |

Tillverkarna mäter under olika förhållanden, så siffrorna går inte att jämföra exakt med varandra. Som tumregel ligger QRP-radioapparaterna på ungefär 0,1–0,5 A vid mottagning och ungefär 1–3 A vid sändning med 10 W.

En station på 100 W drar betydligt mer. FlexRadio anger för FLEX-8000-serien att det krävs 13,8 V och 25 A för att sända med full effekt (nominellt 100 W), och rekommenderar ett nätaggregat som klarar minst 25 A kontinuerligt. För en grov energibudget kan man räkna med storleksordningen 20 A vid sändning, men det är en uppskattning och inte en tillverkarsiffra.

Glöm inte det som sitter runt radion: dator, modem, belysning och laddare drar också ström.

## Energibudget

Ett enkelt exempel för en QRP-station. Jag antar 0,3 A vid mottagning och 2,5 A vid sändning, och att radion används 8 timmar per dag. Siffrorna är valda som exempel inom intervallen ovan.

Medelförbrukningen beräknas som:

*medelström = andel sändning × sändström + andel mottagning × mottagningsström*

| Förhållande sändning/mottagning | Beräkning | Medelström | Per dag (8 h) | 20 Ah räcker |
| --- | --- | --- | --- | --- |
| 1:4 (20 % sändning) | 0,2 × 2,5 + 0,8 × 0,3 | 0,74 A | 5,9 Ah | ca 27 h användning, drygt 3 dagar |
| 1:9 (10 % sändning) | 0,1 × 2,5 + 0,9 × 0,3 | 0,52 A | 4,2 Ah | ca 38 h användning, nästan 5 dagar |

Exempel på hur länge batteriet räcker vid 1:4: 20 Ah / 0,74 A ≈ 27 timmar, och 27 / 8 ≈ 3,4 dagar med 8 timmars användning per dag.

Räkna med marginal. Batteriets användbara kapacitet, kyla, ålder och annan utrustning gör att det i praktiken blir mindre. Ett CW-QSO innebär att man sänder ungefär halva tiden under själva kontakten, så förhållandet beror mycket på hur man kör.

## Batterier

**Varför LiFePO4.** Litiumjärnfosfat-batterier (LiFePO4) är lätta i förhållande till kapaciteten och håller spänningen jämn under urladdningen. Många har ett inbyggt skyddssystem (BMS) som skyddar mot överladdning, djupurladdning och kortslutning. Kontrollera vad som gäller för just ditt batteri.

**Laddning.** Använd en laddare som är avsedd för LiFePO4. Ladda inte ett vanligt LiFePO4-batteri när det är kallare än 0 °C. Batteriets skyddssystem brukar stoppa laddningen tills cellerna blivit varmare, men ta in batteriet i värmen först.

**Förvaring.** Förvara batteriet torrt och bortkopplat från laster och laddare. För långtidsförvaring rekommenderas ofta ungefär halvladdat, och att man kontrollerar och laddar med några månaders mellanrum. Följ tillverkarens anvisningar.

**Säkringar.** Sätt en säkring nära batteriet, i plusledningen. Säkringen skyddar kabeln om det blir kortslutning längre fram i installationen.

## Solceller

En solpanel på 50–100 W med en laddningsregulator kan hålla batteriet laddat under en längre period utan elnät. En MPPT-regulator utnyttjar panelen bättre än enklare regulatorer, särskilt när ljuset varierar.

I svensk vinter är det realistiskt att räkna med lite. Dagarna är korta, solen står lågt och panelen kan vara täckt av snö. Solceller är ett bra komplement, men räkna inte med att de ensamma håller stationen igång mitt i vintern. Ha batterikapacitet som räcker och en annan väg att ladda.

## Kontakter och fördelning

Anderson Powerpole är en vanlig standard för 12 V inom amatörradion. Rött används för plus och svart för minus. Om alla kablar och apparater har samma kontakt och samma polaritet går det snabbt att koppla om, och man slipper leta adaptrar när det är bråttom.

En fördelningsbox med säkringar och flera utgångar gör det lätt att koppla in radio, laddare och tillbehör på ett ordnat sätt.

## Generator eller bil

Ett elverk kan ladda batterierna eller driva ett nätaggregat under ett långt avbrott. Vissa inverterelverk, särskilt enklare modeller, kan ge störningar på HF, särskilt på de lägre banden. Ett nätfilter vid elverkets uttag och avstånd mellan elverket och antennen kan hjälpa. Testa i förväg hur mycket störningar ditt elverk ger.

Bilen kan också användas som strömkälla, men tänk på att ett startbatteri inte är gjort för att laddas ur djupt, och att motorn inte bör gå i ett slutet utrymme. Följ anvisningarna för bilen och batteriet.

## Interna batterier

Flera portabla radioapparater kan drivas från ett eget batteri:

- **IC-705:** batteriet BP-272 är ett litiumjonbatteri på 7,4 V och 2000 mAh (typiskt). Med batteriet ger radion högst 5 W, och Icom anger ungefär 3 timmars drifttid vid förhållandet sändning/mottagning/standby 1:1:8.
- **KX2:** det interna batteriet KXBT2 är ett litiumjonbatteri på 11 V och 2,6 Ah, och Elecraft anger upp till 8 timmars typisk användning.
- **TH-D75:** batteriet KNB-75LA är ett litiumjonbatteri på 7,4 V och 1820 mAh. Kenwood anger ungefär 6 timmars drifttid på hög effekt.

De interna batterierna är smidiga, men har begränsad kapacitet. För längre drift behövs ett externt batteri.

## Min egen setup

**Mitt mål.** Mitt mål är att ha beredskap för cirka 30 dagar, både när det gäller kriskommunikation och allt annat som behövs för att klara sig bra på egen hand: mat, vatten och övrigt.

**Mat och vatten.** Utan mat och vatten spelar elektrisk reservkraft ingen roll, så se till att du har så att du klarar dig. För mitt hushåll ligger vi just nu på cirka 22 dagars matförråd, så vi ska anstränga oss lite till för att förlänga det med någon vecka.

**Förläggning.** För värmen har vi ved så att det räcker till cirka 20 dagars uppvärmning i huset. Om huset inte fungerar har vi också ett Tentipi Safir 9 med dieselkamin, och diesel så att det räcker för två veckors uppvärmning. Tillsammans blir det ungefär 34 dagar, så där har vi lite marginal till målet på 30 dagar.

**Hemma.** Vid hemmastationen har jag fyra LiFePO4-batterier på 100 Ah vardera.

**Portabelt.** Portabelt har jag ett LiFePO4-batteri på 100 Ah och ett på 50 Ah. Utöver det har jag flera olika mindre Bioenno-batterier.

**Uppladdning.** För att ladda batterierna har jag några stationära solceller från EcoFlow och flera portabla solceller från PowerFilm.

**När solen inte lyser.** Då har jag ett Honda-elverk som går på bensin och ett EcoFlow-elverk som går på bensin eller gasol.

En grov jämförelse med energibudgeten ovan: fyra batterier på 100 Ah blir nominellt 400 Ah hemma. Jämfört med QRP-exemplet på ungefär 4–6 Ah per dag är det mycket marginal. Det är en grov räkning som inte tar hänsyn till användbar kapacitet, andra förbrukare eller hur mycket solcellerna och elverken hinner ladda.

### Hur länge räcker mina batterier?

Här räknar jag på hur länge batterierna räcker med ungefär 2 timmars radio per dag, utan någon uppladdning. Det är värsta fallet, när det varken finns sol eller elverk.

**Antaganden**

- **Användbar kapacitet:** 90 % av den nominella för LiFePO4. Hemma blir det 0,9 × 400 = 360 Ah, portabelt 0,9 × 150 = 135 Ah.
- **Sändning och mottagning:** samma förhållande som i exemplet ovan, 1:4 (20 % sändning) och 1:9 (10 % sändning). Medelströmmen räknas på samma sätt.
- **Hemma:** min FlexRadio FLEX-8400, alltså en station på 100 W. Jag räknar med ungefär 20 A vid sändning (uppskattningen ovan) och ungefär 2 A vid mottagning. Mottagningsströmmen är en uppskattning, eftersom jag inte har hittat någon tillverkarsiffra för den. FlexRadio styrs med en dator, så jag räknar också med dator och tillbehör på ungefär 30 W i snitt under de 2 timmarna, vilket motsvarar ungefär 2,5 A vid 12 V.
- **Portabelt:** TX-500MP med 0,1 A vid mottagning och 2,5 A vid sändning med 10 W. Till det en laptop på ungefär 30 W i snitt, alltså ungefär 2,5 A vid 12 V, via en DC-adapter. Drivs laptopen på 230 V via en växelriktare tillkommer växelriktarens förluster.

| Uppställning | Förhållande | Medelström | Per dag (2 h) | Användbart | Räcker |
| --- | --- | --- | --- | --- | --- |
| Hemma, FLEX-8400 + dator | 1:4 | 5,6 + 2,5 = 8,1 A | 16,2 Ah | 360 Ah | ca 22 dagar (ca 3 veckor) |
| Hemma, FLEX-8400 + dator | 1:9 | 3,8 + 2,5 = 6,3 A | 12,6 Ah | 360 Ah | ca 29 dagar (ca 4 veckor) |
| Portabelt, TX-500MP + laptop | 1:4 | 0,58 + 2,5 = 3,1 A | 6,2 Ah | 135 Ah | ca 22 dagar (ca 3 veckor) |
| Portabelt, TX-500MP + laptop | 1:9 | 0,34 + 2,5 = 2,8 A | 5,7 Ah | 135 Ah | ca 24 dagar (drygt 3 veckor) |

**Hemma, beräkning vid 1:4:** radion drar i medel 0,2 × 20 + 0,8 × 2 = 5,6 A. Med datorn blir det 5,6 + 2,5 = 8,1 A, och på 2 timmar 8,1 × 2 = 16,2 Ah per dag. Då räcker batterierna 360 / 16,2 ≈ 22 dagar.

**Portabelt, beräkning vid 1:4:** radion drar i medel 0,2 × 2,5 + 0,8 × 0,1 = 0,58 A. Med laptopen blir det 0,58 + 2,5 ≈ 3,1 A, och på 2 timmar ungefär 6,2 Ah per dag. Då räcker batterierna 135 / 6,2 ≈ 22 dagar. Laptopen står för ungefär 80 % av förbrukningen (2,5 av 3,1 A), så det är den som avgör hur länge det räcker portabelt.

Om man bara räknar med 80 % användbar kapacitet blir det ungefär 10 % kortare tid, alltså runt 20 dagar i stället för 22. Med solcellerna och elverken räcker det längre, så länge de hinner ladda mer än det som används. Tänk också på att batterierna kan behövas till annat än radion, till exempel belysning, och att det blir mindre vid kyla.

Vid 2 timmars radio per dag räcker batterierna alltså ungefär 3–4 veckor utan uppladdning. Det är solcellerna och elverken som tar mig hela vägen till mitt mål på 30 dagar.

## Tumregler

- **Testa hela kedjan.** Stäng av strömmen några gånger om året och kör radion på reservkraft, från batteri till antenn. Då märker du vad som saknas.
- **Håll batterierna laddade.** Ett tomt batteri hjälper inte när det behövs.
- **Ha en checklista.** Skriv ner vad som ingår, var det finns och hur det kopplas ihop, så att det går att använda även när det är stressigt.

## Se också

- [E-post](/krisberedskap/krissamband/epost/) – e-post över radio med Winlink
- [Chatt](/krisberedskap/krissamband/chatt/) – JS8Call och VarAC
- [Lathundar](/krisberedskap/krissamband/lathundar/)

## Källor

- [Elecraft KX2](https://elecraft.com/products/kx2-ssb-cw-data-80-10-m-transceiver)
- [Icom IC-705, broschyr (PDF)](https://www.icomeurope.com/wp-content/uploads/2020/08/IC-705_BRO_ENG_A4_20200731.pdf)
- [Lab599 TX-500MP, manual (PDF)](https://downloads.lab599.com/TX500MP/Lab599-TX500MP-User-Manual-EN.pdf)
- [Kenwood TH-D75A, specifikationer](https://www.kenwood.com/usa/com/amateur/th-d75a/spec.html)
- [FlexRadio FLEX-8000, hårdvarumanual (PDF)](https://edge.flexradio.com/www/offload/20241127074719/FLEX-8000-Hardware-Reference-Manual-v1.0.pdf)
