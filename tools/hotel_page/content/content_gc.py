import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
from build_paris_hotel import build, add_photos
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')
SLUG='airelles-versailles-le-grand-controle'
GC=dict(
 slug=SLUG, name="Airelles Château de Versailles, Le Grand Contrôle", short="Le Grand Contr&ocirc;le", sticky="Le Grand Contr&ocirc;le", map_label="Le Grand Contrôle",
 city='Versailles', visit='Stayed December 2026', locality='Versailles, France', region='versailles', date='2026-12-07',
 title="Le Grand Contrôle Review: Airelles Château de Versailles | Suites With Keith",
 desc="Keith's review of Airelles Le Grand Contrôle from his December 2026 stay: a 15-room hotel inside the gates of the Palace of Versailles, with an after-hours visit of the Hall of Mirrors, the Royal Feast, the royal wake-up and almost everything included.",
 street='12 Rue de l’Indépendance Américaine', eyebrow='Palace of Versailles', h1="Le Grand Contr&ocirc;le",
 by_href='/paris.html', by_label='My Paris hotel guide',
 stand='Fifteen rooms inside the gates of the Palace of Versailles. <i>Less a hotel than a production, and you get a part in it.</i>',
 facts=[('Setting','Inside the palace grounds, above the Orangerie'),('Style','An 18th-century house, furnished with original antiques'),('Rooms','15 rooms and suites'),('Perfect for','History lovers, honeymoons, a two-night escape from Paris')],
 body=[
  "Le Grand Contr&ocirc;le was built in 1681 for the king&rsquo;s finance ministry, and it sits inside the gates of the Palace of Versailles, looking over the Orangerie and the Pi&egrave;ce d&rsquo;eau des Suisses. Airelles spent four years restoring it and opened in June 2021. They describe it as a big house rather than a small hotel, and that&rsquo;s right: there are only 15 rooms and suites, about 80 percent of the furniture is original 18th-century pieces found at auction or donated, and almost all the paintings are originals.",
  "If you haven&rsquo;t heard of Airelles: it&rsquo;s a small, privately owned French collection that started in Courchevel in 1988 and now has hotels in the Alps, Provence and Saint-Tropez, this one at Versailles and, since 2026, its first outside France, <a href=\"/hotels/airelles-palladio-venice.html\">Airelles Palladio</a> in Venice. Each one is a historic house run like a private home, with a lot more included than you&rsquo;d expect. Palladio was my favorite property of the more than 150 I visited this year, so I arrived at Versailles with high expectations. It met them.",
  "What surprised me is how complete the illusion is. The hotel works like a production of a play: every member of staff has a role, many in period dress, and it genuinely feels like being transported back to the 18th century. It starts at check-in, with no credit card, just a signature. Your bags are already in the room when you get there, with a monogrammed luggage tag waiting, and a butler is on WhatsApp for anything you need.",
  "Then there&rsquo;s the access. In the evening, after the palace closed, we walked through the Hall of Mirrors with nobody else in it, then into Marie Antoinette&rsquo;s private apartments, rooms the public never sees. Arranging that kind of visit privately costs around &euro;10,000. The next morning a guide took us through the Petit Trianon, Marie Antoinette&rsquo;s own house, where an exhibition on Sofia Coppola&rsquo;s <i>Marie Antoinette</i> was on. In between, you take the hotel&rsquo;s golf carts out into the gardens, wrapped in wool blankets in winter, and in the warmer months there are rowboats on the Grand Canal and fireworks on summer Saturdays.",
  "Both restaurants are by Alain Ducasse, and dinner at the Royal Feast is its own show. You&rsquo;re given a name for the night (I was the Duc de Coigny, a musketeer rumored to be one of Marie Antoinette&rsquo;s favorites) and your hosts are Jacques and Suzanne Necker, who really did live in this house. I was a little nervous it would be too much food. It wasn&rsquo;t: the menu was fantastic, the amount was right and the service was flawless. There&rsquo;s a second, more casual restaurant, the Gardener&rsquo;s Table, for roast chicken and &icirc;le flottante, plus room service, afternoon tea every day from 3 to 5 and a bar open from noon to midnight. And you never go hungry in between: there are macarons and little snacks set out all through the house.",
  "The rooms hide everything modern. There&rsquo;s no TV or phone in sight: an iPad runs room service, the spa, streaming and the history of the house. The whole minibar is complimentary, one outfit each is pressed for free, the room is serviced while you&rsquo;re out and the bathroom has a full kit down to a nail set and lip balm. Ask for the royal wake-up: a butler scratches at the door, opens the curtains, gives a short speech and brings your drink to 18th-century music. It&rsquo;s a unique experience. The spa is in the old chapel, and the pool was dug under the road so the historic building wasn&rsquo;t touched.",
  "It isn&rsquo;t cheap. A sample March night for two starts from about $2,900. But breakfast, the minibar, the pressing, the golf carts and the rowboats are included, and so is a stay inside the palace gates. For what you get, I think it&rsquo;s a great deal.",
 ],
 extra=('<div style="margin-top:40px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">How long to stay</p>'
        '<p style="margin:0;">Two nights is perfect. You get a separate visit each day, one day to simply relax in your room or the spa, take the golf carts out and see the stables, and with two restaurants and room service you never repeat a dinner. One night feels rushed.</p></div>'),
 perks=['Daily breakfast for two',
        'An upgrade on arrival, when available',
        'Early check-in and late check-out, when available',
        'A $100 hotel credit each stay',
        'Plus everything the hotel already includes: the minibar, pressing, golf carts and rowboats'],
 band="Book through me and you get Fora perks plus someone who has stayed in the house and knows the team. I plan the visits around your dates, request the royal wake-up and the dinner you want, and I&rsquo;m your direct line to the hotel while you&rsquo;re there. Rates are identical to booking direct.",
 stood=[
  ("The palace after hours.","The Hall of Mirrors with nobody in it, then Marie Antoinette&rsquo;s private apartments."),
  ("You sleep inside the gates.","The Orangerie is under your window and the palace is five minutes&rsquo; walk."),
  ("The Royal Feast.","Alain Ducasse&rsquo;s menu, a name for the night and flawless service."),
  ("Macarons everywhere.","Little snacks and sweets are set out all through the house, all day."),
  ("The royal wake-up.","A butler, a speech and 18th-century music. Say yes."),
  ("Almost everything is included.","Breakfast, the whole minibar, pressing, golf carts and rowboats."),
  ("A house full of originals.","About 80 percent of the furniture is genuinely 18th century."),
 ],
 know=[
  ("Is it worth it?","My honest answer, and who should book something else, is in my <a href=\"/is-le-grand-controle-versailles-worth-it.html\">Le Grand Contr&ocirc;le trip report</a>."),
  ("Book early.","There are only 15 rooms, and just three are Deluxe."),
  ("Winter is quieter.","From mid-November to mid-March the fountains are off, statues are covered and some groves close. The house and the private visits are just as good, and it&rsquo;s low season."),
  ("You&rsquo;re not in Paris.","Versailles is a train or car ride out. Pair it with a few nights in the city; my <a href=\"/paris.html\">Paris guide</a> has the hotels."),
  ("Le Grand Contr&ocirc;le or Trianon Palace?","The Waldorf Astoria nearby is a big, comfortable hotel at the edge of the park for a fraction of the price. It&rsquo;s a different experience entirely. <a href=\"/airelles-le-grand-controle-vs-waldorf-astoria-versailles.html\">Here&rsquo;s how they compare.</a>"),
 ],
 cta="Two nights inside the palace, the royal wake-up and the Royal Feast? Tell me your dates and I&rsquo;ll plan it.",
 faq=[
  ("Which room should I book at Le Grand Contr&ocirc;le?", LADDER("From the entry rooms up:",[
    ("Deluxe","35 m&sup2;","Only three. One is a twin, and one connects to a junior suite for families."),
    ("Baron de Sta&euml;l and L&rsquo;Orangerie","50 to 55 m&sup2;","More space, L&rsquo;Orangerie named for the view."),
    ("Suite Premier","70 m&sup2;","A king bed plus a sofa bed, for two adults and two or three children. The suite I toured."),
    ("Rose Bertin and Marquis suites","65 to 90 m&sup2;","Rose Bertin has two bedrooms."),
    ("Madame de Sta&euml;l","150 m&sup2;","Two bedrooms, with a transfer included."),
    ("Necker suite","120 m&sup2;","The top suite, with a transfer, lunch, dinner and a private guide for both the palace and the Petit Trianon.")],
    "Tell me who&rsquo;s traveling and I&rsquo;ll match the room.")),
  ("How many nights should I stay?","<p>Two. You get a visit each day, time to relax in the room or the spa, and two restaurants plus room service for dinner. One night feels rushed.</p>"),
  ("What&rsquo;s included at Le Grand Contr&ocirc;le?","<p>Breakfast, the entire minibar, one outfit pressed per person, the golf carts and the rowboats, and fireworks on summer Saturdays. Guided visits of the palace and the Trianon estate are arranged for guests; the exact program depends on your package and the season, so I confirm it when I book.</p>"),
  ("Can you see the Hall of Mirrors without the crowds?","<p>Yes. I walked through it after closing with nobody else there, then into Marie Antoinette&rsquo;s private apartments, which are normally closed to the public. Arranged privately, that kind of visit costs around &euro;10,000.</p>"),
  ("What is the Royal Feast?","<p>The hotel&rsquo;s main dinner, by Alain Ducasse and served like an 18th-century banquet. You&rsquo;re given a historical name for the night and hosted by the Neckers, the house&rsquo;s original residents. The menu was fantastic, the portions right and the service flawless. The more casual Gardener&rsquo;s Table, also by Ducasse, is the other option.</p>"),
  ("Does Le Grand Contr&ocirc;le have a spa and pool?","<p>Yes. The spa is in the former chapel, and the indoor pool was dug under the road so the historic building wasn&rsquo;t touched.</p>"),
  ("Is Le Grand Contr&ocirc;le good for families?","<p>Yes. The Suite Premier sleeps two adults and two or three children, and one Deluxe room connects to a junior suite. Golf carts and rowboats in the gardens go down well with kids.</p>"),
  ("When is the best time to go?","<p>Spring to fall for the fountains and the gardens at their best, with fireworks on summer Saturdays. Mid-November to mid-March is low season: the fountains are off, but the house and the private visits are just as good.</p>"),
  ("What do I get booking Le Grand Contr&ocirc;le through Keith?","<p>Breakfast for two, an upgrade on arrival when available, early check-in and late check-out when available and a $100 hotel credit, on top of everything the hotel includes. Same rate as booking direct.</p>"),
 ],
)
build(GC)
D="Le Grand Contr&ocirc;le"
add_photos(SLUG,"Airelles Le Grand Contr&ocirc;le, Versailles",[
 ('palace-orangerie-sunset','The palace above the Orangerie, five minutes from the door',"The Palace of Versailles in late golden light above the Orangerie parterre"),
 ('orangerie-parterre-hotel-2','The Orangerie parterre, with the hotel beyond the gilded gates',"The clipped parterre of the Orangerie at Versailles with Le Grand Contrôle beyond the gilded gates and a cathedral dome on the skyline"),
 ('courtyard-palms','The courtyard, behind the gates',"The brick and stone courtyard of Le Grand Contrôle with potted palms and lanterns"),
 ('salon-fireplace','A gilded salon downstairs',"A gilded salon at Le Grand Contrôle with a marble fireplace, portraits and candelabra"),
 ('room-doorway-bed','My room: a canopy bed, lit by the chandelier',"A canopy bed in toile fabric seen through a doorway, under a lit crystal chandelier with sun across the floor"),
 ('room-terrace-door','The bed from the terrace door, late afternoon',"The canopy bed seen through an open French door, with a sheer curtain blowing and candles lit beside the bed"),
 ('room-pillows-sunbeam','The last of the sun across the pillows',"A shaft of late sunlight falling across white pillows and the floral headboard under the canopy, candles lit on the nightstand"),
 ('room-pillows-sunbeam-dark','The same light, a few minutes later',"A single beam of sunlight on the floral headboard and white pillows in an otherwise dark room"),
 ('room-sconce','A gilt sconce on the hand-printed walls',"A gilded bronze wall sconce with three candles against floral arabesque wallpaper, lit by sunlight"),
 ('room-candles-mirror','Candles at the gilded mirror',"A silver candelabra lit in front of a gilded mirror, with sunlight on the floral wallpaper and a crystal sweet jar"),
 ('room-armchairs-tea','Green velvet chairs and a table set with sweets',"Two green velvet bergère chairs beside a small table of sweets beneath an oval still life"),
 ('room-hidden-door','The fabric-covered door to the second bathroom',"A door covered in the same fabric as the walls, standing open onto a second bathroom"),
 ('room-view-orangerie','From my window: the terrace, the gates and the Orangerie',"The view from a guest room window over a terrace and gilded gates to the Orangerie parterre"),
 ('room-window-courtyard-2','The courtyard through the curtains',"Tall French windows framed by floral curtains and sheers, looking onto the brick and stone courtyard and palms"),
 ('courtyard-dormers-sunset','The courtyard at sunset, one window lit',"The stone and brick facade of Le Grand Contrôle at sunset, with dormer windows and one lamp glowing"),
 ('golf-cart','The hotel&rsquo;s golf carts, with wool blankets for December',"A hotel golf cart with a folded wool blanket on the gravel of the Versailles gardens"),
 ('keith-hall-of-mirrors','Alone in the Hall of Mirrors, after closing',"Keith standing alone in the empty Hall of Mirrors with the chandeliers lit"),
 ('hall-of-mirrors','The Hall of Mirrors, every chandelier lit',"The empty Hall of Mirrors at night, chandeliers lit down its length"),
 ('queens-bedroom','The Queen&rsquo;s bedroom',"The Queen's bedroom at Versailles with floral silk walls, a canopy bed and a crystal chandelier"),
 ('palace-marble-courtyard-night','The Marble Court, on the walk back',"The Marble Court of the Palace of Versailles lit at night, its gilded roofline against a black sky"),
 ('royal-feast-pour','The Royal Feast, by candlelight',"A waiter in brocade livery and white gloves pouring at a candlelit table set with three wine glasses"),
 ('royal-feast-name-card','My name for the night: the Duc de Coigny',"A dinner card naming the guest the Duc de Coigny and introducing hosts Jacques and Suzanne Necker"),
 ('breakfast-table-2','Breakfast at the window, the gilded gates outside',"A round breakfast table with croissants, grapes and silver cups before a window onto gilded gates and topiary"),
 ('petit-trianon-guide','Our guide at the Petit Trianon, the next morning',"A guide in a long grey coat speaking in the cobbled courtyard in front of the Petit Trianon"),
 ('petit-trianon-temple-of-love','From the Petit Trianon: the Temple of Love',"The Temple of Love in the English garden seen through an open window of the Petit Trianon"),
 ('suite-portraits-headboard','The Suite Premier',"The Suite Premier bedroom with red and pink printed walls, two gilt-framed portraits and a carved headboard"),
 ('deluxe-headboard','A Deluxe room, papered in hot-air balloons',"A Deluxe room bed with a carved headboard against hot-air-balloon wallpaper, candle sconces lit"),
 ('pool','The pool, dug under the road',"The candlelit indoor pool at Le Grand Contrôle under a vaulted ceiling"),
 ('luggage-tag','A monogrammed luggage tag, waiting in the room',"A navy leather luggage tag monogrammed KP and stamped Le Grand Contrôle on an aluminum suitcase"),
], ['hall-of-mirrors','room-doorway-bed','royal-feast-pour','petit-trianon-temple-of-love'])

# keep the Versailles compare block (builder emits the Plaza one)
import re as _re
_f=R+'hotels/airelles-versailles-le-grand-controle.html'
_s=open(_f).read(); _b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gc_compare_block.html')).read()
open(_f,'w').write(_re.sub(r'<section class="section" id="compare".*?</section>',lambda m:_b,_s,count=1,flags=_re.S))
