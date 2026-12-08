---
name: "jspassgen"
short_name: "jspassgen"
title: "CLI and API reference | jspassgen"
description: "Reference for jspassgen: every command-line option and preset, the default export, the core service, the entry points and the Node.js and Web Crypto adapters."
keywords: "jspassgen reference, jspassgen cli options, jspassgen api, createService, NodeCryptoRandom"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Reference"
headline: "Command-line options and library API"
lead: "Everything the 0.0.24 package exposes, checked against its source."
nav_docs: "true"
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
## Command-line options

```text
jspassgen [options]
```

| Option | What it does |
| :--- | :--- |
| `-p, --preset <name>` | Use a preset: `quick`, `secure`, `memorable`, `quantum`, `diceware` or `pronounceable` |
| `-t, --type <type>` | Password type: `strong`, `base64`, `memorable`, `quantum-resistant`, `diceware`, `honeyword`, `pronounceable` or `custom` |
| `-l, --length <n>` | Length of each chunk |
| `-i, --iteration <n>` | Number of chunks, words or syllables |
| `-s, --separator <char>` | Separator between chunks |
| `-c, --clipboard` | Copy the result to the clipboard |
| `-a, --audit` | Print a security audit report with the result |
| `--learn` | Print the explicit flags a preset stands for |
| `-n, --count <n>` | Number of passwords to generate |
| `-f, --format <format>` | Output format for bulk generation: `text`, `json`, `csv` or `yaml` |
| `--allowed-chars <chars>` | Named sets or literal characters for `custom` |
| `--forbidden-chars <chars>` | Characters to leave out of `custom` |
| `--reveal` | Mark the real password in `honeyword` output |
| `--interactive` | Start the guided setup |
| `-h, --help` | Print the usage |

Without a preset, give `-t`, `-i` and `-s`; `-l` defaults to 16. The
[features page](/features/#presets) lists what each preset sets.

## Library API

The default export generates one password from a configuration object and
returns it as a string:

```javascript
import PasswordGenerator from '@sebastienrousseau/jspassgen';

const password = await PasswordGenerator({
  type: 'strong',
  length: 20,
  iteration: 2,
  separator: '-',
});
```

## The core package

`createService` builds a generator around a random source you supply.
`generate` returns an object with the password and, when asked, its entropy
and a security level:

```javascript
import { createService } from '@sebastienrousseau/jspassgen/core';
import { NodeCryptoRandom } from '@sebastienrousseau/jspassgen/adapters/node';

const service = createService({}, { randomGenerator: new NodeCryptoRandom() });

const result = await service.generate({
  type: 'quantum-resistant',
  length: 43,
  includeEntropy: true,
});

console.log(result.password);
console.log(`Entropy: ${result.entropy} bits (${result.securityLevel})`);
```

This prints a 43-character password and `Entropy: 258 bits (EXCELLENT)`.

## Package entry points

The package's `exports` map makes these paths public; other files inside
the package cannot be imported.

| Import path | What it holds |
| :--- | :--- |
| `@sebastienrousseau/jspassgen` | The default export above, with TypeScript declarations |
| `@sebastienrousseau/jspassgen/core` | The platform-independent core: `createService`, generators, ports |
| `@sebastienrousseau/jspassgen/adapters/node` | Node.js adapters, including `NodeCryptoRandom` |
| `@sebastienrousseau/jspassgen/workers` | A pool of Web Workers for generating in parallel |

The browser adapter, which uses `crypto.getRandomValues`, is in the
repository under `src/adapters/web/`.
