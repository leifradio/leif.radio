+++
title = "Familj och grannar"
url = "/krissamband/familj-och-grannar/"
description = "Hur familj och grannar utan certifikat kan nå mig när telefonen inte fungerar: PMR446, jaktradio på 155 MHz och Meshtastic på 868 MHz, plus en enkel kommunikationsplan på papper att fylla i."
weight = 12
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
+++

Amatörradio hjälper inte familjen om de inte kan nå mig. De flesta i min närhet har inget certifikat, och utan certifikat får man inte sända på amatörbanden (undantaget är utbildning och förevisning under uppsikt av en certifikatinnehavare, 27 § i [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/)). Därför behöver jag några enkla sätt att nå varandra som inte kräver certifikat, och en plan som alla känner till innan något händer.

Den här sidan sammanfattar vad som går att använda utan tillstånd och ger en mall för planen. Detaljerna om radiotyperna finns på [Komradio](/krissamband/lathundar/komradio/). Vilka band jag själv lyssnar på står på [Frekvenser och passningstider](/krissamband/frekvenser/) och [NVIS och antenner för närområdet](/krissamband/nvis/).

## Vad man får använda utan certifikat

Reglerna kommer från PTS föreskrifter PTSFS 2025:1 om undantag från tillståndsplikt. Utrustningen delar frekvenserna med andra, och PTS skriver att den som använder den har större risk för störningar och inte har rätt till skydd mot dem ([PTS om undantag](https://pts.se/radio/radiotillstand/undantag-fran-tillstandsplikt/)).

| Typ | Frekvens | Effekt och villkor | Räckvidd | Källa |
| --- | --- | --- | --- | --- |
| PMR446 | 446,0–446,2 MHz | Högst 500 mW e.r.p. Handhållen radio med fast antenn. Ingen basstation och ingen repeater (128 §) | Ofta några hundra meter till ungefär en kilometer, mer med fri sikt (se [Komradio](/krissamband/lathundar/komradio/)) | PTSFS 2025:1, [ECC/DEC/(15)05](https://docdb.cept.org/download/b8797390-4577/ECCDec1505.pdf) |
| Jaktradio | 155,400, 155,425, 155,450, 155,475, 155,500 och 155,525 MHz | Högst 5 W e.r.p., 25 kHz kanaldelning. Utrustningen ska vara avsedd för det och CE-märkt (109 §) | Typiskt längre än PMR, men begränsas av kullar, hus och skog (se Komradio) | PTSFS 2025:1, [SRFA](https://srfa.se/kunskap/samhallsviktig-radio/jakt-och-friluftsradio/) |
| Meshtastic (LoRa) | 869,40–869,65 MHz (region EU_868) | Högst 500 mW e.r.p. Sändningscykel högst 10 % om man inte använder annan godkänd teknik (146 §) | Beror på terräng och antennhöjd. Jag har inga egna mätvärden att redovisa | PTSFS 2025:1, [Meshtastic](https://meshtastic.org/docs/configuration/radio/lora/) |

Fler detaljer, med fotnoter om kanalnummer och om vad som gäller för jaktradio:

- **PMR446.** PTS anger inga kanalnummer. De 16 analoga kanalerna med 12,5 kHz kanaldelning kommer från CEPT:s beslut ECC/DEC/(15)05, och äldre apparater har bara 8 kanaler. Alla apparater måste vara inställda på samma kanal. Det finns inte någon officiell svensk nödkanal för PMR446 som jag har hittat.
- **Jaktradio.** Frekvenserna anges i PTS föreskrifter för *mobila radiosändare för jord- och skogsbruk samt jakt*. De fyra lägsta (155,400–155,475 MHz) får inte användas på svenskt inre vatten eller i territorialvatten. Paragrafen nämner inget jaktkort, och SRFA skriver att alla får sända om utrustningen och användningen följer reglerna. Den är ändå avsedd för just det användningsområdet, så för vardagligt familjebruk är PMR446 det enklare valet. Kontrollera med PTS om du är osäker. En amatörradio som kan ställas in på 155 MHz gör inte sändningen tillståndsfri.
- **Meshtastic.** Alla noder måste ha samma region (EU_868), samma modempreset och samma frekvensplats. Min egen nod ska inte vara inställd på mer effekt än reglerna tillåter. MeshCore och liknande system har egna standardvärden som jag inte har kunnat kontrollera här, så *kontrollera i appen mot PTS-tabellen* innan du använder dem.

**Mina amatörradior är inte PMR446-apparater.** Jag behöver därför en egen godkänd PMR446-handapparat för att kunna svara familjen på deras kanal. Samma sak gäller jaktradio.

## Planen på papper

Radio och batterier är bara halva lösningen. Resten är överenskommelser som man har gjort innan, och de ska finnas på papper. En plan som bara ligger i en telefon eller på en dator hjälper inte när strömmen är borta. Skriv ut sidan, fyll i för hand och förvara den tillsammans med radion.

Myndigheten för civilt försvar och beredskap (MCF) ger några råd som passar här ([MCF: tillgång till kommunikation i kris](https://www.mcf.se/sv/rad-till-privatpersoner/hemberedskap---preppa-for-en-vecka/tillgang-till-kommunikation-i-kris/)):

- Sveriges Radio P4 är beredskapskanalen. Man behöver då en radio som går på batteri, sol eller vev.
- Skriv ner viktiga telefonnummer på papper.
- Bestäm en mötesplats med familj eller vänner.
- Ta reda på var kommunens trygghetspunkter finns innan något händer.
- 113 13 är det nationella informationsnumret. Fungerar inte 112 går man till närmaste brandstation och använder nödtelefonen där.
- Håll kontakten med grannarna och hjälp varandra.

### Vem ringer vem, när och på vilken kanal

Fyll i en rad för varje person. Några förslag att utgå från, som jag själv tycker är rimliga:

- Den som är hemma lyssnar. Den som är ute eller på väg anropar.
- Alla lyssnar fem minuter vid varje jämn timme, i linje med [Komradio](/krissamband/lathundar/komradio/). Det sparar batteri.
- Samma kanal för alla, och en reservkanal om den första är upptagen eller dålig.
- Kan ingen nå någon efter ett par pass går man till mötesplatsen.

| Person | Radiotyp | Kanal eller frekvens | Reservkanal | Lyssnar när | Telefonnummer |
| --- | --- | --- | --- | --- | --- |
| Leif |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |

### Kanalplan

| Typ | Kanal eller frekvens | Reserv | Anmärkning |
| --- | --- | --- | --- |
| PMR446, kanal |  |  | Alla apparater på samma kanal |
| Jaktradio, frekvens |  |  | Kom överens om frekvens och inte om kanalnummer, eftersom tillverkare numrerar olika |
| Meshtastic |  |  | Region EU_868, samma preset och frekvensplats |
| Amatörradio (Leif) |  |  | Se [Frekvenser och passningstider](/krissamband/frekvenser/) |

### Mötesplatser

| Nivå | Plats | Hur länge väntar vi? |
| --- | --- | --- |
| 1. Hemma |  |  |
| 2. Nära hemmet (till exempel en granne, ett torg eller en skola) |  |  |
| 3. Längre bort (till exempel hos släkt) |  |  |
| Kommunens trygghetspunkt |  |  |

### Så ser ett meddelande ut

Håll det kort och tydligt. Det som ska med är fyra saker: var jag är, hur jag mår, vad jag behöver och när jag lyssnar nästa gång. Säg namn och platser tydligt, gärna två gånger om det är viktigt. Exempel: "Evalena, här är Leif, kom."

## Grannar

Grannar är ofta de som är närmast när något händer, och de ligger inom PMR446:s räckvidd. Det kan vara värt att fråga i förväg om de har en radio, om de vill vara med och på vilken kanal. Jag kan inte bestämma åt någon annan, så det blir ett erbjudande och inte en förutsättning. Meddelanden på PMR446 hörs av alla som lyssnar på kanalen, så man ska inte sända något man inte vill ska höras.

## Se också

- [Komradio](/krissamband/lathundar/komradio/)
- [Frekvenser och passningstider](/krissamband/frekvenser/)
- [NVIS och antenner för närområdet](/krissamband/nvis/)
- [E-post](/krissamband/epost/) och [Chatt](/krissamband/chatt/)
- [Reservkraft](/krissamband/reservkraft/)
- [Lathundar](/krissamband/lathundar/)
- [Krissamband, översikt](/krissamband/)

## Källor

- PTS, [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/): 27 § (certifikat), 109 § (155 MHz), 128 § (PMR446), 146 § (869,40–869,65 MHz).
- PTS, [Undantag från tillståndsplikt](https://pts.se/radio/radiotillstand/undantag-fran-tillstandsplikt/).
- CEPT, [ECC/DEC/(15)05](https://docdb.cept.org/download/b8797390-4577/ECCDec1505.pdf) om PMR446.
- SRFA, [Jakt- och friluftsradio](https://srfa.se/kunskap/samhallsviktig-radio/jakt-och-friluftsradio/).
- Meshtastic, [LoRa-konfiguration](https://meshtastic.org/docs/configuration/radio/lora/).
- MCF, [Tillgång till kommunikation i kris](https://www.mcf.se/sv/rad-till-privatpersoner/hemberedskap---preppa-for-en-vecka/tillgang-till-kommunikation-i-kris/).
