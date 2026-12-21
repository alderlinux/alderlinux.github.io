---
title: Download Alder Linux
nav: ISO download status
summary: There’s no public ISO yet. This page says what the first pre-alpha download will be, what is known to be wrong and how to verify it. A virtual machine test installed Alder offline on 6 GiB.
---

Alder is **pre-alpha**. The first ISO will be built for its maintainer’s own hardware and use. Anyone is welcome to try it, help themselves and [report issues]({{issues}}), but nothing is promised: no supported hardware list, no support and no release date.

## The download

| | |
| --- | --- |
| Status | **Coming soon. Not published.** No ISO exists at a public address yet. |
| Download | Not available. The link will appear here only after the file has been downloaded and checked from outside the project. It will be served from `download.alderlinux.dev`. |
| Version, architecture, size | To be announced with the ISO. |
| SHA-256 | To be announced with the ISO. |

Nothing on this page is a live download, and any file offered elsewhere under Alder’s name is not from this project.

> **The installer erases the disk you choose at the review step.** Detach or back up anything you can’t lose. A second disk attached during the install is left alone in our tests, but don’t rely on that with data you can’t replace.

## Known issues

- **Plasma is preselected the first time you sign in** ([#1111]({{issues}}/1111)). Open the session menu on the login screen and choose Alder. The choice is remembered.
- **NVIDIA and Broadcom `wl` drivers need Secure Boot turned off** ([#1147]({{issues}}/1147), deferred). Secure Boot isn’t qualified for this ISO.
- **Disk compression isn’t active, and one startup service fails** ([#1110]({{issues}}/1110)). The installed system works, but it doesn’t use the compression we asked for.
- **Updates follow a testing channel.** The installed system updates from `ghcr.io/alderlinux/alder:testing`. It accepts an image from that registry only if it is signed with Alder’s release key, so an unsigned one is refused before anything is downloaded. That policy is checked in CI, but a signed update on a system installed from the ISO is still to be tried, and so is a rollback (`bootc rollback`, or the boot menu). We haven’t measured how large the first update is.
- **No remote access, and no firewall.** The image doesn’t run sshd, the root account is locked and there is no autologin. There is no firewall yet ([#1257]({{issues}}/1257)), so a folder you share is reachable on every network you join.
- **Hardware.** Only the maintainer’s machine is a target. We haven’t tested this installer on a physical computer yet.

## Installing

- **It installs offline and encrypts the disk.** The ISO carries the whole system, so you don’t need a network during installation. You create a local account and a disk passphrase at install time.
- **Memory.** In our test, 6 GiB of memory worked in a virtual machine, and that’s the smallest we measured. It’s a test result, not a promise for other hardware.
- **Firmware.** Our tests used plain UEFI with Secure Boot off.

## Verifying the download

Do both checks. The checksum shows your copy matches ours. The signature shows who built what is inside it.

**1. SHA-256.** The page will show the checksum beside the download link. Compare it with your copy:

```sh
sha256sum alder-<version>-<architecture>.iso
```

**2. The signed image.** Alder’s images are signed with cosign twice: with a release key, which is what an installed machine checks, and in keyless mode, which is for people. The certificate belongs to the publish workflow’s GitHub identity and is recorded in the public Rekor log. There is no key to fetch. Pin both values exactly:

| | |
| --- | --- |
| Certificate identity | `https://github.com/alderlinux/alder/.github/workflows/publish.yml@refs/heads/main` |
| OIDC issuer | `https://token.actions.githubusercontent.com` |

```sh
cosign verify \
  --certificate-identity https://github.com/alderlinux/alder/.github/workflows/publish.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  ghcr.io/alderlinux/alder@sha256:<digest>
```

Verify the digest, not a tag. The release notes will give the digest of the image inside the ISO. The build provenance is checked the same way:

```sh
gh attestation verify oci://ghcr.io/alderlinux/alder@sha256:<digest> --repo alderlinux/alder \
  --signer-workflow alderlinux/alder/.github/workflows/publish.yml \
  --predicate-type https://slsa.dev/provenance/v1
```

The image’s SBOM (an SPDX list of its packages) is checked the same way, with the predicate type `https://spdx.dev/Document/v2.3`.

**3. The ISO.** CI builds the installer ISO from a signed image digest. It signs the ISO’s checksum file and attests an SBOM of the installer’s runtime, which is a different list from the image’s. A downloaded ISO is checked against GitHub’s attestation store:

```sh
gh attestation verify alder-<build>-<architecture>.iso --repo alderlinux/alder \
  --signer-workflow alderlinux/alder/.github/workflows/iso.yml \
  --predicate-type https://spdx.dev/Document/v2.3
```

No ISO has been published, so there is nothing to run this on yet. The signed checksum file for the ISO will be listed here with the download. The placeholders `<version>`, `<build>`, `<architecture>` and `<digest>` are filled in only when a release exists.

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

In the earlier 32 GiB test, a file in the home folder survived a restart. We opened Calculator from the launcher, used Quick Settings to reach the Bluetooth page and [decoded nine video and audio formats](/docs/out-of-the-box/#video-and-audio) without a network connection. That image didn’t include Alder Terminal, Files or Editor.

A later private build did. In a second virtual machine, the taskbar was pinned to Files, Terminal, Editor and Settings. Files copied, renamed and trashed files and showed the Trash. Editor opened a file from Files and saved it. Terminal drew colours, CJK text and emoji, and asked before closing a tab that was still running. Lock, unlock and logout worked, and the home folder survived a reboot. The login screen now shows Alder’s wallpaper, and the installer and boot say Alder Linux. See the [screenshots](/docs/status/#in-the-image) and the [gate notes]({{docsrc}}/evidence/first-boot/iso2-gate.md). Copy and paste in Terminal and F12 have been fixed since that walk and are not re-tested in an installed VM.

## What we’ll test next

- **[Fix the first login]({{issues}}/1111).** The login screen offered Plasma first. You had to choose Alder yourself.
- **[Remember your choice]({{issues}}/1143).** We turned off “Show Welcome when I sign in”. It turned itself back on at the next login.
- **[Check storage]({{issues}}/1110).** In the earlier test, a service failed at startup and the installed filesystem didn’t use the requested compression. Repeat the [full installation test]({{issues}}/1104) on fresh disks after each fix.
- **[Use the desktop]({{issues}}/1105).** Open apps, edit a file, run a command, lock the screen and reboot. For each bug, repeat the failing steps on a fresh installation of the fix.
- **[Update and roll back](/docs/updates/#what-has-been-tried).** On the installed system, verify a signed update, reject an untrusted one and roll back without losing the file. The earlier development test is separate.
- **[Qualify the release]({{issues}}/158).** Choose the candidate, check Secure Boot, test the exact candidate on reference hardware and verify its checksum and signature before publication.

## When the download appears

The download row above becomes a link with its size and checksum. Before that, we’ll [test that download]({{issues}}/1120) without a project account, using the same instructions you’ll see here.

Follow [First Boot]({{issues}}/998) or see [what runs today](/docs/status/).
