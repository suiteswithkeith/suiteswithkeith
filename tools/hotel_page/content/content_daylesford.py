import sys; import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'
from build_paris_hotel import build, add_photos
import re as _re
LADDER=lambda intro, items, note: (f'<p>{intro}</p><ul class="hq-ladder">'+''.join(f'<li><b>{n}</b>'+(f' <span>{sz}</span>' if sz else '')+f' &middot; {t}</li>' for n,sz,t in items)+f'</ul><p class="hq-note">{note}</p>')
SLUG='daylesford-cotswolds'
PREFILL='<script>document.addEventListener("click",function(e){var a=e.target.closest("[data-swk-prefill]");if(!a)return;var t=document.getElementById("q-details");if(t){t.value=a.getAttribute("data-swk-prefill");setTimeout(function(){try{t.focus({preventScroll:true})}catch(_){}},600)}});</script>'
HOW='<div style="margin-top:40px;"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 14px;">How a Daylesford stay works</p><dl class="kv" style="margin:0;"><div class="kv-row"><dt>Arriving</dt><dd>Check-in is guaranteed from 4 pm. You drive into Daylesford Farm and follow the signs for the Farm Cottages, and someone from the team meets you in the car park and checks you in. Coming by train to Kingham, they&rsquo;ll arrange the transfer.</dd></div><div class="kv-row"><dt>Concierge</dt><dd>On WhatsApp from 7 am to 10 pm, or by phone, for dinner reservations, days out and anything in the cottage.</dd></div><div class="kv-row"><dt>Getting around</dt><dd>A Daylesford Defender takes you around the estate, to the spa or out on a tour of the Cotswolds.</dd></div><div class="kv-row"><dt>Delivered to your door</dt><dd>Groceries from the organic farm shop, canap&eacute;s and champagne, even the tableware for a dinner party, all brought to the cottage.</dd></div><div class="kv-row"><dt>When you walk in</dt><dd>Wellies by the door, logs for the fire, fresh milk in the fridge, a loaf of the farm&rsquo;s sourdough for breakfast and Bamford in the bathroom.</dd></div><div class="kv-row"><dt>The spa &amp; The Club</dt><dd>The Bamford Wellness Spa is on the farm, with a herbal steam room, crystal sauna and wellness pool. Next to it, The Club by Bamford has a gym, plunge pool, sauna and padel courts.</dd></div><div class="kv-row"><dt>Eating on the farm</dt><dd>The Trough, the farm&rsquo;s Michelin Green Star restaurant, plus wood-fired pizza at The Old Spot and afternoon tea at The Legbar.</dd></div><div class="kv-row"><dt>Things to book</dt><dd>Falconry, off-road driving around the estate, a farm tour, bakery and creamery visits, the Cookery School, floristry in the Cutting Garden, kids&rsquo; workshops for ages 3 to 8, and Ch&acirc;teau L&eacute;oube wine tastings. Private chefs and bicycles too. And dinner at The Wild Rabbit: it books up about three weeks out, so I reserve it when I book the cottage.</dd></div><div class="kv-row"><dt>What&rsquo;s on</dt><dd>A calendar of supper clubs, live music, quiz nights and craft workshops.</dd></div><div class="kv-row"><dt>The pubs</dt><dd>The Wild Rabbit in Kingham and The Fox at Lower Oddington are minutes away; The Bell in Charlbury is about 20 minutes, and The Three Horseshoes is further south in Asthall, near Burford. The Wild Rabbit&rsquo;s kitchen is closed Monday and Tuesday, with bar snacks only.</dd></div><div class="kv-row"><dt>Leaving</dt><dd>Just leave the key in the box at the cottage.</dd></div></dl></div>'
C=dict(
 slug=SLUG, name="Daylesford Stays", short="Daylesford", sticky="Daylesford", map_label="Daylesford",
 city='Cotswolds', visit='Stayed December 2026', locality='Kingham, Gloucestershire, UK', region='cotswolds', date='2026-12-09',
 title="Daylesford Stays Review: Cottages, Fowler's House and The Wild Rabbit | Suites With Keith",
 desc="Keith's review of Daylesford Stays from his December 2026 stay: 34 restored cottages and four farmhouses around Daylesford, Kingham and Oddington, hotel-style service, Fowler's House for twelve and rooms above The Wild Rabbit. His top pick in the Cotswolds.",
 street='Daylesford, near Kingham', eyebrow='Daylesford &amp; Kingham, Gloucestershire', h1="Daylesford",
 by_href='/cotswolds.html', by_label='My Cotswolds hotel guide',
 stand='Restored estate cottages, the best pubs in the Cotswolds and a team that plans around you. <i>My top pick in the Cotswolds.</i>',
 facts=[('Setting','Cottages around Daylesford, Kingham, the farm and Oddington'),('Style','Victorian estate cottages, minimal and deeply considered'),('Stays','34 cottages and four farmhouses, plus rooms above four pubs'),('Perfect for','Honeymoons, families and groups who want their own house')],
 body=[
  "Daylesford is the organic farm and food brand Lady Bamford started on her family&rsquo;s estate near Kingham, and Daylesford Stays is its collection of places to sleep: 34 cottages and four farmhouses spread across Daylesford village, Kingham, the farm and Oddington, plus rooms above its pubs, The Wild Rabbit in Kingham and the Fox at Oddington.",
  "The cottages were built for the estate&rsquo;s workers about 150 years ago, in the style of much older Cotswold buildings, and were later used as staff housing. They became holiday cottages during Covid, and Lady Bamford chose most of the furnishings herself; some of the wood and wicker came from the family&rsquo;s other estate. The result is the most quietly beautiful design I saw in the Cotswolds: honey-colored stone, old beams, linen, quilts and good art, minimal but considered down to the last detail.",
  "What makes it more than a cottage rental is the service. Before you arrive, the team books your dinners, the spa and day trips; while you&rsquo;re there, the concierge is on WhatsApp from 7 am to 10 pm, and a Daylesford Defender takes you wherever you&rsquo;re going. If you&rsquo;d rather be left alone, you can be: the hotel side is there when you want it. Housekeeping in the cottages is optional, half or full service, while the rooms above the pubs come with daily housekeeping and turndown.",
  "Every cottage stands on its own, so you get real privacy. Wisteria is the smallest, a one-bedroom with all the character of the bigger houses, and the one I&rsquo;d book for a honeymoon. Thatch Cottage in Kingham is genuinely old, with low ceilings and three bedrooms, and is one of the first to go at Christmas. Fowler&rsquo;s House is the largest, with five bedrooms for twelve; Old House next door sleeps eight more, so the two together take a group of twenty.",
  "I had lunch at The Wild Rabbit in Kingham and spent time at The Fox in Lower Oddington, which is everything a Cotswold pub should be: lanterns and greenery for Christmas, a big stone fireplace and Windsor chairs by the windows. That&rsquo;s the point of staying here. You get your own house, and some of the best pubs in the country a few minutes away.",
 ],
 extra=(PREFILL+HOW+'<div style="margin-top:40px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">Why it&rsquo;s my top pick</p>'
        '<p style="margin:0;">It feels the most genuinely Cotswolds of anywhere I stayed or toured: British-owned, set in real villages, and quietly perfect inside. You get a house of your own with hotel-level planning behind it, and for what you get, it&rsquo;s the best value of the big names in the area. Pair it with a few nights in London on the way in.</p></div>'
        '<div style="margin-top:28px; border-left:2px solid var(--brass); padding:4px 0 4px clamp(16px,3vw,24px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 8px;">Dinner at The Fox</p>'
        '<p style="margin:0;">I couldn&rsquo;t decide what to order, but the second I walked in all I could smell was the beef bourguignon, so that was that. It was outstanding (next time, I&rsquo;m getting the pizza). Even better was the service: warm and welcoming, just like at Thyme. When you say thank you, they say &ldquo;that&rsquo;s ok.&rdquo; I don&rsquo;t know why, but it warms my heart.</p></div>'),
 perks=['The right cottage matched to your group, from Wisteria to Fowler&rsquo;s House',
        'Dinners, the spa and day trips planned with the team before you arrive',
        'VIP recognition from a team I know',
        'Price available upon request'],
 band="Book through me and you get someone who has walked the cottages and knows the team. I match the cottage to your group, plan the dinners and outings with them before you arrive, and I&rsquo;m your direct line while you&rsquo;re there.",
 stood=[
  ("A house of your own.","Every cottage stands alone, so there are no shared walls."),
  ("Design that doesn&rsquo;t try too hard.","Stone, beams, linen and quilts, chosen piece by piece."),
  ("Hotel-style planning.","Dinners, spa and outings booked before you arrive, and WhatsApp while you&rsquo;re there."),
  ("The pubs.","The Wild Rabbit in Kingham and The Fox at Lower Oddington, both with rooms upstairs."),
  ("Fowler&rsquo;s House.","Five bedrooms for twelve, and twenty with Old House next door."),
  ("Wisteria for two.","The smallest cottage, and my honeymoon pick."),
 ],
 know=[
  ("Check-in from 4 pm.","Guaranteed, with the team meeting you at the Farm Cottages car park."),
  ("Two nights minimum, three is better.","Three nights lets you slow down. Christmas is a five-night package and books up early."),
  ("The Wild Rabbit is quieter early in the week.","Its kitchen is closed Monday and Tuesday, with bar snacks only. I book around it."),
  ("No air conditioning.","These are historic buildings; portable units go in during summer heat."),
  ("Housekeeping is optional in the cottages.","Choose half or full service. The pub rooms get daily housekeeping and turndown."),
  ("Accessibility is limited.","Rose Cottage is on the ground floor, and Old School House has a ground-floor bedroom."),
  ("Daylesford, Thyme or Estelle?","Daylesford is my top pick; Thyme is a family village in Southrop; Estelle is the full-service members&rsquo; estate. My <a href=\"/cotswolds.html\">Cotswolds guide</a> compares all three."),
 ],
 cta="Wisteria for two, or Fowler&rsquo;s House for the whole family? Tell me your dates and I&rsquo;ll plan it.",
 faq=[
  ("Which Daylesford cottage should I book?", LADDER("A few I&rsquo;d start with:",[
    ("Wisteria","1 bedroom","The smallest, with all the character of the larger cottages. For honeymoons."),
    ("Thatch Cottage","3 bedrooms","In Kingham, genuinely old, with low ceilings and lots of quirks."),
    ("Rose Cottage","","All on the ground floor, the most accessible."),
    ("Fowler&rsquo;s House","5 bedrooms","The largest, sleeping twelve."),
    ("Fowler&rsquo;s House + Old House","","Side by side, for groups of up to twenty.")],
    "Tell me who&rsquo;s traveling and I&rsquo;ll match the cottage.")),
  ("Is Daylesford a hotel?","<p>Not exactly. It&rsquo;s 34 self-contained cottages and four farmhouses, plus rooms above its four pubs, with a guest team that plans dinners, the spa and outings before you arrive and is on WhatsApp during your stay. You get as much or as little of that as you want.</p>"),
  ("How many nights should I stay at Daylesford?","<p>The minimum is usually two nights; I&rsquo;d do three so you&rsquo;re not rushing. Christmas is a five-night package.</p>"),
  ("Is housekeeping included at Daylesford?","<p>In the cottages it&rsquo;s optional, half or full service. The rooms above the pubs, like The Wild Rabbit, get daily housekeeping and turndown.</p>"),
  ("Can a big group stay together at Daylesford?","<p>Yes. Fowler&rsquo;s House sleeps twelve across five bedrooms, and with Old House next door you can take twenty.</p>"),
  ("Do Daylesford cottages have air conditioning?","<p>No. They&rsquo;re historic buildings, so portable units are brought in during summer heat.</p>"),
  ('How far is Daylesford from London?','<p>About 80 miles northwest of central London, so roughly two hours by car, more on a Friday afternoon. The easier way is the train: direct trains run from London Paddington to Kingham about once an hour and take around 1 hour 20 minutes, and Daylesford will meet you at Kingham, a few minutes from the farm. I can book a private driver door to door instead, or the train with the pickup waiting.</p><p style="margin-top:12px;"><a class="btn" href="#inquire" data-swk-prefill="Please arrange my transfer from London to Daylesford" data-gtag-label="faq_transfer" data-gtag-location="faq">Have Keith handle this for me</a></p>'),
  ('How far is Daylesford from Heathrow?','<p>About 70 miles, roughly an hour and a half by car without traffic. There&rsquo;s no direct train from Heathrow, so a private driver is the way to do it: they track your flight and you&rsquo;re at your cottage by the fire about 90 minutes after you clear customs.</p><p style="margin-top:12px;"><a class="btn" href="#inquire" data-swk-prefill="Please arrange my transfer from Heathrow to Daylesford" data-gtag-label="faq_transfer" data-gtag-location="faq">Have Keith handle this for me</a></p>'),
  ('What is there to do at Daylesford?','<p>More than you&rsquo;d think for a farm. The Bamford spa and The Club (gym, plunge pool, padel) are on site, and you can book falconry, off-road driving around the 2,500 acres, a farm tour, the Cookery School, floristry, a L&eacute;oube wine tasting or a private dinner at Heritage House. Kids aged 3 to 8 have their own workshops. These book up, so I arrange them before you arrive.</p><p style="margin-top:12px;"><a class="btn" href="#inquire" data-swk-prefill="Please book experiences for my Daylesford stay" data-gtag-label="faq_experiences" data-gtag-location="faq">Have Keith handle this for me</a></p>'),
  ("Where is Daylesford?","<p>Near Kingham and Stow-on-the-Wold in the north Cotswolds, with cottages in Daylesford village, Kingham, on the farm and in Oddington.</p>"),
  ("How much does Daylesford cost?","<p>Price available upon request. Tell me your dates and group and I&rsquo;ll send you a quote.</p>"),
 ],
)
build(C)
add_photos(SLUG,"Daylesford Stays",[
 ('wisteria-bedroom-beams','Wisteria&rsquo;s bedroom, lit low under the old timbers','A wide bed with linen and velvet cushions against a wool headboard, oak posts and wall lights above, a casement window to one side in a Daylesford cottage'),
 ('wisteria-sitting-room-bay','Wisteria&rsquo;s sitting room, the bay onto the garden','A linen sofa with a Wisteria cushion in a bay of arched casement windows, an Anglepoise lamp and a lantern on the stone wall'),
 ('wisteria-bedroom-arch-window','The bedroom window under a curved oak brace, a painted horse on the sill','A casement window framed by heavy curtains under a curved oak roof brace, an old painted wooden horse on the sill above a patchwork quilt'),
 ('wisteria-bath-bamford','Bamford by the bath, on a ledge of Cotswold stone','Three green Bamford bottles on a stone ledge beside a white bath, a folded Bamford towel on an old timber bench'),
 ('wisteria-kitchen','The kitchen, open shelves against the stone','A cottage kitchen lit low, open shelves of white china, an Aga, a gingham blind and a window onto a stone wall'),
 ('wisteria-hall-stairs','The hall, the kitchen glowing beyond','An oak plank door and a staircase with rough birch spindles under a woven wicker pendant, the kitchen lit beyond'),
 ('wisteria-headboard','Linen, wool and old timbers','Close on a bed of white linen and velvet cushions against a wool headboard and oak posts'),
 ('wisteria-gothic-porch','Wisteria&rsquo;s Gothic porch, a wreath on the door',"A pointed stone porch with a sage-green door and a winter wreath, Wisteria's slate name plate beside it"),
 ('village-cottage-bay-lamp','A Daylesford cottage, a lamp on in the bay','A Victorian stone cottage with a slate porch and a lit lamp in the bay window behind a bare tree and a gravel path'),
 ('cottage-roofline-rosemary','Moss on the stone tiles, rosemary under the windows','Golden ironstone walls, mossy stone-tiled roofs and Gothic bay windows above rosemary and lavender'),
 ('village-cottages-wall','The cottages behind a dry-stone wall','A row of gabled stone estate cottages behind a dry-stone wall and clipped yew hedges'),
 ('daylesford-house-defender-side','A Daylesford Land Rover outside one of the estate houses',"A bronze Land Rover Defender with Daylesford Stays livery parked in front of a gabled Cotswold stone house"),
 ('fowlers-house-porch','Fowler&rsquo;s House, the largest of the cottages',"The stone Gothic porch of Fowler's House with its name plate and clipped yews in planters"),
 ('kitchen-long-table','Dinner for twelve, set by the fire wall',"A long wooden table set for twelve under a glass lantern, a stone wall behind and a lit Christmas tree"),
 ('sitting-room-gallery-wall','The sitting room and its gallery wall',"A linen sofa beneath a gallery wall of framed prints between old timber posts"),
 ('bay-window-armchair-2','A ticking-stripe armchair in a stone bay',"A striped armchair and an Anglepoise lamp in a stone bay window looking over fields"),
 ('gothic-windows-fields','Gothic windows over the fields',"Two sash windows under carved Gothic stone arches looking out over fields and a dry-stone wall"),
 ('window-garden-terrace','From the bedroom, the garden and the fields',"Three sash windows framing a gravel terrace, clipped box balls and open fields"),
 ('twin-room-skylight','A twin room under the eaves, with old quilts',"Twin beds under a skylight and old beams with patchwork quilts and chicken prints"),
 ('daylesford-drive','The drive through the estate',"A gravel drive between dry-stone walls and tall trees on the Daylesford estate"),
 ('wild-rabbit-facade','The Wild Rabbit, Kingham',"The ivy-covered stone front of The Wild Rabbit pub in Kingham with a Union flag"),
 ('wild-rabbit-terrace-christmas','The Wild Rabbit&rsquo;s terrace, dressed for Christmas','Ironstone walls, wisteria and evergreen garlands on the terrace of The Wild Rabbit, a Union flag above and cottages across the road'),
 ('wild-rabbit-dinner','Dinner at The Wild Rabbit','Pork with squash purée and greens on a Wild Rabbit plate, a poppy-seed loaf and a pot of broccoli behind'),
 ('the-fox-dining-lanterns','The Fox at Lower Oddington, lanterns lit',"The Fox dining room with Windsor chairs, lanterns with greenery and steel windows onto the garden"),
 ('the-fox-dining-tree','Windsor chairs at The Fox, the Christmas tree outside',"Windsor chairs around round tables before tall windows and a lit Christmas tree in the garden"),
 ('the-fox-fireplace','The fire at The Fox',"A roaring fire in a stone fireplace hung with greenery and old pottery jugs"),
 ('the-fox-table-for-two','A table for two by the window at The Fox',"A round wooden table set for two by the window with green glasses and pepper mills"),
 ('the-fox-lounge-window-seats','Window seats in the lounge at The Fox',"Stone walls, beams and cushioned window seats in the lounge at The Fox"),
], ['wisteria-bedroom-beams','wisteria-sitting-room-bay','wisteria-bath-bamford','village-cottage-bay-lamp'])

BLOCK=('<section class="section" id="compare" style="scroll-margin-top:70px;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">Also in the Cotswolds</span>'
       '<h2 class="display-l">Compare Daylesford</h2><p class="deck" style="margin-top:14px; max-width:52ch;">Deciding where to stay in the Cotswolds? The places I&rsquo;ve stayed at and toured, side by side.</p></div>'
       '<div class="swk-cmp"><a href="/hotels/thyme-cotswolds.html">Thyme, in Southrop<span>&rarr;</span></a><a href="/hotels/estelle-manor-cotswolds.html">Estelle Manor, near Oxford<span>&rarr;</span></a></div>'
       '<p class="swk-cmp-all"><a href="/cotswolds.html">Every Cotswolds hotel I recommend &rarr;</a></p></div></section>')
_f=R+f'hotels/{SLUG}.html'; _s=open(_f).read()
_s=_re.sub(r'<section class="section" id="compare".*?</section>',lambda m:BLOCK,_s,count=1,flags=_re.S)
# Daylesford isn't in the Fora client portal: no portal card
_s=_s.replace('</title>','</title><meta name="swk-no-portal" content="1">',1)
open(_f,'w').write(_s)

# my illustrated estate map, after Where it sits
sys.path.insert(0, R+'tools/maps'); import estate; estate.insert(SLUG)
# one map only on Daylesford: the region map is replaced by Around Daylesford
import single as _single; _p=R+f'hotels/{SLUG}.html'; _t=_single.strip_old(open(_p).read()); open(_p,'w').write(_t)
_t=open(_p).read(); open(_p,'w').write(_t.replace(' Have Keith handle this for me"','"'))
# Short looping clips Keith shot at Daylesford, after the estate map
CLIPS=[('daylesford-lanes','The lanes on the drive in'),('daylesford-defender','A Daylesford Defender, ready to go'),
       ('daylesford-cottage-door','Home for the night'),('the-fox-fire','The fire at The Fox'),('daylesford-fire-garlands','Garlands up for Christmas')]
MOTION=('<style>.swk-motion{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(200px,1fr);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px;-webkit-overflow-scrolling:touch}'
 '@media(max-width:759px){.swk-motion{grid-auto-columns:62%}}.swk-motion figure{margin:0;scroll-snap-align:start}'
 '.swk-motion video{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;background:#e9e4d8}'
 '.swk-motion figcaption{margin-top:8px;font-size:.88rem;color:var(--ash,#6b675c)}</style>'
 '<section class="section" id="in-motion" style="padding-top:0;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">On my phone</span>'
 '<h2 class="display-l">Daylesford, in motion</h2><p class="deck" style="margin-top:14px;">A few seconds of my stay: the lanes in, the Defender, the cottage and the fires.</p></div>'
 '<div class="swk-motion">'+''.join(f'<figure><video muted loop playsinline preload="none" poster="/video/{v}-poster.jpg" data-src="/video/{v}.mp4" aria-label="{c}"></video><figcaption>{c}</figcaption></figure>' for v,c in CLIPS)+'</div></div></section>'
 '<script>(function(){var r=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;var vs=document.querySelectorAll(".swk-motion video");'
 'function go(v){if(!v.src){v.src=v.dataset.src}if(!r){var p=v.play();if(p&&p.catch)p.catch(function(){})}}'
 'if(!("IntersectionObserver" in window)){vs.forEach(go);return}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)go(e.target);else if(!e.target.paused)e.target.pause()})},{rootMargin:"200px"});vs.forEach(function(v){io.observe(v)})})();</script> ')
_t=open(_p).read()
_t=_re.sub(r'<style>\.swk-motion.*?</script> ','',_t,flags=_re.S)
_i=_t.find('id="the-estate"'); _j=_t.find('</section>',_i)+10
_t=_t[:_j]+' '+MOTION+_t[_j:]
open(_p,'w').write(_t)
