---
name: "jspassgen"
short_name: "jspassgen"
title: "Getting started: install, first password | jspassgen"
description: "Install jspassgen with npm or run it with npx, generate a password and a passphrase, use presets and bulk output, and call it from Node.js code."
keywords: "jspassgen getting started, npx jspassgen, npm install jspassgen, password generator node"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "Your first password with jspassgen"
lead: "From nothing installed to a password, a passphrase and a script that generates them."
nav_docs: "true"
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
## What do I need?

Node.js 22 or newer, the version the package declares in `engines`. CI tests
jspassgen on Node.js 22 and 24.

## How do I run it without installing?

```bash
npx @sebastienrousseau/jspassgen -p quick
```

npx downloads the package and runs it once. Run it again with
`-p memorable` for a passphrase of four words.

## How do I install the command?

```bash
npm install -g @sebastienrousseau/jspassgen
jspassgen -p secure
```

The package installs the `jspassgen` command. It also installs
`password-generator`, an older alias of the same command, so scripts that
use the old name keep working.

## How do I choose the details myself?

Give the type, the length of each chunk, the number of chunks and the
separator:

```bash
jspassgen -t strong -l 16 -i 3 -s -
jspassgen -t memorable -i 5 -s .
```

Add `-c` to copy the result to the clipboard, or `-a` for an audit report
alongside it. The [reference](/documentation/#command-line-options) lists
every flag.

## How do I generate many at once?

```bash
jspassgen -p quick -n 5 -f json
```

`-f` accepts `text`, `json`, `csv` and `yaml`.

## How do I call it from code?

Install the package in your project:

```bash
npm install @sebastienrousseau/jspassgen
```

Then import the default export. It is an ES module, so use `import` in a
`.mjs` file or a package with `"type": "module"`:

```javascript
import PasswordGenerator from '@sebastienrousseau/jspassgen';

const password = await PasswordGenerator({
  type: 'strong',
  length: 20,
  iteration: 2,
  separator: '-',
});

console.log(password);
```

The [API reference](/documentation/#library-api) shows the core service,
which also returns the entropy.
