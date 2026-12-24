#!/usr/bin/env python3
"""Booking-question pass: "how do I book it / which advisor / is it Virtuoso / does it cost more".

These are the questions people (and AI answers) ask about a hotel before they
book. Adds them to the visible FAQ and to the FAQPage JSON-LD on:
  - hotel review pages (hotels/*.html)
  - head-to-head pages (*-vs-*.html)

Also repairs the head-to-head pages where an earlier pass wrote the Amex/Chase
question into the DOCTYPE instead of the FAQPage JSON-LD.

Program facts (PROGRAMS) come from the Fora supplier record for each hotel.
Only hotels listed there get a program claim; add a hotel there before running
the pass on its pages. Pages without Keith's firsthand wording are skipped.

Idempotent. Usage: python3 tools/booking_faq_pass.py file [file ...]
"""
import html as htmlmod, json, os, re, sys

# name fragment -> (virtuoso, preferred_platinum, other program Keith books it through)
PROGRAMS = {
    'Passalacqua': (True, True, None),
    'Tremezzo': (True, True, None),
    'San Pietro': (True, False, None),
    'Airelles Palladio': (True, False, None),
    'Villa d': (True, False, None),
    'Serbelloni': (True, False, None),
    'Santandrea': (True, False, None),
    'Sirenuse': (True, False, None),
    'Santa Caterina': (True, False, None),
    'Aman Venice': (True, False, None),
    'Orient Express': (True, False, None),
    'Cipriani': (True, False, None),
    'EDITION': (False, False, 'Marriott STARS'),
    'Danieli': (False, False, 'the Four Seasons Preferred Partner program'),
}
# one extra line in the "which advisor" answer, where Keith has asked for it
EXTRA = {
    'Airelles Palladio': ' I send a lot of clients to Airelles, and they take very good care of them because of it.',
}

REPLY = 'Send me your dates and I&rsquo;ll come back to you within 24 hours, sometimes faster.'
COST_A = ('No. The rate is the same as booking direct, and there&rsquo;s no fee for a hotel booking '
          'through me. I only charge a planning fee when you want me to plan the trip around it: '
          'comparing a handful of hotels and room types, transfers, boat days and the logistics in between.')


def prog(name):
    for k, v in PROGRAMS.items():
        if k in htmlmod.unescape(name):
            return v
    return None


def extra(name):
    for k, v in EXTRA.items():
        if k in htmlmod.unescape(name):
            return v
    return ''


def plain(h):
    return htmlmod.unescape(re.sub(r'<[^>]+>', '', h)).strip()


def hotel_items(name, s, amex_block):
    p = prog(name)
    if not p or not p[0]:
        return None
    if 'been inside' not in amex_block:
        return None
    pp = p[1]
    perks = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<li>(.*?)</li>', amex_block, re.S)]
    best = (f'Through a travel advisor who knows the hotel, not an online booking site or a credit card portal. '
            f'You pay the same rate as booking direct, and the hotel knows you&rsquo;re coming. '
            f'I book {name} as a Virtuoso advisor'
            + (', and because it belongs to Preferred Hotels &amp; Resorts I can book the Preferred Platinum rate too. '
               if pp else '. ')
            + f'More important than any program: I&rsquo;ve seen {name} in person and I know the team there, '
              f'so I can tell you which room is right for you and ask for it before you arrive. ' + REPLY)
    adv = (f'One who has actually been there. Any Virtuoso' + (' or Preferred Platinum' if pp else '')
           + f' advisor can add the same breakfast and credit, so the perks aren&rsquo;t what separates us. '
             f'Knowing the property and the people who run it is. I&rsquo;m Keith Pence, a Virtuoso-affiliated '
             f'luxury travel advisor with Fora. I&rsquo;ve seen {name} in person, this review is my own, and I have '
             f'a direct line to the team, so the right room gets requested and anything that comes up during '
             f'your stay gets fixed quickly.' + extra(name))
    virt = (f'Yes. {name} is a Virtuoso property, and I book it as a Virtuoso-affiliated advisor. '
            + ('It also belongs to Preferred Hotels &amp; Resorts, so Preferred Platinum is another way I can book it. '
               if pp else '')
            + ('Booking through me comes with: ' + '; '.join(perks) + '.' if perks else ''))
    return [
        ('faq-book-best', f'What is the best way to book {name}?', best, 'first'),
        ('faq-book-advisor', f'Which travel advisor should I use to book {name}?', adv, 'last'),
        ('faq-book-virtuoso', f'Is {name} a Virtuoso hotel?', virt.strip(), 'last'),
        ('faq-book-cost', f'Does it cost more to book {name} through a travel advisor?', COST_A, 'last'),
    ]


def vs_items(a, b, amex_block):
    if 'seen both hotels firsthand' not in amex_block:
        return None
    pa, pb = prog(a), prog(b)
    both_v = bool(pa and pb and pa[0] and pb[0])
    both_pp = bool(pa and pb and pa[1] and pb[1])
    if both_v and both_pp:
        ps = ('Both are Virtuoso hotels and both belong to Preferred Hotels &amp; Resorts, so I can book either one '
              'as a Virtuoso advisor or on the Preferred Platinum rate. ')
    elif both_v:
        ps = 'Both are Virtuoso hotels, and I book them as a Virtuoso-affiliated advisor. '
    elif pa and pb and pa[0] and pb[2]:
        ps = f'{a} is a Virtuoso hotel, and I book {b} through {pb[2]}, so the perks come with either one. '
    elif pa and pb and pb[0] and pa[2]:
        ps = f'{b} is a Virtuoso hotel, and I book {a} through {pa[2]}, so the perks come with either one. '
    elif pa and pa[0]:
        ps = f'{a} is a Virtuoso hotel, and I&rsquo;m a Virtuoso-affiliated advisor with Fora. '
    elif pb and pb[0]:
        ps = f'{b} is a Virtuoso hotel, and I&rsquo;m a Virtuoso-affiliated advisor with Fora. '
    else:
        ps = 'I&rsquo;m a Virtuoso-affiliated advisor with Fora. '
    best = ('Through a travel advisor who knows both hotels, not an online booking site or a credit card portal. '
            'You pay the same rate as booking direct. ' + ps
            + 'More important than any program: I&rsquo;ve seen both in person and I know the teams, so I can tell '
              'you which one fits your trip and which room to ask for. ' + REPLY)
    adv = ('One who has seen both and will tell you honestly which one fits you. The perks are much the same '
           'with any good advisor, so that isn&rsquo;t the difference. I&rsquo;m Keith Pence, a Virtuoso-affiliated '
           'luxury travel advisor with Fora. I&rsquo;ve been to both hotels, this comparison is my own, and I know '
           'the teams at each, so the right room gets requested and the hotel knows you&rsquo;re coming.'
           + extra(a) + extra(b))
    return [
        ('faq-book-best', f'What is the best way to book {a} or {b}?', best, 'first'),
        ('faq-book-advisor', f'Which travel advisor should I use to book {a} or {b}?', adv, 'last'),
        ('faq-book-cost', f'Does it cost more to book {a} or {b} through a travel advisor?', COST_A, 'last'),
    ]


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


def process(path):
    s = open(path).read()
    orig = s
    done = []
    is_vs = '-vs-' in os.path.basename(path)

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
    if not am or d is None:
        return done, s != orig and (open(path, 'w').write(s) or True)
    amex_q, amex_block = am.group(1), am.group(2)
    if is_vs:
        nm = re.match(r'Why book (.+) or (.+?) through me instead of Amex or Chase\?', amex_q)
        items = vs_items(nm.group(1), nm.group(2), amex_block) if nm else None
        wrap = lambda a: f'<p class="body-2">{a}</p>'
    else:
        nm = re.match(r'Why book (.+?) through Suites With Keith instead of Amex or Chase\?', amex_q)
        items = hotel_items(nm.group(1), s, amex_block) if nm else None
        cls = 'hq-a' if '<div class="hq-a">' in amex_block else 'body-2'
        wrap = lambda a: f'<div class="{cls}"><p>{a}</p></div>'
    if not items:
        done.append('SKIPPED (no program data or no firsthand wording)')
    else:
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
    if s != orig:
        open(path, 'w').write(s)
    return done, s != orig


if __name__ == '__main__':
    for f in sys.argv[1:]:
        done, _ = process(f)
        print(os.path.basename(f), done)
