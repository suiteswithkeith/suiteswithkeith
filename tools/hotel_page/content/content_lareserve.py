import sys, json; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
p=R+'tools/maps/regions/out-paris.json'; d=json.load(open(p))
d['hotels']['la-reserve-paris']={'lat':48.8693,'lng':2.3150,'label':'La Réserve'}
open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
from build_paris_hotel import build, add_photos
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')

LR=dict(
 slug='la-reserve-paris', name='La Réserve Paris', short='La R&eacute;serve', sticky='La R&eacute;serve', map_label='La Réserve Paris',
 title='La Réserve Paris Review: Paris, France | Suites With Keith',
 desc="Keith's La Réserve Paris review from his December 2026 site visit: a 40-room palace on Avenue Gabriel in a former private mansion, with in-suite check-in, a butler for every guest, a 24-hour pool and views of the Grand Palais and the Eiffel Tower.",
 street='42 Avenue Gabriel', eyebrow='Avenue Gabriel, Paris', h1='La R&eacute;serve',
 by_href='/paris.html', by_label='My Paris hotel guide',
 stand='The palace experience in a boutique setting, <i>for travelers who have done Paris before.</i>',
 facts=[('Neighborhood','Avenue Gabriel, 8th, off the Champs-&Eacute;lys&eacute;es'),('Style','Empire mansion by Jacques Garcia'),('Rooms','40 rooms and suites'),('Perfect for','Return visitors, discretion, couples')],
 body=[
  "La R&eacute;serve is how I&rsquo;d describe the palace experience in a boutique setting. It has palace status and a team of more than 200 for just 40 rooms and suites, but it feels like someone&rsquo;s very grand house, because it was one. This was the private mansion of the Duc de Morny, Napoleon III&rsquo;s half-brother, and later of Pierre Cardin, and it became a hotel in 2015.",
  "Jacques Garcia designed it in the Empire style, as a tribute to the original owner: deep reds, gilded paneling, marble fireplaces, a library lined with old books. It&rsquo;s a specific look, and the public rooms are dark and layered rather than modern. Upstairs is a different story. The rooms are bright and spacious, and every one, from the entry level up, has a bathtub, a double vanity and a separate shower.",
  "The service is the point. Check-in happens privately in your suite, not at a desk, every guest has butler service, and the soft drinks and snacks in the minibar are included. The location is quiet in a way few Paris palaces are: Avenue Gabriel is set back from the tourist corridors, near the Champs-&Eacute;lys&eacute;es, with the &Eacute;lys&eacute;e Palace for a neighbor. Suites on the avenue side look out over the Grand Palais and the Eiffel Tower.",
  "For food there&rsquo;s Le Gabriel, a three-Michelin-star dining room with just 24 seats, open weekdays only; an all-day restaurant across a run of intimate salons; a Japanese restaurant in the winter veranda, which opens into a patio in summer; and a bar with a serious tequila and spirits list. The cigar lounge and spirits library are for hotel guests only, and the hot chocolate by the fireplace is famous enough that people come in just for it.",
  "The Nescens spa focuses on longevity and anti-aging treatments, with three treatment rooms, a hammam and a 16-meter indoor pool open 24 hours a day, a gift if you&rsquo;re awake at 4 a.m. with jet lag.",
 ],
 perks=['Daily full breakfast for two per bedroom, in the restaurant or in your room','A food and drink credit, once per stay','Complimentary upgrade (if available on arrival)','Early check-in and late check-out (when available)','For 2026 stays of two nights or more: private round-trip airport or train transfers by Mercedes'],
 stood=[
  ("Five staff for every room.","More than 200 people looking after 40 rooms, and you feel it."),
  ("Check-in in your suite.","No front desk queue. You&rsquo;re taken straight upstairs."),
  ("A butler for everyone.","Not just the suites."),
  ("A pool that never closes.","Sixteen meters, open 24 hours a day."),
  ("Three Michelin stars, 24 seats.","Le Gabriel is one of the most intimate great tables in Paris."),
  ("A real house.","The Duc de Morny&rsquo;s mansion, then Pierre Cardin&rsquo;s, with the history in every room."),
 ],
 know=[
  ("Dark downstairs, bright upstairs.","The Empire salons are rich and moody. If you want light and modern everywhere, look at <a href=\"bulgari-hotel-paris.html\">Bulgari</a> or <a href=\"cheval-blanc-paris.html\">Cheval Blanc</a>."),
  ("Ask for the avenue side.","The suites facing Avenue Gabriel look over the Grand Palais and, from the top, the Eiffel Tower."),
  ("Le Gabriel is weekdays only.","Lunch and dinner Monday to Friday. With 24 seats, I book it with the room."),
  ("Need more space?","La R&eacute;serve also has ten apartments in the 16th near the Trocad&eacute;ro, one to four bedrooms, with car transfers to the hotel several times a day and full use of the pool and spa."),
  ("Pair it with Versailles.","It goes beautifully with a few nights at Airelles Ch&acirc;teau de Versailles, Le Grand Contr&ocirc;le."),
 ],
 cta="An avenue-side suite, a table at Le Gabriel, or an apartment for the family? Tell me your dates and I&rsquo;ll set it up.",
 faq=[
  ("Which room should I book at La R&eacute;serve Paris?", LADDER("With only 40 keys, the ladder is short:",[
    ("Entry rooms","From about 430 sq ft","Already big for Paris, with a tub, double vanity and separate shower."),
    ("Second-level rooms","About 485 sq ft","A little more space."),
    ("Prestige Junior Suite","About 540 sq ft","A sitting area; a good couples&rsquo; choice."),
    ("Deluxe Suite","About 645 sq ft","The entry suite; suites run up to about 1,500 sq ft, including the red Imperial Suite on the fifth floor."),
    ("Two-bedroom suite","Up to about 2,370 sq ft","Views of the Grand Palais, the Eiffel Tower and the rooftops.")],
    "Rooms connect by internal doors or a private corridor, up to three rooms together on the fifth floor.")),
  ("Does La R&eacute;serve Paris have Eiffel Tower views?","<p>Yes, from the suites on the Avenue Gabriel side, which face the Grand Palais with the Eiffel Tower beyond. The two-bedroom suite has the full panorama. Tell me early and I&rsquo;ll request the right one.</p>"),
  ("Does La R&eacute;serve Paris have a pool and spa?","<p>Yes. The Nescens spa has three treatment rooms, a hammam and a 16-meter indoor pool that&rsquo;s open 24 hours a day.</p>"),
  ("Is La R&eacute;serve Paris good for families?","<p>It&rsquo;s not primarily a family hotel, but rooms connect, up to three together, and the team arranges experiences for children and pets. For more space, the La R&eacute;serve apartments in the 16th have up to four bedrooms and full use of the hotel.</p>"),
  ("What restaurants does La R&eacute;serve Paris have?","<p>Le Gabriel, with three Michelin stars and 24 seats, open weekdays; an all-day restaurant; a Japanese restaurant in the winter veranda; a bar; and a cigar lounge for hotel guests only.</p>"),
  ("La R&eacute;serve or a bigger Paris palace?","<p>If you&rsquo;ve done Paris before and want something quieter and more discreet, La R&eacute;serve. For a scene, <a href=\"hotel-plaza-athenee-paris.html\">the Plaza Ath&eacute;n&eacute;e</a>; for the classic grand palace, <a href=\"ritz-paris.html\">the Ritz</a>.</p>"),
 ],
)
build(LR)
S='la-reserve-paris'
add_photos(S,'La R&eacute;serve Paris',[
 ('salon','The salon, dressed for Christmas',"A La R&eacute;serve Paris salon with red damask armchairs, gilded paneling, a garlanded marble fireplace and a marble bust"),
 ('facade','A private mansion on Avenue Gabriel',"The stone facade of La R&eacute;serve Paris on Avenue Gabriel, with wrought-iron balconies and a Christmas arch over the door"),
 ('entrance','The front door, under a Christmas arch',"The front door of La R&eacute;serve Paris framed by an arch of silver and gold baubles"),
 ('staircase','Looking down the spiral staircase',"Looking down the spiral staircase at La R&eacute;serve Paris, with a brass lantern hanging through its center"),
 ('suite-doorway','A suite, through to the bedroom',"Double doors open from a suite living room to the bedroom at La R&eacute;serve Paris, with lamps on either side"),
 ('suite-living','A suite living room',"A suite living room at La R&eacute;serve Paris with a black sofa, paneled cream walls and the bedroom beyond"),
 ('bedroom','A bedroom in gold damask',"A bed with black velvet cushions against gold damask walls and a hanging lantern at La R&eacute;serve Paris"),
 ('bathtub','Every room has a tub',"A silver-clad freestanding tub in a white marble bathroom at La R&eacute;serve Paris"),
 ('vanity','Marble and a backlit mirror',"A marble washbasin beneath a backlit mirror and two wall lamps at La R&eacute;serve Paris"),
 ('pool','The 16-meter pool, open around the clock',"The indoor pool at La R&eacute;serve Paris, lined with stone columns, drapes and red daybeds"),
 ('bar','The bar',"The bar at La R&eacute;serve Paris, with backlit bottle shelves between marble pilasters and a gilded frieze"),
 ('library-fireplace','Hot chocolate by the library fire',"A marble fireplace with a lit fire and a holiday garland in the library at La R&eacute;serve Paris, between walls of old books"),
 ('library','The library',"The library at La R&eacute;serve Paris, with backlit bookcases, gilded columns, green velvet seating and a coffered ceiling"),
], ['suite-doorway','pool','library-fireplace','bedroom'])
