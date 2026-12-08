---
name: "jspassgen"
short_name: "jspassgen"
title: "Contributing to jspassgen | jspassgen"
description: "How to report a bug, suggest a feature or send a change to jspassgen: setting up the repository, running the tests and linters, and opening a pull request."
keywords: "contribute to jspassgen, jspassgen development, jspassgen tests"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Contributing"
headline: "Contributing to jspassgen"
lead: "Bug reports, documentation fixes and code are all welcome."
brand_name: "jspassgen"
app_id: "jspassgen"
app_name: "jspassgen"
app_description: "Password and passphrase generator for Node.js, as a command-line tool and a library, using the platform's cryptographic random source."
app_os: "Node.js 22 or newer"
app_language: "JavaScript"
repo_url: "https://github.com/sebastienrousseau/jspassgen"
download_url: "https://www.npmjs.com/package/@sebastienrousseau/jspassgen"
app_version: "0.0.25"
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
## How do I report a bug or ask for a feature?

[Open an issue](https://github.com/sebastienrousseau/jspassgen/issues/new/choose) with the steps to reproduce, what
you expected and what happened, and your Node.js version and operating
system. Report security problems by email instead, as the
[security page](/security/#how-do-i-report-a-vulnerability) explains.

## How do I set up the repository?

```bash
git clone https://github.com/sebastienrousseau/jspassgen.git
cd jspassgen
npm install
```

## How do I check a change?

```bash
npm test             # tests with coverage
npm run lint         # ESLint
npm run verify:core  # the core package imports nothing from outside
```

## How do I send a change?

Fork the repository, make your change on a branch, run the checks above and
open a pull request against the `main` branch. Keep the core package free
of dependencies: it must run anywhere the ports are provided.

## What about this website?

The site's source is in
[jspassgen.github.io](https://github.com/sebastienrousseau/jspassgen.github.io).
Corrections are welcome as issues or pull requests there.
