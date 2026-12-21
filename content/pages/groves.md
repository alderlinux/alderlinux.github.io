---
title: Groves
summary: A separate Linux for each project, without touching your system.
slider: groves
---

Alder’s system is read-only: you do not install compilers or libraries on it. You make a **grove** instead. It is its own Linux (Ubuntu, Fedora, Arch, Debian or any image) in a rootless Podman container, with its own packages.

- **Own home, shared projects.** Each grove keeps its settings in `~/Groves/<name>`. Your `~/Projects` folder is the same in all of them.
- **One click in.** Open a terminal or VS Code in a grove from its card. Terminal can also open a tab in any grove.
- **Easy to look after.** See whether it is running and what it uses, update it, or delete it. Deleting a grove leaves Projects alone.
- **Your old boxes.** Existing Distrobox containers show up too.

A grove is a convenient development environment, not a security sandbox. Creating one needs a network connection. Groves is young, and runs on other Linux distributions with Podman if you [build it from source]({{repo}}/tree/main/apps/groves#readme).
