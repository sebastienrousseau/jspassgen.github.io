<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to jspassgen.com are documented here.

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `jspassgen` is now `jspassgen-site` and
  `jspassgen-preview` is now `jspassgen-site-preview`. The route and the site are
  unchanged.

## [0.0.26] - 2026-12-10

### Changed

- Dependabot waits 7 days after a release before it proposes an update
  (`cooldown` `default-days: 7` on every ecosystem in
  `.github/dependabot.yml`), the minimum release age applied to every
  dependency. Security updates are not delayed.
- `VERSION` reads 0.0.26.
- Facts moved to jspassgen 0.0.26, released 10 December 2026: every
  page's `app_version` (and so `softwareVersion` in the structured
  data), the latest release on the about page, the home page's npm
  line, the documentation lead, and a changelog page entry for 0.0.26
  with the page's description and keywords. The documentation page
  holds for 0.0.26 because the package's exports and command-line
  options are unchanged since 0.0.25.
- The home page's package figures are recounted from the jspassgen
  repository at 0.0.26: 8 password types, 6 presets and 4 output
  formats in `src/config.js`, and Node.js 22 from the `engines` field.
  The figures are unchanged.
- The README names 0.0.26 as the suite's fifth lockstep release.
- The README's logo and home page screenshot load from cloudcdn.pro
  instead of raw.githubusercontent.com, as every image on the site
  does; the screenshot is published under a versioned name
  (`site-screenshot-0.0.26.png`), since cloudcdn.pro caches its files
  as immutable.
- The third-party licence notes move from `LICENSES/README.md` to
  `THIRD-PARTY.md`, which also keeps the Prism theme's MIT notice word
  for word (formerly `LICENSES/PRISM-THEME-MIT.txt`): REUSE reads every
  file in `LICENSES/` as a licence text named by its SPDX identifier,
  and rejected both.

### Added

- The README's Security section links the project's [OpenSSF Best
  Practices entry](https://www.bestpractices.dev/projects/17858), which
  reached the passing level on 2026-12-09.
- `CONTRIBUTING.md`: the pull request flow (the `feat/v<next>` release
  branch, Conventional Commits, signed and signed-off commits, a
  CHANGELOG line), the `make build` gate and what the `main` ruleset
  requires, and the rule that a new page, layout feature or build script
  lands with the check that covers it. The README's Development section
  links it.
- REUSE compliance (REUSE Specification 3.3, reuse 6.3.0): every file
  carries copyright and licence information. Scripts, workflows and
  documents carry an SPDX header (the script, workflow and README that
  lacked one gain it). `REUSE.toml` adds Sebastien Rousseau's copyright
  to every file and the licence of the files that must stay as they
  are: Apache-2.0 OR MIT for the layouts, pages, static, data and
  configuration files, MIT for the files `THIRD-PARTY.md` lists as the
  Prism theme's. It sets no catch-all licence, so a new file without a
  header or an entry fails the lint. `LICENSES/` holds
  `Apache-2.0.txt` and `MIT.txt`, from `reuse download`. No layout,
  page or static file changes, so the built site is the same.
- The quality gate's "Build and audit the site" job runs REUSE lint
  (fsfe/reuse-action v6.0.0) before the build, so a file without
  copyright or licence information fails the pull request. `make reuse`
  runs the same lint locally, with reuse 6.3.0 from `mise.toml`.

### Security

- The quality gate's first checkout no longer leaves the job's token in
  `.git/config` (`persist-credentials: false`, as every other checkout
  here already does); zizmor 1.33.1 reports no findings.

### Removed

- The GitHub Pages site, kept as a fallback until the first release on
  Cloudflare Workers, is deleted; jspassgen.com is served only by the
  `jspassgen` Worker.

## [0.0.25] - 2026-12-08

### Changed

- The layouts come from the renamed, brand-free `keystone` theme
  (formerly `jspassgen-site`) in ssg-themes.github.io. The product
  copy the old layouts printed now lives in each page's front matter,
  so the pages render as before.
- GitHub Pages no longer deploys: `pages.yml` is removed and `main`
  deploys only the `jspassgen` Worker. The last Pages deployment stays
  as the fallback until jspassgen.com is verified on the Worker; the
  Pages site is then deleted.
- jspassgen.com is served from Cloudflare Workers static assets
  (WEBSITE-STANDARD section 1): `wrangler.jsonc` deploys `public/` as
  `jspassgen-preview` on workers.dev from `feat/**` pushes and as
  `jspassgen` on the `jspassgen.com/*` route from `main`
  (`deploy-cloudflare.yml`, a dry run on pull requests). A missing path
  answers with the site's 404 page and status 404, `/404` included
  (`worker/notFound.js`).
- The build writes `public/` instead of `docs/`, so `docs/` can hold the
  website runbook. `scripts/prune-output.py` drops the nested sitemap
  and feed copies, the news sitemap, ssg's build caches, `/404/` and the
  local images; the build no longer writes `CNAME`.
- The logo, favicon and Open Graph images come from cloudcdn.pro; the
  layout's CSP meta tag allows that host for images. Every page uses the
  jspassgen card there until its own card is uploaded; `make og-cards`
  renders the cards for upload, so `make build` no longer needs Chrome.
- No `/.well-known/ai-plugin.json` or `mcp.json`: they named an OpenAPI
  file, an MCP endpoint and a mailbox the site does not have.
- The home page and the FAQ link the reference documentation at
  docs.jspassgen.com; doc.jspassgen.com only redirects there. The
  footer link comes from the theme and changes with it.
- mise.toml pins ssg 0.0.77, the release CI installs.
- The build scripts pass ruff check and ruff format, and every function
  is within the complexity ceilings (post-build.py was split up).
- The layouts now come from the jspassgen-site theme in
  ssg-themes.github.io. CI checks the theme out at a pinned commit and
  fails when `_layouts/` differ; `make theme-sync` copies a theme
  change in.
- Built with ssg 0.0.77, the latest release, up from 0.0.76. All three
  workflows pin the 0.0.77 archive by SHA-256.
- Wide-gamut screens get Display P3 accent and focus colours at
  unchanged luminance. Contrast ratios are unchanged.
- The light/dark control is the 44px round button every ssg-themes
  theme uses, and the top-bar links are at least 44px wide (WCAG 2.5.5).
- Comments in highlighted code blocks use the theme's muted ink, 7.7:1
  in light and 8.3:1 in dark; the generator's own comment colour was
  6.9:1 and 6.5:1 on this surface (WCAG 1.4.6).
- Brackets in highlighted code no longer take the page sections'
  vertical padding; their boxes covered nearby tokens, which axe could
  not then measure on the documentation page.
- `VERSION` reads 0.0.25.
- Facts moved to jspassgen 0.0.25, released 7 December 2026: every
  page's `app_version` (and so `softwareVersion` in the structured
  data), the latest release on the about page, the home page's npm
  line, the documentation lead, and a changelog page entry for 0.0.25
  with the page's description and keywords. The documentation page
  holds for 0.0.25 because the package's source is unchanged since
  0.0.24 apart from the web version.
- The home page's package figures are recounted from the jspassgen
  repository at 0.0.25 instead of 0.0.21: 8 password types, 6 presets
  and 4 output formats in `src/config.js`, and Node.js 22 from the
  `engines` field on npm. The figures are unchanged.
- The README names 0.0.25 as the suite's fourth lockstep release.

### Added

- `docs/WEBSITE-RUNBOOK.md`: part 2 of WEBSITE-STANDARD, filled in for
  jspassgen.com with the evidence read on 2026-12-08. Zone items wait
  for the owner's zone script.
- `scripts/check-seo.py` runs in `make build` and fails on non-canonical
  internal links, sitemap entries, hreflang or og:url, and
  development-host URLs.

### Fixed

- Every page title is 60 characters or fewer and every description 110
  to 160 (WEBSITE-STANDARD section 4); five titles and ten descriptions
  were out of range.
- The terms page links the MIT licence at its current opensource.org
  URL, not one that redirects.
- The privacy page and "Made with SSG" say the site is served by
  Cloudflare, and that its images come from cloudcdn.pro.
- `/security.txt` was an empty file; it is now the same file as
  `/.well-known/security.txt`. Its `Expires` is under a year ahead
  (2027-11-30), and the first `Contact` is the jspassgen private
  vulnerability report form, which the package's security policy
  lists first.
- The release notes' checksums list `SHA256SUMS` itself, so every
  asset attached to a release has its SHA-256 in the notes. The 0.0.23
  and 0.0.24 notes omitted it; the 0.0.24 notes were corrected.

## [0.0.24] - 2026-11-21

### Added

- Releases carry their SLSA build provenance. The release workflow
  attests every release file with `actions/attest-build-provenance`,
  signed through Sigstore and stored as a GitHub attestation, and
  attaches the bundle, listed in the release checksums, as
  `jspassgen.com-<version>.intoto.jsonl`. Check a download with
  `gh attestation verify <file> --repo sebastienrousseau/jspassgen.github.io`.
  This answers the OpenSSF Scorecard Signed-Releases check.

### Changed

- `VERSION` reads 0.0.24.
- The pages name 0.0.24 as the latest release (about page, structured
  data, the home page's npm line, the documentation lead), and the
  changelog page summarises it.
- The README names 0.0.24 as the suite's third lockstep release.

## [0.0.23] - 2026-11-20

### Changed

- The site's project name is `jspassgen.com`, as pain001's site is
  `pain001.com`: release tags are annotated `jspassgen.com v<version>`,
  releases are titled `jspassgen.com <version>` and the release archive
  is `jspassgen.com-<version>-site.tar.gz`. The release workflow defines
  the name once instead of taking it from the repository name, which
  stays `jspassgen.github.io`. The 0.0.22 tag and release were renamed
  the same way.
- The README and AGENTS.md name the project `jspassgen.com`; links to
  the GitHub repository keep its real name.
- `VERSION` reads 0.0.23.
- The pages name 0.0.23 as the latest release (about page, structured
  data, the home page's npm line, the documentation lead), and the
  changelog page summarises it.
- `.github/CODEOWNERS` names the maintainer as owner of every file, so
  the `main` ruleset can require a code-owner review.

## [0.0.22] - 2026-11-18

### Changed

- The site joins the jspassgen suite's lockstep release at the family's
  version, 0.0.22, as its first tagged release; `VERSION` reads 0.0.22.
- Rebuilt the site with Static Site Generator and the Prism theme,
  coloured from the jspassgen logo, replacing the October 2026 site.
- Builds with ssg 0.0.76, the latest release: CI installs it and checks
  the archive against its published SHA-256. ssg's SRI check still misreads
  an apostrophe in a `<head>` comment, so `base.html` keeps them out.
- `jspassgen` is presented as the command everywhere; `password-generator`
  is described as an older alias of the same command, which the package
  still installs.
- Facts moved to jspassgen 0.0.21, released 18 November 2026: the npm
  version, `softwareVersion`, the latest release on the about page, the
  reference page, a changelog entry for 0.0.21, and the home page cards and
  the honeyword example regenerated from the 0.0.21 command line.
- Facts moved to jspassgen 0.0.22, released 18 November 2026: the npm
  version, `softwareVersion`, the latest release on the about page, the
  reference page's lead and a changelog entry for 0.0.22. The home page
  cards stay the output of the 0.0.21 command line, as they say.
- The web version links to doc.jspassgen.com, where
  sebastienrousseau.com/jspassgen now redirects, and the changelog and
  contributing pages name jspassgen's default branch, `main`.
- Rewrote every page from the jspassgen repository at version 0.0.21:
  the site now describes the command-line tool and the Node.js library as
  they ship, under the `@sebastienrousseau/jspassgen` package name, and
  drops claims the source does not support (Argon2id key derivation, a
  zero-dependency package, command-line flags that do not exist).
- `make build` checks colour contrast (WCAG AAA), requires ssg's quality
  gate at 10/10, verifies every `#fragment` and SRI hash, renders one social
  image per page and runs `ssg audit`; the Pages workflow builds and deploys
  the result instead of uploading committed output.

### Added

- A release workflow: on a signed `v<version>` tag annotated
  `jspassgen.github.io v<version>` and matching `VERSION`, it builds the
  site and drafts the GitHub release with a tarball of `docs/` and its
  SHA-256.
- Dependabot updates for the pinned workflow actions.

### Removed

- The in-browser generator on the home page, `openapi.json` (an API
  description with no paths), the hand-written `llms.txt`,
  `llms-full.txt` and `.well-known/agents.json` (the build now generates
  `llms.txt`, `agents.txt` and `.well-known/ai-plugin.json`), and the
  unused background photographs.

## [0.0.1] - 2026-10-26 (merged, not tagged)

### Changed

- Deployed GitHub Pages with GitHub Actions instead of from a branch.
