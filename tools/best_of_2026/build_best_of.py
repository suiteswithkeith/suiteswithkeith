"""Build best-of-2026.html for suiteswithkeith.com.

Takes the site chrome (fonts, analytics, nav, inquiry form, footer, scripts) from an
existing editorial page so the new page matches the live site, and fills the article
from awards.py. Usage: python3 build_best_of.py <repo_root>
"""
import html, json, os, re, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from awards import AWARDS, GROUPS

ROOT = sys.argv[1]
TEMPLATE = os.path.join(ROOT, "notes/london-luxury-hotels-trip-report.html")
OUT = os.path.join(ROOT, "best-of-2026.html")
SITE = "https://suiteswithkeith.com"
URL = SITE + "/best-of-2026.html"
TITLE = "The Best Hotels of 2026: Suites With Keith Awards"
DESC = ("My 2026 hotel awards, from more than 150 hotels I stayed at or toured this year: "
        "the best overall, the best in Italy, Greece, London and Paris, and the stays I can't stop talking about.")
OG_IMAGE = "/images/hotels/airelles-versailles-le-grand-controle/keith-hall-of-mirrors.jpg"
PUBLISHED = "2026-12-09"

t = open(TEMPLATE, encoding="utf-8").read()

def between(s, a, b, start=0):
    i = s.index(a, start)
    j = s.index(b, i)
    return s[i:j]

fonts = re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?display=swap">', t, re.S).group(0)
gtag = re.search(r'<script async src="https://www.googletagmanager.com.*?</script><script>.*?</script>', t, re.S).group(0)
css = re.search(r'<link rel="stylesheet" href="/assets/_slug_[^"]+\.css">', t).group(0)
nav = between(t, '<nav class="nav" id="nav">', '</nav>') + '</nav>'
tail = t[t.index('<section class="section inquire'):]
tail = tail.replace('value="London trip report inquiry"', 'value="Best of 2026 inquiry"')
tail = tail.replace('value="notes/london-luxury-hotels-trip-report"', 'value="best-of-2026"')
tail = tail.replace('data-gtag-label="notes_inquiry_send" data-gtag-location="notes"',
                    'data-gtag-label="best_of_inquiry_send" data-gtag-location="best_of_2026"')
assert 'Best of 2026 inquiry' in tail and 'value="best-of-2026"' in tail

def size(src):
    w, h = Image.open(os.path.join(ROOT, src.lstrip("/"))).size
    return w, h

def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))

# ---------- schema ----------
item_list = {
    "@context": "https://schema.org", "@type": "ItemList",
    "name": "Suites With Keith Best of 2026 Hotel Awards",
    "description": DESC, "numberOfItems": len(AWARDS),
    "itemListElement": [
        {"@type": "ListItem", "position": i + 1,
         "name": f"{plain(a['award'])}: {plain(a['hotel'])}",
         "url": SITE + a["review"]}
        for i, a in enumerate(AWARDS)],
}
article = {
    "@context": "https://schema.org", "@type": "BlogPosting",
    "headline": "The Best Hotels of 2026", "description": DESC,
    "datePublished": PUBLISHED, "dateModified": PUBLISHED,
    "image": SITE + OG_IMAGE,
    "author": {"@type": "Person", "name": "Keith Pence", "url": SITE + "/about.html"},
    "publisher": {"@type": "Organization", "name": "Suites With Keith", "url": SITE + "/"},
    "mainEntityOfPage": URL,
}

STYLE = """
.bo-hero{background:var(--shadow-band);color:var(--text-on-dark);padding:96px 0 80px}
.bo-hero .eyebrow{color:var(--brass-light)}
.bo-hero h1{font-family:var(--display);font-weight:400;font-size:var(--text-display-xl);line-height:1.02;margin:22px 0 0;max-width:14ch}
.bo-hero h1 em{font-style:italic}
.bo-hero .sub{font-size:1.2rem;line-height:1.65;color:var(--muted-on-dark);margin:28px 0 0;max-width:52ch}
.bo-by{margin-top:22px;font-family:var(--stamp);font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted-on-dark)}
.bo-stats{display:flex;flex-wrap:wrap;gap:16px 44px;margin-top:48px;padding-top:24px;border-top:1px solid var(--hairline-on-dark);font-family:var(--stamp);font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted-on-dark)}
.bo-stats b{font-weight:400;color:var(--brass-light)}
.bo-hero-grid{display:grid;grid-template-columns:7fr 5fr;gap:64px;align-items:center}
.bo-hero-media{margin:0}
.bo-hero-media img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 45%}
.bo-hero-media figcaption{font-family:var(--stamp);font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted-on-dark);margin-top:12px}
.bo-intro{max-width:720px}
.bo-intro p{font-size:1.15rem;line-height:1.75;margin:0 0 1.1em;color:var(--ink)}
.bo-index{margin-top:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:0 40px;border-top:1px solid var(--hairline)}
.bo-index h2{font-family:var(--stamp);font-weight:400;font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin:22px 0 10px}
.bo-index ol{list-style:none;margin:0;padding:0}
.bo-index li{border-bottom:1px solid var(--hairline)}
.bo-index a{display:flex;gap:12px;align-items:baseline;padding:10px 0;text-decoration:none;color:var(--ink)}
.bo-index a:hover .bo-ix-h{color:var(--brass)}
.bo-ix-n{font-family:var(--stamp);font-size:13px;color:var(--ash-light);min-width:22px}
.bo-ix-a{display:block;font-family:var(--stamp);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--ash)}
.bo-ix-h{display:block;font-family:var(--display);font-size:1.15rem;line-height:1.25}
.bo-group-head{max-width:720px;margin-bottom:8px}
.bo-group-head h2{font-family:var(--display);font-weight:400;font-size:clamp(2.2rem,4.4vw,3.2rem);line-height:1.04;margin:16px 0 0}
.bo-group-head p{font-size:1.1rem;line-height:1.65;color:var(--ash);margin:14px 0 0}
.bo-award{display:grid;grid-template-columns:5fr 6fr;gap:64px;align-items:center;padding:64px 0;border-bottom:1px solid var(--hairline);scroll-margin-top:80px}
.bo-award:last-child{border-bottom:none}
.bo-award.flip .bo-media{order:2}
.bo-media{margin:0}
.bo-media img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.bo-media figcaption{font-size:.85rem;color:var(--ash);margin-top:10px}
.bo-meta{display:flex;gap:16px;align-items:baseline;font-family:var(--stamp);font-size:13px;letter-spacing:.2em;text-transform:uppercase}
.bo-no{color:var(--ash-light)}
.bo-label{color:var(--brass)}
.bo-award h3{font-family:var(--display);font-weight:400;font-size:clamp(2rem,3.6vw,2.8rem);line-height:1.05;margin:16px 0 0}
.bo-award h3 .bo-h-award{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.bo-loc{font-family:var(--stamp);font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--ash);margin:10px 0 0}
.bo-verdict{margin-top:22px;border-left:2px solid var(--brass);padding-left:20px}
.bo-verdict p{font-size:1.1rem;line-height:1.72;margin:0 0 .9em;color:var(--ink)}
.bo-verdict p:last-child{margin-bottom:0}
.bo-links{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:24px}
.bo-links a{font-family:var(--stamp);font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass);text-decoration:none}
.bo-links a:hover{color:var(--ink)}
.bo-close{max-width:720px}
.bo-close p{font-size:1.12rem;line-height:1.75;margin:0 0 1.1em}
.bo-close a{color:var(--brass)}
@media(max-width:900px){
 .bo-hero{padding:0 0 56px}
 .bo-hero-grid{grid-template-columns:1fr;gap:36px}
 .bo-hero-media{order:-1;margin:0 calc(50% - 50vw)}
 .bo-hero-media img{aspect-ratio:4/5;max-height:82vh}
 .bo-hero-media figcaption{padding:0 20px}
 .bo-index{grid-template-columns:1fr}
 .bo-award{grid-template-columns:1fr;gap:28px;padding:48px 0}
 .bo-award.flip .bo-media{order:0}
 .bo-media img{aspect-ratio:4/5;max-height:78vh}
}
"""

# ---------- body ----------
num = {id(a): i + 1 for i, a in enumerate(AWARDS)}

index_cols = []
for key, eyebrow, title, _ in GROUPS:
    items = "".join(
        f'<li><a href="#{a["slug"]}"><span class="bo-ix-n">{num[id(a)]:02d}</span>'
        f'<span><span class="bo-ix-a">{a["award"]}</span><span class="bo-ix-h">{a["hotel"]}</span></span></a></li>'
        for a in AWARDS if a["group"] == key)
    index_cols.append(f'<div><h2>{eyebrow}: {plain(title)}</h2><ol>{items}</ol></div>')

sections = []
for gi, (key, eyebrow, title, lede) in enumerate(GROUPS):
    rows = []
    for k, a in enumerate([a for a in AWARDS if a["group"] == key]):
        w, h = size(a["img"])
        n = num[id(a)]
        verdict = "".join(f"<p>{p}</p>" for p in a["verdict"])
        gurl, glabel = a["guide"]
        rows.append(f'''
<article class="bo-award{' flip' if k % 2 else ''}" id="{a["slug"]}">
  <figure class="bo-media">
    <img src="{a["img"]}" alt="{html.escape(a["alt"], quote=True)}" width="{w}" height="{h}" loading="{'eager' if n == 1 else 'lazy'}" decoding="async">
    <figcaption>{a["cap"]}</figcaption>
  </figure>
  <div class="bo-text">
    <div class="bo-meta"><span class="bo-no">No. {n:02d}</span><span class="bo-label">{a["award"]}</span></div>
    <h3><span class="bo-h-award">{a["award"]}: </span>{a["hotel"]}</h3>
    <p class="bo-loc">{a["loc"]}</p>
    <div class="bo-verdict">{verdict}</div>
    <div class="bo-links"><a href="{a["review"]}">Read my review &rarr;</a><a href="{gurl}">{glabel} &rarr;</a></div>
  </div>
</article>''')
    panel = " section--panel" if gi == 1 else ""
    sections.append(f'''
<section class="section{panel}" id="{key}">
  <div class="container">
    <div class="bo-group-head"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p>{lede}</p></div>
    {"".join(rows)}
  </div>
</section>''')

head = f'''<!DOCTYPE html><html lang="en"> <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{TITLE}</title><meta name="description" content="{html.escape(DESC, quote=True)}"><link rel="canonical" href="{URL}"><meta property="og:url" content="{URL}"><meta property="og:type" content="article"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{html.escape(DESC, quote=True)}"><meta property="og:image" content="{SITE + OG_IMAGE}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">{fonts}{gtag}<script type="application/ld+json">{json.dumps(article, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(item_list, ensure_ascii=False)}</script>{css}
<style>{STYLE}</style></head> <body> '''

hero = f'''
<header class="bo-hero on-shadow">
  <div class="container bo-hero-grid">
    <div class="bo-hero-text">
    <p class="eyebrow">Suites With Keith &middot; The 2026 awards</p>
    <h1>The best hotels <em>of 2026</em></h1>
    <p class="sub">More than 150 hotels this year. These are the ones I&rsquo;d fly back for, and the few that caught me completely off guard.</p>
    <p class="bo-by">By Keith Pence &middot; December 2026</p>
    <div class="bo-stats"><span><b>150+</b> hotels seen</span><span><b>{len(AWARDS)}</b> awards</span><span><b>One</b> award per hotel</span></div>
    </div>
    <figure class="bo-hero-media">
      <img src="/images/hotels/airelles-versailles-le-grand-controle/keith-hall-of-mirrors.jpg" alt="Keith Pence in the Hall of Mirrors at the Palace of Versailles" width="1066" height="1600" loading="eager" fetchpriority="high" decoding="async">
      <figcaption>The Hall of Mirrors, after hours with Le Grand Contr&ocirc;le</figcaption>
    </figure>
  </div>
</header>
<section class="section" id="intro">
  <div class="container">
    <div class="bo-intro">
      <p>This year I saw more than 150 hotels, across Greece, Italy, London, Paris and at home in wine country. Some I slept in, some I walked room by room with the teams who run them, and every pick on this page is a hotel I personally stayed at or toured.</p>
      <p>I gave myself one rule: one award per hotel. That made some of these much harder than I expected, and it means a few of my favorites are here for something more specific than &ldquo;best.&rdquo; The full review for each one is a click away.</p>
    </div>
    <nav class="bo-index" aria-label="The awards">{"".join(index_cols)}</nav>
  </div>
</section>'''

closing = '''
<section class="section">
  <div class="container">
    <div class="bo-close">
      <span class="eyebrow">Keep reading</span>
      <p style="margin-top:16px;">Every hotel here sits inside a bigger guide. Start with <a href="/rankings.html">my rankings</a>, <a href="/italy.html">where I&rsquo;d stay in Italy</a>, <a href="/greece-collection.html">the Greece Collection</a> or <a href="/the-fifteen.html">The Fifteen</a>, my honeymoon shortlist.</p>
    </div>
  </div>
</section>'''

page = head + nav + hero + "".join(sections) + closing + " " + tail
open(OUT, "w", encoding="utf-8").write(page)
print("wrote", OUT, len(page), "bytes,", len(AWARDS), "awards")
