---
title: Status
summary: What exists today, what is only a plan, and where each piece is tracked. Alder is pre-alpha and in Phase 0, with no public ISO yet.
---

Alder is **pre-alpha**, in **Phase 0**. There is no public image or ISO to install yet; the candidate ([#158]({{issues}}/158)) and the public release ([#1120]({{issues}}/1120)) are still pending. Alder is built for its maintainer’s own hardware and use. You are welcome to try it and [report issues]({{issues}}), but it has no hardware support list.

On 20 December, a private ISO build installed offline in a virtual machine and reached the Alder desktop, with [Files, Terminal and Editor pinned to the taskbar](#in-the-image). The [installer test](/download/) and the walk through that desktop ([ISO 2 gate]({{docsrc}}/evidence/first-boot/iso2-gate.md)) found problems, which are listed on the download page. Nothing has run on real hardware.

{{gallery iso2-desktop iso2-files-trash iso2-editor-files}}

## In the image

These are in the image that the private ISO installs. They have been merged and tested in virtual machines and in CI, not on a laptop.

| Piece | State |
| --- | --- |
| [Files](/docs/files/) | The image’s file manager, and the default for folders. Copy, move, rename and Trash run as jobs that you can undo, with a Trash page, bookmarks in the sidebar and a Groves section. |
| [Terminal](/docs/terminal/) | The desk’s terminal. **F12** opens a quick terminal, and Ctrl+Shift+C and Ctrl+Shift+V copy and paste. |
| [Editor](/docs/editor/) | The default for text files. It opens and saves real files and never saves over a file that changed on disk. |
| [Groves](/docs/groves/) | Preinstalled. In the installed VM it launches; creating a grove needs a network, which that test did not have, so a grove was never created there. |
| Taskbar | Its default pins are Files, Terminal, Editor and Settings. Settings still opens KDE’s System Settings; Alder’s own Settings is [designs only](/docs/settings/). |
| Branding | The installer, the boot entry and `os-release` say Alder Linux, and no Fedora logo appeared from power-on to the desktop. The installer’s success screen now links to Alder’s issue tracker. There is no boot splash yet. |
| Signed images | CI pushes the image to `ghcr.io/alderlinux/alder:testing`, signed with cosign twice (a release key, and keyless) with an SBOM and build provenance attached. [How to verify it](/download/#verifying-the-download). |
| Signature policy | An installed machine accepts an image from that registry only with a signature from the release key. An unsigned image, or one signed by another key, is refused before any layer is fetched. This is checked in CI. It is not yet checked on a machine installed from the ISO. |
| Installer ISO | CI builds it from a signed image digest, signs its checksum and attaches an SBOM of the installer’s runtime. Nothing is published. |
| Access defaults | The release image has no development account or key and no autologin, and root is locked. sshd is off, and a check keeps it off. There is no firewall yet ([#1257]({{issues}}/1257)). |
| Licence | Alder’s code is [GPL-3.0-only](/docs/licences/). |

## Running apps

Earlier tests of the apps ran in a headless Wayland session with sample data. [Files](/docs/files/), [Editor](/docs/editor/) and [Terminal](/docs/terminal/) have since been installed in the image, and the [Phase 0 gate evidence]({{docsrc}}/evidence/first-boot/iso2-gate.md) records what was exercised there and what was not. [Monitor](/docs/monitor/) is not in the image yet; it reads processor, memory, network and storage figures on a development machine, and its groves are simulated.

The [app screenshots](/docs/apps/) of the headless builds do not show an installed desktop. The [capture notes]({{repo}}/tree/main/docs/evidence/apps) explain what was tested separately.

## What has run, in a virtual machine

These tests used QEMU/KVM with software rendering. They do not replace the checks on reference hardware.

| Piece | State |
| --- | --- |
| The image | A Fedora bootc 45 image was built, installed with `bootc install` and booted. |
| Update and rollback | The A to B to A drill passed: update to a second image, boot it, roll back to the first, and a file created along the way was intact. |
| A KWin session without Plasma's shell | KWin 6.8.4 ran a usable Wayland session with no `plasmashell` (gate 1 of 5, passed in the VM). |
| A taskbar on it | A GTK 4 taskbar in Rust, on layer-shell, grouped the real windows from KWin's window list. A click focuses or minimises, a closed window's icon goes, and a killed taskbar came back with the windows untouched (gate 2, passed in the VM). That first test used an unstyled bar. |
| Shell and apps | [Launcher and quick settings]({{docsrc}}/evidence/m1/README.md), then [notifications, previews, the lock screen and Groves]({{docsrc}}/evidence/m2/README.md) ran in development images. |

The gates and their evidence are tracked in the [gate issues]({{repo}}/issues?q=is%3Aissue+label%3Agate), starting with [gate 1]({{issues}}/79) and [gate 2]({{issues}}/80).

## What else exists

| Piece | State |
| --- | --- |
| [The plan]({{docsrc}}/README.md) | Architecture, roadmap, risks and RFCs. Each RFC records its status. |
| [Design]({{designsrc}}/README.md) | Design language v3 and its mockups, with the milestone images and their acceptance points. Pictures of a design, not of software. |
| [Shell model]({{repo}}/tree/main/crates) | The taskbar's state logic as a toolkit-free crate with tests, and the design tokens as typed values. Tested, not proved. |

## What has not been done

- **Reference hardware.** VM captures cannot establish text quality, motion, display scaling or sleep and wake behaviour on a laptop.
- **A public ISO.** The [release candidate]({{issues}}/158) is not chosen, and the [public download]({{issues}}/1120) has not been tested from outside the project. There are no download links or checksums yet.
- **An update on an installed machine.** Signing and the signature policy are checked in CI. A signed update, a refused unsigned one and a rollback on a system installed from the ISO are still to be tried.
- **Monitor and Settings in the image.** [Monitor]({{issues}}/360) and Alder’s own Settings are not installed yet.
- **Release.** The [Phase 0 gates]({{issues}}/16) still need evidence before Alder moves on.

## How to follow progress

- The [Phase 0 milestone]({{repo}}/milestone/1) lists the open work in pickup order.
- [Issues]({{issues}}) are the only intake channel and the only backlog.
- Decisions that are costly to reverse are written up as [RFCs]({{rfcs}}/README.md) first.
