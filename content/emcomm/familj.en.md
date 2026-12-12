+++
title = "Family and neighbours"
url = "/en/emcomm/family-and-neighbours/"
description = "How family and neighbours without a licence can reach me when the phone does not work: PMR446, hunting radio on 155 MHz and Meshtastic on 868 MHz, plus a simple communication plan on paper to fill in."
weight = 12
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
+++

Amateur radio does not help my family if they cannot reach me. Most people around me have no licence, and without a certificate you may not transmit on the amateur bands (the exception is training and demonstration under the supervision of a certificate holder, section 27 of [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/)). So I need a few simple ways of reaching each other that do not need a certificate, and a plan that everyone knows before anything happens.

This page summarises what can be used without a licence and gives a template for the plan. The details about the radio types are on [Handheld radio](/en/emcomm/quick-guides/komradio/). Which bands I listen on myself is on [Frequencies and listening schedule](/en/emcomm/frequencies/) and [NVIS and local-area antennas](/en/emcomm/nvis/).

## What you can use without a certificate

The rules come from the PTS regulations PTSFS 2025:1 on exemption from licensing. The equipment shares the frequencies with others, and PTS writes that its users have a higher risk of interference and no right to protection from it ([PTS on exemptions](https://pts.se/radio/radiotillstand/undantag-fran-tillstandsplikt/), in Swedish).

| Type | Frequency | Power and conditions | Range | Source |
| --- | --- | --- | --- | --- |
| PMR446 | 446.0–446.2 MHz | Max 500 mW e.r.p. Handheld radio with a fixed antenna. No base station and no repeater (section 128) | Often a few hundred metres to about a kilometre, more with a clear line of sight (see [Handheld radio](/en/emcomm/quick-guides/komradio/)) | PTSFS 2025:1, [ECC/DEC/(15)05](https://docdb.cept.org/download/b8797390-4577/ECCDec1505.pdf) |
| Hunting radio | 155.400, 155.425, 155.450, 155.475, 155.500 and 155.525 MHz | Max 5 W e.r.p., 25 kHz channel spacing. The equipment must be intended for it and CE marked (section 109) | Typically longer than PMR, but limited by hills, houses and forest (see Handheld radio) | PTSFS 2025:1, [SRFA](https://srfa.se/kunskap/samhallsviktig-radio/jakt-och-friluftsradio/) |
| Meshtastic (LoRa) | 869.40–869.65 MHz (region EU_868) | Max 500 mW e.r.p. Duty cycle max 10% unless other approved technology is used (section 146) | Depends on terrain and antenna height. I have no measurements of my own to report | PTSFS 2025:1, [Meshtastic](https://meshtastic.org/docs/configuration/radio/lora/) |

More details, with notes on channel numbers and on what applies to hunting radio:

- **PMR446.** PTS gives no channel numbers. The 16 analogue channels with 12.5 kHz spacing come from the CEPT decision ECC/DEC/(15)05, and older sets have only 8 channels. All sets must be set to the same channel. I have not found any official Swedish emergency channel for PMR446.
- **Hunting radio.** The frequencies are given in the PTS regulations for *mobile radio transmitters for agriculture, forestry and hunting*. The four lowest (155.400–155.475 MHz) may not be used on Swedish inland waters or in territorial waters. The section mentions no hunting licence, and SRFA writes that anyone may transmit if the equipment and use follow the rules. It is still intended for that field of use, so for everyday family use PMR446 is the simpler choice. Check with PTS if you are unsure. An amateur radio that can be set to 155 MHz does not make the transmission licence-free.
- **Meshtastic.** All nodes must have the same region (EU_868), the same modem preset and the same frequency slot. My own node must not be set to more power than the rules allow. MeshCore and similar systems have their own defaults that I could not check here, so *check in the app against the PTS table* before you use them.

**My amateur radios are not PMR446 devices.** So I need my own approved PMR446 handheld to be able to answer the family on their channel. The same goes for hunting radio.

## The plan on paper

Radios and batteries are only half the solution. The rest is agreements made beforehand, and they should be on paper. A plan that only sits in a phone or on a computer does not help when the power is gone. Print the page, fill it in by hand and keep it together with the radio.

The Swedish Civil Defence and Resilience Agency (MCF) gives some advice that fits here ([MCF: access to communication in a crisis](https://www.mcf.se/sv/rad-till-privatpersoner/hemberedskap---preppa-for-en-vecka/tillgang-till-kommunikation-i-kris/), in Swedish):

- Sveriges Radio P4 is the preparedness channel. You then need a radio that runs on battery, solar or a crank.
- Write important phone numbers on paper.
- Decide on a meeting place with family or friends.
- Find out beforehand where the municipality's *trygghetspunkter* (public support points) are.
- 113 13 is the national information number. If 112 does not work, go to the nearest fire station and use the emergency phone there.
- Keep in touch with your neighbours and help each other.

### Who calls whom, when and on which channel

Fill in one row for each person. Some suggestions to start from, which I find reasonable myself:

- Whoever is at home listens. Whoever is out or on the way calls.
- Everyone listens for five minutes at every even hour, in line with [Handheld radio](/en/emcomm/quick-guides/komradio/). It saves battery.
- The same channel for everyone, and a reserve channel if the first is busy or poor.
- If nobody can reach anybody after a couple of slots, you go to the meeting place.

| Person | Radio type | Channel or frequency | Reserve channel | Listens when | Phone number |
| --- | --- | --- | --- | --- | --- |
| Leif |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |
| &nbsp; |  |  |  |  |  |

### Channel plan

| Type | Channel or frequency | Reserve | Note |
| --- | --- | --- | --- |
| PMR446, channel |  |  | All sets on the same channel |
| Hunting radio, frequency |  |  | Agree on the frequency and not on a channel number, because manufacturers number them differently |
| Meshtastic |  |  | Region EU_868, same preset and frequency slot |
| Amateur radio (Leif) |  |  | See [Frequencies and listening schedule](/en/emcomm/frequencies/) |

### Meeting places

| Level | Place | How long do we wait? |
| --- | --- | --- |
| 1. At home |  |  |
| 2. Near home (for example a neighbour, a square or a school) |  |  |
| 3. Further away (for example at relatives) |  |  |
| The municipality's trygghetspunkt |  |  |

### What a message looks like

Keep it short and clear. Four things should be in it: where I am, how I am, what I need and when I listen next. Say names and places clearly, preferably twice if it matters. Example: "Evalena, this is Leif, over."

## Neighbours

Neighbours are often the ones closest when something happens, and they are within PMR446 range. It can be worth asking beforehand whether they have a radio, whether they want to take part and on which channel. I cannot decide for anyone else, so it is an offer and not a requirement. Messages on PMR446 are heard by everyone listening on the channel, so do not send anything you do not want heard.

## See also

- [Handheld radio](/en/emcomm/quick-guides/komradio/)
- [Frequencies and listening schedule](/en/emcomm/frequencies/)
- [NVIS and local-area antennas](/en/emcomm/nvis/)
- [Email](/en/emcomm/email/) and [Chat](/en/emcomm/chat/)
- [Backup power](/en/emcomm/backup-power/)
- [Quick guides](/en/emcomm/quick-guides/)
- [EmComm overview](/en/emcomm/)

## Sources

- PTS, [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/) (in Swedish): section 27 (certificate), 109 (155 MHz), 128 (PMR446), 146 (869.40–869.65 MHz).
- PTS, [Exemption from licensing](https://pts.se/radio/radiotillstand/undantag-fran-tillstandsplikt/) (in Swedish).
- CEPT, [ECC/DEC/(15)05](https://docdb.cept.org/download/b8797390-4577/ECCDec1505.pdf) on PMR446.
- SRFA, [Hunting and outdoor radio](https://srfa.se/kunskap/samhallsviktig-radio/jakt-och-friluftsradio/) (in Swedish).
- Meshtastic, [LoRa configuration](https://meshtastic.org/docs/configuration/radio/lora/).
- MCF, [Access to communication in a crisis](https://www.mcf.se/sv/rad-till-privatpersoner/hemberedskap---preppa-for-en-vecka/tillgang-till-kommunikation-i-kris/) (in Swedish).
