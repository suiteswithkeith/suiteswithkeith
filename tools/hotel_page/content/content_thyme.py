import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
from build_paris_hotel import build, add_photos
import re as _re
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')
SLUG='thyme-cotswolds'
C=dict(
 slug=SLUG, name="Thyme", short="Thyme", sticky="Thyme", map_label="Thyme",
 city='Cotswolds', visit='Stayed December 2026', locality='Southrop, Gloucestershire, UK', region='cotswolds', date='2026-12-09',
 title="Thyme Review: Southrop, Cotswolds | Suites With Keith",
 desc="Keith's review of Thyme from his December 2026 stay: a family-run estate in the Cotswolds village of Southrop with 32 rooms, hand-drawn wallpapers, the new English Oak suite, a cookery school, a spa and two restaurants, the Ox Barn and The Swan.",
 street='Southrop Manor Estate, GL7 3NX', eyebrow='Southrop, Gloucestershire', h1="Thyme",
 by_href='/cotswolds.html', by_label='My Cotswolds hotel guide',
 stand='A family estate in a Cotswolds village, grown one barn at a time. <i>Less a hotel than a village within a village.</i>',
 facts=[('Setting','Southrop, a stone village near Lechlade and Burford'),('Style','Converted farm buildings, cottages and a lodge around the owners&rsquo; manor'),('Rooms','32 rooms and suites in eight categories'),('Perfect for','Couples, food lovers, groups who want a whole house')],
 body=[
  "Thyme is on the Southrop Manor estate, in a small stone village on the southern edge of the Cotswolds. The family bought the estate in 2002 and opened a cookery school and event space in 2007. The hotel came after that, because people who came for classes and events kept asking to stay. The oldest building dates to the early 1600s, and the owners still live on the estate in the manor house.",
  "There are 32 rooms across eight categories, spread through the farmhouse, the lodge, a row of garden rooms and a few cottages. What makes them is the fabric. The owner draws the wallpapers and prints by hand, and they&rsquo;re printed and sold under the estate&rsquo;s own Bertioli name. Most of the Elegant rooms are papered in them; a few, like the Divine room Fennel, aren&rsquo;t, so if you want the Bertioli look I ask for it when I book. Wild Thyme, an Elegant room, is the one people request most.",
  "The design reminded me most of Firmdale, the group behind <a href=\"/hotels/ham-yard-hotel-london.html\">Ham Yard</a> and <a href=\"/hotels/the-soho-hotel-london.html\">The Soho Hotel</a> in London: pattern on every wall, colors you wouldn&rsquo;t think to put together, and rooms that feel collected rather than decorated. If you love one, you&rsquo;ll love the other, and they pair well on a London and Cotswolds trip.",
  "Rooms are requested by feature rather than by name: a bath, a walk-in shower, twin beds, a color scheme. Tell me what matters to you and I&rsquo;ll pass it on.",
  "The estate is the reason to come. There&rsquo;s a lounge where the fire is always lit, with board games and room service on dial zero, and a spa using the Bertioli range, with treatments in its own cottage. Outside there&rsquo;s a pool and tennis courts, the Tithe Barn (the first part of the estate to open, and still its main event space) and the cookery school, with private and group classes. You&rsquo;re given maps of the estate&rsquo;s flowers and wildlife, and there&rsquo;s a walking route through the fields to the dairy farm in Eastleach, the next village. On the lawn by the lodge stands a cedar of Lebanon more than 400 years old.",
  "I had dinner at both of the estate&rsquo;s restaurants. The Ox Barn is in the converted 19th-century oxen house, and The Swan is the village pub on the green, a short walk from the hotel.",
  "For groups, two houses can be taken whole: the Farmhouse, with eight bedrooms for up to 16, and the Lodge, with seven bedrooms for up to 14.",
 ],
 extra=('<div style="margin-top:40px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">New: the English Oak suite</p>'
        '<p style="margin:0;">English Oak is Thyme&rsquo;s newest suite, and the greenest room on the estate. A four-poster is hung in a dark oak-leaf print, the walls and armchairs are covered in more of it, and there&rsquo;s a sitting room with a gilt mirror and a small kitchen. French doors open onto its own gated courtyard, with the old cedar rising over the roof. At dusk, with the lamps on inside, it&rsquo;s the prettiest corner of Thyme.</p></div>'),
 perks=['A room matched to you: bath, walk-in shower, twin beds or the Bertioli wallpaper',
        'Spa treatments, a cookery class and dinner at the Ox Barn or The Swan arranged before you arrive',
        'VIP recognition from a team I know',
        'Price available upon request'],
 band="Book through me and you get someone who has stayed on the estate and knows the team. I request the room by the features you care about, arrange the spa, a cookery class and your dinners before you arrive, and I&rsquo;m your direct line to Thyme while you&rsquo;re there.",
 stood=[
  ("Hand-drawn wallpapers.","Drawn by the owner and printed under the estate&rsquo;s Bertioli name."),
  ("The English Oak suite.","New, green from floor to canopy, with its own gated courtyard."),
  ("A fire that&rsquo;s always lit.","In the lounge, with board games and room service on dial zero."),
  ("Two restaurants.","The Ox Barn in the old oxen house, and The Swan on the village green."),
  ("A cookery school.","Where Thyme started, with private and group classes."),
  ("A 400-year-old cedar.","On the lawn by the lodge, and over the roof of English Oak."),
  ("A walk to the next village.","Estate maps lead you through the fields to the dairy farm in Eastleach."),
 ],
 know=[
  ("Over-12s only in the hotel.","Younger children stay in Old Walls, a family cottage in the village. I confirm the current age rules when I book."),
  ("Dogs are welcome in the cottages.","The Charming Cottage Suites and Old Walls take dogs."),
  ("Ask by feature, not by room.","Thyme assigns rooms by what you need, so tell me about baths, showers, beds and wallpaper."),
  ("Take the whole house.","The Farmhouse sleeps 16 and the Lodge sleeps 14, for birthdays and family gatherings."),
  ("Thyme or Estelle Manor?","Thyme is a small family village; Estelle is a big members&rsquo; estate near Oxford. My <a href=\"/cotswolds.html\">Cotswolds guide</a> has both, side by side."),
 ],
 cta="A few nights at Thyme, with English Oak, the spa and dinner at the Ox Barn? Tell me your dates and I&rsquo;ll plan it.",
 faq=[
  ("Which room should I book at Thyme?", LADDER("From the smallest up:",[
    ("Teeny Cosy","about 23 m&sup2;","In the eaves of the Farmhouse, with a walk-in shower."),
    ("Cosy","about 22 m&sup2;","In the Farmhouse or the Lodge; showers, some with a bath."),
    ("Elegant","","Most in the Bertioli prints. Wild Thyme is the most requested."),
    ("Divine","","Individually designed, each with a roll-top bath."),
    ("Garden Rooms","","Each with a small private garden and a fire pit."),
    ("Charming Cottage Suites","","The Dairy and Pear Tree: one-bedroom cottages with wood stoves. Dog friendly."),
    ("Exquisite Rooms","about 58 m&sup2;","English Rose and Cedar of Lebanon, in the Lodge, looking onto the cedar."),
    ("English Oak","","The newest suite, with a sitting room, small kitchen and private courtyard.")],
    "Tell me who&rsquo;s traveling and what matters in a room, and I&rsquo;ll match it.")),
  ("What are the restaurants at Thyme?","<p>Two: the Ox Barn, in the estate&rsquo;s converted 19th-century oxen house, and The Swan, the village pub on the green a short walk away. I had dinner at both.</p>"),
  ("Does Thyme have a spa and pool?","<p>Yes. The spa uses the estate&rsquo;s Bertioli range, with treatments in a cottage, and there&rsquo;s a pool and tennis courts on the grounds.</p>"),
  ("Can you take a cooking class at Thyme?","<p>Yes. The cookery school is where Thyme began, and it runs private and group classes. I can book one around your stay.</p>"),
  ("Is Thyme good for families?","<p>The hotel itself is for over-12s. Families with younger children stay in Old Walls, a cottage in the village, or take the whole Farmhouse or Lodge. I confirm the current rules when I book.</p>"),
  ("Can I book the whole of Thyme for a group?","<p>You can take a whole house: the Farmhouse has eight bedrooms for up to 16, and the Lodge seven for up to 14.</p>"),
  ("What is the English Oak suite?","<p>Thyme&rsquo;s newest suite: a four-poster hung in a green oak-leaf print, a sitting room and small kitchen, and French doors onto a private gated courtyard under the estate&rsquo;s old cedar.</p>"),
  ("How much does Thyme cost?","<p>Price available upon request. Tell me your dates and the room you&rsquo;d like and I&rsquo;ll send you a quote.</p>"),
 ],
)
build(C)
add_photos(SLUG,"Thyme, Southrop",[
 ('english-oak-exterior-cedar-dusk','English Oak at dusk, under the old cedar',"The English Oak suite's oak-framed French doors at dusk, lamps lit inside and a cedar rising over the slate roof"),
 ('manor-garden-facade','One of the estate&rsquo;s stone cottages, across the lawn',"An ivy-covered Cotswold stone cottage at Thyme across a green lawn with clipped topiary"),
 ('barn-arch-lantern','The arched barn doors, lit for the evening',"A Cotswold stone barn with a tall arched opening, a lantern lit above glass doors and clipped bay trees either side"),
 ('reception','Reception, in one of the farm buildings',"The stone reception building at Thyme with a wreath on the door and lanterns either side"),
 ('lounge-lamp-fireplace','The lounge, where the fire is always lit',"A lamp-lit lounge with a window seat and a fire burning in the grate"),
 ('bed-pink-floral','An Elegant room in the Bertioli prints',"A bed under a pink hand-drawn floral wallpaper with an upholstered headboard and floral cushions"),
 ('bath-pink-floral','A roll-top bath in the same print',"A grey roll-top bath in a bathroom papered in a pink floral print"),
 ('headboard-bird-print','A headboard in a red bird print',"A tall headboard covered in a red and cream bird and flower print beside a white pillow"),
 ('bed-attic-green','A room in the eaves, lamps lit',"A bed in an attic room under a sloping ceiling papered in a dark green print, lamps lit either side"),
 ('bath-under-beams','A bath under the beams',"A green roll-top bath beneath a sloping beamed ceiling and dark printed wallpaper"),
 ('attic-suite','A bright attic room',"A pale attic room under exposed beams with armchairs and a hallway beyond"),
 ('window-seat-garden','A window seat over the garden',"A window seat with floral cushions looking out over the garden through a sash window"),
 ('barn-restaurant-arch','The barn&rsquo;s arched glass doors, the bar glowing inside',"A tall arched window and glass doors in a Cotswold stone barn at Thyme, a candlelit bar visible inside behind lavender"),
 ('cottage-window-night','The Swan after dark, candles lit on the tables',"Looking in through a window of The Swan, Thyme's village pub, at night: a lamp, flowers and candlelit tables under old beams, fairy lights outside"),
 ('english-oak-bed-front','English Oak: the four-poster',"A four-poster bed hung in a dark green oak-leaf print with white bedding in the English Oak suite"),
 ('english-oak-bedroom-wide','The oak-leaf print, wall to canopy',"The English Oak bedroom with matching oak-leaf wallpaper, canopy and armchairs, lamps lit"),
 ('english-oak-sitting-room','The sitting room',"The English Oak sitting room with a gilt mirror, wall sconces and a printed armchair"),
 ('english-oak-kitchenette','A small kitchen and a gilt mirror',"A green-panelled corner of the English Oak suite with a gilt mirror, a sconce and flowers on a chair"),
 ('english-oak-courtyard','The private courtyard',"The English Oak suite's paved courtyard with oak-framed glass doors and a potted olive tree"),
 ('english-oak-gate','The gate to English Oak',"An arched wooden gate set into a clipped hedge, leading to the English Oak courtyard"),
 ('the-dairy-door','The Dairy, a cottage suite in the courtyard',"The weathered wooden door of The Dairy cottage with a wreath and a lamp beside it"),
 ('gardeners-cottage-bench','The Gardener&rsquo;s Cottage',"The stone Gardener's Cottage with a balcony, a log store and a wooden bench at the door"),
 ('cottage-door-love-in-the-mist','Every door has a name: Love in the Mist',"A wooden cottage door with a wreath and a small sign reading Love in the Mist"),
 ('barn-lounge-beams','A converted barn hung with art',"A tall converted barn with exposed timber trusses, potted trees and paintings on white walls"),
 ('restaurant-wine-wall','Dinner, by the wine wall',"A set dinner table with marble top beside a glass-fronted wall of wine bottles"),
 ('terrace-fire-pit','A fire pit on the terrace',"White wrought-iron chairs around a round fire pit on a gravel terrace beside a hedge"),
 ('cedar-tree','The cedar of Lebanon, more than 400 years old',"A huge spreading cedar of Lebanon on a lawn under a grey sky"),
], ['english-oak-bedroom-wide','attic-suite','lounge-lamp-fireplace','terrace-fire-pit'])

# compare block (builder emits the Plaza one)
BLOCK=('<section class="section" id="compare" style="scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Also in the Cotswolds</span>'
       '<h2 class="display-l">Compare Thyme</h2><p class="deck" style="margin-top:14px; max-width:52ch;">Deciding where to stay in the Cotswolds? The hotels I&rsquo;ve stayed at and toured, side by side.</p></div>'
       '<div class="swk-cmp"><a href="/hotels/estelle-manor-cotswolds.html">Estelle Manor, near Oxford<span>&rarr;</span></a><a href="/best-luxury-hotels-cotswolds.html">The Cotswolds, ranked<span>&rarr;</span></a><a href="/cotswolds-houses-for-large-groups.html">Houses for big groups<span>&rarr;</span></a><a href="/london-and-cotswolds-itinerary.html">London and the Cotswolds in a week<span>&rarr;</span></a></div>'
       '<p class="swk-cmp-all"><a href="/cotswolds.html">Every Cotswolds hotel I recommend &rarr;</a></p></div></section>')
_f=R+f'hotels/{SLUG}.html'; _s=open(_f).read()
open(_f,'w').write(_re.sub(r'<section class="section" id="compare".*?</section>',lambda m:BLOCK,_s,count=1,flags=_re.S))

# my illustrated estate map, after Where it sits
sys.path.insert(0, R+'tools/maps'); import estate; estate.insert(SLUG)
# Keith's short looping clips, after the estate map
import sys as _sys; _sys.path.insert(0, R+'tools/hotel_page'); import motion
motion.insert(R+f'hotels/{SLUG}.html', [('thyme-the-swan-lights','The Swan, lit up for Christmas'),('thyme-english-oak-canopy','The English Oak canopy bed, lamps on'),
       ('thyme-floral-bedroom','A floral bedroom in pink'),('thyme-bath-beams','A bath under the old beams')],
       'Thyme, in motion', 'A few seconds from my stay: The Swan at night, the new English Oak suite, a bedroom and a bath.', 'the-estate')
