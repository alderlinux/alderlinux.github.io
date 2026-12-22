---
title: Download
summary: The first pre-alpha installer, for 64-bit x86 computers with UEFI.
---

## Get the ISO

The first pre-alpha build, for 64-bit x86 computers with UEFI (4.6 GB):

- [alder-testing-04ba7cc9f4b4-x86_64.iso](https://download.alderlinux.dev/iso/testing-04ba7cc9f4b4/alder-testing-04ba7cc9f4b4-x86_64.iso)
- [SHA256SUMS](https://download.alderlinux.dev/iso/testing-04ba7cc9f4b4/SHA256SUMS) and its [signature](https://download.alderlinux.dev/iso/testing-04ba7cc9f4b4/SHA256SUMS.sigstore.json)

SHA-256: `57040895958c51a2e6e466499d3be93fddfa1e789cf04e25f5619d188370688a`

## Before you install

> **The installer erases the disk you pick.** Back up or unplug anything you cannot lose.

- Reinstalling over Alder keeps home only if you choose **Mount point assignment** and leave **Reformat** off for `/home`; **Use entire disk** erases it. Back up first, and follow [the steps]({{repo}}/blob/main/image/README.md#reinstalling).
- This is pre-alpha, made for its maintainer’s own computer. It may not work on yours, and there is no support.
- It installs without a network and encrypts the disk.
- Unplug any drive labelled `OEMDRV`: the installer follows instructions found on it.
- Turn Secure Boot off if your machine needs the NVIDIA or Broadcom `wl` drivers.
- At the first sign-in, choose Alder in the session menu. Plasma is preselected once.
- Disk compression is not active yet, and one startup service (`systemd-remount-fs`) reports a failure.
- This installer has no firewall, so anything you share is visible on the networks you join. A firewall that treats new networks as untrusted is coming as an update.
- Updates come from a testing channel ([how updates work](/updates/)). The first one may be large.

Found a problem? [Open an issue]({{issues}}). For security problems, use the [private report form]({{repo}}/security/advisories/new).

## Verify your download

Put `SHA256SUMS` and `SHA256SUMS.sigstore.json` next to the ISO, then check who signed the checksum and that your file matches it. You need [cosign](https://docs.sigstore.dev/cosign/system_config/installation/).

```sh
cosign verify-blob SHA256SUMS --bundle SHA256SUMS.sigstore.json \
  --certificate-identity https://github.com/alderlinux/alder/.github/workflows/iso.yml@refs/heads/main \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
sha256sum -c SHA256SUMS
```

You should see `Verified OK` and then `OK`. If not, do not install it.
