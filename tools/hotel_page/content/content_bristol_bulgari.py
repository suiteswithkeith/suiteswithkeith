import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
from build_paris_hotel import build

LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')

BULGARI=dict(
 slug='bulgari-hotel-paris', name='Bulgari Hotel Paris', short='Bulgari Paris', sticky='Bulgari Paris', map_label='Bulgari Paris',
 title='Bulgari Hotel Paris Review: Paris, France | Suites With Keith',
 desc="Keith's Bulgari Paris review from his December 2026 site visit: a 76-room private residence on Avenue George V, the best gym in Paris, Niko Romito's restaurant, and how to get a guaranteed Eiffel Tower view.",
 street='30 Avenue George V', eyebrow='Avenue George V, Paris', h1='Bulgari Hotel Paris',
 by_href='/paris.html', by_label='My Paris hotel guide',
 stand='A private residence in the Golden Triangle, <i>and one of the Paris hotels that impressed me most.</i>',
 facts=[('Neighborhood','Avenue George V, Golden Triangle, 8th'),('Style','Contemporary Italian residence'),('Rooms','76, small by design'),('Perfect for','Privacy seekers, wellness lovers, Eiffel Tower views')],
 body=[
  "Bulgari Paris doesn&rsquo;t feel like a grand Parisian hotel, and that&rsquo;s the point: it feels like a private residence. There are just 76 rooms, on Avenue George V in the chic, residential side of the Golden Triangle rather than on a tourist street, with the Eiffel Tower, Avenue Montaigne and Avenue Victor Hugo all within walking distance. Suite guests check in quietly in the lounge, and everyone else at a reception so discreet you barely notice it.",
  "It&rsquo;s more understated than <a href=\"bulgari-hotel-rome.html\">Bulgari in Rome</a>: less marble, more elegance, with French touches like Pierre Frey carpets and point de Hongrie parquet alongside marble, eucalyptus wood and silk. There&rsquo;s even a garden, rare in Paris, so rooms look out over either the avenue or the greenery.",
  "The wellness is the best I saw in Paris. The spa has the largest hotel gym in the city, with a red-light bed, an ice bath and private coaching, plus treatments from Switzerland&rsquo;s Bellefontaine and Bulgari&rsquo;s own fragrances. The bar has live music, and the Italian restaurant is by Niko Romito, the three-Michelin-star chef behind Bulgari Rome&rsquo;s kitchen.",
  "The room structure is refreshingly simple: Executive Rooms, Junior Suites and Deluxe Suites, each with or without a terrace, then the Bulgari Signature Suites and the Penthouse. Even the entry rooms are about 500 square feet, the Signature Suite I saw was about 1,400, and every room has a TOTO toilet. For ultra-VIPs there&rsquo;s a private entrance, private parking and private floor access.",
  "Eiffel Tower views are guaranteed in every Bulgari Signature Suite and the Penthouse. In the other categories you can ask for a high floor with the view, and this is where booking through me makes a real difference: I know exactly who to ask, and I message them the day before you arrive so you&rsquo;re placed on the best floor available.",
 ],
 extra=('<div style="margin-top:40px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">The Eiffel Tower, through me</p>'
        '<p style="margin:0;">Guaranteed in the Signature Suites and the Penthouse. In any other room, I contact the right person at the hotel the day before you arrive and ask for the best high floor with the view.</p></div>'),
 perks=['A double upgrade, confirmed when you book if the rooms are open (up to the Deluxe Suite Terrace)','For families: 50% off the connecting room when you book a suite (children 16 and under)','Round-trip airport transfers with two nights or more in a Junior Suite and up, plus meet and greet from the Deluxe Suite up','Unlimited access to the Bulgari Spa','A personalized welcome amenity','Complimentary breakfast daily for two guests per room','A hotel credit, once per stay','Early check-in and late check-out (when available)',
        '<b>The Eiffel Tower request, handled.</b> I ask the right person for your high-floor view the day before you arrive'],
 stood=[
  ("It feels like a home.","Seventy-six rooms, a discreet reception and check-in in the lounge for suite guests. Nothing about it feels like a big hotel."),
  ("The best gym in Paris.","The largest I saw in any Paris hotel, with a red-light bed, an ice bath and private coaching."),
  ("Guaranteed Eiffel Tower views.","Every Signature Suite and the Penthouse has one, and for other rooms I know who to ask."),
  ("Niko Romito.","The three-Michelin-star chef from Bulgari Rome runs the Italian restaurant here too."),
  ("A garden in the Golden Triangle.","Rare in Paris, and half the rooms look over it."),
  ("Privacy for VIPs.","A private entrance, private parking and private floor access for guests who need them."),
 ],
 know=[
  ("Want the Eiffel Tower? Choose your certainty.","For a guarantee, book a Signature Suite or the Penthouse. For any other room, I&rsquo;ll request a high floor with the view the day before you arrive."),
  ("Terrace or no terrace.","Every category below the Signature Suites comes in a terrace version. If you&rsquo;re coming between spring and fall, it&rsquo;s worth it."),
  ("A team that says yes when it can.","Early check-in, late checkout and upgrades are given generously when they&rsquo;re possible, and you&rsquo;ll be told honestly when they aren&rsquo;t."),
  ("Bulgari or the Plaza?","Both are in the Golden Triangle. <a href=\"hotel-plaza-athenee-paris.html\">The Plaza Ath&eacute;n&eacute;e</a> is the scene; Bulgari is the private residence."),
 ],
 cta="Signature Suite with a guaranteed Eiffel view, or a terrace room and a call the day before? Tell me your dates and I&rsquo;ll set it up.",
 faq=[
  ("Which room should I book at Bulgari Paris?", LADDER("There are only 11 categories, so it&rsquo;s simple:",[
    ("Executive Room","About 500 sq ft","Even the entry room is generous; add a terrace if you can."),
    ("Junior Suite","","More space and a sitting area, with or without a terrace."),
    ("Deluxe Suite","","A full suite, with or without a terrace."),
    ("Bulgari Signature Suites","About 1,400 sq ft","Four of them, each with a guaranteed Eiffel Tower view."),
    ("The Penthouse","","The top of the house, also with a guaranteed Eiffel view.")],
    "Want the view in a lower category? I&rsquo;ll ask for a high floor the day before you arrive.")),
  ("Does Bulgari Paris have Eiffel Tower views?","<p>Yes. They&rsquo;re guaranteed in every Bulgari Signature Suite and the Penthouse. In other categories you can request a high floor with the view; I contact the hotel the day before you arrive to secure the best one available.</p>"),
  ("Does Bulgari Paris have a spa and a gym?","<p>Yes, with the largest hotel gym I saw in Paris, a red-light bed, an ice bath and private coaching, plus treatments from Bellefontaine and Bulgari&rsquo;s own fragrances.</p>"),
  ("Is Bulgari Paris private?","<p>Very. It has 76 rooms, a discreet reception, check-in in the lounge for suite guests, and a private entrance, private parking and private floor access for VIPs.</p>"),
  ("What is the restaurant at Bulgari Paris?","<p>An Italian restaurant by Niko Romito, the three-Michelin-star chef behind Bulgari Rome&rsquo;s. The bar has live music.</p>"),
  ("Where is Bulgari Paris?","<p>On Avenue George V in the Golden Triangle, a residential, chic street within walking distance of the Eiffel Tower, Avenue Montaigne and Avenue Victor Hugo.</p>"),
 ],
)

BRISTOL=dict(
 slug='le-bristol-paris', name='Le Bristol', short='Le Bristol', sticky='Le Bristol', map_label='Le Bristol',
 title='Le Bristol Review: Paris, France | Suites With Keith',
 desc="Keith's Le Bristol Paris review from his December 2026 site visit: a historic palace with a 12,000-square-foot garden, a sixth-floor pool, a newly doubled gym and some of the best suites in Paris.",
 street='112 Rue du Faubourg Saint-Honoré', eyebrow='Faubourg Saint-Honor&eacute;, Paris', h1='Le Bristol',
 by_href='/paris.html', by_label='My Paris hotel guide',
 stand='A historic palace on the Faubourg Saint-Honor&eacute;, <i>with a real garden, a rooftop pool and some of the best suites in Paris.</i>',
 facts=[('Neighborhood','Rue du Faubourg Saint-Honor&eacute;, 8th'),('Style','Historic palace (Oetker Collection)'),('Rooms','189 rooms and suites'),('Perfect for','Families, garden lovers, suite seekers')],
 body=[
  "Le Bristol is one of the historic Paris palaces, in the same conversation as <a href=\"hotel-de-crillon-paris.html\">the Crillon</a>, and the classic counterpoint to newcomers like <a href=\"bulgari-hotel-paris.html\">Bulgari</a> and <a href=\"cheval-blanc-paris.html\">Cheval Blanc</a>. With 189 rooms it&rsquo;s the second-largest palace in Paris after the George V, but it doesn&rsquo;t feel big, largely because of what sits at its heart: a garden of about 12,000 square feet, open for lunch, dinner and tea from April to October.",
  "The wellness is better than the classic facade suggests. The spa is on the first floor, the swimming pool is up on the sixth, and the gym was recently doubled in size, with free weights, a private coaching room and reformer Pilates.",
  "The suites are where Le Bristol shines. The Eden Suite crowns the Residence wing: about 1,100 square feet inside, a 1,500-square-foot terrace and its own private spa with a jacuzzi, sauna and steam room. The Imperial Suite, recently renovated in a more modern, safari-inspired style, has a private steam room, a dining room and a kitchen, with works by George Condo and Marc Chagall and a Picasso on the walls. It connects to two junior suites to make a three-bedroom apartment, one of the best family set-ups in Paris.",
  "For Eiffel Tower views, go to the top floor: the Honeymoon Suite and Suite Paris both have them, as do two of the three corner Presidential Suites. They&rsquo;re in constant demand, so tell me early.",
 ],
 perks=['Daily full breakfast for two per bedroom','A food and drink or spa credit','Someone who has walked the suites and knows which ones see the Eiffel Tower'],
 stood=[
  ("The garden.","About 12,000 square feet in the middle of the 8th, with lunch, dinner and tea outside from April to October."),
  ("A pool on the sixth floor.","Up above the rooftops, with the spa on the first floor."),
  ("A gym that&rsquo;s now serious.","Recently doubled, with free weights, a private coaching room and reformer Pilates."),
  ("The Eden Suite.","A 1,500-square-foot terrace and a private spa with a jacuzzi, sauna and steam room."),
  ("The Imperial Suite.","Condo, Chagall and a Picasso, a private steam room and a kitchen, and it opens into a three-bedroom apartment."),
 ],
 know=[
  ("Main building or Residence wing?","The Residence wing was recently bought and refurbished, with slightly lower ceilings than the main building. If ceiling height matters, tell me."),
  ("Not every Deluxe Suite is the same size.","Most are about 1,000 square feet, but the one I saw was closer to 700 because balconies were added. I&rsquo;ll check the exact suite before you book."),
  ("Eiffel views live on the top floor.","The Honeymoon Suite, Suite Paris and two corner Presidential Suites. Book them early."),
  ("Garden season is April to October.","Lunch, dinner and tea move outside. Outside those months, enjoy the view of it from inside."),
 ],
 cta="Garden view, a top-floor Eiffel suite or the Imperial apartment for the family? Tell me your dates and I&rsquo;ll set it up.",
 faq=[
  ("What are the best suites at Le Bristol?", LADDER("The two I&rsquo;d point to are the <b>Eden Suite</b> and the <b>Imperial Suite</b>. Stepping up:",[
    ("Deluxe Suite","About 1,000 sq ft","Most are this size; a few are smaller where balconies were added, so I check the exact one."),
    ("Honeymoon Suite and Suite Paris","Top floor","Couples wanting an Eiffel Tower view."),
    ("Corner Presidential Suites","Three","Two on the top floor with Eiffel Tower views."),
    ("Imperial Suite","","A one-bedroom with a private steam room, dining room and kitchen and art by Condo, Chagall and Picasso; connects to two junior suites for three bedrooms."),
    ("Eden Suite","About 1,100 sq ft plus a 1,500 sq ft terrace","The top of the Residence wing, with a private spa: jacuzzi, sauna and steam room.")],
    "The top suites book far ahead; tell me your dates early.")),
  ("Does Le Bristol have a pool?","<p>Yes, on the sixth floor, with the spa on the first floor and a recently doubled gym with free weights, a private coaching room and reformer Pilates.</p>"),
  ("Does Le Bristol have a garden?","<p>Yes, about 12,000 square feet, one of the largest hotel gardens in Paris. It&rsquo;s open for lunch, dinner and tea from April to October.</p>"),
  ("Which rooms at Le Bristol have Eiffel Tower views?","<p>The top-floor suites: the Honeymoon Suite, Suite Paris and two of the three corner Presidential Suites.</p>"),
  ("Is Le Bristol good for families?","<p>Very. The Imperial Suite connects to two junior suites to form a three-bedroom apartment with a kitchen and dining room, and the garden and pool help with kids.</p>"),
 ],
)
build(BULGARI); build(BRISTOL)
from build_paris_hotel import add_photos
add_photos('le-bristol-paris','Le Bristol',[
 ('facade','Le Bristol at Christmas, on the Faubourg Saint-Honor&eacute;',"Le Bristol's facade dressed for Christmas, with garlands, wreaths and lights over the entrance on rue du Faubourg Saint-Honor&eacute;"),
 ('pool','The sixth-floor pool, painted like the deck of a yacht',"Le Bristol's sixth-floor indoor pool, with teak decking, rooftop windows and a mural of passengers on a sailing yacht"),
 ('imperial-living','The Imperial Suite living room, looking over the garden',"The living room of Le Bristol's Imperial Suite, with palms, leopard-print armchairs and bay windows onto the garden"),
 ('imperial-chagall','A Chagall above the bar in the Imperial Suite',"A Marc Chagall lithograph above a leaf-print bar cabinet in Le Bristol's Imperial Suite"),
 ('room-sofa','A sitting corner, with the Opera on the wall',"A herringbone sofa beneath a framed print of the Palais Garnier in a room at Le Bristol"),
 ('room','A classic room in soft blue, with a caned headboard',"A bed with a caned Louis XVI-style headboard and embroidered cushions in a blue room at Le Bristol"),
 ('room-bath','A marble bathroom, with French and American outlets',"A marble bathroom vanity at Le Bristol with a lit mirror, a Dyson hair dryer and both French and US power outlets"),
 ('suite-bedroom','A suite bedroom in silk and cane',"A bed dressed with silk cushions and a caned headboard in a suite at Le Bristol"),
 ('suite-bath','A deep marble tub in a suite bathroom',"A deep marble bathtub with toiletries lined up on the ledge in a suite bathroom at Le Bristol"),
], ['pool','imperial-living','suite-bedroom','suite-bath'])

B='Bulgari Hotel Paris'
add_photos('bulgari-hotel-paris','the Bulgari Hotel Paris',[
 ('facade','The corner of Avenue George V',"The Bulgari Hotel Paris on Avenue George V, a pale stone facade with tall dark window frames and a planted rooftop"),
 ('garden','The garden, strung with lights',"The Bulgari Hotel Paris garden in winter, trees wrapped in fairy lights behind cushioned terrace chairs"),
 ('terrace','The covered terrace at Christmas',"The covered terrace at the Bulgari Hotel Paris, with heat lamps, a lit Christmas chalet and lights in the garden trees"),
 ('restaurant',"Niko Romito's restaurant","The restaurant at the Bulgari Hotel Paris, with a terracotta ceiling, glass chandeliers, banquettes and tall plants"),
 ('pool','The pool, with its gold mosaic wall',"The indoor pool at the Bulgari Hotel Paris, a long lit basin running to a gold and green mosaic wall"),
 ('suite-living','A suite living room, terrace beyond',"A suite living room at the Bulgari Hotel Paris with low sofas, a brass dome lamp and glass doors to a terrace"),
 ('suite-lounge','Lacquer, marquetry and a bar',"A suite lounge at the Bulgari Hotel Paris with dark lacquered wood, a marquetry panel and a mirrored bar"),
 ('suite-dining','A suite dining room, under a ring chandelier',"A suite dining room at the Bulgari Hotel Paris with a marble table, a ring chandelier and a starburst wood-marquetry wall"),
 ('eiffel-view','The Eiffel Tower, past the American Cathedral',"The Eiffel Tower seen from a high room at the Bulgari Hotel Paris, beside the spire of the American Cathedral on Avenue George V"),
 ('bedroom','A bedroom in leather and dark wood',"A Bulgari Hotel Paris bedroom with a leather headboard wall, dark wood panelling and a lamp on a round side table"),
 ('bathtub','The tub, lit from behind',"A deep tub at the Bulgari Hotel Paris set in black stone, with Bulgari toiletries on a chrome rack and a backlit panel"),
], ['pool','suite-dining','eiffel-view','restaurant'])
