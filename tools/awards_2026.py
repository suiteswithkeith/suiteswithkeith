#!/usr/bin/env python3
"""Build awards-2026.html, Keith's 2026 hotel awards, on the top-hotel-pools.html frame.

Every quote is Keith's own wording from his reviews and trip notes.

    python3 tools/awards_2026.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRAME = (ROOT / "top-hotel-pools.html").read_text()
CID = "data-astro-cid-wr4xsmhc"
SLUG = "awards-2026"
URL = f"https://suiteswithkeith.com/{SLUG}.html"
TITLE = "The 2026 Suites With Keith Awards"
DESC = ("Keith Pence's 2026 hotel awards: 15 category winners from a year of stays and site visits "
        "in Greece, Italy, Paris, London and Napa, from Hotel of the Year to the best sheets and the best coffee.")

# (category, hotel, place, visit, hotel page, image, w, h, quote, note)
AWARDS = [
    ("Hotel of the Year", "Airelles Palladio", "Venice, Italy", "Toured October 2026",
     "/hotels/airelles-palladio-venice.html", "/images/hotels/airelles-palladio-venice/garden-pool.jpg", 1600, 1200,
     "The most spectacular hotel I toured in Venice, and one of the most beautiful properties I have ever seen.",
     "My number one hotel in Italy, and the best family hotel in Venice too."),
    ("Stay of the Year", "Canaves Epitome", "Santorini, Greece", "Stayed June 2026",
     "/hotels/canaves-epitome-santorini.html", "/images/hotels/canaves-epitome/pool-terrace-sunset.jpg", 1600, 1066,
     "My favorite hotel across nine islands in the Cyclades, and perhaps one of the top three stays of my entire life.",
     "The best sunset in Greece, and Omnia was the best hotel restaurant I ate at across the entire trip."),
    ("Best Sheets", "Il Sereno", "Lake Como, Italy &middot; now Jumeirah", "Stayed October 2026",
     "/hotels/il-sereno-lake-como.html", "/images/proposals/lake-como/il-sereno/pool-deck-film.jpg", 1279, 1600,
     "One thing I can&rsquo;t stop thinking about: the sheets. The softest I&rsquo;ve ever slept on.",
     "I stayed in October and couldn&rsquo;t find a single fault."),
    ("Best in Wine Country", "Meadowood", "Napa Valley, California", "Stayed",
     "/hotels/meadowood-napa-valley.html", "/images/napa/meadowood-1.jpg", 1360, 904,
     "Service at Aman standards. The single biggest separator in wine country.",
     "#01 in my Napa &amp; Sonoma ranking, with turndown treats every evening and an underrated tennis facility."),
    ("Best Coffee", "Hotel Eden", "Rome, Italy", "Stayed October 2026",
     "/hotels/hotel-eden-rome.html", "/images/hotels/hotel-eden/sunset-st-peters.jpg", 800, 845,
     "The fastest coffee I&rsquo;ve ever had delivered. Out of all my stays in Italy, and maybe all my stays ever.",
     "It sounds small, but it tells you everything. One of my top three stays in all of Italy."),
    ("Best Breakfast", "Bill &amp; Coo Suites", "Mykonos, Greece", "Stayed June 2026",
     "/hotels/bill-and-coo-suites-mykonos.html", "/images/hotels/bill-and-coo-suites-mykonos/fora-01.jpg", 1800, 1200,
     "I had the best breakfasts of any hotel in Greece here, and I was usually full until dinner.",
     "Plan a slow morning around it."),
    ("Best Pool", "Miramalfi", "Amalfi, Italy", "Toured October 2026",
     "/hotels/miramalfi-amalfi.html", "/images/pools/miramalfi.jpg", 1600, 1240,
     "It is carved into the cliffside, facing the Amalfi coastline, and it is #01 on my worldwide list of hotel pools.",
     "One tip: in the fall it loses the sun in the afternoon, so plan your pool time for the morning."),
    ("Best Spa &amp; Wellness", "Forestis", "The Dolomites, Italy", "Stayed October 2026",
     "/hotels/forestis-dolomites.html", "/images/dolomites/forestis/keith-indoor-pool-dusk.jpg", 903, 1600,
     "From the setting to the facilities to the massages, everything was truly perfect.",
     "Two heated pools and the best view of the Odle of any true luxury hotel in the Dolomites."),
    ("Best Service", "The Dorchester", "London, England", "Stayed November 2026",
     "/hotels/the-dorchester-london.html", "/images/hotels/the-dorchester/bedroom.jpg", 1400, 934,
     "A seamstress hemmed my trousers in two hours on a Saturday, in-room dining arrived in 25 minutes, and my butler would do anything I wished, so long as it was legal.",
     "The Promenade is the best afternoon tea in London, too."),
    ("Best Suite", "The River Pool Suite, Canaves Oia Suites", "Santorini, Greece", "Toured June 2026",
     "/hotels/canaves-oia-suites-santorini.html", "/images/pools/canaves-oia-river-suite.jpg", 1600, 1240,
     "The River Pool Suite is the single best suite I saw in Greece. Across all 38 hotels on this trip.",
     "A private cave pool running out through an arch to the caldera. If it&rsquo;s available for your dates, stop deliberating."),
    ("Best New Hotel", "St. Clement", "London, England", "Stayed December 2026",
     "/hotels/st-clement-london.html", "/images/hotels/st-clement/loft-living.jpg", 1400, 934,
     "Nick Jones&rsquo;s new hotel near Somerset House, which surprised me more than anywhere.",
     "The best value in luxury London, with service far more polished than a hotel this new has any right to have."),
    ("Best Value", "Fouquet&rsquo;s Paris", "Paris, France", "Stayed December 2026",
     "/hotels/hotel-barriere-fouquets-paris.html", "/images/hotels/hotel-barriere-fouquets-paris/facade.jpg", 1600, 1066,
     "The best value of any Paris palace.",
     "From about $1,400 a night through me, with a 37-square-meter first room on the Champs-&Eacute;lys&eacute;es."),
    ("Best for Families", "Four Seasons Hotel George V", "Paris, France", "Stayed December 2026",
     "/hotels/four-seasons-george-v-paris.html", "/images/hotels/four-seasons-george-v-paris/courtyard-table.jpg", 1600, 1066,
     "The best family hotel in Paris.",
     "Seventy connecting-room combinations, and through me, 30% off the second room with connecting rooms guaranteed."),
    ("Best for a Honeymoon", "Le Meurice", "Paris, France", "Stayed December 2026",
     "/hotels/le-meurice-paris.html", "/images/hotels/le-meurice-paris/breakfast-room.jpg", 1600, 1066,
     "Le Meurice is my first call; couples I&rsquo;ve sent there loved it.",
     "The Tuileries across the street, twenty-minute room service and a turndown that was next level."),
    ("Biggest Surprise", "Mandarin Oriental Lutetia", "Paris, France", "Toured December 2026",
     "/hotels/mandarin-oriental-lutetia-paris.html", "/images/hotels/mandarin-oriental-lutetia/rooftop-view.jpg", 1400, 934,
     "The biggest surprise of my trip. I left really wanting to stay here myself.",
     "The only palace on the Left Bank, and the most romantic balcony I saw in Paris."),
]

FAQ = [
    ("What was Keith's hotel of the year for 2026?",
     'Airelles Palladio in Venice, my number one hotel in Italy. My stay of the year was '
     '<a href="/hotels/canaves-epitome-santorini.html">Canaves Epitome</a> on Santorini, '
     'perhaps one of the top three stays of my life.'),
    ("How were the 2026 winners chosen?",
     "From the hotels I stayed at or toured in person in 2026, across Greece, Italy, Paris, London and Napa. "
     "Nobody pays for placement, and every winner says whether I stayed or toured."),
    ("Does it cost more to book these hotels through you?",
     "No. Booking through me is complimentary, at the same rate as booking direct, and Fora perks like "
     "space-available upgrades, daily breakfast and hotel credits come on top."),
]


def article(i, a):
    cat, name, place, visit, href, img, w, h, quote, note = a
    flip = " flip" if i % 2 else ""
    load = "eager" if i < 2 else "lazy"
    return (
        f'<article class="pl{flip}" {CID}> <figure class="reveal pl-media" {CID}> '
        f'<img src="{img}" alt="{re.sub("<[^>]+>", "", name)}" width="{w}" height="{h}" loading="{load}" decoding="async" {CID}> </figure> '
        f'<div class="reveal" {CID}> <span class="pl-num" {CID}>{i + 1:02d}</span> '
        f'<p class="stamp plain" style="margin-top:10px; font-size:13px; font-weight:400; letter-spacing:.2em; text-transform:uppercase; color:var(--brass);" {CID}>{cat}</p> '
        f'<h2 class="display-m" style="font-size:clamp(1.68rem,2.912vw,2.128rem); margin-top:6px;" {CID}>{name}</h2> '
        f'<p class="stamp plain" style="margin-top:8px; font-size:13px; font-weight:400; color:var(--ash);" {CID}>{place} &middot; {visit}</p> '
        f'<p class="deck" style="margin-top:14px; font-size:1.1rem; max-width:38ch;" {CID}>&ldquo;{quote}&rdquo;</p> '
        f'<p class="body-2" style="margin-top:10px; max-width:42ch;" {CID}>{note}</p> '
        f'<p style="margin-top:20px;" {CID}><a href="{href}" style="font-size:13px; font-weight:400; letter-spacing:.2em; '
        f'text-transform:uppercase; color:var(--brass); text-decoration:none; font-family: \'Instrument Serif\', Didot, Georgia, serif;" {CID}>Read the review &rarr;</a></p> '
        f'</div> </article>'
    )


def plain(s):
    return re.sub(r"<[^>]+>", "", s).replace("&rsquo;", "’").replace("&amp;", "&")


def build():
    head_end = FRAME.index("<!-- swk-faq-head -->")
    head = FRAME[:head_end]
    old_title = re.search(r"<title>(.*?)</title>", head).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    head = head.replace(old_title, f"{TITLE} | Suites With Keith")
    head = head.replace("10 World's Most Jaw-Dropping Hotel Pools | Suites With Keith", f"{TITLE} | Suites With Keith")
    head = head.replace(old_desc, DESC)
    head = head.replace("https://suiteswithkeith.com/top-hotel-pools.html", URL)
    head = re.sub(r'<script type="application/ld\+json" data-geo>.*?</script>', lambda m: "<script type=\"application/ld+json\" data-geo>" + json.dumps({
        "@context": "https://schema.org", "@type": "WebPage", "name": TITLE, "url": URL, "description": DESC,
        "author": {"@type": "Person", "name": "Keith Pence", "url": "https://suiteswithkeith.com/about.html"},
        "publisher": {"@type": "Organization", "name": "Suites With Keith", "url": "https://suiteswithkeith.com/"},
        "datePublished": "2026-12-06", "dateModified": "2026-12-06", "inLanguage": "en",
        "image": "https://suiteswithkeith.com" + AWARDS[0][5]}, ensure_ascii=False) + "</script>", head, flags=re.S)
    faq_head = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ]},
        ensure_ascii=False) + "</script>")
    faq_style = re.search(r"<!-- swk-faq-head -->.*?(<style>.*?</style>)", FRAME, re.S).group(1)
    head += f"<!-- swk-faq-head -->{faq_head}{faq_style}<!-- /swk-faq-head --></head> "

    body = FRAME[FRAME.index("<body"):]
    nav = body[:body.index("</nav>") + 6]
    tail = body[body.index('<section class="section inquire'):]
    tail = (tail.replace("Saw a pool worth the trip? Tell me where and when, and I’ll plan the rest.",
                         "Saw a winner worth the trip? Tell me where and when, and I’ll plan the rest.")
                .replace("Inquiry — top-hotel-pools", f"Inquiry — {SLUG}")
                .replace('name="page" value="top-hotel-pools"', f'name="page" value="{SLUG}"'))

    hero = (f'<section class="section band on-shadow" style="text-align:center; padding:clamp(70px,10vw,110px) 0;" {CID}> '
            f'<div class="container" {CID}> <span class="eyebrow" {CID}>Keith&rsquo;s List &middot; 2026</span> '
            f'<h1 class="display-xl" style="margin:18px auto 14px; max-width:16ch;" {CID}>The 2026 Suites With Keith Awards</h1> '
            f'<p class="deck" style="margin:0 auto; max-width:44ch;" {CID}>Fifteen winners from a year in the rooms: '
            f'Greece in June, Italy in October, London and Paris in the fall, and Napa along the way. '
            f'Every winner says whether I stayed or toured, and nobody paid to be here.</p> </div> </section> ')
    awards = (f'<section class="section" {CID}> <div class="container" style="max-width:1020px;" {CID}> '
              + "".join(article(i, a) for i, a in enumerate(AWARDS)) + " </div> </section> ")
    faq = ('<!-- swk-faq --><section class="section" id="faq" style="scroll-margin-top:70px;"><div class="container" style="max-width:820px;">'
           '<div class="sec-head reveal"><span class="eyebrow">Before you ask</span><h2 class="display-l">The 2026 awards FAQ</h2></div><div class="vs-faq reveal">'
           + "".join(f'<details><summary>{q.replace(chr(39), "&rsquo;")}</summary><p class="body-2">{a}</p></details>' for q, a in FAQ)
           + "</div></div></section><!-- /swk-faq -->")
    page = head + nav + "   " + hero + awards + faq + tail
    (ROOT / f"{SLUG}.html").write_text(page)
    print("wrote", SLUG + ".html", len(page))


if __name__ == "__main__":
    build()
