#!/usr/bin/env python3
"""Build cotswolds.html, the Cotswolds destination guide.

Reuses tools/paris_guide.py (which itself runs on london.html's frame) with Cotswolds data:
hero and intro, every stay at a glance with area filters, best-for picks, place by place,
how the three compare, know before you go, FAQ and the inquiry form.

    python3 tools/cotswolds_guide.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paris_guide as P

ROOT = P.ROOT
TH, ES, DY = "thyme-cotswolds", "estelle-manor-cotswolds", "daylesford-cotswolds"
STAYED, VISITED, TOURED = "Stayed December 2026", "Visited December 2026", "Toured December 2026"
AREAS = ["North Cotswolds", "South Cotswolds", "Near Oxford"]

H = {
    DY: dict(name="Daylesford Stays", plain="Daylesford Stays", anchor="daylesford", brand="Daylesford",
             area=AREAS[0], where="Daylesford, Kingham &amp; Oddington", visit=STAYED, lat=51.9356, lng=-1.6575,
             imgs=["daylesford-cotswolds/kitchen-long-table", "daylesford-cotswolds/bay-window-armchair-2", "daylesford-cotswolds/the-fox-fireplace"],
             style="Restored estate cottages, with hotel-style service",
             one="My top pick in the Cotswolds: a cottage of your own, beautifully done, with The Wild Rabbit down the road.",
             body="About 35 Victorian estate cottages around Daylesford, Kingham, the farm and Oddington, plus rooms above The Wild Rabbit and the Fox. Lady Bamford chose most of the furnishings, and it shows: stone, beams, linen and quilts, minimal but considered down to the last detail. Every cottage stands on its own, and a guest team plans your dinners, spa and outings before you arrive, then answers on WhatsApp while you&rsquo;re there. If you&rsquo;d rather be left alone, you can be.",
             right_for="Honeymoons, families and groups who want a house of their own, food lovers",
             room=("Wisteria for two, Fowler&rsquo;s House for a group.", "Wisteria is the smallest cottage, with all the character of the big ones. Fowler&rsquo;s House sleeps twelve, and twenty with Old House next door."),
             notes=[("A house of your own.", "No shared walls, and real privacy."),
                    ("The best pubs in the Cotswolds.", "The Wild Rabbit in Kingham and The Fox at Lower Oddington."),
                    ("Housekeeping is optional.", "Half or full service in the cottages; the pub rooms get daily turndown."),
                    ("Three nights is right.", "Two is the minimum, Christmas is a five-night package.")],
             verdict="The most genuinely Cotswolds stay I found, and my first recommendation.",
             best_for="Honeymoons, families, groups, food lovers"),
    TH: dict(name="Thyme", plain="Thyme", anchor="thyme", brand="Independent &middot; family-owned",
             area=AREAS[1], where="Southrop, near Lechlade", visit=STAYED, lat=51.7213, lng=-1.7118,
             imgs=["thyme-cotswolds/english-oak-exterior-cedar-dusk", "thyme-cotswolds/bed-pink-floral", "thyme-cotswolds/cedar-tree"],
             style="A family-run village of farm buildings and cottages",
             one="A village within a village: hand-drawn wallpapers, a cookery school, two restaurants and the new English Oak suite.",
             body="Thyme grew up around the owners&rsquo; manor in Southrop: first a cookery school and event barn, then 32 rooms when guests kept asking to stay. The owner draws the wallpapers and prints by hand, the fire in the lounge is always lit, and dinner is at the Ox Barn or The Swan on the village green. There&rsquo;s a spa, a pool, tennis, estate maps of the flowers and wildlife, and a walk through the fields to the next village.",
             right_for="Couples, food lovers, nature lovers, groups who want a whole house",
             room=("English Oak, the newest suite.", "A four-poster in a green oak-leaf print, a sitting room and its own gated courtyard under a 400-year-old cedar."),
             notes=[("Request by feature.", "Thyme assigns rooms by bath, shower, beds and wallpaper, not by name."),
                    ("Take a whole house.", "The Farmhouse sleeps 16 and the Lodge 14."),
                    ("Over-12s in the hotel.", "Younger children stay in Old Walls, a family cottage in the village.")],
             verdict="My pick for a warm, bohemian country stay built around food and nature.",
             best_for="Couples, food and nature lovers"),
    ES: dict(name="Estelle Manor", plain="Estelle Manor", anchor="estelle-manor", brand="Estelle &middot; members&rsquo; club",
             area=AREAS[2], where="Eynsham Park, west of Oxford", visit=TOURED, lat=51.8035, lng=-1.4215,
             imgs=["estelle-manor-cotswolds/manor-house-dusk", "estelle-manor-cotswolds/hollyhock-living-room", "estelle-manor-cotswolds/manor-house-entrance-bow"],
             style="A Grade II-listed members&rsquo; estate, with everything on site",
             one="The full-service estate: four restaurants, a Roman-inspired spa, a kids&rsquo; club and private houses with a butler.",
             body="Estelle opened in 2023 at Eynsham Park, just west of Oxford, and runs as a members&rsquo; club: no outside day guests, and hotel guests get the run of the estate. There are 108 keys across the manor, walled garden, stables, woodland cabins and three private houses, four restaurants (French-leaning, traditional Chinese, Japanese and the family-friendly Glasshouse), the Eynsham Baths spa and padel. It&rsquo;s the liveliest of the three, with a London crowd.",
             right_for="Families and groups who want everything on site, people who want a scene",
             room=("A private house or a woodland cabin.", "The houses come with a butler; Hollyhock sleeps six, Bluebell House twelve. The walled-garden rooms and suites share walls, so for privacy I&rsquo;d go cabin or house."),
             notes=[("The manor is for over-13s.", "Families stay in the garden, stables, cabins or houses."),
                    ("Adults only after 8 pm.", "In three of the four restaurants; the Glasshouse is for families."),
                    ("Floor plans on my review.", "For all four house and cabin types.")],
             verdict="The pick when you want a buzzing estate and never need to leave it.",
             best_for="Families, groups, scene"),
}
ORDER = [DY, TH, ES]

AWARDS = [
    ("My top pick", DY, "The most authentic stay I found: a cottage of your own, with hotel-style planning behind it.", []),
    ("Best for a honeymoon", DY, "Wisteria, the smallest cottage, with all the character of the larger ones.", [TH]),
    ("Best for a big group", DY, "Fowler&rsquo;s House and Old House together sleep twenty.", [ES, TH]),
    ("Best for food lovers", TH, "A cookery school, the Ox Barn and The Swan, with much of the food from the estate.", [DY]),
    ("Best for nature", TH, "Estate maps of the flowers and wildlife, and a field walk to the next village.", []),
    ("Best for families with young kids", ES, "A kids&rsquo; club, a summer programme and a family restaurant.", []),
    ("Best spa", ES, "Eynsham Baths, a Roman-inspired bathhouse.", [TH]),
    ("Best for a scene", ES, "Four restaurants, a members&rsquo; club and a London crowd.", []),
]

KNOW = [
    ("You&rsquo;ll want a car, or a driver.", "These are country estates in small villages. Daylesford&rsquo;s Land Rovers do transfers for guests, and I can arrange a driver from London for any of them."),
    ("Three nights is the sweet spot.", "Two feels rushed once you add a pub lunch, a walk and the spa."),
    ("Pair it with London.", "The Cotswolds are under two hours from London by car or train, so they slot easily before or after a city stay. My <a href=\"/london.html\">London guide</a> has the hotels."),
    ("Think about who&rsquo;s coming.", "Thyme&rsquo;s hotel is for over-12s and Estelle&rsquo;s manor for over-13s; Daylesford&rsquo;s cottages, Thyme&rsquo;s Old Walls and Estelle&rsquo;s cabins and houses are where families go."),
    ("Christmas books early.", "Daylesford runs a five-night Christmas package and its cottages go first. Tell me in the summer."),
]

L = P.L
FAQ = [
    ("Where should I stay in the Cotswolds?",
     f"My first pick is {L(DY, 'Daylesford Stays')}: a restored estate cottage of your own, with a team that plans everything around you and The Wild Rabbit down the road. For a warm, food-and-nature stay, {L(TH, 'Thyme')} in Southrop. For a full-service estate with four restaurants and a big spa, {L(ES, 'Estelle Manor')}."),
    ("Daylesford or Estelle Manor?",
     f"{L(DY, 'Daylesford')} if you want privacy, a genuinely Cotswold setting and the best value; every cottage stands on its own. {L(ES, 'Estelle Manor')} if you want everything on site, restaurants, spa and kids&rsquo; club, and don&rsquo;t mind a livelier crowd. Estelle&rsquo;s walled-garden rooms share walls; its cabins and houses don&rsquo;t."),
    ("Daylesford or Thyme?",
     f"Both are rural and beautifully designed. {L(DY, 'Daylesford')} gives you a whole cottage and hotel-style planning; {L(TH, 'Thyme')} is a small hotel village with a spa, a cookery school and two restaurants on site."),
    ("Thyme or Estelle Manor?",
     f"{L(TH, 'Thyme')} is small, family-owned and bohemian, built around food and nature. {L(ES, 'Estelle Manor')} is a big members&rsquo; estate near Oxford with everything on site."),
    ("What is the best Cotswolds hotel for a honeymoon?",
     f"Wisteria at {L(DY, 'Daylesford')}, a one-bedroom cottage with all the character of the larger ones. At {L(TH, 'Thyme')}, the new English Oak suite or one of the cottage suites."),
    ("What is the best Cotswolds stay for a large group?",
     f"{L(DY, 'Daylesford')}&rsquo;s Fowler&rsquo;s House sleeps twelve, and twenty with Old House next door. Thyme&rsquo;s Farmhouse sleeps 16 and its Lodge 14, and Estelle&rsquo;s Bluebell House sleeps twelve with a butler."),
    ("Which Cotswolds hotel is best for families?",
     f"{L(ES, 'Estelle Manor')} for young children: a kids&rsquo; club for ages three to eight, a summer programme and the family-friendly Glasshouse. {L(DY, 'Daylesford')}&rsquo;s cottages are great for families who want their own space."),
    ("Which Cotswolds hotel has the best spa?",
     f"{L(ES, 'Estelle Manor')}&rsquo;s Eynsham Baths, a Roman-inspired bathhouse. {L(TH, 'Thyme')} has a smaller spa using its own Bertioli range, with treatments in a cottage."),
    ("Where is the best pub in the Cotswolds?",
     f"{L(DY, 'Daylesford')}&rsquo;s two: The Wild Rabbit in Kingham, where I had lunch, and The Fox at Lower Oddington, with its big stone fireplace. At {L(TH, 'Thyme')}, The Swan on the Southrop village green."),
    ("How many nights should I spend in the Cotswolds?",
     "Three. Two is the minimum at most of these, and it feels rushed once you add a long lunch, a walk and the spa."),
    ("How far are the Cotswolds from London?",
     "Under two hours by car or train to most of these, which makes the Cotswolds an easy add-on before or after London."),
    ("How much do these Cotswolds hotels cost?",
     "Price available upon request. Tell me your dates and who&rsquo;s coming and I&rsquo;ll quote all three."),
]

# point the Paris builder at the Cotswolds data
for k, v in dict(H=H, ORDER=ORDER, AREAS=AREAS, AWARDS=AWARDS, KNOW=KNOW, FAQ=FAQ, STAYED=STAYED, TOURED=TOURED).items():
    setattr(P, k, v)

HERO = "daylesford-cotswolds/daylesford-house-defender-side"


def hero_intro():
    toc = "".join(f'<a class="toc-link" href="#{a}">{t}</a>\n' for a, t in [
        ("all-hotels", "Every stay, at a glance"),
        ("how-they-compare", "How the three compare"), ("know", "Know before you go"), ("faq", "Cotswolds FAQ")])
    return f'''<header class="hero" style="min-height:min(78svh,720px);">
<img class="hero-img" src="{P.src(HERO)}" alt="A Daylesford Stays Land Rover in front of a gabled Cotswold stone house" width="1600" height="1066" fetchpriority="high">
<div class="container">
<p class="eyebrow">Destination guide &middot; England</p>
<h1 class="display-xl" style="margin-top:18px;">The Cotswolds,<br><em>where to stay</em></h1>
<p class="sub">The three Cotswolds stays I saw in December 2026, who each one is for, and how they compare.</p>
<div class="hero-ctas"><a class="btn" href="#inquire" data-gtag-label="start_planning" data-gtag-location="guide_hero">Plan my Cotswolds stay</a></div>
</div>
</header>
<section class="section">
<div class="container intro-grid">
<div class="reveal">
<p class="deck" style="max-width:44ch;">The Cotswolds aren&rsquo;t a city where one great hotel does it all. The question is what kind of country stay you want.</p>
<p class="body-2" style="margin-top:18px; max-width:56ch;">A cottage of your own with the pub down the lane, a small family-run village built around food and gardens, or a full-service estate with four restaurants and a spa. In December 2026 I stayed at Daylesford and Thyme, had lunch at The Wild Rabbit and dinner at The Fox, and toured Estelle Manor and its private houses.</p>
<p class="body-2" style="margin-top:18px; max-width:56ch;">What I didn&rsquo;t expect was the people. Everywhere I went the service was warm and genuinely welcoming. Say thank you and you get a &ldquo;that&rsquo;s ok&rdquo; back, which warms my heart every time. The Brits are warm, funny people, maybe my favorite in Europe, right behind the Greeks.</p>
<p class="body-2" style="margin-top:18px; max-width:56ch;">And there&rsquo;s something I love about the UK in winter. In France, when it&rsquo;s gray, it&rsquo;s depressing. In the UK, it just works. The Cotswolds and London really are year-round: summer here is peak happiness, but the coziness of the countryside around Christmas is hard to replicate. I didn&rsquo;t find my Jude Law this trip, but there&rsquo;s always next year.</p>
<p class="body-2" style="margin-top:18px; max-width:56ch;">My top pick is <a href="/hotels/daylesford-cotswolds.html">Daylesford</a>. Here&rsquo;s why, and who should book the others.</p>
{P.az()}
</div>
<div class="reveal" style="display:flex; flex-direction:column; gap:10px;">
<p class="stamp plain" style="font-weight:400; color:var(--brass);">On this page</p>
{toc}</div>
</div>
</section>
'''


def best_of():
    cards = ""
    for title, s, why, also in AWARDS:
        alt = ("<span class=\"body-2\" style=\"display:block;margin-top:8px;font-size:.85rem;\">Also: "
               + ", ".join(L(a, H[a]["name"]) for a in also) + "</span>") if also else ""
        cards += (f'<div class="bo-c reveal"><p class="stamp plain" style="font-weight:400;color:var(--brass);margin:0 0 10px;">{title}</p>'
                  f'<p style="margin:0 0 6px;font-size:1.25rem;">{L(s, H[s]["name"])}</p><p class="body-2" style="margin:0;">{why}</p>{alt}</div>')
    return ('<style>.bo-g{display:grid;gap:0;grid-template-columns:1fr}@media(min-width:760px){.bo-g{grid-template-columns:1fr 1fr}}'
            '.bo-c{padding:24px 0;border-top:1px solid var(--hairline,rgba(22,23,18,.15))}@media(min-width:760px){.bo-c:nth-child(odd){padding-right:32px}}</style>'
            '<section class="section" id="best-of" style="scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Best for&hellip;</span>'
            '<h2 class="display-l">The right Cotswolds stay for you</h2></div>'
            f'<div class="bo-g">{cards}</div></div></section>\n')


ROWS = [("Kind of stay", "Your own cottage", "Small hotel village", "Full-service estate"),
        ("Where", "North Cotswolds, near Kingham", "South Cotswolds, Southrop", "Eynsham, west of Oxford"),
        ("Size", "About 35 cottages, plus pub rooms", "32 rooms and suites", "108 keys"),
        ("Privacy", "Every cottage stands alone", "Rooms, cottages and two buyout houses", "Garden rooms share walls; cabins and houses don&rsquo;t"),
        ("Dining", "The Wild Rabbit and the Fox, nearby", "The Ox Barn and The Swan", "Four restaurants on site"),
        ("Spa", "Bamford Wellness Spa, on the farm", "Meadow Spa, with a pool", "Eynsham Baths"),
        ("Children", "Families welcome in the cottages", "Hotel over-12s; Old Walls for families", "Manor over-13s; kids&rsquo; club"),
        ("Feel", "British, quiet, deeply considered", "Warm, bohemian, foodie", "Lively, members&rsquo;-club, London crowd"),
        ("My verdict", "My top pick", "For food and nature lovers", "For everything on site")]


def how_compare():
    head = "".join(f'<th scope="col">{L(s, H[s]["name"])}</th>' for s in ORDER)
    body = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in ROWS)
    return ('<style>.cx-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch}.cx{width:100%;min-width:640px;border-collapse:collapse;font-size:.95rem;line-height:1.5}'
            '.cx th,.cx td{text-align:left;vertical-align:top;padding:14px 16px 14px 0;border-top:1px solid var(--hairline,rgba(22,23,18,.15))}'
            '.cx thead th{font-weight:400;font-size:1.15rem;border-top:0}.cx tbody th{font-weight:400;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--brass,#836229);width:16%}'
            '.cx a{color:inherit}</style>'
            '<section class="section" id="how-they-compare" style="scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Side by side</span>'
            '<h2 class="display-l">How the three compare</h2></div>'
            f'<div class="cx-wrap reveal"><table class="cx"><thead><tr><th></th>{head}</tr></thead><tbody>{body}</tbody></table></div></div></section>\n')


def fix_text(s):
    reps = [("Every hotel I&rsquo;ve seen in Paris", "Every Cotswolds stay I&rsquo;ve seen"),
            ("paris_area_filter", "cotswolds_area_filter"),
            ("Where I would stay in Paris", "Where I would stay in the Cotswolds"),
            ("Eleven very different hotels, each matched to the traveler it suits.", "Three very different stays, each matched to the traveler it suits."),
            ("Paris FAQ", "Cotswolds FAQ"),
            ("hotels &middot; all bookable through me", "stays &middot; all bookable through me"),
            ("Plan my Paris stay", "Plan my Cotswolds stay"),
            ("Inquiry: Paris", "Inquiry: Cotswolds"), ('value="paris"', 'value="cotswolds"'),
            ("Paris in May, 4 nights", "Cotswolds in May, 3 nights"),
            ("4 nights &middot; anniversary &middot; then London", "3 nights &middot; anniversary &middot; after London")]
    for a, b in reps:
        s = s.replace(a, b)
    return s


def head():
    h = P.head()
    title = "Where to Stay in the Cotswolds: Daylesford, Thyme and Estelle Manor (2026) | Suites With Keith"
    desc = ("Where to stay in the Cotswolds, from Keith's December 2026 visits: Daylesford Stays, Thyme and Estelle Manor compared, "
            "who each is for, best-for picks, a map and FAQs.")
    img = "https://suiteswithkeith.com" + P.src(HERO)
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, h)
    h = h.replace("https://suiteswithkeith.com/paris.html", "https://suiteswithkeith.com/cotswolds.html")
    h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + img, h)
    h = re.sub(r'(<link rel="preload" as="image" href=")[^"]*', lambda m: m.group(1) + P.src(HERO), h)
    h = re.sub(r'("headline": ")[^"]*', lambda m: m.group(1) + "Where to Stay in the Cotswolds (2026)", h)
    h = re.sub(r'("@type": "Article", "headline": "[^"]*", "description": ")[^"]*', lambda m: m.group(1) + desc, h)
    h = re.sub(r'("image": ")https://suiteswithkeith.com/images/hotels/mandarin[^"]*', lambda m: m.group(1) + img, h)
    h = h.replace('"datePublished": "2026-12-03"', '"datePublished": "2026-12-09"')
    return h


def main():
    page = (head() + P.nav() + hero_intro() + P.glance() + P.hotel_blocks() + how_compare() + P.know()
            + P.faq() + P.inquire() + P.tail())
    page = fix_text(page).replace('{"country": "Paris"', '{"country": "Cotswolds"')
    from one_hotel_list import fix
    page = fix(page)
    for w in ["Paris", "Eiffel", "Louvre", "Seine", "Mandarin", "Left Bank"]:
        n = len(re.findall(w, page))
        if n:
            print("leftover", w, n, [x for x in re.findall(r".{60}" + w + r".{30}", page)][:3])
    (ROOT / "cotswolds.html").write_text(page)
    print("cotswolds.html", len(page))


if __name__ == "__main__":
    main()
