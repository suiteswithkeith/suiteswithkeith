import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
from build_paris_hotel import build, add_photos
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')
FQ=dict(
 slug='hotel-barriere-fouquets-paris', name="Hôtel Barrière Le Fouquet's", short="Fouquet&rsquo;s", sticky="Fouquet&rsquo;s", map_label="Fouquet's",
 title="Fouquet's Paris Review: Paris, France | Suites With Keith",
 desc="Keith's Fouquet's Paris review from his December 2026 site visit: the newest Paris palace, on the corner of the Champs-Élysées, with 37 m² first rooms, a just-renovated spa and pool, oval windows onto the Arc de Triomphe and the best price of any palace.",
 street='46 Avenue George V', eyebrow='Champs-&Eacute;lys&eacute;es, Paris', h1="Fouquet&rsquo;s",
 by_href='/paris.html', by_label='My Paris hotel guide',
 stand='The newest palace in Paris, on the corner of the Champs-&Eacute;lys&eacute;es, <i>and the best value of them all.</i>',
 facts=[('Neighborhood','Champs-&Eacute;lys&eacute;es and Avenue George V, 8th'),('Style','Glamorous red and gold, by Jacques Garcia'),('Rooms','101 rooms and suites'),('Perfect for','Value-smart palace stays, first trips, a pool in the city')],
 body=[
  "Fouquet&rsquo;s is the Paris palace with a different personality. It sits on the corner of the Champs-&Eacute;lys&eacute;es and Avenue George V, behind the red awnings of the brasserie that has been a Paris landmark since 1899, and it joined the city&rsquo;s official palaces in June 2026. Jacques Garcia&rsquo;s interiors are red, black and gold, and with 101 rooms it feels lively and social rather than hushed.",
  "The rooms are generous for Paris. Even the first category, the Superior, is 37 square meters, and when you book through me it&rsquo;s upgraded to a Deluxe at the time of booking, guaranteed. On the upper floors, oval windows look straight down the Champs-&Eacute;lys&eacute;es to the Arc de Triomphe, and some rooms catch the Eiffel Tower over the rooftops. Views aren&rsquo;t guaranteed by category, so I ask for them on your profile with the hotel.",
  "The showpiece is the Harcourt Paris Suite, about 200 square meters, styled after the legendary Studio Harcourt portrait studio: gray paneling, gold leaf, black-and-white portraits lit by studio lamps, and a very private terrace.",
  "Downstairs is the famous Brasserie Fouquet&rsquo;s, open from breakfast to midnight with live music on weekend evenings, plus Joy, the all-day restaurant, where afternoon tea runs through the day (the Christmas tea is &euro;85) and an artist performs in the evenings. The fifth-floor rooftop bar opens from May to October.",
  "The spa was just renovated and now uses Biologique Recherche, and there&rsquo;s a 15-meter heated pool, a hammam and an ice room. Up under the roof, the gym looks out through the building&rsquo;s round windows, and down in the inner courtyard there&rsquo;s a surprise: the Fouquet&rsquo;s Pickleball Club, two bright red courts surrounded by Haussmann facades.",
  "And it&rsquo;s the best-priced palace in Paris. A sample March night for two starts from about $1,400 through me, well below the rest of the field, with breakfast, a dining credit and early check-in included.",
 ],
 extra=('<div style="margin-top:40px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">The room to ask for</p>'
        '<p style="margin:0;">Book the Deluxe through me and the upgrade lands you in a Prestige Champs-&Eacute;lys&eacute;es room, looking over the avenue toward the Arc de Triomphe. For the top-floor oval windows, tell me when you book and I&rsquo;ll request them.</p></div>'),
 perks=['A one-category upgrade confirmed when you book (Superior to Deluxe, Deluxe to Prestige Champs-&Eacute;lys&eacute;es, up to a Deluxe Suite)',
        'Guaranteed early check-in from 8 a.m. and late check-out until 4 p.m.',
        'Daily breakfast for two',
        'A &euro;100 food and beverage credit each stay',
        'The minibar&rsquo;s soft drinks and snacks on the house',
        'For stays of two nights or more: a private airport transfer one way (round trip from a Deluxe Suite)'],
 stood=[
  ("The best value of any Paris palace.","From about $1,400 a night through me, with a 37-square-meter first room."),
  ("A view down the Champs-&Eacute;lys&eacute;es.","Oval windows on the upper floors frame the avenue and the Arc de Triomphe."),
  ("A real pool.","Fifteen meters, heated, with a hammam and an ice room, in a just-renovated spa."),
  ("The brasserie.","A Paris landmark since 1899, open from breakfast to midnight."),
  ("Pickleball in the courtyard.","Two red courts in the inner courtyard, the Fouquet&rsquo;s Pickleball Club."),
  ("The Harcourt Paris Suite.","About 200 square meters, inspired by Studio Harcourt, with a very private terrace."),
 ],
 know=[
  ("It&rsquo;s lively.","The Champs-&Eacute;lys&eacute;es is busy and touristy outside the door. That&rsquo;s the energy; for hushed and classic, look at <a href=\"le-meurice-paris.html\">Le Meurice</a> or <a href=\"le-bristol-paris.html\">Le Bristol</a>."),
  ("Views go by request.","The category doesn&rsquo;t guarantee the view. I put your preference on your profile before you arrive."),
  ("The rooftop is seasonal.","The fifth-floor bar is open May to October."),
  ("Fouquet&rsquo;s or the George V?","Neighbors on the same avenue. The <a href=\"four-seasons-george-v-paris.html\">George V</a> has the bigger rooms and six Michelin stars; Fouquet&rsquo;s has the pool, the buzz and a much lower price."),
 ],
 cta="An avenue view, the Harcourt Suite or simply the best-value palace in Paris? Tell me your dates and I&rsquo;ll set it up.",
 faq=[
  ("Which room should I book at Fouquet&rsquo;s?", LADDER("From the entry rooms up, the main steps are:",[
    ("Superior and Deluxe rooms","37 m&sup2;","Book a Superior through me and the upgrade to Deluxe is confirmed at booking. Deluxe rooms face Avenue George V or the garden."),
    ("Prestige Champs-&Eacute;lys&eacute;es room","37 m&sup2;","The avenue view. Book a Deluxe through me and you&rsquo;re upgraded to this."),
    ("Junior and Superior Suites","Superior Suite 76 m&sup2;","Suite space over the garden or Avenue George V."),
    ("Paris Suite and George V Signature Suite","131 to 135 m&sup2;","Apartment-style, the Signature Suite looking toward the Arc de Triomphe."),
    ("Harcourt Paris Suite","About 200 m&sup2;","The flagship, styled after Studio Harcourt, with a very private terrace.")],
    "Tell me who&rsquo;s traveling and which view matters most, and I&rsquo;ll match the room.")),
  ("Is Fouquet&rsquo;s a palace?","<p>Yes. It joined the official Paris palaces in June 2026, after years as a five-star hotel, and it&rsquo;s the best-priced palace in the city.</p>"),
  ("Does Fouquet&rsquo;s have a pool?","<p>Yes: a 15-meter heated pool in the spa, with a sauna, a hammam and an ice room. The spa was just renovated and now uses Biologique Recherche.</p>"),
  ("Does Fouquet&rsquo;s have views of the Arc de Triomphe or the Eiffel Tower?","<p>Both, from some rooms. Prestige Champs-&Eacute;lys&eacute;es rooms look up the avenue, top-floor oval windows frame the Arc de Triomphe, and some rooms catch the Eiffel Tower over the rooftops. Views aren&rsquo;t guaranteed by category, so I request them for you.</p>"),
  ("Does Fouquet&rsquo;s have pickleball?","<p>Yes. The inner courtyard is the Fouquet&rsquo;s Pickleball Club, with two courts, unique among the Paris palaces as far as I&rsquo;ve seen.</p>"),
  ("What are the restaurants and bars like?","<p>Brasserie Fouquet&rsquo;s, on the Champs-&Eacute;lys&eacute;es since 1899, serves classic French food from breakfast to midnight, with live music on Friday and Saturday evenings. Joy is the all-day restaurant, with afternoon tea. There are several bars and a fifth-floor rooftop bar from May to October.</p>"),
  ("What do I get booking Fouquet&rsquo;s through Keith?","<p>A one-category upgrade confirmed at booking, guaranteed 8 a.m. check-in and 4 p.m. check-out, breakfast for two, a &euro;100 dining credit, a free soft-drink minibar and, for two nights or more, an airport transfer. Same rate as booking direct.</p>"),
 ],
)
build(FQ)
add_photos('hotel-barriere-fouquets-paris',"Fouquet&rsquo;s Paris",[
 ('facade','The red awnings on Avenue George V, at Christmas',"The stone facade of Fouquet's Paris at 46 Avenue George V, with red awnings, an arched carved doorway and Christmas trees strung with lights"),
 ('brasserie','Brasserie Fouquet&rsquo;s, under a wall of film portraits',"The wood-paneled Brasserie Fouquet's dining room, white tablecloths beneath rows of framed black-and-white film portraits"),
 ('lounge','The lounge, behind the red awnings',"A lounge at Fouquet's Paris with a curved green velvet banquette, round tables with small lamps and tall curtained windows under red awnings"),
 ('bar','The bar, under a painted vine trellis',"A bar at Fouquet's Paris with a red marble counter, pleated pendant lamps and walls and ceiling painted with a vine-covered trellis"),
 ('champs-elysees-view','The Champs-&Eacute;lys&eacute;es and the Arc de Triomphe through an oval window',"The Champs-Élysées and the Arc de Triomphe seen through an oval top-floor window at Fouquet's Paris"),
 ('suite-bedroom','Red velvet behind the bed',"A suite bedroom at Fouquet's Paris with a bed set against red velvet drapes, an oval window and silk curtains"),
 ('harcourt-suite-living','The Harcourt Paris Suite, gray and gold under the mansard',"The living room of the Harcourt Paris Suite at Fouquet's Paris, gray paneling with gold leaf, a studio lamp, white sofas and a Christmas tree"),
 ('harcourt-terrace','The Harcourt Suite&rsquo;s private terrace',"The planted private terrace of the Harcourt Paris Suite at Fouquet's Paris, with lounge seating, a dining table and Christmas trees"),
 ('corner-suite','A corner suite above the red awnings',"A rounded corner suite living room at Fouquet's Paris, tall French windows with red awnings outside, a marble fireplace and a tall arched mirror"),
 ('marble-bath','White marble and a painted landscape in the bath',"A white marble tub at Fouquet's Paris beneath a sepia landscape mural, with a bath rack and a mirror-front television"),
 ('pickleball-courtyard','The Fouquet&rsquo;s Pickleball Club, in the courtyard',"Two red pickleball courts with white chairs and a referee's chair in the inner courtyard of Fouquet's Paris, ringed by cream Haussmann facades"),
 ('garden-restaurant','The restaurant beside the garden',"A long row of white-clothed tables with green velvet chairs and pleated brass sconces beside garden windows at Fouquet's Paris"),
], ['champs-elysees-view','pickleball-courtyard','harcourt-terrace','brasserie'])
