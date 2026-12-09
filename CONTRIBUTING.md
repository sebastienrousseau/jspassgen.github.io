<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Contributing to jspassgen.com

This repository is the source of <https://jspassgen.com>. Its value is
accuracy: every statement about jspassgen must come from the
[jspassgen](https://github.com/sebastienrousseau/jspassgen) repository
or the npm registry. [AGENTS.md](AGENTS.md) lists the rules in full.

## Proposing a change

- Open an issue to discuss a larger change first. Report a
  vulnerability privately, as [SECURITY.md](SECURITY.md) says, never in
  a public issue.
- Send a pull request into `main`. Work for the next release lives on
  `feat/v<next-version>`, where `<next-version>` is one `0.0.1` step past
  the latest `v*` tag; there is at most one open release pull request.
- Write [Conventional Commits](https://www.conventionalcommits.org/)
  (`docs:`, `fix:`, `ci:` and so on) with a header of at most 50
  characters. Sign every commit (`main` accepts signed commits only) and
  add a `Signed-off-by:` line with `git commit -s` ([DCO](https://developercertificate.org/)).
- Add a line to the unreleased section of [CHANGELOG.md](CHANGELOG.md)
  for every change a visitor or contributor would notice.
- No em dashes, and every image comes from cloudcdn.pro, never from
  this repository or another host.

## Checks and tests

`make build` is the one gate, and
`.github/workflows/quality-gate.yml` runs it on every pull request. It
runs the contrast check, the ssg build and its quality gate, the
heading anchors, the post-build checks (canonical URLs, sitemap,
fragments, SRI), the social image links, `ssg audit` and the SEO
checks. Before the build, the same job runs REUSE lint: every file
needs copyright and licence information, an SPDX header or, for a file
that must stay as it is (a layout, a page, an image, data), an entry in
`REUSE.toml`. Run `make reuse` to check it locally. The `main` ruleset
requires its job ("Build and audit the site") to pass, signed commits,
and a review from a code owner
([.github/CODEOWNERS](.github/CODEOWNERS)). The maintainer is the only
code owner today and merges release pull requests with the
administrator bypass, after the checks pass.

When a change adds a page, a layout feature or a build script, it adds
or extends the check that covers it in the same pull request: a
post-build check, `scripts/check-seo.py`, `scripts/contrast.py` or a
new script that `make build` runs. Show the check failing on the
problem it catches before the fix, and passing after.

## Licence

By contributing, you agree that your contribution is licensed under
Apache-2.0 OR MIT, the licences of this repository
([LICENSE-APACHE](LICENSE-APACHE), [LICENSE-MIT](LICENSE-MIT)).
