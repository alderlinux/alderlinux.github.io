---
title: Design language
summary: Alder's design language v3, picture by picture. Quiet by default, light first, one taskbar, and mockups that are the contract for what ships.
---

[Design language v3]({{designsrc}}/v3.md) sets the direction for the desktop. The [milestone guide]({{designsrc}}/milestones.md) describes each screen and what to check in a running build.

> **Every picture here is a design mockup.** For screenshots of running software, see the [app tour](/docs/apps/) and [development status](/docs/status/).

## The language in a paragraph

Quiet by default: nothing moves, badges or glows unless it carries information you asked for, and the accent means "you are here". One docked taskbar along the bottom edge, in the order people know: the launcher and the workspaces, then the apps, then status and the clock. A launcher in the middle of the screen. Quick settings above the status icons, and the notifications and calendar behind the clock. Set in Inter, light by default, with one dark theme and seven accents to choose from.

{{shot 02-desk}}

## The rules that do not change

1. **One source.** Every colour, radius, size and duration comes from one file, [`tokens.json`]({{designsrc}}/tokens.json). This website is built from the same tokens.
2. **The mockups are the contract.** What a milestone builds is compared with them point by point before the milestone closes ([design parity]({{docsrc}}/design-parity.md)).
3. **Accent means "you are here".** It marks focus, selection and the primary action. It is never decoration.
4. **Quiet by default.**
5. **Motion is specified, not improvised.** Curves and durations are tokens, shared by the shell and the compositor's effects.
6. **Every state is drawn**: empty, loading, failed and offline, not only the full one.

## The taskbar

52 px high, full width and docked, so the edge is the target, a maximised window meets a straight edge and there is one rectangle of blur. Panels float above it.

{{shot 03-taskbar}}

## The launcher

Opened by the Alder mark or by `Super`. A full-screen grid of the same apps is one button away.

{{gallery 04-launcher 04b-launcher-fullscreen}}

## Quick settings, notifications and the overview

{{gallery 05-quick-settings 06-notifications 07-overview}}

## Light and dark

Light is the hero. Dark is one theme, warm charcoal, and none of it is green.


{{gallery 10-desk-dark 10b-quick-settings-dark 13-settings-appearance}}

## Type and colour

Inter for the interface, JetBrains Mono for code. The serif, Fraunces, is for the brand only: the lock-screen clock, first-run setup and Welcome. The palette is warm paper, a deep green brand colour and a single copper accent.

{{shot 01-design-language}}

## Reading the small details

In [Groves](/docs/groves/) and [Monitor](/docs/monitor/), a limit or a timestamp can matter as much as the number above it. They use a stronger text colour. In [Files](/docs/files/), shorter action labels keep the project controls in view beside a preview. On the [lock screen](/docs/lock-and-login/), the clock changes colour with the sky.

{{gallery 08j-groves-overview 08e-groves-launcher 14b-monitor-overview-dark 15b-files-project-list 19-lock-screen}}

## Read more

- [The language, with what each element needs from KWin and GTK]({{designsrc}}/v3.md)
- [The milestones in pictures]({{designsrc}}/milestones.md)
- [All the mockups]({{repo}}/tree/main/design/mockups) and [their sources]({{repo}}/tree/main/design/mockups/src)
- [Design parity: how drift is caught]({{docsrc}}/design-parity.md)
