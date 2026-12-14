<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# AGENTS.md: jspassgen.com

This repository is the source of <https://jspassgen.com>, the website for
[jspassgen](https://github.com/sebastienrousseau/jspassgen), built with
Static Site Generator (ssg) and the Prism theme. Its value is accuracy:
every statement about jspassgen must come from the jspassgen repository or
the npm registry.

## Rules

- Content lives in `_posts/`, layouts in `_layouts/`. `public/` is build
  output: never edit or commit it. `docs/` holds the website runbook
  (`docs/WEBSITE-RUNBOOK.md`, from `~/Code/WEBSITE-STANDARD.md`).
- The site is served by Cloudflare Workers static assets
  (`wrangler.jsonc`, `.github/workflows/deploy-cloudflare.yml`), not
  GitHub Pages. Every image (logo, favicon, Open Graph cards) comes from
  cloudcdn.pro; the build publishes none.
- `_layouts/` is a copy of `themes/keystone` in
  [ssg-themes.github.io](https://github.com/sebastienrousseau/ssg-themes.github.io).
  Change a layout there first, then run `make theme-sync
  THEME_DIR=<checkout>/themes/keystone` here and bump `THEME_SHA`
  in `.github/workflows/quality-gate.yml` in the same pull request; CI
  fails when the two differ.
- Facts about jspassgen come from its source, README, CHANGELOG and
  SECURITY.md (default branch `main`), or from the npm registry. Leave
  out anything you cannot check.
- Colours are tokens in `_layouts/styles.css`; `scripts/contrast.py`
  holds text to 7:1 and UI to 3:1 in light and dark mode.
- No em dashes. Copyright lines naming Sebastien Rousseau link the name
  to <https://sebastienrousseau.com/>.
- Every file carries copyright and licence information: an SPDX header,
  or an entry in `REUSE.toml` for a file that must stay as it is
  (layouts, pages, static files, data). `make reuse` checks it, and the
  quality gate runs the same lint before the build.

## The one command

```bash
make build
```

It runs the contrast check, `ssg build`, heading anchors, post-build checks
(canonical URLs, sitemap, fragments, SRI, ssg's quality gate at 10/10),
the social image links, the output pruning, `ssg audit` and the SEO URL
checks. CI runs the same target.

## Leave alone

`LICENSE-*`, `LICENSES/` (SPDX licence texts only, added with
`reuse download`), the Prism notice in `THIRD-PARTY.md` and the theme
files it lists as Prism's.
