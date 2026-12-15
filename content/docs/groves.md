---
title: Groves
summary: Alder’s Linux app for creating and managing development environments with rootless Podman.
---

Keep a Fedora toolchain for one project and an Ubuntu toolchain for another. Each **grove** is a container with its own packages and, by default, a separate home under `~/Groves/`. The containers share the host’s Linux kernel.

## Screenshots

These are the current Groves windows in light and warm charcoal. The GTK app is running with **sample data**. The resource readings aren’t live measurements, and we opened the New grove dialog without creating a container.

{{gallery groves-cards-light groves-create-light groves-rust-light groves-start-light groves-cards-dark groves-create-dark groves-rust-dark groves-start-dark}}

In All groves, a dash means a reading isn’t available. Open a card to see its image, home and shared folders. To start a new grove, choose one of six distributions or enter another image.

See the [card comparison]({{repo}}/tree/cd14b988d4c1d044bf6547db94f4518ae1e35f61/docs/evidence/groves/991) and [New grove layout checks]({{repo}}/tree/cd14b988d4c1d044bf6547db94f4518ae1e35f61/docs/evidence/groves/1001) for details of the headless Wayland tests.

## Try the development build

Groves has run in an [Alder development image]({{docsrc}}/evidence/m2/README.md). There’s no public Alder image or Flathub release to install yet.

On another Linux desktop you can build from the [Alder repository]({{repo}}). You’ll need a Rust toolchain, the GTK 4 and libadwaita development files, and rootless Podman with its user socket available. See the [build instructions]({{repo}}/tree/main/apps/groves#readme) for the prerequisites. From the repository root, run `cargo run --locked -p groves` to build and start the app.

## What’s been tested

The team created, started, updated and removed groves using rootless Podman 5.7. They also installed a compiler inside a grove and checked that a running grove was still there after reopening the app. See the [test record]({{repo}}/blob/main/apps/groves/docs/status.md) for the hosts and limitations. A button in a screenshot doesn’t establish that the integration works on every desktop.

### Earlier build with live Podman containers

These [older screenshots]({{repo}}/blob/cd14b988d4c1d044bf6547db94f4518ae1e35f61/apps/groves/docs/parity.md) show the previous layout, including a built-in terminal that Groves no longer has. The containers ran Alpine Linux, regardless of their names. Today Groves asks a separate [Terminal](/docs/terminal/) to open a tab.

{{gallery groves-creating groves-update groves-exported-apps groves-error groves-all groves-detail groves-new groves-first-run groves-terminal}}

## The designs

These mockups show the intended card layout, the different states of a grove and how Groves fits into the Alder desktop. The distribution choices in the New grove design differ from those in the [running app](#screenshots).

{{gallery 08-groves 08b-grove-detail 08c-grove-create 08g-groves-first-run 08h-groves-states 08i-groves-in-the-shell}}

## Read more

- [Roadmap](/docs/roadmap/#groves)
- [Groves RFC]({{rfcs}}/2026-12-10-groves.md) and [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md)
- [The design specification]({{designsrc}}/groves.md)
- [Groves source]({{repo}}/tree/main/apps/groves)
