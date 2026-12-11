#!/usr/bin/env python3
"""Site-wide SEO polish for built pages. Idempotent: safe to re-run any time,
and re-run it after any generator rewrites pages (hotel pages, comparisons, guides).

What it does, on every indexable page at the root, /hotels/ and /notes/:
  1. Link previews: adds og:image (the page's own first photo), og:type and a
     twitter:card when missing, so shared links show a photo.
  2. Breadcrumbs: adds BreadcrumbList structured data when missing
     (Home > Hotel Guides > hotel for /hotels/, Home > page elsewhere).
  3. Shorter titles: applies TITLE_OVERRIDES so titles are not cut off in Google.
     (Notes pages get their titles from tools/notes/*.py instead.)
Author structured data for the About page lives in ABOUT_LD below.

Usage: python3 tools/seo_polish.py
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://suiteswithkeith.com'
SUFFIX = ' | Suites With Keith'

TITLE_OVERRIDES = {
    'aman-venice-vs-orient-express-venice.html': 'Aman Venice vs Orient Express Venice: Honest Review (2026)',
    'crete.html': 'Crete Travel Guide: Where to Stay, Getting There & Pairings',
    'four-seasons-napa-valley-villas-residences.html': 'Four Seasons Napa Valley Villas: Best for Families & Groups',
    'getting-around-italy.html': 'Getting Around Italy in Luxury: Drivers, Helis, Boats & Trains',
    'grand-hotel-tremezzo-vs-il-sereno.html': 'Grand Hotel Tremezzo vs Il Sereno (Jumeirah Lake Como), 2026',
    'hotels/casa-monti-rome.html': 'Casa Monti Review, Rome: Hip Boutique Hotel for Couples (2026)',
    'hotels/como-alpina-dolomites.html': 'COMO Alpina Dolomites Review: The True Ski-In, Ski-Out (2026)',
    'hotels/four-seasons-kuda-huraa-maldives.html': 'Four Seasons Kuda Huraa Review, Maldives (North Malé Atoll)',
    'hotels/four-seasons-landaa-giraavaru-maldives.html': 'Four Seasons Landaa Giraavaru Review, Maldives (Baa Atoll)',
    'hotels/gardena-grodnerhof-ortisei.html': 'Gardena Grödnerhof Review: The Best Base in the Dolomites (2026)',
    'hotels/hassler-roma.html': 'Hotel Hassler Roma Review: Above the Spanish Steps (2026)',
    'hotels/hotel-de-la-ville-rome.html': 'Hotel de la Ville Rome Review: Rocco Forte, Spanish Steps (2026)',
    'hotels/rosewood-blue-palace-crete.html': 'Rosewood Blue Palace Crete: Opening Date & What to Expect (2027)',
    'il-sereno-vs-passalacqua.html': 'Il Sereno (Jumeirah Lake Como) vs Passalacqua: Honest Review',
    'il-sereno-vs-villa-d-este.html': "Il Sereno (Jumeirah Lake Como) vs Villa d'Este: Modern or Classic?",
    'il-sereno-vs-villa-serbelloni.html': 'Il Sereno vs Villa Serbelloni: Torno or Bellagio? (2026)',
    'italy-10-day-itinerary.html': 'The Perfect 10-Day Italy Itinerary: Rome, Florence & Venice',
    'italy-14-day-itinerary.html': '14-Day Italy Itinerary: Rome, Florence, Venice + Como or Dolomites',
    'italy-21-day-itinerary.html': 'The Perfect 21-Day Italy Itinerary: Lake Como to the Amalfi Coast',
    'lake-como-edition-vs-il-sereno.html': 'Lake Como EDITION vs Il Sereno (Jumeirah): Honest Review (2026)',
    'lake-como-pairing.html': 'Passalacqua + Il Sereno: Two Stays on Lake Como' + SUFFIX,
    'notes/london-new-hotels-2027-cambridge-house-admiralty-arch.html': 'New London Hotels 2027: Cambridge House & Admiralty Arch',
    'notes/rosewood-blue-palace-crete-first-rosewood-greece.html': "Rosewood Blue Palace Crete: Greece's First Rosewood (2027 Preview)",
    'orient-express-italy.html': 'La Dolce Vita Orient Express + Orient Express Rome & Venice',
    'orient-express-venice-vs-danieli-four-seasons.html': 'Orient Express Venice vs the Danieli: Honest Review (2026)',
    'rosewood-blue-palace-vs-four-seasons-astir-palace.html': 'Rosewood Blue Palace vs Four Seasons Astir Palace: Crete or Athens?',
    'rosewood-blue-palace-vs-one-and-only-aesthesis.html': 'Rosewood Blue Palace vs One&Only Aesthesis: Crete or Athens?',
    'villa-treville-vs-borgo-santandrea.html': 'Villa Treville vs Borgo Santandrea: Estate or Statement? (2026)',
}

ABOUT_LD = {
    '@context': 'https://schema.org', '@type': 'Person', '@id': SITE + '/about.html#keith',
    'name': 'Keith Pence', 'url': SITE + '/about.html', 'image': SITE + '/images/personal/keith-headshot.jpg',
    'jobTitle': 'Luxury travel advisor and hotel reviewer',
    'description': 'Founder of Suites With Keith. Reviews luxury hotels from firsthand stays and site visits across Greece, Italy, France, the UK and Napa & Sonoma, and plans trips as a Fora travel advisor.',
    'worksFor': {'@type': 'Organization', 'name': 'Suites With Keith', 'url': SITE + '/'},
    'affiliation': {'@type': 'Organization', 'name': 'Fora Travel', 'url': 'https://www.foratravel.com/'},
    'knowsAbout': ['Luxury hotels', 'Greek islands', 'Italy', 'Honeymoons', 'Napa Valley', 'Sonoma', 'Lake Como', 'Santorini', 'Dolomites', 'Paris', 'London'],
    'sameAs': ['https://instagram.com/suiteswithkeith', 'https://www.foratravel.com/advisor/keith-pence'],
}


def esc(s):
    return html.escape(s, quote=True)


def first_photo(s):
    for m in re.finditer(r'<(?:img|video)\b[^>]*?(?:src|poster)="(/images/[^"]+\.(?:jpe?g|png|webp))"', s):
        if os.path.exists(os.path.join(ROOT, m.group(1).lstrip('/'))):
            return m.group(1)
    m = re.search(r'url\(["\']?(/images/[^"\')]+\.(?:jpe?g|png|webp))', s)
    return m.group(1) if m else None


def polish(rel):
    path = os.path.join(ROOT, rel)
    s = open(path, encoding='utf-8').read()
    if 'noindex' in s or 'http-equiv="refresh"' in s or '<title>' not in s:
        return []
    done = []
    orig = s

    # 3. titles
    if rel in TITLE_OVERRIDES:
        new = esc(TITLE_OVERRIDES[rel])
        old = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
        if old != new:
            s = s.replace('<title>%s</title>' % old, '<title>%s</title>' % new, 1)
            s = s.replace('<meta property="og:title" content="%s">' % old, '<meta property="og:title" content="%s">' % new)
            s = re.sub(r'("@type":"(?:WebPage|Article)","name":")%s(")' % re.escape(html.unescape(old)), lambda m: m.group(1) + html.unescape(new) + m.group(2), s)
            done.append('title')

    title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1).strip())
    url = SITE + '/' + ('' if rel == 'index.html' else rel)
    head_end = s.index('</head>')
    adds = []

    # 1. link previews
    if 'property="og:image"' not in s[:head_end]:
        img = first_photo(s)
        if img:
            adds.append('<meta property="og:image" content="%s%s">' % (SITE, img))
            done.append('og:image')
    if 'property="og:type"' not in s[:head_end]:
        adds.append('<meta property="og:type" content="%s">' % ('website' if rel == 'index.html' else 'article'))
    if 'name="twitter:card"' not in s[:head_end] and ('property="og:image"' in s[:head_end] or any('og:image' in a for a in adds)):
        adds.append('<meta name="twitter:card" content="summary_large_image">')

    # 2. breadcrumbs
    if rel != 'index.html' and 'BreadcrumbList' not in s:
        name = title[:-len(SUFFIX)] if title.endswith(SUFFIX) else title
        items = [('Home', SITE + '/')]
        if rel.startswith('hotels/'):
            items.append(('Hotel Guides', SITE + '/hotel-guides.html'))
        items.append((name, url))
        bc = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}
        adds.append('<script type="application/ld+json">%s</script>' % json.dumps(bc, ensure_ascii=False, separators=(',', ':')))
        done.append('breadcrumbs')

    # author info on About
    if rel == 'about.html' and '"@type":"Person"' not in s:
        adds.append('<script type="application/ld+json">%s</script>' % json.dumps(ABOUT_LD, ensure_ascii=False, separators=(',', ':')))
        done.append('author')

    if adds:
        s = s[:head_end] + ''.join(adds) + s[head_end:]
    if s != orig:
        open(path, 'w', encoding='utf-8').write(s)
    return done


def main():
    files = sorted(glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'hotels', '*.html')) + glob.glob(os.path.join(ROOT, 'notes', '*.html')))
    tally = {}
    for f in files:
        rel = os.path.relpath(f, ROOT)
        if rel in ('404.html', 'guide_template.html'):
            continue
        for d in polish(rel):
            tally[d] = tally.get(d, 0) + 1
    print(tally)


if __name__ == '__main__':
    main()
