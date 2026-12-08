# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build serve og-cards screenshot theme-sync clean help

all: build

help:
	@echo "make build  - build the site into public/ and run every check"
	@echo "make serve  - build, then serve public/ on http://127.0.0.1:8000"
	@echo "make og-cards - render each page's social card into _build/og/ for cloudcdn.pro"
	@echo "make screenshot - render static/images/screenshot.png from the build"
	@echo "make theme-sync THEME_DIR=<ssg-themes>/themes/jspassgen-site - copy _layouts/ from the theme"
	@echo "make clean  - remove build output"

# contrast.py gates the colour tokens (WCAG AAA text, 3:1 UI); ssg's own
# quality gate runs inside post-build.py; `ssg audit` then checks
# the final files (WCAG, JSON-LD, CSP/SRI, links, metadata, feeds...).
build:
	rm -rf public
	python3 scripts/contrast.py
	ssg build -f ssg.toml -q
	python3 scripts/anchor_headings.py public
	python3 scripts/post-build.py
	python3 scripts/og_images.py
	python3 scripts/prune-output.py public
	ssg audit -o public -f ssg.toml --skip-network
	python3 scripts/check-seo.py public https://jspassgen.com

serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory public

# The cards are not published with the site: every image comes from
# cloudcdn.pro. Upload _build/og/<slug>.png to jspassgen/v1/og/ there,
# then add the slug to ON_CDN in scripts/og_images.py.
og-cards: build
	python3 scripts/og_images.py --render _build/og

screenshot: build
	scripts/screenshot.sh

# The layouts come from themes/jspassgen-site in ssg-themes.github.io.
# Copy them over _layouts/ and show what changed; CI runs the same
# target against the commit pinned in quality-gate.yml.
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	rm -rf public _build .cache
