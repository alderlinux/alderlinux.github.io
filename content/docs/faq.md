---
title: FAQ
summary: Short answers about what Alder is, what it is built from, and when you can use it.
---

## Can I install it?

Not yet. Alder is pre-alpha, in Phase 0. The first image will include [Groves](/docs/groves/). See [status](/docs/status/).

## Are the pictures screenshots?

Check the caption. **Design mockup** shows the intended design. **Screenshot** shows running software, including the [early app builds](/docs/apps/) with sample data. **Screenshot in a VM** shows software running in a virtual machine. None of these means an image is ready to install.

## Is Alder a new Linux distribution?

It is an image built on Fedora bootc, with its own desktop on top. Fedora carries the kernel, the security updates and the signed boot chain. See [architecture](/docs/architecture/).

## What is Alder built on?

Fedora bootc for the base, KWin as the compositor, and its own shell and apps in Rust on GTK 4 and libadwaita. See [architecture](/docs/architecture/).

## Do I need to install drivers?

No. The one image includes the NVIDIA driver and the proprietary Wi-Fi and Bluetooth drivers, so graphics and wireless work out of the box. So do video and audio codecs, printers, Bluetooth, file systems and fonts: see [what works out of the box](/docs/out-of-the-box/). Some of this is still being added to the image; see [status](/docs/status/).

## What if the plan does not work?

Phase 0 exists to find out. If a KWin session without Plasma's shell, or a GTK taskbar on it, does not work, the fallback is Plasma arranged as a taskbar in Alder's look. See the [gate review](/docs/roadmap/#the-five-gates).

## How do I install software?

Apps are Flatpaks from Flathub, and Bazaar is the store. The system is read-only and has no package manager. Compilers and command-line tools live in [groves](/docs/groves/).

## What is Groves?

The development-environment app, built into the Alder image. See [Groves](/docs/groves/).

## Will it work with my Distrobox boxes?

Groves shows existing Distrobox boxes as cards and opens, updates and deletes them without changing how they are set up.

## Which hardware will it support?

Alder is tuned and measured on two or three named reference machines. Other hardware runs what Fedora runs, with the included drivers.

## What are the licences?

Alder's code is GPL-3.0-only, design tokens are MIT and artwork is CC BY-SA 4.0. See [licences](/docs/licences/).

## Where do I ask something else?

Open an [issue]({{issues}}). Issues are the only intake channel.
