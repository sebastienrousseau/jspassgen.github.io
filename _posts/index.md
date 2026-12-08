---
name: "jspassgen"
short_name: "jspassgen"
title: "jspassgen: password and passphrase generator for Node.js"
description: "jspassgen generates passwords and passphrases from the platform's cryptographic random source, as a CLI and a Node.js library, with an entropy estimate."
keywords: "jspassgen, password generator, passphrase generator, diceware, EFF word list, honeywords, Node.js, npm, CLI"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "en-GB"
schema: "page"
changefreq: "weekly"
eyebrow: "Open-source password generator"
headline: "Strong passwords and passphrases from your terminal or your code"
lead: "jspassgen draws every character and word from Node.js crypto, offers eight kinds of secret from random strings to EFF word passphrases, and tells you how much entropy each one has."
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
mock_1_label: "Quantum preset"
mock_2_label: "Memorable preset"
mock_1_value: "258 bits"
mock_2_value_tag: "52-bit"
mock_2_value: "Four EFF words"
mock_1_tag: "43 characters"
mock_1_code: "jspassgen -p quantum"
mock_2_tag: "7,776 words"
mock_2_code: "jspassgen -p memorable"
mock_3_label: "Honeyword set"
mock_3_value: "1 real, 3 decoys"
mock_3_meta: "2. aM8DZZT9An/j [REAL]"
partners_heading: "Where it runs"
partner_1: "Command line"
partner_2: "Node.js 22"
partner_3: "Node.js 24"
partner_4: "ES modules"
partner_5: "Web Crypto API"
feature_heading: "Passwords from a cryptographic random source, with the maths shown"
feature_1_title: "Eight password types"
feature_2_title: "Cryptographic random source"
feature_3_title: "An entropy estimate"
feature_4_title: "Presets and bulk output"
feature_5_title: "Honeywords"
feature_6_title: "A dependency-free core"
feature_1_text: "Random strings, Base64, EFF word passphrases, Diceware, pronounceable syllables, custom character sets and honeyword decoy sets."
feature_2_text: "Characters and words are drawn with Node.js crypto, and rejection sampling keeps every character of the set equally likely."
feature_3_text: "Every result comes with its entropy in bits, worked out from the size of the character set or word list and the length."
feature_4_text: "Six presets cover common cases in one flag, and <code>-n</code> prints many passwords at once as text, JSON, CSV or YAML."
feature_5_text: "A set of look-alike passwords with one real one among them. Stored as decoys, they help a server notice a stolen password database."
feature_6_text: "The generators live in a core package with no dependencies, which takes its random source as a parameter so the same code runs in Node.js and the browser."
feature_1_link: "Compare the types"
feature_1_path: "features/#eight-password-types"
feature_2_link: "How randomness is drawn"
feature_2_path: "features/#cryptographic-random-source"
feature_3_link: "How it is calculated"
feature_3_path: "features/#an-entropy-estimate-for-every-result"
feature_4_link: "See the presets"
feature_4_path: "features/#presets"
feature_5_link: "How honeyword sets work"
feature_5_path: "features/#honeywords"
feature_6_link: "How the code is laid out"
feature_6_path: "features/#a-dependency-free-core"
showcase_eyebrow: "Presets"
showcase_lead: "Three of the six presets. Entropy is the figure jspassgen prints for each."
showcase_heading: "One flag for the common cases"
showcase_1_tag: "-p memorable"
showcase_2_tag: "-p quick"
showcase_3_tag: "-p quantum"
showcase_1_title: "Four words"
showcase_2_title: "Four random chunks"
showcase_3_title: "256 bits and up"
showcase_1_text: "Four words from the EFF list of 7,776, joined by hyphens: about 52 bits, and easy to type or read aloud."
showcase_2_text: "Four chunks of 14 characters from a 64-character alphabet, joined by hyphens."
showcase_3_text: "43 characters from a 64-character alphabet: 258 bits, above the 256-bit target of the quantum-resistant type."
showcase_1_link: "All six presets"
showcase_1_path: "features/#presets"
showcase_2_link: "All six presets"
showcase_2_path: "features/#presets"
showcase_3_link: "About the quantum-resistant type"
showcase_3_path: "features/#eight-password-types"
dev_heading: "From the terminal or from your code"
dev_lead: "Run it with npx, install the command globally, or import it as an ES module. jspassgen needs Node.js 22 or newer."
dev_pills_label: "Ways to run jspassgen"
dev_pill_1: "npx @sebastienrousseau/jspassgen -p quick"
dev_pill_2: "npm install @sebastienrousseau/jspassgen"
code_filename: "generate.mjs"
code_html: "<span class=\"syn-keyword\">import</span> PasswordGenerator <span class=\"syn-keyword\">from</span> <span class=\"syn-string\">'@sebastienrousseau/jspassgen'</span>;\n\n<span class=\"syn-comment\">// Two chunks of 20 characters, joined by a hyphen</span>\n<span class=\"syn-keyword\">const</span> password = <span class=\"syn-keyword\">await</span> <span class=\"syn-function\">PasswordGenerator</span>(&#123;\n  type: <span class=\"syn-string\">'strong'</span>,\n  length: <span class=\"syn-number\">20</span>,\n  iteration: <span class=\"syn-number\">2</span>,\n  separator: <span class=\"syn-string\">'-'</span>,\n&#125;);\n\nconsole.<span class=\"syn-function\">log</span>(password);"
trust_heading: "A generator, not a vault"
trust_lead: "jspassgen creates passwords. It does not store, hash, sync or send them anywhere."
trust_text: "Store what it generates in a password manager, and hash passwords on the server with a key-derivation function such as Argon2id, scrypt or bcrypt. The security page says what jspassgen does and does not protect against."
trust_cta: "Read the security page"
metric_1_value: "Node.js crypto"
metric_1_label: "Random source"
metric_2_value: "EFF, 7,776 words"
metric_2_label: "Word list"
metric_3_value: "0"
metric_3_label: "Core package dependencies"
metric_4_value: "Apache-2.0 or MIT"
metric_4_label: "Licence"
stats_heading: "What the package ships"
stats_lead: "Counted from the jspassgen repository at version 0.0.21 and the npm registry."
stat_1_value: "8"
stat_1_label: "Password types"
stat_2_value: "6"
stat_2_label: "Presets"
stat_3_value: "4"
stat_3_label: "Output formats"
stat_4_value: "22"
stat_4_label: "Minimum Node.js"
stream_label: "jspassgen packages"
stream_1: "@sebastienrousseau/jspassgen: 0.0.24 on npm"
stream_2: "jspassgen: deprecated at 0.0.19"
stream_3: "packages/core: inside the package"
---
## What is jspassgen?

jspassgen is a free, open-source password and passphrase generator for
Node.js. It runs as the `jspassgen` command and as an ES module you can
import. It produces eight
kinds of secret, from chunks of random characters to passphrases of words
from the EFF word list, draws its randomness from Node.js `crypto`, and
reports an entropy estimate in bits for each result. It is dual-licensed
under Apache-2.0 or MIT.

## Which package do I install?

`@sebastienrousseau/jspassgen`. Since version 0.0.20 jspassgen is published under that scoped
name; the unscoped `jspassgen` package stops at 0.0.19 and is deprecated.
The commands are unchanged. The [migration guide](/migration/) covers the
switch.

```bash
npx @sebastienrousseau/jspassgen -p quick
```

## What does it not do?

jspassgen generates secrets; it does not store, hash, synchronise or send
them. Keep what it generates in a password manager, and hash passwords on
the server with a key-derivation function. The [security page](/security/)
sets out what it does and does not protect against.

## Can I use it in a browser?

The jspassgen repository also publishes a web version at
[docs.jspassgen.com](https://docs.jspassgen.com/).
In code, the generators live in a core package that takes its random source
as a parameter, and the repository ships a Web Crypto adapter for it; see
the [API reference](/documentation/#the-core-package).

## Who makes it?

jspassgen is written by [Sebastien Rousseau](https://sebastienrousseau.com/).
The source, the issue tracker and every release are on
[GitHub](https://github.com/sebastienrousseau/jspassgen); the package is on [npm](https://www.npmjs.com/package/@sebastienrousseau/jspassgen). Read more on the
[about page](/about/).
