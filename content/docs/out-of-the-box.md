---
title: What works out of the box
summary: What is already in the Alder image on the first boot: codecs, drivers, firmware, file systems, printing, Bluetooth, sharing and fonts.
---

Alder is one image, and the image has no package manager. Everything below is in it, and nothing needs installing or configuring on the first boot. The list is checked by the image's tests; what needs a real device (a printer, a phone, a graphics card) has not yet run on real machines, because nothing has. See [status](/docs/status/).

## Video and audio

- H.264, H.265, AV1, VP9, AAC, MP3, Opus, AC-3 and the other common formats play, in the apps that come with Alder and in Flatpak apps.
- Hardware video decoding and encoding for AMD, Intel and NVIDIA graphics.
- Bluetooth audio in SBC, AAC, aptX, LDAC and LC3, and headset calls.

## Pictures

- HEIC from an iPhone, AVIF, JPEG XL and WebP open, and show as thumbnails.

## Drives, archives and phones

- NTFS, exFAT, FAT, UDF and HFS+ drives mount, and so do SMB, NFS and SSH folders.
- 7z, RAR, zip, tar and the other common archives open.
- Android phones appear over MTP, iPhones over Apple's protocol, and cameras over PTP.

## Printers and scanners

- Network and USB printers that print without a driver are found and added by themselves.
- Drivers for the others: Gutenprint, HP and Foomatic.
- Network scanners are found without a driver.
- `.local` names resolve.

## Sharing

- A folder can be shared on the local network with Windows, macOS and Linux machines. Windows lists the computer under Network.
- Nothing listens until a folder is shared.

## Hardware

- NVIDIA and Broadcom Wi-Fi drivers, and firmware for Wi-Fi, Bluetooth, graphics and audio from Intel, AMD, Realtek, MediaTek, Qualcomm, Atheros and Broadcom.
- Firmware updates from the makers, through fwupd.
- Power profiles, thermal management and compressed memory swap.
- VPN (OpenVPN, WireGuard, OpenConnect, L2TP, PPTP) and mobile broadband.

## Fonts

- Noto, including Chinese, Japanese and Korean, and colour emoji.
- Documents set in Arial, Times New Roman, Courier New, Calibri and Cambria keep their layout, using metric-compatible fonts.

## Not yet

- Settings pages for Bluetooth (pairing, and sending and receiving files), sharing, printers and firmware. The services run; the pages are [planned]({{issues}}/585).
- Sharing from Files, which is [planned]({{issues}}/584).
- Typing Chinese, Japanese, Korean and Indic scripts.
