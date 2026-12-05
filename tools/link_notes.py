#!/usr/bin/env python3
"""List /notes/ pages in the sitemap. Guide-page links are OFF: Keith wants these pages live for
search but not linked from the rest of the site (Dec 5 2026). Set GUIDE_LINKS = True to add the
'Read my trip report' links back. Idempotent. Usage: python3 tools/link_notes.py"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from notes_content import PAGES

GUIDE_LINKS = False
N = '/notes/%s.html'
LINKS = {
    'napa-sonoma.html': [('napa-sonoma-luxury-hotels-ranked-trip-report', 'Read my Napa &amp; Sonoma trip report: all nine, ranked')],
    'santorini-hotels-ranked.html': [('santorini-luxury-hotels-ranked-trip-report', 'Read my Santorini trip report: who I&rsquo;d send where'),
                                     ('best-luxury-hotels-greece-top-10', 'My 10 favorite hotels in Greece'),
                                     ('greek-islands-trip-report-what-i-learned', 'What a month in the Cyclades taught me')],
    'amalfi-coast.html': [('amalfi-coast-luxury-hotels-ranked-trip-report', 'Read my Amalfi Coast trip report: six hotels, ranked'),
                          ('hotel-santa-caterina-amalfi-review-trip-report', 'My Santa Caterina stay')],
    'dolomites.html': [('dolomites-luxury-hotels-ranked-trip-report', 'Read my Dolomites trip report: five hotels, ranked'),
                       ('forestis-dolomites-review-trip-report', 'My Forestis stay')],
    'lake-como.html': [('il-sereno-lake-como-review-trip-report', 'Read my Il Sereno stay report'),
                       ('lake-como-edition-review-trip-report', 'My EDITION stay report')],
    'tuscany.html': [('castelfalfi-tuscany-review-trip-report', 'Read my Castelfalfi stay report: who it&rsquo;s for')],
    'florence.html': [('borgo-pignano-florence-review-trip-report', 'Read my Borgo Pignano Florence stay report')],
}
for f, links in LINKS.items():
    p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read()
    s = re.sub(r'<p class="body-2 nt-links"[^>]*>.*?</p>', '', s, flags=re.S)
    a = ' &nbsp;&middot;&nbsp; '.join('<a href="%s" style="color:var(--brass);">%s%s</a>' % (N % slug, label, ' &rarr;' if i == 0 else '') for i, (slug, label) in enumerate(links))
    block = '<p class="body-2 nt-links" style="margin-top:16px; max-width:58ch;">%s</p>' % a
    i = s.index('intro-grid'); m = re.compile(r'<p class="deck"[^>]*>.*?</p>', re.S).search(s, i)
    assert m, f
    if GUIDE_LINKS:
        s = s[:m.end()] + block + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s); print('linked', f)

p = os.path.join(ROOT, 'sitemap.xml'); s = open(p, encoding='utf-8').read(); add = ''
for pg in PAGES:
    loc = 'https://suiteswithkeith.com/notes/%s.html' % pg['slug']
    if loc not in s:
        add += '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n' % (loc, pg['date'])
open(p, 'w', encoding='utf-8').write(s.replace('</urlset>', add + '</urlset>')); print('sitemap +%d' % add.count('<url>'))
