<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# jspassgen.com Website Runbook

Domain: jspassgen.com · Repository: sebastienrousseau/jspassgen.github.io · Worker: jspassgen
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. Output
directory: `public`. Security contact:
`https://github.com/sebastienrousseau/jspassgen/security/advisories/new`
(then `mailto:sebastienrousseau@users.noreply.github.com`). Policy:
<https://github.com/sebastienrousseau/jspassgen/security/policy>.
Retired paths: none on jspassgen.com. The reference documentation lives
at docs.jspassgen.com (the `jspassgen-docs` Worker, from the jspassgen
repository); doc.jspassgen.com only 301s there, a zone rule.

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `jspassgen` is now `jspassgen-site` and `jspassgen-preview` is now
  `jspassgen-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route jspassgen.com/*
  (`wrangler.jsonc`: `jspassgen-preview` on workers.dev, `env.production`
  `jspassgen` with route `jspassgen.com/*`, zone_name `jspassgen.com`;
  the library's Workers are `jspassgen-docs` and `jspassgen-docs-preview`,
  so the names do not clash; 2026-12-08 `npx wrangler@4.168.0 deploy
  --dry-run` passes for both environments).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (`wrangler.jsonc`; `worker/notFound.js` answers `/404` and `/404/`
  with status 404; 2026-12-08 on the preview both answer 404).
- [x] Deploy workflow: preview on pull requests, production from main
  (`.github/workflows/deploy-cloudflare.yml`: dry run on pull requests,
  preview on `feat/**` pushes, production on `main`).
- [x] Deploy token created by the owner and stored as a secret
  (2026-12-08: the `feat/v0.0.25` pushes deployed `jspassgen-preview`
  with CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID; values never
  read. `gh secret list` could not run: gh was unavailable).
- [x] GitHub Pages deleted after the first Worker release (2026-12-08,
  `gh api -X DELETE repos/sebastienrousseau/jspassgen.github.io/pages`,
  at the owner's request). Before: Pages `built`, custom domain
  jspassgen.com, never served it (the apex and www resolve to
  Cloudflare). After: the Pages API answers 404, and `/`, `/about/`
  and www answer from Cloudflare with `softwareVersion` 0.0.25.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08 `dig +dnssec jspassgen.com @1.1.1.1`: flags `qr rd ra`,
  no `ad`).
- [ ] Apex and www proxied; verification records DNS-only. Pending: owner
  zone script (apex and www resolve to Cloudflare addresses
  104.21.65.238 and 172.67.152.247; the record types and proxy flags
  need the API; two google-site-verification TXT records are DNS-only
  by nature).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08 `dig`:
  `v=spf1 -all`; `_dmarc` `p=reject; sp=reject`; MX `0 .`;
  `*._domainkey` `v=DKIM1; p=`).
- [x] CAA (2026-12-08 `dig CAA jspassgen.com`: letsencrypt.org,
  pki.goog, ssl.com, digicert.com, comodoca.com, issue and issuewild).
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (`http://jspassgen.com/` answers 301 to
  https; the other settings need the API).
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner zone script (2026-12-08 the apex sends
  `max-age=31536000; includeSubDomains; preload`; preload list
  submission not checked).
- [x] Redirect 1: retired paths, ordered first. Not applicable: the site
  has no retired paths. The doc.jspassgen.com rule stays first (2026-12-08
  `https://doc.jspassgen.com/foo/?q=1` answers 301 to
  `https://docs.jspassgen.com/foo/?q=1`; `http://doc.jspassgen.com/`
  answers 301 to `https://docs.jspassgen.com/`).
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08 `https://www.jspassgen.com/about/?q=1` answers 301
  to `https://jspassgen.com/about/?q=1`; `http://www` takes two hops).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08 `/about/index.html` answers 200 from Pages; the Worker
  answers 307).
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307; the zone rule makes it one 301).
- [ ] Security headers rule, CSP covering every third-party host. Pending:
  owner zone script (2026-12-08 the apex sends nosniff, Referrer-Policy,
  Permissions-Policy and X-Frame-Options DENY; the CSP with per-page
  script hashes comes from ssg's `_headers`, which Workers static assets
  apply; images come from cloudcdn.pro, which `img-src` allows).
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [x] security.txt: Contact
  https://github.com/sebastienrousseau/jspassgen/security/advisories/new,
  Policy https://github.com/sebastienrousseau/jspassgen/security/policy,
  Expires 2027-11-30 (`.well-known/security.txt`, copied to the output
  and to the root `security.txt` by post-build.py; both 200 on the
  preview). The second Contact is
  `mailto:sebastienrousseau@users.noreply.github.com`.

## 3. Build
- [x] ssg at the latest release, pinned in mise (2026-12-08
  `https://github.com/sebastienrousseau/static-site-generator/releases/latest`
  redirects to v0.0.77; `mise.toml` pins `cargo:ssg` 0.0.77; CI checks
  the archive SHA-256 4e2633b0...5452, matched against the release
  asset).
- [x] Post-build script idempotent; drops unpublished outputs
  (`scripts/prune-output.py` and `scripts/og_images.py`: a second run
  leaves the tree hash unchanged; drops nested sitemap/feed copies,
  news-sitemap.xml, CNAME, ssg build caches, `/404/`, the self-hosted
  logo and `/images/`; ai-plugin.json and mcp.json are off in
  `ssg.toml`).
- [x] No development host in the output (`scripts/check-seo.py` in
  `make build`: 0 problems).

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (`scripts/check-seo.py`: 0 problems, 2026-12-08).
- [x] Titles <= 60, descriptions 110 to 160, unique (2026-12-08 scan of
  the 14 built pages; five titles and ten descriptions brought into
  range).
- [x] One h1 per page (same scan).
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (404.html carries `noindex, follow`; the sitemap lists 14 pages, no
  404; the site has no thank-you page and no retired path).
- [x] JSON-LD valid (`ssg audit` jsonld gate OK).
- [x] llms.txt (written by post-build.py from the sitemap entries).
- [ ] Every external link 200; forms post to real endpoints. 2026-12-08:
  21 distinct external links; 17 answer 200, the terms page's MIT link
  was moved to its 200 URL, and the footer links docs.jspassgen.com
  directly (its `docs_url` front-matter key). Remaining: npmjs.com
  answers 403 to scripts (bot protection) and GitHub's `issues/new/choose` 302 to sign
  in when signed out, both fine in a browser. The site has no form.
- [ ] Image alt, width and height; social cards. The logo has alt, width
  and height and comes from cloudcdn.pro; every page's Open Graph card
  is the 1200x630 jspassgen card on cloudcdn.pro. Pending: per-page
  cards (`make og-cards`) are uploaded to cloudcdn.pro
  `jspassgen/v1/og/`, then their slugs are added to `ON_CDN` in
  `scripts/og_images.py`.

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Pending: owner (two google-site-verification TXT records exist).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release
- [ ] feat/v<next> pull request, preview checked, merged by the owner.
  PR #10 (feat/v0.0.25). Preview checked 2026-12-08 on
  jspassgen-preview.team-rousseau-account.workers.dev: `/` 200,
  `/no-such-page` 404 with the site's 404 page, `/404` and `/404/` 404,
  every sitemap URL 200, `/about` and `/about/index.html` 307 to
  `/about/`, `/logo.svg`, `/images/screenshot.png`, `/CNAME`,
  `/.ssg-plugin-cache.json`, `ai-plugin.json` and `mcp.json` 404, no
  development host, logo and Open Graph image from cloudcdn.pro, CSP
  from `_headers`. The owner merged PR #10 on 2026-12-08 (squash
  06a18e8), and `main` deployed the `jspassgen` Worker (Deploy
  Cloudflare run 48137770514, success). The 0.0.25 iteration continued
  in PR #11 (feat/v0.0.25), which moved the site's facts to jspassgen
  0.0.25; the owner merged it on 2026-12-08 (5367b9f), `main` deployed
  the Worker (Deploy Cloudflare run 48171818802, success), and the
  signed tag v0.0.25 released jspassgen.com 0.0.25 (Release run
  48174297965, success). The 0.0.26 iteration is in PR #12
  (feat/v0.0.26), which moves the site's facts to jspassgen 0.0.26.
  Pending: merge of PR #12 on 2026-12-10, after every other suite
  member ships 0.0.26.

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending.

## Log
- 2026-12-08: migration to Workers static assets prepared on
  feat/v0.0.25; zone checks above read with curl and dig; the jspassgen
  Worker names checked against the library's `wrangler.jsonc`.
- 2026-12-08: PR #10 merged (06a18e8). `curl https://jspassgen.com/`
  answers 200 from Cloudflare, still naming jspassgen 0.0.24; PR #11
  moves the facts to 0.0.25.
- 2026-12-08: PR #11 merged (5367b9f) and jspassgen.com 0.0.25
  released. `curl https://jspassgen.com/` answers 200 from Cloudflare
  with `softwareVersion` 0.0.25 and "0.0.25 on npm".
