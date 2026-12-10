"""Relationship-first layout for hotel review pages.

Replaces the plain perks box at the end of the review with a 'why book through me' box that
leads with how Keith advises on fit and his firsthand relationship with the hotel, keeps the Fora perks underneath as a
compact list, pulls in the client quote, removes the duplicate dark booking band further down,
moves the 'in motion' clip row up to sit right after the review, and (optionally) shows the
photo grids two-across on phones so screenshot-sourced galleries are shorter.

    import relationship_first as rf
    rf.apply(path, hotel='Santa Caterina', headline='Stay long enough<br>to be sad to leave.',
             pitch='Any advisor can offer perks. ...', compact_photos=True)
"""
import re

BOX_CSS = ('<style>.swk-why{margin:32px 0 40px;border:1px solid var(--brass);padding:clamp(24px,4.5vw,40px);background:rgba(255,255,255,.35)}'
           '.swk-why .who{display:flex;align-items:center;gap:14px;margin:0 0 18px}.swk-why .who img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:50% 30%}'
           '.swk-why .who p{margin:0;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass);line-height:1.6}'
           '.swk-why h3{font-family:var(--display,inherit);font-weight:400;font-size:clamp(1.6rem,4.2vw,2.1rem);line-height:1.1;margin:0 0 14px}'
           '.swk-why .pitch{margin:0;font-size:1.05rem;line-height:1.6}'
           '.swk-why .between{margin:22px 0 0}.swk-why .between>p{margin:0 0 10px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass)}'
           '.swk-why .between ul{list-style:none;padding:0;margin:0;display:grid;gap:8px 24px}@media(min-width:760px){.swk-why .between ul{grid-template-columns:1fr 1fr}}'
           '.swk-why .between li{padding-left:18px;position:relative;line-height:1.45}.swk-why .between li:before{content:"";position:absolute;left:0;top:.6em;width:7px;height:1px;background:var(--brass)}'
           '.swk-why .pitch+.pitch{margin-top:12px}'
           '.swk-why .plus{margin:24px 0 0;padding-top:18px;border-top:1px solid rgba(131,98,41,.25)}'
           '.swk-why .plus>p{margin:0 0 10px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--ash,#6b675c)}'
           '.swk-why .plus ul{list-style:none;padding:0;margin:0;display:grid;gap:6px}.swk-why .plus li{padding-left:20px;position:relative;line-height:1.45;font-size:.95rem;color:var(--ash,#6b675c)}'
           '.swk-why .plus li:before{content:"\\2713";position:absolute;left:0;color:var(--brass)}'
           '.swk-why blockquote{margin:22px 0 0;font-style:italic;line-height:1.5}.swk-why blockquote small{display:block;margin-top:6px;font-style:normal;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--ash,#6b675c)}'
           '.swk-why .cta{margin:22px 0 0}'
           'body .cn-body.cn-cont p:first-child::first-letter{float:none;font-size:inherit;line-height:inherit;padding:0;margin:0;color:inherit;font-family:inherit;font-style:inherit}</style>')
PHOTOS_CSS = '<style>@media(max-width:759px){.photos{grid-template-columns:1fr 1fr!important;gap:10px!important}.photos figcaption{font-size:12px!important;margin-top:6px!important}}</style>'


FIT = ('Most of my clients already know where they want to stay, or have it down to two or three hotels. '
       'Where I come in is telling you which one is truly right for you, based on firsthand knowledge, not AI or online research. '
       'I tour these hotels in person and have direct lines to their GMs and sales teams, because the last thing a good advisor '
       'should do is put you in the wrong hotel because it costs more or they didn&rsquo;t do the research.')


def apply(path, hotel, headline, pitch, between=(), compact_photos=True):
    s = open(path).read()
    # perks list from the existing box
    i = s.find('<div class="cn-perks">')
    assert i >= 0, 'no perks box'
    j = s.find('</article>', i)
    old = s[i:j]
    perks = re.findall(r'<li[^>]*>.*?<span>(.*?)</span></li>', old)
    # quote from the dark band, then drop the band
    q = ''
    m = re.search(r'<section class="section band on-shadow">\s*<div class="container" style="max-width:820px; text-align:center;">\s*<img src="/images/personal/keith-headshot-square.jpg".*?</section>\n?', s, re.S)
    if m:
        qm = re.search(r'<blockquote[^>]*>(.*?)</blockquote><figcaption[^>]*>(.*?)</figcaption>', m.group(0), re.S)
        if qm:
            q = f'<blockquote>{qm.group(1)}<small>{qm.group(2)}</small></blockquote>'
        s = s[:m.start()] + s[m.end():]
        i = s.find('<div class="cn-perks">'); j = s.find('</article>', i)
    lis = ''.join(f'<li>{p}</li>' for p in perks)
    box = (BOX_CSS + '<div class="cn-perks"><div class="swk-why">'
           '<div class="who"><img src="/images/personal/keith-headshot-square.jpg" alt="Keith Pence" width="320" height="320" loading="lazy" decoding="async">'
           f'<p>Book {hotel}<br>through me</p></div>'
           f'<h3>{headline}</h3><p class="pitch">{FIT}</p>' + (f'<p class="pitch">{pitch}</p>' if pitch else '')
           + (('<div class="between"><p>Then I handle everything in between</p><ul>' + ''.join(f'<li>{b}</li>' for b in between) + '</ul></div>') if between else '')
           + (f'<div class="plus"><p>Plus, through Fora</p><ul>{lis}</ul></div>' if lis else '')
           + q +
           '<p class="cta"><a class="btn" href="#inquire" data-gtag-label="why_box" data-gtag-location="hotel_top">Plan my stay with Keith</a></p>'
           '<p class="body-2" style="margin-top:12px;">Same rate as booking direct.</p></div></div>\n')
    s = s[:i] + s[j:]
    # place the box after the story's first paragraph, so it reads as part of the review rather than
    # an immediate sell (falls back to the end of the review)
    b = s.find('<div class="cn-body">')
    e = s.find('</p>', b)
    if b > -1 and e > -1 and e < s.find('</article>'):
        s = s[:e + 4] + '</div>\n' + box + '<div class="cn-body cn-cont">' + s[e + 4:]
    else:
        at = s.find('</article>'); s = s[:at] + box + s[at:]
    # move the in-motion row (with its style/script) to right after the review
    mm = re.search(r'<style>\.swk-motion.*?</script> ', s, re.S)
    if mm:
        block = mm.group(0); s = s[:mm.start()] + s[mm.end():]
        a = s.find('</article>'); k = s.find('<section', a)
        block = block.replace('id="in-motion" style="padding-top:0;"', 'id="in-motion"')
        s = s[:k] + block + s[k:]
    s = re.sub(r'<style>@media\(max-width:759px\)\{\.photos\{grid-template-columns:1fr 1fr!important.*?</style>', '', s)
    if compact_photos:
        s = s.replace('</head>', PHOTOS_CSS + '</head>', 1)
    open(path, 'w').write(s)
