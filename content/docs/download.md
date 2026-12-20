---
title: Download Alder Linux
nav: ISO download status
summary: There’s no public ISO yet. In our latest test, we installed Alder offline on a 6 GiB virtual machine and signed in twice.
---

Alder is **pre-alpha**, with no release date yet. When a release is ready, this page will have the ISO, its checksum and signature, and instructions for verifying them.

## From a blank disk to the desktop

On 20 December 2026, we [tested a private ISO]({{repo}}/blob/cd3df2fab3fd342c8ada36c2072706eb69cadaa5/docs/evidence/first-boot/scratch.md) in a virtual machine with no network adapter. We gave it two disposable disks. One was blank. The other already had files and could boot on its own.

| Test | What happened |
| --- | --- |
| Cancel at review | We chose **Reboot** before committing. Both disks were unchanged. |
| Start over on fresh disks | We encrypted the target, created a local account and finished the installation offline. |
| Check the other disk | Every byte matched and it still booted on its own. |
| Remove the ISO and the other disk | We unlocked the target, chose Alder at login and reached the desktop. Lock, unlock and logout worked. |
| Shut down and start again | We unlocked the disk again. The login screen remembered Alder, and we reached the desktop a second time. |

## What changed in the installer

Our [earlier ISO]({{repo}}/blob/ad793fe5243eec4f7ed1520ab3743684c057abe9/docs/evidence/first-boot/deployment.md) worked with 32 GiB of memory but failed with 6 GiB. We [traced a failure]({{issues}}/1065) to temporary storage. The installer needed space to unpack the software, even though the destination disk had plenty of room.

We split the software into smaller pieces and gave the installer a separate place to unpack them. We kept the drivers, firmware and codecs. Installation then worked with 6 GiB in this virtual machine. **That’s a test result, not a minimum memory requirement.** We haven’t tested this installer on a physical computer.

## What worked after sign-in

In the earlier 32 GiB test, a file in the home folder survived a restart. We opened Calculator from the launcher, used Quick Settings to reach the Bluetooth page and [decoded nine video and audio formats](/docs/out-of-the-box/#video-and-audio) without a network connection. The [app screenshots](/docs/apps/) show separate development builds. This installation didn’t include Alder Terminal, Files or Editor yet.

## What we’ll test next

- **[Fix the first login]({{issues}}/1111).** The login screen offered Plasma first. You had to choose Alder yourself.
- **[Remember your choice]({{issues}}/1143).** We turned off “Show Welcome when I sign in”. It turned itself back on at the next login.
- **[Check storage]({{issues}}/1110).** In the earlier test, a service failed at startup and the installed filesystem didn’t use the requested compression. Repeat the [full installation test]({{issues}}/1104) on fresh disks after each fix.
- **[Use the desktop]({{issues}}/1105).** Open apps, edit a file, run a command, lock the screen and reboot. For each bug, repeat the failing steps on a fresh installation of the fix.
- **[Update and roll back](/docs/updates/#what-has-been-tried).** On the installed system, verify a signed update, reject an untrusted one and roll back without losing the file. The earlier development test is separate.
- **[Qualify the release]({{issues}}/158).** Check Secure Boot, test the exact candidate on reference hardware and verify its checksum and signature before publication.

## When a download appears here

We’ll link to the full installer, its checksum, its signature and the steps for checking both. The checksum tells you whether your copy matches. The signature lets you check who signed it. We’ll [test that download]({{issues}}/1120) without a project account, using the same instructions you’ll see here.

Follow [First Boot]({{issues}}/998) or see [what runs today](/docs/status/).
