---
title: Alder Linux documentation
nav: Overview
summary: What Alder is, how it is built, where the project stands and how to take part. The long reading lives in the repository; these pages are the map.
---

Alder is a desktop operating system for people who build things. One signed image updates in the background and rolls back with one click. The shell, the motion and the look from power button to desktop are Alder's own, finished on named hardware. It is built on Fedora bootc, KWin and GTK 4, and it works out of the box: one image, with NVIDIA and Wi-Fi drivers included and nothing to install. Apps are Flatpaks, and development happens in Groves, which is built in.

> **Pre-alpha. There is nothing to install yet.** The pictures of the desktop on this site are design mockups, not screenshots: the desktop they show has not been built. [What is real today](/docs/status/) is listed on its own page.

## Where to start

| If you want to | Read |
| --- | --- |
| Know what is and is not built | [Status](/docs/status/) |
| Get a quick answer | [FAQ](/docs/faq/) |
| See the stack | [Architecture](/docs/architecture/) |
| Understand updates and rollback | [Updates and rollback](/docs/updates/) |
| See the apps | [App suite](/docs/apps/), [Groves](/docs/groves/) |
| See the desktop | [Desktop](/docs/desktop/) |
| Look at the design, picture by picture | [Design language](/docs/design/) |
| See what comes when | [Roadmap](/docs/roadmap/) |
| Help | [Contributing](/docs/contributing/) |

## Where the detail lives

These pages summarise and link; they do not copy. The sources of truth are in the repository, so they cannot drift from the code.

- **Specs:** the [RFCs]({{rfcs}}/README.md), one per design.
- **Plan:** [architecture]({{docsrc}}/architecture.md), [roadmap]({{docsrc}}/roadmap.md), [engineering]({{docsrc}}/engineering.md) and [verification]({{docsrc}}/verification.md).
- **Design:** [the language]({{designsrc}}/v3.md), [the milestones in pictures]({{designsrc}}/milestones.md) and [all 38 mockups]({{repo}}/tree/main/design/mockups).
- **Work:** the [open issues]({{issues}}) and the [milestones]({{repo}}/milestones). One backlog, in one place.
