---
title: Download Alder Linux
nav: ISO download status
summary: There’s no public ISO yet. Our latest offline installation failed after the installer set up encrypted storage.
---

Alder is **pre-alpha**, with no release date yet. When a release is ready, this page will have the ISO, its checksum and signature, and instructions for verifying them.

## Where the installation stopped

On 15 December 2026, we started a private ISO in a virtual machine with no network adapter. We gave it two disposable disks so we could check what happened to the one we didn’t choose.

| Test | What happened |
| --- | --- |
| Cancel at review | We chose **Reboot** before committing. Both disks were unchanged. |
| Install on a fresh disk | The installer set up encrypted storage, then reported a critical error while installing the system. |
| Check the other disk | Its contents were unchanged and it still booted on its own. |
| Remove the ISO and the other disk | With fresh firmware settings, the computer found nothing to boot on the target disk. We never reached sign-in. |

The installer said it couldn’t **report** the error without a network connection. That doesn’t tell us why installation failed. See the [test record]({{repo}}/blob/6b590d415ace0220722aee0eb16d1d20955f9fd2/docs/evidence/first-boot/rehearsal.md) and the [investigation]({{issues}}/1065).

## What we’ll test next

- **[Install from scratch]({{issues}}/1104).** Check the new image and repeat the cancellation test. Install offline on a blank disk, remove the installer, unlock the disk and sign in twice across a restart. Check the other disk independently each time.
- **[Use the desktop]({{issues}}/1105).** Open apps, edit a file, run a command, lock the screen and reboot. For each bug, repeat the failing steps on a fresh installation of the fix.
- **[Update and roll back](/docs/updates/#what-has-been-tried).** On the installed system, verify a signed update, reject an untrusted one and roll back without losing the file. The earlier development test is separate.
- **[Qualify the release]({{issues}}/158).** Check Secure Boot, test the exact candidate on reference hardware and verify its checksum and signature before publication.

Follow [First Boot]({{issues}}/998) or see [what runs today](/docs/status/).
