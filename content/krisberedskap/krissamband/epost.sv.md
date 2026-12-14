+++
title = "E-post"
url = "/krisberedskap/krissamband/epost/"
aliases = ["/krissamband/epost/", "/krisberedskap/epost/"]
description = "Så skickar och tar du emot e-post över amatörradio med Winlink: konto, program, uppkopplingssätt, gateways, direkttrafik och regler."
weight = 5
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

Med Winlink kan du skicka och ta emot e-postliknande meddelanden över amatörradio, även när du själv inte har någon internetanslutning. Den här sidan är en introduktion till hur det fungerar och hur du kommer igång. För hur jag kopplar ihop min egen utrustning finns mer detaljerade [lathundar](/krisberedskap/krissamband/lathundar/).

## Vad är Winlink?

Winlink är ett världsomspännande system för radio-e-post som drivs ideellt av radioamatörer. Din dator kör ett Winlink-program som kopplar upp sig över radio mot en **RMS-gateway**, en radiostation som i sin tur har kontakt med Winlinks centrala meddelandeservrar (**CMS**). Därifrån kan meddelandet gå vidare till en vanlig e-postadress eller till en annan Winlink-användare. Din adress blir `ANROPSSIGNAL@winlink.org`.

Det som gör Winlink intressant för krissamband är att din egen station bara behöver radio, inte internet. Så länge du når en gateway som har internet fungerar det att skicka e-post till omvärlden. Om internet inte fungerar alls finns det också sätt att skicka meddelanden direkt mellan radiostationer eller via Winlinks radiolänkade nätverk (se nedan).

Det ersätter inte mobilnät eller internet, och det kräver att du har övat. Men det är ett extra sätt att få fram skriftlig information när de vanliga vägarna inte fungerar.

## Konto och lösenord

Det behövs inget särskilt formulär för att skapa ett konto. Enligt Winlinks FAQ registreras du automatiskt första gången du kopplar upp dig mot systemet, antingen via radio eller via Telnet (över internet). Winlink Express guidar dig genom kontoskapandet. Om du har internet kan du ange ett permanent lösenord direkt. Om du kopplar upp dig via radio första gången skickas ett tillfälligt lösenord till ditt Winlink-konto, och du hämtar det vid nästa uppkoppling.

Du behöver ett giltigt amatörradiocertifikat, eftersom du sänder på amatörradiobanden.

Ett konto som inte har haft kontakt med servern på 400 dagar tas bort ur databasen.

## Program

- **[Winlink Express](https://winlink.org/WinlinkExpress)** är det vanligaste programmet och körs på Windows. Det har inbyggt stöd för de flesta uppkopplingssätten och en hjälpsida som är värd att läsa.
- **[Pat](https://getpat.io/)** är ett gratis program med öppen källkod för Linux, macOS och Windows, och fungerar därmed också på en Raspberry Pi. Det har både ett grafiskt gränssnitt och ett kommandoradsgränssnitt, och stöder VARA, ARDOP, PACTOR, AX.25-paketradio och Telnet.

## Uppkopplingssätt

Vilket sätt som passar beror på vilken radio och vilket modem du har, och på avståndet till gatewayen.

**VHF/UHF-paketradio (AX.25).** Det här är lokal trafik på 2 meter eller 70 cm, oftast med 1200 baud. Du behöver en TNC, alltså ett modem för paketradio. Kenwood TH-D75 har en inbyggd KISS-TNC som kan användas för det här, via USB eller Bluetooth. DIY599 LiNK500MP MK3 är också en TNC och ett ljudinterface, men är byggt för HF-radion TX-500MP. Räckvidden på VHF är begränsad till närområdet, om inte en gateway eller digipeater finns inom räckhåll.

**HF med VARA.** VARA HF är ett modemprogram för Windows som ger hög hastighet jämfört med andra HF-moder. Det fungerar med en HF-radio och ett ljudinterface, till exempel Icom IC-705 som har ett inbyggt USB-ljudkort, eller Lab599 TX-500MP med LiNK500MP. VARA finns att ladda ner från [VARA:s webbplats](https://rosmodem.wordpress.com/) eller [Winlinks nedladdningssida](https://downloads.winlink.org/VARA%20Products/). Utan licensnyckel går VARA långsammare, och nyckeln är kopplad till din anropssignal. På Linux och Mac kan VARA köras via Wine tillsammans med Pat.

**HF med ARDOP.** ARDOP är ett öppet och gratis HF-modem som finns inbyggt i Winlink-programmen, och Pat har inbyggt stöd för det. Det är långsammare än VARA men kräver ingen licens och fungerar bra för övning.

**Telnet.** Med Telnet kopplar du upp dig mot Winlink över internet i stället för över radio. Det är ett bra sätt att öva på att skriva, skicka och läsa meddelanden utan att behöva någon radio alls, men det förutsätter förstås att internet fungerar.

## Hitta en gateway

Winlink har en [karta över RMS-gateways med aktuell status](https://winlink.org/RMSChannels). Grönt betyder att gatewayen har rapporterat inom två timmar, gult att det gått mer än två timmar och rött mer än fyra timmar. En gateway markerad med **H** ingår i Winlinks hybridnätverk och kan vidarebefordra meddelanden över radio om internet saknas.

I klientprogrammet öppnar du **Channel Selection** i sessionsfönstret för att se listan över gateways. För HF sorteras den efter hur troligt det är att du når gatewayen från din plats. Hämta en färsk lista via internet i förväg, eftersom du i ett krisläge kanske inte har någon uppkoppling att hämta den med.

Några svenska exempel, enligt gatewayernas egna sidor:

- **SM6YEC-10** i Onsala: VHF-paketradio på 144,925 MHz, FM simplex, 1200 baud. Gatewayen är under testdrift ([SM6YEC](https://www.sm6yec.se/skicka-och-ta-emot-mejl-via-vhf/)).
- **SK5UM** på Öja, Flens Radioamatörer: VHF-paketradio på 144,925 MHz och HF med scanning på centerfrekvenserna 3594, 7056 och 14 109 kHz ([SK5UM](https://sk5um.com/winlink/)).

Gateways och frekvenser ändras, så kontrollera alltid den aktuella listan i programmet.

## När internet inte fungerar

**Direkttrafik (peer-to-peer, P2P).** Två Winlink-stationer kan skicka meddelanden direkt till varandra över radio, utan gateway, server eller internet. Båda måste vara igång samtidigt, använda samma mode och ha kommit överens om frekvensen. Meddelanden kan inte skickas vidare till vanliga e-postadresser på det här sättet.

**Radio-only.** Winlinks hybridnätverk kan vidarebefordra meddelanden mellan gateways över radio om internet saknas. Mottagaren måste i förväg ha valt en eller flera **Message Pickup Stations (MPS)**, alltså gateways där meddelandena sparas för avhämtning. I Winlink Express väljer du en session som slutar på *Radio-only* och skickar meddelandet som ett *Radio-only message*. Mottagaren hämtar det från en av sina MPS. Om du vill kunna ta emot sådana meddelanden måste du alltså ha ställt in dina MPS i förväg.

## Ditt första meddelande

1. Installera Winlink Express eller Pat och fyll i anropssignal, lösenord och lokator.
2. Koppla ihop datorn med radion och modemet. För Telnet behövs ingen radio.
3. Börja gärna med en **Telnet**-session över internet för att lära känna programmet.
4. Skriv ett nytt meddelande: välj **Message → New Message**, ange mottagare, ämne och text, och välj **Post to Outbox**.
5. Välj sessionstyp, till exempel *Telnet Winlink*, *Packet Winlink* eller *Vara HF Winlink*, och öppna sessionen.
6. Om det är en radiosession: öppna **Channel Selection**, uppdatera listan och välj en gateway. Kontrollera att radion står på rätt frekvens och i rätt läge.
7. Klicka på **Start**. Programmet skickar det som ligger i utkorgen och hämtar inkommande meddelanden.
8. Läs de mottagna meddelandena i inkorgen.

Håll meddelandena korta. Radioöverföring går långsamt, särskilt på HF och paketradio, och stora bilagor tar lång tid.

## Regler att känna till

Enligt [Winlinks villkor](https://winlink.org/terms_conditions):

- **Inget affärsinnehåll.** Meddelanden som rör affärsverksamhet eller egen ekonomisk vinning är inte tillåtna.
- **Ingen kryptering.** Meddelanden ska vara i klartext och i ett offentligt dokumenterat format. Krypterade meddelanden, till exempel med PGP, tas inte emot.
- **Inget är privat.** Vem som helst med rätt utrustning kan läsa det som sänds över radio. Gatewayernas operatörer och systemets administratörer granskar meddelanden för att se att de följer reglerna, och meddelanden kan finnas tillgängliga för granskning.

## Öva

Winlink fungerar bäst när du har använt det förut. **Winlink Wednesday** är en veckovis övning där man checkar in genom att skicka ett Winlink-meddelande över radio. Incheckningar tas emot från tisdag 12:00 UTC till torsdag 12:00 UTC, och meddelandet ska gå via radio och inte via Telnet. Datum finns i [kalendern](/kalender/), och information och format för incheckningen finns på [winlinkwednesday.net](https://winlinkwednesday.net/).

Fler praktiska instruktioner finns under [Lathundar](/krisberedskap/krissamband/lathundar/), bland annat [Winlink på FlexRadio](/krisberedskap/krissamband/lathundar/winlink-flexradio/) och [Winlink med TX-500MP och LiNK500MP](/krisberedskap/krissamband/lathundar/winlink-tx500mp/).

## Källor

- [Winlink](https://winlink.org/)
- [Winlinks FAQ (PDF)](https://winlink.org/sites/default/files/download/wl2k_faq_20230311.pdf)
- [Winlinks villkor](https://winlink.org/terms_conditions)
- [Winlinks gatewaykarta](https://winlink.org/RMSChannels)
- [Pat](https://getpat.io/)
- [VARA](https://rosmodem.wordpress.com/)
