---
title: Design language
summary: Alder's design language v3, picture by picture. Quiet by default, light first, one taskbar, and mockups that are the contract for what ships.
---

Design language v3 was approved by the owner on 10 December 2026. It is written in [v3.md]({{designsrc}}/v3.md) and drawn in 38 mockups; the milestones are drawn again, image by image, in [milestones.md]({{designsrc}}/milestones.md). This page is the short tour.

> **Every picture here is a design mockup, not a screenshot.** Nothing in them runs yet. The browser and the editor in them are other projects' apps, drawn as stand-ins.

## The language in a paragraph

Quiet by default: nothing moves, badges or glows unless it carries information you asked for, and the accent means "you are here". One docked taskbar along the bottom edge, in the order people know: the launcher and the workspaces, then the apps, then status and the clock. A launcher in the middle of the screen. Quick settings above the status icons, and the notifications and calendar behind the clock. Set in Inter, light by default, with four dark palettes and seven accents to choose from.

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

{{shot 04-launcher}}

{{shot 04b-launcher-fullscreen}}

## Quick settings, notifications and the overview

{{shot 05-quick-settings}}

{{shot 06-notifications}}

{{shot 07-overview}}

## Light and dark

Light is the hero. Dark comes in four palettes, none of them green: warm charcoal (the default), graphite, blue-black and true dark.

{{shot 09-dark-options}}

{{shot 10-desk-dark}}

{{shot 10b-quick-settings-dark}}

{{shot 13-settings-appearance}}

## Type and colour

Inter for the interface, JetBrains Mono for code. The serif, Fraunces, is for the brand only: the lock-screen clock, first-run setup and Welcome. The palette is warm paper, a deep green brand colour and a single copper accent.

{{shot 01-design-language}}

## What is not drawn yet

The lock and login screens, the decorated frame of a KDE or X11 window, several monitors, and the empty, waiting and failed states of every surface but Groves are not drawn in v3 and so are not yet a contract. Each has an issue that draws it before it is built.

## Read more

- [The language, with what each element needs from KWin and GTK]({{designsrc}}/v3.md)
- [The milestones in pictures]({{designsrc}}/milestones.md)
- [All the mockups]({{repo}}/tree/main/design/mockups) and [their sources]({{repo}}/tree/main/design/mockups/src)
- [Design parity: how drift is caught]({{docsrc}}/design-parity.md)
