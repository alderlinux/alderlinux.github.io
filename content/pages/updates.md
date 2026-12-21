---
title: Updates
summary: One signed system image, and a way back.
---

Alder is not a pile of packages that drift apart. The whole system is one image. Updating downloads the next image, checks its signature and switches to it when you restart. The one you were using stays on disk.

```sh
sudo bootc upgrade     # fetch the next version, then restart
sudo bootc rollback    # go back to the previous one, then restart
```

You can also pick the previous version from the boot menu.

- **Signed.** Your computer only accepts an Alder image signed with Alder’s release key.
- **Your files stay put.** An update or a rollback changes the system, not your home folder.
- **Manual for now.** Automatic updates in the background are planned but not built yet.
- **Apps update separately.** Flatpak apps come from Flathub on their own schedule.

During pre-alpha, installed systems follow the `testing` channel.
