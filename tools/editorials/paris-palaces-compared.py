"""Paris palaces (+ J.K. Place) compared: the room you actually get, from-about prices and Keith's picks.

Sizes are the hotels' own stated sizes (Fora room descriptions; Ritz and Bulgari from the hotels' sites).
Prices are a sample one-night stay for two in March 2027 on Keith's rates (Fora search, Dec 2026),
rounded to the nearest $100 and shown only as "from about".
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import paris_guide as g  # noqa: E402
import compare_kit as kit  # noqa: E402

CR, RZ, LM, PA, GV, BG, BR, LR, CB, LU, JK, FQ = g.CR, g.RZ, g.LM, g.PA, g.GV, g.BG, g.BR, g.LR, g.CB, g.LU, g.JK, g.FQ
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
    (FQ, "Superior", "Deluxe Room", 37, 37, "guaranteed", 1400,
     "Book the Superior and through me it&rsquo;s upgraded to a Deluxe at booking. The lowest price of any palace on the list, by about $600."),
    (LM, "Classic", "Superior Room", 35, 35, "guaranteed", 2100,
     "Book the Classic (30 m&sup2;) and through me it&rsquo;s upgraded to a Superior at booking."),
    (CR, "Deluxe", "Premier Room", 35, 35, "same", 2000,
     "On my rate the Premier costs the same as the Deluxe (32 m&sup2;), so I book the Premier. Every room comes with a butler."),
    (LU, "Grand Superior", "Grand Superior Room", 26, 38, "arrival", 2100,
     "The entry rooms vary a lot in size. For about $200 more, I&rsquo;d book the Deluxe, at 36 to 49 m&sup2;."),
    (JK, "Superior", "Superior Room", 31, 31, "arrival", 1200,
     "With only 29 rooms, upgrades are rare, so book the room you want. The Master J.K. is about 46 m&sup2;."),
]
# ---- Keith's picks ----------------------------------------------------------------------------
# key, chip label, title, winner, winner image, why, [(slug, one-liner)], extra link
PICKS = [
    ("allround", "All-rounder", "The best all-rounder", GV, "four-seasons-george-v-paris/lobby-roses",
     "Freshly renovated, with six Michelin stars, two spa pools, 70 connecting-room options and Eiffel views if you know how to ask.",
     [(CB, "The best rooms in Paris, with the Seine outside.")], None),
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
     [(GV, "Six stars of its own, at Le Cinq, L&rsquo;Orangerie and Le George."),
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
    ("leftbank", "Left Bank", "The best on the Left Bank", LU, "mandarin-oriental-lutetia/left-bank-street",
     "The only palace on this side of the river, in a real neighborhood, with Saint-Germain on the doorstep.",
     [(JK, "Twenty-nine rooms in the 7th, a coffee with the manager at check-in.")], None),
    ("scene", "See &amp; be seen", "The best to see and be seen", PA, "hotel-plaza-athenee-paris/courtyard-ice-rink",
     "Avenue Montaigne, the red awnings and a courtyard people dress up for.",
     [(LU, "Restaurants and a bar full of Parisians, with live music Thursday to Saturday."),
      (FQ, "The brasserie on the Champs-&Eacute;lys&eacute;es, with live music on weekend evenings.")], None),
    ("garden", "Garden", "The best garden", BR, "le-bristol-paris/facade",
     "About 12,000 square feet, with lunch, dinner and tea outside from April to October.",
     [(BG, "A garden, rare in the Golden Triangle.")], None),
    ("bar", "Bars", "The best bar", RZ, "ritz-paris/library",
     "Bar Hemingway: 26 seats, no music and the most storied bar in Paris.",
     [(LU, "Live music and a local crowd."),
      (BG, "Live music in the Golden Triangle.")], None),
    ("value", "Value", "The best value", FQ, "hotel-barriere-fouquets-paris/champs-elysees-view",
     "The newest palace and the best priced, from about $1,400 a night through me, with a 37 m&sup2; first room upgraded at booking, breakfast and a dining credit.",
     [(JK, "Palace-level service in 29 rooms, from about $1,200, though not a palace."),
      (LR, "From about $2,000, and the first room is already 40 m&sup2;."),
      (CB, "45 m&sup2; for about $500 less than the Four Seasons.")], None),
]


THUMB = lambda s: g.first_img(s) or IMG("le-meurice-paris/room")
ROOMS_HTML = (kit.CSS + '<section class="section" id="rooms" style="scroll-margin-top:70px;"><div class="container" style="max-width:1080px;">'
              '<div class="sec-head reveal"><span class="eyebrow">The room you actually get</span>'
              '<h2 class="display-l">What the entry price buys you</h2>'
              '<p class="deck" style="margin-top:16px; max-width:56ch;">The cheapest room at each hotel, after the upgrade you get booking through me, '
              'biggest first. The hotels&rsquo; own sizes, and a sample March night for two.</p></div>'
              '<div class="rg-key reveal"><span><i></i>Room size</span><span><i class="r"></i>Size range within the category</span></div>'
              + kit.rooms(ROOMS, lambda s: NAME[s], U, THUMB, scale=52) +
              '<p class="rg-fine">Prices are a sample one-night stay for two in March 2027 on my rates, rounded, and they move with the dates and the season. '
              'Every rate through me includes daily breakfast for two. Sizes are the hotels&rsquo; own; 1 m&sup2; is about 10.8 sq ft.</p>'
              '</div></section>')

PICKS_HTML = ('<section class="section" id="picks" style="scroll-margin-top:70px; padding-top:0;"><div class="container" id="pk">'
              '<div class="sec-head reveal"><span class="eyebrow">Keith&rsquo;s picks</span>'
              '<h2 class="display-l">The best Paris hotel for&hellip;</h2>'
              '<p class="deck" style="margin-top:16px; max-width:52ch;">Pick what matters most. One winner, and the others I&rsquo;d happily send you to.</p></div>'
              + kit.picks(PICKS, lambda s: NAME[s], U, THUMB, IMG) + '</div></section>' + kit.JS)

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
        "at six of these hotels the room you book is upgraded the moment you book it.",
        "So here&rsquo;s every hotel side by side: the room you actually sleep in, how big it is and roughly what it costs. Then my pick for each kind of trip.",
    ],
    "sections": [
        {"kind": "short_answer", "title": "The short answer", "rows": [
            {"label": "Biggest entry room", "name": "Four Seasons George V", "href": U(GV), "text": ", 38 to 50 m&sup2; after the upgrade through me."},
            {"label": "Best rooms, modern", "name": "Cheval Blanc", "href": U(CB), "text": ", 45 m&sup2; from the first room, for about $500 less."},
            {"label": "Best atmosphere", "name": "H&ocirc;tel de Crillon", "href": U(CR), "text": ", then Lutetia, the Ritz, Le Meurice and La R&eacute;serve."},
            {"label": "Best value", "name": "Fouquet&rsquo;s", "href": U(FQ), "text": ", the newest palace, from about $1,400 with a 37 m&sup2; room upgraded at booking."},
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
         "At the Ritz, Le Meurice, the Plaza Ath&eacute;n&eacute;e, the Four Seasons George V, Le Bristol and Fouquet&rsquo;s, booking through me upgrades your room "
         "one category at the time of booking, guaranteed. At the Crillon the next room up costs the same on my rate. Elsewhere you get an upgrade on arrival when one is free, plus breakfast for two every day."),
        ("How much does a night at a Paris palace cost?",
         "For a sample March night for two through me: from about $1,400 at Fouquet&rsquo;s, the best-priced palace; about $2,000 at La R&eacute;serve and the Crillon, about $2,100 to $2,300 at Le Meurice, Lutetia, the Plaza Ath&eacute;n&eacute;e, Cheval Blanc and Bulgari, "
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
