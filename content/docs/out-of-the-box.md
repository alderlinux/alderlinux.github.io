---
title: Out-of-the-box support plan
summary: What Alder aims to support on first boot, from graphics and wireless to printing and fonts.
---

> **These are goals, not verified hardware support.** The [image recipe]({{repo}}/blob/main/image/Containerfile) includes packages for many of these tasks. A package check does not establish that a device works on an installed desktop. See [status](/docs/status/) for results.

## Video and audio

**Tested offline.** In the [private installation]({{repo}}/blob/ad793fe5243eec4f7ed1520ab3743684c057abe9/docs/evidence/first-boot/deployment.md#offline-spot-checks-not-a-desktop-pass), we used FFmpeg to make and decode short samples of H.264, H.265, AV1, VP9, AAC, FLAC, MP3, Opus and AC-3. All nine worked in software. We didn’t play them in a graphical app, and the extra Flatpak codecs hadn’t been downloaded.

**Still to test:**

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
