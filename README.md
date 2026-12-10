# alderlinux.dev

The website of [Alder Linux](https://github.com/alderlinux/alder), published by GitHub Pages.

- **Live:** <https://alderlinux.github.io> until the `alderlinux.dev` domain is pointed at GitHub Pages; the DNS records and the steps are in the [website milestone](https://github.com/alderlinux/alder/milestones).
- **Issues:** tracked in [`alderlinux/alder`](https://github.com/alderlinux/alder/issues) under the milestone `Website: alderlinux.dev`, so there is one backlog.

## Layout

| Path | Contents |
| --- | --- |
| [`site/`](site) | The site as it is served. Static HTML and CSS, no JavaScript, no build step. |
| [`site/assets/`](site/assets) | Files copied from `alderlinux/alder`'s `design/` folder: the tokens as CSS, the mark, wallpapers and fonts, and in `mockups/` the design v3 pictures the site shows. `DESIGN_COMMIT` records the commit they came from. Do not edit them here. |
| [`tools/sync-design.py`](tools/sync-design.py) | Refreshes `site/assets/` from a checkout of `alderlinux/alder`. |
| [`.github/workflows/pages.yml`](.github/workflows/pages.yml) | Publishes `site/` on every push to `main`. |

## Working on it

```sh
python3 -m http.server --directory site 8000     # then open http://localhost:8000
python3 tools/sync-design.py ../alder            # after the design changes
```

Rules:

- Colours, radii and type come from `site/assets/tokens.css`. `site.css` names no colour of its own.
- The site says only what is true today. Mockups are labelled as mockups, in the caption and in the alternative text; nothing is called available before it is. A picture of the desktop is a mockup until a screenshot of the real thing replaces it.
- No trackers, no third-party requests, no JavaScript unless an issue says why.
- The custom domain is configured in the repository's Pages settings once DNS points here. Do not add a `CNAME` file before that.
- Flathub verifies Groves' app ID, `dev.alderlinux.Groves`, by fetching `/.well-known/org.flathub.VerifiedApps.txt` from `alderlinux.dev`. The file is added under `site/.well-known/` when Flathub issues the token, and it needs the custom domain to be live.

## Licences

The site's text and Alder's artwork are [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt). The site's HTML, CSS and scripts, and the design tokens, are [MIT](LICENSE-MIT.txt). Inter and Fraunces are under the SIL Open Font License 1.1; the texts are in [`site/assets/fonts/`](site/assets/fonts).
