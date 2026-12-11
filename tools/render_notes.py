#!/usr/bin/env python3
"""Render /notes/ trip reports without node.

Content lives in tools/notes_content.py (PAGES list, markdown-lite bodies).
For each page this writes:
  notes/<slug>.html                      built page (skeleton: the Italy trip report)
  phase1/src/pages/notes/<slug>.astro    matching Astro source for the Notes layout

Usage: python3 tools/render_notes.py [slug ...]
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from notes_content import PAGES  # noqa: E402

SKELETON = 'notes/italy-luxury-hotels-trip-report.html'
CID = ' data-astro-cid-tumvicw4'
SITE = 'https://suiteswithkeith.com'
# Own form posting to the swk-subscribe worker. The beehiiv loader only renders one form per page
# and the footer already has one, so a second embed in the article stays empty.
SIGNUP_FORM = '<form data-nt-sign novalidate style="display:flex; margin:18px 0 0; max-width:460px; border:1px solid var(--ink); background:none;"><input type="email" name="email" aria-label="Email address" autocomplete="email" placeholder="Your email" required style="flex:1 1 auto; width:auto; min-width:0; margin:0; border:0; border-radius:0; box-shadow:none; background:#fff; padding:12px 14px; font:400 16px Newsreader,Georgia,serif; color:var(--ink);"><button type="submit" style="flex:0 0 auto; width:auto; margin:0; border:0; border-radius:0; background:#4A5040; color:#F2EFE6; padding:0 18px; font-family:\'Instrument Serif\',Georgia,serif; text-transform:uppercase; letter-spacing:.12em; font-size:13px; cursor:pointer;">Subscribe</button><input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute; left:-9999px; width:1px; height:1px; opacity:0;"></form><p data-nt-sign-msg aria-live="polite" style="font-size:.95rem !important; margin:10px 0 0 !important; min-height:1em; color:var(--ash) !important;"></p><script>(function(){var f=document.querySelector("form[data-nt-sign]");if(!f)return;var m=f.parentNode.querySelector("[data-nt-sign-msg]");f.addEventListener("submit",function(e){e.preventDefault();var i=f.elements.email,b=f.querySelector("button"),v=(i.value||"").trim();if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v)){m.textContent="Please enter a valid email.";i.focus();return}b.disabled=true;fetch("https://swk-subscribe.keith-pence.workers.dev",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:v,source:"notes",page:location.pathname,website:f.elements.website.value})}).then(function(r){if(!r.ok)throw new Error(r.status);f.style.display="none";m.textContent="You\\u2019re in. Thank you for reading.";try{var k="swk_nl_v1",s=JSON.parse(localStorage.getItem(k)||"{}");s.subscribed=true;localStorage.setItem(k,JSON.stringify(s))}catch(x){}}).catch(function(){b.disabled=false;m.textContent="Something went wrong. Please try again."})})})();</script>'
# Lazy-load and autoplay note videos only while on screen (same pattern as the hotel pages' in-motion rows).
VIDEO_JS = '<script>(function(){var r=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;var vs=document.querySelectorAll(".nt-duo video[data-src]");function go(v){if(!v.src){v.src=v.dataset.src}if(!r){var p=v.play();if(p&&p.catch)p.catch(function(){})}}if(!("IntersectionObserver" in window)){vs.forEach(go);return}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)go(e.target);else if(!e.target.paused)e.target.pause()})},{rootMargin:"200px"});vs.forEach(function(v){io.observe(v)})})();</script>'
OWN = {'notes/%s.html' % p['slug'] for p in PAGES}


def check_path(p):
    if p.startswith('/') and not p.startswith('//'):
        f = p.split('#')[0].lstrip('/')
        if f in OWN:
            return
        assert os.path.exists(os.path.join(ROOT, f)), 'missing: ' + p


def typo(s):
    """Curly apostrophes in text, never inside tags."""
    parts = re.split(r'(<[^>]+>)', s)
    return ''.join(p if p.startswith('<') else p.replace("'", '’') for p in parts)


def inline(s):
    def link(m):
        href = m.group(2)
        if href.startswith('h:'):
            href = '/hotels/' + href[2:] + '.html'
        check_path(href)
        return '<a href="%s">%s</a>' % (href, m.group(1))
    s = s.replace('&', '&amp;')
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*([^*\n]+?)\*(?![\w*])', r'<i>\1</i>', s)
    return typo(s)


def md(body):
    out = []
    for block in re.split(r'\n\s*\n', body.strip()):
        lines = [l.strip() for l in block.strip().split('\n')]
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>\n' + '\n'.join('<li>%s</li>' % inline(l[2:]) for l in lines) + '\n</ul>')
        elif lines[0].startswith('> '):
            out.append('<p class="nt-note">%s</p>' % inline(' '.join(lines)[2:]))
        else:
            out.append('<p>%s</p>' % inline(' '.join(lines)))
    return '\n' + '\n'.join(out)


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', html.unescape(s).lower()).strip('-')


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def build(p):
    assert '—' not in json.dumps(p, ensure_ascii=False) and '&mdash;' not in json.dumps(p), 'em dash in ' + p['slug']
    check_path(p['hero'])
    sections = []
    for s in p['sections']:
        o = {}
        if s.get('h2'):
            o['h2'] = inline(s['h2'])
            o['id'] = s.get('id') or slugify(s['h2'])
        if s.get('img'):
            check_path(s['img'])
            o.update(img=s['img'], alt=s['alt'])
            if s.get('cap'):
                o['cap'] = inline(s['cap'])
        if s.get('media'):
            o['media'] = []
            for m in s['media']:
                check_path(m['video'] if m.get('video') else m['img'])
                if m.get('poster'):
                    check_path(m['poster'])
                o['media'].append(dict(m, **({'cap': inline(m['cap'])} if m.get('cap') else {})))
        if s.get('body'):
            o['html'] = md(s['body'])
        if s.get('signup'):
            o['signup'] = True
        sections.append(o)
    props = dict(
        slug=p['slug'], seoTitle=p['seoTitle'], title=inline(p['title']), description=p['description'],
        kicker=p['kicker'], date=p['date'], dateLabel=p['dateLabel'], hero=p['hero'], heroAlt=p['heroAlt'],
        deck=inline(p['deck']), sections=sections,
        faq=[[inline(q), inline(a)] for q, a in p.get('faq', [])],
        related=[[h, inline(l)] for h, l in p.get('related', [])],
        formSubject=p['formSubject'], placeholder=p['placeholder'],
    )
    if p.get('updated'):
        props['updated'] = p['updated']
    if p.get('extraLd'):
        props['extraLd'] = p['extraLd']
    for h, _ in props['related']:
        check_path(h)
    return props


def render_html(p):
    sk = open(os.path.join(ROOT, SKELETON), encoding='utf-8').read()
    url = SITE + '/notes/' + p['slug'] + '.html'
    desc = html.escape(p['description'], quote=True)
    title = html.escape(p['seoTitle'], quote=True)
    ld = {
        '@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': plain(p['title']),
        'description': p['description'], 'datePublished': p['date'], 'dateModified': p.get('updated') or p['date'],
        'image': SITE + p['hero'],
        'author': {'@type': 'Person', 'name': 'Keith Pence', 'url': SITE + '/about.html'},
        'publisher': {'@type': 'Organization', 'name': 'Suites With Keith', 'url': SITE + '/'},
        'mainEntityOfPage': url,
    }
    lds = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False, separators=(',', ':'))
    if p['faq']:
        faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in p['faq']]}
        lds += '<script type="application/ld+json">%s</script>' % json.dumps(faq_ld, ensure_ascii=False, separators=(',', ':'))
    for x in p.get('extraLd', []):
        lds += '<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(',', ':'))

    def sub1(pat, rep, s, count=1):
        s2, n = re.subn(pat, lambda m: rep, s, count=count, flags=re.S)
        assert n >= 1, 'anchor not found: ' + pat
        return s2

    i = sk.index('<header class="hero"')
    j = sk.index('<section class="section inquire')
    head, tail = sk[:i], sk[j:]
    head = sub1(r'<title>.*?</title>', '<title>%s</title>' % title, head)
    head = sub1(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc, head)
    head = sub1(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, head)
    head = sub1(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, head)
    head = sub1(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % title, head)
    head = sub1(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % desc, head)
    head = sub1(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="%s">' % (SITE + p['hero']), head)
    head = sub1(r'<link rel="preload" as="image" href="[^"]*"', '<link rel="preload" as="image" href="%s"' % p['hero'], head)
    head = sub1(r'(<script type="application/ld\+json">.*?</script>)+', lds, head)

    b = []
    b.append('<header class="hero" style="min-height:min(70svh,640px);"%s> <img class="hero-img" src="%s" alt="%s" fetchpriority="high"%s> <div class="container"%s> <p class="eyebrow"%s>%s</p> <h1 class="display-xl" style="margin-top:18px; max-width:18ch;"%s>%s</h1> <p class="sub"%s>%s</p> <p class="nt-by"%s>By Keith Pence &middot; %s</p> </div> </header> <article class="section nt"%s> <div class="container nt-body"%s> '
             % (CID, p['hero'], html.escape(p['heroAlt'], quote=True), CID, CID, CID, p['kicker'], CID, p['title'], CID, p['deck'], CID, p['dateLabel'], CID, CID))
    for s in p['sections']:
        if s.get('h2'):
            b.append('<h2 class="nt-h2" id="%s"%s>%s</h2>' % (s['id'], CID, s['h2']))
        if s.get('img'):
            cap = '<figcaption%s>%s</figcaption>' % (CID, s['cap']) if s.get('cap') else ''
            b.append('<figure class="nt-fig"%s><img src="%s" alt="%s" loading="lazy" decoding="async"%s>%s</figure>' % (CID, s['img'], html.escape(s['alt'], quote=True), CID, cap))
        if s.get('media'):
            b.append('<div class="nt-duo%s"%s>' % (' one' if len(s['media']) == 1 else '', CID))
            for m in s['media']:
                cap = '<figcaption%s>%s</figcaption>' % (CID, m['cap']) if m.get('cap') else ''
                if m.get('video'):
                    b.append('<figure%s><video muted loop playsinline preload="none" poster="%s" data-src="%s" aria-label="%s"%s></video>%s</figure>' % (CID, m.get('poster', ''), m['video'], html.escape(m['alt'], quote=True), CID, cap))
                else:
                    b.append('<figure%s><img src="%s" alt="%s" loading="lazy" decoding="async"%s>%s</figure>' % (CID, m['img'], html.escape(m['alt'], quote=True), CID, cap))
            b.append('</div>')
        if s.get('html'):
            b.append(s['html'])
        if s.get('signup'):
            b.append('<aside class="nt-sign" id="newsletter"%s> <span class="eyebrow"%s>The Letter</span> <p class="nt-sign-h"%s>Be first to hear about soft openings and early stays.</p> <p class="nt-sign-p"%s>New openings, the rooms worth asking for, and the occasional rate I can&rsquo;t post publicly. A few times a month, from me.</p> %s </aside>' % (CID, CID, CID, CID, SIGNUP_FORM))
    if p['faq']:
        b.append(' <section class="nt-faq"%s> <h2 class="nt-h2"%s>Quick answers</h2> ' % (CID, CID))
        for q, a in p['faq']:
            b.append('<details%s><summary%s>%s</summary><p%s>%s</p></details>' % (CID, CID, q, CID, a))
        b.append(' </section>')
    if p['related']:
        links = ' · '.join('<a href="%s"%s>%s</a>' % (h, CID, l) for h, l in p['related'])
        b.append(' <p class="nt-rel"%s><b%s>Keep reading:</b> %s</p>' % (CID, CID, links))
    b.append(' </div> </article> ')
    if any(m.get('video') for x in p['sections'] for m in x.get('media', [])):
        b.append(VIDEO_JS)

    tail = sub1(r'name="_subject" value="[^"]*"', 'name="_subject" value="%s"' % html.escape(p['formSubject'], quote=True), tail)
    tail = sub1(r'name="page" value="[^"]*"', 'name="page" value="notes/%s"' % p['slug'], tail)
    tail = sub1(r'name="travel_dates" placeholder="[^"]*"', 'name="travel_dates" placeholder="%s"' % html.escape(p['placeholder'], quote=True), tail)
    out = head + ''.join(b) + tail
    assert 'italy-luxury-hotels-trip-report' not in out.replace('/notes/italy-luxury-hotels-trip-report.html"', ''), 'skeleton leak'
    return out


def render_astro(p):
    return ("---\nimport Notes from '../../layouts/Notes.astro';\n"
            "// Generated by tools/render_notes.py from tools/notes_content.py. Edit the content there and re-run.\n"
            "const p = %s;\n---\n<Notes {...p} />\n" % json.dumps(p, ensure_ascii=False, indent=1))


def main():
    want = set(sys.argv[1:])
    for raw in PAGES:
        if want and raw['slug'] not in want:
            continue
        p = build(raw)
        with open(os.path.join(ROOT, 'notes', p['slug'] + '.html'), 'w', encoding='utf-8') as f:
            f.write(render_html(p))
        with open(os.path.join(ROOT, 'phase1/src/pages/notes', p['slug'] + '.astro'), 'w', encoding='utf-8') as f:
            f.write(render_astro(p))
        print('rendered notes/%s.html' % p['slug'])


if __name__ == '__main__':
    main()
