---
name: "jspassgen"
short_name: "jspassgen"
title: "Security: randomness, scope and reporting | jspassgen"
description: "How jspassgen draws randomness, what it does and does not protect against, how to store what it generates, and how to report a vulnerability."
keywords: "jspassgen security, csprng, crypto.randomBytes, rejection sampling, report vulnerability"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "What jspassgen protects, and what it leaves to you"
lead: "A password generator has one job: make secrets an attacker cannot guess. This page says how jspassgen does it and where its job ends."
nav_security: "true"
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
## Where does the randomness come from?

From the operating system, through Node.js `crypto`: `crypto.randomBytes`
and `crypto.randomInt` in the Node.js adapter, and `crypto.getRandomValues`
from the Web Crypto API in the browser adapter. Characters are picked with
rejection sampling, so each character in the alphabet is equally likely.

## How strong is a generated password?

As strong as its entropy, which jspassgen prints with every result: about
6 bits per character from the 64-character alphabet and about 12.9 bits per
word from the EFF list. The figure assumes the attacker knows how the
password was generated; it does not depend on keeping the settings secret.
The [features page](/features/#an-entropy-estimate-for-every-result) explains
the calculation.

## What does jspassgen not do?

- **It does not store passwords.** Keep them in a password manager.
- **It does not hash passwords.** A server that stores passwords should hash
  them with a key-derivation function such as Argon2id, scrypt or bcrypt;
  jspassgen does neither.
- **It does not send anything over the network.** Generation is local.
- **It does not detect breaches.** A honeyword set is only useful if the
  system that stores it alerts on a decoy login.

## What about the clipboard?

`-c` writes the password to the system clipboard, where other programs on
the machine can read it. Since 0.0.22, jspassgen clears it after 45 seconds
if the clipboard still holds that password; versions up to 0.0.21 never
cleared it
([GHSA-w3f5-33xf-fq99](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-w3f5-33xf-fq99)). Paste the password before then, or clear
the clipboard yourself sooner.

## How do I report a vulnerability?

Use jspassgen's
[private advisory form](https://github.com/sebastienrousseau/jspassgen/security/advisories/new),
or email **sebastienrousseau@users.noreply.github.com**, as the
[security policy](https://github.com/sebastienrousseau/jspassgen/security/policy) says. Include a description, steps to
reproduce and the impact. Do not open a public issue for a vulnerability.
Machine-readable contact details are in
[/.well-known/security.txt](/.well-known/security.txt).
