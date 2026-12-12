+++
title = "Frequencies and listening schedule"
url = "/en/emcomm/frequencies/"
description = "Frequencies and times for emergency communications close to home: IARU centres of activity, digital modes, calling frequencies and repeaters in Borlänge and Dalarna, regular exercises with sources and suggestions for your own listening schedule."
weight = 11
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
+++

This page collects frequencies and times for emergency communications that I have found in sources, with the focus on Dalarna and Sweden. I only include what I have been able to check with SSA, IARU Region 1, local clubs and PTS. What I could not check I have either left out or marked *check*. Every row has a source.

Frequencies, times and repeaters change. Use the page as a starting point and always check the source before you rely on a detail.

The page goes with [NVIS and local-area antennas](/en/emcomm/nvis/), which explains which bands suit which time, with [Family and neighbours](/en/emcomm/family-and-neighbours/), which is about people without a licence, and with [Email](/en/emcomm/email/), [Chat](/en/emcomm/chat/) and [Handheld radio](/en/emcomm/quick-guides/komradio/).

## What exists and what does not

- I have not found any frequency that PTS, SSA or FRO point out as a Swedish emergency channel for amateur radio. What exists are the IARU Region 1 centres of activity below.
- IARU writes that there are no common emergency frequencies on VHF and UHF in Region 1. Local frequencies and repeaters are used there instead.
- FRO's page on amateur radio describes call signs but, as far as I could find, publishes no amateur radio nets or frequencies. That is why FRO has no row in the tables.
- SSA's community support section has a document, *Frekvensutvärdering för EmComm HF-trafik* (frequency evaluation for EmComm HF traffic, 2026-05-22), on [SSA's documents page](https://www.ssa.se/samhallsstod/dokument/). I could not open it, so I quote nothing from it. Read it yourself if you want SSA's assessment of HF frequencies.

**Times.** I give times as the source gives them. UTC is Swedish winter time minus 1 hour and Swedish summer time minus 2 hours.

## HF: IARU Region 1 centres of activity

IARU Region 1 has a list of *Centres of Activity* for emergency traffic. They are meeting points and not exact frequencies. Activity can be found up to about 20 kHz from the frequency, so listen first and do not go on top of an ongoing conversation. Sweden is listed for all five:

| Frequency | Band | Note | Source |
| --- | --- | --- | --- |
| 3,760 kHz | 80 m | Evening and night, see [NVIS](/en/emcomm/nvis/) | [IARU Region 1](https://www.iaru-r1.org/about-us/committees-and-working-groups/emcom/emergency-communications-frequencies/) |
| 7,110 kHz | 40 m | Daytime. SSA uses the frequency for its monthly exercises, see below | IARU Region 1, SSA |
| 14,300 kHz | 20 m | Long distances, not the local area | IARU Region 1 |
| 18,160 kHz | 17 m | Long distances | IARU Region 1 |
| 21,360 kHz | 15 m | Long distances | IARU Region 1 |

The notes on day and night are my own conclusions from how NVIS works and are not part of IARU's list. On 60 m I have not found any centre of activity.

## Digital modes

These frequencies are already on [Chat](/en/emcomm/chat/) and [Email](/en/emcomm/email/). They are dial frequencies for USB, and I have checked them against the programs' own pages. Always check in the program what applies to your version.

| System | Frequency | Note | Source |
| --- | --- | --- | --- |
| JS8Call | 3.578, 7.078, 10.130, 14.078, 18.104 and 21.078 MHz | The frequencies for 80, 40, 30, 20, 17 and 15 m in the user guide | [JS8Call User Guide](https://js8call.com/JS8Call-improved/d6/d14/md_docs_2user__guide_2JS8Call__User__Guide.html) |
| VarAC | 14.105 MHz main frequency. Also 7.105, 3.595, 21.105 and 28.105 MHz | Calling and beacons. Stations then move to a nearby frequency | [VarAC Quick Start Guide](https://www.varac-hamradio.com/post/varac-quick-start-guide), [VarAC FAQ](https://www.varac-hamradio.com/faq) |
| Winlink, HF | 3,594, 7,056 and 14,109 kHz | Centre frequencies that SK5UM in Flen scans. Check the current gateway list | [SK5UM](https://sk5um.com/winlink/), [Winlink gateway map](https://winlink.org/RMSChannels) |
| Winlink, VHF packet | 144.925 MHz | SK5UM and SM6YEC-10. Check that the gateway is active | SK5UM, [Winlink gateway map](https://winlink.org/RMSChannels) |

## VHF and UHF: calling frequencies and repeaters in Borlänge and Dalarna

| Frequency | What | Details | Source |
| --- | --- | --- | --- |
| 145.500 MHz | FM calling, 2 m | Calling frequency (mobile) in the band plan | [SSA band plan 144 MHz](https://www.ssa.se/vushf/wp-content/uploads/sites/12/2020/11/144-MHz.pdf) |
| 433.500 MHz | FM calling, 70 cm | Calling frequency in the band plan | [SSA band plan 432 MHz](https://www.ssa.se/vushf/wp-content/uploads/sites/12/2024/06/432-MHz.pdf) |
| 434.800 MHz | SK4RVN, repeater in Borlänge, analogue | Shift −2 MHz (input 432.800 MHz). CTCSS 85.4 Hz, no 1750 Hz tone | [Borlänge Sändareamatörer, SK4BW](https://www.sk4bw.net/repeater/) |
| 434.850 MHz | DMR, Borlänge | Input 432.850 MHz, colour code 12, repeater ID 240401 | SK4BW |
| 434.900 MHz | D-STAR, Borlänge | Input 432.900 MHz. R1 SK4BW B, R2 SK4BW G, UR CQCQCQ | SK4BW |
| 145.625 MHz | SK4RGL, repeater in Falun (RV50) | Shift −600 kHz. Opens with 1750 Hz or CTCSS 85.4 Hz. Linked to SK4RVN on talk group 24041 | [Falu Radioklubb, SK4AO](https://www.sk4ao.net/index.php/sv/info/repeatrar) |

Falu Radioklubb says that SK4RGL has battery backup and that a generator can be connected. According to SK4BW, SK4RVN is also an SvxLink node that always transmits CTCSS 85.4 Hz.

More about what to do with these channels, and about routines such as calling and short messages, is on [Handheld radio](/en/emcomm/quick-guides/komradio/). Sweden is also on IARU Region 1's list for 6 m, with 51.510 MHz FM. I cannot say anything more about that frequency.

SSA's repeater map is the best overall source for the rest of the country. I have not included other repeaters in Dalarna than the ones above, because I only found them in sources that are not the clubs' own.

## Licence-free

Channels for people without a licence, such as PMR446, hunting radio on 155 MHz and Meshtastic on 868/869 MHz, are on [Family and neighbours](/en/emcomm/family-and-neighbours/), with rules and sources.

## Regular activities I have found sources for

| Activity | When | Where | Source |
| --- | --- | --- | --- |
| SSA's JS8Call and Winlink exercise, net @SSASET | Last Sunday of the month, 19.00–20.00. Net control SM7MWA and SG5DXT | 7,110 kHz. Check in via Winlink. The information is from spring 2026, *check the current schedule* | [SSA](https://www.ssa.se/js8call-och-winlink-ovningar-var-2026/) |
| SSA's Winlink exercises in December | 13–31 December 2026 | Winlink | [SSA community support](https://www.ssa.se/samhallsstod/), see also [my post](/en/posts/2026-12-11-winlinkovningar/) |
| Winlink Wednesday | Check-in from Tuesday 12.00 UTC to Thursday 12.00 UTC | Winlink, over radio | See [Email](/en/emcomm/email/) |
| VarAC net | Sundays 14.00–16.00 UTC | 14.10875 MHz. *Check* against VarAC's site | [VarAC](https://www.varac-hamradio.com/), see [Chat](/en/emcomm/chat/) |
| Sunday round on SvxLink | Sundays at 21.00. The source gives no time zone, *check* | Talk group 2404910, activated automatically. Someone must call within 15 seconds | [Falu Radioklubb, SK4AO](https://www.sk4ao.net/index.php/sv/info/repeatrar) |

During the 2026 preparedness week SSA asked for Winlink messages to the tactical address SSA-BEREDSKAP, mostly via VARA HF. That was a one-off exercise and not a fixed activity. See [SSA community support](https://www.ssa.se/samhallsstod/).

See also the [calendar](/en/calendar/) for upcoming activities.

## My suggestions for listening times

There is no official Swedish listening schedule for amateur radio that I have been able to find. What follows is therefore only a suggestion that I and others can agree on in advance. It is **not** an official schedule, and it only applies to those who have agreed to it.

The idea is simple: you cannot listen all the time, especially not on batteries (see [Backup power](/en/emcomm/backup-power/)), so you listen briefly and regularly.

| Suggestion | How | Background |
| --- | --- | --- |
| Short slot every even hour | Listen during the first five minutes of every even hour on the agreed channel | The same routine as on [Handheld radio](/en/emcomm/quick-guides/komradio/) |
| Fixed slot morning and evening | For example at 08.00 and 20.00 Swedish time, ten minutes | One slot in daylight and one in darkness, in line with [NVIS](/en/emcomm/nvis/) |
| Day band | 40 m, 7,110 kHz | IARU Region 1 |
| Night band | 80 m, 3,760 kHz | IARU Region 1 |
| If nobody is heard | Go on to the next slot. Send a Winlink message instead | See [Email](/en/emcomm/email/) |

The choice of times, and of 7,110 and 3,760 kHz as day and night bands, is my own and is not taken from any source. If someone else is going to hear me, we have to agree on it in advance and be ready to change band if conditions demand it.

## Rules that apply (PTS)

The rules come from the PTS regulations [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/) and apply to amateur radio with a certificate:

- You need a certificate to transmit. Exceptions exist for training and demonstration under the supervision of a certificate holder (section 27).
- The call sign must be sent at the start and end of each connection and repeated at short intervals. Automatic stations must be identifiable (section 27).
- Maximum power is 200 W p.e.p. on 80 m (section 43), 40 m (section 48), 2 m (section 103) and 70 cm (section 123), and 15 W e.i.r.p. on 60 m (section 46).
- You may not encrypt the content so that it is hidden. That follows from the ITU Radio Regulations (25.2A), see [Chat](/en/emcomm/chat/).

## What I could not check

- Any official Swedish emergency frequency for amateur radio.
- Any nets or frequencies from FRO.
- The contents of SSA's frequency evaluation for EmComm HF traffic.
- The time zone for the Sunday round on SvxLink.
- Whether SSA's monthly exercise continues after spring 2026 on the same schedule.
- Repeaters in Dalarna other than SK4RVN and SK4RGL.

## See also

- [NVIS and local-area antennas](/en/emcomm/nvis/)
- [Family and neighbours](/en/emcomm/family-and-neighbours/)
- [Email](/en/emcomm/email/) and [Chat](/en/emcomm/chat/)
- [Handheld radio](/en/emcomm/quick-guides/komradio/)
- [Backup power](/en/emcomm/backup-power/)
- [Quick guides](/en/emcomm/quick-guides/)
- [EmComm overview](/en/emcomm/)

## Sources

- IARU Region 1, [Emergency Communications Frequencies](https://www.iaru-r1.org/about-us/committees-and-working-groups/emcom/emergency-communications-frequencies/).
- SSA, [Community support section](https://www.ssa.se/samhallsstod/) and [JS8Call and Winlink exercises, spring 2026](https://www.ssa.se/js8call-och-winlink-ovningar-var-2026/) (in Swedish).
- SSA, band plans [144 MHz](https://www.ssa.se/vushf/wp-content/uploads/sites/12/2020/11/144-MHz.pdf) and [432 MHz](https://www.ssa.se/vushf/wp-content/uploads/sites/12/2024/06/432-MHz.pdf) (in Swedish).
- Borlänge Sändareamatörer, [repeaters (SK4BW)](https://www.sk4bw.net/repeater/).
- Falu Radioklubb, [repeaters (SK4AO)](https://www.sk4ao.net/index.php/sv/info/repeatrar).
- [JS8Call User Guide](https://js8call.com/JS8Call-improved/d6/d14/md_docs_2user__guide_2JS8Call__User__Guide.html), [VarAC FAQ](https://www.varac-hamradio.com/faq) and [VarAC Quick Start Guide](https://www.varac-hamradio.com/post/varac-quick-start-guide).
- [SK5UM, Winlink](https://sk5um.com/winlink/) and the [Winlink gateway map](https://winlink.org/RMSChannels).
- FRO, [Amateur radio](https://fro.se/amatorradio/) (no frequencies or nets published there).
- PTS, [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/).
