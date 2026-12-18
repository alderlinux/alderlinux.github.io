# alderlinux.dev

The website of [Alder Linux](https://github.com/alderlinux/alder), published by GitHub Pages.

- **Live:** <https://alderlinux.dev> (GitHub Pages, custom domain, HTTPS enforced).
- **Issues:** tracked in [`alderlinux/alder`](https://github.com/alderlinux/alder/issues) under the milestone `Website: alderlinux.dev`, so there is one backlog.

## Layout

| Path | Contents |
| --- | --- |
| [`content/`](content) | What the pages say. `home.html` is the homepage, `docs/*.md` one docs page each (Markdown with a `title` and `summary` front matter), `nav.json` the docs sidebar (groups, with a page's subsections as its `children`), `shots.json` the mockups with their captions and alt text. |
| [`site/`](site) | The site as it is served. The pages, `sitemap.xml`, `robots.txt` and `assets/search.json` are generated from `content/` by `tools/build.py` and committed; the CSS and scripts are written by hand. |
| [`site/assets/`](site/assets) | `tokens.css`, the mark, wallpapers and fonts are copied from `alderlinux/alder`'s `design/` folder and must not be edited here; `shots/` holds the optimised mockups. `DESIGN_COMMIT` records the commit they came from. |
| [`tools/build.py`](tools/build.py) | Content to pages. Standard library only. `--check` reports stale output. |
| [`tools/check.py`](tools/check.py) | Links, anchors, ids, images, off-origin requests and budgets. Run by CI on every pull request and before every deploy. |
| [`tools/sync-design.py`](tools/sync-design.py) | Refreshes `site/assets/` from a checkout of `alderlinux/alder`, then runs [`make-images.py`](tools/make-images.py) (AVIF and WebP at up to four widths; run it by hand with `--groves-native=` (GTK), `--evidence=`, `--shell=` or `--apps=` folders to add screenshots) and [`make-fonts.py`](tools/make-fonts.py) (WOFF2). These two need `pip install Pillow fonttools brotli`. |
| [`.github/workflows/`](.github/workflows) | `pages.yml` publishes `site/` on every push to `main`; `check.yml` runs the checks on pull requests. |

## Working on it

```sh
python3 tools/make-images.py ../alder/design/mockups --apps=../alder/docs/evidence/apps  # new app shots
python3 tools/make-images.py ../alder/design/mockups --shell=../alder/docs/evidence/shell  # launcher shots
python3 tools/build.py                           # after editing content/
python3 tools/check.py                           # what CI runs
python3 -m http.server --directory site 8000     # then open http://localhost:8000
python3 tools/sync-design.py ../alder            # after the design changes (needs Pillow, fonttools, brotli)
python3 tools/sync-config.py ../alder                # after `cargo xtask config-docs` changes the reference
```

For app screenshots, use the Alder revision recorded in `content/shots.json`. The `file` stem is relative to `docs/evidence/apps/`. Give new captures new IDs so the incremental image build does not reuse old files. Link each app page to its capture notes and distinguish sample data from live integration.

### High-density app originals

The lightbox and Full size links can use a separate, lossless 3× rendering. `content/native.json` groups captures by Alder commit, mapping site IDs to PNG stems (both without the scheme suffix). The normal `srcset` and app notes still refer to the original 1× evidence. Don't upscale those images. Run each recipe in its own pinned Alder checkout, in the Fedora dev environment with `--shm-size=512m` and `CARGO_BUILD_JOBS=2`.

**Files, Editor preview, Rust and Find, and Terminal** (`f002a617098fe99bd7f8ea2149ed30a1851c1606`):

```bash
export XDG_DATA_DIRS="$PWD/image/rootfs/usr/share:/usr/local/share:/usr/share"
cargo build --locked -p alder-files -p alder-editor -p alder-terminal --features fixture
mkdir -p target/native
for pair in files:home files:project files:grove-rust editor:lisbon editor:rust-code editor:find-open terminal:search-open terminal:three-tabs; do
  app=${pair%:*}; scene=${pair#*:}; size=1300x828; args=()
  case $app in
    files) args=(--bus) ;;
    editor) args=(--with 'wtype -s 60000') ;;
    terminal) size=1300x852 ;;
  esac
  if [[ $scene == grove-rust ]]; then
    args+=(--then 'wtype -k Shift_L -s 100 -k Left -s 110 -k Right -s 120 -k Menu' --type '')
  fi
  for theme in light dark; do
    cargo xtask shot --out "target/native/$scene-$theme.png" --size "$size" --scale 3 --timeout 50 "${args[@]}" -- "target/debug/alder-$app" --fixture "$scene" --scheme "$theme"
  done
done
```

**Editor focus mode** (`5a8410f02e3fcbfee7a48af894d11778a507836b`):

```bash
export XDG_DATA_DIRS="$PWD/image/rootfs/usr/share:/usr/local/share:/usr/share"
cargo build --locked -p alder-editor --features fixture
mkdir -p target/native
for theme in light dark; do
  cargo xtask shot --out "target/native/lisbon-focus-$theme.png" --size 1300x828 --scale 3 --timeout 50 \
    --with 'wtype -s 60000' --then 'wtype -k F11' -- target/debug/alder-editor --fixture lisbon --scheme "$theme"
done
```

**Groves** (use the revision for each view in [native.json](content/native.json): `groves-inside` for the detail pair, `groves-overview` for the other three pairs): build `cargo build --locked -p groves` from `/src` in the Fedora environment. Use the [New grove capture setup](https://github.com/alderlinux/alder/tree/cd14b988d4c1d044bf6547db94f4518ae1e35f61/docs/evidence/groves/1001) with fresh offline sessions, `/src/apps/groves` and `/src/crates/alder-ui/icons` available for icon lookup, Cairo and no blur. Tile one window with `default_border none` in headless Sway. Run separately at `1440x840 scale 1` and `4320x2520 scale 3`, using `grim` to save the full output to `target/normal` and `target/native` respectively. Use `GROVES_DARK=1` for dark only. Save each as `<stem>-<light|dark>.png`:

- For the current set keep `wtype -s 60000` running from before launch. `cards`: `GROVES_FIXTURE=1`; after startup press Tab four times, then Down to focus `rust-dev`. For the earlier set omit these keys and connect the keyboard only for `new`.
- `detail`: `GROVES_FIXTURE=1 GROVES_SHOW=rust-dev`, no keys.
- `empty`: `GROVES_FIXTURE=empty`; `new`: same, then `wtype -M ctrl -k n -m ctrl`. Do not submit.

Generate the 1× variants from this website checkout with `python3 tools/make-images.py ../alder/design/mockups --groves-native=../alder/target/normal --shell=../alder/docs/evidence/shell`. Use `--revision` to pin the 3× originals to the same build. The 08j–08m **designs** come from [the approved reference set](https://github.com/alderlinux/alder/tree/26c17709e6ede737806ecbfa74fdef717953127a/design/mockups), not the capture directories. The Launcher search pair is from [these committed crops](https://github.com/alderlinux/alder/blob/ffad277b2049b33d2218c55c8e72617a00ed1588/docs/evidence/shell/2026-12-14-985-context.md), not a new 3× rendering.

From this website checkout, run the following for each set, pointing `alder` to its checkout:

```bash
alder=../alder
python3 tools/make-images.py --native="$alder/target/native" --revision="$(git -C "$alder" rev-parse HEAD)"
```

Omit `--revision` only if the folder contains all sets from their respective builds. Rebuild and check the site. Compare the visible state with the original evidence; glyphs, caret and wrapping can vary at another scale. This is headless Sway, not a VM or hardware test.

### Adding pages

A new docs page is a new `content/docs/<slug>.md` and a line in `content/nav.json`. In Markdown, `{{shot 08j-groves-overview}}` places a mockup from `shots.json`, `{{gallery id id ...}}` places several in a scrollable strip with a local full-size viewer, previous/next buttons, a title picker, arrow keys and Home/End (a mockup is labelled a design, a `"kind": "screenshot"` or `"vm"` entry a screenshot), and `{{repo}}`, `{{rfcs}}`, `{{docsrc}}`, `{{designsrc}}` and `{{issues}}` name places in `alderlinux/alder`. Link to the RFCs and issues there rather than copying them: the docs pages summarise and point.

Rules:

- Colours, radii and type come from `site/assets/tokens.css`. `site.css` names no colour of its own.
- The homepage stays short: the pitch, the slider, a few reasons and links. Everything else is a docs page.
- The site says only what is true today. Mockups are labelled as mockups, in the caption and in the alternative text; nothing is called available before it is. A picture of the desktop is a mockup until a screenshot of the real thing replaces it.
- No trackers, no third-party requests. The site works without JavaScript; the scripts (`site.js`, `slider.js`, `gallery.js`, `search.js`) only add the colour-scheme switch, the slider controls, the picture viewer and search. Slides never advance on their own. `fen-retreat.webp` and `fen-retreat-small.webp` are original illustrations for the homepage (CC BY-SA 4.0), not desktop screenshots or part of the design sync. Keep both sizes in sync. The tour uses each slide’s short `tab` label on wide screens and its full title in the narrow picker.
- The custom domain, `alderlinux.dev`, is configured in the repository's Pages settings (it is deployed from Actions, so a `CNAME` file would be ignored, and `check.py` refuses one).
- Pages deploys only from `main`, so a pull request has no live preview; use the local server above.

## Licences

The site's text and Alder's artwork are [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt). The site's HTML, CSS and scripts, and the design tokens, are [MIT](LICENSE-MIT.txt). Inter and Fraunces are under the SIL Open Font License 1.1; the texts are in [`site/assets/fonts/`](site/assets/fonts).
