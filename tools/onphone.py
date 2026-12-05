# Adds an "On my phone" video strip to guide pages where Keith's film was lost.
import re, sys
R = '/home/user/suiteswithkeith/'
CSS = ('<style>.swk-reel{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}'
       '.swk-reel.n1{grid-template-columns:minmax(0,340px);justify-content:center}'
       '.swk-reel.n3{grid-template-columns:repeat(3,1fr)}'
       '.swk-reel figure{margin:0}.swk-reel video{width:100%;aspect-ratio:9/16;object-fit:cover;display:block;background:#e9e5da}'
       '.swk-reel figcaption{font-family:var(--font-stamp,var(--stamp));font-size:13px;color:var(--ash);margin-top:10px;letter-spacing:.04em}'
       '.swk-reel-note{max-width:56ch;margin:14px auto 0;color:var(--ash);font-style:italic;text-align:center}'
       '@media(max-width:760px){.swk-reel,.swk-reel.n3{grid-template-columns:1fr 1fr;gap:10px}.swk-reel.n3 figure:last-child{grid-column:1/-1;max-width:50%;justify-self:center}}</style>')
PAGES = {
  'rome': ('Rome, the way I saw it', 'Unfortunately I lost my film from Rome, so these are from my phone.', [
    ('eden-rome-hero-slow', 'Hotel Eden', 'hotel-eden-rome'), ('la-minerva-rome-hero', 'La Minerva', 'orient-express-la-minerva-rome'),
    ('hotel-de-russie-rome-hero', 'Hotel de Russie', 'hotel-de-russie-rome'), ('bulgari-rome-hero', 'The Bulgari', 'bulgari-hotel-rome')]),
  'venice': ('Venice, the way I saw it', 'Unfortunately I lost my film from Venice, so this one is from my phone: arriving at Airelles Palladio by boat.', [
    ('airelles-palladio-hero', 'Airelles Palladio', 'airelles-palladio-venice')]),
  'florence': ('Florence, the way I saw it', None, [
    ('four-seasons-firenze-hero', 'Four Seasons Firenze', 'four-seasons-hotel-firenze'), ('portrait-firenze-hero', 'Portrait Firenze', 'portrait-firenze'),
    ('borgo-pignano-florence-hero', 'Borgo Pignano Florence', 'borgo-pignano-florence')]),
  'amalfi-coast': ('The coast, the way I saw it', 'Unfortunately I lost my film from the coast, so these are from my phone.', [
    ('santa-caterina-hero', 'Hotel Santa Caterina', 'hotel-santa-caterina-amalfi'), ('il-san-pietro-hero', 'Il San Pietro', 'il-san-pietro-di-positano'),
    ('le-sirenuse-hero', 'Le Sirenuse', 'le-sirenuse-positano'), ('villa-treville-hero', 'Villa Treville', 'villa-treville-positano')]),
}
for page, (h2, note, vids) in PAGES.items():
    p = R + page + '.html'; s = open(p).read()
    s = re.sub(r'<section class="section" id="on-phone".*?</section>\s*', '', s, flags=re.S)
    figs = ''.join(f'<figure><video src="/video/{v}.mp4" poster="/video/{v}-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{n}, filmed by Keith"></video>'
                   f'<figcaption><a href="/hotels/{sl}.html" style="color:inherit;">{n}</a></figcaption></figure>' for v, n, sl in vids)
    notep = f'<p class="swk-reel-note">{note}</p>' if note else ''
    sec = (f'<section class="section" id="on-phone" style="padding-top:0;"> {CSS}<div class="container"> <div class="sec-head reveal"> <span class="eyebrow">On my phone</span> '
           f'<h2 class="display-l">{h2}</h2> </div> <div class="swk-reel n{len(vids)}">{figs}</div>{notep} </div> </section> ')
    anchor = '<section class="section" id="head-to-heads"'
    assert anchor in s, page
    prev = s[:s.find(anchor)].rfind('<section')
    if 'band' in s[prev:prev+200]: sec = sec.replace(' style="padding-top:0;"', '', 1)
    s = s.replace(anchor, sec + anchor, 1)
    open(p, 'w').write(s); print('ok', page)
