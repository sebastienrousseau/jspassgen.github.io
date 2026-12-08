---
name: "jspassgen"
short_name: "jspassgen"
title: "Frequently asked questions about jspassgen | jspassgen"
description: "Answers about jspassgen: the package name, Node.js versions, how random the passwords are, entropy, quantum resistance, honeywords and the licence."
keywords: "jspassgen faq, is jspassgen secure, jspassgen node version, jspassgen quantum resistant"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Frequently asked questions"
lead: "Short answers first; each links to the page with the detail where there is one."
nav_faqs: "true"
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
## What is jspassgen?

A free, open-source password and passphrase generator for Node.js, used from
the command line or imported as a library. See the [features](/features/).

## Which npm package is it?

`@sebastienrousseau/jspassgen`, since version 0.0.20. The unscoped `jspassgen` package is
deprecated at 0.0.19; see the [migration guide](/migration/).

## Which Node.js versions does it support?

Node.js 22 or newer. CI tests on Node.js 22 and 24.

## How random are the passwords?

Every character and word comes from Node.js `crypto`, with rejection
sampling so no character is favoured. See the [security page](/security/).

## How much entropy do I need?

That depends on what the password protects and how it is stored. jspassgen
prints the entropy of each result, so you can compare: four EFF words are
about 52 bits, and the `quick` preset, four chunks of 14 characters, is
336 bits.

## Is the quantum-resistant type a different algorithm?

No. It uses the same random source and alphabet as `strong`, sized to carry
at least 256 bits; the `quantum` preset gives 258 bits. See
[password types](/features/#eight-password-types).

## What is a honeyword?

A decoy password stored next to the real one, so that a login with the
decoy reveals a stolen password database. jspassgen generates the set; see
[honeywords](/features/#honeywords).

## Can I use it in a browser?

Yes. A web version is published from the repository at
[docs.jspassgen.com](https://docs.jspassgen.com/),
and the core package runs with the repository's Web Crypto adapter.

## Is jspassgen a password manager?

No. It does not store or sync anything. Use it to create passwords, and a
password manager to keep them.

## What licence is it under?

Apache-2.0 or MIT, at your option. See the [terms](/terms/).
