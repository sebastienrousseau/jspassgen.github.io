---
name: "jspassgen"
short_name: "jspassgen"
title: "Features: password types, presets, entropy | jspassgen"
description: "What jspassgen does: eight password types, six presets, an entropy estimate per result, honeyword sets, JSON, CSV or YAML output and a dependency-free core."
keywords: "jspassgen features, password types, EFF diceware, honeywords, entropy, presets, json csv yaml"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What jspassgen does, and where it stops"
lead: "Each section says what the feature is, how to use it and what it does not cover."
nav_features: "true"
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
## Eight password types

**Choose the type with `-t`.** Every type draws from the same random source;
they differ in what they draw.

| Type | What you get | Example |
| :--- | :--- | :--- |
| `strong` | Chunks of random characters from a 64-character alphabet: `A-Z`, `a-z`, `0-9`, `+` and `/` | `-t strong -l 16 -i 3 -s -` |
| `base64` | The same 64-character alphabet, for tokens and API secrets | `-t base64 -l 32 -i 1 -s -` |
| `memorable` | Words from the EFF large word list | `-t memorable -i 4 -s -` |
| `diceware` | Words from the same EFF list, six by default in its preset | `-p diceware` |
| `quantum-resistant` | Characters from the 64-character alphabet, with a warning below 256 bits | `-p quantum` |
| `pronounceable` | Consonant-vowel-vowel-consonant syllables | `-p pronounceable` |
| `custom` | Characters from named sets or literal characters you choose | `-t custom --allowed-chars "UPPERCASE,DIGITS" -l 16 -i 1 -s -` |
| `honeyword` | A set of passwords with one real one and the rest decoys | `-t honeyword -l 12 -i 4 -s -` |

`-l` sets the length of each chunk, `-i` the number of chunks, words or
syllables, and `-s` the separator between them. The named sets for
`--allowed-chars` are `UPPERCASE`, `LOWERCASE`, `DIGITS`, `SPECIAL`,
`HEX_UPPERCASE` and `HEX_LOWERCASE`; `--forbidden-chars` removes characters,
for example look-alikes such as `0O1I`.

The quantum-resistant type is named for its size, not for a different
algorithm: it uses the same alphabet as `strong`, and warns when the result
would carry fewer than 256 bits. Its preset uses 43 characters, which is
258 bits.

## Presets

**A preset sets the type, length, count and separator in one flag.**

| Preset | Type | Shape |
| :--- | :--- | :--- |
| `-p quick` | `strong` | Four chunks of 14 characters, joined by `-` |
| `-p secure` | `strong` | Four chunks of 16 characters, no separator |
| `-p memorable` | `memorable` | Four words, joined by `-` |
| `-p diceware` | `diceware` | Six words, joined by `-` |
| `-p quantum` | `quantum-resistant` | One chunk of 43 characters |
| `-p pronounceable` | `pronounceable` | Three syllables, joined by `-` |

Add `--learn` to a preset to print the explicit flags it stands for, so you
can adjust them.

## An entropy estimate for every result

**jspassgen prints the entropy of each password in bits, with a strength
rating.** The figure is computed from the generator's parameters: the
number of bits per choice (log2 of the alphabet or word-list size) times the
number of choices. A character from the 64-character alphabet is 6 bits, and
a word from the 7,776-word EFF list is about 12.9 bits, so four words are
about 52 bits.

This measures how the password was made, not how it looks: it assumes an
attacker knows the type and settings, and it is only as good as the random
source behind it.

## Honeywords

**`-t honeyword` generates a set of look-alike passwords, one of them
real.** `-i` sets the size of the set, at least two; `--reveal` marks which
one is real:

```text
honeyword decoy set
total: 4 (1 real, 3 decoys)

 1. PFyQNtPZYZUK [DECOY]
 2. aM8DZZT9An/j [REAL]
 3. V74LQY36KlkY [DECOY]
 4. PAeJC0t4EyNX [DECOY]
```

Honeywords are the technique Ari Juels and Ronald L. Rivest described in
2013: a server stores the decoys alongside the real password, and a login
with a decoy shows that the password database has been stolen. jspassgen
generates the set; detecting the login is up to the system that stores it.

## Bulk output in JSON, CSV and YAML

**`-n` generates several passwords at once and `-f` picks the format:**
`text`, `json`, `csv` or `yaml`. Each record carries the password, its
type, length, count, separator and strength:

```bash
jspassgen -p quick -n 10 -f csv
```

## Cryptographic random source

**Every character and word comes from Node.js `crypto`.** The Node.js
adapter uses `crypto.randomBytes` and `crypto.randomInt`. When the alphabet
size does not divide 256, it discards bytes above the largest multiple of
the alphabet size, a technique called rejection sampling, so that no
character is more likely than another. The browser adapter uses the Web
Crypto API, `crypto.getRandomValues`.

## A dependency-free core

**The generators live in `packages/core`, which has no dependencies.** It
receives its random source, word list, clock, logger and storage as
parameters ("ports"), so the same generator code runs behind the
command-line tool and in the browser. A CI job checks that the core
imports no Node.js built-in module and no outside package. The published package itself depends on
`chalk`, `clipboardy` and `commander` for the command line.

## Clipboard copy

**`-c` copies the password to the clipboard** instead of only printing
it, using `clipboardy`. If no clipboard is available, jspassgen prints a
warning and still prints the password.

## Interactive mode

**`--interactive` walks you through the choices** in the terminal and
generates the password at the end. Run with no flags in a terminal, it
offers the same guided setup.
