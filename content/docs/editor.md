---
title: Editor
summary: Alder Editor, the default for text in the Alder image: focus mode, a live Markdown preview, find and replace, and a code outline.
---

Editor is installed in the Alder image and is the default for text files. Write Markdown in the middle and see the page take shape on the right. Click a heading in the outline to jump to it. As you move through the note, a copper line marks the current section in the preview.

{{gallery editor-preview-light editor-preview-dark}}

These [headless screenshots]({{repo}}/blob/f1af6307a4a6398253bb6f5969b0f11b9cef349f/docs/evidence/apps/editor/README.md) show a sample note open in the running GTK app. The preview updates as you type. You can hide it, switch tabs and undo edits in each tab separately. It opens and saves real files, and never saves over a file that has changed on disk.

## Quick open

Press **Ctrl+P** and type part of a file name. Start with `@` to find a heading or symbol in this tab, `:` to jump to a line, or `>` to look up a command.

{{gallery editor-quick-light editor-quick-dark}}

The [running build]({{repo}}/blob/784ced6ff1d901d03924437a8763c9ee505c5e93/docs/evidence/apps/editor/README.md#quick-open-391-partial) can switch to an open tab and jump within it. The files and groves shown here are examples. At that capture, quick open only searched the open tabs, and splitting the view to show a file beside the current tab isn’t available yet.

## Find a function

Click a name in the outline to jump to its definition. In this example the cursor is on line 27, inside `apply`. The outline highlights the function and shows where it starts, on line 15.

{{gallery editor-rust-light editor-rust-dark}}

The [running Editor]({{repo}}/blob/9e6693ceee5dd00597692ecb19d7aa29827a640f/docs/evidence/apps/editor/README.md) builds the outline from sample Rust code. It also recognises TOML tables. The `rust` grove is simulated. Choosing **Open folder in VS Code** in this example records the request without starting another app.

## Find and replace

Press **Ctrl+F** to find text in the current tab or **Ctrl+H** to replace it. You can match case, look for whole words or use a regular expression. Enter moves to the next match and Shift+Enter goes back.

{{gallery editor-find-light editor-find-dark}}

In this [sample file]({{repo}}/blob/62c9422e7c21fc837e076a960632e9ba75c593cf/docs/evidence/apps/editor/README.md), the outline around `focused` marks the third of four matches. **Replace** changes just that one. **All 4** changes all four, and one Undo reverses the batch.

## Focus mode

Press **F11** to hide the tabs, outline and preview. You’re still editing the Markdown source. The paragraph with the cursor stays at full contrast while the rest of the note fades. Press **Escape** or **F11** to return.

{{gallery editor-focus-light editor-focus-dark}}

In these [headless screenshots]({{repo}}/blob/5a8410f02e3fcbfee7a48af894d11778a507836b/docs/evidence/apps/editor/README.md#focus-mode-390), the cursor is on the Saturday trip to Sintra in **Lisbon in March**. “Saved” is the sample note’s initial status. This sample note is not a file on disk.

## The design

The mockups show focus mode with a different note, plus plans for comparing changes on disk and reviewing a system file before saving it.

{{gallery 17-editor 17b-editor-code-dark 17c-editor-palette 17d-editor-changed-on-disk 17e-editor-system-file-dark 17f-editor-find-dark 17g-editor-focus 17h-editor-folder 17i-editor-menu 17j-editor-preferences-dark 17k-editor-read-only 17l-editor-large-file 17m-editor-binary-dark 17n-editor-encoding 17o-editor-split-dark 17p-editor-save-failed}}
