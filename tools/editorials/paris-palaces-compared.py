"""Paris palaces (+ J.K. Place) compared: the room you actually get, from-about prices and Keith's picks.

Sizes are the hotels' own stated sizes (Fora room descriptions; Ritz and Bulgari from the hotels' sites).
Prices are a sample one-night stay for two in March 2027 on Keith's rates (Fora search, Dec 2026),
rounded to the nearest $100 and shown only as "from about".
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import paris_guide as g  # noqa: E402

CR, RZ, LM, PA, GV, BG, BR, LR, CB, LU, JK = g.CR, g.RZ, g.LM, g.PA, g.GV, g.BG, g.BR, g.LR, g.CB, g.LU, g.JK
NAME = {s: g.H[s]["name"] for s in g.ORDER}
NAME[LU] = "Mandarin Oriental Lutetia"


def U(s): return f"/hotels/{s}.html"
def IMG(p): return f"/images/hotels/{p}.jpg"
def A(s, t=None): return f'<a href="{U(s)}">{t or NAME[s]}</a>'


# ---- the room you actually get --------------------------------------------------------------
# slug, room you book, room you get, min m2, max m2, how, from-about $, note
ROOMS = [
    (GV, "Superior", "Deluxe Room", 38, 50, "guaranteed", 2800,
     "Through me the Superior is upgraded to a Deluxe when you book. It&rsquo;s big enough for a proper sofa and sitting area, almost a junior suite anywhere else in Paris."),
    (CB, "Deluxe", "Deluxe Room", 45, 45, "arrival", 2200,
     "The entry room is already 45 m&sup2;, with a tub, a private hammam and a walk-in closet. Through me, an upgrade on arrival when one&rsquo;s free."),
    (BR, "Executive", "Deluxe Room", 45, 45, "guaranteed", 2500,
     "Book the Executive (40 m&sup2;) and through me it&rsquo;s upgraded to a Deluxe at booking."),
    (BG, "Executive", "Executive Room", 42, 42, "arrival", 2300,
     "At 42 m&sup2;, the second-biggest entry room in Paris before any upgrade, after Cheval Blanc."),
    (RZ, "Superior", "Executive Room", 40, 40, "guaranteed", 3100,
     "Book the Superior (35 m&sup2;) and through me it&rsquo;s an Executive, guaranteed. Even the Superior has two sinks, a tub and a separate shower."),
    (LR, "Prestige", "Prestige Room", 40, 40, "arrival", 2000,
     "Forty rooms, and even the first one is 40 m&sup2; with a tub, a double vanity and a separate shower."),
    (PA, "Superior", "Deluxe Room", 38, 38, "guaranteed", 2200,
     "Book the Superior (30 m&sup2;) and through me it&rsquo;s upgraded to a Deluxe at booking."),
    (LM, "Classic", "Superior Room", 35, 35, "guaranteed", 2100,
     "Book the Classic (30 m&sup2;) and through me it&rsquo;s upgraded to a Superior at booking."),
    (CR, "Premier", "Premier Room", 35, 35, "same", 2000,
     "On my rate the Premier costs the same as the Deluxe (32 m&sup2;), so I book the Premier. Every room comes with a butler."),
    (LU, "Grand Superior", "Grand Superior Room", 26, 38, "arrival", 2100,
     "The entry rooms vary a lot in size. For about $200 more, I&rsquo;d book the Deluxe, at 36 to 49 m&sup2;."),
    (JK, "Superior", "Superior Room", 31, 31, "arrival", 1200,
     "With only 29 rooms, upgrades are rare, so book the room you want. The Master J.K. is about 46 m&sup2;."),
]
HOW = {"guaranteed": "Upgrade guaranteed at booking", "arrival": "Upgrade on arrival, when available",
       "same": "Next room up at the same price"}
SCALE = 52  # m2 at 100% bar width


def sqft(m): return round(m * 10.764 / 5) * 5


def room_rows():
    out = ""
    for s, book, get, lo, hi, how, price, note in ROOMS:
        size = f"{lo}&ndash;{hi} m&sup2;" if lo != hi else f"{lo} m&sup2;"
        ft = f"{sqft(lo)}&ndash;{sqft(hi)} sq ft" if lo != hi else f"{sqft(lo)} sq ft"
        got = (f'Book the {book}, sleep in the <b>{get}</b>' if book.split()[0] != get.split()[0] or how != "arrival"
               else f'<b>{get}</b>')
        if how == "same":
            got = f'Book the <b>{get}</b> at the Deluxe price'
        out += (f'<div class="rg-row reveal"><a class="rg-hotel" href="{U(s)}"><img src="{g.first_img(s) or IMG("le-meurice-paris/room")}" alt="" loading="lazy" decoding="async">'
                f'<span><span class="rg-name">{NAME[s]}</span><span class="rg-price">From about ${price:,} a night</span></span></a>'
                f'<div class="rg-main"><div class="rg-bar" role="img" aria-label="{NAME[s]}: {size.replace("&ndash;", " to ").replace("&sup2;", "²")}">'
                f'<span class="rg-fill" style="width:{lo / SCALE * 100:.1f}%"></span>'
                + (f'<span class="rg-range" style="left:{lo / SCALE * 100:.1f}%;width:{(hi - lo) / SCALE * 100:.1f}%"></span>' if hi > lo else "")
                + f'<span class="rg-size" style="left:{hi / SCALE * 100:.1f}%">{size}<i>{ft}</i></span></div>'
                f'<p class="rg-got">{got} <span class="rg-how rg-{how}">{HOW[how]}</span></p>'
                f'<p class="rg-note">{note}</p></div></div>')
    return out


# ---- Keith's picks ----------------------------------------------------------------------------
# key, chip label, title, winner, winner image, why, [(slug, one-liner)], extra link
PICKS = [
    ("rooms", "Best rooms", "The best rooms", GV, "four-seasons-george-v-paris/room",
     "For classic Paris, the Four Seasons. Even the entry rooms are huge, freshly renovated and calm, with a real sitting area.",
     [(CB, "The modern pick: 45 m&sup2; from the first room, with a hammam, a tub and the Seine outside."),
      (LU, "Residential and light, and the Deluxe and above are the ones to book.")], None),
    ("atmosphere", "Lobby &amp; dining", "The best lobby and dining room", CR, "hotel-de-crillon/bar-salon",
     "For atmosphere, the Crillon: grand salons, Les Ambassadeurs and Nonos, and it always feels like something&rsquo;s happening.",
     [(LU, "Restaurants and a bar full of Parisians, with live music Thursday to Saturday."),
      (RZ, "The garden, the Salon Proust and Bar Hemingway."),
      (LM, "Breakfast under a painted ceiling, facing the Tuileries."),
      (LR, "The library bar, small and candlelit, like a private club.")], None),
    ("suites", "Best suites", "The best suite in Paris", LM, "le-meurice-paris/belle-etoile-terrace",
     "The Belle Etoile at Le Meurice: a seventh-floor penthouse with a terrace wrapping 360 degrees over the Tuileries and the Eiffel Tower.",
     [(GV, "The Penthouse, with a terrace looking straight at the Eiffel Tower."),
      (LU, "Two penthouse suites, each with its own private rooftop."),
      (BR, "Top-floor suites with Eiffel views and room to spread out.")],
     ('/le-meurice-belle-etoile-suite-paris.html', "See the Belle Etoile Suite")),
    ("eiffel", "Eiffel views", "Rooms with an Eiffel Tower view", BG, "bulgari-hotel-paris/eiffel-view",
     "Bulgari is the surest: the view is guaranteed in every Signature Suite and the Penthouse, and for other rooms I know who to ask.",
     [(GV, "The Premi&egrave;re Suite balcony shares the Penthouse view, for a fraction of the price."),
      (CR, "The signature suites, including Suite Bernstein&rsquo;s terrace."),
      (PA, "Rooms on Avenue Montaigne get a partial view; the sixth floor has real balconies.")], None),
    ("families", "Families", "The best for families", GV, "four-seasons-george-v-paris/courtyard",
     "Seventy connecting-room combinations, and through me, 30% off the second room with connecting rooms guaranteed.",
     [(LU, "Connecting rooms guaranteed at booking, a kids&rsquo; program and children&rsquo;s pool hours."),
      (BR, "The Imperial Suite opens into a three-bedroom apartment with a kitchen.")], None),
    ("food", "Food", "The best for food lovers", CB, "cheval-blanc-paris/seine-pont-neuf",
     "Four restaurants and six Michelin stars, including Langosteria with the Eiffel Tower in the windows.",
     [(GV, "Six stars of its own, at Le Cinq and L&rsquo;Orangerie."),
      (CR, "Nonos, the grill Parisians love.")], None),
    ("spa", "Spa &amp; pool", "The best spa and pool", CB, "cheval-blanc-paris/dior-spa-pool",
     "The Dior Spa and a 30-meter pool, the longest hotel pool in Paris.",
     [(LU, "A 55-foot pool and gym filled with daylight."),
      (BG, "The largest hotel gym I saw in Paris, with an ice bath and private coaching.")], None),
    ("privacy", "Privacy", "The most private", BG, "bulgari-hotel-paris/garden",
     "Seventy-six rooms, a discreet reception, and a private entrance and parking for VIPs.",
     [(LR, "Forty rooms and check-in in your suite, beside the &Eacute;lys&eacute;e Palace."),
      (JK, "Twenty-nine rooms on a quiet Left Bank street.")], None),
    ("honeymoon", "Honeymoons", "The best for a honeymoon", LM, "le-meurice-paris/junior-suite",
     "Couples I&rsquo;ve sent here have loved it: the Tuileries outside, and Paris on foot from the door.",
     [(RZ, "For the honeymoon that has to be perfect."),
      (CB, "A winter-garden junior suite on the Seine."),
      (GV, "The Premi&egrave;re Suite, with an Eiffel balcony.")],
     ("/best-honeymoon-hotels-paris.html", "See all my honeymoon picks")),
    ("first", "First trip", "The best for a first trip", LM, "le-meurice-paris/room-balcony",
     "Facing the Tuileries, with the Louvre, Place Vend&ocirc;me and the Concorde all on foot.",
     [(RZ, "The other classic first great Paris trip.")], None),
    ("second", "Second trip", "The best for a second trip", LR, "la-reserve-paris/library",
     "Forty rooms on a quiet street off the Champs-&Eacute;lys&eacute;es, for when you&rsquo;ve done the big palaces.",
     [(JK, "Live like a local in the 7th, known by name."),
      (LU, "The only palace on the Left Bank, in a real neighborhood.")], None),
    ("bar", "Bars", "The best bar", RZ, "ritz-paris/library",
     "Bar Hemingway: 26 seats, no music and the most storied bar in Paris.",
     [(LU, "Live music and a local crowd."),
      (BG, "Live music in the Golden Triangle.")], None),
    ("value", "Value", "The best value", JK, "jk-place-paris/master-jk",
     "Palace-level service in 29 rooms, from about $1,200 a night with breakfast, about half what the palaces charge.",
     [(LR, "The least expensive palace on my list, and the first room is already 40 m&sup2;."),
      (CB, "45 m&sup2; for about $500 less than the Four Seasons.")], None),
]


def picks():
    chips = "".join(f'<button type="button" class="pk-chip{" on" if i == 0 else ""}" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}">{lab}</button>'
                    for i, (k, lab, *_r) in enumerate(PICKS))
    panels = ""
    for i, (k, lab, title, s, img, why, ru, extra) in enumerate(PICKS):
        rus = "".join(f'<a class="pk-ru" href="{U(x)}"><img src="{g.first_img(x) or IMG("le-meurice-paris/room")}" alt="" loading="lazy" decoding="async">'
                      f'<span><b>{NAME[x]}</b><span>{t}</span></span></a>' for x, t in ru)
        more = f'<p class="pk-more"><a href="{extra[0]}">{extra[1]} &rarr;</a></p>' if extra else ""
        panels += (f'<article class="pk-panel{" on" if i == 0 else ""}" data-k="{k}" id="pick-{k}">'
                   f'<a class="pk-img" href="{U(s)}"><img src="{IMG(img)}" alt="{g.H[s]["plain"]}" loading="lazy" decoding="async"></a>'
                   f'<div class="pk-txt"><span class="pk-cat">{title}</span><h3 class="pk-win"><a href="{U(s)}">{NAME[s]}</a></h3>'
                   f'<p class="pk-why">{why}</p><p class="pk-also">Also great</p><div class="pk-rus">{rus}</div>{more}</div></article>')
    return (f'<div class="pk-chips" role="toolbar" aria-label="Choose a category">{chips}</div><div class="pk-panels">{panels}</div>')


CSS = """<style>
.rg-key{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:22px;font-size:.85rem;color:var(--ash)}
.rg-key span{display:inline-flex;align-items:center;gap:8px}
.rg-key i{display:inline-block;width:22px;height:8px;background:var(--brass)}.rg-key i.r{background:repeating-linear-gradient(90deg,var(--brass) 0 3px,transparent 3px 6px)}
.rg-list{margin-top:34px;border-top:1px solid rgba(0,0,0,.12)}
.rg-row{display:grid;grid-template-columns:minmax(220px,300px) 1fr;gap:16px 36px;padding:24px 0;border-bottom:1px solid rgba(0,0,0,.12);align-items:start}
.rg-hotel{display:flex;gap:14px;align-items:center;text-decoration:none;color:inherit}
.rg-hotel img{width:72px;height:72px;object-fit:cover;flex:none}
.rg-name{display:block;font-family:var(--display);font-size:1.3rem;line-height:1.15}
.rg-hotel:hover .rg-name{text-decoration:underline;text-decoration-color:var(--brass);text-underline-offset:3px}
.rg-price{display:block;font-size:.85rem;color:var(--ash);margin-top:6px;letter-spacing:.02em}
.rg-bar{position:relative;height:12px;background:rgba(0,0,0,.06);margin:10px 130px 0 0}
.rg-fill{position:absolute;left:0;top:0;bottom:0;background:var(--brass)}
.rg-range{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(90deg,var(--brass) 0 3px,transparent 3px 6px)}
.rg-size{position:absolute;top:50%;transform:translateY(-50%);padding-left:12px;white-space:nowrap;font-family:var(--display);font-size:1.15rem}
.rg-size i{font-style:normal;font-family:var(--body);font-size:.75rem;color:var(--ash);margin-left:8px}
.rg-got{margin-top:16px;font-size:.98rem}
.rg-how{display:inline-block;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;padding:3px 8px;margin-left:6px;border:1px solid currentColor;vertical-align:2px}
.rg-guaranteed,.rg-same{color:#6b5a2e}.rg-arrival{color:var(--ash)}
.rg-note{margin-top:8px;font-size:.92rem;color:var(--ash);max-width:62ch;line-height:1.55}
.rg-fine{margin-top:20px;font-size:.82rem;color:var(--ash);max-width:70ch}
@media(max-width:760px){.rg-row{grid-template-columns:1fr}.rg-hotel img{width:56px;height:56px}.rg-bar{margin-right:118px}.rg-size i{display:block;margin:2px 0 0}}
.pk-chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:28px}
.pk-chip{font:inherit;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;padding:10px 16px;border:1px solid rgba(0,0,0,.18);background:transparent;color:inherit;cursor:pointer}
.pk-chip:hover{border-color:var(--brass)}.pk-chip.on{background:var(--ink,#1d1b17);border-color:var(--ink,#1d1b17);color:#f4f1ea}
.pk-panels{margin-top:28px}
.pk-panel{display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(24px,4vw,56px);align-items:center}
.js-pk .pk-panel{display:none}.js-pk .pk-panel.on{display:grid;animation:pkin .35s ease}
.pk-panel+.pk-panel{margin-top:56px}.js-pk .pk-panel+.pk-panel{margin-top:0}
@keyframes pkin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.pk-img img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.pk-cat{font-size:.75rem;letter-spacing:.2em;text-transform:uppercase;color:var(--brass)}
.pk-win{font-family:var(--display);font-weight:400;font-size:clamp(2rem,4vw,2.8rem);line-height:1.1;margin-top:10px}
.pk-win a{color:inherit;text-decoration:none}.pk-win a:hover{text-decoration:underline;text-decoration-color:var(--brass);text-underline-offset:4px}
.pk-why{margin-top:14px;font-size:1.05rem;line-height:1.6;max-width:44ch}
.pk-also{margin-top:26px;font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:var(--ash)}
.pk-rus{margin-top:10px;border-top:1px solid rgba(0,0,0,.12)}
.pk-ru{display:flex;gap:14px;align-items:center;padding:12px 0;border-bottom:1px solid rgba(0,0,0,.12);text-decoration:none;color:inherit}
.pk-ru img{width:52px;height:52px;object-fit:cover;flex:none}
.pk-ru b{display:block;font-family:var(--display);font-weight:400;font-size:1.1rem}
.pk-ru span span{display:block;font-size:.88rem;color:var(--ash);line-height:1.45;margin-top:2px}
.pk-ru:hover b{text-decoration:underline;text-decoration-color:var(--brass);text-underline-offset:3px}
.pk-more{margin-top:18px}.pk-more a{color:var(--brass);font-size:.8rem;letter-spacing:.16em;text-transform:uppercase;text-decoration:none}
@media(max-width:760px){.pk-chips{flex-wrap:nowrap;overflow-x:auto;margin-left:calc(-1*var(--gutter,20px));margin-right:calc(-1*var(--gutter,20px));padding:0 var(--gutter,20px) 6px;scrollbar-width:none}
.pk-chip{flex:none}.pk-panel{grid-template-columns:1fr}}
</style>"""

JS = """<script>(function(){var r=document.getElementById('pk');if(!r)return;r.classList.add('js-pk');
function show(k,push){r.querySelectorAll('.pk-chip').forEach(function(c){var on=c.dataset.k===k;c.classList.toggle('on',on);c.setAttribute('aria-pressed',on)});
r.querySelectorAll('.pk-panel').forEach(function(p){p.classList.toggle('on',p.dataset.k===k)});if(push)history.replaceState(null,'','#pick-'+k);}
r.querySelectorAll('.pk-chip').forEach(function(c){c.addEventListener('click',function(){show(c.dataset.k,true)})});
var h=location.hash.replace('#pick-','');if(h&&r.querySelector('.pk-panel[data-k="'+h+'"]'))show(h,false);})();</script>"""

ROOMS_HTML = (CSS + '<section class="section" id="rooms" style="scroll-margin-top:70px;"><div class="container" style="max-width:1080px;">'
              '<div class="sec-head reveal"><span class="eyebrow">The room you actually get</span>'
              '<h2 class="display-l">What the entry price buys you</h2>'
              '<p class="deck" style="margin-top:16px; max-width:56ch;">The cheapest room at each hotel, after the upgrade you get booking through me, '
              'biggest first. The hotels&rsquo; own sizes, and a sample March night for two.</p></div>'
              '<div class="rg-key reveal"><span><i></i>Room size</span><span><i class="r"></i>Size range within the category</span></div>'
              f'<div class="rg-list">{room_rows()}</div>'
              '<p class="rg-fine">Prices are a sample one-night stay for two in March 2027 on my rates, rounded, and they move with the dates and the season. '
              'Every rate through me includes daily breakfast for two. Sizes are the hotels&rsquo; own; 1 m&sup2; is about 10.8 sq ft.</p>'
              '</div></section>')

PICKS_HTML = ('<section class="section" id="picks" style="scroll-margin-top:70px; padding-top:0;"><div class="container" id="pk">'
              '<div class="sec-head reveal"><span class="eyebrow">Keith&rsquo;s picks</span>'
              '<h2 class="display-l">The best Paris hotel for&hellip;</h2>'
              '<p class="deck" style="margin-top:16px; max-width:52ch;">Pick what matters most. One winner, and the others I&rsquo;d happily send you to.</p></div>'
              f'{picks()}</div></section>' + JS)

PAGE = {
    "slug": "paris-palace-hotels-compared",
    "date": "2026-12-06",
    "title": "Paris Palace Hotels Compared: Room Sizes, Prices and Picks (2026) | Suites With Keith",
    "headline": "Paris palace hotels compared: the room you actually get",
    "description": "Keith compares the Paris palaces and J.K. Place from his December 2026 visits: the size of the entry room you actually get through him, "
                   "from-about prices, guaranteed upgrades, and the best hotel for rooms, suites, Eiffel views, families, food, spa and more.",
    "og_image": "/images/hotels/four-seasons-george-v-paris/room.jpg",
    "hero_images": [
        {"src": IMG("four-seasons-george-v-paris/room"), "alt": "A Premier Room at the Four Seasons George V, in cream and champagne"},
        {"src": IMG("cheval-blanc-paris/bedroom"), "alt": "A bedroom at Cheval Blanc Paris"},
        {"src": IMG("hotel-de-crillon/bar-salon"), "alt": "The bar salon at the H&ocirc;tel de Crillon"},
    ],
    "eyebrow": "Paris &middot; Compared",
    "h1": "The Paris palaces, <em style=\"font-style:italic; color:inherit;\">compared</em>",
    "sub": "What you actually get at each hotel for the entry price, and my pick for every kind of trip, from my December 2026 stays and site visits.",
    "stamp": "Updated December 2026",
    "deck": "A night at a Paris palace costs about the same everywhere. The room you get for it doesn&rsquo;t.",
    "intro": [
        "At the Four Seasons the entry price is near the top of the list, but the room is huge, almost a junior suite with a proper sofa. "
        "Elsewhere you can pay nearly as much for a room where two people and their luggage are a squeeze. And booking through me often changes the answer: "
        "at five of these hotels the room you book is upgraded the moment you book it.",
        "So here&rsquo;s every hotel side by side: the room you actually sleep in, how big it is and roughly what it costs. Then my pick for each kind of trip.",
    ],
    "sections": [
        {"kind": "short_answer", "title": "The short answer", "rows": [
            {"label": "Biggest entry room", "name": "Four Seasons George V", "href": U(GV), "text": ", 38 to 50 m&sup2; after the upgrade through me."},
            {"label": "Best rooms, modern", "name": "Cheval Blanc", "href": U(CB), "text": ", 45 m&sup2; from the first room, for about $500 less."},
            {"label": "Best atmosphere", "name": "H&ocirc;tel de Crillon", "href": U(CR), "text": ", then Lutetia, the Ritz, Le Meurice and La R&eacute;serve."},
            {"label": "Best value", "name": "J.K. Place", "href": U(JK), "text": ", palace service in 29 rooms, from about $1,200."},
        ]},
        {"kind": "raw", "html": ROOMS_HTML},
        {"kind": "raw", "html": PICKS_HTML},
        {"kind": "tiles", "eyebrow": "Head-to-head", "title": "Deciding between two?", "items": [
            {"href": f"/{slug}.html", "names": f"{g.H[a]['name']} or {g.H[b]['name']}", "q": "My side-by-side from both visits.", "go": "Compare"}
            for slug, a, b in g.VS]},
    ],
    "faq": [
        ("Which Paris palace has the biggest entry room?",
         "The Four Seasons George V. Booked through me, the Superior is upgraded to a Deluxe at booking, 38 to 50 m&sup2; (about 410 to 540 sq ft). "
         "Cheval Blanc&rsquo;s entry room is 45 m&sup2; before any upgrade, and Le Bristol&rsquo;s is 45 m&sup2; after the upgrade through me."),
        ("Do you get an upgrade booking a Paris palace through an advisor?",
         "At the Ritz, Le Meurice, the Plaza Ath&eacute;n&eacute;e, the Four Seasons George V and Le Bristol, booking through me upgrades your room "
         "one category at the time of booking, guaranteed. At the Crillon the next room up costs the same on my rate. Elsewhere you get an upgrade on arrival when one is free, plus breakfast for two every day."),
        ("How much does a night at a Paris palace cost?",
         "For a sample March night for two through me: from about $2,000 at La R&eacute;serve and the Crillon, about $2,100 to $2,300 at Le Meurice, Lutetia, the Plaza Ath&eacute;n&eacute;e, Cheval Blanc and Bulgari, "
         "about $2,500 at Le Bristol, about $2,800 at the Four Seasons George V and about $3,100 at the Ritz. J.K. Place starts at about $1,200."),
        ("Which Paris hotel has the best lobby and restaurants?",
         "For atmosphere, the H&ocirc;tel de Crillon, then Lutetia, the Ritz, Le Meurice and La R&eacute;serve. For food alone, Cheval Blanc and the Four Seasons George V, with six Michelin stars each."),
        ("Is the Four Seasons George V worth the price?",
         "If space matters, yes. It costs more to get in the door than most palaces, but the room you get is the largest I&rsquo;ve seen at that level in Paris, "
         "and families get 30% off a second room through me."),
    ],
    "inquire": {"title": "Not sure which room is right?", "deck": "Tell me who&rsquo;s traveling and when, and I&rsquo;ll price the room I&rsquo;d book at each.",
                "subject": "Inquiry: Paris palaces compared", "hotel": "Paris", "when": "March 2027 &middot; 4 nights",
                "details": "2 adults &middot; want the biggest room",
                "links": [("The Paris guide", "/paris.html"), ("Honeymoon hotels", "/best-honeymoon-hotels-paris.html")]},
    "sticky": "Help me choose",
}
