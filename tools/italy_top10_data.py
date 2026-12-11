"""Content for best-hotels-italy.html (Keith's 10 best luxury hotels in Italy).

Every line here is Keith's own copy, pulled from his Italy hotel reviews,
italy.html, the Italy trip report and the Best of 2026 page. Edit here, then
run tools/build_best_hotels_italy.py.
"""

SLUG = "best-hotels-italy"
TITLE = "The 10 Best Luxury Hotels in Italy, Ranked"
H1 = "The 10 Best Luxury Hotels in Italy"
DESCRIPTION = ("After a month in Italy and 45 hotel visits from Lake Como to the Amalfi Coast, "
               "here are Keith's 10 favorite luxury hotels in Italy, the room he'd ask for at each, "
               "and how he'd route the trip.")
TAGLINE = ("After a month in Italy and 45 hotels across eight regions, these are the ten "
           "I'd send my own clients to first.")
STATS = [("45", "Hotels Toured &amp; Stayed"), ("8", "Regions, Como To Amalfi"), ("1", "Month On The Ground")]
HERO_VIDEO = "/video/airelles-palladio-hero.mp4"
HERO_POSTER = "/video/airelles-palladio-hero-poster.jpg"
DATE_PUBLISHED = "2026-12-10"

INTRO = [
    "In October 2026 I spent a month in Italy and saw 45 luxury hotels across Lake Como, the Dolomites, "
    "Venice, Tuscany, Florence, Rome, the Amalfi Coast and the Riviera.",
    "I stayed at a good handful of them and toured the rest with their teams. I've already ranked "
    "<a href=\"/lake-como-hotels-ranked.html\">Lake Como</a> and <a href=\"/dolomites-hotels.html\">the Dolomites</a>, "
    "and every hotel I'd book is on <a href=\"/italy.html\">my Italy page</a>. This is the shorter list, the one "
    "I'd hand a friend: my 10 favorite luxury hotels in Italy, in order, with the room I'd ask for at each.",
    "This isn't meant to be an absolute ranking of every luxury hotel in the country. I didn't get to Milan, "
    "Sicily or Puglia on this trip, for example. And the most expensive hotel isn't always the best one. "
    "Location, service, food, privacy, the room itself and the overall sense of place all played a role. "
    "Every hotel here is beautiful, so the real question is which one fits the trip you're actually taking.",
    "Booking through me costs the same as booking direct. You get the room I'd ask for, the Fora perks, "
    "and a hotel team that already knows you're coming.",
]

CARDS = [
    {
        "img": "/images/hotels/airelles-palladio-venice/garden-pool.jpg",
        "img_alt": "The garden pool at Airelles Palladio, Venice",
        "name": "Airelles Palladio &middot; Venice",
        "list_name": "Airelles Palladio, Venice",
        "tag": "My Number One Hotel In Italy",
        "bestfor": "Perfect For &middot; Families, Groups, Couples Who Want A Resort In Venice",
        "desc": "The most spectacular hotel I toured in Venice, and one of the most beautiful properties I have ever seen. "
                "Airelles Palladio is set away from the crowds on Giudecca, an easy five-minute hop by boat to St. Mark's. "
                "It is incredibly private and secure, and at the same time lively, social and fun. Sophisticated, but never stuffy. "
                "It is not on the Grand Canal, and I would argue that is a selling point: you get real peace and quiet in a very touristy city.",
        "notes": [
            ("Gardens, a 25-meter pool and a three-story spa.",
             "Plus four restaurants and a kids club, the kind of space that simply doesn't exist across the water in San Marco."),
            ("The room I'd ask for.",
             "The Suite del Doge for the big occasion, or Villa Mason, the three-bedroom suite with its own pool, for a family."),
            ("Stay longer than you think.",
             "Three nights is my Venice sweet spot. Here I could easily do four."),
        ],
        "take": "Of the more than 150 hotels I saw this year, this is the one I keep coming back to. It won Best Overall in my <a href=\"/best-of-2026.html\">Best of 2026 awards</a>.",
        "href": "/hotels/airelles-palladio-venice.html",
    },
    {
        "img": "/images/hotels/santa-caterina/hero-arched-terrace.jpg",
        "img_alt": "The arched terrace at Hotel Santa Caterina, Amalfi",
        "name": "Hotel Santa Caterina &middot; Amalfi",
        "list_name": "Hotel Santa Caterina, Amalfi",
        "tag": "The Warmest Welcome On The Coast",
        "bestfor": "Perfect For &middot; Slow Stays, Multigenerational Trips, Anyone Who Values Real Human Service",
        "desc": "The kind of hotel where you feel like a guest in someone's home. It opened in 1904 as a six-room hotel, started by the town doctor of "
                "<a href=\"/amalfi-coast.html\">Amalfi</a>, and it has stayed in the family ever since. What struck me most is the people: so many of the team "
                "have been here 15 to 20 years or more. The luxury is quiet and understated, and it lives in the tiny details. "
                "Reception still keeps the calendar and notes in real books with real pens.",
        "notes": [
            ("The room I'd ask for.",
             "A front sea view: a Special Suite with its own pool, or room 45, where I stayed. So private and serene, truly a dream."),
            ("Down to the sea.",
             "Walk down through the gardens to the beach club, and ride the elevator back up."),
            ("Stay at least five nights.",
             "This is a hotel to slow down in. It is better to leave when you're sad to leave."),
        ],
        "take": "I stayed at more than 45 hotels in Italy this fall, and Santa Caterina is one of the few that left me with a feeling I can't quite describe. It won Best in Italy in my Best of 2026 awards.",
        "href": "/hotels/hotel-santa-caterina-amalfi.html",
    },
    {
        "img": "/images/hotels/hotel-eden/sunset-st-peters.jpg",
        "img_alt": "Sunset from Hotel Eden, Rome",
        "name": "Hotel Eden &middot; Rome",
        "list_name": "Hotel Eden, Rome",
        "tag": "My Top Overall Pick In Rome",
        "bestfor": "Perfect For &middot; Couples, Anniversaries, Travelers Who Want Quiet In The Middle Of Rome",
        "desc": "The Eden was one of my top three stays in all of Italy. The service was so anticipatory and warm, the rooms were bright, "
                "the restaurant upstairs was fantastic, and the concierge was super helpful with dinner reservations. The location is a big part of it. "
                "The Eden sits on a quiet residential street just above the Spanish Steps, so you're close to everything in "
                "<a href=\"/rome.html\">Rome</a> and you still come home to calm.",
        "notes": [
            ("Usually a little less than its rivals.",
             "It typically costs a little less than the Hassler, the de Russie and the Bulgari, for a stay I'd rank above all three."),
            ("The room I'd ask for.",
             "The top suites, which can be connected for families or two couples traveling together. I'll map out what's possible."),
        ],
        "take": "Warmer service, quieter streets and a slightly lower rate than its rivals. It's my top overall pick in Rome.",
        "href": "/hotels/hotel-eden-rome.html",
    },
    {
        "img": "/images/dolomites/forestis/tower-suite-view.jpg",
        "img_alt": "The view from a tower suite at Forestis, Dolomites",
        "name": "Forestis &middot; The Dolomites",
        "list_name": "Forestis, The Dolomites",
        "tag": "My Favorite Hotel In The Dolomites",
        "bestfor": "Perfect For &middot; Couples, Solo Travelers, Wellness Trips",
        "desc": "I stayed at Forestis for two nights in October 2026 and was blown away by nearly everything. It sits high above Bressanone with the best "
                "view of the Odle of any true luxury hotel in the <a href=\"/dolomites.html\">Dolomites</a>, from your room, the dining room, the pools and the spa. "
                "Forestis is about disconnecting, so come for the spa, the scenery, the food and the quiet. The rooms are Scandinavian in feel, "
                "with light wood, neutrals and floor-to-ceiling glass.",
        "notes": [
            ("The room I'd ask for.",
             "A tower suite on the fourth or fifth floor or above, in the tower closest to the historic lodge or the middle tower, where you're above the tree line. "
             "There's no room category for it. Only a request secures it, and I push for it."),
            ("Service I still think about.",
             "When we didn't finish a bottle of wine at dinner on the first night, it was waiting on ice at our table the next evening, in a different restaurant."),
            ("Adults 14 and over.",
             "Families can book the five-bedroom <a href=\"/forestis-villa-dolomites.html\">Forestis Villa</a>, with its own team, private pool and spa. "
             "If you're searching for the ultimate villa in the Dolomites, this is it."),
        ],
        "take": "It won my categories for wellness, views, dining, service and privacy, and Most Memorable Stay in my Best of 2026 awards.",
        "href": "/hotels/forestis-dolomites.html",
    },
    {
        "img": "/images/lake-como/grand-hotel-tremezzo/floating-pool-film.jpg",
        "img_alt": "The floating pool at Grand Hotel Tremezzo, Lake Como",
        "name": "Grand Hotel Tremezzo &middot; Lake Como",
        "list_name": "Grand Hotel Tremezzo, Lake Como",
        "tag": "The Most Fun Hotel On The Lake",
        "bestfor": "Perfect For &middot; Families, First Trips To The Lake, Couples Who Like A Buzz",
        "desc": "Walking into Grand Hotel Tremezzo was like stepping into a Wes Anderson movie. It's a 1910 Art Nouveau landmark in the middle of "
                "<a href=\"/lake-como.html\">Lake Como</a>, looking straight across at Bellagio, and it's run by the De Santis family, who also opened Passalacqua. "
                "With five restaurants, the famous floating pool, lots of different concepts and a beautiful clay court, it's simply a fun hotel, with plenty to explore.",
        "notes": [
            ("The room I'd ask for.",
             "A junior suite or above, for the lake view and a balcony. Garden-view rooms cost less, but the lake rooms are the stars."),
            ("The tiered gardens.",
             "The biggest selling point for me. They're stunning, and the pool up there is my favorite on the property."),
            ("Expect a crowd.",
             "Outside guests are welcome, and they come in droves. That's the trade-off for the energy, and it's worth knowing before you book."),
        ],
        "take": "It's the most fun hotel on Como, and my pick for families. It won Best for Families in my Best of 2026 awards.",
        "href": "/hotels/grand-hotel-tremezzo-lake-como.html",
    },
    {
        "img": "/images/proposals/lake-como/il-sereno/suite-view-film.jpg",
        "img_alt": "The lake from a suite at Jumeirah Lake Como (Il Sereno)",
        "name": "Jumeirah Lake Como &middot; Lake Como",
        "list_name": "Jumeirah Lake Como (Il Sereno), Lake Como",
        "tag": "The Best True Lakefront Hotel On Como",
        "bestfor": "Perfect For &middot; Couples, Honeymoons, Design Lovers",
        "desc": "I stayed at Il Sereno (now Jumeirah Lake Como) in October 2026, and I truly couldn't find one fault with anything. The service, the food, "
                "the views, the room and the privacy all just work. I don't usually love modern hotels in Italy, but this one is done exactly right. "
                "The building sits right on the water in Torno, and every room has a lake view. You can only get in if you're staying or arrive by boat, "
                "so there are almost no day visitors.",
        "notes": [
            ("A new name for 2027.",
             "Jumeirah has taken over Il Sereno, and it reopens as Jumeirah Lake Como in spring 2027. Same building, same 40 suites, same Patricia Urquiola design."),
            ("The room I'd ask for.",
             "The Grand Suite Lago, for the head-on lake view and a private terrace."),
            ("The Como honeymoon I'd book.",
             "Two nights here and two at Passalacqua, ten minutes apart by private boat. <a href=\"/lake-como-pairing.html\">The plan</a>."),
        ],
        "take": "And one thing I can't stop thinking about: the sheets. The softest I've ever slept on.",
        "href": "/hotels/il-sereno-lake-como.html",
    },
    {
        "img": "/images/hotels/il-san-pietro/beach-club.jpg",
        "img_alt": "The beach club at Il San Pietro di Positano",
        "name": "Il San Pietro di Positano &middot; Positano",
        "list_name": "Il San Pietro di Positano, Positano",
        "tag": "The Beach Club That Keeps The Sun",
        "bestfor": "Perfect For &middot; Honeymoons, Tennis Travelers, Fall Trips When Afternoon Sun Matters",
        "desc": "The classic, done properly. For me, it's one of the two best options in <a href=\"/positano-hotels.html\">Positano</a>, alongside Villa Treville. "
                "It sits on the cliffs just outside crazy-busy Positano, which for me is a major selling point, with free boat and car shuttles into town whenever "
                "you want the scene. The rooms are impeccably kept, and every one has a sea view. The look is nautical: lots of blues and whites, tiles, bright rooms.",
        "notes": [
            ("The sunset side.",
             "In the fall, your time to swim ends around 4:30 or 5pm at most hotels on the coast. Il San Pietro's beach club is on the sunset side, so it doesn't."),
            ("The room I'd ask for.",
             "Some rooms face the sunrise and others the sunset. If sunsets matter to you, I request the sunset side. For more space, the Signature and Prestige rooms are the way to go."),
            ("A lot of inclusions.",
             "A two-hour yacht cruise, cooking and pizza classes, a daily cocktail masterclass, and Pilates and yoga."),
        ],
        "take": "The classic Amalfi Coast hotel, done properly. It won Best Beach Club in my Best of 2026 awards.",
        "href": "/hotels/il-san-pietro-di-positano.html",
    },
    {
        "img": "/images/tuscany/borgo-san-felice-film/villa-loggia.jpg",
        "img_alt": "A loggia at Borgo San Felice, Tuscany",
        "name": "Borgo San Felice &middot; Tuscany",
        "list_name": "Borgo San Felice, Tuscany",
        "tag": "The Most Well-Rounded Borgo In Tuscany",
        "bestfor": "Perfect For &middot; Couples, First-Timers To Tuscany, Anyone Who Wants Siena Close By",
        "desc": "A medieval hamlet in the Chianti hills just outside Siena, perfectly restored and run as one hotel. Stone houses, a little chapel and a piazza, "
                "all surrounded by the estate's vineyards. Quaint in the best sense of the word. The service is fantastic, the food is fantastic, and the village "
                "has been restored so carefully that it never feels like a set. More than anything, it just feels like home.",
        "notes": [
            ("Built for a longer stay.",
             "Tennis, a gym and a spa on property, with Siena close enough for an afternoon in town and dinner back at the borgo. Give it at least three nights."),
            ("My tip.",
             "In summer, tables go out in the piazza in front of the chapel, with live music as the sun goes down. Tell me your dates and I'll make sure you get one of those nights."),
        ],
        "take": "I've slept here, not just toured it, and it's one of my favorite stays of the whole trip. A truly perfect gem. <a href=\"/tuscany-borghi.html\">Which borgo is yours</a>.",
        "href": "/hotels/borgo-san-felice-tuscany.html",
    },
    {
        "img": "/images/proposals/lake-como/passalacqua/pool-film.jpg",
        "img_alt": "The pool at Passalacqua, Lake Como, on film",
        "name": "Passalacqua &middot; Lake Como",
        "list_name": "Passalacqua, Lake Como",
        "tag": "My Lake Como Honeymoon Pick",
        "bestfor": "Perfect For &middot; Honeymoons, Milestones, Two Couples Traveling Together",
        "desc": "A 1787 villa in Moltrasio with just 24 rooms, run like a private residence, with staff who remember your name. Only hotel guests can use the "
                "restaurants and spa, so it feels like the place is yours. It holds Three Michelin Keys, and it's the property I reserve for the trips that "
                "genuinely warrant it: a honeymoon, an anniversary, the once-in-a-lifetime booking.",
        "notes": [
            ("The room I'd ask for.",
             "The Junior Suite Al Lago, which opens right toward the water. Because Passalacqua is a terraced garden estate, most rooms see the lake in the distance."),
            ("Hold dates early.",
             "It's the hardest confirmation on the lake."),
            ("The best tennis court I saw this year.",
             "A single clay court perched above Lake Como, framed by cypress and the Alps."),
        ],
        "take": "A villa you never want to leave. Worth every euro if the moment calls for it.",
        "href": "/hotels/passalacqua-lake-como.html",
    },
    {
        "img": "/images/hotels/villa-san-michele/loggia-florence-view.jpg",
        "img_alt": "Florence from the loggia at Belmond Villa San Michele",
        "name": "Belmond Villa San Michele &middot; Florence",
        "list_name": "Belmond Villa San Michele, Florence",
        "tag": "The Best Views In Florence",
        "bestfor": "Perfect For &middot; Couples, View Seekers, Second-Time Florence Visitors",
        "desc": "A former 15th-century monastery in the Fiesole hills above the city, recently renovated, with the best views in "
                "<a href=\"/florence.html\">Florence</a> and a private shuttle into town. Florence's city-center hotels give you the streets; Villa San Michele gives "
                "you the city itself, laid out below your terrace, with the Duomo catching the evening light. The pool is a highlight, the chapel room is super "
                "special and unique, and the marble in the bathrooms is insanely beautiful.",
        "notes": [
            ("The room I'd ask for.",
             "A Garden Junior Suite above the main lawn. They're more private than the ones below it, where people can look down on you."),
            ("Room choice really matters here.",
             "Rooms in the main building are smaller, but the views are incredible. Tell me what matters most to you (view, space, or seclusion) and I'll match you to the right one."),
        ],
        "take": "The city's most romantic address isn't in the city at all. It's the romantic chapter I build into a Florence trip.",
        "href": "/hotels/belmond-villa-san-michele-florence.html",
    },
]

ROUTES = [
    ("A Lake Como honeymoon?", "Two nights at Passalacqua, a private boat across the lake, then two at Jumeirah Lake Como. <a href=\"/lake-como-pairing.html\">The plan</a>"),
    ("First trip, 10 days?", "Rome, Florence &amp; Venice, every transfer handled privately, door to door. <a href=\"/italy-10-day-itinerary.html\">The plan</a>"),
    ("Two weeks?", "Rome, Florence and Venice, then four nights on the lake or in the mountains. <a href=\"/italy-14-day-itinerary.html\">The plan</a>"),
    ("Three weeks?", "North to south: Como, Venice, Florence, a Tuscan borgo, Rome and the coast. <a href=\"/italy-21-day-itinerary.html\">The plan</a>"),
    ("Venice, then the mountains?", "Two nights on the Grand Canal at Aman Venice, then three at Aman Rosa Alpina, by car or helicopter. <a href=\"/aman-venice-rosa-alpina-journey.html\">The plan</a>"),
    ("Rome to Venice, slowly?", "La Minerva by the Pantheon, a night on La Dolce Vita, then Orient Express Venice. <a href=\"/orient-express-italy.html\">The plan</a>"),
    ("The coast in the fall?", "Il San Pietro, on the sunset side, so the beach club keeps the sun after 5pm"),
]

WINNERS = [
    ("Best Overall", "Airelles Palladio"),
    ("Warmest Welcome", "Hotel Santa Caterina"),
    ("Best In Rome", "Hotel Eden"),
    ("Best Mountain View", "Forestis"),
    ("Best For Families", "Grand Hotel Tremezzo"),
    ("Best Lakefront", "Jumeirah Lake Como"),
    ("Best Beach Club", "Il San Pietro"),
    ("Best Tennis Court", "Passalacqua"),
    ("Best Views In Florence", "Villa San Michele"),
    ("Best Riviera Value", "<a href=\"/hotels/grand-hotel-miramare-santa-margherita.html\">Grand Hotel Miramare</a>"),
]

TRANSFERS = [
    ("Door To Door, Privately",
     "A driver waiting at arrivals, private boats in Venice and on Lake Como, and the train only where it is faster than the road, with porters at both ends.",
     "/getting-around-italy.html", "How I Move Clients Through Italy"),
    ("Skip The Cliff Road",
     "On the Amalfi Coast, I arrange private boat transfers from Naples to the Positano hotels and from Salerno to the Amalfi side, with a car waiting at the airport and your bags handled.",
     "/amalfi-boat-transfers.html", "Amalfi Boat Transfers"),
    ("The Itineraries I Build",
     "Ten days for Rome, Florence and Venice, fourteen with the lake or the mountains, or three weeks from Lake Como down to the coast.",
     "/italy-10-day-itinerary.html", "The 10-Day Italy Itinerary"),
]

VERSUS = [
    ("/grand-hotel-tremezzo-vs-passalacqua.html", "Grand Hotel Tremezzo", "Passalacqua", "My #05 and #09. The same family's two Lake Como hotels."),
    ("/il-sereno-vs-passalacqua.html", "Jumeirah Lake Como", "Passalacqua", "My #06 and #09, and why the best honeymoon answer might be both."),
    ("/il-san-pietro-vs-santa-caterina.html", "Il San Pietro", "Santa Caterina", "My #07 and #02. Positano or Amalfi, and who keeps the afternoon sun."),
    ("/il-san-pietro-vs-le-sirenuse.html", "Il San Pietro", "Le Sirenuse", "Positano's two icons: just outside town, or right in it."),
    ("/forestis-vs-gardena-grodnerhof.html", "Forestis", "Gardena Gr&ouml;dnerhof", "My #04 and my close second: the wellness retreat facing the Odle, or the best base in Ortisei."),
    ("/hotel-eden-vs-hassler-roma.html", "Hotel Eden", "Hassler Roma", "My #03, on a quiet street, or the traditional grand hotel right at the top of the Spanish Steps."),
    ("/aman-venice-vs-airelles-palladio.html", "Aman Venice", "Airelles Palladio", "The Grand Canal palazzo, or my #01 across the water on Giudecca."),
    ("/four-seasons-firenze-vs-villa-san-michele.html", "Four Seasons Firenze", "Villa San Michele", "The palazzo resort in the city, or my #10, the monastery in the hills."),
]

FAQ_TITLE = "Italy hotels FAQ"
FAQ = [
    ("What is the best luxury hotel in Italy?",
     "<a href=\"/hotels/airelles-palladio-venice.html\">Airelles Palladio</a> in Venice, on Giudecca, five minutes by boat from St. Mark's. Of the 45 hotels I saw in Italy, it's the most beautiful, and it won Best Overall in my <a href=\"/best-of-2026.html\">Best of 2026 awards</a>. For the warmest welcome, it's <a href=\"/hotels/hotel-santa-caterina-amalfi.html\">Hotel Santa Caterina</a> in Amalfi."),
    ("What is the best hotel in Italy for a honeymoon?",
     "On Lake Como, two nights at <a href=\"/hotels/passalacqua-lake-como.html\">Passalacqua</a> and two at <a href=\"/hotels/il-sereno-lake-como.html\">Jumeirah Lake Como</a>, ten minutes apart by private boat. <a href=\"/lake-como-pairing.html\">That's the Como honeymoon I'd book</a>. On the Amalfi Coast, <a href=\"/hotels/il-san-pietro-di-positano.html\">Il San Pietro</a>, just outside Positano."),
    ("What is the best luxury hotel on Lake Como?",
     "It depends on the trip. <a href=\"/hotels/grand-hotel-tremezzo-lake-como.html\">Grand Hotel Tremezzo</a> is the most fun hotel on the lake and my pick for families. <a href=\"/hotels/il-sereno-lake-como.html\">Jumeirah Lake Como</a> is the best true lakefront hotel. <a href=\"/hotels/passalacqua-lake-como.html\">Passalacqua</a> is my honeymoon pick. <a href=\"/lake-como-hotels-ranked.html\">My full Lake Como ranking</a>."),
    ("What is the best hotel on the Amalfi Coast?",
     "<a href=\"/hotels/hotel-santa-caterina-amalfi.html\">Hotel Santa Caterina</a> in Amalfi, a family hotel since 1904 and the warmest welcome on the coast. In Positano, <a href=\"/hotels/il-san-pietro-di-positano.html\">Il San Pietro</a> and Villa Treville are the two best options. <a href=\"/amalfi-coast.html\">My Amalfi Coast guide</a>."),
    ("What is the best luxury hotel in Rome?",
     "<a href=\"/hotels/hotel-eden-rome.html\">Hotel Eden</a>, on a quiet residential street just above the Spanish Steps. It was one of my top three stays in all of Italy, and it usually costs a little less than the Hassler, the de Russie and the Bulgari. <a href=\"/rome.html\">My Rome hotel guide</a>."),
    ("What is the best hotel in the Dolomites?",
     "<a href=\"/hotels/forestis-dolomites.html\">Forestis</a>, high above Bressanone, with the best view of the Odle of any luxury hotel in the region. It's for guests 14 and over, and it isn't the best base for hiking or skiing, so come for the spa, the views, the food and the quiet. <a href=\"/dolomites-hotels.html\">My Dolomites ranking</a>."),
    ("Which luxury hotels in Italy are best for families?",
     "<a href=\"/hotels/grand-hotel-tremezzo-lake-como.html\">Grand Hotel Tremezzo</a> on Lake Como, and <a href=\"/hotels/airelles-palladio-venice.html\">Airelles Palladio</a> in Venice, with a kids club and Villa Mason, a three-bedroom suite with its own pool. In Rome, the top suites at <a href=\"/hotels/hotel-eden-rome.html\">Hotel Eden</a> can be connected. <a href=\"/best-luxury-hotels-italy-families-teens.html\">Italy with teenagers</a>."),
    ("How many nights should I spend at each stop in Italy?",
     "Three nights is my Venice sweet spot, at least three at a Tuscan borgo, and five at Santa Caterina on the Amalfi Coast. In Italy the real question is how many stops you're making, and in what order. <a href=\"/italy-14-day-itinerary.html\">The 14-day route I build most</a>."),
    ("When is the best time to visit the Amalfi Coast?",
     "The fall. Just know that most beach clubs on the coast lose the sun around 4:30 or 5pm in the fall. Il San Pietro is on the sunset side, so it doesn't, and I request sunset-side rooms for anyone who cares about the evening light."),
    ("Is the Italian Riviera worth it?",
     "Yes. <a href=\"/hotels/grand-hotel-miramare-santa-margherita.html\">Grand Hotel Miramare</a> in Santa Margherita Ligure is the real Italian Riviera, with a big pool, a spa and one of the largest beach clubs in Liguria, at roughly half the price of the Splendido next door in Portofino."),
    ("Why aren't Milan, Sicily or Puglia on this list?",
     "I didn't get to them on this trip. This list covers the 45 hotels I stayed at or toured across eight regions in October 2026, so it's my ten favorites from what I've seen in person. <a href=\"/italy.html\">Every hotel I'd book in Italy</a>."),
]

ASK_PLACEHOLDER = "Lake Como in June"
