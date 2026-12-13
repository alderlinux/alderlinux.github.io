---
title: Groves
summary: Alder’s Linux app for creating and managing development environments with rootless Podman.
---

Keep a Fedora toolchain for one project and an Ubuntu toolchain for another. Each **grove** is a container with its own packages and, by default, a separate home under `~/Groves/`. The containers share the host’s Linux kernel.

Groves is part of the Alder project. In the app, each environment has a card showing its state. Open a terminal, check for updates or stop a grove you’re not using.

## Try the development build

Groves has run in an [Alder development image]({{docsrc}}/evidence/m2/README.md). There’s no public Alder image or Flathub release to install yet.

On another Linux desktop you can build from the [Alder repository]({{repo}}). You’ll need a Rust toolchain, the GTK 4 and libadwaita development files, and rootless Podman with its user socket available. See the [build instructions]({{repo}}/tree/main/apps/groves#readme) for the prerequisites. From the repository root, run `cargo run --locked -p groves` to build and start the app.

## Screenshots

These are windows from the running 0.1 development build. The [capture notes]({{repo}}/blob/main/apps/groves/docs/parity.md) explain the differences from the designs. The sample groves used Alpine Linux, even where their names suggest another distribution.

{{gallery groves-all groves-creating groves-terminal groves-detail groves-new groves-update groves-exported-apps groves-error groves-first-run}}

## What’s been tested

The team created, started, updated and removed groves using rootless Podman 5.7. They also installed a compiler inside a grove and checked that a running grove was still there after reopening the app. See the [test record]({{repo}}/blob/main/apps/groves/docs/status.md) for the hosts and limitations. A button in a screenshot doesn’t establish that the integration works on every desktop.

## The designs

These mockups show the intended card layout, the different states of a grove and how Groves fits into the Alder desktop.

{{gallery 08-groves 08b-grove-detail 08c-grove-create 08g-groves-first-run 08h-groves-states 08i-groves-in-the-shell}}

## Read more

- [Roadmap](/docs/roadmap/#groves)
- [Groves RFC]({{rfcs}}/2026-12-10-groves.md) and [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md)
- [The design specification]({{designsrc}}/groves.md)
- [Groves source]({{repo}}/tree/main/apps/groves)
