+++
title = "NVIS and local-area antennas"
url = "/en/emcomm/nvis/"
description = "How a low dipole on 80, 60 and 40 metres covers Dalarna and large parts of Sweden: what NVIS is, choosing a band by day and night, antenna height, practical antennas and tips for portable use."
weight = 10
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
+++

When mobile networks and the internet are down, DX is rarely what I need. What I need is a reliable link within Dalarna and to nearby parts of Sweden. Shortwave on the low bands suits that, with an antenna that radiates steeply upwards instead of towards the horizon. That is called NVIS. This page explains what it is, how I choose a band and how a simple, low antenna can be set up, especially when I am out portable with QRP, mostly on CW.

The page goes with [Email](/en/emcomm/email/) and [Chat](/en/emcomm/chat/), which describe what you do over the link, with [Backup power](/en/emcomm/backup-power/), which covers the power, and with [Frequencies and listening schedule](/en/emcomm/frequencies/), which covers where and when to listen.

## What is NVIS?

NVIS stands for *Near Vertical Incidence Skywave*. The signal is sent almost straight up, is reflected in the ionosphere and comes back down in an area around the transmitter, roughly like under an umbrella. It is ordinary skywave, but with an antenna and a band chosen to cover the local area instead of long distances.

On higher bands such as 20 metres the signal leaves at a flatter angle and lands far away. The local area then ends up in a quiet zone where nobody hears you. On the low bands, and with an antenna that radiates high, that zone is filled in. I describe the background, and why a frequency only comes back if it is below the critical frequency of the ionosphere, on the page [MUF and the ionosphere](/en/about/ham-radio/muf-and-the-ionosphere/).

### How far does it reach?

The sources do not give exactly the same figure:

- A study from the Radiocommunications Agency Netherlands and the University of Twente starts from a continuous coverage area with a radius of at least 150 km around the transmitter, on frequencies between roughly 3 and 10 MHz. The study assumes 100 W and a half-wave dipole.
- Wikipedia summarises the usable range as 0–650 km (0–400 miles).

So I count cautiously on a few hundred kilometres and do not hope for more. How far it reaches on a given day depends on frequency, time of day, solar activity and antenna.

The distances below are as the crow flies from Borlänge. I calculated them from approximate coordinates, so they are rounded and only a rough guide:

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

All of Dalarna lies within about 250 km of Borlänge (Grövelsjön in the north is about that far). Stockholm, Gothenburg, Östersund and Sundsvall are within a few hundred kilometres, while Malmö and Umeå are at the edge of what NVIS can manage. Kiruna, at over 850 km, is outside.

## Which bands and why?

NVIS works best on the low bands, where the frequency is below the critical frequency of the ionosphere but still high enough not to be absorbed too much by the lower layers. In practice that means frequencies between roughly 2 and 10 MHz, and for me:

- **80 m** (3.5–3.8 MHz in Sweden). This is the evening and night band.
- **60 m** (5.3515–5.3665 MHz). It sits between the other two. In Sweden the maximum power is 15 W e.i.r.p. ([PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/), section 46), which is plenty for QRP but leaves no room for more power.
- **40 m** (7.0–7.2 MHz). This is the daytime band.

### Day and night

The rule of thumb from Dean Straw, N6BV, in QST is 40 m by day and 80 m at night. Wikipedia says the same for mid-latitudes: about 3.5 MHz at night and 7 MHz by day. At low solar activity, 160 m (1.8 MHz) may be needed on a winter night.

| Time | Band to start with | Why |
| --- | --- | --- |
| Day | 40 m (7.0–7.2 MHz) | The ionosphere is denser and reflects higher frequencies. 80 m is heavily absorbed by day. |
| In between, for example dawn and dusk | 60 m (5.3515–5.3665 MHz) or switch between 40 and 80 m | The critical frequency falls and rises, so the best band changes. |
| Evening and night | 80 m (3.5–3.8 MHz) | The critical frequency falls, and 40 m may then pass over the local area. |
| Winter night, low solar activity | 80 m, sometimes 160 m | The critical frequency can fall below 3.5 MHz. |

Wikipedia recommends choosing a frequency about 15% below the critical frequency. That is the same idea as the 85% rule on the MUF page. If you want to check the current critical frequency you can look at ionosonde data and maps for Europe, but the rule of thumb above goes a long way.

Two IARU emergency frequencies sit on exactly these bands: 3,760 kHz on 80 m and 7,110 kHz on 40 m. See [Frequencies and listening schedule](/en/emcomm/frequencies/).

## Antenna height

For NVIS something feels backwards: a low antenna is good. The horizontal antenna should be about 0.1–0.25 wavelengths above ground. Then a large part of the energy is reflected from the ground and goes upwards, which is exactly what NVIS wants. A high antenna, which is good for DX, radiates too flat.

Wikipedia gives the height as 1/20 to 1/4 wavelength, and about 1/5 as best for transmitting. The Dutch study found an optimum transmit height of 0.18–0.22 wavelengths over farmland and measured a loss of 12 dB when the antenna was lowered to 0.02 wavelengths. For receiving they saw an optimum near 0.16 wavelengths, and a 2–7 dB worse signal-to-noise ratio when it was lowered to 0.02.

These are the heights for my bands. The wavelength is calculated as 300/f, and the half-wave dipole length as roughly 143/f metres. The length is only a starting point that must be trimmed on site.

| Band | Example frequency | Wavelength | Height 0.1–0.25 λ | Half-wave dipole (approx.) |
| --- | --- | --- | --- | --- |
| 80 m | 3.6 MHz | 83 m | 8–21 m | 40 m |
| 60 m | 5.36 MHz | 56 m | 6–14 m | 27 m |
| 40 m | 7.1 MHz | 42 m | 4–10 m | 20 m |

Dean Straw's figures are more down to earth. For portable use he counts on a dual-band dipole for 80 and 40 m hung higher than about 3 m (10 ft), or an inverted V with the centre at about 6 m (20 ft). For a fixed station he counts on about 9 m (30 ft) for a 40 m dipole and about 18 m (60 ft) for an 80 m dipole. By his calculations a dipole 0.6 m (2 ft) above ground was about 9 dB worse than an inverted V with the centre at 6 m.

So it is worth getting the wire up a few metres, but it does not have to be perfect. If you have to be lower, 2–3 m is better than 0.5 m.

## Practical antennas

- **Low dipole or inverted V.** This is the simple solution. An inverted V needs only one mast in the middle, with the ends sloping down towards the ground. A pair of horizontal wires works well as long as they are not right at ground level.
- **Dual-band dipole for 80 and 40 m.** Straw counts on one for portable use. The point is that you can switch between the day and night band without changing antenna.
- **Vertical whip.** It is worse for NVIS because it has a null straight up. The Dutch study mentions that vehicle whips perform poorly for NVIS for exactly that reason.
- **Broadband antennas with resistors.** Straw reports that resistively loaded T2FD antennas often radiated too little on 40 and 80 m after Hurricane Katrina, and that simple two-band inverted Vs worked more reliably.
- **Reflector wire under the dipole.** A wire on the ground under the antenna can give a few dB extra, according to Wikipedia between roughly 2 and 6 dB depending on the source. It is an improvement to consider if the ground is poor, but not a must.

### The Chameleon antennas

I have the Chameleon CHA LEFS4010, CHA LEFS8010 and CHA Feather, and they are made for portable use. Whether such an antenna works well for NVIS depends on how it is hung, not on its name: it is the horizontal wire at low height, of the order shown in the table above, that does the job. Which bands and set-ups each model is made for is in the manufacturer's manuals. I report no measurements of my own here and so claim nothing about how they perform for NVIS. You can read more about what I have on the page [Equipment](/about/utrustning/).

## Tips for portable use

- **Decide the band before you leave.** Look at the time of day and choose 40 m by day and 80 m in the evening. With a dual-band dipole you can switch on site.
- **Calculate the wire at home.** Use the table above as a start, cut a little long and trim on site. An inverted V comes out slightly shorter than a horizontal dipole.
- **Get the centre up a few metres.** A fibreglass mast of about 6 m is enough to reach the level Straw counts on for portable use. Trees, posts and fences also work.
- **Keep the ends out of reach.** The ends of a low dipole are near the ground. Straw warns that a very low antenna easily becomes a trip wire, and that it can give RF burns if you touch it while transmitting. Mark the ends and tie them off with visible tape.
- **Feed line and noise.** Lay the feed line so that it does not hang in the antenna, and preferably put a common-mode choke at the feed point. Place the antenna away from houses and electronics. Noise is often what limits you on the low bands, so a quiet spot matters. Battery operation is often quieter than a mains supply, see [Backup power](/en/emcomm/backup-power/).
- **QRP.** The figures above assume 100 W. With QRP I have less margin, so antenna height and a quiet spot matter more. CW with a narrow filter helps against the noise.
- **Both ends need NVIS.** Wikipedia points out that it makes a big difference if the other station also has an NVIS antenna. So agree in advance on band and time, see [Frequencies and listening schedule](/en/emcomm/frequencies/).
- **Try it beforehand.** SSA's JS8Call and Winlink exercises on 7,110 kHz are a chance to hear how 40 m works within Sweden. SK5UM in Flen, about 170 km from Borlänge, is an example of a Winlink station within NVIS distance, see [Email](/en/emcomm/email/). Check the current gateway list before you count on it.

## See also

- [Frequencies and listening schedule](/en/emcomm/frequencies/)
- [Family and neighbours](/en/emcomm/family-and-neighbours/)
- [Email](/en/emcomm/email/) and [Chat](/en/emcomm/chat/)
- [Backup power](/en/emcomm/backup-power/)
- [Handheld radio](/en/emcomm/quick-guides/komradio/)
- [MUF and the ionosphere](/en/about/ham-radio/muf-and-the-ionosphere/)
- [Quick guides](/en/emcomm/quick-guides/)
- [EmComm overview](/en/emcomm/)

## Sources

- Dean Straw, N6BV, [What's the Deal About NVIS?](https://www.arrl.org/files/file/QST%20Binaries/Straw1205.pdf), QST, December 2005. Rule of thumb for day and night, heights for portable and fixed stations, warning about very low antennas, experience after Katrina.
- B. A. Witvliet et al., [Near Vertical Incidence Skywave Propagation: Elevation Angles and Optimum Antenna Height for Horizontal Dipole Antennas](https://doi.org/10.1109/MAP.2015.2397071), IEEE Antennas and Propagation Magazine, February 2015. Coverage with a radius of at least 150 km, optimum antenna height, loss with a low antenna.
- Wikipedia, [Near vertical incidence skywave](https://en.wikipedia.org/wiki/Near_vertical_incidence_skywave). Range 0–650 km, frequency choice, antenna height 1/20–1/4 wavelength, reflector wire.
- PTS, [PTSFS 2025:1](https://pts.se/regelbibliotek/foreskrifter-ptsfs-20251-om-undantag-fran-tillstandsplikt-for-anvandning-av-vissa-radiosandare/), section 46: the 60 m band 5.3515–5.3665 MHz, 15 W e.i.r.p.
- The distances from Borlänge are my own great-circle calculations from approximate coordinates.
