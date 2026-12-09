import sys, json; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
p=R+'tools/maps/regions/out-paris.json'; d=json.load(open(p))
d['hotels']['four-seasons-george-v-paris']={'lat':48.8689,'lng':2.3007,'label':'Four Seasons George V'}
open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
from build_paris_hotel import build
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')
GV=dict(
 slug='four-seasons-george-v-paris', name='Four Seasons Hotel George V', short='the George V', sticky='the George V', map_label='Four Seasons George V',
 title='Four Seasons Hotel George V Review: Paris, France | Suites With Keith',
 desc="Keith's Four Seasons George V review from his December 2026 site visit: a freshly renovated 243-room palace off the Champs-Élysées with six Michelin stars, two spa pools, 70 connecting-room options and the insider way to get an Eiffel Tower view.",
 street='31 Avenue George V', eyebrow='Avenue George V, Paris', h1='Four Seasons Hotel George V',
 by_href='/paris.html', by_label='My Paris hotel guide',
 stand='The biggest of the Paris palaces, freshly renovated, <i>and the one that does everything well.</i>',
 facts=[('Neighborhood','Avenue George V, Golden Triangle, 8th'),('Style','Classic palace, renovated 2025'),('Rooms','243 rooms and suites'),('Perfect for','Families (my top pick in Paris), food lovers, Eiffel views')],
 body=[
  "I came away from the George V very impressed. With 243 rooms it&rsquo;s the largest of the Paris palaces, and it just finished a full renovation in December 2025. This wasn&rsquo;t a new coat of paint: the technology, the sustainability systems and the design were all redone by Pierre-Yves Rochon, keeping the hotel&rsquo;s French DNA with a modern twist.",
  "The rooms come in soft palettes, light gray-blue, Tiffany green, cream and champagne gold, and every suite above the Deluxe Suite is individually designed, so no two are alike. The small things are right: Dyson hair dryers throughout, and towels and robes that are lightly scented.",
  "The food is the headline. There are six Michelin stars in the building: Le Cinq with three, under chef Christian Le Squer, open Tuesday to Saturday evenings, with a cellar of 50,000 bottles; L&rsquo;Orangerie with two, just 21 seats and a menu that changes with the seasons; and Le George, with one. Breakfast is served in Le Cinq until 11, and the bar opens every night at 5.",
  "The spa has two pools, one at 38&deg;C and one at 32&deg;C, six treatment rooms, including a duo suite for couples, and a gym that&rsquo;s strong by Paris standards. The neighborhood is on the way up, too: luxury brands are returning to the Champs-&Eacute;lys&eacute;es around the corner, with a new Louis Vuitton flagship nearby, and Rue Fran&ccedil;ois I<sup>er</sup> is re-emerging as a luxury shopping street.",
  "For Eiffel Tower views, the Penthouse, the Eiffel Tower Suite and the Eiffel Parisian Suite are the famous ones. But partial views start much lower, from the Deluxe category up, and they aren&rsquo;t listed in the booking systems. This is where booking through me matters: I request those rooms directly, and the hotel marks them &ldquo;do not move&rdquo; so the view is held for you.",
 ],
 extra=('<figure style="margin:40px 0 0;"><img src="/images/keith/keith-george-v.jpg" alt="Keith Pence with Elodie in the Four Seasons George V lobby, in front of a giant teddy bear made of red roses" width="800" height="1200" loading="lazy" decoding="async" style="width:100%; max-width:360px; display:block;"><figcaption class="body-2" style="font-size:.85rem; font-style:italic; margin-top:8px;">Me with Elodie in the lobby, December 2026, on my site visit.</figcaption></figure>'
        '<div style="margin-top:40px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">The insider Eiffel view</p>'
        '<p style="margin:0;">The Premi&egrave;re Suite&rsquo;s balcony has the same Eiffel Tower view as the Penthouse terrace, for a fraction of the Penthouse. It&rsquo;s the suite I steer couples toward. Want the whole top floor? <a href="/four-seasons-george-v-penthouse-paris.html">See the Penthouse</a>.</p></div>'),
 perks=['A guaranteed upgrade from a Superior to a Deluxe room, confirmed when you book (new bookings through April 30, 2027)','Early check-in from 9 a.m. in any room or suite','A spending credit each stay for dining, the spa or experiences, based on your room type','For families: 30% off a second room, with connecting rooms guaranteed','Partial Eiffel Tower view rooms requested directly and held for you','Daily breakfast for two'],
 stood=[
  ("A real renovation.","Finished in December 2025: technology, sustainability and design, not just cosmetics."),
  ("Six Michelin stars.","Three at Le Cinq, two at L&rsquo;Orangerie, one at Le George, and a 50,000-bottle cellar."),
  ("Two pools in the spa.","One at 38&deg;C, one at 32&deg;C, and a gym that&rsquo;s strong for Paris."),
  ("No two suites alike.","Everything above the Deluxe Suite is individually designed."),
  ("The best family hotel in Paris.","Seventy connecting-room combinations, and through me, 30% off the second room with connecting rooms guaranteed."),
  ("The details.","Dyson hair dryers everywhere, and lightly scented towels and robes."),
 ],
 know=[
  ("Partial Eiffel views aren&rsquo;t on the booking systems.","They start in the Deluxe category. I request them directly and the hotel holds the room."),
  ("The Premi&egrave;re Suite is the sweet spot.","Its balcony shares the Penthouse terrace&rsquo;s Eiffel view."),
  ("Not all duplexes are the same.","Duplex Suites 814 and 815 are completely different: one in red, orange and wood, the other in toile de Jouy. Tell me your taste and I&rsquo;ll pick."),
  ("Le Cinq is evenings, Tuesday to Saturday.","But breakfast is served there every day until 11, a lovely way to see the room."),
  ("George V or Bulgari?","They&rsquo;re neighbors on the same avenue. The George V is the full palace, with six stars and room for the family; <a href=\"bulgari-hotel-paris.html\">Bulgari</a> is the private, 76-room residence."),
 ],
 cta="A partial-view Deluxe, the Premi&egrave;re Suite balcony or connecting rooms for the family? Tell me your dates and I&rsquo;ll set it up.",
 faq=[
  ("Which room should I book at the Four Seasons George V?", LADDER("From the entry rooms up, the main steps are:",[
    ("Superior and Deluxe rooms","","Book a Superior through me and the upgrade to Deluxe is guaranteed. Partial Eiffel views start at Deluxe."),
    ("Premier room and Executive Suite","","More space; Executive Suites can come with a partial view depending on the season."),
    ("Deluxe and Duplex Suites","","Individually designed from here up; Duplexes 814 and 815 are opposites in style."),
    ("Premi&egrave;re Suite","","My favorite value: the balcony has the same Eiffel view as the Penthouse terrace."),
    ("Eiffel Parisian, Eiffel Tower Suite and Penthouse","Three, two and one bedrooms","The headline Eiffel Tower suites. See <a href=\"/four-seasons-george-v-penthouse-paris.html\">the Penthouse and its floor plan</a>."),
    ("Royal Suite","About 2,700 sq ft","Up to five bedrooms on the first floor, with a private garden that can be covered for privacy.")],
    "Tell me who&rsquo;s traveling and whether the Eiffel Tower is a must, and I&rsquo;ll match the room.")),
  ("Does the Four Seasons George V have Eiffel Tower views?","<p>Yes. The Penthouse, the Eiffel Tower Suite and the Eiffel Parisian Suite have full views, and the Premi&egrave;re Suite&rsquo;s balcony shares the Penthouse&rsquo;s view. Partial views start in the Deluxe rooms, but they aren&rsquo;t listed in booking systems, so I request them directly and the hotel holds the room.</p>"),
  ("Is the Four Seasons George V good for families?","<p>Very. There are 70 connecting-room combinations, and booking through me gets you 30% off the second room with connecting rooms guaranteed. It&rsquo;s my top family pick in Paris. For a big group, the Royal Suite has up to five bedrooms and a private garden.</p>"),
  ("What restaurants are at the Four Seasons George V?","<p>Le Cinq, with three Michelin stars, open Tuesday to Saturday evenings; L&rsquo;Orangerie, with two stars and 21 seats; and Le George, with one. Six stars in all. Breakfast is served at Le Cinq daily until 11.</p>"),
  ("Does the Four Seasons George V have a pool?","<p>Two, in the spa: one at 38&deg;C and one at 32&deg;C, alongside six treatment rooms, including a duo suite, and a strong gym.</p>"),
  ("When was the Four Seasons George V renovated?","<p>The renovation was completed in December 2025 and covered the technology, sustainability systems and a full redesign, not just cosmetic updates.</p>"),
 ],
)
build(GV)
from build_paris_hotel import add_photos
add_photos('four-seasons-george-v-paris','the Four Seasons Hotel George V',[
 ('courtyard-table','A table for two at Le Cinq, by the courtyard',"A table set for two by tall windows onto the Four Seasons George V courtyard, filled with lit Christmas trees"),
 ('facade','Avenue George V, lit for Christmas',"The Four Seasons Hotel George V from below, its twin stone corner towers and flags above a canopy strung with gold Christmas lights"),
 ('entrance','The front door, under its arch of lights',"The arched entrance of the Four Seasons Hotel George V, wrought-iron gates and a gilded GEORGE V crest framed by gold Christmas lights"),
 ('lobby-roses','The lobby at Christmas: bears made of roses',"Giant teddy bears sculpted from red roses beneath a crystal chandelier, among lit Christmas trees in the Four Seasons George V lobby"),
 ('bar','The bar, dressed for the holidays',"The Four Seasons George V bar, with wood paneling, red velvet seating, a gilded chandelier, garlands and a Christmas tree"),
 ('eiffel-view','The Eiffel Tower from the Penthouse terrace',"The Eiffel Tower rising beyond Paris rooftops and the planted terraces of the Four Seasons George V's upper-floor suites"),
 ('courtyard','Terraces stacked around the courtyard',"Upper-floor terraces with clipped topiary and wrought-iron railings around the inner courtyard of the Four Seasons George V"),
 ('suite-salon','The Penthouse salon, behind gilded screens',"A suite living room at the Four Seasons George V with a curved sofa, a marble fireplace, gilded mirrors and filigree screens opening to a garden room"),
 ('suite-garden-room','The Penthouse garden room, with terrace on three sides',"A suite garden room at the Four Seasons George V, two upholstered armchairs at a round table on a mosaic floor, with French doors to a planted terrace"),
 ('suite-fireplace','Marble and green velvet in the Penthouse',"A white marble fireplace with a cocktail tray beneath a gilt-framed landscape, beside green velvet armchairs in a Four Seasons George V suite"),
 ('suite-cranes','Hand-painted cranes behind the sofa',"A suite living room at the Four Seasons George V with a gold hand-painted screen of cranes and willows behind a pale sofa, under a crystal chandelier"),
 ('suite-dining','A suite dining room, set for four',"A suite dining room at the Four Seasons George V, white leather chairs around a glass table beneath a gilded chandelier and wood bookcases"),
 ('bedroom-red','Red silk and wood paneling',"A bed with red silk cushions against warm wood paneling, with a gilt bouillotte lamp on a marquetry nightstand, at the Four Seasons George V"),
 ('suite-tub','A deep tub under a gilded print',"A deep white tub with gold fittings and a gold bath rack beneath a gilt-framed print, with monogrammed towels rolled on glass shelves, at the Four Seasons George V"),
 ('vanity','Double sinks, robes waiting',"A double marble vanity against dark wood paneling with a Lalique-style sconce, and robes hanging by the shower, at the Four Seasons George V"),
 ('bathroom','The Penthouse bathroom, in travertine and glass',"A suite bathroom at the Four Seasons George V with a deep travertine tub, a glass-walled rain shower and orchids by the French windows"),
 ('shower','The Penthouse rain shower, looking out to the terrace',"A travertine rain shower behind bronze-framed glass at the Four Seasons George V, with white orchids and a balcony beyond"),
 ('pool','The spa pool, under a backlit ceiling',"The Four Seasons George V spa pool, with mosaic tiles, marble edging, tall arched windows and a glowing coffered ceiling"),
 ('room','A Premier Room, the third category, in cream and champagne',"A Four Seasons George V bedroom with a crystal chandelier, an upholstered headboard, pleated lamps and framed prints"),
 ('bedroom','Monogrammed pillows under the Arc de Triomphe',"A bed with monogrammed pillows beneath a framed print of the Arc de Triomphe and a crystal chandelier at the Four Seasons George V"),
 ('suite-living','A suite living room with Juliet balconies',"A suite living room at the Four Seasons George V, a sofa between celadon lamps and tall windows with wrought-iron balconies"),
], ['eiffel-view','lobby-roses','courtyard-table','suite-cranes'])
