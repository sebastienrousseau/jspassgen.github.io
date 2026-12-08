---
name: "jspassgen"
short_name: "jspassgen"
title: "Migrating to @sebastienrousseau/jspassgen | jspassgen"
description: "jspassgen moved to the scoped npm name @sebastienrousseau/jspassgen in version 0.0.20. How to switch the command, the dependency and the imports."
keywords: "jspassgen migration, @sebastienrousseau/jspassgen, jspassgen deprecated, npm package rename"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Moving to @sebastienrousseau/jspassgen"
lead: "Version 0.0.20 changed the package name and added an exports map. The commands did not change."
nav_migration: "true"
brand_name: "jspassgen"
app_id: "jspassgen"
app_name: "jspassgen"
app_description: "Password and passphrase generator for Node.js, as a command-line tool and a library, using the platform's cryptographic random source."
app_os: "Node.js 22 or newer"
app_language: "JavaScript"
repo_url: "https://github.com/sebastienrousseau/jspassgen"
download_url: "https://www.npmjs.com/package/@sebastienrousseau/jspassgen"
app_version: "0.0.24"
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
## What changed?

From version 0.0.20, jspassgen is published on npm as `@sebastienrousseau/jspassgen`. The unscoped
`jspassgen` package stops at 0.0.19 and is marked deprecated, with the
message "Moved to @sebastienrousseau/jspassgen. Install that instead."

## How do I update the command?

```bash
npm uninstall -g jspassgen
npm install -g @sebastienrousseau/jspassgen
```

The `jspassgen` command and its options are the same. The older
`password-generator` alias of the same command is still installed.

## How do I update a project?

```bash
npm uninstall jspassgen
npm install @sebastienrousseau/jspassgen
```

Then change the import paths:

| Before | After |
| :--- | :--- |
| `import PasswordGenerator from 'jspassgen'` | `import PasswordGenerator from '@sebastienrousseau/jspassgen'` |
| `'jspassgen/core'` or `'@jspassgen/core'` | `'@sebastienrousseau/jspassgen/core'` |

## What else changed in 0.0.20?

The package now has an `exports` map. Its public entry points are the root,
`core`, `adapters/node` and `workers`; the
[reference](/documentation/#package-entry-points) lists them. Imports of
other files deep inside the package no longer resolve, so move any such
import to one of those entry points.
