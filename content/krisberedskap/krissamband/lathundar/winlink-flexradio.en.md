+++
summary = "A quick guide to connecting Winlink Express and VARA HF to a FlexRadio FLEX-8400 with SmartSDR, DAX and CAT. **Read more →**"
title = "Winlink on FlexRadio"
url = "/en/preparedness/emcomm/quick-guides/winlink-flexradio/"
aliases = ["/emcomm/quick-guides/winlink-flexradio/", "/preparedness/quick-guides/winlink-flexradio/"]
description = "A quick guide to connecting Winlink Express and VARA HF to a FlexRadio FLEX-8400 with SmartSDR, DAX and CAT."
weight = 10
showDate = false
showAuthor = false
showReadingTime = false
showPagination = false
showDateUpdated = false
showHero = false
showTableOfContents = true
+++

This is how I run Winlink from home in Borlänge, with a FlexRadio FLEX-8400 and the callsign SM4T. The same setup works for VarAC. No extra hardware is needed – neither a sound card nor a CAT cable. Everything goes over the network.

## What you need

On the same Windows PC, connected to the same network as the radio:

- [SmartSDR for Windows](https://www.flexradio.com/software/) – the installer also includes DAX (audio) and SmartSDR CAT (radio control)
- [Winlink Express](https://winlink.org/WinlinkExpress)
- [VARA HF](https://rosmodem.wordpress.com/)

The radio and the computer only need to be on the same network. I use a FLEX-8400, but the steps are the same on other FLEX-6000 and FLEX-8000 models.

A good first step: send a first message over the internet (a Telnet session) in Winlink Express so your account is in place. Then you know the password and account work before you start troubleshooting the radio side.

## 1. Slice, mode and filter in SmartSDR

Create a slice for Winlink and set the mode to **DIGU**, not ordinary USB. In DIGU, the processor and equalizer are kept out of the way; otherwise they can distort the digital signal.

VARA HF uses 2.3 kHz or 500 Hz, so the slice filter needs to be wide enough. FlexRadio recommends about 3.5 kHz for Winlink and VARA; I set it to roughly 3–3.5 kHz. The filter width is adjusted on the Radio Control panel. Under Settings → Radio Setup → Filters you can also adapt the digital filters.

On the P/CW tab under Radio Controls, **DAX** needs to be enabled so that transmit audio comes from DAX and not from the microphone.

Tip: create a separate mic profile for digital modes (Profiles → Create Mic Profile), with DAX enabled and the transmit filter wide enough, for example 50–3100 Hz. The radio then remembers the settings every time you switch to DIGU.

## 2. DAX

Open the DAX panel and make sure it is associated with the same station (Station) that is controlling the radio. That is the computer where you run SmartSDR. If several clients are connected, for example a Maestro, it is easy to end up on the wrong one.

- In the slice, under the DAX menu, choose channel 1 (or another free channel – then use the same number everywhere).
- In the DAX panel, the RX stream for that channel should be active. In SmartSDR from v4.2.18 onwards (DAXv2), the indicator turns blue when the channel is assigned to the slice, and green when a program is actually reading the audio.
- Transmit audio goes through the shared **DAX TX** stream. It turns blue when the DAX button on the P/CW tab is on, and green when the program is transmitting.

In VARA HF, under Settings → SoundCard, select:

- **Input:** `DAX RX 1` (in older SmartSDR it is called `DAX Audio RX 1`; in DAXv2 it says `DAX RX 1 (FlexRadio DAX)`)
- **Output:** `DAX TX` (older name: `DAX Audio TX`; in DAXv2 `DAX TX (FlexRadio DAX)`)

The devices do not appear in the list until the DAX program is running, so start SmartSDR and DAX first and then open VARA. They are not always listed in numerical order, so it is easy to pick the wrong channel. After upgrading SmartSDR to DAXv2 the devices have new names, so you need to select them again in VARA.

Also make sure Windows allows microphone access, otherwise DAX cannot transmit: Settings → Privacy → Microphone, turn on both "Allow apps to access your microphone" and "Allow desktop apps to access your microphone". Windows can switch this off after an update.

## 3. Levels

FlexRadio has no traditional ALC meter. Set the level as follows:

- In the DAX panel I set the TX slider around the middle, at about 45–50.
- In VARA the drive level can start around −6 dB, but it is the DAX slider and the meter in SmartSDR that count.
- Press **Tune** in VARA (at low power) and adjust the DAX slider so that **LEVEL** in SmartSDR peaks just below 0 dB, around −5 dB, and does not go into the red.

Set the power with the RF Power slider in SmartSDR, not with the audio level. VARA transmits continuously for long stretches, so start with moderate power and increase slowly once everything looks good.

In Windows it is also worth checking that the volume of the DAX devices is at 100 % and that the sample rate is 48 kHz.

## 4. SmartSDR CAT

SmartSDR CAT needs to be running (it normally starts with SmartSDR). Check that the right station is selected here too, just like in the DAX panel.

In SmartSDR CAT I create two virtual COM ports, both tied to the same slice (for example A):

- A **CAT port** for frequency and control.
- A separate **PTT port**. FlexRadio recommends a dedicated PTT port so that keying is fast enough for VARA.

When creating the port: choose protocol CAT or PTT respectively, type Serial and FlexVSP, and the slice you will use for Winlink. On the PTT port you can tick RTS and DTR, and I tick both to be on the safe side. It is a good idea to enable automatic switching of the TX slice (Auto Switch TX Slice), so the correct slice becomes the transmit slice when the program goes to transmit.

The COM number shown in SmartSDR CAT is the one to use in Winlink. It is the client side of the virtual port pair.

Do not add the TCP ports that Winlink and VARA use between themselves (8300 and 8301) in SmartSDR CAT. Those belong to communication between the programs, not to the radio. If you already have TCP ports in SmartSDR CAT and Winlink hangs, you can try removing them.

## 5. Winlink Express

The first time: open Settings → Winlink Express Setup and enter your callsign, six-character grid locator and a password recovery email address. The account is created when you send or connect for the first time.

Write a short test message (Message → New Message) and put it in the outbox with Post to Outbox. Then choose the **VaraHF Winlink** session and open it. Winlink starts VARA for you.

If Winlink cannot find VARA: in the session window, under Settings → VARA TNC Setup, the host should be 127.0.0.1, the command port 8300 (and the data port 8301), and the path to VARA is usually C:\VARA\VARA.exe. The same ports should be set in VARA under Settings → VARA Setup. Allow VARA in the Windows firewall if Windows asks.

Under Settings → SoundCard in the VARA window, the sound devices should be the same as above. Under Setup → Radio Setup:

- **Radio model:** Flex radios
- **Mode:** USB Digital
- **Radio Control Port:** the virtual CAT port you created
- **PTT Port:** the virtual PTT port you created. FlexRadio's own guide also uses the **Flex** option in the list, so if the radio is not keyed with the COM port you can try that.

Leave the other lines as they are and click Update; the modem then restarts. Winlink can then set the frequency for you. On the radio, the slice should remain in DIGU.

Test PTT and levels with the Tune button in VARA before you try to connect.

## 6. Test against an RMS gateway

In the session window, open Channel Selection and update the table via the internet. Sort by Path Reliability if you like, and pick a suitable gateway, for example a Nordic one on 40 or 80 m.

Check that the antenna is tuned, that the slice is in DIGU, and that the power is moderate. Then click Start. Winlink will show whether the channel is clear and then handle the connection.

Without a VARA registration key it runs more slowly, but it works for testing.

## The same setup for VarAC

Audio, DAX and ports are the same in VarAC. Point VARA HF at the same DAX devices. Set up the radio and PTT in VarAC's own settings (the Rig tab), and use the same CAT and PTT ports there as above. Keep the slice in DIGU.

## Common pitfalls

- The wrong DAX channel in VARA, or no DAX channel selected on the slice
- The DAX button on the P/CW tab is off, so no transmit audio goes out
- Windows blocks microphone access (Privacy → Microphone), so DAX TX does not get out
- DAX or CAT is associated with the wrong station in SmartSDR
- Too much drive, so that LEVEL goes into the red
- The slice is in ordinary USB instead of DIGU, so the processor or EQ affects the signal
- VARA's TCP ports added in SmartSDR CAT. The Winlink session can then close and reopen over and over
- The radio is not keyed: check that the PTT port in SmartSDR CAT has RTS and DTR ticked and that the same COM port is set as PTT Port in Winlink
- The DAX devices got new names after upgrading to SmartSDR v4.2.18 or later and need to be selected again in VARA

FlexRadio's own guide for Winlink and VarAC is in their [help centre](https://helpdesk.flexradio.com/hc/en-us/articles/201056839-Configuring-WinLink-Express-and-VaraAC-with-the-FLEX-6000-8000-and-SmartSDR).
