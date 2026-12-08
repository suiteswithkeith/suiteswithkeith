#!/usr/bin/env python3
"""Build paris.html, the Paris destination guide, on the London guide's frame.

Reuses london.html's head styles, nav, footer and scripts (filters, compare-up-to-4,
List / Map view) and writes the Paris content: hero, intro and A to Z index, every hotel
at a glance with neighborhood filters, Best for grid, hotel by hotel, know before you go,
comparisons, FAQ and the inquiry form.

    python3 tools/paris_guide.py
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LONDON = (ROOT / "london.html").read_text()

TOURED, STAYED = "Toured December 2026", "Stayed December 2026"
CR, LM, CB, LU, JK = ("hotel-de-crillon-paris", "le-meurice-paris", "cheval-blanc-paris",
                      "mandarin-oriental-lutetia-paris", "jk-place-paris")

AREAS = ["Golden Triangle", "Concorde, Vend&ocirc;me &amp; Tuileries", "Louvre &amp; Pont Neuf", "Left Bank"]
RZ, PA, BR, BG = "ritz-paris", "hotel-plaza-athenee-paris", "le-bristol-paris", "bulgari-hotel-paris"
LR, GV, FQ = "la-reserve-paris", "four-seasons-george-v-paris", "hotel-barriere-fouquets-paris"

# order = the order of the hotel-by-hotel section
H = {
    CR: dict(name="H&ocirc;tel de Crillon", plain="Hôtel de Crillon", anchor="hotel-de-crillon", brand="Rosewood",
             area=AREAS[1], where="Place de la Concorde, 8th", visit=TOURED, lat=48.8676, lng=2.3214,
             imgs=["hotel-de-crillon/suite", "hotel-de-crillon/suite-living-room", "hotel-de-crillon/bar-salon"],
             style="Residential palace (Rosewood)",
             one="A ducal home on Place de la Concorde where no two rooms are alike and every one has a butler.",
             body="Rosewood spent four years restoring the Crillon to feel like a private residence, and it works. All 124 rooms and suites are different, every one comes with butler service, and Nonos, Paul Pairet&rsquo;s French grill, is full of Parisians. Chef Alan Taudon, from the George V, now runs the kitchens, with his new restaurant due in early 2027.",
             right_for="First-timers who picture classic Paris, families who want a suite plus a room, design lovers, celebrations",
             room=("A signature suite, for the view.", "Full Eiffel Tower views are confirmed only in the signature suites. For a group, take the whole 7th-floor artists&rsquo; floor."),
             notes=[("A butler for every room.", "Not just the suites, which is rare even among the palaces."),
                    ("The Lagerfeld suites.", "Two suites on the 4th floor designed by Karl Lagerfeld, looking over Place de la Concorde."),
                    ("The artists&rsquo; floor.", "Three Atelier d&rsquo;Artiste suites on the 7th: L&rsquo;&Eacute;crivain, Le Po&egrave;te and Le Peintre."),
                    ("A tub almost everywhere.", "Every room and suite has a shower and a tub, except two signature suites on the 7th floor.")],
             verdict="The most residential of the Paris palaces, and my pick for classic Paris grandeur.",
             best_for="Classic Paris, families who want a suite plus a room, celebrations"),
    LM: dict(name="Le Meurice", plain="Le Meurice", anchor="le-meurice", brand="Dorchester Collection",
             area=AREAS[1], where="Rue de Rivoli, on the Tuileries, 1st", visit=STAYED, lat=48.8651, lng=2.3283,
             imgs=[], style="Classic palace (Dorchester Collection)",
             one="One of my Paris stays: the Dorchester Collection classic facing the Tuileries, and the people are what make it.",
             body="Le Meurice is where I based myself for this Paris trip, on the rue de Rivoli with the Tuileries across the street. My clients return again and again, and it&rsquo;s the team that does it: dinner to my room in 20 minutes, a next-level turndown, a stunning breakfast room. From the door I walked to the Crillon, Cheval Blanc, Lutetia and J.K. Place and back without a taxi.",
             right_for="Classicists, first palace stays, anyone who wants the Tuileries outside the window",
             room=None, notes=[("Twenty-minute room service.", "Dinner arrived 20 minutes after I ordered it, my first night."),
                    ("Breakfast included.", "About &euro;75 per person at the hotel, included for two when you book through me."),
                    ("A mixed crowd.", "Sophisticated regulars alongside younger guests.")],
             verdict="My pick for classic Paris on foot, and for service that brings clients back.", best_for="Classic Paris, the Tuileries, walkers"),
    CB: dict(name="Cheval Blanc Paris", plain="Cheval Blanc Paris", anchor="cheval-blanc", brand="LVMH &middot; Cheval Blanc",
             area=AREAS[2], where="Pont Neuf, by the Louvre, 1st", visit=TOURED, lat=48.8590, lng=2.3424,
             imgs=["cheval-blanc-paris/pont-neuf-view", "cheval-blanc-paris/glass-corner", "cheval-blanc-paris/dior-spa-pool"],
             style="Contemporary palace (LVMH)",
             one="The most complete rooms I saw in Paris, the Seine in the window and six Michelin stars under one roof.",
             body="LVMH&rsquo;s palace sits at the top of La Samaritaine, right on the Seine at Pont Neuf. There are 72 keys, most of them suites, and even the entry room has a tub, a private hammam and a walk-in closet. Downstairs is the Dior Spa with a 30-meter pool; upstairs, Pl&eacute;nitude, Hakuba and Le Tout-Paris share six Michelin stars, with Langosteria looking at the Eiffel Tower.",
             right_for="Design lovers, food lovers, return visitors, families who want connecting rooms",
             room=("A junior suite with a winter garden.", "The most popular category, with the Seine outside. The top-floor ones see the Eiffel Tower too."),
             notes=[("Choose by view, not floor.", "Floors two to six share the same layout, with no premium for a higher floor in the same category."),
                    ("The longest hotel pool in Paris.", "Thirty meters, in the Dior Spa, with a full Dior boutique on site."),
                    ("Easy for families.", "A suite to a room, a Deluxe to a suite or two Deluxes together. The Deluxe Pont Neuf is the family pick."),
                    ("Langosteria in summer.", "The terrace pop-up runs from May to September.")],
             verdict="The pick for Paris at its most contemporary, and for food lovers.",
             best_for="Design lovers, food lovers, families"),
    LU: dict(name="Mandarin Oriental Lutetia", plain="Mandarin Oriental Lutetia", anchor="lutetia", brand="Mandarin Oriental",
             area=AREAS[3], where="Boulevard Raspail, Saint-Germain, 6th", visit=TOURED, lat=48.8510, lng=2.3271,
             imgs=["mandarin-oriental-lutetia/rooftop-view", "mandarin-oriental-lutetia/bar", "mandarin-oriental-lutetia/signature-suite-balcony"],
             style="The Left Bank&rsquo;s only palace (Mandarin Oriental)",
             one="I&rsquo;m really into Lutetia: the luxury option on the other side of the river, in a real neighborhood, full of real Parisians.",
             body="The only palace on the Left Bank, built in 1910 by the family behind Le Bon March&eacute; and shaped like a boat. After World War II it was where survivors of the camps came home. Today the dining is vibrant and fun, there&rsquo;s live music in the bar Thursday to Saturday, and the Raspail market sets up outside three times a week.",
             right_for="Return visitors, families, food and bar lovers, anyone who wants a real Paris neighborhood",
             room=("The signature suite with the balcony.", "About 520 square feet with views from the bathroom, the bedroom and the living room. For the ultimate, a <a href=\"/mandarin-oriental-lutetia-penthouse-paris.html\">penthouse suite</a> with its own rooftop."),
             notes=[("Families are easy.", "Connecting rooms are guaranteed at booking, with a kids&rsquo; treasure hunt and children&rsquo;s pool hours."),
                    ("A big, daylit spa.", "A 55-foot pool and a spacious gym, both with natural light, plus Pilates reformers."),
                    ("Herm&egrave;s next door.", "In the old swimming pool building; the concierge arranges appointments for suite guests."),
                    ("A great complement to J.K. Place.", "The two Left Bank options pair beautifully on a longer stay.")],
             verdict="The palace for living on the Left Bank, with the best energy of any hotel I saw in Paris.",
             best_for="Return visitors, families, food and bar lovers"),
    JK: dict(name="J.K. Place Paris", plain="J.K. Place Paris", anchor="jk-place", brand="J.K. Place",
             area=AREAS[3], where="Rue de Lille, 7th", visit=TOURED, lat=48.8592, lng=2.3235,
             imgs=["jk-place-paris/salon", "jk-place-paris/master-jk", "jk-place-paris/bedroom"],
             style="Boutique mansion (J.K. Place)",
             one="Palace-level service in a 29-room property on the Left Bank, for less than the palaces charge.",
             body="A former mansion on rue de Lille, a block from the Seine and a few minutes from the Mus&eacute;e d&rsquo;Orsay. The manager greets every guest and sits down for coffee at check-in, there&rsquo;s no bill at the table unless you ask, and about half of guests come back. It still has a spa with a pool and a real gym.",
             right_for="Couples, return visitors, travelers who want to be known by name",
             room=("A Master J.K.", "About 600 square feet, six of them, just below the Signature Suite. Only four rooms have a tub, so ask if a bath matters."),
             notes=[("The Classic is for one.", "The smallest room, about 250 square feet, is single occupancy only."),
                    ("Everything in the room.", "Minibar snacks, a coffee station and a walk-in closet; alcohol arranged on request."),
                    ("Quiet and residential.", "The 7th, by the National Assembly and the embassies.")],
             verdict="My pick for travelers who want to be known by name.",
             best_for="Couples, return visitors, being known by name"),
    RZ: dict(name="Ritz Paris", plain="Ritz Paris", anchor="ritz", brand="Ritz Paris",
             area=AREAS[1], where="Place Vend&ocirc;me, 1st", visit=TOURED, lat=48.8681, lng=2.3290,
             imgs=["ritz-paris/salon", "ritz-paris/facade"], style="The original grand palace",
             one="The hotel the word &ldquo;ritzy&rdquo; comes from: Bar Hemingway, the Ritz Club pool and a century of legends on Place Vend&ocirc;me.",
             body="C&eacute;sar Ritz opened it on Place Vend&ocirc;me in 1898, and the 2012&ndash;2016 restoration brought it all back to full shine: the gilded salons, the garden and the Ritz Club pool that looks like a Roman bath. There are 142 rooms and suites, about half of them suites, looked after by more than 600 staff.",
             right_for="Milestone trips, honeymoons, classicists, families who want connecting rooms",
             room=("The Executive Suite or above.", "That&rsquo;s where separate living rooms start. Even the entry Superior Rooms have two sinks, a tub and a separate shower."),
             notes=[("Four staff for every guest.", "More than 600 people for 142 rooms and suites."),
                    ("Built for families.", "About 80 percent of the rooms connect, and the Ritz Club pool has no restricted hours for children."),
                    ("Bar Hemingway.", "Twenty-six seats and no reservations, but guests can ask guest relations for a same-day spot."),
                    ("Classic means classic.", "Gilt, brocade and Louis XV throughout. If you lean modern, that&rsquo;s Cheval Blanc.")],
             verdict="The definitive Paris palace, for the trip that has to be perfect.",
             best_for="Milestones, honeymoons, classic Paris"),
    PA: dict(name="H&ocirc;tel Plaza Ath&eacute;n&eacute;e", plain="Hôtel Plaza Athénée", anchor="plaza-athenee", brand="Dorchester Collection",
             area=AREAS[0], where="Avenue Montaigne, 8th", visit=TOURED, lat=48.8662, lng=2.3044,
             imgs=["hotel-plaza-athenee-paris/facade", "hotel-plaza-athenee-paris/courtyard-ice-rink"],
             style="Classic palace, with Art Deco upper floors (Dorchester Collection)",
             one="Avenue Montaigne&rsquo;s red-awninged palace, for travelers who want to see and be seen.",
             body="Of Dorchester Collection&rsquo;s two Paris palaces, this is the one with the energy: the couture houses of Avenue Montaigne outside the door, the famous red awnings, and a lobby and courtyard where people come to be seen. There are 208 rooms, classic Parisian on floors one to six and Art Deco on seven and eight.",
             right_for="Fashion lovers, celebrations, travelers who want the buzz",
             room=("Pick the style first.", "Deluxe Rooms and Junior Suites come classic or Art Deco; the duplex suite is Art Deco only. Rooms facing Avenue Montaigne get partial Eiffel Tower views."),
             notes=[("The courtyard, all year.", "Mediterranean dining under red umbrellas in summer, an ice rink and chalet in winter."),
                    ("Balconies on the sixth.", "It&rsquo;s the only floor with balconies you can step onto; below it they&rsquo;re Juliet balconies."),
                    ("The Dior Spa.", "Right on Avenue Montaigne."),
                    ("Or its quieter sister.", "If you&rsquo;d rather slip in and out unnoticed, that&rsquo;s Le Meurice.")],
             verdict="The Paris palace with a scene, and the one you dress up for.",
             best_for="Fashion, celebrations, see and be seen"),
    BR: dict(name="Le Bristol Paris", plain="Le Bristol Paris", anchor="le-bristol", brand="Oetker Collection",
             area=AREAS[0], where="Rue du Faubourg Saint-Honor&eacute;, 8th", visit=TOURED, lat=48.8717, lng=2.3147,
             imgs=["le-bristol-paris/facade", "le-bristol-paris/pool"], style="Historic palace (Oetker Collection)",
             one="A historic palace with a real garden, a rooftop pool and some of the best suites in Paris.",
             body="With 189 rooms it&rsquo;s the second-largest palace in Paris, but it doesn&rsquo;t feel big, thanks to a garden of about 12,000 square feet open for lunch, dinner and tea from April to October. The pool is up on the sixth floor, and the gym was recently doubled in size.",
             right_for="Families, garden lovers, suite seekers",
             room=("The Imperial Suite, for a family.", "It connects to two junior suites to make a three-bedroom apartment. For an Eiffel view, the top-floor Honeymoon Suite or Suite Paris."),
             notes=[("The garden.", "Lunch, dinner and tea outside from April to October."),
                    ("The Eden Suite.", "A 1,500-square-foot terrace and its own private spa."),
                    ("Eiffel views live on the top floor.", "They&rsquo;re in constant demand, so tell me early.")],
             verdict="My pick for a garden in the city, and for a family suite.",
             best_for="Families, gardens, suites"),
    BG: dict(name="Bulgari Hotel Paris", plain="Bulgari Hotel Paris", anchor="bulgari", brand="Bulgari Hotels",
             area=AREAS[0], where="Avenue George V, 8th", visit=TOURED, lat=48.8680, lng=2.3009,
             imgs=["bulgari-hotel-paris/facade", "bulgari-hotel-paris/eiffel-view"], style="Contemporary Italian residence",
             one="One of the Paris hotels that impressed me most: 76 rooms that feel like a private residence, and the best gym in the city.",
             body="Bulgari Paris doesn&rsquo;t feel like a grand hotel, and that&rsquo;s the point. Just 76 rooms on the residential side of the Golden Triangle, a reception so discreet you barely notice it, a garden, the largest hotel gym I saw in Paris and Niko Romito&rsquo;s Italian restaurant. For ultra-VIPs there&rsquo;s a private entrance, parking and floor access.",
             right_for="Privacy seekers, wellness lovers, Eiffel Tower views",
             room=("A Bulgari Signature Suite.", "About 1,400 square feet, with a guaranteed Eiffel Tower view. In other rooms I ask the right person for a high floor the day before you arrive."),
             notes=[("The best gym in Paris.", "With a red-light bed, an ice bath and private coaching."),
                    ("Even the entry rooms are big.", "About 500 square feet."),
                    ("Bulgari or the Plaza?", "Both are in the Golden Triangle. The Plaza is the scene; Bulgari is the private residence.")],
             verdict="My pick for privacy, wellness and a guaranteed Eiffel Tower view.",
             best_for="Privacy, wellness, Eiffel views"),
    LR: dict(name="La R&eacute;serve Paris", plain="La Réserve Paris", anchor="la-reserve", brand="La R&eacute;serve",
             area=AREAS[0], where="Avenue Gabriel, 8th", visit=TOURED, lat=48.8693, lng=2.3150,
             imgs=["la-reserve-paris/salon", "la-reserve-paris/suite-doorway"], style="Empire mansion by Jacques Garcia",
             one="The palace experience in a boutique setting: 40 rooms in a former private mansion, with more than 200 staff.",
             body="This was the Duc de Morny&rsquo;s mansion, then Pierre Cardin&rsquo;s, and it still feels like a private house. Check-in happens in your suite, every guest has a butler, and the 16-meter pool is open 24 hours. The Empire salons are dark and rich; the rooms upstairs are bright and spacious, each with a tub, double vanity and separate shower.",
             right_for="Return visitors, discretion, couples",
             room=("An avenue-side suite.", "They face the Grand Palais, with the Eiffel Tower beyond. The two-bedroom suite has the full panorama."),
             notes=[("Le Gabriel.", "Three Michelin stars and just 24 seats, weekdays only. I book it with the room."),
                    ("A pool that never closes.", "Sixteen meters, open around the clock, a gift for jet lag."),
                    ("Dark downstairs, bright upstairs.", "The public rooms are moody Empire; the rooms are light and generous.")],
             verdict="My pick for travelers who have done Paris and want it quieter.",
             best_for="Return visitors, discretion, couples"),
    GV: dict(name="Four Seasons Hotel George V", plain="Four Seasons Hotel George V", anchor="george-v", brand="Four Seasons",
             area=AREAS[0], where="Avenue George V, 8th", visit=STAYED, lat=48.8689, lng=2.3007,
             imgs=["four-seasons-george-v-paris/courtyard-table", "four-seasons-george-v-paris/suite-salon"], style="Classic palace, renovated 2025",
             one="The largest Paris palace, freshly renovated, and the one that does everything well.",
             body="A full renovation finished in December 2025, and it shows. There are 243 rooms, six Michelin stars across Le Cinq, L&rsquo;Orangerie and Le George, two spa pools and 70 connecting-room combinations. Every suite above the Deluxe Suite is one of a kind, and partial Eiffel Tower views start in the Deluxe rooms if you know to ask.",
             right_for="Families, food lovers, Eiffel Tower views",
             room=("The Premi&egrave;re Suite.", "Its balcony has the same Eiffel Tower view as the Penthouse terrace."),
             notes=[("Partial Eiffel views aren&rsquo;t on the booking systems.", "I request them directly and the hotel holds the room."),
                    ("Six Michelin stars.", "Three at Le Cinq, two at L&rsquo;Orangerie, one at Le George."),
                    ("Best for families.", "Through me, 30% off the second room, with connecting rooms guaranteed.")],
             verdict="My top pick in Paris for families, and the palace that does everything well.",
             best_for="Families, food, Eiffel views"),
    FQ: dict(name="Fouquet&rsquo;s Paris", plain="Fouquet's Paris", anchor="fouquets", brand="Barri&egrave;re",
             area=AREAS[0], where="Champs-&Eacute;lys&eacute;es and Avenue George V, 8th", visit=STAYED, lat=48.8722, lng=2.3009,
             imgs=["hotel-barriere-fouquets-paris/champs-elysees-view", "hotel-barriere-fouquets-paris/facade", "hotel-barriere-fouquets-paris/harcourt-suite-living"], style="Glamorous palace by Jacques Garcia",
             one="The newest Paris palace, on the corner of the Champs-&Eacute;lys&eacute;es, and the best value of them all.",
             body="Fouquet&rsquo;s joined the official Paris palaces in June 2026. The first room is 37 square meters, upgraded at booking through me, and a sample night starts from about $1,400, the lowest of any palace. There&rsquo;s a just-renovated spa with a 15-meter pool, the famous brasserie downstairs, and oval top-floor windows that frame the Arc de Triomphe.",
             right_for="Value-smart palace stays, first trips, a pool in the city",
             room=("A Prestige Champs-&Eacute;lys&eacute;es room.", "Book the Deluxe through me and the upgrade puts you on the avenue."),
             notes=[("The best price of any palace.", "From about $1,400 for a sample March night for two."),
                    ("A real pool.", "Fifteen meters, heated, with a hammam and an ice room."),
                    ("It&rsquo;s lively.", "The Champs-&Eacute;lys&eacute;es is busy outside the door; that&rsquo;s the energy.")],
             verdict="My pick for a palace stay at the best price in Paris.",
             best_for="Value, a pool, the Champs-&Eacute;lys&eacute;es"),
}
ORDER = [CR, RZ, LM, PA, GV, FQ, BG, BR, LR, CB, LU, JK]

VS = [("jk-place-vs-mandarin-oriental-lutetia", JK, LU),
      ("hotel-de-crillon-vs-cheval-blanc-paris", CR, CB),
      ("mandarin-oriental-lutetia-vs-cheval-blanc-paris", LU, CB),
      ("mandarin-oriental-lutetia-vs-hotel-de-crillon", LU, CR),
      ("four-seasons-george-v-vs-cheval-blanc-paris", GV, CB),
      ("four-seasons-george-v-vs-ritz-paris", GV, RZ),
      ("four-seasons-george-v-vs-le-meurice-paris", GV, LM),
      ("four-seasons-george-v-vs-le-bristol-paris", GV, BR),
      ("four-seasons-george-v-vs-crillon-paris", GV, CR)]

AWARDS = [
    ("Best for the Left Bank", LU, "The only palace on this side of the river, in a real neighborhood, with Saint-Germain on the doorstep.", [JK]),
    ("Best for being known by name", JK, "Twenty-nine rooms, a coffee with the manager at check-in and no bill at the table unless you ask.", []),
    ("Best for food lovers", CB, "Four restaurants and six Michelin stars, including Langosteria with the Eiffel Tower in the windows.", [GV, CR]),
    ("Best rooms", CB, "Even the entry room has a tub, a private hammam and a walk-in closet.", []),
    ("Best for classic Paris grandeur", CR, "A ducal residence on Place de la Concorde, where no two rooms are alike.", [LM]),
    ("Best for butler service", CR, "Every room and suite has a butler, not just the suites.", []),
    ("Best for families", GV, "Seventy connecting-room combinations, and through me, 30% off the second room with connecting rooms guaranteed.", [LU, BR]),
    ("Best spa and pool", CB, "The Dior Spa and a 30-meter pool, the longest hotel pool in Paris.", [LU, BG]),
    ("Best for a local scene", LU, "Restaurants and a bar full of Parisians, with live music Thursday to Saturday.", []),
    ("Best for see and be seen", PA, "Avenue Montaigne, the red awnings and a courtyard people dress up for.", []),
    ("Best for Eiffel Tower views", BG, "Guaranteed in every Signature Suite and the Penthouse, and for other rooms I know exactly who to ask.", [CR, BR]),
    ("Best for privacy", BG, "Seventy-six rooms, a discreet reception, and a private entrance and parking for VIPs.", [LR, JK]),
    ("Best gym", BG, "The largest hotel gym I saw in Paris, with a red-light bed, an ice bath and private coaching.", [BR]),
    ("Best garden", BR, "About 12,000 square feet, with lunch, dinner and tea outside from April to October.", [BG]),
    ("Best all-rounder", GV, "Freshly renovated, with six Michelin stars, two spa pools, 70 connecting-room options and Eiffel views if you know how to ask.", [CB]),
    ("Best for a second trip to Paris", LR, "Forty rooms, check-in in your suite and a quiet street off the Champs-&Eacute;lys&eacute;es, for when you&rsquo;ve done the big palaces.", [JK]),
    ("Best for a milestone", RZ, "The original grand palace, for the anniversary or honeymoon that has to be perfect.", [CR]),
]

KNOW = [
    ("Pick a bank first.", "The Right Bank around the Concorde, the Tuileries and the Louvre is classic Paris: the palaces, the big sights and the shopping. The Left Bank, Saint-Germain and the 7th, is residential and local, with cafés, markets and a slower pace."),
    ("Match the hotel to the visit.", "First-timers usually love a classic Right Bank palace. Return visitors often prefer the Left Bank, where you can live like a Parisian for a few days."),
    ("Eiffel views are a suite thing.", "At most of these hotels a full Eiffel Tower view is confirmed only in certain suites. If it&rsquo;s the dream, tell me early and I&rsquo;ll book the right one."),
    ("Add a night or two at Versailles.", "Le Grand Contr&ocirc;le, Airelles&rsquo; fifteen-room hotel inside the palace gates, pairs beautifully with a Paris stay. Two nights there is perfect. <a href=\"/hotels/airelles-versailles-le-grand-controle.html\">My review</a>."),
    ("Book the big tables ahead.", "Pl&eacute;nitude, Hakuba and the best hotel restaurants fill up. Send me your dates and I&rsquo;ll have the concierge teams line them up with the rooms."),
]

RZ, PA, BR, BG = "ritz-paris", "hotel-plaza-athenee-paris", "le-bristol-paris", "bulgari-hotel-paris"
LR, GV, FQ = "la-reserve-paris", "four-seasons-george-v-paris", "hotel-barriere-fouquets-paris"


def L(slug, text):
    return f'<a href="/hotels/{slug}.html">{text}</a>'


FAQ = [
    ("What is the best hotel in Paris?",
     f"It depends on the trip. For the definitive milestone stay, {L(RZ, 'the Ritz')}. For the most complete rooms and the best food, {L(CB, 'Cheval Blanc')}. For warm, discreet service and the most walkable address, {L(LM, 'Le Meurice')}, where I stayed. For privacy and the best wellness in the city, {L(BG, 'Bulgari')}. For the Left Bank, {L(LU, 'Lutetia')}. Tell me who&rsquo;s traveling and I&rsquo;ll match you."),
    ("Should I stay on the Left Bank or the Right Bank in Paris?",
     f"For a first trip, the Right Bank: {L(CR, 'the Crillon')} on the Concorde, {L(LM, 'Le Meurice')} on the Tuileries, {L(RZ, 'the Ritz')} on Place Vend&ocirc;me or {L(CB, 'Cheval Blanc')} on the Seine. If you&rsquo;ve done Paris before, try the Left Bank, {L(LU, 'Lutetia')} or {L(JK, 'J.K. Place')}, or the quiet, residential {L(LR, 'La R&eacute;serve')} off the Champs-&Eacute;lys&eacute;es."),
    ("Which Paris hotels have Eiffel Tower views?",
     f"The surest is {L(BG, 'Bulgari')}, where every Signature Suite and the Penthouse comes with a guaranteed view. For other Bulgari rooms, I know who to ask and request a high floor the day before you arrive. At {L(LM, 'Le Meurice')}, the Prestige Suite, Eiffel View and the Belle Etoile penthouse terrace. At {L(CR, 'the Crillon')}, the signature suites, including Suite Bernstein&rsquo;s terrace. At {L(CB, 'Cheval Blanc')}, the Eiffel Tower Suites, the top-floor junior suites and Langosteria. At {L(LU, 'Lutetia')}, the two penthouse suites&rsquo; private rooftops. At {L(BR, 'Le Bristol')}, the top-floor suites. At {L(LR, 'La R&eacute;serve')}, the avenue-side suites, over the Grand Palais. At {L(PA, 'the Plaza Ath&eacute;n&eacute;e')}, partial views from the Avenue Montaigne side. At {L(GV, 'the Four Seasons George V')}, the Penthouse and Eiffel suites, the Premi&egrave;re Suite&rsquo;s balcony, and partial views from the Deluxe rooms up, which I request directly. In almost every case it&rsquo;s a suite thing, so tell me early."),
    ("Which Paris hotel has the best suite?",
     f"The Belle Etoile Suite at {L(LM, 'Le Meurice')}: a seventh-floor penthouse with a terrace wrapping 360 degrees over the Tuileries, the Eiffel Tower and the rooftops of Paris. Close behind: the Eden Suite at {L(BR, 'Le Bristol')}, with a 1,500-square-foot terrace and its own private spa, the private rooftops of {L(LU, 'Lutetia')}&rsquo;s penthouse suites and Suite Bernstein&rsquo;s terrace at {L(CR, 'the Crillon')}. See <a href=\"/le-meurice-belle-etoile-suite-paris.html\">the Belle Etoile Suite</a>."),
    ("Which Paris hotel is best for shopping?",
     f"{L(PA, 'The Plaza Ath&eacute;n&eacute;e')}, with the couture houses of Avenue Montaigne outside the door. For fine jewelry, {L(RZ, 'the Ritz')} on Place Vend&ocirc;me. On the Left Bank, {L(LU, 'Lutetia')}, steps from Le Bon March&eacute;, with the Herm&egrave;s flagship next door. {L(CB, 'Cheval Blanc')} sits atop La Samaritaine, with a Dior boutique inside, and {L(BR, 'Le Bristol')} is on the Faubourg Saint-Honor&eacute;."),
    ("Which Paris hotel is best for privacy?",
     f"{L(BG, 'Bulgari')}: 76 rooms that feel like a private residence, a discreet reception, and a private entrance, private parking and private floor access for VIPs. {L(LM, 'Le Meurice')} for discretion at palace scale: polished, personal and never a scene. For something smaller, {L(JK, 'J.K. Place')}: 29 rooms on a quiet residential street, where the team knows you by name. At {L(RZ, 'the Ritz')}, the private Cambon entrance lets you skip the crowds on Vend&ocirc;me. And at {L(LR, 'La R&eacute;serve')}, check-in happens privately in your suite, on a quiet street beside the &Eacute;lys&eacute;e Palace."),
    ("Which Paris hotel is best to see and be seen?",
     f"{L(PA, 'The Plaza Ath&eacute;n&eacute;e')} on Avenue Montaigne, with its red awnings and buzzing courtyard. For a local, Left Bank crowd, {L(LU, 'Lutetia')}, with live music in the bar Thursday to Saturday."),
    ("Which Paris hotel has the best spa and pool?",
     f"{L(BG, 'Bulgari')} for the most complete wellness: the largest hotel gym I saw in Paris, a red-light bed, an ice bath and private coaching. {L(CB, 'Cheval Blanc')}, with the Dior Spa and a 30-meter pool, the longest hotel pool in Paris. {L(GV, 'The George V')} has two spa pools, one at 38&deg;C and one at 32&deg;C. {L(BR, 'Le Bristol')} has its pool up on the sixth floor. {L(RZ, 'The Ritz')} has the Ritz Club, a gilded pool that looks like a Roman bath. {L(LU, 'Lutetia')}&rsquo;s 55-foot pool and gym are filled with daylight, and {L(JK, 'J.K. Place')} has a pool, sauna and gym, rare for a hotel of 29 rooms."),
    ("Which Paris luxury hotels have a pool?",
     f"{L(CB, 'Cheval Blanc')}, {L(GV, 'the Four Seasons George V')} (two), {L(BG, 'Bulgari')}, {L(RZ, 'the Ritz')}, {L(BR, 'Le Bristol')} (on the sixth floor), {L(LR, 'La R&eacute;serve')} (open 24 hours), {L(LU, 'Lutetia')}, {L(CR, 'the Crillon')}, {L(FQ, 'Fouquet&rsquo;s')} (15 meters) and {L(JK, 'J.K. Place')}. {L(LM, 'Le Meurice')} and {L(PA, 'the Plaza Ath&eacute;n&eacute;e')} don&rsquo;t have one."),
    ("Which Paris hotel has the best gym?",
     f"{L(BG, 'Bulgari')}: the largest hotel gym I saw in Paris, with a red-light bed, an ice bath and private coaching. {L(BR, 'Le Bristol')} recently doubled its gym, adding free weights, a coaching room and reformer Pilates, and {L(LU, 'Lutetia')}&rsquo;s gym is filled with daylight."),
    ("Which Paris hotels have a garden?",
     f"{L(BR, 'Le Bristol')} has about 12,000 square feet of garden, open for lunch, dinner and tea from April to October. {L(BG, 'Bulgari')} has one too, rare in the Golden Triangle, and {L(JK, 'J.K. Place')} moves dinner into its courtyard in summer."),
    ("Should I stay at Versailles instead of doing a day trip?",
     "If Versailles matters to you, yes. At <a href=\"/hotels/airelles-versailles-le-grand-controle.html\">Airelles Le Grand Contr&ocirc;le</a>, the only hotel inside the palace grounds, you see the Hall of Mirrors after closing, the Petit Trianon without the crowds and dinner at Alain Ducasse&rsquo;s Royal Feast. I stayed in December 2026, and two nights is the right length. Here&rsquo;s <a href=\"/is-le-grand-controle-versailles-worth-it.html\">whether it&rsquo;s worth it</a>, and how it compares with <a href=\"/airelles-le-grand-controle-vs-waldorf-astoria-versailles.html\">the Waldorf Astoria Trianon Palace</a>."),
    ("Which Paris hotel is best for a honeymoon?",
     f"{L(LM, 'Le Meurice')}, where couples I&rsquo;ve sent have loved it. {L(RZ, 'The Ritz')}, for the honeymoon that has to be perfect. For an Eiffel balcony, the Premi&egrave;re Suite at {L(GV, 'the George V')}. For a balcony with a view, the signature suite at {L(LU, 'Lutetia')}, the most romantic I saw in Paris. For Paris at its most contemporary, a winter-garden junior suite on the Seine at {L(CB, 'Cheval Blanc')}. See my full list of <a href=\"/best-honeymoon-hotels-paris.html\">the best honeymoon hotels in Paris</a>."),
    ("Which Paris hotel is best for first-time visitors?",
     f"{L(LM, 'Le Meurice')}. It faces the Tuileries, with the Louvre, Place Vend&ocirc;me and the Concorde all on foot; I once walked almost 10 miles in a day from here without needing a taxi. {L(RZ, 'The Ritz')} is the other classic first great Paris trip."),
    ("Which Paris hotel is best for families?",
     f"{L(GV, 'The Four Seasons George V')}, my top pick: 70 connecting-room combinations, and booking through me gets you 30% off the second room with connecting rooms guaranteed. {L(LU, 'Lutetia')} also guarantees connecting rooms at booking and has a kids&rsquo; program and children&rsquo;s pool hours. The Imperial Suite at {L(BR, 'Le Bristol')} opens into a three-bedroom apartment with a kitchen. About 80 percent of rooms at {L(RZ, 'the Ritz')} connect, and its pool has no restricted hours for children. {L(CB, 'Cheval Blanc')} connects rooms in every combination, and at {L(CR, 'the Crillon')} a suite connects to a room."),
    ("Which Paris hotel has the best restaurants?",
     f"{L(CB, 'Cheval Blanc')}: four restaurants, with six Michelin stars across Pl&eacute;nitude, Hakuba and Le Tout-Paris, plus Langosteria. {L(GV, 'The Four Seasons George V')} matches it with six stars of its own, at Le Cinq, L&rsquo;Orangerie and Le George. For a livelier, more local dining room, {L(LU, 'Lutetia')}; for a grill Parisians love, Nonos at {L(CR, 'the Crillon')}; for two Michelin stars under a painted ceiling, Alain Ducasse at {L(LM, 'Le Meurice')}; for Italian, Niko Romito at {L(BG, 'Bulgari')}."),
    ("Which Paris hotel has the best bar?",
     f"Bar Hemingway at {L(RZ, 'the Ritz')}: 26 seats, no music and the most storied bar in Paris. For live music, {L(LU, 'Lutetia')}, with a local crowd, or {L(BG, 'Bulgari')}."),
    ("Where is the best afternoon tea in Paris?",
     f"Le Dal&iacute; at {L(LM, 'Le Meurice')}, with pastries by C&eacute;dric Grolet. In winter, the chalet beside the ice rink at {L(PA, 'the Plaza Ath&eacute;n&eacute;e')}."),
    ("Which Paris hotels have balconies or terraces?",
     f"{L(LU, 'Lutetia')}&rsquo;s signature suite balcony and penthouse rooftops, Suite Bernstein&rsquo;s terrace at {L(CR, 'the Crillon')} and the Belle Etoile terrace at {L(LM, 'Le Meurice')}. At {L(PA, 'the Plaza Ath&eacute;n&eacute;e')}, only the sixth floor has balconies you can step onto; below it they&rsquo;re Juliet balconies. {L(CB, 'Cheval Blanc')}&rsquo;s junior suites have enclosed winter gardens."),
    ("Which Paris hotels have a bathtub in every room?",
     f"{L(CB, 'Cheval Blanc')} (with a private hammam too), {L(LR, 'La R&eacute;serve')} (with a double vanity and separate shower), {L(LU, 'Lutetia')} and {L(RZ, 'the Ritz')}. At {L(CR, 'the Crillon')} every room but two 7th-floor suites has one. {L(JK, 'J.K. Place')} has only four, so tell me if a bath matters."),
    ("Which Paris hotel is best at Christmas?",
     f"{L(PA, 'The Plaza Ath&eacute;n&eacute;e')}, where the courtyard becomes an ice rink with a chalet you can book for a table or a private party. At {L(RZ, 'the Ritz')}, the b&ucirc;che de No&euml;l from Le Comptoir and a festive class at the Escoffier school, which books up early."),
    ("Which Paris hotel is best in summer?",
     f"{L(LM, 'Le Meurice')}, with the Tuileries at their best across the street. {L(PA, 'The Plaza Ath&eacute;n&eacute;e')} turns its courtyard into a Mediterranean restaurant, {L(CB, 'Cheval Blanc')} opens the Langosteria terrace from May to September, and {L(JK, 'J.K. Place')} dines in its courtyard."),
    ("What is the only palace hotel on the Left Bank?",
     f"{L(LU, 'Mandarin Oriental Lutetia')}. It&rsquo;s the only hotel on the Left Bank with France&rsquo;s Palace distinction."),
    ("Is there a smaller alternative to the Paris palaces?",
     f"{L(JK, 'J.K. Place Paris')}: palace-level service in 29 rooms on the Left Bank, for less than the palaces charge."),
    ("What is the best-value palace hotel in Paris?",
     f"{L(FQ, 'Fouquet&rsquo;s')}, the newest palace, on the corner of the Champs-&Eacute;lys&eacute;es. A sample March night for two starts from about $1,400 through me, with a 37-square-meter first room upgraded at booking, breakfast and a dining credit."),
    ("Which Paris hotel has a butler for every room?",
     f"{L(CR, 'The H&ocirc;tel de Crillon')}. Every room and suite has butler service."),
]


def src(p):
    return f"/images/hotels/{p}.jpg"


def url(s):
    return f"/hotels/{s}.html"


def first_img(s):
    return src(H[s]["imgs"][0]) if H[s]["imgs"] else ""


def az():
    items = sorted(ORDER, key=lambda s: re.sub(r"^(the |h&ocirc;tel de )", "", H[s]["plain"].lower().replace("hôtel de ", "")))
    letters, links, seen = [], [], set()
    for s in items:
        key = re.sub(r"^(the |hôtel de )", "", H[s]["plain"].lower())[0].upper()
        idattr = ""
        if key not in seen:
            seen.add(key); letters.append(key); idattr = f' id="az-{key}"'
        links.append(f'<a{idattr} href="{url(s)}">{H[s]["name"]}<small>{H[s]["where"]}</small></a>')
    ls = "".join(f'<a href="#az-{k}">{k}</a>' for k in letters)
    style = re.search(r"<style>\.az-ix\{.*?</style>", LONDON, re.S).group(0)
    return (style + f'<div class="az-ix"><div class="az-ix-h"><b>Every review, A to Z</b><span>{len(ORDER)} hotels</span></div>'
            f'<div class="az-ix-l">{ls}</div><div class="az-ix-c">{"".join(links)}</div></div>')


def hero_intro():
    toc = "".join(f'<a class="toc-link" href="#{a}">{t}</a>\n' for a, t in [
        ("all-hotels", "Every hotel, at a glance"), ("best-of", "Best for&hellip;"), ("hotels", "The hotels"),
        ("versailles", "Beyond Paris: Versailles"), ("know", "Know before you go"), ("compare", "Head-to-head"), ("faq", "Paris FAQ")])
    return f'''<header class="hero" style="min-height:min(78svh,720px);">
<img class="hero-img" src="{src('mandarin-oriental-lutetia/rooftop-view')}" alt="The Eiffel Tower and Les Invalides from a penthouse rooftop at Mandarin Oriental Lutetia" width="1400" height="934" fetchpriority="high">
<div class="container">
<p class="eyebrow">Destination guide &middot; France</p>
<h1 class="display-xl" style="margin-top:18px;">Paris,<br><em>hotel by hotel</em></h1>
<p class="sub">The Paris hotels I stayed at and toured in December 2026, who each one is for, and whether to choose the Left Bank or the Right. More are coming as I finish the trip.</p>
<div class="hero-ctas"><a class="btn" href="#inquire" data-gtag-label="start_planning" data-gtag-location="guide_hero">Plan my Paris stay</a></div>
</div>
</header>
<section class="section">
<div class="container intro-grid">
<div class="reveal">
<p class="deck" style="max-width:44ch;">The first Paris decision isn&rsquo;t which hotel. It&rsquo;s which side of the river.</p>
<p class="body-2" style="margin-top:18px; max-width:56ch;">The Right Bank is classic Paris: the Concorde, the Tuileries, the Louvre and the great palaces. The Left Bank, Saint-Germain and the 7th, is where Paris feels like a neighborhood, with markets, caf&eacute;s and fewer tour buses.</p>
<p class="body-2" style="margin-top:18px; max-width:56ch;">In December 2026 I stayed at Le Meurice, the Four Seasons George V and Fouquet&rsquo;s, and toured the H&ocirc;tel de Crillon, the Ritz, the Plaza Ath&eacute;n&eacute;e, Le Bristol, Bulgari, La R&eacute;serve, Cheval Blanc, Mandarin Oriental Lutetia and J.K. Place. Here is where I would send my own clients, and why.</p>
{az()}
</div>
<div class="reveal" style="display:flex; flex-direction:column; gap:10px;">
<figure style="margin:0 0 26px;"><img src="/images/keith/keith-paris-eiffel.jpg" alt="Keith Pence on a balcony at the Plaza Athénée with the Eiffel Tower behind him" width="667" height="1000" loading="lazy" decoding="async" style="width:100%; max-width:340px; aspect-ratio:4/5; object-fit:cover; object-position:50% 40%; display:block;"><figcaption class="body-2" style="font-size:.85rem; font-style:italic; margin-top:8px;">Me on a balcony at the <a href="/hotels/hotel-plaza-athenee-paris.html">Plaza Ath&eacute;n&eacute;e</a>, December 2026, on the hotel visits behind this guide.</figcaption></figure>
<p class="stamp plain" style="font-weight:400; color:var(--brass);">On this page</p>
{toc}</div>
</div>
</section>
'''


def review_photos(s):
    """Every photo in the hotel review's slideshow, in order, so the guide card swipes through all of them."""
    page = Path(__file__).resolve().parent.parent / "hotels" / f"{s}.html"
    if not page.exists():
        return []
    car = re.search(r'<section class="cn-carousel".*?</section>', page.read_text(), re.S)
    out = []
    for m in re.finditer(r'<figure.*?<img[^>]*src="([^"]+)"', car.group(0) if car else "", re.S):
        if m.group(1) not in out:
            out.append(m.group(1))
    return out


def media(s):
    imgs = review_photos(s) or [src(p) for p in H[s]["imgs"]]
    if not imgs:
        return '<span class="hl-media"><span class="hl-noimg">Photos coming</span></span>'
    t = "".join(f'<img src="{p}" alt="{H[s]["plain"]}" loading="lazy" decoding="async">' for p in imgs)
    nav = ('<button type="button" class="hl-nv hl-p" aria-label="Previous photo">&#8249;</button>'
           '<button type="button" class="hl-nv hl-n" aria-label="Next photo">&#8250;</button>') if len(imgs) > 1 else ""
    return f'<span class="hl-media"><span class="hl-track">{t}</span>{nav}</span>'


def glance():
    style = re.search(r"<style>\.hl-head\{.*?</style>", LONDON, re.S).group(0)
    chips = '<button type="button" class="hl-chip on" data-a="">All</button>' + "".join(
        f'<button type="button" class="hl-chip" data-a="{a}">{a}</button>' for a in AREAS)
    rows = ""
    for s in sorted(ORDER, key=lambda s: AREAS.index(H[s]["area"])):
        h = H[s]
        tab = "hl-tab hl-stay" if h["visit"] == STAYED else "hl-tab"
        rows += (f'<div class="hl-row" data-area="{h["area"]}"><div class="{tab}">{h["visit"].split()[0]}</div>'
                 f'<label class="hl-cmp"><input type="checkbox" value="{s}" aria-label="Compare {h["plain"]}">Compare</label>'
                 f'<a class="hl-card" href="{url(s)}"><span class="hl-txt"><span class="hl-brand">{h["brand"]}</span>'
                 f'<span class="hl-name">{h["name"]}</span><span class="hl-loc">{h["where"]}</span>'
                 f'<span class="hl-one">{h["one"]}</span><span class="hl-go">Read my review &rarr;</span></span>'
                 f'{media(s)}</a></div>')
    script = re.search(r'<script>\(function\(\)\{document\.querySelectorAll\("\.hl-media"\).*?</script>', LONDON, re.S).group(0)
    script = script.replace("london_area_filter", "paris_area_filter")
    return (style + '<section class="section" id="all-hotels" style="scroll-margin-top:70px;"><div class="container">'
            '<div class="hl-head sec-head reveal"><div><span class="eyebrow">At a glance</span>'
            '<h2 class="display-l">Every hotel I&rsquo;ve seen in Paris</h2></div>'
            f'<span class="hl-count">{len(ORDER)} hotels &middot; all bookable through me</span></div>'
            f'<div class="hl-chips">{chips}</div>{rows}</div></section>' + script)


def best_of():
    # The category picker shared with paris-palace-hotels-compared.html (tools/guide_picks.py).
    from guide_picks import section
    return section("Paris")


def hotel_blocks():
    out = ""
    for n, s in enumerate(ORDER):
        h = H[s]
        flip = " flip" if n % 2 else ""
        fig = (f'<figure class="reveal hp-media"><a href="{url(s)}"><img src="{first_img(s)}" alt="{h["plain"]}" loading="lazy" decoding="async"></a></figure>'
               if h["imgs"] else '<figure class="reveal hp-media"><span class="hl-noimg" style="aspect-ratio:4/3;background:#E9E3D6;">Photos coming</span></figure>')
        kv = f'<div class="kv-row"><dt>Right for</dt><dd>{h["right_for"]}</dd></div>'
        if h["room"]:
            kv += (f'<div class="kv-row"><dt>Room I&rsquo;d book</dt><dd><b>{h["room"][0]}</b>'
                   f'<span class="body-2" style="display:block; font-size:.9rem; margin-top:4px;">{h["room"][1]}</span></dd></div>')
        notes = ""
        if h["notes"]:
            ps = "".join(f'<p class="hp-note"><b>{b}</b> <span>{t}</span></p>' for b, t in h["notes"])
            second = (f'<img src="{src(h["imgs"][1])}" alt="{h["plain"]}" loading="lazy" decoding="async" style="margin-top:24px; aspect-ratio:4/3; object-fit:cover;">'
                      if len(h["imgs"]) > 1 else "")
            notes = (f' <div class="hp-notes"> <div class="reveal"> <p class="stamp plain" style="font-weight:400; color:var(--brass); margin-bottom:16px;">Keith&rsquo;s notes</p> {ps} </div>'
                     f' <div class="reveal"> <p class="stamp plain" style="font-weight:400; color:var(--brass); margin-bottom:16px;">The verdict</p> <div class="verdict"><p>{h["verdict"]}</p></div> {second} </div> </div>')
        btn = "Read the full review" if h["visit"] == TOURED else "See the hotel"
        out += (f'<div class="hp-block" id="{h["anchor"]}" style="scroll-margin-top:70px;"> <div class="hp-grid{flip}"> {fig} <div class="reveal">'
                f' <span class="eyebrow">{h["where"]} &middot; {h["visit"]}</span>'
                f' <h3 class="display-m hp-name" style="font-size:clamp(1.792rem,3.36vw,2.352rem); margin-top:12px;"><a href="{url(s)}">{h["name"]}</a></h3>'
                f' <p class="deck" style="margin-top:8px; font-size:1.05rem;">{h["style"]}</p> <p class="body-2" style="margin-top:18px;">{h["body"]}</p>'
                f' <dl class="kv" style="margin-top:26px;">{kv}</dl> <p style="margin-top:24px;"><a class="btn btn-ghost" href="{url(s)}">{btn}</a></p> </div> </div>{notes} </div>\n')
    return ('<section class="section" id="hotels" style="scroll-margin-top:70px;">\n<div class="container">\n'
            '<div class="sec-head reveal"><span class="eyebrow">Hotel by hotel</span><h2 class="display-l">Where I would stay in Paris</h2>\n'
            '<p class="deck" style="margin-top:16px; max-width:50ch;">Eleven very different hotels, each matched to the traveler it suits.</p></div>'
            '<div class="mv" data-hide=".hp-list" style="margin-top:26px;"></div>\n'
            f'<div class="hp-list">\n{out}</div>\n</div>\n</section>\n')


def versailles():
    d = "/images/hotels/airelles-versailles-le-grand-controle/"
    links = "".join(f'<a href="{h}" style="display:inline-block; margin:10px 28px 0 0; font-size:13px; letter-spacing:.2em; text-transform:uppercase; color:var(--brass); text-decoration:none;">{t} &rarr;</a>'
                    for h, t in [("/hotels/airelles-versailles-le-grand-controle.html", "Read my review"),
                                 ("/is-le-grand-controle-versailles-worth-it.html", "Is it worth it?"),
                                 ("/airelles-le-grand-controle-vs-waldorf-astoria-versailles.html", "Or the Trianon Palace")])
    return ('<style>.vx{display:grid;gap:clamp(24px,4vw,56px);align-items:center}@media(min-width:860px){.vx{grid-template-columns:1.1fr 1fr}}'
            '.vx img{width:100%;aspect-ratio:3/2;object-fit:cover;display:block}</style>'
            '<section class="section" id="versailles" style="scroll-margin-top:70px;">\n<div class="container">\n<div class="vx reveal">'
            f'<figure style="margin:0;"><img src="{d}palace-orangerie-sunset.jpg" alt="The Palace of Versailles above the Orangerie at sunset" width="1600" height="1066" loading="lazy" decoding="async"></figure>'
            '<div><span class="eyebrow">Beyond Paris</span><h2 class="display-l" style="margin-top:12px;">A night inside <i>Versailles</i></h2>'
            '<p class="body-2" style="margin-top:18px; max-width:52ch;">Airelles Le Grand Contr&ocirc;le is fifteen rooms inside the gates of the palace, a 1681 house furnished with 18th-century originals. '
            'After closing you walk the Hall of Mirrors with nobody else in it, the next morning a guide takes you through the Petit Trianon, and dinner is Alain Ducasse&rsquo;s Royal Feast, '
            'where you&rsquo;re given a name for the night. I stayed in December 2026. Add two nights before or after Paris; for what&rsquo;s included, I think it&rsquo;s a great deal.</p>'
            f'<div style="margin-top:8px;">{links}</div></div></div>\n</div>\n</section>\n')


def know():
    rows = "".join(f'<div class="kv-row"><dt>{i:02d}</dt><dd><b>{b}</b> <span class="body-2">{t}</span></dd></div>'
                   for i, (b, t) in enumerate(KNOW, 1))
    return ('<section class="section" id="know" style="padding-top:0; scroll-margin-top:70px;">\n<div class="container">\n'
            '<div class="sec-head reveal"><span class="eyebrow">Know before you go</span><h2 class="display-l">The fine print, from your advisor</h2></div>\n'
            f'<dl class="kv reveal">{rows}</dl>\n</div>\n</section>\n')


def compare():
    style = re.search(r"<style>\.vc-row\{.*?</style>", LONDON, re.S).group(0)
    cards = ""
    for slug, a, b in VS:
        cards += (f'<a class="vc" href="/{slug}.html"><span class="vc-m two"><img src="{first_img(a)}" alt="" loading="lazy" decoding="async">'
                  f'<img src="{first_img(b)}" alt="" loading="lazy" decoding="async"></span><span class="vc-b"><span class="vc-a">{H[a]["name"]}</span>'
                  f'<span class="vc-or">or</span><span class="vc-a">{H[b]["name"]}</span><span class="vc-go">Compare &rarr;</span></span></a>')
    return (style + '<section class="section" id="compare" style="scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal">'
            '<span class="eyebrow">Head-to-head</span><h2 class="display-l">Deciding between two?</h2>'
            '<p class="deck" style="margin-top:14px;">Swipe through every Paris comparison I&rsquo;ve written from my visits.</p></div>'
            f'<div class="vc-row" id="vc-row">{cards}</div></div></section>\n')


def faq():
    items = "".join(f'<details><summary>{q}</summary><p class="body-2">{a}</p></details>' for q, a in FAQ)
    return ('<section class="section" id="faq" style="scroll-margin-top:70px;">\n<div class="container" style="max-width:820px;">\n'
            '<div class="sec-head reveal"><span class="eyebrow">Before you ask</span><h2 class="display-l">Paris FAQ</h2></div>\n'
            f'<div class="vs-faq reveal">{items}</div>\n</div>\n</section>\n')


def inquire():
    i = LONDON.find('<section class="section inquire"')
    s = LONDON[i:LONDON.find("<footer", i)]
    opts = "<option>Not sure yet</option>" + "".join(
        f"<option>{H[x]['name']}</option>" for x in sorted(ORDER, key=lambda x: H[x]["plain"]))
    s = re.sub(r"(<option value=\"\" selected disabled>Choose a hotel</option>).*?(</select>)", lambda m: m.group(1) + opts + m.group(2), s, flags=re.S)
    return (s.replace("Inquiry: London", "Inquiry: Paris").replace('value="london"', 'value="paris"')
             .replace("London in May, 4 nights", "Paris in May, 4 nights")
             .replace("4 nights &middot; anniversary &middot; then Paris", "4 nights &middot; anniversary &middot; then London"))


def strip(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t))


def head():
    h = LONDON[:LONDON.find('<nav class="nav"')]
    title = "Where to Stay in Paris: Luxury Hotel Guide (2026) | Suites With Keith"
    desc = ("Where to stay in Paris, from Keith's December 2026 stays and site visits: the Ritz, Crillon, Plaza Athénée, George V, Fouquet's, Bulgari, "
            "Le Bristol, La Réserve, Cheval Blanc, Lutetia, J.K. Place and Le Meurice compared, Left Bank or Right, best-for picks, a map and FAQs.")
    img = "https://suiteswithkeith.com" + src("mandarin-oriental-lutetia/rooftop-view")
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, h)
    h = h.replace("https://suiteswithkeith.com/london.html", "https://suiteswithkeith.com/paris.html")
    h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + img, h)
    h = re.sub(r'(<link rel="preload" as="image" href=")[^"]*', lambda m: m.group(1) + src("mandarin-oriental-lutetia/rooftop-view"), h)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": "Where to Stay in Paris: Luxury Hotel Guide (2026)",
           "description": "Keith's Paris hotel guide from his December 2026 stays and site visits: Ritz Paris, Hôtel de Crillon, Hôtel Plaza Athénée, Four Seasons Hotel George V, Bulgari Hotel Paris, Le Bristol Paris, La Réserve Paris, Cheval Blanc Paris, Mandarin Oriental Lutetia, J.K. Place Paris and Le Meurice. Who each one suits and whether to choose the Left Bank or the Right.",
           "image": img, "datePublished": "2026-12-03",
           "author": {"@type": "Person", "name": "Keith Pence", "url": "https://suiteswithkeith.com/about.html"},
           "publisher": {"@type": "Organization", "name": "Suites With Keith", "url": "https://suiteswithkeith.com/"},
           "mainEntityOfPage": "https://suiteswithkeith.com/paris.html"}
    h = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',
               lambda m: f'<script type="application/ld+json">{json.dumps(art, ensure_ascii=False)}</script>', h, flags=re.S)
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}
    h = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
               lambda m: f'<script type="application/ld+json">{json.dumps(fq, ensure_ascii=False)}</script>', h, flags=re.S)
    return h


def tail():
    t = LONDON[LONDON.find('<footer class="site">'):].replace("Plan my London stay", "Plan my Paris stay")
    mapd = {"country": "Paris", "hotels": [
        {"name": strip(H[s]["name"]), "href": f'#{H[s]["anchor"]}', "img": first_img(s),
         "sub": f'{H[s]["where"]} &middot; {H[s]["style"]}', "group": "", "cta": "See my take",
         "lat": H[s]["lat"], "lng": H[s]["lng"]} for s in ORDER]}
    hl = {s: {"name": strip(H[s]["name"]), "name_html": H[s]["name"], "url": url(s), "img": first_img(s),
              "brand": H[s]["brand"], "where": H[s]["where"], "style": H[s]["style"], "best_for": H[s]["best_for"],
              "verdict": H[s]["verdict"] or H[s]["one"], "stat": "", "suite": "", "perks": "", "visit": H[s]["visit"]}
          for s in ORDER}
    t = re.sub(r'(<script type="application/json" id="swk-map-data">).*?(</script>)',
               lambda m: m.group(1) + json.dumps(mapd, ensure_ascii=False) + m.group(2), t, flags=re.S)
    t = re.sub(r'(<script type="application/json" id="hl-data">).*?(</script>)',
               lambda m: m.group(1) + json.dumps(hl, ensure_ascii=False) + m.group(2), t, flags=re.S)
    return t


def nav():
    i = LONDON.find('<nav class="nav"')
    return LONDON[i:LONDON.find('<header class="hero"', i)]


def main():
    page = (head() + nav() + hero_intro() + glance() + best_of() + hotel_blocks() + versailles() + know() + compare() + faq()
            + inquire() + tail())
    # One hotel list per page: the glance list keeps the map toggle (see one_hotel_list.py).
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from one_hotel_list import fix
    page = fix(page)
    (ROOT / "paris.html").write_text(page)
    print("paris.html", len(page))


if __name__ == "__main__":
    main()
