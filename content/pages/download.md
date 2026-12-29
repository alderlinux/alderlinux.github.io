---
title: Download
summary: The pre-alpha installer, for 64-bit x86 computers with UEFI.
---

## Get the ISO

The second pre-alpha build, for 64-bit x86 computers with UEFI (4.6 GB):

- [alder-testing-0ffdf5a601c6-x86_64.iso](https://download.alderlinux.dev/iso/testing-0ffdf5a601c6/alder-testing-0ffdf5a601c6-x86_64.iso)
- [SHA256SUMS](https://download.alderlinux.dev/iso/testing-0ffdf5a601c6/SHA256SUMS) and its [signature](https://download.alderlinux.dev/iso/testing-0ffdf5a601c6/SHA256SUMS.sigstore.json)

SHA-256: `a3a8d234bdb1326dc89198424817ed2e8768811a6be0f4b00a5b17946cede86c`

## Before you install

> **The installer erases the disk you pick.** Back up or unplug anything you cannot lose.

- Reinstalling over Alder keeps home only if you choose **Mount point assignment** and leave **Reformat** off for `/home`; **Use entire disk** erases it. Back up first, and follow [the steps]({{repo}}/blob/main/image/README.md#reinstalling).
- This is pre-alpha, made for its maintainer’s own computer. It may not work on yours, and there is no support.
- It installs without a network. Disk encryption is not ticked by default, so tick it if you want it.
- Unplug any drive labelled `OEMDRV`: the installer follows instructions found on it.
- Turn Secure Boot off if your machine needs the NVIDIA or Broadcom `wl` drivers.
- Disk compression is not active yet, and one startup service (`systemd-remount-fs`) reports a failure.
- On a very slow disk, the first start can freeze with “Failed to start up manager”. We are working on it.
- On a keyboard layout with dead keys, accents come out as plain letters. [There is a workaround]({{issues}}/1472).
- Updates come from a testing channel ([how updates work](/updates/)). The first one may be large. If you installed from the first pre-alpha ISO, run `sudo bootc upgrade` and restart once to bring in the firewall and automatic background updates.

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
