#!/usr/bin/env python3
"""Pre-deploy check for the ReAlto Partners static site (realto-partners/).

Fails the deploy, before anything is uploaded, if:
  - a required file is missing or empty (index.html, .htaccess, styles, script),
  - an HTML page links to a local page, image, CSS or JS file that does not exist,
  - a page has no <title> or not exactly one <h1>.
Run locally with:  python3 .github/scripts/check_realto_site.py
"""
import pathlib, re, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

SITE = pathlib.Path(__file__).resolve().parents[2] / "realto-partners"
REQUIRED = ["index.html", ".htaccess", "404.html", "assets/css/styles.css", "assets/js/main.js", "robots.txt", "sitemap.xml"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.h1, self.title = [], 0, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.title = True
        for key in ("href", "src", "poster"):
            if a.get(key):
                self.refs.append(a[key])
        for key in ("srcset", "data-lb-src", "data-anim", "data-anim-sm"):
            for part in (a.get(key) or "").split(","):
                if part.strip():
                    self.refs.append(part.strip().split()[0])


def main():
    errors = []
    for rel in REQUIRED:
        p = SITE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    pages = sorted(SITE.glob("*.html"))
    for page in pages:
        parser = Page()
        parser.feed(page.read_text(encoding="utf-8"))
        if not parser.title:
            errors.append(f"{page.name}: no <title>")
        if parser.h1 != 1 and page.name != "404.html":
            errors.append(f"{page.name}: {parser.h1} <h1> tags (expected 1)")
        for ref in parser.refs:
            u = urlsplit(ref)
            if u.scheme or ref.startswith(("#", "//", "mailto:", "tel:", "data:", "javascript:")):
                continue
            path = unquote(u.path)
            if not path:
                continue
            target = (SITE / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{page.name}: broken link -> {ref}")
    if errors:
        print("Site check FAILED, nothing was deployed:")
        for e in sorted(set(errors)):
            print("  -", e)
        sys.exit(1)
    print(f"Site check passed: {len(pages)} pages, all local links and images found.")


if __name__ == "__main__":
    main()
