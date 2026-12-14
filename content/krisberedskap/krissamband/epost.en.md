+++
title = "Email"
url = "/en/preparedness/emcomm/email/"
aliases = ["/emcomm/email/", "/preparedness/email/"]
description = "How to send and receive email over amateur radio with Winlink: account, software, connection modes, gateways, peer-to-peer and rules."
weight = 5
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

With Winlink you can send and receive email-like messages over amateur radio, even when you have no internet connection yourself. This page is an introduction to how it works and how to get started. For how I connect my own equipment there are more detailed [quick guides](/en/preparedness/emcomm/quick-guides/).

## What is Winlink?

Winlink is a worldwide radio email system run by volunteers from the amateur radio community. Your computer runs a Winlink program that connects over radio to an **RMS gateway**, a radio station that is itself connected to Winlink's central message servers (**CMS**). From there the message can go on to an ordinary email address or to another Winlink user. Your address becomes `CALLSIGN@winlink.org`.

What makes Winlink interesting for emergency communications is that your own station only needs radio, not internet. As long as you can reach a gateway that has internet, you can send email to the outside world. If the internet is not working at all, there are also ways to send messages directly between radio stations or through Winlink's radio-linked network (see below).

It does not replace mobile networks or the internet, and it requires practice. But it is an extra way to get written information through when the usual channels are not working.

## Account and password

There is no special form to fill in to create an account. According to Winlink's FAQ, you are registered automatically the first time you connect to the system, either over radio or over Telnet (via the internet). Winlink Express guides you through creating the account. If you have internet, you can set a permanent password right away. If you connect over radio the first time, a temporary password is sent to your Winlink account, and you retrieve it on your next connection.

You need a valid amateur radio licence, since you transmit on the amateur bands.

An account that has not been in contact with the server for 400 days is removed from the database.

## Software

- **[Winlink Express](https://winlink.org/WinlinkExpress)** is the most common program and runs on Windows. It has built-in support for most connection modes and a help file that is worth reading.
- **[Pat](https://getpat.io/)** is a free, open-source program for Linux, macOS and Windows, and therefore also runs on a Raspberry Pi. It has both a graphical interface and a command-line interface, and supports VARA, ARDOP, PACTOR, AX.25 packet and Telnet.

## Connection modes

Which mode suits you depends on your radio and modem, and on the distance to the gateway.

**VHF/UHF packet (AX.25).** This is local traffic on 2 metres or 70 cm, usually at 1200 baud. You need a TNC, that is, a modem for packet radio. The Kenwood TH-D75 has a built-in KISS TNC that can be used for this, over USB or Bluetooth. The DIY599 LiNK500MP MK3 is also a TNC and audio interface, but it is built for the TX-500MP HF radio. VHF range is limited to the local area, unless a gateway or digipeater is within reach.

**HF with VARA.** VARA HF is a Windows modem program that offers high speed compared with other HF modes. It works with an HF radio and an audio interface, for example the Icom IC-705, which has a built-in USB sound card, or the Lab599 TX-500MP with the LiNK500MP. VARA can be downloaded from the [VARA website](https://rosmodem.wordpress.com/) or [Winlink's download page](https://downloads.winlink.org/VARA%20Products/). Without a licence key VARA runs more slowly, and the key is tied to your callsign. On Linux and Mac, VARA can run through Wine together with Pat.

**HF with ARDOP.** ARDOP is an open and free HF modem that is built into the Winlink programs, and Pat has built-in support for it. It is slower than VARA but needs no licence and works well for practice.

**Telnet.** With Telnet you connect to Winlink over the internet instead of over radio. It is a good way to practise writing, sending and reading messages without any radio at all, but of course it requires the internet to be working.

## Finding a gateway

Winlink has a [map of RMS gateways with current status](https://winlink.org/RMSChannels). Green means the gateway has reported within two hours, yellow means more than two hours, and red more than four hours. A gateway marked **H** is part of Winlink's hybrid network and can forward messages over radio if there is no internet.

In the client program, open **Channel Selection** in the session window to see the list of gateways. For HF it is sorted by how likely you are to reach the gateway from your location. Download a fresh list over the internet in advance, because in an emergency you may not have a connection to download it with.

A couple of Swedish examples, according to the gateways' own pages:

- **SM6YEC-10** in Onsala: VHF packet on 144.925 MHz, FM simplex, 1200 baud. The gateway is in test operation ([SM6YEC](https://www.sm6yec.se/skicka-och-ta-emot-mejl-via-vhf/)).
- **SK5UM** at Öja, Flens Radioamatörer: VHF packet on 144.925 MHz and HF scanning on the centre frequencies 3594, 7056 and 14 109 kHz ([SK5UM](https://sk5um.com/winlink/)).

Gateways and frequencies change, so always check the current list in the program.

## When the internet is down

**Peer-to-peer (P2P).** Two Winlink stations can send messages directly to each other over radio, without a gateway, server or internet. Both must be on the air at the same time, use the same mode and have agreed on the frequency. Messages cannot be forwarded to ordinary email addresses this way.

**Radio-only.** Winlink's hybrid network can forward messages between gateways over radio if the internet is down. The recipient must have chosen one or more **Message Pickup Stations (MPS)** in advance, that is, gateways where the messages are stored for pickup. In Winlink Express you choose a session ending in *Radio-only* and send the message as a *Radio-only message*. The recipient picks it up from one of their MPS. So if you want to be able to receive such messages, you need to have set up your MPS in advance.

## Your first message

1. Install Winlink Express or Pat and enter your callsign, password and grid locator.
2. Connect the computer to the radio and modem. For Telnet no radio is needed.
3. It is a good idea to start with a **Telnet** session over the internet to get to know the program.
4. Write a new message: choose **Message → New Message**, enter the recipient, subject and text, and choose **Post to Outbox**.
5. Choose a session type, for example *Telnet Winlink*, *Packet Winlink* or *Vara HF Winlink*, and open the session.
6. If it is a radio session: open **Channel Selection**, update the list and choose a gateway. Check that the radio is on the right frequency and in the right mode.
7. Click **Start**. The program sends what is in the outbox and downloads incoming messages.
8. Read the received messages in the inbox.

Keep messages short. Radio transfer is slow, especially on HF and packet radio, and large attachments take a long time.

## Rules to know

According to [Winlink's terms and conditions](https://winlink.org/terms_conditions):

- **No business content.** Messages related to business or personal financial gain are not allowed.
- **No encryption.** Messages must be in plain language and in a publicly documented format. Encrypted messages, for example with PGP, are not accepted.
- **Nothing is private.** Anyone with the right equipment can read what is transmitted over radio. Gateway operators and system administrators review messages to check that they comply with the rules, and messages may be available for inspection.

## Practise

Winlink works best when you have used it before. **Winlink Wednesday** is a weekly exercise where you check in by sending a Winlink message over radio. Check-ins are accepted from Tuesday 12:00 UTC to Thursday 12:00 UTC, and the message must go over radio, not via Telnet. Dates are in the [calendar](/en/calendar/), and information and the check-in format are on [winlinkwednesday.net](https://winlinkwednesday.net/).

More practical instructions are under [Quick guides](/en/preparedness/emcomm/quick-guides/), including [Winlink on FlexRadio](/en/preparedness/emcomm/quick-guides/winlink-flexradio/) and [Winlink with TX-500MP and LiNK500MP](/en/preparedness/emcomm/quick-guides/winlink-tx500mp/).

## Sources

- [Winlink](https://winlink.org/)
- [Winlink FAQ (PDF)](https://winlink.org/sites/default/files/download/wl2k_faq_20230311.pdf)
- [Winlink terms and conditions](https://winlink.org/terms_conditions)
- [Winlink gateway map](https://winlink.org/RMSChannels)
- [Pat](https://getpat.io/)
- [VARA](https://rosmodem.wordpress.com/)
