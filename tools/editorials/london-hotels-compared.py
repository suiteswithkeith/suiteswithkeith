"""London luxury hotels compared: the room you actually get, from-about prices and Keith's picks.

Sizes are the hotels' own stated sizes (Fora room descriptions, else the hotel's site). Prices are a sample
one-night stay for two in March 2027 on Keith's rates (Fora search, Dec 2026), rounded, shown only as "from about".
Picks follow Keith's London awards on london.html.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import compare_kit as kit  # noqa: E402

HL = json.loads(re.search(r'<script type="application/json" id="hl-data">(.*?)</script>',
                          (ROOT / "london.html").read_text(), re.S).group(1))

MOHP, DOR, PL45, EMORY, LANES, CLAR, CONN = ("mandarin-oriental-hyde-park-london", "the-dorchester-london", "45-park-lane-london",
                                             "the-emory-london", "lanesborough-london", "claridges-london", "connaught-london")
HAM, SOHO, NEWMAN, BROAD, OWO, WALD, CORI = ("ham-yard-hotel-london", "the-soho-hotel-london", "the-newman-london", "broadwick-soho-london",
                                             "raffles-london-owo", "waldorf-astoria-london-admiralty-arch", "corinthia-london")
CHAN, MOM, SAVOY, ROSE, PEN, CAD, BERK = ("the-chancery-rosewood-london", "mandarin-oriental-mayfair-london", "the-savoy-london",
                                          "rosewood-london", "the-peninsula-london", "the-cadogan-london", "the-berkeley-london")
GOR, STC, CAMB = "the-goring-london", "st-clement-london", "cambridge-house-london"

SHORT = {OWO: "Raffles at The OWO", WALD: "Waldorf Astoria Admiralty Arch", HAM: "Ham Yard", CORI: "Corinthia"}


def NAME(s): return SHORT.get(s) or HL[s]["name"]
def U(s): return f"/hotels/{s}.html"
def IMG(p): return f"/images/hotels/{p}.jpg"
def THUMB(s): return HL[s]["img"] or None


MOM_PH = ("/mandarin-oriental-mayfair-penthouse-london.html", "The Mayfair Penthouse", IMG("mandarin-oriental-mayfair/residence-living-room"))
CHAN_RES = ("/chancery-rosewood-residences-london.html", "The Chancery Rosewood Residences", IMG("the-chancery-rosewood/residence-living-room"))

# key, chip, title, winner, image, why, [(slug or (href, label, img), line)], (href, text) or None
PICKS = [
    ("hyde-park", "Hyde Park", "The best for Hyde Park", MOHP, "mandarin-oriental-hyde-park/exterior-park",
     "Right on the park, with alfresco dining on it in summer, and Harrods and Harvey Nichols on foot.",
     [(DOR, "Park Lane grandeur, with the park across the road."),
      (PL45, "Every room faces Hyde Park, and through me the park view is guaranteed."),
      (EMORY, "All suites, and the best park views come from the corner suites.")], None),
    ("mayfair", "Classic Mayfair", "The best of classic Mayfair", CLAR, "claridges/staircase",
     "Art Deco or contemporary floors, Dante and a spa dug by hand.",
     [(CONN, "Quieter and clubbier, with the best food in Mayfair.")], None),
    ("service", "Service", "The best service", DOR, "the-dorchester/suite-living-welcome",
     "A seamstress hemmed my trousers in two hours on a Saturday, in-room dining arrived in 25 minutes, and my butler would do anything I wished, so long as it was legal.",
     [(LANES, "A butler for every room, and they mean it."),
      (PL45, "Forty-five rooms, and they remember everything.")], None),
    ("cool", "Cool neighborhood", "The best for younger couples", HAM, "ham-yard/rooftop",
     "A calm village between Soho and Mayfair, with a rooftop, a cinema and a bowling alley.",
     [(SOHO, "Surrounded by theaters, and quiet inside."),
      (NEWMAN, "Fitzrovia, with a penthouse and a 130 m&sup2; rooftop terrace."),
      (BROAD, "Maximalist and young, with Warhol pieces on the walls.")], None),
    ("knightsbridge", "Knightsbridge", "The best for buzz in Knightsbridge", BERK, "the-berkeley/bar-mural",
     "The livelier Maybourne, with The Emory&rsquo;s wellness floors next door.",
     [(MOHP, "Hyde Park on one side, Harvey Nichols on the other."),
      (CAD, "Quiet, residential Chelsea, with the shopping on your doorstep.")], None),
    ("history", "History", "The best for history", OWO, "raffles-london-owo/grand-staircase",
     "The Old War Office, where Churchill worked and the Secret Service was born, with daily history tours.",
     [(WALD, "Inside Admiralty Arch, looking down The Mall to Buckingham Palace. Opening 2027."),
      (GOR, "Four generations of the Goring family, by Buckingham Palace.")], None),
    ("art", "Art lovers", "The best for art lovers", BROAD, "broadwick-soho/exterior",
     "Maximalist and young, with Warhol pieces on the walls.",
     [(CHAN, "Grand and full of art, on Grosvenor Square.")], None),
    ("theater", "Theater", "The best for a theater weekend", SOHO, "the-soho-hotel/living-room-library",
     "Surrounded by theaters, and quiet inside.",
     [(HAM, "A calm village between Soho and Mayfair."),
      (STC, "Walk to the West End theaters and Covent Garden.")], None),
    ("spa", "Spa &amp; gym", "The best spa and gym", CORI, "corinthia-london/spa-bathroom",
     "Biome spreads over four floors, with complimentary classes and a 24-hour gym with squat racks, a track and recovery tech.",
     [(OWO, "27,000 square feet of spa, with a 20-meter pool."),
      (EMORY, "The best wellness programming in London.")], None),
    ("design", "Modern design", "The best modern design", EMORY, "the-emory/suite-park-view",
     "Calm and minimal, and every room is a suite.",
     [(STC, "Nick Jones&rsquo;s new hotel on the Thames, and one of the best modern hotels in London."),
      (CHAN, "Grand and full of art, on Grosvenor Square."),
      (MOM, "Fifty rooms, hand-painted walls and a Rolls-Royce house car.")], None),
    ("dining", "Dining", "The best for food", CONN, "the-connaught/restaurant-booth",
     "H&eacute;l&egrave;ne Darroze&rsquo;s three stars, the Grill&rsquo;s tableside steak Diane, Jean-Georges, and the Connaught Bar.",
     [(STC, "A small dining room of about 30 seats, every table turned toward the Thames."),
      (OWO, "Nine restaurants and three bars inside the Old War Office."),
      (DOR, "Three stars for Alain Ducasse, and the Grill."),
      (SAVOY, "Four restaurants, including the Savoy Grill, open since 1905.")], None),
    ("bars", "Bars", "The best bar", CONN, "the-connaught/bar",
     "The martini trolley, and the line out front, are a London ritual.",
     [(STC, "Bobbi&rsquo;s Bar: a fun vibe, with wonderful snacks, drinks and service."),
      (SAVOY, "The American Bar, on the World&rsquo;s 50 Best list, with live music from 6:30pm."),
      (ROSE, "Another World&rsquo;s 50 Best bar. Book a table for your first night.")], None),
    ("tea", "Afternoon tea", "The best afternoon tea", DOR, "the-dorchester/promenade-tea",
     "The Promenade is the quintessential London tea.",
     [(LANES, "Afternoon tea is a signature, and it&rsquo;s the official Bridgerton partner."),
      (CHAN, "My other favorite tea in Mayfair.")], None),
    ("first", "First trip", "The best for a first trip", ROSE, "rosewood-london/exterior-christmas",
     "Classic, central and generous, with big rooms and a great bar.",
     [(SAVOY, "The Thames, the theaters and Covent Garden on foot."),
      (DOR, "Classic London, done perfectly.")], None),
    ("families", "Families", "The best for families", SAVOY, "the-savoy/suite-river-view",
     "The Grand River View Suite sleeps five, and sightseeing from bed is the point.",
     [(ROSE, "Big rooms, and a one-bedroom suite that&rsquo;s massive."),
      (MOHP, "Hyde Park as your back garden."),
      (LANES, "The Royal Suite runs to seven bedrooms, with a butler for everyone.")], None),
    ("river", "River views", "The best river views", SAVOY, "the-savoy/suite-bedroom-river",
     "Half the rooms face the Thames, with the London Eye out the window.",
     [(CORI, "Seven penthouses, one with a full river view."),
      (STC, "Fifteen River Lofts on the Thames.")], None),
    ("privacy", "Privacy", "The most private", CONN, "the-connaught/entrance-christmas",
     "It feels like a private members&rsquo; club; I spotted two famous faces in one visit.",
     [(PEN, "Some of the largest penthouses I&rsquo;ve seen, with private entrances."),
      (PL45, "Forty-five rooms, and they remember everything.")], None),
    ("small", "Small &amp; personal", "The best small hotel", PL45, "45-park-lane/suite-park-view",
     "Forty-five rooms, and they remember everything.",
     [(MOM, "Fifty rooms, seven to nine per floor."),
      (CAD, "Fifty-four rooms in residential Chelsea, personal and never crowded.")], None),
    ("value", "Value", "The best value", STC, "st-clement/loft-view",
     "Snacks, soft drinks, tea and coffee in every room, plus laundry and pressing, all included, plus Thames views.",
     [(EMORY, "The full minibar, alcohol included, plus a bottle of wine or champagne every day.")], None),
    ("penthouses", "Penthouses", "The best penthouses and residences", MOM_PH, "mandarin-oriental-mayfair/residence-living-room",
     "The four-bedroom Mayfair Penthouse, with 2,500 square feet of terraces.",
     [(CHAN_RES, "Residences with their own kitchens, on Grosvenor Square."),
      (PEN, "Some of the largest penthouses I&rsquo;ve seen, with private entrances.")],
     ("/luxury-villas.html", "See all my penthouses and villas")),
    ("christmas", "Christmas", "The best at Christmas", CLAR, "claridges/exterior-christmas",
     "The facade and the designer tree are an event every year.",
     [(DOR, "The Park Lane facade in full Christmas dress."),
      (BERK, "A Christmas rooftop in Knightsbridge.")], None),
    ("new", "New openings", "The best new hotels", STC, "st-clement/lounge-fireplace",
     "Nick Jones&rsquo;s 2026 hotel on the Thames, with service far more polished than a hotel this new should have.",
     [(CAMB, "A restored Piccadilly mansion from Auberge, with first stays from April 2027."),
      (WALD, "Inside Admiralty Arch, opening 2027.")], None),
]

# key, room you book, room you get, min m2, max m2, how, from-about $, note
ROOMS = [
    (PEN, "Deluxe", "Premier Room", 51, 54, "guaranteed", 1300,
     "Book the Deluxe and through me it&rsquo;s upgraded to a Premier at booking. The biggest first rooms in London, and among the least expensive of the big hotels."),
    (CHAN, "Grosvenor Junior Suite", "Mayfair Junior Suite", 53, 57, "same", 2100,
     "Every room is a junior suite or bigger. On my rate the Mayfair Junior Suite costs the same as the Grosvenor, so I book the Mayfair."),
    (EMORY, "", "Courtyard Studio", 50, 50, "suite", 1200,
     "Every room is a suite, the first one is 50 m&sup2;, and the full minibar, alcohol included, comes with it."),
    (SOHO, "", "Deluxe Room", 48, 48, "arrival", 900,
     "The surprise of the list: Kit Kemp&rsquo;s first rooms are 48 m&sup2;, with warehouse windows and a super king bed."),
    (STC, "", "Bedroom", 45, 45, "arrival", 1000,
     "Even the first room is 45 m&sup2;, with the minibar, snacks, laundry and pressing included."),
    (PL45, "Deluxe", "Hyde Park Balcony Room", 42, 42, "guaranteed", 1300,
     "Book the Deluxe (36 m&sup2;) and through me it&rsquo;s upgraded at booking to a room with its own balcony over Hyde Park."),
    (CORI, "", "Deluxe Room", 39, 39, "arrival", 1400,
     "The entry room is 39 m&sup2;, with a balcony."),
    (DOR, "Classic", "Superior Room", 39, 39, "guaranteed", 1400,
     "Book the Classic (34 m&sup2;) and through me it&rsquo;s upgraded to a Superior at booking."),
    (BERK, "", "Superior Room", 37, 37, "arrival", 1000,
     "A generous first room for Knightsbridge. The Berkeley Room (40 m&sup2;) is about $100 more."),
    (CLAR, "", "Superior Room", 35, 35, "arrival", 1300,
     "The Mayfair Room, next up, comes in traditional or Art Deco style, for about $150 more."),
    (MOHP, "", "Superior Room", 34, 34, "arrival", 1100,
     "It faces the inner courtyard. For Hyde Park out the window, the Hyde Park Room is about $400 more."),
    (MOM, "", "Deluxe Room", 33, 33, "arrival", 1300,
     "Fifty rooms, seven to nine per floor. The Studio (38 m&sup2;) is about $200 more."),
    (OWO, "", "Classic Room", 31, 31, "arrival", 1100,
     "Every room, even the first, comes with a butler."),
    (HAM, "", "Superior Room", 31, 31, "arrival", 900,
     "Shower only. The Luxury Room (36 m&sup2;, with a king) is about $100 more."),
    (ROSE, "Deluxe", "Executive King", 31, 31, "same", 800,
     "On my rate the Executive costs the same as the Deluxe (29 m&sup2;), so I book the Executive. The least expensive way into a big London hotel."),
    (CONN, "", "Courtyard Superior Room", 29, 29, "arrival", 1200,
     "It faces the inner courtyard. The Superior, redesigned by Guy Oliver, is about $100 more."),
    (SAVOY, "", "Superior Queen", 27, 27, "arrival", 1100,
     "A queen bed. Half the rooms face the Thames, so a river-view room is the one I&rsquo;d book."),
    (NEWMAN, "", "Classic Room", 27, 27, "arrival", 900,
     "A queen bed. The Penthouse is the showstopper here."),
    (CAD, "", "Superior Room", 26, 26, "arrival", 1200,
     "Only seven rooms here are entry and superior rooms; most of the hotel is generous rooms and suites."),
    (LANES, "", "Deluxe Room", 26, 26, "arrival", 1300,
     "Every guest gets a butler. For more space, the Executive (32 m&sup2;) is about $200 more."),
    (GOR, "", "Superior Room", 25, 25, "arrival", 900,
     "A double bed. The Executive, with a king, is about $600 more."),
    (BROAD, "", "Standard Double", 17, 18, "arrival", 700,
     "Small, as Soho rooms go. The Luxury Room (21 to 24 m&sup2;) is about $100 more."),
]

ROOMS_HTML = (kit.CSS + '<section class="section" id="rooms" style="scroll-margin-top:70px;"><div class="container" style="max-width:1080px;">'
              '<div class="sec-head reveal"><span class="eyebrow">The room you actually get</span>'
              '<h2 class="display-l">What the entry price buys you</h2>'
              '<p class="deck" style="margin-top:16px; max-width:56ch;">The first room at each hotel, after any upgrade you get booking through me, '
              'biggest first. The hotels&rsquo; own sizes, and a sample March night for two.</p></div>'
              '<div class="rg-key reveal"><span><i></i>Room size</span><span><i class="r"></i>Size range within the category</span></div>'
              + kit.rooms(ROOMS, NAME, U, THUMB, scale=58) +
              '<p class="rg-fine">Prices are a sample one-night stay for two in March 2027 on my rates, rounded, and they move with the dates and the season. '
              'Every rate through me includes daily breakfast for two. Sizes are the hotels&rsquo; own; 1 m&sup2; is about 10.8 sq ft. '
              'Cambridge House and the Waldorf Astoria Admiralty Arch open in 2027.</p>'
              '</div></section>')

PICKS_HTML = ('<section class="section" id="picks" style="scroll-margin-top:70px; padding-top:0;"><div class="container" id="pk">'
              '<div class="sec-head reveal"><span class="eyebrow">Keith&rsquo;s picks</span>'
              '<h2 class="display-l">The best London hotel for&hellip;</h2>'
              '<p class="deck" style="margin-top:16px; max-width:52ch;">Pick what matters most. One winner, and the others I&rsquo;d happily send you to.</p></div>'
              + kit.picks(PICKS, NAME, U, THUMB, IMG) + '</div></section>' + kit.JS)

def _vs_title(slug):
    t = re.search(r"<title>(.*?)</title>", (ROOT / f"{slug}.html").read_text()).group(1)
    return t.split(" | ")[0].split(":")[0].replace("&amp;", "&")


VS = ['45-park-lane-vs-the-dorchester', 'claridges-vs-the-connaught', 'claridges-vs-the-dorchester', 'the-connaught-vs-the-dorchester', 'mandarin-oriental-hyde-park-vs-the-emory', 'the-savoy-vs-the-dorchester', 'corinthia-london-vs-raffles-london-owo', 'rosewood-london-vs-the-savoy', 'the-lanesborough-vs-the-peninsula-london', 'the-soho-hotel-vs-ham-yard-hotel']

PAGE = {
    "slug": "london-hotels-compared",
    "date": "2026-12-06",
    "title": "London Luxury Hotels Compared: Room Sizes, Prices and Picks (2026) | Suites With Keith",
    "headline": "London luxury hotels compared: the room you actually get",
    "description": "Keith compares 22 London luxury hotels from his 2026 stays and site visits: the size of the first room you actually get through him, "
                   "from-about prices, guaranteed upgrades, and the best hotel for Hyde Park, Mayfair, service, dining, families, river views and more.",
    "og_image": "/images/hotels/the-emory/suite-park-view.jpg",
    "hero_images": [
        {"src": IMG("the-emory/suite-park-view"), "alt": "A suite with a Hyde Park view at The Emory"},
        {"src": IMG("the-savoy/suite-river-view"), "alt": "A suite at The Savoy looking over the Thames"},
        {"src": IMG("the-dorchester/promenade-tea"), "alt": "Afternoon tea in the Promenade at The Dorchester"},
    ],
    "eyebrow": "London &middot; Compared",
    "h1": "London&rsquo;s best hotels, <em style=\"font-style:italic; color:inherit;\">compared</em>",
    "sub": "What you actually get at each hotel for the entry price, and my pick for every kind of trip, from my 2026 stays and site visits.",
    "stamp": "Updated December 2026",
    "deck": "In London, the first room can be 17 square meters or 54, and the price doesn&rsquo;t always tell you which.",
    "intro": [
        "The Peninsula&rsquo;s first room is three times the size of Broadwick Soho&rsquo;s, and through me it&rsquo;s upgraded again at booking. "
        "The Soho Hotel&rsquo;s is bigger than the Dorchester&rsquo;s for about $500 less. Some of the most famous names start with rooms where two people and their luggage are a squeeze.",
        "So here&rsquo;s every hotel I&rsquo;ve seen in London side by side: the room you actually sleep in, how big it is and roughly what it costs. Then my pick for each kind of trip.",
    ],
    "sections": [
        {"kind": "short_answer", "title": "The short answer", "rows": [
            {"label": "Biggest first room", "name": "The Peninsula", "href": U(PEN), "text": ", 51 to 54 m&sup2; after the upgrade through me, from about $1,300."},
            {"label": "Every room a suite", "name": "The Emory", "href": U(EMORY), "text": ", 50 m&sup2; from the first room, with the minibar included."},
            {"label": "The surprise", "name": "The Soho Hotel", "href": U(SOHO), "text": ", 48 m&sup2; from about $900."},
            {"label": "Best value", "name": "St. Clement", "href": U(STC), "text": ", 45 m&sup2; with the minibar, laundry and pressing included."},
        ]},
        {"kind": "raw", "html": ROOMS_HTML},
        {"kind": "raw", "html": PICKS_HTML},
        {"kind": "tiles", "eyebrow": "Head-to-head", "title": "Deciding between two?", "items": [
            {"href": f"/{v}.html", "names": _vs_title(v), "q": "My side-by-side from both visits.", "go": "Compare"} for v in VS]},
    ],
    "faq": [
        ("Which London luxury hotel has the biggest standard room?",
         "The Peninsula. Its first rooms are 51 to 53 m&sup2; (about 550 to 570 sq ft), and booked through me the Deluxe is upgraded to a Premier at booking. "
         "The Chancery Rosewood and The Emory are all suites, from 53 and 50 m&sup2;, and The Soho Hotel starts at 48 m&sup2;."),
        ("Which London hotels guarantee an upgrade when you book through an advisor?",
         "The Dorchester, 45 Park Lane and The Peninsula: booked through me, your room is upgraded one category at the time of booking. "
         "At Rosewood London and The Chancery Rosewood the next room up costs the same on my rate. Elsewhere you get an upgrade on arrival when one is free, plus breakfast for two every day."),
        ("How much does a night at a London luxury hotel cost?",
         "For a sample March night for two through me: from about $700 at Broadwick Soho, $800 at Rosewood London and $900 at The Goring, The Soho Hotel, Ham Yard and The Newman; "
         "about $1,000 to $1,400 at most of the big Mayfair and Knightsbridge hotels; and about $2,100 at The Chancery Rosewood."),
        ("Which London hotel has the smallest rooms?",
         "Of the hotels I recommend, Broadwick Soho (from 17 m&sup2;), then The Goring, The Lanesborough and The Cadogan (about 25 to 26 m&sup2;). They&rsquo;re lovely hotels; for two people and luggage, I&rsquo;d book a category up."),
        ("Which is the best hotel in London?",
         "It depends on the trip: The Dorchester for service, The Connaught for food and privacy, Mandarin Oriental Hyde Park for the park, The Savoy for the river and families, and The Emory for modern design. "
         "Tell me who&rsquo;s traveling and I&rsquo;ll match you."),
    ],
    "inquire": {"title": "Not sure which room is right?", "deck": "Tell me who&rsquo;s traveling and when, and I&rsquo;ll price the room I&rsquo;d book at each.",
                "subject": "Inquiry: London hotels compared", "hotel": "London", "when": "May 2027 &middot; 4 nights",
                "details": "2 adults &middot; want a big room",
                "links": [("The London guide", "/london.html"), ("Paris, compared", "/paris-palace-hotels-compared.html")]},
    "sticky": "Help me choose",
}
