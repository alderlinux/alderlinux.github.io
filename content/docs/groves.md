---
title: Groves
summary: Alder’s Linux app for creating and managing development environments with rootless Podman.
---

Keep a Fedora toolchain for one project and an Ubuntu toolchain for another. Each **grove** is a container with its own packages and, by default, a separate home under `~/Groves/`. The containers share the host’s Linux kernel.

## Screenshots

These are the current Groves windows in light and warm charcoal. The GTK app is running with **sample data**. The resource readings aren’t live measurements, and we opened the New grove dialog without creating a container.

{{gallery groves-overview-light groves-first-light groves-inside-light groves-sheet-light groves-overview-dark groves-first-dark groves-inside-dark groves-sheet-dark}}

The copper outline shows keyboard focus on `rust-dev`. It doesn’t change the default grove, `work`. A dash means a reading isn’t available. Open a card to see its image, home and shared folders. To start a new grove, choose one of six distributions or enter another image.

See the keyboard and narrow-window checks for [All groves and first run]({{repo}}/tree/a9af81234a17c97a50c0f971ebb81550d9f8dbee/docs/evidence/groves/1047), [grove details]({{repo}}/tree/a9af81234a17c97a50c0f971ebb81550d9f8dbee/docs/evidence/groves/1050) and [New grove]({{repo}}/tree/a9af81234a17c97a50c0f971ebb81550d9f8dbee/docs/evidence/groves/1051).

## Try the development build

Groves has run in an [Alder development image]({{docsrc}}/evidence/m2/README.md). There’s no public Alder image or Flathub release to install yet.

On another Linux desktop you can build from the [Alder repository]({{repo}}). You’ll need a Rust toolchain, the GTK 4 and libadwaita development files, and rootless Podman with its user socket available. See the [build instructions]({{repo}}/tree/main/apps/groves#readme) for the prerequisites. From the repository root, run `cargo run --locked -p groves` to build and start the app.

## What’s been tested

The team created, started, updated and removed groves using rootless Podman 5.7. They also installed a compiler inside a grove and checked that a running grove was still there after reopening the app. See the [test record]({{repo}}/blob/main/apps/groves/docs/status.md) for the hosts and limitations. A button in a screenshot doesn’t establish that the integration works on every desktop.

## The designs

Compare the [running windows](#screenshots) with these [approved designs]({{repo}}/blob/26c17709e6ede737806ecbfa74fdef717953127a/design/milestones.md#native-groves-windows) in the same order. The app uses a back button and the grove name where the detail design shows a longer path.

{{gallery 08j-groves-overview 08k-groves-first-run 08l-groves-detail 08m-groves-new 08j-groves-overview-dark 08k-groves-first-run-dark 08l-groves-detail-dark 08m-groves-new-dark}}

## Read more

- [Roadmap](/docs/roadmap/#groves)
- [Groves RFC]({{rfcs}}/2026-12-10-groves.md) and [engine RFC]({{rfcs}}/2026-12-10-groves-engine.md)
- [The design specification]({{designsrc}}/groves.md)
- [Groves source]({{repo}}/tree/main/apps/groves)
