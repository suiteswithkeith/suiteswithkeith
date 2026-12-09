import re, json, html, sys
import os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
sys.path.insert(0, R+'tools/maps')
import single
BASE='hotel-plaza-athenee-paris'

def kv(items):
    return ''.join(f'<div class="kv-row"><dt>{n:02d}</dt><dd><b>{b}</b> <span class="body-2">{t}</span></dd></div>' for n,(b,t) in enumerate(items,1))
def txt(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip().replace(' .','.').replace(' ;',';').replace(' ,',',').replace(' :',':')
LI='<li style="padding-left:22px; position:relative; line-height:1.5;"><span style="position:absolute; left:0; color:var(--brass);">&#10003;</span><span>{}</span></li>'

def build(c):
    s=open(R+f'hotels/{BASE}.html').read()
    s=re.sub(r'<section class="cn-carousel".*?</section>\n','',s,flags=re.S)
    s=re.sub(r'<section class="section"> <div class="container">  <div class="photos".*?</section> ','',s,flags=re.S)
    s=re.sub(r'<link rel="preload" as="image"[^>]*>','',s)
    s=re.sub(r'"image": "[^"]*", ','',s)
    def sub1(pat, rep):
        nonlocal s
        s2,n=re.subn(pat, lambda m: rep, s, count=1, flags=re.S); assert n==1, pat[:70]; s=s2
    slug=c['slug']
    s=s.replace(f'hotels/{BASE}.html', f'hotels/{slug}.html')
    sub1(r'<title>.*?</title>', f"<title>{c['title']}</title>")
    sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(c["desc"])}">')
    sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{c["title"]}">')
    sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(c["desc"])}">')
    rev={"@context":"https://schema.org","@type":"Review","name":c['title'].split(' | ')[0],
      "itemReviewed":{"@type":"Hotel","name":c['name'],"address":{"@type":"PostalAddress","streetAddress":c['street'],"addressLocality":c.get("locality","Paris, France")}},
      "author":{"@type":"Person","name":"Keith Pence","url":"https://suiteswithkeith.com/about.html"},
      "publisher":{"@type":"Organization","name":"Suites With Keith","url":"https://suiteswithkeith.com/"},
      "description":c['desc'],"datePublished":c.get("date","2026-12-04"),"dateModified":c.get("date","2026-12-04"),"url":f"https://suiteswithkeith.com/hotels/{slug}.html"}
    sub1(r'(?<=<script type="application/ld\+json" data-geo>).*?(?=</script>)', json.dumps(rev,ensure_ascii=False))
    sub1(r'<p class="cn-eyebrow">.*?</p>', f'<p class="cn-eyebrow">Review &middot; {c["eyebrow"]}</p>')
    sub1(r'<h1 class="cn-h1">.*?</h1>', f'<h1 class="cn-h1">{c["h1"]}, <i>{c.get("city","Paris")}</i></h1>')
    sub1(r'<div class="cn-byline">.*?</div>', f'<div class="cn-byline"><span>By Keith Pence &middot; {c.get("visit","Toured December 2026")}</span><a href="{c["by_href"]}">{c["by_label"]}</a></div>')
    facts=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in c['facts'])
    art=(f'<p class="cn-standfirst">{c["stand"]}</p>\n<dl class="cn-facts cn-facts-{len(c["facts"])}">{facts}</dl>\n'
         '<div class="cn-body">'+''.join(f'<p>{p}</p>' for p in c['body'])+'</div>\n'+c.get('extra','')+'\n')
    sub1(r'<p class="cn-standfirst">.*?(?=<div class="cn-perks">)', art)
    perks=('<div class="cn-perks"><div class="swk-perks" style="margin-top:40px; border:1px solid var(--brass); padding:clamp(22px,4vw,34px);"><p class="stamp plain" style="font-weight:400; color:var(--brass); margin:0 0 14px;">'
           f'Book {c["short"]} through me and you get</p><ul style="list-style:none; padding:0; margin:0; display:flex; flex-direction:column; gap:10px;">'
           + ''.join(LI.format(x) for x in c['perks']) +
           '</ul><p class="body-2" style="margin-top:16px;">Same rate as booking direct. You only get these by booking through an advisor like me.</p><p style="margin-top:18px;"><a class="btn" href="#inquire" data-gtag-label="perks_box" data-gtag-location="hotel_top">Check my dates and perks</a></p></div></div>\n')
    sub1(r'<div class="cn-perks">.*?(?=</article>)', perks)
    m=single.section(json.load(open(R+f'tools/maps/regions/out-{c.get("region","paris")}.json')), slug, c['map_label'])
    m=m.replace('id="where-it-sits" style="padding-top:0;','id="where-it-sits" style="padding-top:clamp(56px,8vw,96px);')
    i=s.find('<style>.wm-card') if '<style>.wm-card' in s else None
    a=s.find('</article>')+len('</article>'); b=s.find('<section class="section"> <div class="container"> <div class="sec-head reveal"> <span class="eyebrow">What stood out')
    assert 0<a<b; s=s[:a]+'\n'+m+' '+s[b:]
    s=re.sub(r'(The details that made the list</h2> </div> <dl class="kv reveal"> ).*?( </dl>)', lambda x: x.group(1)+kv(c['stood'])+x.group(2), s, count=1, flags=re.S)
    s=re.sub(r'(The Fine Print, From Your Advisor</h2> </div> <dl class="kv reveal"> ).*?( </dl>)', lambda x: x.group(1)+kv(c['know'])+x.group(2), s, count=1, flags=re.S)
    sub1(r'Book the Plaza Ath&eacute;n&eacute;e through me</span>', f'Book {c["short"]} through me</span>')
    sub1(r'(?<=max-width:52ch;">)Work with me and you get two things.*?(?=</p>)', c.get('band', "Book through me and you get Fora perks plus someone who has walked the property and knows the team. I personalize the stay, from the room I request to what&rsquo;s arranged before you arrive, and I&rsquo;m your direct line to them while you&rsquo;re there. Rates are identical to booking direct."))
    sub1(r'(?<=max-width:44ch;">)Classic or Art Deco.*?(?=</p>)', c['cta'])
    s=s.replace('value="Plaza Athénée Inquiry"', f'value="{c["map_label"]} Inquiry"').replace('value="Hôtel Plaza Athénée, Paris"', f'value="{c["name"]}"' if c.get("city","Paris")!="Paris" else f'value="{c["name"]}, Paris"').replace(f'value="hotels/{BASE}"', f'value="hotels/{slug}"')
    s=s.replace('data-gtag-location="sticky_mobile">Book the Plaza</a>', f'data-gtag-location="sticky_mobile">Book {c["sticky"]}</a>')
    faq=''.join(f'<details><summary>{q}</summary><div class="hq-a">{a}</div></details>' for q,a in c['faq'])
    s=re.sub(r'(<div class="hq">).*?(</div></div></section>)', lambda x: x.group(1)+faq+x.group(2), s, count=1, flags=re.S)
    ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":txt(q),"acceptedAnswer":{"@type":"Answer","text":txt(a)}} for q,a in c['faq']]}
    sub1(r'(?<=<script type="application/ld\+json" id="hq-ld">).*?(?=</script>)', json.dumps(ld,ensure_ascii=False))
    for w in ['Plaza','Montaigne','Art Deco','Dorchester','WhatsApp','Meurice']:
        n=len(re.findall(w,s))
        if n: print(slug,'leftover',w,n,[x for x in re.findall(r'.{50}'+w+'.{30}',s)][:4])
    open(R+f'hotels/{slug}.html','w').write(s)

def add_photos(slug, name, photos, grid):
    """photos: list of (file, caption, alt). grid: list of files for the 4-up grid."""
    from PIL import Image
    lm=open(R+'hotels/le-meurice-paris.html').read()
    a=lm.find('<section class="cn-carousel"'); b=lm.find('</section>',a)+len('</section>')
    car=lm[a:b]
    btns=car[car.find('<button type="button" class="cn-arw cn-prev"'):car.find('</div>\n<div class="cn-capbar">')]
    N=len(photos); figs=[]
    for i,(f,cap,alt) in enumerate(photos):
        w,h=Image.open(R+f'images/hotels/{slug}/{f}.jpg').size
        cls='cn-slide is-portrait' if h>w else 'cn-slide'
        load='fetchpriority="high" decoding="async"' if i==0 else 'loading="lazy" decoding="async"'
        figs.append(f'<figure class="{cls}" role="group" aria-roledescription="slide" aria-label="{i+1} of {N}" data-caption="{cap}"{"" if i==0 else " hidden"}><img src="/images/hotels/{slug}/{f}.jpg" alt="{alt}" width="{w}" height="{h}" {load}></figure>')
    carousel=(f'<section class="cn-carousel" aria-roledescription="carousel" aria-label="Photos of {name}">\n<div class="cn-stage">\n'+''.join(figs)+'\n'+btns+
              f'</div>\n<div class="cn-capbar"><p class="cn-caption" aria-live="polite"></p><p class="cn-counter">01 / {N:02d}</p></div>\n</section>\n')
    p=R+f'hotels/{slug}.html'; s=open(p).read()
    s=re.sub(r'<section class="cn-carousel".*?</section>\n','',s,flags=re.S)
    s=re.sub(r'<section class="section"> <div class="container">  <div class="photos".*?</section> ','',s,flags=re.S)
    s=re.sub(r'<link rel="preload" as="image"[^>]*>','',s)
    i=s.find('</div></header>\n')+len('</div></header>\n'); s=s[:i]+carousel+s[i:]
    s=s.replace('<link rel="stylesheet" href="/cn-front.css">', f'<link rel="preload" as="image" href="/images/hotels/{slug}/{photos[0][0]}.jpg" fetchpriority="high"><link rel="stylesheet" href="/cn-front.css">',1)
    P={f:(c,al) for f,c,al in photos}
    g=''.join(f'<figure><img src="/images/hotels/{slug}/{f}.jpg" alt="{P[f][1]}" width="{Image.open(R+f"images/hotels/{slug}/{f}.jpg").size[0]}" height="{Image.open(R+f"images/hotels/{slug}/{f}.jpg").size[1]}" loading="lazy" decoding="async"><figcaption>{P[f][0]}</figcaption></figure> ' for f in grid)
    grid_html=f'<section class="section"> <div class="container">  <div class="photos" style="margin-top:44px;"> {g}</div> </div> </section> '
    j=s.find('</article>')+len('</article>'); s=s[:j]+'\n'+grid_html+s[j:]
    s=s.replace('id="where-it-sits" style="padding-top:clamp(56px,8vw,96px);','id="where-it-sits" style="padding-top:0;')
    s=re.sub(r'("itemReviewed": \{"@type": "Hotel", "name": "[^"]*", )', lambda m: m.group(1)+f'"image": "https://suiteswithkeith.com/images/hotels/{slug}/{photos[0][0]}.jpg", ', s, count=1)
    open(p,'w').write(s)
