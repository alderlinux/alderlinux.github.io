---
title: Download
summary: The first pre-alpha installer is on its way.
---

## Get the ISO

**Not up yet.** The first public ISO (64-bit x86, UEFI) is about to be published at `download.alderlinux.dev`. The link and its SHA-256 will appear here.

## Before you install

> **The installer erases the disk you pick.** Back up or unplug anything you cannot lose.

- This is **pre-alpha**, made for its maintainer’s own computer. It may not work on yours, and there is no support.
- It installs without a network and encrypts the disk.
- Unplug any drive labelled `OEMDRV`: the installer follows instructions found on it.
- Turn Secure Boot off if your machine needs the NVIDIA or Broadcom `wl` drivers.
- At the first sign-in, choose **Alder** in the session menu. Plasma is preselected once.
- Disk compression is not active yet, and one startup service (`systemd-remount-fs`) reports a failure.
- There is no firewall yet, so anything you share is visible on the networks you join.
- Updates come from a testing channel; see [updates and rollback](/updates/). The first one may be large.

Found a problem? [Open an issue]({{issues}}). For security problems, use the [private report form]({{repo}}/security/advisories/new).

## Verify your download

Fetch `SHA256SUMS` and `SHA256SUMS.sigstore.json` from the same place as the ISO, then check who signed the checksum and that your file matches it. You need [cosign](https://docs.sigstore.dev/cosign/system_config/installation/).

```sh
cosign verify-blob SHA256SUMS --bundle SHA256SUMS.sigstore.json \
  --certificate-identity https://github.com/alderlinux/alder/.github/workflows/iso.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
sha256sum -c SHA256SUMS
```

You should see `Verified OK` and then `OK`. If not, do not install it.
