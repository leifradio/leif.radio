+++
title = "Chatt"
url = "/krisberedskap/krissamband/chatt/"
aliases = ["/krissamband/chatt/", "/krisberedskap/chatt/"]
description = "Så chattar du med tangentbordet över HF med JS8Call och VarAC: vad det är, inställningar, frekvenser, jämförelse, första QSO och regler."
weight = 7
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

Med JS8Call och VarAC kan du skriva meddelanden till andra radioamatörer över kortvåg, ungefär som i en chatt. Den här sidan är en introduktion till hur det fungerar och hur du kommer igång. Ordet "chatt" är en förenkling: båda programmen kan också skicka meddelanden som sparas och hämtas senare, och JS8Call kan dessutom reläa meddelanden via andra stationer. För e-post över radio, se sidan [E-post](/krisberedskap/krissamband/epost/).

## Vad är tangentbordschatt över HF?

I stället för att prata i mikrofonen skriver du text på datorn. Datorn omvandlar texten till toner som sänds ut av radion, och mottagarens dator omvandlar tonerna tillbaka till text. Det går att använda med låg effekt och fungerar ofta även när signalerna är svaga.

För krissamband är det användbart av flera skäl:

- **Tydligt.** Namn, platser, siffror och listor kommer fram exakt som de skrivits.
- **Skriftligt.** Det som tagits emot finns kvar på skärmen och kan sparas.
- **Låg effekt och svaga signaler.** Särskilt JS8Call är gjort för svaga signaler.
- **Ingen infrastruktur.** Stationerna pratar direkt med varandra över radio, utan internet eller mobilnät.

## JS8Call

JS8Call är ett gratis program med öppen källkod för Windows, macOS och Linux. Det kombinerar den robusta svagsignalsmoden FT8 med ett protokoll för meddelanden och nätverk. Programmet utvecklas i dag vidare som JS8Call-Improved. Det erbjuder chatt i realtid från tangentbord till tangentbord, sparade meddelanden i en inkorg, relä av meddelanden och automatiska stationsannonseringar. Hämta det från [js8call.com](https://js8call.com/).

**Hastigheter.** JS8Call har fem hastigheter. Långsammare hastigheter fungerar bättre vid svaga signaler:

| Hastighet | Period | Bandbredd | Ungefärlig hastighet |
| --- | --- | --- | --- |
| Slow | 30 s | 25 Hz | 8 WPM |
| Normal | 15 s | 50 Hz | 16 WPM |
| Fast | 10 s | 80 Hz | 24 WPM |
| JS8 40 (tidigare Turbo) | 6 s | 160 Hz | 40 WPM |
| JS8 60 | 4 s | 250 Hz | 60 WPM |

Bruksanvisningen rekommenderar att börja i Normal och gå upp i hastighet om förhållandena tillåter. De två snabbaste hastigheterna deltar inte i heartbeat-nätverket. Slå gärna på MULTI, så att programmet avkodar alla hastigheter samtidigt.

**Grupper.** `@ALLCALL` når alla som kan ta emot ditt meddelande. Egna grupper börjar med `@`, till exempel `@EMCOMM`. För att ett gruppmeddelande ska riktas till dig måste du lägga till gruppen i dina inställningar.

**Heartbeat.** Heartbeat är en automatisk utsändning med jämna mellanrum som visar att din station är igång. Andra stationer kan svara automatiskt, och på så sätt ser man vilka stationer som hör varandra.

**Relä.** Ett meddelande kan skickas via en mellanstation om du inte når mottagaren direkt. Formatet är `RELÄSIGNAL>MOTTAGARE>meddelande`.

**Inkorg.** Med `MSG TO: ANROPSSIGNAL meddelande` kan ett meddelande sparas hos en mellanstation för en mottagare som inte är igång. Mottagaren frågar efter sina meddelanden med `QUERY MSGS`.

**Position.** Via gruppen `@APRSIS` kan en station med internetanslutning vidarebefordra din position till APRS-nätet, till exempel med `@APRSIS GRID` följt av lokatorn.

**Frekvenser.** Bruksanvisningen anger bland annat dessa anropsfrekvenser (USB, dial):

| Band | Frekvens |
| --- | --- |
| 80 m | 3,578 MHz |
| 40 m | 7,078 MHz |
| 30 m | 10,130 MHz |
| 20 m | 14,078 MHz |
| 17 m | 18,104 MHz |
| 15 m | 21,078 MHz |

De ligger några kHz från FT8-frekvenserna. Undvik själva FT8-frekvenserna.

**Tidssynk.** JS8Call sänder i fasta tidsfönster, så datorns klocka måste gå rätt. Enligt bruksanvisningen kan klockan inte vara mer än ungefär två sekunder fel. Använd internet, NTP eller GPS för att ställa klockan. Programmet har också ett verktyg för att justera sin interna klocka efter signalerna i vattenfallet.

**Ljudnivåer.** Ställ utnivån så att radion drivs utan att ALC slår till. För hög nivå ger distorsion och gör signalen svår att avkoda. För mottagningen bör AGC vara av eller snabb, och innivån ställas så att mätaren i programmet visar ungefär 30–40 dB.

**Inställning, med IC-705 eller TX-500MP som exempel:**

1. Installera JS8Call och fyll i anropssignal och lokator.
2. Koppla radion till datorn. IC-705 har ett inbyggt USB-ljudkort och CAT över samma USB-kabel. TX-500MP kan kopplas via LiNK500MP, som ger ljud och CAT, trådlöst över Bluetooth eller via USB.
3. Välj rätt ljudenhet för in- och utgång i programmets ljudinställningar.
4. Ställ in CAT så att programmet kan styra frekvens och PTT, och testa.
5. Sätt radion i läge för digital trafik. På TX-500MP ska det stå DIG, annars sänds inget ljud ut.
6. Ställ datorns klocka rätt och välj frekvens, till exempel 7,078 MHz på 40 meter.
7. Justera ljudnivåerna enligt ovan.

## VarAC

VarAC är ett gratis program för radioamatörer som bygger på modemet VARA HF. Det är skrivet för Windows, men många kör det på Linux med Wine. En kontakt i VarAC är en uppkopplad förbindelse mellan två stationer: VARA kontrollerar varje datablock och begär omsändning av det som kommit fram fel, så texten kommer fram komplett eller så rapporterar förbindelsen ett fel. Hämta VarAC från [varac-hamradio.com](https://www.varac-hamradio.com/) och VARA HF från [VARA:s webbplats](https://rosmodem.wordpress.com/).

**Anropsfrekvenser och beacon.** Stationer lyssnar på överenskomna anropsfrekvenser och skickar CQ eller beacons. Huvudfrekvensen är **14,105 MHz USB**. Andra vanliga frekvenser är 7,105 MHz på 40 m, 3,595 MHz på 80 m, 21,105 MHz på 15 m och 28,105 MHz på 10 m. En beacon är ett kort automatiskt anrop som enligt VarAC:s FAQ sänds högst en gång per kvart och stängs av automatiskt efter 24 timmar. Den sänds inte när frekvensen är upptagen eller under ett pågående QSO. När två stationer kopplar upp sig flyttar de till en ledig närliggande arbetsfrekvens (slot), så att anropsfrekvensen hålls fri.

**Chatt.** Under en uppkopplad kontakt skriver de två operatörerna fram och tillbaka, och varje rad bekräftas som mottagen.

**Relä och utsändningar.** Meddelanden kan skickas via en tredje station som båda kan nå. VarAC har också en funktion för utsända meddelanden (broadcast) till flera stationer.

**Meddelanden som liknar e-post.** VMail är en funktion där ett meddelande lämnas till en station som inte är igång, antingen hos avsändaren eller hos en relästation. Relästationen kan meddela mottagaren över radion när den hör mottagarens beacon. Små filer och bilder kan också skickas.

**Inställning, med IC-705 eller TX-500MP som exempel:**

1. Installera VARA HF och sedan VarAC i en egen mapp, inte direkt ur zip-filen.
2. Starta VarAC och ange din anropssignal.
3. Öppna **Settings → RIG control & VARA Configuration**. Välj hur PTT och frekvens ska styras och testa med testknapparna.
4. Ange sökvägen till `VARAHF.EXE` så att VarAC kan starta modemet, och kontrollera att porten stämmer (standard är 8300).
5. Välj rätt ljudenhet i VARA: USB-ljudkortet i IC-705, eller LiNK500MP om du använder TX-500MP. Sätt TX-500MP i DIG.
6. Justera ljudnivåerna så att signalen blir ren.
7. Spara och ställ in en anropsfrekvens, till exempel 14,105 MHz på 20 meter.

## Jämförelse

| | **JS8Call** | **VarAC** |
| --- | --- | --- |
| Teknik | Bygger på FT8, svagsignal | Bygger på VARA HF, uppkopplad förbindelse med felkontroll |
| System | Windows, macOS, Linux | Windows (Linux via Wine) |
| Kostnad | Gratis, öppen källkod | Gratis för radioamatörer; VARA går långsammare utan licensnyckel |
| Hastighet | Långsamt, men fungerar vid svaga signaler | Snabbare vid bra signaler |
| Typ av kontakt | Meddelanden som sänds ut; ingen fast uppkoppling krävs | Uppkopplad chatt mellan två stationer |
| Sparade meddelanden | Inkorg hos mellanstationer | VMail, även via relästation |
| Relä | Ja, via mellanstationer | Ja, via tredje station |
| Grupper och utsändningar | Grupper som `@ALLCALL` | Utsända meddelanden (broadcast) |
| Tidssynk | Krävs | Inte på samma sätt, eftersom VARA är uppkopplat |
| Huvudfrekvens | 7,078 MHz (40 m), 14,078 MHz (20 m) | 14,105 MHz (20 m) |

## Första QSO med JS8Call

1. Ställ in frekvensen, till exempel 7,078 MHz på 40 meter, och kontrollera tidssynk och ljudnivåer.
2. Lyssna en stund och se vilka stationer som dyker upp i listan över hörda anropssignaler.
3. Skicka ett heartbeat eller CQ, eller dubbelklicka på en station du hör för att rikta dig till den.
4. Fråga efter signalrapporten genom att skicka `ANROPSSIGNAL SNR?`. Om stationen har automatiska svar påslaget svarar den med ett värde.
5. Skriv ditt meddelande och sänd. Vänta på att motstationen svarar innan du sänder igen, eftersom varje överföring tar flera sekunder.
6. Avsluta med ett tack och se till att din anropssignal finns med.

## Första QSO med VarAC

1. Ställ in 14,105 MHz USB på 20 meter (eller en annan anropsfrekvens) och lyssna.
2. Se vilka stationer som finns i listorna över hörda CQ och beacons.
3. Antingen anropar du CQ med knappen **CALL CQ**, eller så dubbelklickar du på en station i någon av listorna. Du kan också skriva anropssignalen i rutan **Connect to** och trycka **CONNECT**.
4. När förbindelsen är uppkopplad skriver du i chatten. Båda stationerna har flyttat till en arbetsfrekvens.
5. Avsluta förbindelsen när ni är klara.

## Öva

SSA:s sektion för samhällsstöd har anordnat övningar med JS8Call och Winlink. Enligt SSA:s information för våren 2026 körs de sista söndagen i månaden kl. 19.00–20.00 på nätet `@SSASET` och frekvensen 7110 kHz, med SM7MWA och SG5DXT som nätledare. Den frekvensen är enligt SSA den inom IARU Region 1 fastlagda frekvensen för kriskommunikation, inte den vanliga JS8-frekvensen 7,078 kHz. Kontrollera aktuella tider hos [SSA](https://www.ssa.se/js8call-och-winlink-ovningar-var-2026/).

VarAC har enligt sin webbplats en veckovis utsänd chatt (net) på söndagar kl. 14.00–16.00 UTC på 14,10875 MHz (20 m, slot 15).

Se även [kalendern](/kalender/) för kommande aktiviteter.

## Regler att känna till

- **Identifiering.** Enligt PTS föreskrift [PTSFS 2025:1](https://pts.se/contentassets/b05c8a7d01a64783aafc6a19e1b78590/ptsfs-2025-1-foreskrifter-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare.pdf) ska båda stationernas anropssignaler sändas i början och slutet av varje förbindelse och upprepas med korta mellanrum. Automatiska sändningar, som beacons, ska också kunna identifieras med anropssignalen.
- **Ingen kryptering.** Enligt ITU:s radioreglemente, artikel 25.2A, får trafik mellan amatörradiostationer i olika länder inte kodas för att dölja innehållet. Skicka meddelanden i klartext.

## Se också

- [E-post](/krisberedskap/krissamband/epost/) – e-post över radio med Winlink
- [Lathundar](/krisberedskap/krissamband/lathundar/) – praktiska instruktioner för krissamband
- [Kalender](/kalender/)

## Källor

- [JS8Call](https://js8call.com/) och [JS8Call User Guide](https://js8call.com/JS8Call-improved/d6/d14/md_docs_2user__guide_2JS8Call__User__Guide.html)
- [VarAC](https://www.varac-hamradio.com/), [VarAC FAQ](https://www.varac-hamradio.com/faq) och [VarAC Quick Start Guide](https://www.varac-hamradio.com/post/varac-quick-start-guide)
- [SSA: JS8CALL och Winlink övningar vår 2026](https://www.ssa.se/js8call-och-winlink-ovningar-var-2026/)
