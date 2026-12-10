import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
from build_paris_hotel import build, add_photos
import re as _re
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')
SLUG='estelle-manor-cotswolds'
FP='/images/hotels/estelle-manor-cotswolds/floorplans/'
FLOORS={'the-farriers':[('ground','Ground floor'),('first','First floor')],'bluebell-house':[('ground','Ground floor'),('first','First floor')]}
FP_CSS=('<style>.swk-plan{margin:0;background:#FBFAF6;border:1px solid rgba(131,98,41,.22);padding:clamp(12px,2.5vw,20px)}'
        '.swk-plan img{display:block;width:100%;height:auto}.swk-plan p{margin:0 0 8px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass,#836229)}'
        '.swk-plan img+p{margin-top:18px;padding-top:14px;border-top:1px solid rgba(131,98,41,.18)}</style>')
def plan(name, slug):
    fl=FLOORS.get(slug)
    if not fl:
        return f'<img src="{FP}plan-{slug}.jpg" alt="Floor plan of {name} at Estelle Manor" loading="lazy" decoding="async">'
    return ''.join(f'<p>{lab}</p><img src="{FP}plan-{slug}-{k}.jpg" alt="{lab} plan of {name} at Estelle Manor" loading="lazy" decoding="async">' for k,lab in fl)
def house(name, slug, facts, text):
    return (f'<div class="swk-house" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:clamp(18px,3vw,32px);align-items:start;padding:28px 0;border-top:1px solid var(--hairline,rgba(22,23,18,.15));">'
            f'<figure style="margin:0;"><div class="swk-plan">{plan(name, slug)}</div><figcaption style="font-size:.78rem;color:var(--ash);margin-top:8px;">Floor plan courtesy of Estelle Manor, in my colors</figcaption></figure>'
            f'<div><p class="stamp plain" style="font-weight:400;color:var(--brass);margin:0 0 8px;">{name}</p><p style="margin:0 0 12px;font-size:.92rem;color:var(--ash);">{facts}</p><p style="margin:0;">{text}</p></div></div>')
HOUSES=(FP_CSS+'<div style="margin-top:44px;"><p class="stamp plain" style="font-weight:400;color:var(--brass);margin:0 0 6px;">The cabins and private houses</p>'
 '<p style="margin:0 0 6px;">Estelle&rsquo;s cabins and houses sit on the quieter west side of the estate, a short walk from Eynsham Baths and the padel courts. The three private houses come with a butler, who stocks the pantry and books your transfers and activities before you arrive.</p>'
 + house('Woodland Cabins','woodland-cabin','2 bedrooms &middot; sleeps 4, plus 2 in cots &middot; 91 m&sup2;','Ten cabins in the trees, with a vaulted living room, a wood-burning fireplace and two en suite bedrooms. The easiest way to bring a small family.')
 + house('Hollyhock','hollyhock','3 bedrooms &middot; sleeps 6 &middot; 292 m&sup2;','The house I walked through: a pink vaulted living room under a chandelier, a long dining table by the kitchen, and three en suite bedrooms, each with a four-poster or emperor bed and a tub. One bedroom opens onto its own courtyard.')
 + house('The Farriers','the-farriers','5 bedrooms &middot; sleeps 10 &middot; 273 m&sup2;','Built for families: a double-height living room, a mustard-yellow kitchen, a shaded private garden, and the main suite on the ground floor.')
 + house('Bluebell House','bluebell-house','6 bedrooms &middot; sleeps 12 &middot; 525 m&sup2;','The largest house, with a library balcony over the living room, a playroom full of toys and games, and a private garden.')
 + '</div>')
C=dict(
 slug=SLUG, name="Estelle Manor", short="Estelle Manor", sticky="Estelle", map_label="Estelle Manor",
 city='Cotswolds', visit='Toured December 2026', locality='Eynsham, Oxfordshire, UK', region='cotswolds', date='2026-12-09',
 title="Estelle Manor Review: Rooms, Houses and Floor Plans | Suites With Keith",
 desc="Keith's review of Estelle Manor from his December 2026 visit: a members' estate near Oxford with 108 rooms, four restaurants, the Eynsham Baths spa, and private houses and cabins with floor plans.",
 street='Eynsham Park', eyebrow='Eynsham, Oxfordshire', h1="Estelle Manor",
 by_href='/cotswolds.html', by_label='My Cotswolds hotel guide',
 stand='A Grade II-listed house turned members&rsquo; estate on the edge of the Cotswolds. <i>Everything on site, and a crowd to match.</i>',
 facts=[('Setting','85 acres within 3,800 acres of parkland, west of Oxford'),('Style','A manor house plus walled-garden rooms, stables, cabins and private houses'),('Rooms','108 keys across the estate'),('Perfect for','Groups and families who want everything on site')],
 body=[
  "Estelle Manor opened in 2023 in a Grade II-listed house at Eynsham Park, just west of Oxford on the eastern edge of the Cotswolds. It&rsquo;s run as a members&rsquo; club, and that shapes everything: there are no outside day guests, only members and hotel guests, and while you stay you get the same run of the estate a member does.",
  "There are 108 keys, and only about a third are in the manor itself. The rest are spread through the walled garden, the stables, a cluster of woodland cabins and three private houses. The walled-garden rooms are the way in; the walled-garden suites add ground-floor living space. The manor rooms are the smallest and the most expensive, and they&rsquo;re for guests 13 and over.",
  "The estate is the draw. There are four restaurants: the Brasserie for all-day French-leaning classics like beef Wellington and cheese souffl&eacute;; the Billiards Room, a traditional Chinese restaurant in malachite-green velvet that&rsquo;s known for dim sum and roast duck; the Armoury, an intimate Japanese bar; and the Glasshouse in the walled garden, the most relaxed of the four and the one for families, open Friday to Monday. After 8 pm the Brasserie, the Billiards Room and the Armoury are adults only.",
  "Eynsham Baths is the spa, built around Roman bathing, and there are padel courts and a clubhouse with a gym and a shop. For families, the Nook kids&rsquo; club takes ages three to eight for up to two hours a day, and there&rsquo;s a fuller children&rsquo;s programme through the summer holidays.",
  "I toured the manor, the grounds and the private house Hollyhock. For a group, the houses are the strongest thing here: a pink vaulted living room, a long table for dinner at home and a butler to sort the rest.",
 ],
 extra=HOUSES,
 perks=['The room or house matched to your group, from a walled-garden room to Bluebell House',
        'Restaurant tables and spa time at Eynsham Baths arranged before you arrive',
        'VIP recognition through a team I know',
        'Price available upon request'],
 band="Book through me and you get someone who has walked the estate and the houses. I match the room or house to your group, line up the restaurants and the spa before you arrive, and I&rsquo;m your direct line to Estelle while you&rsquo;re there.",
 stood=[
  ("Four restaurants.","French classics, traditional Chinese, a Japanese bar and the Glasshouse."),
  ("Eynsham Baths.","A Roman-inspired spa, a short walk from the cabins and houses."),
  ("Private houses with a butler.","From three bedrooms at Hollyhock to six at Bluebell House."),
  ("Woodland cabins.","Ten two-bedroom cabins in the trees, with wood-burning fireplaces."),
  ("Members and guests only.","No outside day visitors, and guests get the run of the estate."),
  ("Built for families too.","A kids&rsquo; club for ages three to eight and a summer programme."),
 ],
 know=[
  ("The manor is for over-13s.","Families stay in the walled garden, the stables, the cabins or a house."),
  ("Adults only after 8 pm.","In the Brasserie, the Billiards Room and the Armoury. The Glasshouse is the family restaurant."),
  ("The garden suites share walls.","The walled-garden rooms and suites sit side by side, with no hedging between them. If privacy matters most, take a woodland cabin or one of the private houses."),
  ("The Glasshouse is weekends only.","Friday to Monday."),
  ("Book the restaurants early.","They&rsquo;re for members and hotel guests only, so tables go fast. I book them with the room."),
  ("Estelle, Daylesford or Thyme?","Estelle is the full-service estate; Daylesford and Thyme are quieter and more rural. My <a href=\"/cotswolds.html\">Cotswolds guide</a> has all three side by side."),
 ],
 cta="A house for the family, a table at the Billiards Room and an afternoon at Eynsham Baths? Tell me your dates and I&rsquo;ll plan it.",
 faq=[
  ("Which room should I book at Estelle Manor?", LADDER("From the way in up:",[
    ("Walled Garden rooms","","The entry point, and the most rooms of any category."),
    ("Walled Garden suites","","On the ground floor, with extra living space. They sit side by side and share walls."),
    ("Manor rooms","","In the house itself: the smallest and the most expensive, for over-13s."),
    ("Woodland Cabins","91 m&sup2;","Two bedrooms, sleeping four plus two cots."),
    ("Private houses","292 to 525 m&sup2;","Hollyhock, The Farriers and Bluebell House, sleeping 6 to 12, with a butler.")],
    "Tell me who&rsquo;s traveling and I&rsquo;ll match the room or house.")),
  ("What restaurants are at Estelle Manor?","<p>Four: the Brasserie (all day, French-leaning classics), the Billiards Room (traditional Chinese), the Armoury (Japanese) and the Glasshouse (relaxed and family-friendly, Friday to Monday).</p>"),
  ("Is Estelle Manor good for families?","<p>Yes, outside the manor. Families stay in the walled garden, stables, cabins or houses; the Nook kids&rsquo; club takes ages three to eight, there&rsquo;s a summer children&rsquo;s programme, and the Glasshouse is the family restaurant. Three restaurants are adults only after 8 pm.</p>"),
  ("Can anyone visit Estelle Manor?","<p>No. It&rsquo;s a members&rsquo; club with no outside day guests. Hotel guests get the same use of the estate as members during their stay.</p>"),
  ("What is Eynsham Baths?","<p>Estelle&rsquo;s spa, a Roman-inspired bathhouse on the west side of the estate, near the cabins and private houses.</p>"),
  ("How big are the private houses?","<p>Hollyhock has three bedrooms for six, The Farriers five bedrooms for ten, and Bluebell House six bedrooms for twelve. Each comes with a butler. The floor plans are on this page.</p>"),
  ("How far is Estelle Manor from the Cotswolds?","<p>It&rsquo;s at Eynsham, just west of Oxford, about half an hour by car from Burford and the villages of the central Cotswolds.</p>"),
  ("How much does Estelle Manor cost?","<p>Price available upon request. Tell me your dates and the room or house you&rsquo;d like and I&rsquo;ll send you a quote.</p>"),
 ],
)
build(C)
add_photos(SLUG,"Estelle Manor",[
 ('manor-house-dusk','The Manor House at dusk, every window lit',"The Jacobean-style stone facade of Estelle Manor at dusk with its windows lit"),
 ('manor-window-garden-view','From inside the manor, over the garden',"A tall bay window inside the manor looking out over the lawns"),
 ('manor-window-seat','A window seat in the manor',"A cushioned window seat in a stone-mullioned window inside the manor"),
 ('walled-garden-gate','Through the gate to the Walled Garden rooms',"An open gate in a brick wall leading to the walled garden rooms"),
 ('glasshouse-doors','The Glasshouse, the family restaurant',"The glass doors of the Glasshouse restaurant in the walled garden"),
 ('stables-archway','The stables archway, onto the parkland',"A stone archway in the stables framing the parkland beyond"),
 ('red-brick-building-wreath','A red-brick building on the estate, dressed for Christmas',"A red-brick estate building with a Christmas wreath on the door"),
 ('the-farriers-exterior','The Farriers, a five-bedroom house',"The exterior of The Farriers with shutters, dormer windows and a bicycle outside"),
 ('hollyhock-arched-door','Hollyhock, a three-bedroom house',"The lit arched glass doors of the private house Hollyhock"),
 ('hollyhock-living-room','Hollyhock&rsquo;s pink vaulted living room',"A pink vaulted living room with a chandelier and sofas in the house Hollyhock"),
 ('hollyhock-kitchen-dining','The long table by the kitchen',"A long dining table by an open kitchen in Hollyhock, a Christmas tree in the corner"),
 ('hollyhock-four-poster','A four-poster bedroom',"A four-poster bed in a Hollyhock bedroom with double doors through to the bathroom"),
 ('hollyhock-bedroom-courtyard','A bedroom that opens onto its own courtyard',"A bedroom with a four-poster bed and glass doors to a private courtyard"),
 ('hollyhock-bathroom-tub','A roll-top tub in every en suite',"A roll-top bathtub in a marble bathroom in Hollyhock"),
 ('hollyhock-vanities','Double marble vanities',"Marble double vanities with oval mirrors in a Hollyhock bathroom"),
 ('hollyhock-shower-detail','Shadows across the shower',"Bath products on a marble ledge in a walk-in shower, with sunlight and shadow"),
 ('bedroom-blue-headboard','A guest room in navy and florals',"A guest room bed with a navy headboard and a floral lamp"),
], ['manor-window-garden-view','hollyhock-living-room','hollyhock-four-poster','stables-archway'])

BLOCK=('<section class="section" id="compare" style="scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Also in the Cotswolds</span>'
       '<h2 class="display-l">Compare Estelle Manor</h2><p class="deck" style="margin-top:14px; max-width:52ch;">Deciding where to stay in the Cotswolds? The places I&rsquo;ve stayed at and toured, side by side.</p></div>'
       '<div class="swk-cmp"><a href="/hotels/daylesford-cotswolds.html">Daylesford, near Kingham<span>&rarr;</span></a><a href="/hotels/thyme-cotswolds.html">Thyme, in Southrop<span>&rarr;</span></a><a href="/daylesford-vs-estelle-manor.html">Daylesford or Estelle Manor?<span>&rarr;</span></a><a href="/best-luxury-hotels-cotswolds.html">The Cotswolds, ranked<span>&rarr;</span></a><a href="/cotswolds-houses-for-large-groups.html">Houses for big groups<span>&rarr;</span></a></div>'
       '<p class="swk-cmp-all"><a href="/cotswolds.html">Every Cotswolds hotel I recommend &rarr;</a></p></div></section>')
_f=R+f'hotels/{SLUG}.html'; _s=open(_f).read()
open(_f,'w').write(_re.sub(r'<section class="section" id="compare".*?</section>',lambda m:BLOCK,_s,count=1,flags=_re.S))

# my illustrated estate map, after Where it sits
sys.path.insert(0, R+'tools/maps'); import estate; estate.insert(SLUG)
# Keith's short looping clips, after the estate map
import sys as _sys; _sys.path.insert(0, R+'tools/hotel_page'); import motion
motion.insert(R+f'hotels/{SLUG}.html', [('estelle-manor-dusk','The Manor House at dusk'),('estelle-walled-garden-gate','Through the gate into the walled garden'),
       ('estelle-walled-garden-rooms','The walled garden rooms, lights coming on'),('estelle-glasshouse','The Glasshouse, full for lunch')],
       'Estelle Manor, in motion', 'A few seconds from my tour: the Manor House, the walled garden and the Glasshouse.', 'the-estate')
