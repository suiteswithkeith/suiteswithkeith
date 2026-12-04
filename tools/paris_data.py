#!/usr/bin/env python3
"""Paris buildout, December 2026: reviews, comparisons and Quick answers.

Writes into phase1/src/data/hotels.json (Crillon rewritten in place, Cheval Blanc moved
from a brief to a full review on the same URL, Lutetia and J.K. Place new),
phase1/src/data/versus.json (+ .astro pages), tools/paris_quick_answers.json and
tools/maps/vs-pages.json. Safe to run again.

Photos: Keith's photos had not arrived when this was written. Every image path below
points at images/hotels/<dir>/<name>.jpg; tools/paris_placeholders.py drops a labelled
placeholder at each path that is missing. Replace them with Keith's photos (same names,
or edit the names here) before merging.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HJ = ROOT / "phase1/src/data/hotels.json"
VJ = ROOT / "phase1/src/data/versus.json"
QA = ROOT / "tools/paris_quick_answers.json"
VSP = ROOT / "tools/maps/vs-pages.json"
PAGES = ROOT / "phase1/src/pages"

PARIS = {
    "island": "Paris",
    "island_page": "paris.html",
    "locale": "Paris, France",
    "region_label": "Neighborhood",
    "rank_href": "paris.html",
    "know_heading": "The Fine Print, From Your Advisor",
    "cta_island_text": "My Paris Guide",
    "cta2_text": "All My Rankings",
    "cta2_href": "rankings.html",
}

PERKS_GENERIC = ("Book through me and you get Fora perks plus someone who has walked the property and knows the team. "
                 "I personalize the stay, from the room I request to what&rsquo;s arranged before you arrive, and I&rsquo;m your "
                 "direct line to them while you&rsquo;re there. Rates are identical to booking direct.")

# Photo slots (filenames Keith's photos should use). Placeholders are generated for any missing.
PHOTOS = {
    "hotel-de-crillon": ["suite-living-room", "bar-salon", "painted-ceiling", "bar", "courtyard", "lobby", "suite", "art-corner", "bedroom", "bedside", "bedroom-prints", "bathroom", "green-marble-bath", "green-marble-vanity", "bedroom-mirrors", "upper-floor-bedroom", "nonos", "butterfly", "dining-room"],
    "cheval-blanc-paris": ["pont-neuf-view", "pont-neuf-window", "glass-corner", "bedroom", "bedroom-from-bath", "suite-living-room", "terrace-view", "dior-spa-pool", "dior-spa-salon", "samaritaine", "seine-pont-neuf", "seine-louvre"],
    "mandarin-oriental-lutetia": ["rooftop-view", "facade", "left-bank-street", "bar", "signature-suite-balcony", "room", "living-room", "window", "bathroom", "top-floor-room", "emblem"],
    "jk-place-paris": ["salon", "master-jk", "bedroom", "bathroom", "library", "spa-pool", "entrance"],
}


def gallery(d, caps):
    return [{"src": f"/images/hotels/{d}/{n}.jpg", "alt": a, "w": 1400, "h": 934, "caption": c}
            for n, (a, c) in caps.items()]


CRILLON = {
    **PARIS,
    "slug": "hotel-de-crillon-paris",
    "name": "H&ocirc;tel de Crillon, A Rosewood Hotel",
    "plain_name": "Hôtel de Crillon, A Rosewood Hotel",
    "short_name": "the Crillon",
    "img_dir": "hotels/hotel-de-crillon",
    "hero_img": "suite-living-room.jpg",
    "img2": "suite.jpg",
    "seo_title": "Hôtel de Crillon Review: Rosewood on Place de la Concorde",
    "tagline": "A ducal residence on Place de la Concorde where no two rooms are alike and every one of them comes with a butler.",
    "meta_desc": "Keith's Hôtel de Crillon review from his December 2026 visit: Rosewood's palace on Place de la Concorde, butlers for every room, the Lagerfeld suites and the new Alan Taudon era.",
    "style_label": "Residential palace (Rosewood)",
    "perfect_for": "Classic Paris first-timers, families who want a suite plus a room, design lovers, celebrations",
    "region_html": "Place de la Concorde, 8th arrondissement, Paris",
    "rank_text": "My pick for a palace that feels like a home &middot; Paris guide",
    "stat1_num": "124",
    "stat1_label": "Rooms And Suites, No Two Alike",
    "stat2_num": "Butler",
    "stat2_label": "For Every Room And Suite",
    "cta_line": "A Concorde-view suite, the Lagerfeld apartments or the whole artists&rsquo; floor for the family? Tell me your dates and I&rsquo;ll set it up.",
    "intro": [
        "The Crillon has stood on Place de la Concorde since the 18th century and has been a hotel since 1909. Rosewood took four years, from 2013 to 2017, to restore it, and the brief was clear the moment I walked in: make it feel like a ducal residence again, not a grand hotel lobby.",
        "That residential idea runs all the way into the rooms. Every one of the 124 rooms and suites is different in color, furniture and art, so you never get the sense of a floor plan stamped out a hundred times. Every room and suite also comes with butler service, a steamer and a shoe box, and all but two have both a shower and a tub.",
        "It&rsquo;s also a palace with a real local following at the table. Nonos, the French grill by Paul Pairet, is full of Parisians, the Butterfly p&acirc;tisserie opens at 11am, and Chef Alan Taudon, who held two Michelin stars at L&rsquo;Orangerie at the George V, now runs the kitchens, with his new fine-dining room due in early 2027.",
    ],
    "stood_out": [
        {"b": "A butler for everyone.", "t": "Not just for the suites. Every room and suite has butler service, which is rare even among the Paris palaces."},
        {"b": "No two rooms alike.", "t": "Each room has its own colors, furniture and art, part of Rosewood&rsquo;s plan to make the Crillon feel like a private residence."},
        {"b": "The signature suites.", "t": "They&rsquo;re spread over the 2nd, 4th, 6th and 7th floors. The two on the 4th were designed by Karl Lagerfeld and look over Place de la Concorde, and the larger suites on the 4th and 6th have the highest ceilings in the building."},
        {"b": "The artists&rsquo; floor.", "t": "The 7th floor holds three Atelier d&rsquo;Artiste suites, L&rsquo;&Eacute;crivain, Le Po&egrave;te and Le Peintre, and you can take the whole floor for a family or a group of friends."},
        {"b": "Nonos and Butterfly.", "t": "Paul Pairet&rsquo;s French grill is a local favorite, and the p&acirc;tisserie is worth a stop even if you&rsquo;re staying elsewhere."},
        {"b": "A new chapter in the kitchen.", "t": "Alan Taudon arrived from the George V in June 2026. His L&rsquo;Herbier Secret terrace table is open now for a handful of guests a night, and the main restaurant reopens in early 2027."},
    ],
    "know": [
        {"b": "Eiffel views are a suite thing.", "t": "A full Eiffel Tower view is confirmed only in the signature suites, six of them. One or two rooms in each regular category may catch it, but it can&rsquo;t be promised in high season."},
        {"b": "Want a tub? It&rsquo;s almost everywhere.", "t": "Every room and suite has a shower and a tub except two signature suites on the 7th floor. If a bath matters, I&rsquo;ll steer you away from those two."},
        {"b": "Families: think suite plus room.", "t": "Connecting options are suite-to-room for now. Room-to-room connections are planned but need construction first."},
        {"b": "The Crillon or Cheval Blanc?", "t": "Classic, residential grandeur on the Concorde, or the contemporary LVMH showpiece on the Seine. See <a href=\"/hotel-de-crillon-vs-cheval-blanc-paris.html\">my comparison</a>."},
        {"b": "Compare the rest of Paris.", "t": "My <a href=\"/paris.html\">Paris guide</a> puts every hotel I&rsquo;ve seen side by side."},
    ],
    "verdict": "The most residential of the Paris palaces: a ducal home on Place de la Concorde where every room is different and every room has a butler.",
    "perks_html": PERKS_GENERIC,
    "review": {"stamp": "Toured December 2026", "date": "2026-12-02", "city": "Paris", "country": "FR"},
    "gallery": gallery("hotel-de-crillon", {
        "bar-salon": ("Les Ambassadeurs at the Hôtel de Crillon, a marble and gilt salon under a painted sky, now the bar", "Les Ambassadeurs, the bar under a painted sky"),
        "painted-ceiling": ("Crystal chandeliers hanging from the painted cloud ceiling of Les Ambassadeurs at the Hôtel de Crillon", "Chandeliers from a painted sky"),
        "bar": ("The oval bar at Les Ambassadeurs, Hôtel de Crillon, with brass lamps and a Christmas tree beyond", "The bar itself"),
        "courtyard": ("The inner courtyard of the Hôtel de Crillon, with striped awnings and a carved pediment", "The courtyard, with its striped awnings"),
        "lobby": ("The stone lobby of the Hôtel de Crillon at dusk, with a Christmas tree", "The lobby in December"),
        "suite": ("Velvet sofas and black-and-white photographs in a Crillon suite", "No two rooms are alike"),
        "art-corner": ("A velvet sofa and framed fashion photographs in a suite at the Hôtel de Crillon", "Art chosen for every room"),
        "bedroom": ("A bedroom at the Hôtel de Crillon with a tufted headboard and woven wall panels", "Calm, tailored bedrooms"),
        "bedside": ("A crystal lamp and bedside table at the Hôtel de Crillon", "The details at the bedside"),
        "bedroom-prints": ("The Suite Jardin at the Hôtel de Crillon, with a gilt flower lamp and framed prints above the bed", "The Suite Jardin, on the courtyard"),
        "bathroom": ("A white marble bathroom with a tub and a steam shower at the Hôtel de Crillon", "A shower and a tub in nearly every room"),
        "green-marble-bath": ("A bathtub set in green marble at the Hôtel de Crillon", "Green marble in another bathroom"),
        "green-marble-vanity": ("A double vanity in green marble with lit mirrors at the Hôtel de Crillon", "A double vanity"),
        "bedroom-mirrors": ("A suite bedroom under the mansard roof at the Hôtel de Crillon, between antiqued mirrors", "A suite under the roof"),
        "upper-floor-bedroom": ("A bed under a sloped ceiling on an upper floor of the Hôtel de Crillon", "Upper-floor bedrooms under the eaves"),
        "nonos": ("The marble bar at Nonos, Paul Pairet's grill at the Hôtel de Crillon", "Nonos, Paul Pairet&rsquo;s French grill"),
        "butterfly": ("Pastries in the case at Butterfly, the pâtisserie at the Hôtel de Crillon", "Butterfly, the p&acirc;tisserie"),
        "dining-room": ("Banquettes and cane chairs in a dining room at the Hôtel de Crillon, with garden windows", "Dining by the courtyard windows"),
    }),
    "hide_hero_in_gallery": True,
}

CHEVAL = {
    **PARIS,
    "slug": "cheval-blanc-paris",
    "name": "Cheval Blanc Paris",
    "plain_name": "Cheval Blanc Paris",
    "short_name": "Cheval Blanc",
    "img_dir": "hotels/cheval-blanc-paris",
    "hero_img": "pont-neuf-view.jpg",
    "img2": "glass-corner.jpg",
    "seo_title": "Cheval Blanc Paris Review: LVMH's Palace on the Seine",
    "tagline": "LVMH&rsquo;s 72-key palace above La Samaritaine: the Seine and Pont Neuf in the window, six Michelin stars under one roof, and the Dior Spa downstairs.",
    "meta_desc": "Keith's Cheval Blanc Paris review from his December 2026 visit: which rooms see the Seine and the Eiffel Tower, six Michelin stars, the Dior Spa and its 30-meter pool.",
    "style_label": "Contemporary palace (LVMH, Cheval Blanc)",
    "perfect_for": "Design lovers, food lovers, return visitors, families who want connecting rooms",
    "region_html": "Pont Neuf &amp; the Louvre, 1st arrondissement, Paris",
    "rank_text": "My pick for food lovers &middot; Paris guide",
    "stat1_num": "6",
    "stat1_label": "Michelin Stars Across Three Restaurants",
    "stat2_num": "72",
    "stat2_label": "Keys, Most Of Them Suites",
    "cta_line": "A winter-garden junior suite on the Seine, an Eiffel Tower Suite or connecting rooms for the family? Tell me your dates and I&rsquo;ll set it up.",
    "intro": [
        "Cheval Blanc is LVMH&rsquo;s own hotel brand, the small collection that started in Courchevel and now runs from Saint-Tropez and St. Barth to the Maldives and the Seychelles. The Paris property opened in 2021 at the top of La Samaritaine, it earned France&rsquo;s Palace distinction in 2026, and the LVMH art collection hangs throughout.",
        "What you notice first is the view. The hotel sits right on the Seine at Pont Neuf, and nothing else in Paris looks this directly down the river. There are 72 keys over floors two to six, most of them suites, and each floor repeats the same layout, which makes it easy to pick exactly the room you want.",
        "Then there&rsquo;s the food. Four restaurants, with six Michelin stars between three of them: Arnaud Donckele&rsquo;s three-star Pl&eacute;nitude, the two-star Japanese restaurant Hakuba, and the one-star brasserie Le Tout-Paris on the 7th floor, open from breakfast until the late bar. Langosteria, the Italian seafood restaurant with the Eiffel Tower in its windows, is the fourth.",
    ],
    "stood_out": [
        {"b": "The most complete rooms I saw in Paris.", "t": "Even the entry Deluxe has a bathtub, a private hammam and a walk-in closet."},
        {"b": "The junior suites.", "t": "The most popular category, and I can see why: a winter garden that feels like an enclosed terrace, with the Seine right outside."},
        {"b": "Six Michelin stars.", "t": "Pl&eacute;nitude (three), Hakuba (two) and Le Tout-Paris (one), plus Langosteria, all without leaving the building."},
        {"b": "The Dior Spa and the pool.", "t": "A 30-meter indoor pool, the longest hotel pool in Paris, with Dior treatment suites and a full Dior boutique on site."},
        {"b": "More than 70 welcome amenities.", "t": "Cosmetics, gifts and food and drink (alcohol aside) are waiting at check-in, all included."},
        {"b": "A scent you can only buy here.", "t": "Parfums Christian Dior created a fragrance just for the hotel, and it&rsquo;s sold only on site."},
        {"b": "A beauty fridge in the suites.", "t": "Every suite has its own refrigerator for skincare and cosmetics."},
    ],
    "know": [
        {"b": "Choose your view, not your floor.", "t": "Floors two to six share the same layout and there&rsquo;s no premium for a higher floor in the same category, so the decision is Louvre or Seine."},
        {"b": "The entry Deluxe looks toward the Louvre.", "t": "At 45 square meters it faces the Louvre colonnade. For the river, the Deluxe Pont Neuf is 65 square meters with the Seine and Pont Neuf in view."},
        {"b": "Eiffel Tower views are limited.", "t": "Only the Eiffel Tower Suites and the top-floor junior suites have them, so ask early if that&rsquo;s the dream."},
        {"b": "Easy for families.", "t": "Connecting options are everywhere: a suite to a room, a Deluxe to a suite, or two Deluxes together. The Deluxe Pont Neuf is the one I&rsquo;d pick for a family."},
        {"b": "Langosteria moves outside in summer.", "t": "From May to September the terrace pop-up opens, one of the best outdoor tables in the city."},
        {"b": "Cheval Blanc or the Crillon?", "t": "See <a href=\"/hotel-de-crillon-vs-cheval-blanc-paris.html\">my comparison</a>, or <a href=\"/mandarin-oriental-lutetia-vs-cheval-blanc-paris.html\">Lutetia or Cheval Blanc</a> if you&rsquo;re weighing the Left Bank."},
    ],
    "verdict": "The most complete rooms I saw in Paris, the Seine filling the window, and six Michelin stars under one roof. The pick for travelers who want Paris at its most contemporary.",
    "perks_html": PERKS_GENERIC,
    "review": {"stamp": "Toured December 2026", "date": "2026-12-02", "city": "Paris", "country": "FR"},
    "gallery": gallery("cheval-blanc-paris", {
        "pont-neuf-window": ("Pont Neuf and the Île de la Cité from a window at Cheval Blanc Paris", "Pont Neuf, right below you"),
        "glass-corner": ("A bedroom at Cheval Blanc Paris opening onto a glass corner over the rooftops", "Bedroom to the glass corner"),
        "bedroom": ("A bedroom at Cheval Blanc Paris with a sculptural plaster chandelier", "The bedroom"),
        "bedroom-from-bath": ("The bedroom seen through the glass wall of the bathroom at Cheval Blanc Paris", "From the bathroom, through glass"),
        "suite-living-room": ("A suite living room at Cheval Blanc Paris opening onto a private terrace", "A suite with its own terrace"),
        "terrace-view": ("Notre-Dame, the Sainte-Chapelle spire and the Panthéon from a suite at Cheval Blanc Paris", "Notre-Dame, Sainte-Chapelle and the Panth&eacute;on"),
        "dior-spa-pool": ("The 30-meter pool in the Dior Spa at Cheval Blanc Paris, with Seine scenes on the screens", "The 30-meter pool"),
        "dior-spa-salon": ("The Dior Spa lounge at Cheval Blanc Paris, with Dior boxes and pressed-rose art", "The Dior Spa"),
        "samaritaine": ("La Samaritaine's Art Deco facade with its December decorations, Cheval Blanc Paris above", "La Samaritaine, dressed for December"),
        "seine-pont-neuf": ("The Seine from Pont Neuf toward the Pont des Arts, the Louvre and the Eiffel Tower", "The Seine from Pont Neuf, a minute from the door"),
        "seine-louvre": ("The Seine below Pont Neuf, with the Louvre along the quay and the Musée d'Orsay in the distance", "The Louvre along the quay"),
    }),
    "hide_hero_in_gallery": True,
}

LUTETIA = {
    **PARIS,
    "slug": "mandarin-oriental-lutetia-paris",
    "name": "Mandarin Oriental Lutetia",
    "plain_name": "Mandarin Oriental Lutetia",
    "short_name": "Lutetia",
    "img_dir": "hotels/mandarin-oriental-lutetia",
    "hero_img": "rooftop-view.jpg",
    "img2": "signature-suite-balcony.jpg",
    "seo_title": "Mandarin Oriental Lutetia Review: The Left Bank Palace",
    "tagline": "The only palace on the Left Bank, in a real neighborhood, with dining full of actual Parisians. The luxury alternative on the other side of the river.",
    "meta_desc": "Keith's Mandarin Oriental Lutetia review from his December 2026 visit: the only palace on the Left Bank, its WWII history, the suites with rooftops, the spa and why it pairs with J.K. Place.",
    "style_label": "Left Bank palace (Mandarin Oriental)",
    "perfect_for": "Return visitors, families, food and bar lovers, anyone who wants a real Paris neighborhood",
    "region_html": "Boulevard Raspail, Saint-Germain-des-Pr&eacute;s, 6th arrondissement, Paris",
    "rank_text": "My Left Bank palace pick &middot; Paris guide",
    "stat1_num": "Only",
    "stat1_label": "Palace On The Left Bank",
    "stat2_num": "1910",
    "stat2_label": "Built By The Family Behind Le Bon March&eacute;",
    "cta_line": "A suite with a balcony, a penthouse with its own rooftop or connecting rooms for the family? Tell me your dates and I&rsquo;ll set it up.",
    "intro": [
        "I&rsquo;m really into Lutetia. It&rsquo;s the luxury option on the other side of the river, in a real neighborhood, and it&rsquo;s the only palace hotel on the Left Bank. If you&rsquo;d rather something more boutique on this side, see <a href=\"/hotels/jk-place-paris.html\">J.K. Place</a>. Walk out the door and you&rsquo;re in Saint-Germain, with the Raspail market setting up outside three times a week and Le Bon March&eacute; down the street.",
        "The building has more story than almost any hotel I&rsquo;ve seen. The owners of Le Bon March&eacute; built it between 1907 and 1910 in the shape of a boat (Lutetia is the Roman name for Paris, and a ship is the city&rsquo;s symbol), and the Art Nouveau and Art Deco bones are everywhere, down to the original 1910 paintings in the bar. After the occupation in World War II, de Gaulle made it the place where survivors of the camps came home. Lists of names were posted here, and families came to look for the people they&rsquo;d lost. Not long ago, a 96-year-old guest came back with her reservation receipt from 1945. When Julien, the hotel&rsquo;s director of sales, shared that story with me over lunch, it gave me chills, and it made me want to learn everything I could about this place.",
        "Mandarin Oriental took over in April 2025, and what I love most is the energy. The dining is vibrant and fun and feels like real Parisians, not just hotel guests, there&rsquo;s live music in the bar Thursday through Saturday, and the whole place is more casual and family-friendly than its Right Bank peers without giving up any of the luxury.",
    ],
    "stood_out": [
        {"b": "A real neighborhood.", "t": "Saint-Germain on your doorstep, the Raspail market outside three times a week, and the local feel you don&rsquo;t get on the Right Bank."},
        {"b": "The scene.", "t": "Restaurants and a bar full of Parisians, with live music Thursday, Friday and Saturday."},
        {"b": "The suites with outdoor space.", "t": "The signature suite I saw, about 520 square feet, has the most romantic balcony, with views from the bathroom, the bedroom and the living room. The <a href=\"/mandarin-oriental-lutetia-penthouse-paris.html\">two penthouse suites</a> each have a private rooftop with the Eiffel Tower, Notre-Dame, Sacr&eacute;-C&oelig;ur and Saint-Sulpice."},
        {"b": "A big spa, by Paris standards.", "t": "A 55-foot pool and a spacious gym, both with natural daylight, plus a sauna, steam bath, plunge pool, jacuzzi and Pilates reformers."},
        {"b": "Herm&egrave;s next door.", "t": "The Herm&egrave;s flagship is in the old swimming pool building next door, and the concierge arranges appointments for suite guests."},
        {"b": "A bath and a shower in every room.", "t": "Even the entry Grand Superior has both, plus a Dyson hair dryer."},
    ],
    "know": [
        {"b": "Great for families.", "t": "Connecting rooms are guaranteed at the time of booking, kids get a treasure-hunt notebook and a gift at check-in, and the pool has children&rsquo;s hours from 9am to noon and 2pm to 7pm."},
        {"b": "Suites top out at two bedrooms.", "t": "There&rsquo;s no huge multi-bedroom suite like some Mandarin Orientals have. For a bigger group, connecting rooms are the answer."},
        {"b": "The rooms are calm, not period.", "t": "Bright, modern and design-forward, with an Art Deco palette of blues and lots of natural light. They grew on me the longer I stayed in them."},
        {"b": "The suite to book.", "t": "For a special trip, the signature suite with the balcony. For the ultimate, one of the two <a href=\"/mandarin-oriental-lutetia-penthouse-paris.html\">penthouse suites</a> with a private rooftop, or the 6th-floor Presidential Suite at about 1,900 square feet."},
        {"b": "Lutetia or J.K. Place?", "t": "They&rsquo;re the two Left Bank options and a great complement to each other. See <a href=\"/jk-place-vs-mandarin-oriental-lutetia.html\">my comparison</a>."},
        {"b": "Compare the rest of Paris.", "t": "My <a href=\"/paris.html\">Paris guide</a> puts every hotel I&rsquo;ve seen side by side."},
    ],
    "verdict": "The palace for living on the Left Bank: real neighborhood, real Parisians at the next table, and the best energy of any hotel I saw in Paris.",
    "perks_html": PERKS_GENERIC,
    "review": {"stamp": "Toured December 2026", "date": "2026-12-03", "city": "Paris", "country": "FR"},
    "gallery": gallery("mandarin-oriental-lutetia", {
        "facade": ("The awnings of Mandarin Oriental Lutetia on Boulevard Raspail", "On Boulevard Raspail, in the 6th"),
        "left-bank-street": ("A sunlit Left Bank street of cafés and pizzerias a short walk from Mandarin Oriental Lutetia", "The neighborhood: the Left Bank on foot"),
        "bar": ("The bar at Mandarin Oriental Lutetia under its original painted ceiling", "The bar, under its original 1910 paintings"),
        "room": ("A bedroom at Mandarin Oriental Lutetia with the Lutetia throw and French windows", "Calm, design-forward rooms"),
        "living-room": ("A suite living room at Mandarin Oriental Lutetia", "A suite living room"),
        "window": ("Haussmann facades through a suite window at Mandarin Oriental Lutetia", "Saint-Germain through the window"),
        "bathroom": ("A marble bathtub at Mandarin Oriental Lutetia", "Every room has a bath and a shower"),
        "top-floor-room": ("A top-floor room at Mandarin Oriental Lutetia with an arched French window", "A top-floor room"),
        "emblem": ("The Lutetia ship emblem woven into a bed throw", "The ship: the symbol of Paris, and of the hotel"),
    }),
    "hide_hero_in_gallery": True,
}

JK = {
    **PARIS,
    "slug": "jk-place-paris",
    "name": "J.K. Place Paris",
    "plain_name": "J.K. Place Paris",
    "short_name": "J.K. Place",
    "img_dir": "hotels/jk-place-paris",
    "hero_img": "salon.jpg",
    "img2": "master-jk.jpg",
    "seo_title": "J.K. Place Paris Review: Palace Service in 29 Rooms",
    "tagline": "Palace-level service in a 29-room Left Bank mansion, for less than the palaces charge.",
    "meta_desc": "Keith's J.K. Place Paris review from his December 2026 visit: 29 rooms on rue de Lille, which room to book, the spa and pool, and how it compares with Lutetia.",
    "style_label": "Boutique mansion (J.K. Place)",
    "perfect_for": "Couples, return visitors, travelers who want to be known by name, design lovers",
    "region_html": "Rue de Lille, 7th arrondissement, Paris",
    "rank_text": "My pick for palace service at a smaller scale &middot; Paris guide",
    "stat1_num": "29",
    "stat1_label": "Rooms, The Largest J.K. Place",
    "stat2_num": "Half",
    "stat2_label": "Of Guests Are Coming Back",
    "cta_line": "A Master J.K., a room with one of the four bathtubs, or J.K. Place paired with Lutetia? Tell me your dates and I&rsquo;ll set it up.",
    "intro": [
        "J.K. Place Paris sits somewhere special: between the very best boutique hotels and the entry palaces. It&rsquo;s small enough to personalize everything and complete enough, with a spa, a pool and a real gym, to rival far bigger hotels. You get palace-level service in a 29-room property, for less than the palaces charge.",
        "Twenty-nine rooms makes it the largest in the J.K. collection (Capri has 22, Rome 27), set in a former mansion on rue de Lille in the 7th, a block from the Seine and a few minutes&rsquo; walk from the Mus&eacute;e d&rsquo;Orsay. The neighborhood is residential and quiet, with the National Assembly and the embassies around the corner.",
        "What sets it apart is recognition. The hotel manager greets every guest and sits down for a coffee at check-in, issues are handled informally, and there&rsquo;s no loyalty program, yet roughly half of all guests across the J.K. hotels are coming back. As the team put it to me, it&rsquo;s like welcoming friends to their home in Paris.",
    ],
    "stood_out": [
        {"b": "You&rsquo;re known by name.", "t": "A coffee with the manager at check-in, and a team that remembers how you like things on the second day, not the second trip."},
        {"b": "No bill at the table.", "t": "At the bar or the restaurant you won&rsquo;t be handed a bill unless you ask for one. It feels like a home, not a hotel."},
        {"b": "Everything you need in the room.", "t": "Minibar snacks, a coffee station and a walk-in closet in every room. There&rsquo;s no alcohol in the minibar by default, but it can be arranged."},
        {"b": "A spa with a pool.", "t": "The spa partners with Biologique Recherche, with a pool, a sauna and a substantial gym, which is rare for a hotel this size in Paris."},
        {"b": "The heavy key.", "t": "A big physical room key, on purpose: it brings you past the desk, so the team always knows when you&rsquo;re in."},
        {"b": "Casa Tua.", "t": "The Italian restaurant, with the courtyard as its summer dining room."},
    ],
    "know": [
        {"b": "The Classic is for one.", "t": "At about 250 square feet, the smallest room is single occupancy only. Couples should start at the Superior, about 300 square feet, or the J.K. Junior."},
        {"b": "Book the Master J.K.", "t": "About 600 square feet, just below the Signature Suite. There are six of them, and it&rsquo;s the room I&rsquo;d book."},
        {"b": "Want a bath? Ask me.", "t": "There are only four bathtubs in the hotel. Most rooms have large Italian-style walk-in showers instead."},
        {"b": "J.K. Place or Lutetia?", "t": "The two Left Bank options, and a great complement to each other. See <a href=\"/jk-place-vs-mandarin-oriental-lutetia.html\">my comparison</a>."},
        {"b": "Compare the rest of Paris.", "t": "My <a href=\"/paris.html\">Paris guide</a> puts every hotel I&rsquo;ve seen side by side."},
    ],
    "verdict": "Palace service in a 29-room home on the Left Bank, for less than the palaces charge. My pick for travelers who want to be known by name.",
    "perks_html": PERKS_GENERIC,
    "review": {"stamp": "Toured December 2026", "date": "2026-12-03", "city": "Paris", "country": "FR"},
    "gallery": gallery("jk-place-paris", {
        "master-jk": ("A bedroom at J.K. Place Paris with a four-poster bed and lamplit panelled walls", "The four-poster"),
        "bedroom": ("A bedroom at J.K. Place Paris with a four-poster bed and a sitting area by the window", "A sitting area by the window"),
        "bathroom": ("A bathroom at J.K. Place Paris with J. and K. monogrammed towels and a mustard leather chair", "J. and K. on the towels"),
        "library": ("A sitting room at J.K. Place Paris with framed prints and a book on the table", "Like staying in a friend&rsquo;s home"),
        "spa-pool": ("The spa pool at J.K. Place Paris with striped loungers", "The spa pool"),
        "entrance": ("The front door of J.K. Place Paris on rue de Lille", "The front door on rue de Lille"),
    }),
    "hide_hero_in_gallery": True,
}

# ---------------------------------------------------------------- Quick answers
QUICK = {
    "hotel-de-crillon-paris": [
        {"q": "What are the best suites at the H&ocirc;tel de Crillon?", "ladder": [
            {"name": "Grand Premier Suite", "f": "The top regular suite category, for couples who want a full suite without going signature."},
            {"name": "Atelier d&rsquo;Artiste suites", "size": "7th floor", "f": "L&rsquo;&Eacute;crivain, Le Po&egrave;te and Le Peintre; take one, or the whole floor for a family or friends."},
            {"name": "Signature suites, 4th and 6th floors", "f": "The larger signature suites, with the highest ceilings in the building."},
            {"name": "Suite Bernstein", "size": "112 m² (1,205 sq ft) terrace", "f": "A 6th-floor suite with a private terrace over Place de la Concorde and the Eiffel Tower."},
            {"name": "Les Grands Appartements", "f": "The two Karl Lagerfeld suites on the 4th floor, overlooking Place de la Concorde."},
        ], "note": "Eiffel Tower views are confirmed only in the signature suites. Ask me which one fits your dates and party."},
        {"q": "Is there a butler?", "a": "Yes, for every room and suite, not just the suites."},
        {"q": "Does every room have a bathtub?", "a": "All but two signature suites on the 7th floor have both a shower and a tub."},
        {"q": "What are the restaurants like?", "a": "Nonos, Paul Pairet&rsquo;s French grill, is a local favorite, and the Butterfly p&acirc;tisserie opens at 11am. Chef Alan Taudon now runs the kitchens; his L&rsquo;Herbier Secret terrace table is open now and his fine-dining restaurant reopens in early 2027."},
        {"q": "Is the Crillon good for families?", "a": "Yes, with a suite plus a connecting room. Connections are suite-to-room for now, and the whole 7th-floor artists&rsquo; floor can be taken for a larger family."},
    ],
    "cheval-blanc-paris": [
        {"q": "Which room should I book at Cheval Blanc Paris?", "ladder": [
            {"name": "Deluxe Room", "size": "45 m² (484 sq ft)", "f": "The entry room, facing the Louvre colonnade, with a tub, a hammam and a walk-in closet."},
            {"name": "Deluxe Pont Neuf", "size": "65 m² (700 sq ft)", "f": "The Seine and Pont Neuf in the window; my pick for families."},
            {"name": "Junior Suite", "f": "The most popular category, with a winter garden and the Seine outside; the top-floor ones see the Eiffel Tower."},
            {"name": "Notre-Dame Suite", "f": "A signature suite named for its view."},
            {"name": "Eiffel Tower Suite", "f": "The signature suite for the Eiffel Tower view."},
        ], "note": "There&rsquo;s no premium for a higher floor in the same category, so choose by view."},
        {"q": "Does Cheval Blanc Paris have a spa and a pool?", "a": "Yes, the Dior Spa, with treatment suites, a Dior boutique and a 30-meter indoor pool, the longest hotel pool in Paris."},
        {"q": "What are the restaurants?", "a": "Pl&eacute;nitude (three Michelin stars), Hakuba (two, Japanese), Le Tout-Paris (one, a brasserie open from breakfast until the late bar) and Langosteria (Italian seafood with an Eiffel Tower view, plus a terrace from May to September)."},
        {"q": "Which rooms have Eiffel Tower views?", "a": "Only the Eiffel Tower Suites and the top-floor junior suites."},
        {"q": "Is it good for families?", "a": "Very. A suite can connect to a room, a Deluxe to a suite, or two Deluxes together."},
    ],
    "mandarin-oriental-lutetia-paris": [
        {"q": "What are the best suites at Mandarin Oriental Lutetia?", "ladder": [
            {"name": "Grand Superior", "f": "The entry room, already with a tub, a separate shower and a Dyson hair dryer."},
            {"name": "Junior Suite", "f": "A step up in space for a longer stay."},
            {"name": "Deluxe Suite", "f": "Art Deco blues, city views and a lot of natural light."},
            {"name": "Signature Suite", "size": "About 520 sq ft", "f": "The most romantic balcony, with views from the bathroom, bedroom and living room."},
            {"name": "Penthouse Suites", "f": "Two of them, each with a private rooftop facing the Eiffel Tower, Notre-Dame and Sacr&eacute;-C&oelig;ur."},
            {"name": "Presidential Suite", "size": "About 1,900 sq ft", "f": "The 6th-floor top suite."},
        ], "note": "Suites top out at two bedrooms; for a bigger group I&rsquo;ll book connecting rooms."},
        {"q": "Does Lutetia have a spa, a pool and a gym?", "a": "Yes: a 55-foot pool and a spacious gym, both with natural daylight, plus a sauna, steam bath, plunge pool, jacuzzi and Pilates reformers."},
        {"q": "Is Lutetia good for families?", "a": "Very. Connecting rooms are guaranteed at booking, kids get a treasure-hunt notebook and a gift, and children can swim from 9am to noon and 2pm to 7pm."},
        {"q": "Is there live music?", "a": "Yes, in the bar on Thursday, Friday and Saturday."},
        {"q": "Is it the only palace on the Left Bank?", "a": "Yes. Lutetia is the only hotel on the Left Bank with France&rsquo;s Palace distinction."},
    ],
    "jk-place-paris": [
        {"q": "Which room should I book at J.K. Place Paris?", "ladder": [
            {"name": "Classic", "size": "About 250 sq ft", "f": "Single occupancy only."},
            {"name": "Superior", "size": "About 300 sq ft", "f": "The starting point for couples."},
            {"name": "J.K. Junior", "f": "A step up between the Superior and the Master J.K."},
            {"name": "Master J.K.", "size": "About 600 sq ft", "f": "Six of them, just below the Signature Suite; the room I&rsquo;d book."},
            {"name": "Signature Suite", "f": "The top category."},
        ], "note": "Only four rooms have a bathtub, so tell me if a bath matters."},
        {"q": "Does J.K. Place Paris have a spa and a pool?", "a": "Yes, a spa with Biologique Recherche treatments, a pool, a sauna and a substantial gym."},
        {"q": "Is there a minibar?", "a": "Every room has minibar snacks and a coffee station. Alcohol isn&rsquo;t stocked by default but can be arranged."},
        {"q": "What&rsquo;s the restaurant?", "a": "Casa Tua, Italian, with the courtyard in summer."},
        {"q": "Where is it?", "a": "On rue de Lille in the 7th, a block from the Seine and a few minutes&rsquo; walk from the Mus&eacute;e d&rsquo;Orsay."},
    ],
}

# ---------------------------------------------------------------- Comparisons
def img(d, n):
    return f"/images/hotels/{d}/{n}.jpg"


VERSUS = {
    "jk-place-vs-mandarin-oriental-lutetia": {
        "hotels": ["jk-place-paris", "mandarin-oriental-lutetia-paris"],
        "title": "J.K. Place or Lutetia: Paris's Left Bank Hotels | Suites With Keith",
        "description": "J.K. Place Paris or Mandarin Oriental Lutetia? Keith compares the two Left Bank options from his December 2026 visits: size, service, rooms, spas and who each suits.",
        "eyebrow": "Head-to-head &middot; Paris",
        "h1_a": "J.K. Place",
        "h1_b": "Lutetia?",
        "deck": "The two Left Bank options, a few minutes apart. One is a 29-room mansion that knows you by name; the other is the only palace on this side of the river, with the best scene in Paris.",
        "stamp": "From my December 2026 site visits",
        "preload": img("jk-place-paris", "salon"),
        "choose": [
            {"eyebrow": "Choose J.K. Place", "h3": "If you want to be known by name",
             "lead": "Twenty-nine rooms, a coffee with the manager at check-in, no bill at the table unless you ask, and a spa with a pool. Palace-level service for less than the palaces charge.",
             "img": img("jk-place-paris", "salon"), "alt": "A salon at J.K. Place Paris", "w": 1400, "h": 934},
            {"eyebrow": "Choose Lutetia", "h3": "If you want a palace with a scene",
             "lead": "The only palace on the Left Bank, with restaurants and a bar full of Parisians, live music, a 55-foot pool and suites with balconies and rooftops.",
             "img": img("mandarin-oriental-lutetia", "rooftop-view"), "alt": "The Eiffel Tower and Les Invalides from a penthouse rooftop at Mandarin Oriental Lutetia", "w": 1400, "h": 934},
        ],
        "rows": [
            ["Where", "Rue de Lille, 7th, by the Mus&eacute;e d&rsquo;Orsay", "Boulevard Raspail, Saint-Germain, 6th"],
            ["Size", "29 rooms", "A full palace"],
            ["The feel", "A friend&rsquo;s home in Paris", "Vibrant, local and family-friendly"],
            ["Service", "The manager greets every guest", "Palace service, Mandarin Oriental polish"],
            ["Spa", "Pool, sauna and a real gym", "55-foot daylit pool, gym, Pilates"],
            ["Bathtubs", "Only four in the hotel", "In every room, with a separate shower"],
            ["For families", "Better for couples", "Connecting rooms guaranteed at booking"],
            ["Price", "Below the palaces", "Palace pricing"],
        ],
        "footnote": "Both are bookable through me at the same rate as booking direct.",
        "verdict": {"h2": "Known by name, or part of the scene?", "paras": [
            "J.K. Place is for travelers who want palace-level service in an intimate setting, at a lower entry point. It&rsquo;s small, quiet and personal, and you&rsquo;ll be greeted by name.",
            "Lutetia is for travelers who want the full palace, a big spa and the energy of a hotel the neighborhood actually uses. They&rsquo;re a great complement to each other: I&rsquo;d happily split a longer Left Bank stay between them.",
        ]},
        "subject": "J.K. Place vs Lutetia Inquiry",
        "hotel": "J.K. Place Paris / Mandarin Oriental Lutetia",
        "placeholder": "May, 5 nights, anniversary",
    },
    "hotel-de-crillon-vs-cheval-blanc-paris": {
        "hotels": ["hotel-de-crillon-paris", "cheval-blanc-paris"],
        "title": "Hôtel de Crillon or Cheval Blanc Paris | Suites With Keith",
        "description": "Hôtel de Crillon or Cheval Blanc Paris? Keith compares them from his December 2026 visits: classic or contemporary, rooms, views, dining, spas and families.",
        "eyebrow": "Head-to-head &middot; Paris",
        "h1_a": "The Crillon",
        "h1_b": "Cheval Blanc?",
        "deck": "Two Right Bank palaces with very different personalities. One is a ducal residence on Place de la Concorde; the other is LVMH&rsquo;s contemporary showpiece on the Seine.",
        "stamp": "From my December 2026 site visits",
        "preload": img("hotel-de-crillon", "suite-living-room"),
        "choose": [
            {"eyebrow": "Choose the Crillon", "h3": "If you want classic Paris, residential and grand",
             "lead": "A ducal home on the Concorde where no two rooms are alike, a butler for every room, the Lagerfeld suites and a new chapter in the kitchen under Alan Taudon.",
             "img": img("hotel-de-crillon", "suite-living-room"), "alt": "A suite living room at the Hôtel de Crillon, with herringbone floors, a mirrored bar cabinet and a velvet sofa", "w": 1400, "h": 934},
            {"eyebrow": "Choose Cheval Blanc", "h3": "If you want contemporary, and the Seine",
             "lead": "Seventy-two keys over the river at Pont Neuf, a tub, hammam and walk-in closet in every room, six Michelin stars and the Dior Spa&rsquo;s 30-meter pool.",
             "img": img("cheval-blanc-paris", "pont-neuf-view"), "alt": "Pont Neuf and the Seine through the glass corner of a room at Cheval Blanc Paris", "w": 1400, "h": 934},
        ],
        "rows": [
            ["Where", "Place de la Concorde, 8th", "Pont Neuf, by the Louvre, 1st"],
            ["Style", "Residential, ducal, every room different", "Contemporary, LVMH art throughout"],
            ["Size", "124 rooms and suites", "72 keys, most of them suites"],
            ["In every room", "Butler service, a steamer and a shoe box", "A tub, a private hammam and a walk-in closet"],
            ["Dining", "Nonos by Paul Pairet; Alan Taudon&rsquo;s new restaurant in 2027", "Four restaurants, six Michelin stars"],
            ["Spa", "Sense, A Rosewood Spa, with a pool", "The Dior Spa, with a 30-meter pool"],
            ["Eiffel views", "Signature suites", "Eiffel Tower Suites and top-floor junior suites"],
            ["For families", "A suite plus a connecting room", "Connecting options in every combination"],
        ],
        "footnote": "Both are bookable through me at the same rate as booking direct.",
        "verdict": {"h2": "Grandeur, or the Seine?", "paras": [
            "The Crillon is the one for travelers who picture classic Paris: a historic palace that feels like a private residence, with butlers for everyone and suites that look over the Concorde.",
            "Cheval Blanc is the one for travelers who want Paris at its most contemporary: the most complete rooms I saw in the city, the river in the window and the best dining under one roof. Food lovers should pick Cheval Blanc.",
        ]},
        "subject": "Crillon vs Cheval Blanc Inquiry",
        "hotel": "Hôtel de Crillon / Cheval Blanc Paris",
        "placeholder": "June, 4 nights, family of four",
    },
    "mandarin-oriental-lutetia-vs-cheval-blanc-paris": {
        "hotels": ["mandarin-oriental-lutetia-paris", "cheval-blanc-paris"],
        "title": "Lutetia or Cheval Blanc Paris: Left or Right Bank | Suites With Keith",
        "description": "Mandarin Oriental Lutetia or Cheval Blanc Paris? Keith compares the Left Bank palace and LVMH's Seine-side palace from his December 2026 visits.",
        "eyebrow": "Head-to-head &middot; Paris",
        "h1_a": "Lutetia",
        "h1_b": "Cheval Blanc?",
        "deck": "Two palaces, on opposite sides of the river. Lutetia is history and a real neighborhood on the Left Bank; Cheval Blanc is contemporary design right on the Seine.",
        "stamp": "From my December 2026 site visits",
        "preload": img("mandarin-oriental-lutetia", "rooftop-view"),
        "choose": [
            {"eyebrow": "Choose Lutetia", "h3": "If you want to live like a local",
             "lead": "Saint-Germain on the doorstep, a bar full of Parisians, live music, guaranteed connecting rooms and a building with a remarkable WWII story.",
             "img": img("mandarin-oriental-lutetia", "rooftop-view"), "alt": "The Eiffel Tower and Les Invalides from a penthouse rooftop at Mandarin Oriental Lutetia", "w": 1400, "h": 934},
            {"eyebrow": "Choose Cheval Blanc", "h3": "If you want the river and the rooms",
             "lead": "The Seine at Pont Neuf in the window, a tub, hammam and walk-in closet in every room, six Michelin stars and the Dior Spa.",
             "img": img("cheval-blanc-paris", "pont-neuf-view"), "alt": "Pont Neuf and the Seine through the glass corner of a room at Cheval Blanc Paris", "w": 1400, "h": 934},
        ],
        "rows": [
            ["Where", "Saint-Germain, Left Bank", "Pont Neuf, Right Bank"],
            ["Built", "1910, by Le Bon March&eacute;&rsquo;s owners", "Opened in 2021, inside La Samaritaine"],
            ["The feel", "Vibrant, local, family-friendly", "Contemporary, polished, art-filled"],
            ["Dining", "Lively and full of Parisians", "Four restaurants, six Michelin stars"],
            ["Spa", "55-foot daylit pool, Pilates", "The Dior Spa, 30-meter pool"],
            ["Outdoor space", "Balconies and two penthouse rooftops", "Junior suites with winter gardens"],
            ["For families", "Connecting rooms guaranteed at booking", "Connecting options in every combination"],
        ],
        "footnote": "Both are bookable through me at the same rate as booking direct.",
        "verdict": {"h2": "Neighborhood, or river?", "paras": [
            "Lutetia is for travelers who want the Left Bank: a real neighborhood, a lively scene and a palace with a story. It&rsquo;s my pick for return visitors to Paris.",
            "Cheval Blanc is for travelers who want the most complete rooms in the city, the river view and the food. Either way, you&rsquo;re a short walk across the Seine from the other.",
        ]},
        "subject": "Lutetia vs Cheval Blanc Inquiry",
        "hotel": "Mandarin Oriental Lutetia / Cheval Blanc Paris",
        "placeholder": "October, 5 nights, two of us",
    },
    "mandarin-oriental-lutetia-vs-hotel-de-crillon": {
        "hotels": ["mandarin-oriental-lutetia-paris", "hotel-de-crillon-paris"],
        "title": "Lutetia or Hôtel de Crillon: Which Paris Palace | Suites With Keith",
        "description": "Mandarin Oriental Lutetia or Hôtel de Crillon? Keith compares the Left Bank palace and Rosewood's palace on the Concorde from his December 2026 visits.",
        "eyebrow": "Head-to-head &middot; Paris",
        "h1_a": "Lutetia",
        "h1_b": "the Crillon?",
        "deck": "Two historic palaces with big stories. The Crillon is classic grandeur on Place de la Concorde; Lutetia is the Left Bank&rsquo;s palace, lively and local.",
        "stamp": "From my December 2026 site visits",
        "preload": img("mandarin-oriental-lutetia", "rooftop-view"),
        "choose": [
            {"eyebrow": "Choose Lutetia", "h3": "If you want the Left Bank",
             "lead": "Saint-Germain outside, Parisians at the next table, live music in the bar, a 55-foot pool and connecting rooms guaranteed for families.",
             "img": img("mandarin-oriental-lutetia", "rooftop-view"), "alt": "The Eiffel Tower and Les Invalides from a penthouse rooftop at Mandarin Oriental Lutetia", "w": 1400, "h": 934},
            {"eyebrow": "Choose the Crillon", "h3": "If you want classic Paris grandeur",
             "lead": "A ducal residence on the Concorde, a butler for every room, the Lagerfeld suites and a terrace suite facing the Eiffel Tower.",
             "img": img("hotel-de-crillon", "suite-living-room"), "alt": "A suite living room at the Hôtel de Crillon, with herringbone floors, a mirrored bar cabinet and a velvet sofa", "w": 1400, "h": 934},
        ],
        "rows": [
            ["Where", "Saint-Germain, 6th, Left Bank", "Place de la Concorde, 8th, Right Bank"],
            ["History", "1910; a home for returning WWII survivors", "18th-century facade; a hotel since 1909"],
            ["The feel", "Vibrant, casual luxury", "Residential and grand"],
            ["Rooms", "Bright Art Deco, tub and shower in every room", "No two alike, butler for every room"],
            ["Big suites", "Up to two bedrooms; two penthouse rooftops", "Lagerfeld suites; a whole artists&rsquo; floor"],
            ["For families", "Connecting rooms guaranteed at booking", "Suite plus a connecting room"],
        ],
        "footnote": "Both are bookable through me at the same rate as booking direct.",
        "verdict": {"h2": "Left Bank life, or Concorde grandeur?", "paras": [
            "The Crillon is the classic: the palace I&rsquo;d choose for a first trip to Paris, or for a celebration in a suite over the Concorde.",
            "Lutetia is the one for travelers who have done the Right Bank and want to live in a real neighborhood, with a palace&rsquo;s comforts and the liveliest dining room I saw in Paris.",
        ]},
        "subject": "Lutetia vs Crillon Inquiry",
        "hotel": "Mandarin Oriental Lutetia / Hôtel de Crillon",
        "placeholder": "April, 6 nights, first trip to Paris",
    },
}

LABELS = {"jk-place-paris": "J.K. Place", "mandarin-oriental-lutetia-paris": "Lutetia",
          "hotel-de-crillon-paris": "the Crillon", "cheval-blanc-paris": "Cheval Blanc"}
REVIEW_LABEL = {"jk-place-paris": "J.K. Place Paris review", "mandarin-oriental-lutetia-paris": "Mandarin Oriental Lutetia review",
                "hotel-de-crillon-paris": "H&ocirc;tel de Crillon review", "cheval-blanc-paris": "Cheval Blanc Paris review"}


def cap(s):
    return s[0].upper() + s[1:]


def main():
    hotels = json.loads(HJ.read_text())
    by = {h["slug"]: i for i, h in enumerate(hotels)}
    for h in (CRILLON, CHEVAL, LUTETIA, JK):
        if h["slug"] in by:
            hotels[by[h["slug"]]] = h
        else:
            hotels.append(h)
    HJ.write_text(json.dumps(hotels, indent=1, ensure_ascii=False) + "\n")

    brief = PAGES / "hotels/cheval-blanc-paris.astro"
    if brief.exists():
        brief.unlink()  # the [slug] template now builds this URL from hotels.json

    vs = json.loads(VJ.read_text())
    pages = json.loads(VSP.read_text())
    for slug, v in VERSUS.items():
        a, b = v["hotels"]
        others = [k for k, o in VERSUS.items() if k != slug and (a in o["hotels"] or b in o["hotels"])]
        related = [{"href": f"/hotels/{a}.html", "label": REVIEW_LABEL[a]},
                   {"href": f"/hotels/{b}.html", "label": REVIEW_LABEL[b]}]
        for k in others[:2]:
            x, y = VERSUS[k]["hotels"]
            related.append({"href": f"/{k}.html", "label": f"{cap(LABELS[x])} or {LABELS[y]}"})
        related.append({"href": "/paris.html", "label": "My Paris guide"})
        entry = {k: val for k, val in v.items() if k != "hotels"}
        entry["related"] = related
        vs[slug] = entry
        pages[slug] = [a, b]
        (PAGES / f"{slug}.astro").write_text(
            f"---\nimport Versus from '../layouts/Versus.astro';\n---\n<Versus slug=\"{slug}\" />\n")
    VJ.write_text(json.dumps(vs, indent=1, ensure_ascii=False) + "\n")
    VSP.write_text(json.dumps(pages, indent=1, ensure_ascii=False) + "\n")
    QA.write_text(json.dumps(QUICK, indent=1, ensure_ascii=False) + "\n")
    print("hotels:", [h["slug"] for h in (CRILLON, CHEVAL, LUTETIA, JK)])
    print("versus:", list(VERSUS))


if __name__ == "__main__":
    main()
