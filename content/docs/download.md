---
title: Download Alder Linux
nav: ISO download status
summary: Alder is in pre-alpha. There’s no public ISO to download yet.
---

When a release is ready, this is where you’ll find the installer, its checksum and signature, and instructions for verifying them. There’s no release date yet.

## The first installer boot

On 15 December 2026, we booted a private Alder ISO in a virtual machine with no network adapter. Fedora’s Anaconda installer took us all the way to **Review and install**. It showed the disk we chose, an encryption plan and a local account.

We deliberately stopped there. We chose **Reboot** instead of erasing the disk. Both virtual disks were byte-for-byte unchanged afterwards. We discarded the test image. [Read the test notes]({{repo}}/blob/cd14b988d4c1d044bf6547db94f4518ae1e35f61/docs/evidence/first-boot/media.md).

## Before you can install it

- **Start from the installed disk.** Finish an offline installation, remove the ISO, unlock the disk and sign in to a working desktop. Check that a second disk can still boot on its own.
- **Update without reinstalling.** Test a signed update and roll back on the installed system, keeping personal files intact. The [earlier rollback test](/docs/updates/#what-has-been-tried) used a development image.
- **Test the release on hardware.** Check Secure Boot and the installer on a reference machine, then verify the checksum and signature of the exact image offered here.

Follow [First Boot]({{issues}}/998) for the installation tests and [release media]({{issues}}/158) for the public ISO. In the meantime, [see what runs today](/docs/status/).
