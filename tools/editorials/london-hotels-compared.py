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
    ("history", "History", "The best for history", OWO, "raffles-london-owo/grand-staircase",
     "The Old War Office, where Churchill worked and the Secret Service was born, with daily history tours.",
     [(WALD, "Inside Admiralty Arch, looking down The Mall to Buckingham Palace. Opening 2027."),
      (GOR, "Four generations of the Goring family, by Buckingham Palace.")], None),
    ("spa", "Spa &amp; gym", "The best spa and gym", CORI, "corinthia-london/spa-bathroom",
     "Biome spreads over four floors, with complimentary classes and a 24-hour gym with squat racks, a track and recovery tech.",
     [(OWO, "27,000 square feet of spa, with a 20-meter pool."),
      (EMORY, "The best wellness programming in London.")], None),
    ("design", "Modern design", "The best modern design", EMORY, "the-emory/suite-park-view",
     "Calm and minimal, and every room is a suite.",
     [(CHAN, "Grand and full of art, on Grosvenor Square."),
      (MOM, "Fifty rooms, hand-painted walls and a Rolls-Royce house car.")], None),
    ("dining", "Dining", "The best for food", CONN, "the-connaught/restaurant-booth",
     "H&eacute;l&egrave;ne Darroze&rsquo;s three stars, the Grill&rsquo;s tableside steak Diane, Jean-Georges, and the Connaught Bar.",
     [(OWO, "Nine restaurants and three bars inside the Old War Office."),
      (DOR, "Three stars for Alain Ducasse, and the Grill."),
      (SAVOY, "Four restaurants, including the Savoy Grill, open since 1905.")], None),
    ("bars", "Bars", "The best bar", CONN, "the-connaught/bar",
     "The martini trolley, and the line out front, are a London ritual.",
     [(SAVOY, "The American Bar, on the World&rsquo;s 50 Best list, with live music from 6:30pm."),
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

ROOMS = []  # filled from the Fora search

ROOMS_HTML = ""
PICKS_HTML = ('<section class="section" id="picks" style="scroll-margin-top:70px; padding-top:0;"><div class="container" id="pk">'
              '<div class="sec-head reveal"><span class="eyebrow">Keith&rsquo;s picks</span>'
              '<h2 class="display-l">The best London hotel for&hellip;</h2>'
              '<p class="deck" style="margin-top:16px; max-width:52ch;">Pick what matters most. One winner, and the others I&rsquo;d happily send you to.</p></div>'
              + kit.picks(PICKS, NAME, U, THUMB, IMG) + '</div></section>' + kit.JS)
