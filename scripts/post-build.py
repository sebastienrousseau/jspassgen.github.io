#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Finish the site that `ssg build` wrote, using the values in ssg.toml.

- Points og:url and the hreflang alternate at each page's own canonical
  URL (the layout's shared head cannot know it; ssg sets the canonical).
- Replaces the dev-server origin ssg leaves in some links with base_url.
- Points the logo and favicon at cloudcdn.pro, where every image the
  site shows is served from (the theme links /logo.svg), and adds
  cloudcdn.pro to the img-src of the layout's same-origin CSP meta tag,
  which would otherwise block those images.
- Writes one sitemap.xml for the whole site, dated by the last commit,
  so a rebuild of the same commit produces the same file.
- Writes llms.txt, and copies robots.txt, .well-known/ (and its
  security.txt to the root),
  static/ (site files such as a logo) and 404.html into the output.
- Fails the build unless ssg's own 10-pillar quality gate passed 10/10.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

CONFIG = tomllib.loads(Path("ssg.toml").read_text(encoding="utf-8"))
BASE = CONFIG["base_url"].rstrip("/")
OUT = Path(CONFIG["output_dir"])
SKIP_IN_SITEMAP = {"404", "offline", "thanks"}
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"\s*/?>')
LOGO = "https://cloudcdn.pro/jspassgen/v1/logos/jspassgen.svg"
IMG_SRC = re.compile(r"img-src 'self' data:(?=\s*;)")


def last_commit_date() -> str:
    date = os.environ.get("SITE_DATE")
    if date:
        return date
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs"],
        capture_output=True,
        text=True,
        check=False,
    )
    return out.stdout.strip() or "1970-01-01"


def source_date(page: Path) -> str:
    """Last commit date of the Markdown file a built page comes from."""
    rel = page.parent.relative_to(OUT)
    src = Path(CONFIG["content_dir"]) / (f"{rel}.md" if str(rel) != "." else "index.md")
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", str(src)],
        capture_output=True,
        text=True,
        check=False,
    )
    return out.stdout.strip() or last_commit_date()


def fix_page(page: Path) -> str | None:
    text = page.read_text(encoding="utf-8")
    for dev in ("http://127.0.0.1:8000", "http://localhost:8000"):
        text = text.replace(dev, BASE)
    text = text.replace('="/logo.svg"', f'="{LOGO}"')
    text = IMG_SRC.sub("img-src 'self' data: https://cloudcdn.pro", text)
    m = CANONICAL.search(text)
    url = m.group(1) if m else None
    if url:
        text = re.sub(
            r'(<meta property="og:url" content=")[^"]*(")', rf"\g<1>{url}\g<2>", text
        )
        text = re.sub(
            r'(<link rel="alternate" href=")[^"]*(" hreflang=)',
            rf"\g<1>{url}\g<2>",
            text,
        )
    # dateModified: the last commit to the page's source, next to the
    # datePublished the layout prints, so freshness is machine-readable.
    text = re.sub(
        r'("datePublished": "[^"]*")',
        rf'\1,\n            "dateModified": "{source_date(page)}"',
        text,
        count=1,
    )
    page.write_text(text, encoding="utf-8")
    return url


def title_of(page: Path) -> str:
    m = re.search(
        r"<title>(.*?)</title>", page.read_text(encoding="utf-8"), flags=re.DOTALL
    )
    return m.group(1).strip() if m else page.parent.name


SRI_TAG = re.compile(r'<(?:script|link)\b[^>]*\bintegrity="([^"]+)"[^>]*>')
SRI_REF = re.compile(r'\b(?:src|href)="(/[^"]+)"')


def sri_problem(tag: re.Match[str]) -> str | None:
    """Why one tag's integrity= does not match its file, or None."""
    ref = SRI_REF.search(tag.group(0))
    if not ref:
        return None
    algo, _, want = tag.group(1).partition("-")
    asset = OUT / ref.group(1).lstrip("/")
    if not asset.is_file():
        return f"{ref.group(1)} (missing)"
    got = base64.b64encode(hashlib.new(algo, asset.read_bytes()).digest()).decode()
    return None if got == want else f"{ref.group(1)} (hash differs)"


def check_sri() -> list[str]:
    """Each local <script>/<link> with integrity= must match its file."""
    bad = []
    for page in sorted(OUT.rglob("*.html")):
        for tag in SRI_TAG.finditer(page.read_text(encoding="utf-8")):
            problem = sri_problem(tag)
            if problem:
                bad.append(f"{page.relative_to(OUT)}: {problem}")
    return bad


def check_fragments() -> list[str]:
    """Every link to /page/#id on this site must land on an existing id."""
    ids = {}
    for page in OUT.rglob("index.html"):
        url = "/" + str(page.parent.relative_to(OUT)).replace(".", "") + "/"
        ids[url.replace("//", "/")] = set(
            re.findall(r'\bid="([^"]+)"', page.read_text(encoding="utf-8"))
        )
    bad = []
    for page in sorted(OUT.rglob("*.html")):
        for path, frag in re.findall(
            r'href="(/[^"#?]*)#([^"]+)"', page.read_text(encoding="utf-8")
        ):
            target = path if path.endswith("/") else path + "/"
            if frag not in ids.get(target, set()):
                bad.append(f"{page.relative_to(OUT)}: {path}#{frag}")
    return sorted(set(bad))


def sitemap_entries() -> list[tuple[str, str]]:
    """Fix every page; return (canonical URL, title) of the indexable ones."""
    entries = []
    for page in sorted(OUT.rglob("*.html")):
        url = fix_page(page)
        top = page.relative_to(OUT).parts[0]
        if url and top not in SKIP_IN_SITEMAP:
            entries.append((url, title_of(page)))
    return entries


def write_sitemap(entries: list[tuple[str, str]], date: str) -> None:
    urls = "".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{date}</lastmod>\n  </url>\n"
        for u, _ in entries
    )
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8",
    )


def copy_site_files(entries: list[tuple[str, str]]) -> None:
    shutil.copy2("robots.txt", OUT / "robots.txt")
    shutil.copytree(".well-known", OUT / ".well-known", dirs_exist_ok=True)
    # RFC 9116 allows the root copy; ssg writes an empty one.
    shutil.copy2(".well-known/security.txt", OUT / "security.txt")
    if Path("static").is_dir():
        shutil.copytree("static", OUT, dirs_exist_ok=True)
    # Workers static assets (not_found_handling "404-page") serve the root
    # /404.html for a missing path; every link in it is root-relative.
    if (OUT / "404" / "index.html").is_file():
        shutil.copy2(OUT / "404" / "index.html", OUT / "404.html")
    pages = "".join(f"- [{t}]({u})\n" for u, t in entries)
    (OUT / "llms.txt").write_text(
        f"# {CONFIG['site_name']}\n\n> {CONFIG['site_description']}\n\n## Pages\n\n{pages}",
        encoding="utf-8",
    )


def fail_on(problems: list[str], heading: str) -> None:
    if problems:
        print(f"{heading}:\n  " + "\n  ".join(problems), file=sys.stderr)
        sys.exit(1)


def check_quality_gate() -> None:
    report = json.loads((OUT / "quality-gate-report.json").read_text(encoding="utf-8"))
    # Every pillar must pass. ssg's SRI pillar (0.0.69 to 0.0.76) misreads an
    # apostrophe in an HTML comment in <head> as an opening quote, so
    # base.html keeps its head comments free of them.
    issues = [
        f"{name}: {issue}"
        for name, p in report["pillars"].items()
        for issue in p["issues"]
    ]
    if report["passed_pillars"] != report["total_pillars"] and not issues:
        issues = ["not every pillar passed"]
    fail_on(issues, "quality gate failed")
    print(
        f"quality gate: {report['passed_pillars']}/{report['total_pillars']} pillars, 0 issues"
    )


def main() -> None:
    date = last_commit_date()
    entries = sitemap_entries()
    write_sitemap(entries, date)
    copy_site_files(entries)
    print(f"post-build: {len(entries)} pages in sitemap.xml, dated {date}")
    fail_on(check_fragments(), "broken #fragment links")
    fail_on(check_sri(), "SRI check failed")
    check_quality_gate()


if __name__ == "__main__":
    main()
