---
title: Files
summary: Alder’s file manager: browse folders, copy and trash with undo, and see which files have changed in a Git project.
---

Files is installed in the Alder image and is the default for folders. It opens your home folder as a grid. Switch to a list to sort by name, size or date without losing your selection. The folder updates when you add, rename or remove a file in another app.

{{gallery files-home-teal-light files-home-teal-dark}}

These [headless screenshots]({{repo}}/blob/f002a617098fe99bd7f8ea2149ed30a1851c1606/docs/evidence/apps/files/README.md) show the GTK app with sample folders, drives and [groves](/docs/groves/). Browsing and opening files have also been tested with real local folders. The Groves section stays hidden without a service; [connecting it to live groves]({{issues}}/440) is separate work.

## Copy, move and Trash

Copying, moving, renaming and sending to Trash run as jobs. A job shows its progress in a popover, asks about a name clash without stopping the rest, and can be undone with **Ctrl+Z**. **F2** renames and **Shift+Delete** deletes for good, after asking. The Trash page says where each item came from, restores it, and clears items after 30 days. The sidebar keeps bookmarks, shared with GTK’s own bookmarks file. New folder and New document are in the menu.

{{gallery iso2-files-trash}}

These are [recorded in a virtual machine]({{repo}}/blob/main/docs/evidence/first-boot/iso2-gate.md) on a private installed build. Files works with local folders there. The mockups below that show networks, phones and sharing are designs.

## Keep your place

Press **Ctrl+T** to open Home in a new tab. Go to Downloads, then use **Ctrl+PageUp** to return to the project. Your selection and scroll position are where you left them. Back and Forward follow the history of just the active tab.

{{gallery files-tabs-light files-tabs-dark}}

In the [tab test]({{repo}}/blob/784ced6ff1d901d03924437a8763c9ee505c5e93/docs/evidence/apps/files/README.md#independent-tabs-1025), the sample project stays in list view while the other tabs show Downloads and the rust grove.

## See what changed

Open the top folder of a Git checkout to see the branch. In the sample below, `M` marks the two modified files, `A` marks a new file added to the index, and a dot beside a folder means something changed inside. Files dims the `target` folder because Git ignores it.

{{gallery files-project-light files-project-dark}}

These screenshots use a sample project. The buttons don’t open other apps in this example. The [read-only status checks]({{repo}}/blob/974a15b6bfbb4b06ea1e0f40e219b4a66626c383/docs/evidence/apps/files/README.md) also used a temporary local checkout. Large projects may show just the branch instead of an incomplete count.

## Open a folder in its grove

The banner at the top of a grove’s home shows whether it’s running. Right-click a folder or press the Menu key to see where you can open it. Here the menu offers to open `scratch` in Terminal or VS Code inside the `rust` grove.

{{gallery files-grove-light files-grove-dark}}

This [running build]({{repo}}/blob/2856a7837f6c836568b863b4fa915bc1ec88016a/docs/evidence/apps/files/README.md) uses a simulated Groves service. The resource limits and storage figures are examples. Choosing an app records the request without launching it.

## The design

The mockups also show plans for recent files on Home, search inside files and a choice of what to keep when a copy meets another file with the same name.

{{gallery 15-files-home 15b-files-project-list 15c-files-grove-dark 15d-files-copy-conflict 15e-files-search 15f-files-palette-dark 15g-files-properties 15h-files-rename 15i-files-drag 15j-files-archive 15k-files-trash-dark 15l-files-recents 15m-files-starred-dark 15n-files-network 15o-files-network-failed-dark 15p-files-network-lost 15q-files-empty 15r-files-phone-locked 15s-files-phone-dark 15t-files-narrow 15u-files-open-with-dark 15v-files-share-menu 15w-files-share-sheet 15x-files-shared-dark 15y-files-shared-by-you 15z-files-share-problems 18-files-compress-menu 18b-files-compress-dialog 18c-files-compress-progress-dark 18d-files-extract-menu 18e-files-extract-progress 18f-files-extract-conflict-dark 18g-files-extract-password 18h-files-extract-damaged-dark 20-files-trust-new-host 20b-files-trust-key-changed 20c-files-trust-certificate 20d-files-trust-new-host-dark 20e-files-trust-key-changed-dark 20f-files-trust-certificate-dark}}
