---
name: "jspassgen"
short_name: "jspassgen"
title: "Changelog: recent jspassgen releases | jspassgen"
description: "What changed in recent jspassgen releases, from the repository's CHANGELOG: entropy in formatted output, the web version's new host and build provenance."
keywords: "jspassgen changelog, jspassgen release notes, jspassgen 0.0.26"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "Recent releases"
lead: "A summary of the jspassgen CHANGELOG. The full file, with every release, is in the repository."
brand_name: "jspassgen"
app_id: "jspassgen"
app_name: "jspassgen"
app_description: "Password and passphrase generator for Node.js, as a command-line tool and a library, using the platform's cryptographic random source."
app_os: "Node.js 22 or newer"
app_language: "JavaScript"
repo_url: "https://github.com/sebastienrousseau/jspassgen"
download_url: "https://www.npmjs.com/package/@sebastienrousseau/jspassgen"
app_version: "0.0.26"
app_license_url: "https://www.apache.org/licenses/LICENSE-2.0"
app_license_url_alt: "https://opensource.org/licenses/MIT"
author_type: "Person"
author_name: "Sebastien Rousseau"
author_url: "https://sebastienrousseau.com/"
author_same_as: "https://github.com/sebastienrousseau"
brand_word: "jspassgen"
nav_feature_1_path: "features/#eight-password-types"
nav_feature_2_path: "features/#cryptographic-random-source"
nav_feature_3_path: "features/#an-entropy-estimate-for-every-result"
nav_feature_4_path: "features/#honeywords"
nav_feature_1_desc: "Random strings, word lists, syllables and decoys."
nav_feature_1_title: "Eight password types"
nav_feature_2_desc: "Node.js crypto, with rejection sampling."
nav_feature_2_title: "Cryptographic random source"
nav_feature_3_desc: "Bits of entropy and a strength rating."
nav_feature_3_title: "Entropy estimate"
nav_feature_4_desc: "One real password hidden among decoys."
nav_feature_4_title: "Honeywords"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "migration/"
nav_doc_4_path: "changelog/"
nav_doc_1_desc: "Install and generate a first password."
nav_doc_1_title: "Getting started"
nav_doc_2_desc: "Every flag, preset and import path."
nav_doc_2_title: "CLI and API reference"
nav_doc_3_desc: "From the unscoped jspassgen package."
nav_doc_3_title: "Migration"
nav_doc_4_desc: "What changed in recent releases."
nav_doc_4_title: "Changelog"
footer_feature_1_label: "Password types"
footer_feature_1_path: "features/#eight-password-types"
footer_feature_2_label: "Presets"
footer_feature_2_path: "features/#presets"
footer_feature_3_label: "Entropy estimate"
footer_feature_3_path: "features/#an-entropy-estimate-for-every-result"
footer_feature_4_label: "Honeywords"
footer_feature_4_path: "features/#honeywords"
footer_feature_5_label: "Bulk output"
footer_feature_5_path: "features/#bulk-output-in-json-csv-and-yaml"
footer_feature_6_label: "Random source"
footer_feature_6_path: "features/#cryptographic-random-source"
footer_doc_1_label: "CLI and API reference"
footer_doc_1_path: "documentation/"
footer_doc_2_label: "Migration"
footer_doc_2_path: "migration/"
docs_label: "Web version"
docs_url: "https://docs.jspassgen.com/"
package_label: "jspassgen on npm"
package_url: "https://www.npmjs.com/package/@sebastienrousseau/jspassgen"
repo_label: "Source on GitHub"
copyright_year: "2026"
copyright_url: "https://sebastienrousseau.com/"
copyright_holder: "Sebastien Rousseau"
licence_note: "jspassgen is free software under the Apache License 2.0 or the MIT licence, at your option."
footer_tagline: "Made with ❤️ in London."
---
## 0.0.26, 10 December 2026

- **Entropy in formatted output:** the command line's `--format json`,
  `yaml` and `csv` now report the entropy of how each result was
  generated, as the default output does, instead of an estimate from
  its characters. Six diceware words had shown about 269 bits instead
  of 78, rated `maximum` instead of `medium`.
- **Word list credit:** a `NOTICE` file credits the EFF Large Wordlist,
  which the passphrases draw from, under CC BY 4.0. The npm package
  ships it, and the web version's footer credits the list.
- **Checking a release:** the
  [security policy](https://github.com/sebastienrousseau/jspassgen/security/policy)
  says how to check a release's checksums and build provenance, the
  npm registry signatures, the tag's signature against the
  maintainer's SSH signing keys, and a rebuild from the tag that gives
  the same tarball.
- **No API change:** the package exposes the same API as 0.0.25.

## 0.0.25, 7 December 2026

- **Web version on Cloudflare:** the web version moves from GitHub Pages
  at doc.jspassgen.com to Cloudflare Workers static assets at
  [docs.jspassgen.com](https://docs.jspassgen.com/). It sends a
  Content-Security-Policy and HSTS, and a missing page answers with
  status 404. doc.jspassgen.com redirects to the same path on the new
  host.
- **Dependency advisories:** npm overrides raise `glob` to ^14.0.6 and
  `minimatch` to ^11.0.10 and add `cross-spawn` ^7.1.2, moving the
  lockfile off the versions named in
  [GHSA-qxr8-q827-836c](https://github.com/advisories/GHSA-qxr8-q827-836c),
  [GHSA-cf2h-pxjq-68xw](https://github.com/advisories/GHSA-cf2h-pxjq-68xw),
  [GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w)
  and [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
- **No API change:** the package exposes the same API as 0.0.24.

## 0.0.24, 21 November 2026

- **Build provenance:** every release now carries the SLSA build
  provenance of its files, signed through Sigstore, as
  `jspassgen-0.0.24.intoto.jsonl`. Check a download with
  `gh attestation verify <file> --repo sebastienrousseau/jspassgen`.
- **One tarball everywhere:** the release is built by CI from the signed
  tag, and the tarball attached to the GitHub release is the one npm
  serves.
- **No API change:** the package exposes the same API as 0.0.23.

## 0.0.23, 20 November 2026

- **Clipboard fingerprint:** the detached process that clears the
  clipboard now receives a salted scrypt fingerprint of the password
  instead of an unsalted SHA-256 digest, so a leaked fingerprint is
  expensive to brute-force.
- **Log messages as data:** the Node.js logger and the entropy check
  print a `%` in a message as it is, instead of reading it as a format
  code.
- **Owner-only storage files:** the Node.js file storage writes files
  that only their owner can read (mode 0600).
- **Worker origin check:** the password worker ignores a message that
  names an origin other than its own.
- **Static analysis and property tests:** CodeQL runs on every change,
  and fast-check property tests check the generators' contracts. Every
  member of the suite now has fuzz or property tests.
- **Accurate security policy:** `SECURITY.md` offers GitHub private
  vulnerability reporting and no longer claims full coverage or an
  audit that has no record.

## 0.0.22, 18 November 2026

- **Clipboard clear:** `--clipboard` promised to wipe the copied password
  after 45 seconds, but the wipe never ran, because the process exited
  first. A detached process now does it: it receives only a SHA-256 digest
  of the password and clears the clipboard after 45 seconds if it still
  holds that password
  ([GHSA-w3f5-33xf-fq99](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-w3f5-33xf-fq99)).
- **Web history in memory:** the web version kept the last five generated
  passwords in `localStorage` in plain text, where they outlived the
  browser session. The history is now kept in memory only, and the old
  `jspassgen_history` key is deleted
  ([GHSA-mhc2-hmv6-4fc9](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-mhc2-hmv6-4fc9)).
- **Node.js adapters:** `createNodeAdapters()` threw `ReferenceError` on
  every call, and `adapters/node` did not export the EFF word list. It now
  exports `EFFDicewareDictionary`, and `createNodeAdapters()` works and
  includes it as `dictionary`.
- **Core metadata:** the core's `package.json` inside the npm package now
  declares `Apache-2.0 OR MIT`, Node.js 22 and the suite version, instead
  of MIT alone, Node.js 18 and 0.0.1.
- **Command name:** the usage line, banners and tips say `jspassgen`;
  `password-generator` still runs as an older alias.
- **OpenSSF Scorecard:** a Scorecard workflow now publishes results weekly
  and on every push to `main`, so the README badge has data.

## 0.0.21, 18 November 2026

- **Web word list:** the web version and the Web Worker built the core
  without a dictionary, so `memorable` passwords came from a 48-word
  placeholder list while their strength was reported for the 7,776-word
  EFF list, and `diceware` failed. Both now load the EFF list, and the core
  reports word-based entropy from the size of the list it is given
  ([GHSA-8q9w-f94p-vxg8](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-8q9w-f94p-vxg8)).
  The command line and the Node.js service were not affected.
- **Conformance kit:** `conformance/` holds the vectors every port of
  jspassgen must reproduce, generated from the core; the test suite fails
  if it drifts.
- **Release workflow:** the workflow starts when a release is published
  rather than created. 0.0.20's release was first created as a draft,
  which starts no workflow, so 0.0.20 was not published to GitHub Packages.
- **Dependencies:** commander ^15.1.0; npm overrides force `minimatch`
  ^11.0.1 and `glob` ^14.0.2, and the lockfile moves `serialize-javascript`
  to 7.1.4, clearing their Dependabot alerts.

## 0.0.20, 23 October 2026

- **New package name:** published as `@sebastienrousseau/jspassgen`. The unscoped `jspassgen`
  package stops at 0.0.19 and is deprecated. See the
  [migration guide](/migration/).
- **Exports map:** the root, `core`, `adapters/node` and `workers` are the
  public entry points; deep imports of other files no longer resolve.
- **Release workflow:** from 0.0.21, npm releases are staged through trusted
  publishing with provenance and approved by a maintainer. 0.0.20 was
  published by hand, without provenance.
- **Security:** `markdown-it` is constrained to `^14.3.3` so a version with a
  published advisory cannot resolve.

## 0.0.18 and 0.0.19, 10 October 2026

- Release workflow fixes for publishing to npm and GitHub Packages.

## 0.0.12, 9 October 2026

- `--allowed-chars` and `--forbidden-chars` for the `custom` type, and
  `--reveal` for honeyword sets.
- The core package and the TypeScript declarations are included in the
  published package.
- Faster random sampling in the Node.js adapter, drawing random bytes in
  batches with rejection sampling.

The [full CHANGELOG](https://github.com/sebastienrousseau/jspassgen/blob/main/CHANGELOG.md) covers every release
back to 0.0.1 in April 2022.
