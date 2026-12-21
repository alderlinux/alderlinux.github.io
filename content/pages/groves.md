---
title: Groves
summary: A separate Linux for each project.
slider: groves
---

You do not install compilers or libraries on Alder itself, because the system is read-only. You create a grove for them. A grove is a Linux of its own (Ubuntu, Fedora, Arch, Debian or another image) running in a rootless Podman container. If a project needs an old version of Node, it gets a grove with that version and nothing else on your computer changes.

Each grove keeps its settings in `~/Groves/<name>`, and all of them see the same `~/Projects` folder. From a grove's card you can open a terminal or VS Code inside it, update it or delete it. Deleting a grove leaves your projects alone. Containers you already made with Distrobox show up too.

A grove is there for convenience and does not protect you from the software inside it. Creating one needs a network connection.

Groves also runs on other Linux distributions with Podman if you [build it from source]({{repo}}/tree/main/apps/groves#readme).
