---
title: Updates
summary: How Alder updates itself and how to go back.
---

The whole Alder system is a single image. Updates download in the background, are checked against Alder's release key, and apply at your next restart. Alder never restarts your computer for you. The previous version stays on disk, and your home folder is not touched.

Alder looks for an update shortly after you start your computer and every few hours after that. It waits if the connection is metered or the battery is low, and notifies you when a verified image is staged — click the notice to review release notes, deployment versions, or roll back in **Settings → System Updates**.

To go back to the previous version, pick **Roll back…** in Settings, or restart, press the down arrow as soon as the boot menu appears and pick the second line. That lasts for one start; to stay on it until a newer one arrives, run:

```sh
sudo bootc rollback    # then restart
```

A few other commands, if you want them:

```sh
sudo bootc upgrade     # get the next version now
sudo systemctl disable --now alder-update.timer    # turn automatic updates off
```

If you installed from the first pre-alpha ISO, run `sudo bootc upgrade` and restart once. Updates are automatic from then on.

Flatpak apps update separately, from Flathub. During pre-alpha, installed systems follow the `testing` channel.
