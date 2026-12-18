---
title: Updates and rollback
summary: How Alder plans to update in place, what rollback should preserve and what the virtual machine test showed.
---

On Alder the operating system is one image, not a pile of packages. Updating it replaces the whole image, and the old one stays.

## How an update works

This is the intended experience. A signed update on a system installed from the [Alder ISO](/download/) still needs testing.

1. **Fetch and stage.** `alder-update` asks bootc to download the new image from the registry and stage it in the background.
2. **Verify.** The image's signature is checked before it is staged, not after.
3. **Tell you once.** One notification says what happened, what will happen and how to undo it.
4. **Apply on restart.** You restart when you choose. The new image becomes the booted one.
5. **Keep the old one.** The previous deployment stays on disk. Settings offers it as one click.

Flatpak apps update separately, on their own schedule.

## Claims the update logic must satisfy

The update decisions are a small state machine with stated claims, so they can be checked rather than hoped for:

- an image is never staged before its signature is verified;
- the last deployment that booted is never removed;
- a rollback is not undone by re-offering the same image.

How each claim is proved, modelled or tested is in [verification]({{docsrc}}/verification.md).

## Releases

The proposed release process is to build a candidate, sign its digest, qualify that exact digest in a virtual machine, then promote the same digest to the stable tag. The proposal serialises promotions so a slower job cannot supersede a newer release. Details are in the draft [Releases and signing RFC]({{rfcs}}/2026-12-10-releases-and-signing.md).

## What has been tried

A development image on the same base (Fedora bootc 45) was installed with `bootc install`, booted under QEMU/KVM and passed an A to B to A drill: a file created under A was intact after updating to B and rolling back. The drill found, and the recipe now fixes, a way for a staged update to be lost silently. This was a virtual machine, not real hardware. The [image notes]({{repo}}/blob/main/image/README.md) say what was and was not run.

## Boot chain

The private installer booted with plain UEFI. That does not prove Secure Boot works with Alder’s kernel modules. The [offline installation](/download/) failed after encrypted storage setup. We still need to verify the installed disk layout, unlock it on a cold boot and check which image it will follow for updates.
