+++
summary = "Lathund: så kopplar jag Winlink Express och VARA HF till FlexRadio FLEX-8400 med SmartSDR, DAX och CAT. **Läs mer →**"
title = "Winlink på FlexRadio"
url = "/krisberedskap/krissamband/lathundar/winlink-flexradio/"
aliases = ["/krissamband/lathundar/winlink-flexradio/", "/krisberedskap/lathundar/winlink-flexradio/"]
description = "Lathund: så kopplar jag Winlink Express och VARA HF till FlexRadio FLEX-8400 med SmartSDR, DAX och CAT."
weight = 10
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

Det här är så jag kör Winlink hemifrån i Borlänge, med FlexRadio FLEX-8400 och anropssignalen SM4T. Samma upplägg fungerar för VarAC. Ingen extra hårdvara behövs – varken ljudkort eller CAT-kabel. Allt går via nätverket.

## Vad som behövs

På samma Windows-dator, ansluten till samma nätverk som radion:

- [SmartSDR för Windows](https://www.flexradio.com/software/) – tillsammans med programmet installeras DAX (ljudet) och SmartSDR CAT (styrningen)
- [Winlink Express](https://winlink.org/WinlinkExpress)
- [VARA HF](https://rosmodem.wordpress.com/)

Radion och datorn behöver bara ligga på samma nät. Jag använder själv en FLEX-8400, men stegen är desamma på övriga FLEX-6000- och FLEX-8000-modeller.

Gör gärna så här först: skicka ett första meddelande över internet (Telnet-session) i Winlink Express så att kontot finns på plats. Då vet du att lösenord och konto fungerar innan du börjar felsöka radiodelen.

## 1. Slice, läge och filter i SmartSDR

Skapa en slice för Winlink och sätt läget till **DIGU**, inte vanligt USB. I DIGU hålls processor och equalizer borta, vilket annars kan förvränga den digitala signalen.

VARA HF använder 2,3 kHz eller 500 Hz, så filtret i slicen behöver vara tillräckligt brett. FlexRadio rekommenderar omkring 3,5 kHz för just Winlink och VARA; jag sätter det till ungefär 3–3,5 kHz. Filterbredden justeras i Radio Control-panelen. Under Settings → Radio Setup → Filters går det också att anpassa de digitala filtren.

På P/CW-fliken under Radio Controls ska **DAX** vara påslaget, så att sändarljudet kommer från DAX och inte från mikrofonen.

Tips: skapa en egen mikrofonprofil för digitalt (Profiles → Create Mic Profile), med DAX påslaget och sändarfiltret brett nog, till exempel 50–3100 Hz. Då kommer radion ihåg inställningarna varje gång du går till DIGU.

## 2. DAX

Öppna DAX-panelen och se till att den är kopplad till samma station (Station) som styr radion. Det är datorn där du kör SmartSDR. Om flera klienter är anslutna, till exempel en Maestro, är det lätt att hamna på fel.

- I slicen, under DAX-menyn, välj kanal 1 (eller en annan ledig kanal – håll sedan samma nummer överallt).
- I DAX-panelen ska RX-strömmen för den kanalen vara aktiv. I SmartSDR från och med v4.2.18 (DAXv2) blir indikatorn blå när kanalen är kopplad till slicen, och grön när ett program faktiskt läser ljudet.
- Sändningen går via den gemensamma strömmen **DAX TX**. Den blir blå när DAX-knappen på P/CW-fliken är på, och grön när programmet sänder.

I VARA HF, under Settings → SoundCard, väljer du:

- **Input:** `DAX RX 1` (i äldre SmartSDR heter den `DAX Audio RX 1`; i DAXv2 står det `DAX RX 1 (FlexRadio DAX)`)
- **Output:** `DAX TX` (äldre namn: `DAX Audio TX`; i DAXv2 `DAX TX (FlexRadio DAX)`)

Enheterna syns inte i listan förrän DAX-programmet körs, så starta SmartSDR och DAX först och öppna sedan VARA. De står inte alltid i nummerordning, så det är lätt att välja fel kanal. Efter en uppgradering av SmartSDR till DAXv2 har enheterna fått nya namn, så då måste du välja om dem i VARA.

Se också till att Windows tillåter mikrofonåtkomst, annars går det inte att sända med DAX: Inställningar → Integritet → Mikrofon, slå på både "Tillåt appar att komma åt mikrofonen" och "Tillåt skrivbordsappar att komma åt mikrofonen". Windows kan stänga av den efter en uppdatering.

## 3. Nivåer

FlexRadio har ingen klassisk ALC-mätare. Nivån ställs in så här:

- I DAX-panelen sätter jag TX-reglaget ungefär mitt emellan, kring 45–50.
- I VARA kan drive level börja kring −6 dB, men det är DAX-reglaget och mätaren i SmartSDR som gäller.
- Tryck på **Tune** i VARA (med låg effekt) och justera DAX-reglaget så att **LEVEL** i SmartSDR toppar strax under 0 dB, ungefär −5 dB, och inte går in i det röda.

Effekten ställer du med RF Power-reglaget i SmartSDR, inte med ljudnivån. VARA sänder kontinuerligt under långa stunder, så börja med måttlig effekt och höj sakta när allt ser bra ut.

I Windows kan det också vara värt att kontrollera att volymen på DAX-enheterna står på 100 % och att samplingsfrekvensen är 48 kHz.

## 4. SmartSDR CAT

SmartSDR CAT ska vara igång (det startar normalt med SmartSDR). Kontrollera att rätt station är vald även här, på samma sätt som i DAX-panelen.

I SmartSDR CAT skapar jag två virtuella COM-portar, knutna till samma slice (till exempel A):

- En **CAT-port** för frekvens och styrning.
- En separat **PTT-port**. FlexRadio rekommenderar en dedikerad PTT-port, så att nycklingen blir tillräckligt snabb för VARA.

När porten skapas: välj protokoll CAT respektive PTT, typ Serial och FlexVSP, och den slice du kör Winlink på. På PTT-porten kan man kryssa i RTS och DTR, och jag kryssar i båda för säkerhets skull. Det är bra att slå på automatisk växling av TX-slice (Auto Switch TX Slice), så att rätt slice blir sändarslice när programmet går i sändning.

Det COM-nummer som visas i SmartSDR CAT är det du ska använda i Winlink. Det är klientsidan av det virtuella portparet.

Lägg inte in de TCP-portar som Winlink och VARA använder mellan sig (8300 och 8301) i SmartSDR CAT. De hör till kommunikationen mellan programmen, inte till radion. Har du TCP-portar i SmartSDR CAT sedan tidigare och Winlink hänger sig, kan du prova att ta bort dem.

## 5. Winlink Express

Första gången: öppna Settings → Winlink Express Setup och fyll i anropssignal, lokator med sex tecken och e-postadress för lösenordsåterställning. Kontot skapas när du skickar eller kopplar upp första gången.

Skriv ett kort testmeddelande (Message → New Message) och lägg det i utkorgen med Post to Outbox. Välj sedan sessionen **VaraHF Winlink** och öppna den. Winlink startar VARA åt dig.

Om Winlink inte hittar VARA: i sessionsfönstret under Settings → VARA TNC Setup ska värden vara 127.0.0.1, kommandoporten 8300 (och dataporten 8301) och sökvägen till VARA vanligtvis C:\VARA\VARA.exe. Samma portar ska stå i VARA under Settings → VARA Setup. Tillåt VARA i Windows brandvägg om Windows frågar.

Under Settings → SoundCard i VARA-fönstret ska ljudenheterna vara desamma som ovan. Under Setup → Radio Setup:

- **Radio model:** Flex radios
- **Mode:** USB Digital
- **Radio Control Port:** den virtuella CAT-porten du skapade
- **PTT Port:** den virtuella PTT-porten du skapade. FlexRadios egen guide använder också alternativet **Flex** i listan, så om radion inte nycklas med COM-porten kan du prova det.

Lämna övriga rader som de är och klicka på Update, så startar modemet om. Då kan Winlink byta frekvens åt dig. På radion ska slicen ligga kvar i DIGU.

Testa PTT och nivå med Tune-knappen i VARA innan du försöker koppla upp.

## 6. Testa mot en RMS-gateway

I sessionsfönstret, öppna Channel Selection och uppdatera tabellen via internet. Sortera gärna på Path Reliability och välj en gateway som passar, till exempel en nordisk på 40 eller 80 m.

Kontrollera att antennen är avstämd, att slicen är i DIGU och att effekten är måttlig. Klicka sedan på Start. Winlink visar om kanalen är ledig och sköter sedan uppkopplingen.

Utan registreringsnyckel för VARA går det långsammare, men det fungerar för att testa.

## Samma sak för VarAC

Ljud, DAX och portar är desamma i VarAC. Koppla VARA HF till samma DAX-enheter. Radion och PTT ställer du in i VarACs egna inställningar (fliken Rig), så använd där samma CAT- och PTT-port som ovan. Kör slicen i DIGU.

## Vanliga fallgropar

- Fel DAX-kanal i VARA, eller att slicen inte har någon DAX-kanal vald
- DAX-knappen på P/CW-fliken är avstängd, så inget sändarljud går ut
- Windows blockerar mikrofonåtkomst (Integritet → Mikrofon), så DAX TX inte kommer ut
- DAX eller CAT är kopplat till fel station i SmartSDR
- För hög drivning, så att LEVEL går in i det röda
- Slice i vanligt USB i stället för DIGU, så att processor eller EQ påverkar signalen
- VARA:s TCP-portar tillagda i SmartSDR CAT. Då kan Winlink-sessionen stänga och öppna sig om och om igen
- Radion nycklas inte: kontrollera att PTT-porten i SmartSDR CAT har RTS och DTR ikryssade och att samma COM-port står som PTT Port i Winlink
- DAX-enheterna fick nya namn efter uppgradering till SmartSDR v4.2.18 eller senare och måste väljas om i VARA

FlexRadios egen guide för Winlink och VarAC finns i deras [hjälpcenter](https://helpdesk.flexradio.com/hc/en-us/articles/201056839-Configuring-WinLink-Express-and-VaraAC-with-the-FLEX-6000-8000-and-SmartSDR).
