"""Hotel review layout v2 (Dec 2026).

Run from the repo root:  python3 tools/hotel_page/layout_v2.py

On every hotel page (hotels/*.html) that has "The right hotel" band:
  * Details + Fine Print become two gold-bordered boxes side by side
    (replaces the light numbered lists and the older dark two-column band).
  * The band's run-on "Plus, through Fora" line becomes a check-mark perks box.
    Perks Amex FHR / Chase The Edit don't give (guaranteed upgrades or arrival
    times, VIP greeters, transfers, free nights, Keith-only extras) are bolded
    and tagged "Not with Amex or Chase".
  * The old "Fora Perks, and Someone Who Knows the Hotel" card is removed.
  * A "Why book X through Suites With Keith instead of Amex or Chase?" FAQ is
    added first in "Before you ask" and in the FAQ schema.
On comparison pages (*-vs-*.html and other root pages with perk boxes):
  * "Book X through me" lines come out of the "I've been inside both" list
    (they duplicated the boxes and stretched the two-column grid).
  * Perk boxes get the same "Not with Amex or Chase" tags and perk overrides.

Edit PERK_OVERRIDES below when a hotel's perks change, then re-run: pages
already converted only get their perks box, tags and FAQ refreshed.
"""
import glob, html, json, re

CSS_LINK = '<link rel="stylesheet" href="/hotel-layout.css">'
# How advisor-only perks are marked: 'tag' (boxed label) or 'asterisk' (* plus a footnote)
MARK_STYLE = 'asterisk'
TAG = ('<sup class="xast">*</sup>' if MARK_STYLE == 'asterisk'
       else '<span class="xtag">Not with Amex or Chase</span>')
MARK_RE = r'\s*(?:<span class="xtag">.*?</span>|<sup class="xast">\*</sup>)'
FOOTNOTE = '<p class="xnote">* Not available through Amex Fine Hotels + Resorts or Chase&rsquo;s The Edit</p>'
SEP = '' if MARK_STYLE == 'asterisk' else ' '

DC_CHECKIN = '8am check-in and 8pm check-out, guaranteed'
CANAVES_SPA = 'A &euro;50 spa credit, only when you book through me'

# hotel name pattern (matched against "Book X through me") -> list of edits
#   ('ensure', text, index)       add text at index if no item mentions check-out / the text
#   ('replace', old_regex, new)   rewrite an item
PERK_OVERRIDES = [
    (r'Le Meurice|Plaza Ath|Hotel Eden|H[oô]tel Eden|Dorchester|45 Park Lane',
     [('ensure', DC_CHECKIN, 1, r'8pm check-out|8 ?p\.?m\.? check-out')]),
    (r'Canaves',
     [('ensure', CANAVES_SPA, 99, r'50 spa credit')]),
    (r'Onero',
     [('ensure', 'A &euro;100 hotel credit', 0, r'100 hotel credit'),
      ('ensure', 'Breakfast included', 1, r'breakfast'),
      ('ensure', 'Room upgrade, subject to availability', 2, r'upgrade')]),
    (r'George V',
     [('replace', r'^Early check-in from 9 a\.m\. in any room or suite$',
       'Guaranteed early check-in from 9 a.m. in any room or suite'),
      ('replace', r'^A spending credit each stay for dining, the spa or experiences, based on your room type$',
       'The Four Seasons Experience More spending credit each stay, for dining, the spa or experiences (based on your room type)')]),
]

EXCL = re.compile(r'guarant|plane door|greeter|meet and greet|transfer|nights? free|no set check-in|only when you book through me', re.I)
LATE_ONLY = re.compile(r'^guaranteed (complimentary )?\d{1,2} ?(pm|p\.m\.) late check-?out$', re.I)


def plain(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


def exclusive(item):
    t = plain(item)
    return bool(EXCL.search(t)) and not LATE_ONLY.match(t)


def apply_overrides(name, items):
    for pat, edits in PERK_OVERRIDES:
        if not re.search(pat, name, re.I):
            continue
        for e in edits:
            if e[0] == 'ensure':
                _, text, idx, check = e
                if not any(re.search(check, plain(i), re.I) for i in items):
                    items.insert(min(idx, len(items)), text)
            elif e[0] == 'replace':
                _, old, new = e
                items = [new if re.match(old, plain(i)) else i for i in items]
    return items


def bold_lead(item):
    if '<b>' in item:
        return item
    t = item
    # "For stays of two nights or more: a private transfer" -> bold the perk, not the condition
    m = re.match(r'((?:For|In|With|On|When)\b[^:]{3,80}:\s*)(.*)$', t, re.S)
    if m:
        return m.group(1) + bold_lead(m.group(2))
    if len(plain(t)) <= 60:
        return f'<b>{t}</b>'
    cut = None
    i = t.find(' (')
    if 12 <= i <= 60:
        cut = i
    else:
        for sep in [', ', ': ', ' (']:
            i = t.find(sep)
            if i >= 12 and (cut is None or i < cut):
                cut = i
    return f'<b>{t[:cut]}</b>{t[cut:]}' if cut else f'<b>{t}</b>'


def render_perk(item):
    item = re.sub(r'</?span>', '', item).strip()
    if item.count('</b>') > item.count('<b>'):  # stray closing tag
        i = item.rfind('</b>'); item = item[:i] + item[i + 4:]
    if exclusive(item):
        return bold_lead(re.sub(r'</?b>', '', item)) + SEP + TAG, True
    return re.sub(r'</?b>', '', item), False


def add_css(s):
    if CSS_LINK in s:
        return s
    return s.replace('</head>', CSS_LINK + '</head>', 1)


# ---------------------------------------------------------------- hotel pages

def section_bounds(s, pos):
    a = s.rfind('<section', 0, pos)
    b = s.find('</section>', pos) + len('</section>')
    return a, b


def rows_from(seg):
    rows = re.findall(r'<div class="kv-row"><dt>[^<]*</dt><dd>(.*?)</dd></div>', seg, re.S)
    if not rows:
        rows = re.findall(r'<p class="hb-note">(.*?)</p>', seg, re.S)
    return [r.strip() for r in rows]


def head_from(seg):
    eb = re.search(r'<(?:span|p) class="(?:eyebrow|stamp plain)"[^>]*>(.*?)</(?:span|p)>', seg, re.S)
    h2 = re.search(r'<h2[^>]*>(.*?)</h2>', seg, re.S)
    return (eb.group(1).strip() if eb else ''), (h2.group(1).strip() if h2 else '')


def box(eb, h2, rows, take=''):
    rr = ''.join(f'<div class="hr-row"><span class="hr-n">{i + 1:02d}</span><div class="hr-t">{r}</div></div>'
                 for i, r in enumerate(rows))
    tk = f'<p class="hr-take">{take}</p>' if take else ''
    return f'<div class="hr-box reveal"><span class="eyebrow">{eb}</span><h2 class="hr-h">{h2}</h2>{rr}{tk}</div>'


def convert_layout(s):
    d = re.search(r'<h2[^>]*>\s*The details that made the list', s, re.I)
    f = re.search(r'<h2[^>]*>\s*The Fine Print', s, re.I)
    if not d or not f or 'class="section hr-dfp"' in s:
        return s, False
    da, db = section_bounds(s, d.start())
    fa, fb = section_bounds(s, f.start())
    if da == fa:  # older dark two-column band: split at the second column
        seg = s[da:db]
        cut = seg.find('<h2', seg.find('</h2>'))
        cut = seg.rfind('<div class="reveal">', 0, cut)
        dseg, fseg = seg[:cut], seg[cut:]
        take = re.search(r'<p class="hb-take">(.*?)</p>', seg, re.S)
        take = take.group(1).strip() if take else ''
        new = (f'<section class="section hr-dfp"><div class="container hr-cols">'
               f'{box(*head_from(dseg), rows_from(dseg))}{box(*head_from(fseg), rows_from(fseg), take)}</div></section>')
        return s[:da] + new + s[db:], True
    dseg, fseg = s[da:db], s[fa:fb]
    take = re.search(r'<p class="hb-take">(.*?)</p>', dseg + fseg, re.S)
    take = take.group(1).strip() if take else ''
    new = (f'<section class="section hr-dfp"><div class="container hr-cols">'
           f'{box(*head_from(dseg), rows_from(dseg))}{box(*head_from(fseg), rows_from(fseg), take)}</div></section>')
    # remove the later section first so the earlier offsets stay valid
    first, second = sorted([(da, db, new), (fa, fb, '')], key=lambda t: t[0])
    s = s[:second[0]] + second[2] + s[second[1]:]
    s = s[:first[0]] + first[2] + s[first[1]:]
    return s, True


def remove_old_card(s):
    i = s.find('class="hb-perks')
    if i < 0:
        return s, False
    a, b = section_bounds(s, i)
    return s[:a] + s[b:], True


def band_parts(s):
    m = re.search(r'<div class="swk-band(?: v2)?" ?>(.*)?</div></div>(?=</div>)', s, re.S)
    return m


def convert_band(s):
    """Returns (s, name, perks_items_rendered) ."""
    old = re.search(r'<div class="swk-band"><div>(.*?)</div></div>', s, re.S)
    v2 = re.search(r'<div class="swk-band v2"><div><div class="l">(.*?)</div>(<div class="pbox">.*?</ul>(?:<p class="xnote">.*?</p>)?</div>)</div></div>', s, re.S)
    if old:
        inner = old.group(1)
        pm = re.search(r'<p class="perks"><b>[^<]*</b>(.*?)</p>', inner, re.S)
        items = [x.strip() for x in pm.group(1).split('&middot;')] if pm else []
        left = inner.replace(pm.group(0), '') if pm else inner
        span = old.span()
    elif re.search(r'<div class="swk-band v2"><div><div class="l">(.*?)</div></div></div>', s, re.S) and not v2:
        m2 = re.search(r'<div class="swk-band v2"><div><div class="l">(.*?)</div></div></div>', s, re.S)
        left, items, span = m2.group(1), [], m2.span()
    elif v2:
        left = v2.group(1)
        items = re.findall(r'<li><span class="ck">&#10003;</span><span>(.*?)</span></li>', v2.group(2), re.S)
        items = [re.sub(MARK_RE, '', i) for i in items]
        span = v2.span()
    else:
        return s, None, []
    eb = re.search(r'<p class="eb">Book (.*?) through me</p>', left)
    name = eb.group(1) if eb else 'this hotel'
    items = apply_overrides(plain(name), items)
    rendered = [render_perk(i) for i in items]
    # left column keeps headshot, eyebrow, headline, paragraph, quote, button, note (in that order)
    if not items:
        new = f'<div class="swk-band v2"><div><div class="l">{left}</div></div></div>'
    else:
        li = ''.join(f'<li><span class="ck">&#10003;</span><span>{r}</span></li>' for r, _ in rendered)
        fn = FOOTNOTE if MARK_STYLE == 'asterisk' and any(x for _, x in rendered) else ''
        pbox = f'<div class="pbox"><p class="lab">Your perks at {name}</p><ul class="pk">{li}</ul>{fn}</div>'
        new = f'<div class="swk-band v2"><div><div class="l">{left}</div>{pbox}</div></div>'
    return s[:span[0]] + new + s[span[1]:], name, rendered


# Hotels where Keith wants his standing with the group spelled out (his wording, Dec 2026).
VIP_PHRASE = {
    'Airelles Palladio Venice': ('I&rsquo;ve been inside Airelles Palladio Venice myself, and I book a lot of guests '
                                 'into Airelles, so the team looks after my clients as VIPs. '),
}


def visit_phrase(s, name):
    m = re.search(r'By Keith Pence\s*&middot;\s*([A-Za-z-]+)', s)
    w = (m.group(1).lower() if m else '')
    if name in VIP_PHRASE:
        return VIP_PHRASE[name]
    if w.startswith('stayed'):
        return f'I&rsquo;ve stayed at {name} myself. '
    if w in ('toured', 'visited', 'hard-hat'):
        return f'I&rsquo;ve been inside {name} myself. '
    return ''


FAQ_ID = 'faq-amex-chase'


def faq(s, name, rendered):
    q = f'Why book {name} through Suites With Keith instead of Amex or Chase?'
    excl = [r for r, x in rendered if x]
    strip_tag = lambda r: re.sub(MARK_RE, '', r)
    std = ('Amex Fine Hotels + Resorts and Chase&rsquo;s The Edit typically include breakfast for two, '
           'a property credit, and an upgrade or early check-in only if one is available when you arrive.')
    if excl:
        a = (f'<p>Because some of what you get at {name} through me isn&rsquo;t offered through Amex Fine Hotels + Resorts '
             f'or Chase&rsquo;s The Edit at all. Book through me and you get:</p><ul>'
             + ''.join(f'<li>{strip_tag(r)}</li>' for r in excl) + '</ul>'
             f'<p>For comparison, {std}</p>')
    elif rendered:
        a = (f'<p>On paper the perks are similar. {std} Through me at {name} you get:</p><ul>'
             + ''.join(f'<li>{r}</li>' for r, _ in rendered) + '</ul>')
    else:
        a = f'<p>{std}</p>'
    a += (f'<p>The real difference is having a person. {visit_phrase(s, name)}I request the right room for you, '
          'arrange what&rsquo;s waiting before you arrive, and I&rsquo;m your direct line to the hotel while you&rsquo;re there. '
          'You pay the same rate as booking direct, and you don&rsquo;t need a premium card to get any of it.</p>')
    det = f'<details id="{FAQ_ID}"><summary>{q}</summary><div class="hq-a">{a}</div></details>'
    # html
    s = re.sub(rf'<details id="{FAQ_ID}">.*?</details>', '', s, flags=re.S)
    if '<div class="hq">' in s:
        s = s.replace('<div class="hq">', '<div class="hq">' + det, 1)
    elif '<details><summary>' in s:  # older FAQ format (Venice / Amalfi pages)
        det = f'<details id="{FAQ_ID}"><summary>{q}</summary><div class="body-2">{a}</div></details>'
        s = s.replace('<details><summary>', det + '<details><summary>', 1)
    else:
        return s, False
    # schema
    m = re.search(r'(<script type="application/ld\+json" id="hq-ld">)(.*?)(</script>)', s, re.S)
    if not m:
        m = re.search(r'(<script type="application/ld\+json"[^>]*>)(\{[^<]*?"FAQPage".*?)(</script>)', s, re.S)
    if m:
        data = json.loads(m.group(2))
        data['mainEntity'] = [e for e in data.get('mainEntity', []) if 'Amex or Chase' not in e.get('name', '')]
        data['mainEntity'].insert(0, {'@type': 'Question', 'name': plain(q),
                                      'acceptedAnswer': {'@type': 'Answer', 'text': plain(a.replace('</li>', '; ').replace('</p>', ' '))}})
        s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]
    return s, True


def hotel_pages(report):
    for f in sorted(glob.glob('hotels/*.html')):
        s = open(f).read()
        if 'class="swk-band' not in s:
            report['skipped_no_band'].append(f)
            continue
        o = s
        s, name, rendered = convert_band(s)
        s, laid = convert_layout(s)
        if not laid and 'hr-dfp' not in s:
            report['layout_skipped'].append(f)
        s, removed = remove_old_card(s)
        if removed:
            report['old_card_removed'].append(f)
        s, faq_ok = faq(s, name, rendered)
        if not faq_ok:
            report['no_faq'].append(f)
        s = add_css(s)
        if s != o:
            open(f, 'w').write(s)
            report['changed'].append(f)


# ----------------------------------------------------------- comparison pages

def comparison_pages(report):
    for f in sorted(glob.glob('*.html')):
        s = open(f).read()
        o = s
        # 1. "I've been inside both" list: drop the "Book X through me:" lines
        m = re.search(r'<ul class="mt-creds[^"]*">(.*?)</ul>', s, re.S)
        if m:
            lis = re.findall(r'<li>.*?</li>', m.group(1), re.S)
            keep = [l for l in lis if 'through me:</b>' not in l]
            if len(keep) != len(lis):
                s = s[:m.start(1)] + ''.join(keep) + s[m.end(1):]
                report['creds_fixed'].append(f)
        # 2. perk boxes
        def fix_box(bm):
            label, ul_open, body = bm.group(1), bm.group(2), bm.group(3)
            name = plain(label)[5:-11]  # strip "Book " / " through me"
            lis = re.findall(r'<li[^>]*>(.*?)</li>', body, re.S)
            li_open = re.search(r'<li[^>]*>', body).group(0) if lis else '<li>'
            items = [re.sub(r'^<span style="position:absolute[^>]*>&#10003;</span>', '', x) for x in lis]
            items = [re.sub(MARK_RE, '', x) for x in items]
            items = apply_overrides(name, items)
            out = []
            for it in items:
                inner = it
                if exclusive(it):
                    core = re.sub(r'</?b>', '', it)
                    lead = re.match(r'^(?:<span>)*', core).group(0)
                    tail = re.search(r'(?:</span>)*$', core).group(0)
                    core = core[len(lead):len(core) - len(tail)]
                    inner = lead + bold_lead(core) + tail + SEP + TAG
                out.append(f'{li_open}<span style="position:absolute; left:0; color:var(--brass);">&#10003;</span>{inner}</li>')
            fn = FOOTNOTE if MARK_STYLE == 'asterisk' and any('xast' in o for o in out) else ''
            return f'{bm.group(0)[:bm.start(2) - bm.start(0)]}{ul_open}{"".join(out)}</ul>{fn}'
        s = re.sub(r'<p class="stamp plain"[^>]*>(Book [^<]*through me)</p>(<ul[^>]*>)(.*?)</ul>(?:<p class="xnote">.*?</p>)?', fix_box, s, flags=re.S)
        if s != o:
            if 'class="xtag"' in s or 'class="xast"' in s:
                s = add_css(s)
            open(f, 'w').write(s)
            report['comparison_changed'].append(f)


if __name__ == '__main__':
    import collections
    rep = collections.defaultdict(list)
    hotel_pages(rep)
    comparison_pages(rep)
    for k, v in rep.items():
        print(f'{k}: {len(v)}')
        if len(v) < 25:
            for x in v:
                print('   ', x)
