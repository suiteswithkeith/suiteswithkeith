#!/usr/bin/env python3
"""Booking-question pass: "how do I book it / which advisor / is it Virtuoso / does it cost more".

These are the questions people (and AI answers) ask about a hotel before they
book. Adds them to the visible FAQ and to the FAQPage JSON-LD on:
  - hotel review pages (hotels/*.html)
  - head-to-head pages (*-vs-*.html); pages with no FAQ yet get a FAQ section
    after the "Book either through me" section.

Also repairs head-to-head pages where an earlier pass wrote the Amex/Chase
question into the DOCTYPE instead of the FAQPage JSON-LD.

Program facts live in tools/booking_programs.json (hotel page slug -> v /
pp / brand / fora), taken from each hotel's Fora supplier record. A hotel
missing from that file gets no program claim at all. Firsthand wording
("stayed at", "seen in person") is only used where the page already says so.

Idempotent. Usage: python3 tools/booking_faq_pass.py [file ...]   (default: all)
"""
import glob, html as htmlmod, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROGRAMS = json.load(open(os.path.join(ROOT, 'tools', 'booking_programs.json')))
SKIP = {'napa-vs-sonoma.html', 'travel-advisor-vs-amex-fine-hotels-paris-london.html'}
# one extra line in the "which advisor" answer, where Keith has asked for it
EXTRA = {
    'airelles-palladio-venice': ' I send a lot of clients to Airelles, and they take very good care of them because of it.',
}

REPLY = 'Send me your dates and I&rsquo;ll come back to you within 24 hours, sometimes faster.'
COST_A = ('No. The rate is the same as booking direct, and there&rsquo;s no fee for a hotel booking '
          'through me. I only charge a planning fee when you want me to plan the trip around it: '
          'comparing a handful of hotels and room types, transfers, boat days and the logistics in between.')
ME = 'I&rsquo;m Keith Pence, a Virtuoso-affiliated luxury travel advisor with Fora. '
VS_STYLE = ('<style id="vs-faq-style">.vs-faq details{border-top:1px solid var(--hairline);padding:18px 0}'
            '.vs-faq details:last-child{border-bottom:1px solid var(--hairline)}'
            '.vs-faq summary{cursor:pointer;font-family:var(--display);font-size:1.344rem;list-style:none;'
            'position:relative;padding-right:28px}.vs-faq summary::-webkit-details-marker{display:none}'
            '.vs-faq summary::after{content:"+";position:absolute;right:0;top:0;color:var(--brass);'
            'font-family:var(--body)}.vs-faq details[open] summary::after{content:"\\2013"}'
            '.vs-faq details p{margin-top:12px;max-width:62ch}</style>')


def plain(h):
    return htmlmod.unescape(re.sub(r'<[^>]+>', '', h)).strip()


def mid(name):
    """Name as it reads mid-sentence."""
    return re.sub(r'^The ', 'the ', name)


def cap(name):
    return name[:1].upper() + name[1:]


def join(parts):
    return parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]


def how(p):
    """'as a Virtuoso advisor and through X' for one hotel, or ''."""
    if not p:
        return ''
    parts = []
    if p['v']:
        parts.append('as a Virtuoso advisor')
    if p['brand']:
        parts.append('through ' + p['brand'])
    if p['pp']:
        parts.append('on the Preferred Platinum rate')
    if not parts and p['fora']:
        parts.append('as a preferred partner through Fora')
    return join(parts) if parts else ''


def via(p):
    """Non-Virtuoso route for one hotel, or ''."""
    if not p:
        return ''
    if p['brand']:
        return 'through ' + p['brand']
    if p['pp']:
        return 'on the Preferred Platinum rate'
    if p['fora']:
        return 'as a preferred partner through Fora'
    return ''


# ---------- hotel pages ----------

def hotel_items(slug, name, amex_block):
    p = PROGRAMS.get(slug)
    tier = ('stayed' if 'stayed at' in amex_block else 'inside' if 'been inside' in amex_block else 'none')
    perks = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<li>(.*?)</li>', amex_block, re.S)]
    perks = [x.replace(' \u2014 ', ', ') for x in perks if not x.lower().startswith(('current offer', 'current offers'))]
    h = how(p)
    best = ('Through a travel advisor who knows the hotel, not an online booking site or a credit card portal. '
            'You pay the same rate as booking direct, and the hotel knows you&rsquo;re coming. '
            + (f'I book {name} {h}. ' if h else ''))
    lead = 'More important than any program: ' if h else 'What matters most: '
    if tier == 'stayed':
        best += (f'{lead}I&rsquo;ve stayed at {name} and I know the team there, so I can tell you which room '
                 f'is right for you and ask for it before you arrive. ')
    elif tier == 'inside':
        best += (f'{lead}I&rsquo;ve seen {name} in person and I know the team there, so I can tell you which '
                 f'room is right for you and ask for it before you arrive. ')
    else:
        best += (f'{lead}I work directly with the team at {name}, so the right room gets requested before '
                 f'you arrive and you have a direct line while you&rsquo;re there. ')
    best += REPLY

    if p and p['v']:
        same = ('Any Virtuoso' + (' or Preferred Platinum' if p['pp'] else '') + ' advisor can add the same '
                + ('breakfast and credit' if perks else 'perks') + ', so the perks aren&rsquo;t what separates us. ')
    else:
        same = 'Plenty of advisors can add the same perks, so that isn&rsquo;t what separates us. '
    if tier == 'none':
        adv = ('One who has a direct line to the hotel. ' + same
               + 'Having a person who requests the right room, sets things up before you arrive and picks up '
                 'the phone to the hotel when you need something is. ' + ME
               + f'That&rsquo;s how I handle every booking at {name}.')
    else:
        seen = (f'I&rsquo;ve stayed at {name}' if tier == 'stayed' else f'I&rsquo;ve seen {name} in person')
        adv = ('One who has actually been there. ' + same
               + 'Knowing the property and the people who run it is. ' + ME
               + f'{seen}, this review is my own, and I have a direct line to the team, so the right room gets '
                 f'requested and anything that comes up during your stay gets fixed quickly.')
    adv += EXTRA.get(slug, '')

    items = [('faq-book-best', f'What is the best way to book {name}?', best, 'first'),
             ('faq-book-advisor', f'Which travel advisor should I use to book {name}?', adv, 'last')]
    comes = ('Booking through me comes with: ' + '; '.join(perks) + '.') if perks else ''
    if p and p['v']:
        virt = f'Yes. {cap(name)} is a Virtuoso property, and I book it as a Virtuoso-affiliated advisor. '
        if p['brand']:
            virt += f'I can also book it through {p["brand"]}. '
        if p['pp']:
            virt += ('It also belongs to Preferred Hotels &amp; Resorts, so Preferred Platinum is another '
                     'way I can book it. ')
        items.append(('faq-book-virtuoso', f'Is {name} a Virtuoso hotel?', (virt + comes).strip(), 'last'))
    elif p and via(p):
        virt = (f'No, {name} isn&rsquo;t part of Virtuoso. I book it {via(p)}, which works the same way. '
                + comes)
        items.append(('faq-book-virtuoso', f'Is {name} a Virtuoso hotel?', virt.strip(), 'last'))
    items.append(('faq-book-cost', f'Does it cost more to book {name} through a travel advisor?', COST_A, 'last'))
    return items


# ---------- head-to-head pages ----------

def norm(t):
    t = unicodedata.normalize('NFKD', htmlmod.unescape(t)).encode('ascii', 'ignore').decode().lower()
    t = t.replace('&', ' and ').replace('bvlgari', 'bulgari')
    return set(re.sub(r'[^a-z0-9 ]+', ' ', t.replace("'", '')).split()) - {'the', 'hotel', 'a', 'di', 'de', 'le', 'la'}


ALIAS = {'villa deste': 'villa-d-este-lake-como', 'villa d este': 'villa-d-este-lake-como', 'kea': 'one-and-only-kea', 'jumeirah': 'il-sereno-lake-como', 'cosme': 'cosme-paros', 'parilio': 'parilio-paros',
         'par lio': 'parilio-paros', 'j k place': 'jk-place-paris'}


def _score(name, slug):
    nt = norm(name)
    lt = set(slug.split('-'))
    return len(nt & lt) / max(1, len(nt)) - 0.001 * len(lt)


def slugs_for(a, b, s):
    """Hotel-page slugs for the two short names on a head-to-head page, resolved together
    from the hotel pages the page links to."""
    out = []
    for n in (a, b):
        key = ' '.join(sorted(norm(n)))
        flat = ' '.join(re.sub(r'[^a-z0-9 ]+', ' ', unicodedata.normalize('NFKD', htmlmod.unescape(n))
                               .encode('ascii', 'ignore').decode().lower()).split())
        out.append(next((v for k, v in ALIAS.items() if k in flat), None))
    links = sorted(set(re.findall(r'href="/?hotels/([a-z0-9-]+)\.html', s)))
    best, bs = (None, None), -1
    for la in links + [None]:
        for lb in links + [None]:
            if la is not None and la == lb:
                continue
            if (out[0] and la != out[0]) or (out[1] and lb != out[1]):
                continue
            sa = 1 if out[0] else (_score(a, la) if la else 0.49)
            sb = 1 if out[1] else (_score(b, lb) if lb else 0.49)
            if la and not out[0] and sa < 0.5 or lb and not out[1] and sb < 0.5:
                continue
            if sa + sb > bs:
                best, bs = (la, lb), sa + sb
    la, lb = best
    return (out[0] or la, out[1] or lb)


def pair_names(s):
    t = s.find('class="table-wrap vs-compare')
    head = s[t:s.find('</thead>', t)] if t != -1 else ''
    names = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<th>(.*?)</th>', head)]
    names = [re.sub(r'&(?![a-z#0-9]+;)', '&amp;', n) for n in names if n]
    return names if len(names) == 2 else None


def vs_items(a, b, pa, pb, seen):
    A, B = mid(a), mid(b)
    if pa and pb and pa['v'] and pb['v']:
        if pa['pp'] and pb['pp']:
            ps = ('Both are Virtuoso hotels and both belong to Preferred Hotels &amp; Resorts, so I can book '
                  'either one as a Virtuoso advisor or on the Preferred Platinum rate. ')
        else:
            ps = 'Both are Virtuoso hotels, and I book them as a Virtuoso-affiliated advisor. '
    elif pa and pa['v']:
        ps = (f'{cap(A)} is a Virtuoso hotel, and I book {B} {via(pb)}, so the perks come with either one. '
              if via(pb) else f'{cap(A)} is a Virtuoso hotel, and I&rsquo;m a Virtuoso-affiliated advisor with Fora. ')
    elif pb and pb['v']:
        ps = (f'{cap(B)} is a Virtuoso hotel, and I book {A} {via(pa)}, so the perks come with either one. '
              if via(pa) else f'{cap(B)} is a Virtuoso hotel, and I&rsquo;m a Virtuoso-affiliated advisor with Fora. ')
    elif via(pa) and via(pb):
        ps = (f'I book both {via(pa)}. ' if via(pa) == via(pb)
              else f'I book {A} {via(pa)} and {B} {via(pb)}. ')
    else:
        ps = ''
    lead = 'More important than any program: ' if ps else 'What matters most: '
    best = (('Through a travel advisor who knows both hotels' if seen else
             'Through a travel advisor with a direct line to both hotels')
            + ', not an online booking site or a credit card portal. '
            'You pay the same rate as booking direct. ' + ps + lead
            + ('I&rsquo;ve seen both in person and I know the teams, so I can tell you which one fits your trip '
               'and which room to ask for. ' if seen else
               'I know the teams at both, so I can tell you which one fits your trip and make sure the right '
               'room is requested. ') + REPLY)
    adv = ('One who ' + ('has seen both and ' if seen else '') + 'will tell you honestly which one fits you. '
           'The perks are much the same with any good advisor, so that isn&rsquo;t the difference. ' + ME
           + ('I&rsquo;ve been to both hotels, this comparison is my own, and I know the teams at each, '
              if seen else 'I know the teams at each, ')
           + 'so the right room gets requested and the hotel knows you&rsquo;re coming.')
    return [
        ('faq-book-best', f'What is the best way to book {A} or {B}?', best, 'first'),
        ('faq-book-advisor', f'Which travel advisor should I use to book {A} or {B}?', adv, 'last'),
        ('faq-book-cost', f'Does it cost more to book {A} or {B} through a travel advisor?', COST_A, 'last'),
    ]


# ---------- JSON-LD ----------

LD_RE = re.compile(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)', re.S)


def faq_ld(s):
    for m in LD_RE.finditer(s):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get('@type') == 'FAQPage':
            return m, d
    return None, None


def put_ld(s, m, d):
    return s[:m.start(2)] + json.dumps(d, ensure_ascii=False) + s[m.end(2):]


def q_item(q, a):
    return {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}


def insert(s, items, wrap):
    done = []
    for fid, q, a, where in items:
        if f'id="{fid}"' in s:
            continue
        block = f'<details id="{fid}"><summary>{q}</summary>{wrap(a)}</details>'
        i = s.find('<details id="faq-amex-chase">')
        if where == 'first':
            s = s[:i] + block + s[i:]
        else:
            end = s.find('</section>', i)
            k = s.rfind('</details>', i, end) + len('</details>')
            s = s[:k] + block + s[k:]
        lm, d = faq_ld(s)
        if where == 'first':
            d['mainEntity'].insert(0, q_item(q, a))
        else:
            d['mainEntity'].append(q_item(q, a))
        s = put_ld(s, lm, d)
        done.append(fid)
    return s, done


def process(path):
    base = os.path.basename(path)
    if base in SKIP:
        return []
    s = open(path).read()
    orig = s
    done = []
    is_vs = '-vs-' in base

    # repair: Amex/Chase question written into the DOCTYPE
    m = re.match(r'<!DOCTYPE html(\{.*?\}\}), >', s, re.S)
    if m:
        item = json.loads(m.group(1))
        s = '<!DOCTYPE html>' + s[m.end():]
        lm, d = faq_ld(s)
        if d is not None and not any(x['name'] == item['name'] for x in d['mainEntity']):
            d['mainEntity'].insert(0, item)
            s = put_ld(s, lm, d)
        done.append('doctype')

    am = re.search(r'<details id="faq-amex-chase"><summary>(.*?)</summary>(.*?)</details>', s, re.S)
    lm, d = faq_ld(s)

    if not is_vs:
        if am and d is not None:
            nm = re.match(r'Why book (.+?) through Suites With Keith instead of Amex or Chase\?', am.group(1))
            if nm:
                cls = 'hq-a' if '<div class="hq-a">' in am.group(2) else 'body-2'
                s, dn = insert(s, hotel_items(base[:-5], nm.group(1), am.group(2)),
                               lambda a: f'<div class="{cls}"><p>{a}</p></div>')
                done += dn
    else:
        names = pair_names(s)
        if names and 'id="perks"' in s and 'id="faq-book-best"' not in s:
            sa, sb = slugs_for(names[0], names[1], s)
            seen = 'seen both hotels firsthand' in s
            items = vs_items(names[0], names[1], PROGRAMS.get(sa), PROGRAMS.get(sb), seen)
            wrap = lambda a: f'<p class="body-2">{a}</p>'
            if am and d is not None:
                s, dn = insert(s, items, wrap)
                done += dn
            elif not am and d is None and 'class="vs-faq' not in s:
                p = s.find('id="perks"')
                p1 = s.find('</section>', p) + len('</section>')
                sec = (' <section class="section"> <div class="container" style="max-width:820px;"> '
                       '<div class="sec-head reveal"> <span class="eyebrow">Before you ask</span> '
                       '<h2 class="display-l">The questions I get</h2> </div> <div class="vs-faq reveal">'
                       + ''.join(f'<details id="{fid}"><summary>{q}</summary>{wrap(a)}</details>'
                                 for fid, q, a, _ in items)
                       + '</div> </div> </section>')
                s = s[:p1] + sec + s[p1:]
                ld = {"@context": "https://schema.org", "@type": "FAQPage",
                      "mainEntity": [q_item(q, a) for _, q, a, _ in items]}
                head = s.find('</head>')
                s = (s[:head] + ('' if '.vs-faq details' in s else VS_STYLE)
                     + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False)
                     + '</script>' + s[head:])
                done += ['new-section'] + [i[0] for i in items]
            if s != orig:
                done.append(f'[{names[0]} => {sa} | {names[1]} => {sb}]')
    if s != orig:
        open(path, 'w').write(s)
    return done


if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(f'{ROOT}/hotels/*.html') + glob.glob(f'{ROOT}/*-vs-*.html'))
    for f in files:
        done = process(f)
        if done:
            print(os.path.basename(f), done)
