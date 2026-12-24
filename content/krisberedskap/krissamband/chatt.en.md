+++
title = "Chat"
url = "/en/preparedness/emcomm/chat/"
aliases = ["/emcomm/chat/", "/preparedness/chat/"]
description = "How to chat by keyboard over HF with JS8Call and VarAC: what it is, setup, frequencies, comparison, first QSO and rules."
weight = 7
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

With JS8Call and VarAC you can write messages to other radio amateurs over HF, much like in a chat. This page is an introduction to how it works and how to get started. The word "chat" is a simplification: both programs can also send messages that are stored and picked up later, and JS8Call can also relay messages via other stations. For email over radio, see the [Email](/en/preparedness/emcomm/email/) page.

## What is keyboard chat over HF?

Instead of speaking into the microphone, you type text on the computer. The computer turns the text into tones that the radio transmits, and the receiving computer turns the tones back into text. It can be used with low power and often works even when signals are weak.

For emergency communications this is useful for several reasons:

- **Clear.** Names, places, numbers and lists arrive exactly as written.
- **Written.** What has been received stays on the screen and can be saved.
- **Low power and weak signals.** JS8Call in particular is designed for weak signals.
- **No infrastructure.** The stations talk directly to each other over radio, without internet or mobile networks.

## JS8Call

JS8Call is a free, open-source program for Windows, macOS and Linux. It combines the robust weak-signal mode FT8 with a protocol for messaging and networking. The program is now being developed further as JS8Call-Improved. It offers real-time keyboard-to-keyboard chat, stored messages in an inbox, message relaying and automatic station announcements. Download it from [js8call.com](https://js8call.com/).

**Speeds.** JS8Call has five speeds. Slower speeds work better with weak signals:

| Speed | Period | Bandwidth | Approximate speed |
| --- | --- | --- | --- |
| Slow | 30 s | 25 Hz | 8 WPM |
| Normal | 15 s | 50 Hz | 16 WPM |
| Fast | 10 s | 80 Hz | 24 WPM |
| JS8 40 (formerly Turbo) | 6 s | 160 Hz | 40 WPM |
| JS8 60 | 4 s | 250 Hz | 60 WPM |

The user guide recommends starting in Normal and moving up in speed if conditions allow. The two fastest speeds do not take part in the heartbeat network. It is a good idea to enable MULTI, so that the program decodes all speeds at once.

**Groups.** `@ALLCALL` reaches anyone who can receive your message. Custom groups start with `@`, for example `@EMCOMM`. For a group message to be directed to you, you must add the group in your settings.

**Heartbeat.** A heartbeat is an automatic transmission at regular intervals that announces that your station is on the air. Other stations can reply automatically, and in this way you can see which stations can hear each other.

**Relay.** A message can be sent via an intermediate station if you cannot reach the recipient directly. The format is `RELAYCALL>RECIPIENT>message`.

**Inbox.** With `MSG TO: CALLSIGN message` a message can be stored at an intermediate station for a recipient who is not on the air. The recipient asks for their messages with `QUERY MSGS`.

**Position.** Via the `@APRSIS` group, a station with an internet connection can forward your position to the APRS network, for example with `@APRSIS GRID` followed by the locator.

**Frequencies.** The user guide lists, among others, these calling frequencies (USB, dial):

| Band | Frequency |
| --- | --- |
| 80 m | 3.578 MHz |
| 40 m | 7.078 MHz |
| 30 m | 10.130 MHz |
| 20 m | 14.078 MHz |
| 17 m | 18.104 MHz |
| 15 m | 21.078 MHz |

They are a few kHz away from the FT8 frequencies. Avoid the FT8 frequencies themselves.

**Time sync.** JS8Call transmits in fixed time slots, so the computer clock must be accurate. According to the user guide, the clock cannot be more than about two seconds off. Use the internet, NTP or GPS to set the clock. The program also has a tool for adjusting its internal clock to the signals in the waterfall.

**Audio levels.** Set the output level so that the radio is driven without the ALC kicking in. Too high a level causes distortion and makes the signal hard to decode. For reception, AGC should be off or fast, and the input level set so that the meter in the program reads about 30–40 dB.

**Setup, with the IC-705 or TX-500MP as examples:**

1. Install JS8Call and enter your callsign and locator.
2. Connect the radio to the computer. The IC-705 has a built-in USB sound card and CAT over the same USB cable. The TX-500MP can be connected via the LiNK500MP, which provides audio and CAT, wirelessly over Bluetooth or via USB.
3. Choose the right audio device for input and output in the program's audio settings.
4. Set up CAT so that the program can control frequency and PTT, and test it.
5. Set the radio to a mode for digital operation. On the TX-500MP it must say DIG, otherwise no audio is transmitted.
6. Set the computer clock correctly and choose a frequency, for example 7.078 MHz on 40 metres.
7. Adjust the audio levels as described above.

## VarAC

VarAC is a free program for radio amateurs built on the VARA HF modem. It is written for Windows, but many people run it on Linux with Wine. A VarAC contact is a connected link between two stations: VARA checks each data block and asks for retransmission of anything that arrived damaged, so the text arrives complete or the link reports an error. Download VarAC from [varac-hamradio.com](https://www.varac-hamradio.com/) and VARA HF from the [VARA website](https://rosmodem.wordpress.com/).

**Calling frequencies and beacon.** Stations listen on agreed calling frequencies and send CQ calls or beacons. The main frequency is **14.105 MHz USB**. Other common frequencies are 7.105 MHz on 40 m, 3.595 MHz on 80 m, 21.105 MHz on 15 m and 28.105 MHz on 10 m. A beacon is a short automatic call that, according to the VarAC FAQ, is sent at most once every 15 minutes and is switched off automatically after 24 hours. It is not sent when the frequency is busy or during an ongoing QSO. When two stations connect, they move to a free nearby working frequency (slot), so that the calling frequency is kept clear.

**Chat.** During a connected contact the two operators type back and forth, and each line is confirmed as received.

**Relays and broadcasts.** Messages can be sent via a third station that both can reach. VarAC also has a broadcast feature for sending messages to several stations.

**Email-like messages.** VMail is a feature where a message is left for a station that is not on the air, either at the sender or at a relay station. The relay station can notify the recipient over the air when it hears the recipient's beacon. Small files and images can also be sent.

**Setup, with the IC-705 or TX-500MP as examples:**

1. Install VARA HF and then VarAC in its own folder, not directly from the zip file.
2. Start VarAC and enter your callsign.
3. Open **Settings → RIG control & VARA Configuration**. Choose how PTT and frequency are controlled and test with the test buttons.
4. Enter the path to `VARAHF.EXE` so that VarAC can start the modem, and check that the port is correct (the default is 8300).
5. Choose the right audio device in VARA: the USB sound card in the IC-705, or the LiNK500MP if you use the TX-500MP. Set the TX-500MP to DIG.
6. Adjust the audio levels so that the signal is clean.
7. Save and tune to a calling frequency, for example 14.105 MHz on 20 metres.

## Comparison

| | **JS8Call** | **VarAC** |
| --- | --- | --- |
| Technology | Based on FT8, weak signal | Based on VARA HF, connected link with error control |
| System | Windows, macOS, Linux | Windows (Linux via Wine) |
| Cost | Free, open source | Free for radio amateurs; VARA runs more slowly without a licence key |
| Speed | Slow, but works with weak signals | Faster with good signals |
| Type of contact | Messages that are transmitted; no fixed connection required | Connected chat between two stations |
| Stored messages | Inbox at intermediate stations | VMail, also via a relay station |
| Relay | Yes, via intermediate stations | Yes, via a third station |
| Groups and broadcasts | Groups such as `@ALLCALL` | Broadcast messages |
| Time sync | Required | Not in the same way, since VARA is connected |
| Main frequency | 7.078 MHz (40 m), 14.078 MHz (20 m) | 14.105 MHz (20 m) |

## First QSO with JS8Call

1. Tune to the frequency, for example 7.078 MHz on 40 metres, and check time sync and audio levels.
2. Listen for a while and see which stations appear in the list of heard callsigns.
3. Send a heartbeat or CQ, or double-click a station you hear to direct your call to it.
4. Ask for a signal report by sending `CALLSIGN SNR?`. If the station has automatic replies enabled, it replies with a value.
5. Type your message and transmit. Wait for the other station to reply before transmitting again, since each transmission takes several seconds.
6. End with thanks and make sure your callsign is included.

## First QSO with VarAC

1. Tune to 14.105 MHz USB on 20 metres (or another calling frequency) and listen.
2. See which stations are in the lists of heard CQ calls and beacons.
3. Either call CQ with the **CALL CQ** button, or double-click a station in one of the lists. You can also type the callsign in the **Connect to** box and press **CONNECT**.
4. Once the link is connected, type in the chat. Both stations have moved to a working frequency.
5. Disconnect when you are done.

## Practise

SSA's section for community support (sektion för samhällsstöd) has organised exercises with JS8Call and Winlink. According to SSA's information for spring 2026, they run on the last Sunday of the month from 19:00 to 20:00 Swedish time on the net `@SSASET` and the frequency 7110 kHz, with SM7MWA and SG5DXT as net control stations. According to SSA, that frequency is the emergency communications frequency agreed within IARU Region 1, not the usual JS8 frequency 7.078 MHz. Check current times with [SSA](https://www.ssa.se/js8call-och-winlink-ovningar-var-2026/).

According to its website, VarAC has a weekly broadcast chat room (net) on Sundays from 14:00 to 16:00 UTC on 14.10875 MHz (20 m, slot 15).

See also the [calendar](/en/calendar/) for upcoming activities.

## Rules to know

- **Identification.** According to PTS regulation [PTSFS 2025:1](https://pts.se/contentassets/b05c8a7d01a64783aafc6a19e1b78590/ptsfs-2025-1-foreskrifter-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare.pdf), the callsigns of both stations must be transmitted at the beginning and end of every contact and repeated at short intervals. Automatic transmissions, such as beacons, must also be identifiable by callsign.
- **No encryption.** According to the ITU Radio Regulations, article 25.2A, transmissions between amateur stations of different countries must not be encoded to obscure their meaning. Send messages in plain language.

## See also

- [Email](/en/preparedness/emcomm/email/) – email over radio with Winlink
- [Quick guides](/en/preparedness/emcomm/quick-guides/) – practical instructions for emergency communications
- [Calendar](/en/calendar/)

## Sources

- [JS8Call](https://js8call.com/) and [JS8Call User Guide](https://js8call.com/JS8Call-improved/d6/d14/md_docs_2user__guide_2JS8Call__User__Guide.html)
- [VarAC](https://www.varac-hamradio.com/), [VarAC FAQ](https://www.varac-hamradio.com/faq) and [VarAC Quick Start Guide](https://www.varac-hamradio.com/post/varac-quick-start-guide)
- [SSA: JS8CALL och Winlink övningar vår 2026](https://www.ssa.se/js8call-och-winlink-ovningar-var-2026/)
