---
title: Updates
summary: How to update Alder and how to go back.
---

The whole Alder system is a single image. An update downloads the next image, checks that it is signed with Alder's release key and switches to it when you restart. The previous one stays on disk. Your home folder is not touched.

For now you start updates yourself. Automatic background updates are planned.

```sh
sudo bootc upgrade     # fetch the next version, then restart
sudo bootc rollback    # go back to the previous one, then restart
```

You can also pick the previous version from the boot menu.

Flatpak apps update separately, from Flathub. During pre-alpha, installed systems follow the `testing` channel.
