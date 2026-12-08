#!/usr/bin/env python3
"""Every Paris head-to-head: the George V against each of the others (written out below), and every other pair (tools/paris_pairs.py).

Same pipeline as tools/paris_data.py (versus.json + .astro stubs + tools/maps/vs-pages.json), without
touching hotels.json. Then render and add maps:

    python3 tools/paris_versus_all.py [slug-substring ...]   (e.g. fouquets: only those pages)
    VS_TPL=hotel-de-crillon-vs-cheval-blanc-paris python3 tools/render_versus.py <slug> ...
    python3 tools/maps/insert.py $PWD/tools/maps/regions/out-paris.json

Room sizes and "from about" prices: a sample one-night March 2027 stay for two on Keith's rates
(Fora search, December 2026), rounded. Never show exact rates.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VJ = ROOT / "phase1/src/data/versus.json"
VSP = ROOT / "tools/maps/vs-pages.json"
PAGES = ROOT / "phase1/src/pages"

GV = "four-seasons-george-v-paris"


def img(d, n):
    return f"/images/hotels/{d}/{n}.jpg"


STAMP = "From my December 2026 stays and site visits"
FOOT = ("Both are bookable through me at the same rate as booking direct, with breakfast for two every day. "
        "Prices are a sample March night for two and move with the dates.")

# The George V's side of every table, so the facts stay identical across all ten pages.
G = {
    "Where": "Avenue George V, Golden Triangle, 8th",
    "Size": "243 rooms and suites",
    "Room you get": "Superior upgraded to Deluxe at booking, 38&ndash;50 m&sup2;",
    "Price": "From about $2,800 a night",
    "Dining": "Six Michelin stars, at Le Cinq, L&rsquo;Orangerie and Le George",
    "Spa": "Two spa pools, at 38&deg;C and 32&deg;C",
    "Families": "70 connecting combinations; 30% off a second room through me",
}
GV_CHOOSE_IMG = {"img": img(GV, "room"), "alt": "A Premier Room at the Four Seasons George V, in cream and champagne", "w": 1600, "h": 1066}


def gv_choose(h3, lead, pic=None):
    c = {"eyebrow": "Choose the George V", "h3": h3, "lead": lead}
    c.update(pic or GV_CHOOSE_IMG)
    return c


def rows(other, keys=("Where", "Style", "Size", "Room you get", "Price", "Dining", "Spa", "Families")):
    gv_style = "Classic French palace, renovated in 2025"
    out = []
    for k in keys:
        a = gv_style if k == "Style" else G.get(k, "")
        if k in other:
            out.append([k, a, other[k]])
    for k, v in other.items():  # extra rows specific to this pair
        if k not in keys:
            out.append(v)
    return out


VERSUS = {
    "four-seasons-george-v-vs-ritz-paris": {
        "hotels": [GV, "ritz-paris"],
        "title": "Four Seasons George V or the Ritz Paris | Suites With Keith",
        "description": "Four Seasons George V or the Ritz Paris? Keith compares them from his December 2026 visits: room sizes, what booking through him gets you, dining, pools and families.",
        "h1_a": "The George V", "h1_b": "the Ritz?",
        "deck": "The two most famous palaces in Paris, and the two most expensive ways in. One is the definitive grand hotel on Place Vend&ocirc;me; the other is the freshly renovated palace that does everything well.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want space and a hotel that does it all",
                      "Bigger rooms for less, six Michelin stars, two spa pools and the easiest family set-up in Paris, all freshly renovated."),
            {"eyebrow": "Choose the Ritz", "h3": "If it has to be the Ritz",
             "lead": "The original Paris palace on Place Vend&ocirc;me: Bar Hemingway, the Ritz Club pool, four staff for every guest. For the milestone that has to be perfect.",
             "img": img("ritz-paris", "salon"), "alt": "A gilded salon at the Ritz Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Place Vend&ocirc;me, 1st",
            "Style": "The original grand palace, gilt and Louis XV",
            "Size": "142 rooms and suites, about half of them suites",
            "Room you get": "Superior upgraded to Executive at booking, 40 m&sup2;",
            "Price": "From about $3,100 a night",
            "Dining": "L&rsquo;Espadon, Bar Hemingway and the garden",
            "Spa": "The Ritz Club pool, like a Roman bath",
            "Families": "About 80% of rooms connect; no kids&rsquo; hours at the pool",
        }),
        "verdict": {"h2": "The legend, or the better room?", "paras": [
            "If the trip is about the Ritz itself, the name, Place Vend&ocirc;me and a drink at Bar Hemingway, nothing else will do, and it&rsquo;s worth every bit of the price for a milestone.",
            "For everyone else, the George V gives you more for less: the entry room is bigger, the food is better and families have the easiest time of any palace in Paris. They&rsquo;re about half an hour apart on foot, so you can stay at one and have a drink at the other.",
        ]},
        "subject": "George V vs Ritz Paris Inquiry",
        "hotel": "Four Seasons George V / Ritz Paris",
        "placeholder": "October, 5 nights, 40th birthday",
    },
    "four-seasons-george-v-vs-le-bristol-paris": {
        "hotels": [GV, "le-bristol-paris"],
        "title": "Four Seasons George V or Le Bristol Paris | Suites With Keith",
        "description": "Four Seasons George V or Le Bristol? Keith compares the two biggest palaces in Paris from his December 2026 visits: rooms, suites, gardens, pools and families.",
        "h1_a": "The George V", "h1_b": "Le Bristol?",
        "deck": "The two largest palaces in Paris, both in the 8th and both great with families. One is freshly renovated with the biggest entry rooms in town; the other has a real garden and some of the best suites in the city.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the best rooms and the best food",
                      "The biggest entry rooms in Paris, freshly renovated, six Michelin stars and two spa pools."),
            {"eyebrow": "Choose Le Bristol", "h3": "If you want a garden and a big suite",
             "lead": "About 12,000 square feet of garden for lunch, dinner and tea from April to October, a sixth-floor pool, and the Imperial Suite that opens into a three-bedroom apartment.",
             "img": img("le-bristol-paris", "imperial-living"), "alt": "The living room of the Imperial Suite at Le Bristol Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Rue du Faubourg Saint-Honor&eacute;, 8th",
            "Style": "Historic palace, classic Parisian",
            "Size": "189 rooms and suites",
            "Room you get": "Executive upgraded to Deluxe at booking, 45 m&sup2;",
            "Price": "From about $2,500 a night",
            "Dining": "Epicure, plus the garden from April to October",
            "Spa": "A sixth-floor pool and a newly doubled gym",
            "Families": "The Imperial Suite opens into a three-bedroom apartment",
        }),
        "verdict": {"h2": "The room, or the garden?", "paras": [
            "For most travelers I&rsquo;d book the George V. The rooms are freshly done and bigger, the restaurants are among the best in Paris, and through me families get 30% off a second room.",
            "Le Bristol wins in spring and summer, when the garden is open, and for a family that wants one big suite instead of two rooms. Its top-floor suites also see the Eiffel Tower, so tell me early if that&rsquo;s the dream.",
        ]},
        "subject": "George V vs Le Bristol Inquiry",
        "hotel": "Four Seasons George V / Le Bristol Paris",
        "placeholder": "June, 6 nights, family of four",
    },
    "four-seasons-george-v-vs-le-meurice-paris": {
        "hotels": [GV, "le-meurice-paris"],
        "title": "Four Seasons George V or Le Meurice Paris | Suites With Keith",
        "description": "Four Seasons George V or Le Meurice? Keith compares them from his December 2026 visits, including his own stay at Le Meurice: rooms, location, service, dining and families.",
        "h1_a": "The George V", "h1_b": "Le Meurice?",
        "deck": "Two classic Paris palaces. I stayed at both: Le Meurice on the Tuileries and the George V in the Golden Triangle. The difference comes down to space and where you want to walk.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want space, pools and food",
                      "Rooms nearly twice the size of Le Meurice&rsquo;s entry rooms, two spa pools, six Michelin stars and the easiest family set-up in Paris."),
            {"eyebrow": "Choose Le Meurice", "h3": "If you want classic Paris on foot",
             "lead": "Where I stayed: the Tuileries across the street, the Louvre, Vend&ocirc;me and the Concorde on foot, and a team that brings my clients back again and again.",
             "img": img("le-meurice-paris", "room-balcony"), "alt": "A room with a balcony at Le Meurice, facing the Tuileries", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Rue de Rivoli, on the Tuileries, 1st",
            "Style": "Classic palace, with a dash of Philippe Starck",
            "Size": "160 rooms and suites",
            "Room you get": "Classic upgraded to Superior at booking, 35 m&sup2;",
            "Price": "From about $2,100 a night",
            "Dining": "Alain Ducasse, two Michelin stars; tea at Le Dal&iacute;",
            "Spa": "A spa, but no pool",
            "Families": "Better for couples and walkers",
        }),
        "verdict": {"h2": "More room, or the better address?", "paras": [
            "I&rsquo;ve stayed at both, and for a first trip or a couple who wants to walk everywhere, Le Meurice is still the one I&rsquo;d book. The location on the Tuileries and the service are hard to beat, and it&rsquo;s about $700 a night less to get in the door.",
            "The George V is the one for space. Its entry room is far bigger, it has pools where Le Meurice has none, and for families it&rsquo;s my top pick in Paris.",
        ]},
        "subject": "George V vs Le Meurice Inquiry",
        "hotel": "Four Seasons George V / Le Meurice",
        "placeholder": "April, 4 nights, first trip to Paris",
    },
    "four-seasons-george-v-vs-plaza-athenee-paris": {
        "hotels": [GV, "hotel-plaza-athenee-paris"],
        "title": "Four Seasons George V or Hôtel Plaza Athénée | Suites With Keith",
        "description": "Four Seasons George V or the Plaza Athénée? Keith compares the two Golden Triangle palaces from his December 2026 visits: rooms, scene, dining, spas and families.",
        "h1_a": "The George V", "h1_b": "the Plaza Ath&eacute;n&eacute;e?",
        "deck": "Two Golden Triangle palaces a few minutes apart. The Plaza is the scene, on Avenue Montaigne under the red awnings. The George V is the all-rounder, with the bigger rooms.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the all-rounder",
                      "Bigger rooms, two spa pools, six Michelin stars and 70 connecting-room combinations, a few minutes from Avenue Montaigne."),
            {"eyebrow": "Choose the Plaza", "h3": "If you want to see and be seen",
             "lead": "The couture houses of Avenue Montaigne outside the door, a courtyard people dress up for, and Art Deco floors at the top.",
             "img": img("hotel-plaza-athenee-paris", "facade"), "alt": "The red awnings of the H&ocirc;tel Plaza Ath&eacute;n&eacute;e on Avenue Montaigne", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Avenue Montaigne, 8th",
            "Style": "Classic palace, Art Deco on the top floors",
            "Size": "208 rooms and suites",
            "Room you get": "Superior upgraded to Deluxe at booking, 38 m&sup2;",
            "Price": "From about $2,200 a night",
            "Dining": "The courtyard and Le Relais Plaza",
            "Spa": "The Dior Spa, no pool",
            "Families": "Fine for families; better for a celebration",
        }),
        "verdict": {"h2": "The scene, or the all-rounder?", "paras": [
            "The Plaza is the one you dress up for: fashion week energy, the courtyard, the ice rink at Christmas. If that buzz is the point of the trip, book it.",
            "The George V is calmer and more complete: the room is bigger after the upgrade through me, the food is better and there are two pools. The two are a few minutes apart on foot.",
        ]},
        "subject": "George V vs Plaza Athenee Inquiry",
        "hotel": "Four Seasons George V / Hôtel Plaza Athénée",
        "placeholder": "September, 4 nights, fashion week",
    },
    "four-seasons-george-v-vs-crillon-paris": {
        "hotels": [GV, "hotel-de-crillon-paris"],
        "title": "Four Seasons George V or Hôtel de Crillon | Suites With Keith",
        "description": "Four Seasons George V or the Hôtel de Crillon? Keith compares them from his December 2026 visits: rooms, atmosphere, butlers, dining and families.",
        "h1_a": "The George V", "h1_b": "the Crillon?",
        "deck": "Two classic Right Bank palaces. The Crillon has the best atmosphere of any hotel I saw in Paris; the George V has the better rooms.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If the room matters most",
                      "The biggest entry rooms in Paris, freshly renovated, with six Michelin stars, two spa pools and the best family set-up in the city."),
            {"eyebrow": "Choose the Crillon", "h3": "If you want the atmosphere",
             "lead": "A ducal residence on Place de la Concorde, grand salons that always feel alive, Nonos full of Parisians and a butler for every room.",
             "img": img("hotel-de-crillon", "bar-salon"), "alt": "The bar salon at the H&ocirc;tel de Crillon", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Place de la Concorde, 8th",
            "Style": "Residential palace, no two rooms alike",
            "Size": "124 rooms and suites",
            "Room you get": "Premier at the Deluxe price, 35 m&sup2;",
            "Price": "From about $2,000 a night",
            "Dining": "Nonos, the grill Parisians love, and Les Ambassadeurs bar",
            "Spa": "A spa and pool",
            "Families": "A suite connects to a room",
            "Butler": ["Butler", "In the suites", "For every room"],
        }),
        "verdict": {"h2": "The room, or the room downstairs?", "paras": [
            "This one comes down to where you&rsquo;ll spend your time. The Crillon&rsquo;s public rooms, bar and restaurants have the most life of any palace I saw, it&rsquo;s about $800 a night less to get in, and every room has a butler.",
            "The George V is where I&rsquo;d put anyone who wants space to spread out, and every family. Its rooms are bigger and newer, and its kitchens hold six Michelin stars.",
        ]},
        "subject": "George V vs Crillon Inquiry",
        "hotel": "Four Seasons George V / Hôtel de Crillon",
        "placeholder": "May, 5 nights, anniversary",
    },
    "four-seasons-george-v-vs-cheval-blanc-paris": {
        "hotels": [GV, "cheval-blanc-paris"],
        "title": "Four Seasons George V or Cheval Blanc Paris | Suites With Keith",
        "description": "Four Seasons George V or Cheval Blanc Paris? Keith compares the two hotels with the best rooms in Paris from his December 2026 visits: classic or modern, sizes, food, spas and families.",
        "h1_a": "The George V", "h1_b": "Cheval Blanc?",
        "deck": "The two hotels with the best rooms in Paris. The George V for classic, Cheval Blanc for modern. Both have six Michelin stars, both are great with families, and the entry rooms are about the same size.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want classic Paris",
                      "French palace style, freshly renovated, rooms up to 50 m&sup2; after the upgrade through me, and 30% off a second room for families."),
            {"eyebrow": "Choose Cheval Blanc", "h3": "If you want contemporary, and the Seine",
             "lead": "Seventy-two keys over the river at Pont Neuf, a tub, hammam and walk-in closet in every room, and the Dior Spa&rsquo;s 30-meter pool.",
             "img": img("cheval-blanc-paris", "pont-neuf-view"), "alt": "Pont Neuf and the Seine from a room at Cheval Blanc Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Pont Neuf, by the Louvre, 1st",
            "Style": "Contemporary palace, art throughout",
            "Size": "72 keys, most of them suites",
            "Room you get": "Deluxe, 45 m&sup2; from the start; upgrade on arrival when free",
            "Price": "From about $2,200 a night",
            "Dining": "Four restaurants, six Michelin stars",
            "Spa": "The Dior Spa and a 30-meter pool",
            "Families": "Rooms connect in every combination",
        }),
        "verdict": {"h2": "Classic, or contemporary?", "paras": [
            "These are my two favorite places to sleep in Paris, so pick by style. If you picture moldings, chandeliers and a courtyard full of flowers, it&rsquo;s the George V. If you want clean lines, the Seine in the window and a hammam in the bathroom, it&rsquo;s Cheval Blanc.",
            "On value, Cheval Blanc gives you the same space for about $600 a night less. For families booking two rooms, the George V&rsquo;s 30% off the second room through me usually tips it back.",
        ]},
        "subject": "George V vs Cheval Blanc Inquiry",
        "hotel": "Four Seasons George V / Cheval Blanc Paris",
        "placeholder": "March, 5 nights, honeymoon",
    },
    "four-seasons-george-v-vs-bulgari-paris": {
        "hotels": [GV, "bulgari-hotel-paris"],
        "title": "Four Seasons George V or Bulgari Paris | Suites With Keith",
        "description": "Four Seasons George V or Bulgari Paris? Keith compares the two Avenue George V hotels from his December 2026 visits: rooms, privacy, wellness, Eiffel views and families.",
        "h1_a": "The George V", "h1_b": "Bulgari?",
        "deck": "Neighbors on Avenue George V with opposite personalities. One is the grand, do-everything palace; the other is a 76-room private residence with the best gym in Paris.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the full palace",
                      "Six Michelin stars, two spa pools, the biggest entry rooms in Paris and the easiest family set-up in the city."),
            {"eyebrow": "Choose Bulgari", "h3": "If you want privacy and wellness",
             "lead": "Seventy-six rooms that feel like a private home, a discreet reception, the largest hotel gym I saw in Paris and a guaranteed Eiffel view in every Signature Suite.",
             "img": img("bulgari-hotel-paris", "eiffel-view"), "alt": "The Eiffel Tower from a suite at Bulgari Hotel Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Avenue George V, 8th, a few doors up",
            "Style": "Contemporary Italian residence",
            "Size": "76 rooms and suites",
            "Room you get": "Executive, 42 m&sup2;; upgrade on arrival when free",
            "Price": "From about $2,300 a night",
            "Dining": "Niko Romito&rsquo;s Italian restaurant",
            "Spa": "A pool and the largest hotel gym I saw in Paris",
            "Families": "Better for couples; an adult feel",
            "Eiffel views": ["Eiffel views", "The Premi&egrave;re Suite and the Penthouse", "Guaranteed in every Signature Suite"],
        }),
        "verdict": {"h2": "The grand palace, or the private house?", "paras": [
            "If you want to disappear, Bulgari. It&rsquo;s small, quiet and very private, the wellness is the best in Paris, and the Signature Suites come with a guaranteed Eiffel view.",
            "If you want the whole palace experience, with the restaurants, the flowers and space for the kids, cross the street to the George V. They&rsquo;re close enough to have dinner at one while staying at the other.",
        ]},
        "subject": "George V vs Bulgari Paris Inquiry",
        "hotel": "Four Seasons George V / Bulgari Hotel Paris",
        "placeholder": "November, 4 nights, couple",
    },
    "four-seasons-george-v-vs-la-reserve-paris": {
        "hotels": [GV, "la-reserve-paris"],
        "title": "Four Seasons George V or La Réserve Paris | Suites With Keith",
        "description": "Four Seasons George V or La Réserve Paris? Keith compares them from his December 2026 visits: a big palace or a 40-room mansion, rooms, dining, pools and who each suits.",
        "h1_a": "The George V", "h1_b": "La R&eacute;serve?",
        "deck": "Both in the 8th, both serious about food. One is the largest palace in Paris; the other is the palace experience in a 40-room private mansion.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the big palace",
                      "Six Michelin stars, two spa pools, bigger rooms after the upgrade through me, and the best set-up in Paris for families."),
            {"eyebrow": "Choose La R&eacute;serve", "h3": "If you want it quiet and personal",
             "lead": "Forty rooms in the Duc de Morny&rsquo;s old mansion, check-in in your suite, a butler for every guest, three-star Le Gabriel and a pool that never closes.",
             "img": img("la-reserve-paris", "salon"), "alt": "The Empire salon at La R&eacute;serve Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Avenue Gabriel, by the &Eacute;lys&eacute;e Palace, 8th",
            "Style": "Empire mansion, dark downstairs, bright upstairs",
            "Size": "40 rooms and suites",
            "Room you get": "Prestige, 40 m&sup2;; upgrade on arrival when free",
            "Price": "From about $2,000 a night",
            "Dining": "Le Gabriel, three Michelin stars, 24 seats",
            "Spa": "A 16-meter pool, open 24 hours",
            "Families": "Better for couples; apartments on the Trocad&eacute;ro for families",
        }),
        "verdict": {"h2": "The palace, or the private house?", "paras": [
            "La R&eacute;serve is for the second or third trip to Paris, when you&rsquo;ve done the big palaces and want somewhere that feels like your own house. It&rsquo;s about $800 a night less to get in, and the first room is already 40 m&sup2;.",
            "The George V is for the trip where you want everything on site, and for any family. It&rsquo;s bigger, busier and more complete.",
        ]},
        "subject": "George V vs La Reserve Inquiry",
        "hotel": "Four Seasons George V / La Réserve Paris",
        "placeholder": "February, 4 nights, second trip to Paris",
    },
    "four-seasons-george-v-vs-lutetia-paris": {
        "hotels": [GV, "mandarin-oriental-lutetia-paris"],
        "title": "Four Seasons George V or Mandarin Oriental Lutetia | Suites With Keith",
        "description": "Four Seasons George V or Mandarin Oriental Lutetia? Keith compares the Right Bank all-rounder and the Left Bank palace from his December 2026 visits: rooms, neighborhood, dining and families.",
        "h1_a": "The George V", "h1_b": "Lutetia?",
        "deck": "Right Bank or Left. Both are among my top three for rooms in Paris and both are great with kids. The real choice is the neighborhood.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the Golden Triangle",
                      "The Champs-&Eacute;lys&eacute;es and Avenue Montaigne on foot, the biggest entry rooms in Paris, six Michelin stars and two spa pools."),
            {"eyebrow": "Choose Lutetia", "h3": "If you want to live on the Left Bank",
             "lead": "The only palace on the Left Bank, in Saint-Germain, with restaurants and a bar full of Parisians, live music and a daylit 55-foot pool.",
             "img": img("mandarin-oriental-lutetia", "rooftop-view"), "alt": "The Eiffel Tower from a penthouse rooftop at Mandarin Oriental Lutetia", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Boulevard Raspail, Saint-Germain, 6th",
            "Style": "Art Nouveau and Art Deco, residential and light",
            "Size": "184 rooms and suites",
            "Room you get": "Grand Superior, 26&ndash;38 m&sup2;; I&rsquo;d book the Deluxe, 36&ndash;49 m&sup2;",
            "Price": "From about $2,100 a night",
            "Dining": "Lively and local, with live music Thursday to Saturday",
            "Spa": "A 55-foot daylit pool and gym",
            "Families": "Connecting rooms guaranteed at booking; a kids&rsquo; program",
        }),
        "verdict": {"h2": "Right Bank, or Left?", "paras": [
            "For a first trip, or a trip built around shopping and the big sights, the George V puts you in the middle of it with more room than anywhere else.",
            "For a trip where you want to live like a Parisian, Lutetia. It has the best energy of any hotel I saw in Paris. Just book the Deluxe or above: the entry rooms vary a lot in size.",
        ]},
        "subject": "George V vs Lutetia Inquiry",
        "hotel": "Four Seasons George V / Mandarin Oriental Lutetia",
        "placeholder": "July, 6 nights, family with teens",
    },
    "four-seasons-george-v-vs-jk-place-paris": {
        "hotels": [GV, "jk-place-paris"],
        "title": "Four Seasons George V or J.K. Place Paris | Suites With Keith",
        "description": "Four Seasons George V or J.K. Place Paris? Keith compares the largest Paris palace with a 29-room Left Bank mansion from his December 2026 visits: rooms, service, price and who each suits.",
        "h1_a": "The George V", "h1_b": "J.K. Place?",
        "deck": "The largest palace in Paris against a 29-room mansion on the Left Bank. Very different stays, at very different prices.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the full palace, and space",
                      "Rooms of 38 to 50 m&sup2; after the upgrade through me, six Michelin stars, two spa pools and everything a family needs."),
            {"eyebrow": "Choose J.K. Place", "h3": "If you want to be known by name",
             "lead": "Twenty-nine rooms on a quiet street by the Mus&eacute;e d&rsquo;Orsay, a coffee with the manager at check-in and palace-level service for less than half the price.",
             "img": img("jk-place-paris", "salon"), "alt": "A salon at J.K. Place Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Rue de Lille, 7th, by the Mus&eacute;e d&rsquo;Orsay",
            "Style": "A private mansion, art-filled",
            "Size": "29 rooms",
            "Room you get": "Superior, 31 m&sup2;; upgrades are rare",
            "Price": "From about $1,200 a night",
            "Dining": "Breakfast, and dinner in the courtyard in summer",
            "Spa": "A pool, sauna and real gym",
            "Families": "Better for couples",
        }),
        "verdict": {"h2": "Palace, or friend&rsquo;s house?", "paras": [
            "J.K. Place is the value pick in Paris: personal service, a quiet Left Bank street and a price well below the palaces. With so few rooms, book the room you want rather than counting on an upgrade.",
            "The George V costs more than twice as much, but you get a much bigger room and everything a palace can offer. For families and anyone who wants space, it&rsquo;s the one.",
        ]},
        "subject": "George V vs J.K. Place Inquiry",
        "hotel": "Four Seasons George V / J.K. Place Paris",
        "placeholder": "October, 5 nights, couple",
    },
    "four-seasons-george-v-vs-fouquets-paris": {
        "hotels": [GV, "hotel-barriere-fouquets-paris"],
        "title": "Four Seasons George V or Fouquet's Paris | Suites With Keith",
        "description": "Four Seasons George V or Fouquet's Paris? Keith compares the Avenue George V neighbors from his December 2026 visits: the room you actually get, prices, dining, pools and families.",
        "h1_a": "The George V", "h1_b": "Fouquet&rsquo;s?",
        "deck": "Neighbors on Avenue George V. One is the freshly renovated palace that does everything well; the other is the glamorous palace on the corner of the Champs-&Eacute;lys&eacute;es, at about half the price.",
        "preload": img(GV, "room"),
        "choose": [
            gv_choose("If you want the best of everything",
                      "Bigger rooms, six Michelin stars, two spa pools and the easiest family set-up in Paris, all freshly renovated."),
            {"eyebrow": "Choose Fouquet&rsquo;s", "h3": "If you want the glamour for half the price",
             "lead": "Red-and-gold glamour on the Champs-&Eacute;lys&eacute;es, the famous brasserie downstairs, a 15-meter pool and the best price of any palace on my list.",
             "img": img("hotel-barriere-fouquets-paris", "champs-elysees-view"), "alt": "The Arc de Triomphe and the Champs-&Eacute;lys&eacute;es through an oval window at Fouquet&rsquo;s Paris", "w": 1600, "h": 1066},
        ],
        "rows": rows({
            "Where": "Avenue George V at the Champs-&Eacute;lys&eacute;es, 8th",
            "Style": "Glamorous red-and-gold palace by Jacques Garcia",
            "Size": "101 rooms and suites",
            "Room you get": "Superior upgraded to Deluxe at booking, 37 m&sup2;",
            "Price": "From about $1,400 a night",
            "Dining": "Brasserie Fouquet&rsquo;s, on the Champs-&Eacute;lys&eacute;es since 1899, and Joy",
            "Spa": "A 15-meter heated pool, hammam and ice room",
            "Families": "Kids&rsquo; welcome gifts and menus; babysitting on request",
        }),
        "verdict": {"h2": "Everything, or the value?", "paras": [
            "If budget isn&rsquo;t the question, I&rsquo;d book the George V: the rooms are bigger and freshly done, there are six Michelin stars in the building and families have it easier than at any other palace in Paris.",
            "Fouquet&rsquo;s costs about half as much, from about $1,400 against $2,800 for a sample March night, and both upgrade you at booking through me. You get the brasserie, the Champs-&Eacute;lys&eacute;es at the door and a pool, and Le Cinq is just down the avenue for a big dinner.",
        ]},
        "subject": "George V vs Fouquet's Inquiry",
        "hotel": "Four Seasons George V / Fouquet's Paris",
        "placeholder": "March, 4 nights, couple",
    },
}

LABELS = {GV: "the George V", "ritz-paris": "the Ritz", "le-bristol-paris": "Le Bristol", "le-meurice-paris": "Le Meurice",
          "hotel-plaza-athenee-paris": "the Plaza Ath&eacute;n&eacute;e", "hotel-de-crillon-paris": "the Crillon",
          "cheval-blanc-paris": "Cheval Blanc", "bulgari-hotel-paris": "Bulgari", "la-reserve-paris": "La R&eacute;serve",
          "mandarin-oriental-lutetia-paris": "Lutetia", "jk-place-paris": "J.K. Place",
          "hotel-barriere-fouquets-paris": "Fouquet&rsquo;s"}
REVIEW_LABEL = {GV: "Four Seasons George V review", "ritz-paris": "Ritz Paris review", "le-bristol-paris": "Le Bristol Paris review",
                "le-meurice-paris": "Le Meurice review", "hotel-plaza-athenee-paris": "H&ocirc;tel Plaza Ath&eacute;n&eacute;e review",
                "hotel-de-crillon-paris": "H&ocirc;tel de Crillon review", "cheval-blanc-paris": "Cheval Blanc Paris review",
                "bulgari-hotel-paris": "Bulgari Hotel Paris review", "la-reserve-paris": "La R&eacute;serve Paris review",
                "mandarin-oriental-lutetia-paris": "Mandarin Oriental Lutetia review", "jk-place-paris": "J.K. Place Paris review",
                "hotel-barriere-fouquets-paris": "Fouquet&rsquo;s Paris review"}

# ---- every other pair, from tools/paris_pairs.py ---------------------------------------------
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paris_pairs import HOT, PAIRS  # noqa: E402

KEYS = ("Where", "Style", "Size", "Room you get", "Price", "Dining", "Spa", "Families")
FIELD = dict(zip(KEYS, ("where", "style", "size", "room", "price", "dining", "spa", "families")))


def pair_entry(a, b, deck, h3a, h3b, vh2, p1, p2, ph):
    A, B = HOT[a], HOT[b]
    return {
        "hotels": [a, b],
        "title": f"{A['plain']} or {B['plain']} | Suites With Keith",
        "description": (f"{A['plain']} or {B['plain']}? Keith compares them from his December 2026 stays and site visits: "
                        "the room you actually get, from-about prices, dining, pools and who each suits."),
        "h1_a": A["h1"], "h1_b": B["the"] + "?",
        "deck": deck,
        "preload": A["img"],
        "choose": [
            {"eyebrow": A["eyebrow"], "h3": h3a, "lead": A["lead"], "img": A["img"], "alt": A["alt"], "w": 1600, "h": 1066},
            {"eyebrow": B["eyebrow"], "h3": h3b, "lead": B["lead"], "img": B["img"], "alt": B["alt"], "w": 1600, "h": 1066},
        ],
        "rows": [[k, A[FIELD[k]], B[FIELD[k]]] for k in KEYS],
        "verdict": {"h2": vh2, "paras": [p1, p2]},
        "subject": f"{A['plain']} vs {B['plain']} Inquiry",
        "hotel": f"{A['plain']} / {B['plain']}",
        "placeholder": ph,
    }


for _p in PAIRS:
    _a, _b = _p[0], _p[1]
    VERSUS[f"{HOT[_a]['key']}-vs-{HOT[_b]['key']}-paris"] = pair_entry(*_p)

# Comparison pages built earlier by tools/paris_data.py, linked from the new ones.
EXISTING = {"jk-place-vs-mandarin-oriental-lutetia": ("jk-place-paris", "mandarin-oriental-lutetia-paris"),
            "hotel-de-crillon-vs-cheval-blanc-paris": ("hotel-de-crillon-paris", "cheval-blanc-paris"),
            "mandarin-oriental-lutetia-vs-cheval-blanc-paris": ("mandarin-oriental-lutetia-paris", "cheval-blanc-paris"),
            "mandarin-oriental-lutetia-vs-hotel-de-crillon": ("mandarin-oriental-lutetia-paris", "hotel-de-crillon-paris")}


def cap(s):
    return s[0].upper() + s[1:]


def related_for(slug, a, b, n):
    """Both reviews, three other comparisons that share a hotel (rotated so every page gets linked), the guide."""
    allp = {k: tuple(v["hotels"]) for k, v in VERSUS.items()}
    allp.update(EXISTING)
    order = sorted(allp)
    out = [{"href": f"/hotels/{a}.html", "label": REVIEW_LABEL[a]},
           {"href": f"/hotels/{b}.html", "label": REVIEW_LABEL[b]}]
    picks = []
    for h in (a, b, a if n % 2 else b):
        cands = [k for k in order if k != slug and k not in picks and h in allp[k]]
        if cands:
            picks.append(cands[n % len(cands)])
    for k in picks:
        x, y = allp[k]
        out.append({"href": f"/{k}.html", "label": f"{cap(LABELS[x])} or {LABELS[y]}"})
    out.append({"href": "/paris.html", "label": "My Paris guide"})
    return out


def main():
    vs = json.loads(VJ.read_text())
    pages = json.loads(VSP.read_text())
    only = sys.argv[1:]  # optional substrings: write just the matching slugs, leaving the rest of versus.json as rendered
    for n, (slug, v) in enumerate(VERSUS.items()):
        if only and not any(o in slug for o in only):
            continue
        a, b = v["hotels"]
        entry = {"eyebrow": "Head-to-head &middot; Paris", "stamp": STAMP, "footnote": FOOT, "date": "2026-12-06"}
        entry.update({k: val for k, val in v.items() if k != "hotels"})
        entry["related"] = related_for(slug, a, b, n)
        vs[slug] = entry
        pages[slug] = [a, b]
        (PAGES / f"{slug}.astro").write_text(
            f"---\nimport Versus from '../layouts/Versus.astro';\n---\n<Versus slug=\"{slug}\" />\n")
    VJ.write_text(json.dumps(vs, indent=1, ensure_ascii=False) + "\n")
    VSP.write_text(json.dumps(pages, indent=1, ensure_ascii=False) + "\n")
    print("\n".join(k for k in VERSUS if not only or any(o in k for o in only)))


if __name__ == "__main__":
    main()
