#!/usr/bin/env python3
"""Add the London-style "Every hotel, at a glance" list to destination guides.

Reads each hotel's own review page (photo order, standfirst, perks, key facts)
and writes the filterable card list, the compare data and the TOC link into the
guide page. Rerunnable: the block sits between <!--glance--> markers and is
replaced on each run, so run it again after photo or copy changes, or after an
Astro rebuild writes a guide back without it.

The list replaces the older "Hotel by hotel" section (#hotels): that section is
removed, its List / Map toggle moves to the top of this list, and links and map
pins that pointed at its entries are repointed at the cards here.

    python3 tools/build_glance.py            # all guides in GUIDES
    python3 tools/build_glance.py tuscany    # one guide
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# guide file -> place name, and rows as (area, hotel slug, brand, stayed override)
GUIDES = {
    "tuscany": ("Tuscany", [
        ("Chianti & Siena", "borgo-san-felice-tuscany", "Independent, Fora Reserve", True),
        ("Chianti & Siena", "como-castello-del-nero-tuscany", "COMO Hotels", False),
        ("Chianti & Siena", "belmond-castello-di-casole-tuscany", "Belmond", False),
        ("Volterra & the west", "borgo-pignano-volterra-tuscany", "Relais & Châteaux, Fora Reserve", True),
        ("Volterra & the west", "castelfalfi-tuscany", "Independent", False),
        ("Valdarno & Val d’Orcia", "il-borro-tuscany", "Relais & Châteaux, Fora Reserve", False),
        ("Valdarno & Val d’Orcia", "rosewood-castiglion-del-bosco-tuscany", "Rosewood", False),
    ]),
    "florence": ("Florence", [
        ("In the city", "four-seasons-hotel-firenze", "Four Seasons", False),
        ("In the city", "portrait-firenze", "Lungarno Collection", False),
        ("In the city", "hotel-lungarno-florence", "Lungarno Collection", False),
        ("In the hills", "collegio-alla-querce-florence", "Auberge Collection", True),
        ("In the hills", "borgo-pignano-florence", "Borgo Pignano", True),
        ("In the hills", "belmond-villa-san-michele-florence", "Belmond", False),
    ]),
    "lake-como": ("Lake Como", [
        ("Mid-lake & Bellagio", "grand-hotel-tremezzo-lake-como", "Independent", False),
        ("Mid-lake & Bellagio", "lake-como-edition", "EDITION", False),
        ("Mid-lake & Bellagio", "villa-serbelloni-bellagio", "Independent", False),
        ("Near Como", "il-sereno-lake-como", "Sereno Hotels", False),
        ("Near Como", "passalacqua-lake-como", "Independent, Fora Reserve", False),
        ("Near Como", "villa-d-este-lake-como", "Independent, Fora Reserve", False),
        ("Near Como", "mandarin-oriental-lago-di-como", "Mandarin Oriental", False),
    ]),
    "venice": ("Venice", [
        ("Giudecca", "airelles-palladio-venice", "Airelles", False),
        ("Giudecca", "hotel-cipriani-venice", "Belmond", False),
        ("San Marco & the Grand Canal", "aman-venice", "Aman", False),
        ("San Marco & the Grand Canal", "danieli-four-seasons-venice", "Four Seasons", False),
        ("Cannaregio", "orient-express-venice", "Orient Express", False),
    ]),
    "amalfi-coast": ("the Amalfi Coast", [
        ("Amalfi & Conca dei Marini", "hotel-santa-caterina-amalfi", "Independent, family-owned", False),
        ("Amalfi & Conca dei Marini", "borgo-santandrea-amalfi", "Independent", False),
        ("Amalfi & Conca dei Marini", "miramalfi-amalfi", "Independent", False),
        ("Positano", "il-san-pietro-di-positano", "Independent, family-owned", False),
        ("Positano", "villa-treville-positano", "Independent", False),
        ("Positano", "le-sirenuse-positano", "Independent, family-owned", False),
        ("Ravello", "palazzo-avino-ravello", "Independent, family-owned", False),
        ("Ravello", "belmond-hotel-caruso-ravello", "Belmond", False),
    ]),
    "dolomites": ("the Dolomites", [
        ("Val Gardena & Alpe di Siusi", "gardena-grodnerhof-ortisei", "Independent, family-owned", True),
        ("Val Gardena & Alpe di Siusi", "como-alpina-dolomites", "COMO Hotels", True),
        ("Bressanone & Merano", "forestis-dolomites", "Independent", True),
        ("Bressanone & Merano", "miramonti-merano", "Independent", False),
        ("Alta Badia", "aman-rosa-alpina-dolomites", "Aman", False),
    ]),
}

NAMES = {
    "aman-venice": "Aman Venice",
    "danieli-four-seasons-venice": "The Danieli, A Four Seasons Hotel",
    "borgo-pignano-florence": "Borgo Pignano Florence",
    "como-alpina-dolomites": "COMO Alpina Dolomites",
}

# Old "Hotel by hotel" anchors that are not simply the start of the hotel's slug.
OLD_IDS = {"belmond-caruso": "belmond-hotel-caruso-ravello"}

# Map pins for hotels the old section never listed: slug -> (lat, lng).
PINS = {
    "castelfalfi-tuscany": (43.5506, 10.8600),
    "portrait-firenze": (43.7683, 11.2529),
    "mandarin-oriental-lago-di-como": (45.8412, 9.1021),
    "hotel-cipriani-venice": (45.4272, 12.3446),
    "belmond-hotel-caruso-ravello": (40.6523, 14.6139),
}
# Corrections to pins carried over from the old section.
PIN_FIX = {"lake-como-edition": (45.9920, 9.2370)}  # Cadenabbia, not Cernobbio

# Card line overrides, where the review's own opener is not the line to lead a list with.
LINES = {
    "le-sirenuse-positano": "A really cool, lively property in the middle of Positano, where you come to see "
                            "and be seen. Book a true sea-view room.",
}

CSS = ('<style>.hl-head{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:10px}.hl-count{color:var(--ash)}.hl-chips{display:flex;gap:8px;flex-wrap:wrap;margin:22px 0 30px}.hl-chip{border:1px solid var(--brass,#BE975A);background:none;color:var(--brass,#836229);padding:8px 14px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;cursor:pointer;font-family:inherit}.hl-chip.on{background:var(--olive,#4A5040);border-color:var(--olive,#4A5040);color:#F2EFE6}.hl-row{margin-bottom:26px;scroll-margin-top:84px}.hl-tab{display:inline-block;background:#6E6A5E;color:#F2EFE6;font-size:11px;letter-spacing:.22em;text-transform:uppercase;padding:8px 22px;min-width:min(320px,70%);text-align:center}.hl-tab.hl-stay{background:var(--olive,#4A5040)}.hl-card{display:grid;grid-template-columns:1fr;background:var(--paper,#FBFAF6);border:1px solid var(--hairline,rgba(0,0,0,.12));text-decoration:none;color:var(--ink)}@media(min-width:820px){.hl-card{grid-template-columns:1.05fr 1fr}}.hl-txt{padding:24px 26px;display:flex;flex-direction:column}.hl-brand{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--ash);margin-bottom:8px}.hl-name{font-family:var(--display);font-size:clamp(1.7rem,3vw,2.3rem);line-height:1.1;margin-bottom:8px}.hl-loc{font-size:.95rem;margin-bottom:14px}.hl-loc:before{content:"\\25CF  ";font-size:.7em;color:var(--brass)}.hl-perk{font-size:.95rem;line-height:1.5}.hl-dia{color:var(--brass)}.hl-one{border-top:1px solid var(--hairline,rgba(0,0,0,.1));margin-top:20px;padding-top:16px;font-size:1.02rem;font-style:italic;line-height:1.5}.hl-go{margin-top:14px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass)}.hl-media{position:relative;display:block;min-height:240px;background:#E9E3D6;overflow:hidden}.hl-track{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.hl-track::-webkit-scrollbar{display:none}.hl-track img{flex:0 0 100%;width:100%;height:100%;min-height:240px;max-height:380px;object-fit:cover;scroll-snap-align:start}.hl-noimg{display:flex;align-items:center;justify-content:center;width:100%;min-height:240px;color:var(--ash);font-style:italic}.hl-nv{position:absolute;top:50%;transform:translateY(-50%);width:44px;height:52px;border:0;background:rgba(20,20,18,.72);color:#fff;font-size:26px;cursor:pointer}.hl-p{left:0}.hl-n{right:0}@media(max-width:819px){.hl-chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.hl-chip{white-space:nowrap;flex:0 0 auto}.hl-media{order:-1}.hl-track img{max-height:260px}.hl-txt{padding:20px}}</style>')

JS = ('<script>(function(){document.querySelectorAll(".hl-media").forEach(function(m){var t=m.querySelector(".hl-track");m.querySelectorAll(".hl-nv").forEach(function(b){b.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();var w=t.clientWidth,n=Math.max(1,Math.round(t.scrollWidth/w)),i=Math.round(t.scrollLeft/w)+(b.classList.contains("hl-n")?1:-1);t.scrollTo({left:((i%n)+n)%n*w,behavior:"smooth"})})})});document.querySelectorAll(".hl-chip").forEach(function(c){c.addEventListener("click",function(){document.querySelectorAll(".hl-chip").forEach(function(x){x.classList.remove("on")});c.classList.add("on");document.querySelectorAll(".hl-row").forEach(function(r){r.style.display=(!c.dataset.a||r.dataset.area===c.dataset.a)?"":"none"});if(window.gtag)gtag("event","guide_area_filter",{area:c.textContent})})})})();</script>')


def esc(s):
    return html.escape(s, quote=True).replace("’", "&rsquo;").replace("â", "&acirc;")


def strip(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def read_hotel(slug):
    s = (ROOT / "hotels" / f"{slug}.html").read_text()

    def one(pat, default=""):
        m = re.search(pat, s, re.S)
        return m.group(1).strip() if m else default

    h1 = one(r'class="cn-h1">(.*?)</h1>')
    # "Il Borro, <i>Tuscany</i>" drops the place; "Portrait <i>Firenze</i>" keeps the word.
    name_html = NAMES.get(slug) or re.sub(r"</?i>", "", re.sub(r",\s*<i>.*?</i>\s*$", "", h1)).strip()
    eyebrow = one(r'class="cn-eyebrow">(.*?)</p>')
    place = eyebrow.split("&middot;", 1)[1].strip() if "&middot;" in eyebrow else ""
    byline = one(r'class="cn-byline"><span>(.*?)</span>')
    visit = byline.split("&middot;", 1)[1].strip() if "&middot;" in byline else ""
    facts = dict((k.strip(), v.strip()) for k, v in
                 re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", one(r'(<dl class="cn-facts.*?</dl>)'), re.S))
    perks_box = one(r'(<div class="cn-perks">.*?</ul>)')
    perks = [p.strip() for p in re.findall(r"&#10003;</span><span>(.*?)</span></li>", perks_box, re.S)]
    car = one(r'(<section class="cn-carousel".*?</section>)')
    photos = []
    for fig in re.findall(r"<figure.*?</figure>", car, re.S):
        m = re.search(r'poster="([^"]+)"', fig) or re.search(r'<img[^>]*src="([^"]+)"', fig)
        if m and m.group(1) not in photos:
            photos.append(m.group(1))
    where = facts.get("Region") or facts.get("Where") or facts.get("Neighborhood") or place
    if "," not in place or "Collection" in place:
        place = where
    return {
        "name_html": name_html, "name": html.unescape(strip(name_html)), "place": place, "visit": visit,
        "where": where,
        "style": facts.get("Style") or facts.get("The feel") or "",
        "best_for": facts.get("Perfect for", ""), "rooms": facts.get("Rooms") or facts.get("Size") or "",
        "verdict": LINES.get(slug) or strip(one(r'class="cn-standfirst">(.*?)</p>')), "perks": perks, "photos": photos,
    }


def build(guide):
    place, rows = GUIDES[guide]
    path = ROOT / f"{guide}.html"
    page = path.read_text()
    page = re.sub(r"<!--glance-->.*?<!--/glance-->", "", page, flags=re.S)
    page = re.sub(r'\s*<a class="toc-link" href="#all-hotels">.*?</a>', "", page)

    # One hotel list per page: drop the older "Hotel by hotel" section and point
    # everything that linked into it at the cards below.
    slugs = [r[1] for r in rows]
    m = re.search(r'\s*<section class="section" id="hotels".*?</section>', page, re.S)
    if m:
        old = re.findall(r' id="([^"]+)"', m.group(0))
        page = page[:m.start()] + page[m.end():]
        for o in old:
            new = OLD_IDS.get(o) or next((x for x in slugs if x == o or x.startswith(o + "-")), None)
            if new and new != o:
                page = page.replace(f'"#{o}"', f'"#{new}"')
    page = re.sub(r'\s*<a class="toc-link" href="#hotels">.*?</a>', "", page)
    page = page.replace('href="#hotels"', 'href="#all-hotels"')

    areas, cards, data, all_seen = [], [], {}, True
    for area, slug, brand, stayed in rows:
        h = read_hotel(slug)
        if area not in areas:
            areas.append(area)
        if stayed or h["visit"].startswith("Stayed"):
            tab = '<div class="hl-tab hl-stay">Stayed</div>'
        elif h["visit"]:
            tab = '<div class="hl-tab">Toured</div>'
        else:
            tab, all_seen = '<div class="hl-tab">Not yet visited</div>', False
        if stayed and not h["visit"].startswith("Stayed"):
            h["visit"] = re.sub(r"^(Visited|Toured)", "Stayed", h["visit"]) or "Stayed"
        perk = (f'<span class="hl-perk"><span class="hl-dia">&#9670;</span> <b>Through me:</b> '
                f'{" &middot; ".join(h["perks"][:2])}</span>') if h["perks"] else ""
        if h["photos"]:
            imgs = "".join(f'<img src="{p}" alt="{esc(h["name"])}" loading="lazy" decoding="async">'
                           for p in h["photos"])
            nav = ('<button type="button" class="hl-nv hl-p" aria-label="Previous photo">&#8249;</button>'
                   '<button type="button" class="hl-nv hl-n" aria-label="Next photo">&#8250;</button>'
                   if len(h["photos"]) > 1 else "")
            media = f'<span class="hl-media"><span class="hl-track">{imgs}</span>{nav}</span>'
        else:
            media = '<span class="hl-media"><span class="hl-noimg">Photos coming soon</span></span>'
        cards.append(
            f'<div class="hl-row" id="{slug}" data-area="{esc(area)}">{tab}<label class="hl-cmp"><input type="checkbox" '
            f'value="{slug}" aria-label="Compare {esc(h["name"])}">Compare</label>'
            f'<a class="hl-card" href="/hotels/{slug}.html"><span class="hl-txt">'
            f'<span class="hl-brand">{esc(brand)}</span><span class="hl-name">{h["name_html"]}</span>'
            f'<span class="hl-loc">{h["place"]}</span>{perk}<span class="hl-one">{h["verdict"]}</span>'
            f'<span class="hl-go">Read my review &rarr;</span></span>{media}</a></div>')
        data[slug] = {
            "name": h["name"], "name_html": h["name_html"], "url": f"/hotels/{slug}.html",
            "img": h["photos"][0] if h["photos"] else "", "brand": esc(brand), "where": h["where"],
            "style": h["style"], "best_for": h["best_for"], "verdict": h["verdict"], "stat": h["rooms"],
            "suite": "", "perks": " &middot; ".join(h["perks"][:3]), "visit": h["visit"],
        }

    title = f"Every hotel I&rsquo;ve seen in {place}" if all_seen else f"Every hotel in my {place.replace('the ', '')} guide"
    chips = '<button type="button" class="hl-chip on" data-a="">All</button>' + "".join(
        f'<button type="button" class="hl-chip" data-a="{esc(a)}">{esc(a)}</button>' for a in areas)
    block = (f'<!--glance-->{CSS}<section class="section" id="all-hotels" style="scroll-margin-top:70px;">'
             f'<div class="container"><div class="hl-head sec-head reveal"><div><span class="eyebrow">At a glance</span>'
             f'<h2 class="display-l">{title}</h2></div><span class="hl-count">{len(rows)} hotels &middot; all bookable '
             f'through me</span></div><div class="mv" data-hide=".hl-list" style="margin-top:26px;"></div>'
             f'<div class="hl-list"><div class="hl-chips">{chips}</div>\n' + "\n".join(cards) +
             f'</div></div></section>{JS}<!--/glance-->')

    # The map: pins link to the cards, and every hotel in the list has one.
    mm = re.search(r'(<script type="application/json" id="swk-map-data">)(.*?)(</script>)', page, re.S)
    if mm:
        md = json.loads(mm.group(2))
        have = {h["href"].lstrip("#") for h in md["hotels"]}
        for area, slug, brand, _ in rows:
            if slug not in have and slug in PINS:
                d = data[slug]
                md["hotels"].append({"name": d["name_html"], "href": f"#{slug}", "img": d["img"],
                                     "sub": " &middot; ".join(x for x in (esc(area), d["style"]) if x),
                                     "group": "", "cta": "See my take", "lat": PINS[slug][0], "lng": PINS[slug][1]})
        for h in md["hotels"]:
            fix = PIN_FIX.get(h["href"].lstrip("#"))
            if fix:
                h["lat"], h["lng"] = fix
        missing = [x for x in slugs if x not in {h["href"].lstrip("#") for h in md["hotels"]}]
        if missing:
            print(f"   !! no map pin for: {', '.join(missing)}")
        page = page[:mm.start(2)] + json.dumps(md, ensure_ascii=False).replace("</", "<\\/") + page[mm.end(2):]

    # After the intro section (the first <section>), as on London and Rome.
    first = page.index("<section")
    end = page.index("</section>", first) + len("</section>")
    page = page[:end] + block + page[end:]

    toc = page.index('<a class="toc-link"')
    page = page[:toc] + '<a class="toc-link" href="#all-hotels">Every hotel, at a glance</a> ' + page[toc:]

    tail = ('<!--glance--><script type="application/json" id="hl-data">'
            + json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
            + '</script><script defer src="/js/swk-compare.js"></script><!--/glance-->')
    page = page.replace("</body>", tail + "</body>", 1)
    path.write_text(page)
    print(f"{guide}.html: {len(rows)} hotels, {len(areas)} areas")
    for (area, slug, brand, _), c in zip(rows, cards):
        d = data[slug]
        print(f"   {re.search(r'hl-tab[^>]*>([^<]+)', c).group(1):16} {d['name'][:34]:34} "
              f"photos {len(read_hotel(slug)['photos'])}  perks {len(d['perks'].split('&middot;')) if d['perks'] else 0}"
              f"  {d['img']}")


if __name__ == "__main__":
    for g in sys.argv[1:] or GUIDES:
        build(g)
