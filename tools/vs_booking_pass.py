#!/usr/bin/env python3
"""Booking pass for the hotel head-to-head pages (*-vs-*.html at the site root).

Idempotent; safe to rerun after any page is regenerated.

1. Adds a small "Ask me which one fits" button under the note that follows the
   side-by-side table.
2. On pages with a FAQ, moves the "Book either through me" perks section above
   the FAQ.
3. Rewrites the perks deck to lead with firsthand knowledge of the hotels and
   their teams.
4. Adds "Why book A or B through me instead of Amex or Chase?" first in the FAQ (visible + FAQPage JSON-LD).

Pages with a hotel Keith hasn't seen in person get wording without the
firsthand claim (NOT_SEEN).

Usage: python3 tools/vs_booking_pass.py [file ...]
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'napa-vs-sonoma.html', 'travel-advisor-vs-amex-fine-hotels-paris-london.html'}
NOT_SEEN = ('rosewood-blue-palace', 'four-seasons-mykonos', 'auberge-du-soleil')

CTA_MARK = 'data-gtag-label="compare_note_cta"'
CTA = ('<p class="reveal" style="margin-top:22px;"><a class="btn" href="#inquire" '
       'style="padding:12px 24px;" ' + CTA_MARK + ' data-gtag-location="versus">'
       'Ask me which one fits</a></p>')

DECK_RE = re.compile(r'(<p class="deck" style="margin-top:16px; max-width:)52ch;(">)'
                     r'Same rate as booking direct, plus perks you only get through an advisor like me'
                     r'(?:, and someone who knows both hotels personally)?\.(</p>)')
DECK_SEEN = ('Same rate as booking direct, plus the perks you only get through an advisor like me. '
             'Most importantly, you get someone who has seen both hotels firsthand and knows each GM '
             'on a first-name basis.')
DECK_UNSEEN = ('Same rate as booking direct, plus the perks you only get through an advisor like me. '
               'Most importantly, you get someone who knows each GM on a first-name basis.')

FAQ_ID = 'faq-amex-chase'
A_OPEN = ('On paper the perks are similar: Amex Fine Hotels + Resorts and Chase&rsquo;s The Edit '
          'typically include breakfast for two, a property credit, and an upgrade only if one is '
          'available when you arrive. The real difference is having a person. ')
A_SEEN = ('I&rsquo;ve seen both hotels firsthand, I know the rooms and suites and which ones to ask '
          'for, and I know the GM at each on a first-name basis. ')
A_UNSEEN = ('I know the GM at each on a first-name basis, so I can ask for the right room and make '
            'sure they&rsquo;re expecting you. ')
A_CLOSE = ('It&rsquo;s often better value than booking through Amex, and it&rsquo;s always a more '
           'personal experience. You pay the same rate as booking direct, and if you&rsquo;re '
           'spending $10,000+ on a hotel, you want a person advocating for you and taking care of '
           'everything, not a credit card company&rsquo;s call center.')


def pair_names(s):
    t = s.find('class="table-wrap vs-compare')
    head = s[t:s.find('</thead>', t)] if t != -1 else ''
    names = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<th>(.*?)</th>', head)]
    names = [n for n in names if n]
    names = [re.sub(r'&(?![a-z#0-9]+;)', '&amp;', n) for n in names]
    return names if len(names) == 2 else None


def plain(html):
    return html.replace('&rsquo;', '\u2019').replace('&amp;', '&').replace('&#38;', '&')


def process(path):
    name = os.path.basename(path)
    if name in SKIP:
        return []
    s = open(path).read()
    orig = s
    unseen = any(k in name for k in NOT_SEEN)
    done = []

    # 1. CTA under the table note
    t = s.find('class="table-wrap vs-compare')
    if t != -1 and CTA_MARK not in s:
        m = re.compile(r'</table>\s*</div>\s*(<p class="body-2 reveal small"[^>]*>.*?</p>)?', re.S).search(s, t)
        if m:
            s = s[:m.end()] + ' ' + CTA + s[m.end():]
            done.append('cta')

    # 2. Move perks above the FAQ
    faq = s.find('class="vs-faq')
    perks = s.find('id="perks"')
    if faq != -1 and perks != -1 and perks > faq:
        p0 = s.rfind('<section', 0, perks)
        st = s.rfind('<style>.vs-perks', 0, p0)
        if st != -1 and s[st:p0].strip().endswith('</style>') and '<section' not in s[st:p0]:
            p0 = st
        p1 = s.find('</section>', perks) + len('</section>')
        block = s[p0:p1]
        s = s[:p0] + s[p1:]
        f0 = s.rfind('<section', 0, s.find('class="vs-faq'))
        s = s[:f0] + block + ' ' + s[f0:]
        done.append('move')

    # 3. Perks deck
    s, n = DECK_RE.subn(lambda m: m.group(1) + '60ch;' + m.group(2)
                        + (DECK_UNSEEN if unseen else DECK_SEEN) + m.group(3), s)
    if n:
        done.append('deck')

    # 4. FAQ question, first in the list (mirrors the hotel pages' Amex/Chase question)
    i = s.find('class="vs-faq')
    if i != -1 and f'id="{FAQ_ID}"' not in s:
        names = pair_names(s)
        q = (f'Why book {names[0]} or {names[1]} through me instead of Amex or Chase?' if names
             else 'Why book through me instead of Amex or Chase?')
        a = A_OPEN + (A_UNSEEN if unseen else A_SEEN) + A_CLOSE
        k = s.find('>', i) + 1
        s = s[:k] + f'<details id="{FAQ_ID}"><summary>{q}</summary><p class="body-2">{a}</p></details>' + s[k:]
        ld = s.find('"mainEntity": [', s.find('"FAQPage"')) + len('"mainEntity": [')
        item = json.dumps({"@type": "Question", "name": plain(q),
                           "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}, ensure_ascii=False)
        s = s[:ld] + item + ', ' + s[ld:]
        done.append('faq')

    if s != orig:
        open(path, 'w').write(s)
    return done


if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(f'{ROOT}/*-vs-*.html'))
    tally = {}
    for f in files:
        for d in process(f):
            tally[d] = tally.get(d, 0) + 1
    print(tally)
