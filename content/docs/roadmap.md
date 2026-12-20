---
title: Roadmap
summary: Four phases, each ending with a test, not a date.
---

Each phase ends in something a person can use, and each has an exit test: an action, and what must be observed. Every phase is a [GitHub milestone]({{repo}}/milestones) whose description holds the pickup order. Durations in the plan are estimates for the team sizes in [scope and risks]({{docsrc}}/scope-and-risks.md), with no measurement behind them. This page is the summary; [roadmap.md]({{docsrc}}/roadmap.md) is the source.

| Milestone | Ends when |
| --- | --- |
| [Groves 0.1](#groves) | Groves works in the Alder release image and passes separate tests on five Linux hosts. |
| [Phase 0: prove it](#phase-0-prove-it) | The five gates are answered, and the update drill passes. |
| [M1: alpha](#m1-alpha) | The author uses Alder as their only desktop for two weeks, on the first reference laptop. |
| [M2: public beta](#m2-public-beta) | A stranger installs it on a reference machine and is still using it a week later; every budget is met on two machines. |
| [1.0: polish](#10-polish) | No known data-loss or lock-out bug; two Fedora rebases shipped on time. |

Effort is about 2 person-years to the public beta and 6 to 9 to 1.0. Groves 0.1 is about 0.3 person-years, in parallel.

Every milestone carries mockups of what it builds, and a milestone cannot close until its design parity review is done. See [the milestones in pictures]({{designsrc}}/milestones.md).

## Groves

Groves, the app for development environments, is built into the image and is developed in parallel with Phase 0. See [Groves](/docs/groves/).

**Two tests.** In a release build of Alder, create an Ubuntu grove, open it in Alder Terminal and run a compiler. Reopen Groves, check that it follows changes made outside the app, adopt an existing Distrobox box without changing it and verify what happens to files when a grove is deleted. Separately, test creation, entry, updates and deletion on Fedora Workstation, Fedora Silverblue, Ubuntu, Arch and Debian. These are five hosts, not five containers. See the [working test plan]({{docsrc}}/roadmap.md#groves-01-working-test-plan).

## Phase 0: prove it

Answer, as cheaply as possible, the questions that could invalidate the plan. Nothing built here needs to be finished; it needs to be real, on a reference laptop and not in a nested window. This is where the project is now: gates 1 and 2 have passed in a virtual machine, and none has been tried on real hardware.

### The five gates

| Gate | Question | Passes when |
| --- | --- | --- |
| 1. The session | Does a KWin session run without Plasma's shell? | On one reference laptop: sign in with KWin, PowerDevil, KScreen, the portals and the authentication agent, and no `plasmashell`. Lid, sleep, brightness keys, a second monitor, a screen share and an authentication prompt all work. |
| 2. The taskbar | Can a GTK surface be the taskbar on KWin? | A layer-shell surface lists KWin's real windows, shows the focused one, activates on click and reserves its edge. Kill it: windows stay, audio plays, it is back within two seconds. |
| 3. Lock and login | Can the lock and login screens be Alder's? | Both are themed from the tokens, at the same scale and with the same type, with no flash of another look between firmware logo and desktop. |
| 4. An effect | Can Alder own window motion? | One KWin effect written by Alder runs with the motion tokens' curve and duration and misses no frame. |
| 5. Text | Is text as good as the best platform's on this panel? | The text lab exists; photographs of GTK, Chromium and Qt text sit beside the same text on the reference platform, with the differences listed. |

In the virtual machine, gate 1 passed with KWin 6.8.4 and no `plasmashell`, and gate 2 passed with an unstyled GTK 4 taskbar listing KWin's real windows. Both still have to be repeated on a reference laptop. If either fails there, the fallback is ordinary Plasma in Alder's look (its panel arranged as a taskbar, Alder's theme, effects and apps). That is a real product.

### And the image

A development image passed an [update and rollback drill](/docs/updates/#what-has-been-tried) in a virtual machine. The release test still needs a signed image, verification in CI and a rollback on a system installed from the ISO. After we changed how the installer uses temporary space, a [private offline installation](/download/) on a 6 GiB virtual machine booted twice without the installer. Next we need to fix the storage and login problems and repeat the desktop checks on fresh disks.

## M1: alpha

The author lives in it. The v3 taskbar and three of the surfaces that open from it, each in a first, smaller form, in the light style: the taskbar, the launcher, toasts and quick settings, window motion, the lock and login screens, Groves in the image, NVIDIA and Wi-Fi drivers included, signed images and an installer. Not yet, by design: live previews, the notification centre and calendar, Alder's overview, the full-screen grid, Alder's own Settings, dark.

## M2: public beta

A stranger installs it and is still using it a week later: the whole design shown on the [design page](/docs/design/), dark included, Alder's own Settings with updates and rollback, Welcome, and every budget met on two reference machines.

## 1.0: polish

Every gesture and motion, accessibility, input methods, translations and a third machine.

## Follow the work

- [Milestones]({{repo}}/milestones) and [open issues]({{issues}})
- [Scope and risks]({{docsrc}}/scope-and-risks.md)
- [Polish programme RFC]({{rfcs}}/2026-12-10-polish-programme.md): reference hardware and budgets
