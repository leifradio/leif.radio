+++
title = "NVIS and local-area antennas"
url = "/en/preparedness/emcomm/nvis/"
aliases = ["/emcomm/nvis/", "/preparedness/nvis/"]
description = "How a low dipole on 80, 60 and 40 metres covers Dalarna and large parts of Sweden: what NVIS is, choosing a band by day and night, antenna height, practical antennas and tips for portable use."
weight = 10
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

When mobile networks and the internet are down, DX is rarely what I need. What I need is a reliable link within Dalarna and to nearby parts of Sweden. Shortwave on the low bands suits that, with an antenna that radiates steeply upwards instead of towards the horizon. That is called NVIS. This page explains what it is, how I choose a band and how a simple, low antenna can be set up, especially when I am out portable with QRP, mostly on CW.

The page goes with [Email](/en/preparedness/emcomm/email/) and [Chat](/en/preparedness/emcomm/chat/), which describe what you do over the link, with [Backup power](/en/preparedness/backup-power/), which covers the power, and with [Frequencies and listening schedule](/en/preparedness/emcomm/frequencies/), which covers where and when to listen.

## What is NVIS?

NVIS stands for *Near Vertical Incidence Skywave*. The signal is sent almost straight up, is reflected in the ionosphere and comes back down in an area around the transmitter, roughly like under an umbrella. It is ordinary skywave, but with an antenna and a band chosen to cover the local area instead of long distances.

On higher bands such as 20 metres the signal leaves at a flatter angle and lands far away. The local area then ends up in a quiet zone where nobody hears you. On the low bands, and with an antenna that radiates high, that zone is filled in. I describe the background, and why a frequency only comes back if it is below the critical frequency of the ionosphere, on the page [MUF and the ionosphere](/en/about/ham-radio/muf-and-the-ionosphere/).

### How far does it reach?

I count cautiously on a few hundred kilometres and do not hope for more. How far it reaches on a given day depends on frequency, time of day, solar activity and antenna.

{{< figure src="/img/nvis-karta-en.svg" alt="Map of Sweden with three rings around Borlänge at 150, 300 and 500 km: poor, normal and good conditions for NVIS" >}}

The distances below are as the crow flies from Borlänge:

| Place | Distance from Borlänge (approx.) |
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
| Gothenburg | 365 km |
| Umeå | 450 km |
| Malmö | 560 km |

All of Dalarna lies within about 250 km of Borlänge. Stockholm, Gothenburg, Östersund and Sundsvall are within a few hundred kilometres, while Malmö and Umeå are at the edge of what NVIS can manage. Kiruna, at over 850 km, is outside.

## Which bands and why?

NVIS works best on the low bands, where the frequency is below the critical frequency of the ionosphere but still high enough not to be absorbed too much by the lower layers. In practice that means frequencies between roughly 2 and 10 MHz, and for me:

- **80 m** (3.5–3.8 MHz in Sweden). This is the evening and night band.
- **60 m** (5.3515–5.3665 MHz). It sits between the other two. In Sweden the maximum power is 15 W e.i.r.p. ([PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/), section 46), which is plenty for QRP but leaves no room for more power.
- **40 m** (7.0–7.2 MHz). This is the daytime band.

### Day and night

The rule of thumb is 40 m by day and 80 m at night. At low solar activity, 160 m (1.8 MHz) may be needed on a winter night.

| Time | Band to start with | Why |
| --- | --- | --- |
| Day | 40 m (7.0–7.2 MHz) | The ionosphere is denser and reflects higher frequencies. 80 m is heavily absorbed by day. |
| In between, for example dawn and dusk | 60 m (5.3515–5.3665 MHz) or switch between 40 and 80 m | The critical frequency falls and rises, so the best band changes. |
| Evening and night | 80 m (3.5–3.8 MHz) | The critical frequency falls, and 40 m may then pass over the local area. |
| Winter night, low solar activity | 80 m, sometimes 160 m | The critical frequency can fall below 3.5 MHz. |

Two IARU emergency frequencies sit on exactly these bands: 3,760 kHz on 80 m and 7,110 kHz on 40 m. See [Frequencies and listening schedule](/en/preparedness/emcomm/frequencies/).

## Antenna height

For NVIS something feels backwards: a low antenna is good. The horizontal antenna should be about 0.1–0.25 wavelengths above ground. Then a large part of the energy is reflected from the ground and goes upwards, which is exactly what NVIS wants. A high antenna, which is good for DX, radiates too flat.

These are the heights for my bands. The length is only a starting point that must be trimmed on site.

| Band | Example frequency | Wavelength | Height 0.1–0.25 λ | Half-wave dipole (approx.) |
| --- | --- | --- | --- | --- |
| 80 m | 3.6 MHz | 83 m | 8–21 m | 40 m |
| 60 m | 5.36 MHz | 56 m | 6–14 m | 27 m |
| 40 m | 7.1 MHz | 42 m | 4–10 m | 20 m |

## Practical antennas

- **Low dipole or inverted V.** This is the simple solution. An inverted V needs only one mast in the middle, with the ends sloping down towards the ground. A pair of horizontal wires works well as long as they are not right at ground level.
- **Dual-band dipole for 80 and 40 m.** The point is that you can switch between the day and night band without changing antenna.
- **Vertical.** It is worse for NVIS because it has a null straight up.
- **Broadband antennas.** Antennas that cover several bands without changing the wire, for example the Chameleon antennas below. Handy when you switch between the day and night band.
- **Radial under the dipole.** A wire on the ground under the antenna can give a few dB extra. It is an improvement to consider if the ground is poor, but not a must.

### The Chameleon antennas

I have the Chameleon NVIS, CHA LEFS4010, CHA LEFS8010 and CHA Feather, and they are all made for portable use. The Chameleon NVIS is made for exactly this. You can read more about what I have on the page [Equipment](/en/about/gear/).

## Tips for portable use

- **Decide the band before you leave.** Look at the time of day and choose 40 m by day and 80 m in the evening. With a dual-band dipole you can switch on site.
- **Cut the antenna wire at home.** Use the table above as a start, cut a little long and trim on site. An inverted V comes out slightly shorter than a horizontal dipole.
- **Get the centre up a few metres.** A fibreglass mast of 6–10 m is plenty for 40 and 60 m. On 80 m the antenna likes to sit a bit higher, about 8–21 m according to the table above, but a lower height works as a compromise. Trees, posts and fences also work.
- **Keep the ends out of reach.** The ends of a low dipole are near the ground. It is a good idea to mark the ends so that nobody trips over them.
- **Feed line and noise.** Lay the feed line so that it does not hang in the antenna, and preferably put a choke on the antenna side. Place the antenna away from houses and electronics. Noise is often what limits you on the low bands, so a quiet spot matters. Battery operation is often quieter than a mains supply, see [Backup power](/en/preparedness/backup-power/).
- **QRP.** With QRP I have less margin than a normal 100 W station, so antenna height and a quiet spot matter more. CW with a narrow filter helps against the noise.
- **Try it beforehand.** SSA's JS8Call and Winlink exercises on 7,110 kHz are a chance to hear how 40 m works within Sweden. SK5UM in Flen, about 170 km from Borlänge, is an example of a Winlink station within NVIS distance, see [Email](/en/preparedness/emcomm/email/). Check the current gateway list before you count on it.

## See also

- [Frequencies and listening schedule](/en/preparedness/emcomm/frequencies/)
- [Family and neighbours](/en/preparedness/family-and-neighbours/)
- [Email](/en/preparedness/emcomm/email/) and [Chat](/en/preparedness/emcomm/chat/)
- [Backup power](/en/preparedness/backup-power/)
- [Handheld radio](/en/preparedness/emcomm/quick-guides/komradio/)
- [MUF and the ionosphere](/en/about/ham-radio/muf-and-the-ionosphere/)
- [Quick guides](/en/preparedness/emcomm/quick-guides/)
- [EmComm overview](/en/preparedness/emcomm/)
