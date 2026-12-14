+++
title = "Backup power"
url = "/en/preparedness/backup-power/"
aliases = ["/emcomm/backup-power/"]
description = "Backup power for amateur radio: power draw, energy budget, LiFePO4 batteries, solar, connectors, generators and rules of thumb for emergency communications."
weight = 3
summary = "Power draw, energy budget, LiFePO4 batteries, solar and how long my backup power lasts."
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

{{< reservkraft-meters left="/img/matare-en.svg" leftAlt="Backup power meter with the needle at 30 days" right="/img/matare-forlaggning-en.svg" rightAlt="Shelter meter with the needle at 34 days" caption="My own preparedness right now: backup power for about 30 days and shelter for about 34 days. Food and water are on [Home preparedness](/en/preparedness/home-preparedness/)." >}}

A radio that runs on 12 V can keep working when the power grid and mobile networks are down. That is one of the reasons radio amateurs have a place in crisis preparedness. But it requires the power supply to be thought through and tested in advance. This page collects what I think is good to know about backup power for amateur radio. For how to communicate once you are on the air, see the [Email](/en/preparedness/emcomm/email/) and [Chat](/en/preparedness/emcomm/chat/) pages.

## Why backup power?

During a prolonged power outage, most things that depend on electricity stop working, and after a while so do mobile networks and the internet. A portable or home-built radio station powered from a battery is then independent of the grid. QRP radios draw little current, so a modest battery lasts a long time. That makes it possible to send messages, listen for information and stay in touch when other things do not work.

## Power draw

How long a battery lasts depends on how much the equipment draws, and there is a big difference between receiving and transmitting. Here are the manufacturers' own figures for some of my radios:

| Radio | Receive | Transmit |
| --- | --- | --- |
| Elecraft KX2 | 150 mA typical (backlight and preamp off, no signal), as low as 135 mA | 1–2 A typical |
| Icom IC-705 (13.8 V) | 0.3 A standby, 0.5 A at max audio (typical) | less than 3 A at 10 W |
| Lab599 TX-500MP | up to 100 mA (with backlight, no preamp, no signal) | 1–3 A |
| Kenwood TH-D75 (13.8 V) | 155 mA with squelch closed, 260 mA at rated audio output | 1.4 A on high power (5 W) |

The manufacturers measure under different conditions, so the figures cannot be compared exactly with each other. As a rule of thumb, the QRP radios draw about 0.1–0.5 A on receive and about 1–3 A when transmitting at 10 W.

A 100 W station draws considerably more. FlexRadio states for the FLEX-8000 series that 13.8 V at 25 A is required to transmit at full power (100 W nominal), and recommends a power supply capable of at least 25 A continuous. For a rough energy budget you can count on the order of 20 A on transmit, but that is an estimate and not a manufacturer figure.

Do not forget what sits around the radio: computer, modem, lighting and chargers also draw current.

## Energy budget

A simple example for a QRP station. I assume 0.3 A on receive and 2.5 A on transmit, and that the radio is used 8 hours per day. The figures are chosen as examples within the ranges above.

The average consumption is calculated as:

*average current = share transmitting × transmit current + share receiving × receive current*

| Transmit/receive ratio | Calculation | Average current | Per day (8 h) | 20 Ah lasts |
| --- | --- | --- | --- | --- |
| 1:4 (20 % transmitting) | 0.2 × 2.5 + 0.8 × 0.3 | 0.74 A | 5.9 Ah | about 27 h of use, just over 3 days |
| 1:9 (10 % transmitting) | 0.1 × 2.5 + 0.9 × 0.3 | 0.52 A | 4.2 Ah | about 38 h of use, almost 5 days |

Example of how long the battery lasts at 1:4: 20 Ah / 0.74 A ≈ 27 hours, and 27 / 8 ≈ 3.4 days with 8 hours of use per day.

Allow for a margin. The battery's usable capacity, cold, age and other equipment mean that in practice it will be less. In a CW QSO you transmit about half the time during the contact itself, so the ratio depends a lot on how you operate.

## Batteries

**Why LiFePO4.** Lithium iron phosphate batteries (LiFePO4) are light in relation to their capacity and keep a steady voltage during discharge. Many have a built-in protection system (BMS) that protects against overcharging, deep discharge and short circuits. Check what applies to your particular battery.

**Charging.** Use a charger intended for LiFePO4. Do not charge a standard LiFePO4 battery when it is colder than 0 °C. The battery's protection system usually stops charging until the cells have warmed up, but bring the battery indoors first.

**Storage.** Store the battery dry and disconnected from loads and chargers. For long-term storage, about half charge is often recommended, with checking and charging every few months. Follow the manufacturer's instructions.

**Fuses.** Put a fuse close to the battery, in the positive lead. The fuse protects the cable if there is a short circuit further along the installation.

## Solar

A 50–100 W solar panel with a charge controller can keep the battery charged over a longer period without mains power. An MPPT controller makes better use of the panel than simpler controllers, especially when the light varies.

In the Swedish winter it is realistic to expect little. The days are short, the sun is low and the panel may be covered in snow. Solar is a good complement, but do not count on it alone keeping the station running in the middle of winter. Have enough battery capacity and another way to charge.

## Connectors and distribution

Anderson Powerpole is a common standard for 12 V in amateur radio. Red is used for positive and black for negative. If all cables and devices have the same connector and the same polarity, it is quick to reconnect, and you do not have to look for adapters when you are in a hurry.

A distribution box with fuses and several outputs makes it easy to connect radio, charger and accessories in an orderly way.

## Generator or car

A generator can charge the batteries or power a power supply during a long outage. Some inverter generators, especially simpler models, can cause interference on HF, especially on the lower bands. A mains filter at the generator outlet and distance between the generator and the antenna can help. Test in advance how much interference your generator causes.

The car can also be used as a power source, but keep in mind that a starter battery is not made to be deeply discharged, and that the engine should not run in an enclosed space. Follow the instructions for the car and the battery.

## Internal batteries

Several portable radios can run from their own battery:

- **IC-705:** the BP-272 battery is a lithium-ion battery of 7.4 V and 2000 mAh (typical). On battery the radio gives at most 5 W, and Icom states about 3 hours of operating time at a transmit/receive/standby ratio of 1:1:8.
- **KX2:** the internal KXBT2 battery is a lithium-ion battery of 11 V and 2.6 Ah, and Elecraft states up to 8 hours of typical use.
- **TH-D75:** the KNB-75LA battery is a lithium-ion battery of 7.4 V and 1820 mAh. Kenwood states about 6 hours of operating time on high power.

The internal batteries are convenient but have limited capacity. For longer operation an external battery is needed.

## My own setup

**My goal.** My goal is to be prepared for about 30 days, both for emergency communication and for everything else needed to manage well on my own: food, water and the rest.

**Food and water.** Without food and water, backup power doesn't matter, so make sure you have enough to get by. My household currently has about 22 days of food stored, so we need to make a bit more of an effort to extend that by another week or so.

**Shelter.** For heating we have firewood that lasts for about 20 days of heating in the house. If the house doesn't work out, we also have a Tentipi Safir 9 with a diesel stove, and diesel for two weeks of heating. Together that makes about 34 days, so we have a bit of margin to the 30-day goal there.

**Home.** At the home station I have four LiFePO4 batteries of 100 Ah each.

**Portable.** Portable, I have one 100 Ah and one 50 Ah LiFePO4 battery. In addition, I have several smaller Bioenno batteries.

**Charging.** To charge the batteries I have a few stationary solar panels from EcoFlow and several portable solar panels from PowerFilm.

**When the sun isn't shining.** Then I have a Honda generator that runs on petrol and an EcoFlow generator that runs on petrol or LPG (gasol).

A rough comparison with the energy budget above: four 100 Ah batteries make 400 Ah nominal at home. Compared with the QRP example of about 4–6 Ah per day, that is a lot of margin. It is a rough calculation that does not take into account usable capacity, other loads, or how much the solar panels and generators manage to charge.

### How long do my batteries last?

Here I calculate how long the batteries last with about 2 hours of radio per day, without any recharging. This is the worst case, with neither sun nor a generator.

**Assumptions**

- **Usable capacity:** 90% of nominal for LiFePO4. At home that is 0.9 × 400 = 360 Ah, and portable 0.9 × 150 = 135 Ah.
- **Transmit and receive:** the same ratio as in the example above, 1:4 (20% transmit) and 1:9 (10% transmit). The average current is calculated the same way.
- **At home:** my FlexRadio FLEX-8400, a 100 W station. I count on about 20 A on transmit (the estimate above) and about 2 A on receive. The receive current is an estimate, because I have not found a manufacturer figure for it. The FlexRadio is controlled from a computer, so I also count a computer and accessories at about 30 W on average during the 2 hours, which corresponds to about 2.5 A at 12 V.
- **Portable:** the TX-500MP with 0.1 A on receive and 2.5 A on transmit at 10 W. In addition, a laptop at about 30 W on average, or about 2.5 A at 12 V, through a DC adapter. If the laptop runs on 230 V through an inverter, the inverter losses come on top of that.

| Setup | Ratio | Average current | Per day (2 h) | Usable | Lasts |
| --- | --- | --- | --- | --- | --- |
| Home, FLEX-8400 + computer | 1:4 | 5.6 + 2.5 = 8.1 A | 16.2 Ah | 360 Ah | about 22 days (about 3 weeks) |
| Home, FLEX-8400 + computer | 1:9 | 3.8 + 2.5 = 6.3 A | 12.6 Ah | 360 Ah | about 29 days (about 4 weeks) |
| Portable, TX-500MP + laptop | 1:4 | 0.58 + 2.5 = 3.1 A | 6.2 Ah | 135 Ah | about 22 days (about 3 weeks) |
| Portable, TX-500MP + laptop | 1:9 | 0.34 + 2.5 = 2.8 A | 5.7 Ah | 135 Ah | about 24 days (just over 3 weeks) |

**At home, calculation at 1:4:** the radio draws 0.2 × 20 + 0.8 × 2 = 5.6 A on average. With the computer that is 5.6 + 2.5 = 8.1 A, and over 2 hours 8.1 × 2 = 16.2 Ah per day. The batteries then last 360 / 16.2 ≈ 22 days.

**Portable, calculation at 1:4:** the radio draws 0.2 × 2.5 + 0.8 × 0.1 = 0.58 A on average. With the laptop that is 0.58 + 2.5 ≈ 3.1 A, and over 2 hours about 6.2 Ah per day. The batteries then last 135 / 6.2 ≈ 22 days. The laptop accounts for about 80% of the consumption (2.5 of 3.1 A), so it is what decides how long things last portable.

If you only count on 80% usable capacity, the time is about 10% shorter, around 20 days instead of 22. With the solar panels and the generators it lasts longer, as long as they manage to charge more than is used. Also keep in mind that the batteries may be needed for other things than the radio, such as lighting, and that cold reduces the capacity.

At 2 hours of radio per day, the batteries thus last about 3–4 weeks without recharging. It is the solar panels and the generators that take me all the way to my goal of 30 days.

## Rules of thumb

- **Test the whole chain.** Turn off the mains a few times a year and run the radio on backup power, from battery to antenna. That is when you notice what is missing.
- **Keep the batteries charged.** An empty battery does not help when it is needed.
- **Keep a checklist.** Write down what is included, where it is and how it is connected, so that it can be used even when things are stressful.

## See also

- [Email](/en/preparedness/emcomm/email/) – email over radio with Winlink
- [Chat](/en/preparedness/emcomm/chat/) – JS8Call and VarAC
- [Quick guides](/en/preparedness/emcomm/quick-guides/)

## Sources

- [Elecraft KX2](https://elecraft.com/products/kx2-ssb-cw-data-80-10-m-transceiver)
- [Icom IC-705 brochure (PDF)](https://www.icomeurope.com/wp-content/uploads/2020/08/IC-705_BRO_ENG_A4_20200731.pdf)
- [Lab599 TX-500MP manual (PDF)](https://downloads.lab599.com/TX500MP/Lab599-TX500MP-User-Manual-EN.pdf)
- [Kenwood TH-D75A specifications](https://www.kenwood.com/usa/com/amateur/th-d75a/spec.html)
- [FlexRadio FLEX-8000 hardware reference manual (PDF)](https://edge.flexradio.com/www/offload/20241127074719/FLEX-8000-Hardware-Reference-Manual-v1.0.pdf)
