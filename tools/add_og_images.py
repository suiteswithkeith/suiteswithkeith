#!/usr/bin/env python3
"""Give every served page a link-preview photo.

Pages without og:image make WhatsApp, iMessage, Slack and Google fall back to
the site icon, so a shared link shows the SWK monogram instead of the hotel.
For each page missing og:image this inserts og:image, twitter:card
(summary_large_image) and twitter:image, picking the photo in this order:

  1. the page's preloaded hero image (<link rel="preload" as="image">)
  2. the first photo in the page body under /images/ (not logos or SVGs)
  3. DEFAULT_IMAGE

Pages that already have og:image are left alone. Safe to re-run after any
build:  python3 tools/add_og_images.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://suiteswithkeith.com'
DEFAULT_IMAGE = '/images/og-default.jpg'  # branded card for photo-less pages
SKIP_DIRS = {'phase1', 'tools', 'blueprint', 'node_modules', 'workers', '.git'}
SKIP_FILES = {'guide_template.html', '404.html', 'style-guide.html'}

PRELOAD = re.compile(r'<link[^>]*rel="preload"[^>]*as="image"[^>]*href="([^"]+)"|'
                     r'<link[^>]*as="image"[^>]*rel="preload"[^>]*href="([^"]+)"|'
                     r'<link[^>]*rel="preload"[^>]*href="([^"]+)"[^>]*as="image"')
IMG = re.compile(r'<img[^>]*?\ssrc="([^"]+\.(?:jpe?g|png|webp))"', re.I)
TWITTER_CARD = re.compile(r'<meta name="twitter:card" content="[^"]*"\s*/?>')


def absolute(url, page):
    if url.startswith('http'):
        return url
    if url.startswith('/'):
        return SITE + url
    rel = (page.parent / url).resolve().relative_to(ROOT)
    return SITE + '/' + rel.as_posix()


def pick_image(html, page):
    m = PRELOAD.search(html)
    if m:
        return next(g for g in m.groups() if g)
    body = html.split('<body', 1)[-1]
    for src in IMG.findall(body):
        if '/logos/' in src or 'favicon' in src:
            continue
        if '/images/' in src or src.startswith('images/') or src.startswith('../images/'):
            return src
    return DEFAULT_IMAGE


def main():
    changed = 0
    for page in sorted(ROOT.rglob('*.html')):
        rel = page.relative_to(ROOT)
        if rel.parts[0] in SKIP_DIRS or rel.name in SKIP_FILES:
            continue
        html = page.read_text(encoding='utf-8')
        if 'og:image' in html or '</head>' not in html:
            continue
        img = absolute(pick_image(html, page), page)
        tags = ('<meta property="og:image" content="%s">'
                '<meta name="twitter:card" content="summary_large_image">'
                '<meta name="twitter:image" content="%s">') % (img, img)
        html = TWITTER_CARD.sub('', html)
        anchor = re.search(r'<meta property="og:description"[^>]*>|<meta property="og:title"[^>]*>', html)
        if anchor:
            html = html[:anchor.end()] + tags + html[anchor.end():]
        else:
            html = html.replace('</head>', tags + '</head>', 1)
        page.write_text(html, encoding='utf-8')
        changed += 1
        if '-v' in sys.argv:
            print(rel, '->', img)
    print('added og:image to %d pages' % changed)


if __name__ == '__main__':
    main()
