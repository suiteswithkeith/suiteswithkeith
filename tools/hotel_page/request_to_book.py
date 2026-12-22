#!/usr/bin/env python3
"""Add the "Request to book" form to every hotel review page (hotels/*.html).

It sits under the short "When are you thinking?" form, closed by default, behind the link
"Already know your dates and room? Request to book". It asks for dates, room category, adults
and children, with the hotel filled in, room suggestions for that hotel and, where the page
states one, the hotel's age rule. Submissions go to the usual Formspree endpoint with
form_type=request_to_book and the subject "<Hotel>: request to book".

Safe to re-run: the block sits between <!--rtb:start--> and <!--rtb:end--> and is replaced.
Re-run after an Astro rebuild writes a hotel page back without it.

    python3 tools/hotel_page/request_to_book.py              # every hotel page
    python3 tools/hotel_page/request_to_book.py forestis-dolomites

Room suggestions: ROOMS below, else the suite ladder in phase1/src/data/hotels.json, else suite
names from the page's own "best suites / which room" FAQ answers. Guests can type anything.
Age notes: only where Keith's page states a stay rule (AGE below). Edit there, then re-run.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ENDPOINT = 'https://formspree.io/f/mjgnadov'
PROMISE = ('<b>Always complimentary.</b> This is a request to book, not a booking, and nothing is charged. '
           'I&rsquo;ll follow up personally to confirm within 24 hours, sometimes faster.')
THANKS = 'Got it. I\\u2019ll follow up personally to confirm within 24 hours, sometimes faster.'
FAILED = 'That didn\\u2019t send. Please try again in a moment.'

# Stay rules, worded from each hotel's own review page.
AGE = {
    'acro-suites-crete': 'Acro Suites is adults only, for guests 18 and over.',
    'alila-napa-valley': 'Alila is adults only.',
    'angama-mara-kenya': 'Children are welcome from age 6. I confirm the current policy when I book.',
    'bill-and-coo-coast-mykonos': 'Coast is adults only, for guests 17 and up.',
    'canaves-oia-suites-santorini': 'The hotel is for guests 13 and over. For families, look at Canaves Epitome.',
    'ellerman-house-cape-town': 'The main house is for guests 12 and older. Villa One welcomes children of all ages.',
    'estelle-manor-cotswolds': 'Manor rooms are for guests 13 and over, and three restaurants are adults only after 8 pm.',
    'forestis-dolomites': 'The hotel is for guests 14 and over. Younger children are welcome in the Forestis Villa.',
    'gundari-folegandros': 'Suites are for guests 13 and over. Children are welcome in the villas.',
    'luura-paros': 'Luura is adults only.',
    'minos-palace-crete': 'Minos Palace is adults only.',
    'mystique-santorini': 'Children under 14 aren&rsquo;t accepted, because the hotel is built into the cliff.',
    'naviva-punta-mita': 'Naviva is adults only.',
    'perma-serifos': 'Perma is adults only.',
    'royal-malewane-south-africa': 'Malewane Lodge is for ages 10 and up. Waterside and the Royal Suites and villas welcome children of all ages.',
}

# Hand-set room suggestions (the first is used in the placeholder).
ROOMS = {
    'forestis-dolomites': ['Tower Suite (high floor, tower closest to the lodge)', 'Lodge Suite',
                           'Rooftop Penthouse', 'The Forestis Villa (5 bedrooms)'],
    'airelles-palladio-venice-suite-del-doge': ['Suite del Doge'],
}
NOT_ROOMS = {'Fora Room', 'Complimentary Room', 'Grand Hotel Villa', 'Living Pavilion Room'}

CSS = ('<style>.rb{max-width:560px;margin:30px auto 0;text-align:left}.rb>summary{list-style:none;cursor:pointer;text-align:center;font-family:\'Instrument Serif\',Didot,Georgia,serif;font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass)}'
 '.rb>summary::-webkit-details-marker{display:none}.rb[open]>summary{margin-bottom:8px}'
 '.rb-form{max-width:none;margin-top:18px;padding:clamp(22px,4vw,34px);border:1px solid var(--brass);background:var(--plaster,#FBF8F1);color:var(--ink)}'
 '.rb-form .rb-h{font-family:var(--display);font-size:1.5rem;line-height:1.25;margin:0 0 6px;color:var(--ink)}.rb-form .rb-sub{font-size:.92rem;color:var(--ash);margin:0 0 18px;line-height:1.5}'
 '.rb-form label{display:block}.rb-row{display:grid;grid-template-columns:1fr;gap:0 14px}@media(min-width:520px){.rb-row{grid-template-columns:1fr 1fr}}.rb-row>div{min-width:0}'
 '.rb-form input[type=text],.rb-form input[type=email],.rb-form input[type=date],.rb-form input[type=number],.rb-form textarea{display:block;width:100%;box-sizing:border-box;font:inherit;font-size:1rem;color:var(--ink);background:var(--surface-input,#FAF8F3);border:1px solid var(--border-input,var(--hairline));border-radius:var(--radius-input,2px);padding:13px 14px;margin-bottom:16px;min-height:50px;-webkit-appearance:none;appearance:none}'
 '.rb-form textarea{min-height:6em;line-height:1.55;resize:vertical}.rb-form input:focus,.rb-form textarea:focus{outline:none;border-color:var(--olive)}'
 '.rb-req{color:var(--brass)}.rb-hint{font-size:.85rem;color:var(--ash);margin:-8px 0 16px;line-height:1.45}'
 '.rb-form .btn{width:100%;margin-top:6px}.rb-promise{margin-top:14px;font-size:.9rem;line-height:1.55;color:var(--ash);text-align:center}.rb-promise b{color:var(--ink);font-weight:600}'
 '.rb-form.done .rb-fields,.rb-form.done .btn{display:none}.rb-form .rb-status{margin-top:12px;text-align:center;color:var(--ink)}</style>')

JS = ('<script>(function(){var f=document.querySelector(".rb-form");if(!f)return;var i=f.querySelector("#rb-in"),o=f.querySelector("#rb-out"),st=f.querySelector(".rb-status"),b=f.querySelector("button[type=submit]");'
 'var d=new Date();i.min=o.min=d.toISOString().slice(0,10);i.addEventListener("change",function(){if(i.value){o.min=i.value;if(o.value&&o.value<=i.value)o.value="";}});'
 'f.addEventListener("submit",function(e){e.preventDefault();b.disabled=true;st.textContent="";fetch(f.action,{method:"POST",body:new FormData(f),headers:{Accept:"application/json"}}).then(function(r){if(!r.ok)throw 0;f.reset();f.classList.add("done");'
 'st.textContent="' + THANKS + '";}).catch(function(){st.textContent="' + FAILED + '";}).then(function(){b.disabled=false;});});})();</script>')

NAME = re.compile(r"\b((?:[A-Z][\w’'\-]*(?:&| &)?\s){0,4}(?:Suite|Room|Villa|Penthouse|Apartment|Residence|Cottage|Tent|Cabin))\b")
STOP = {'The', 'A', 'An', 'Book', 'Our', 'My', 'Each', 'Every', 'This', 'Its', 'Their', 'Your', 'Which', 'What', 'Ask',
        'Most', 'Both', 'One', 'Two', 'Three', 'Four', 'Five', 'Stepping', 'Below', 'From', 'At', 'In', 'And', 'Or',
        'For', 'It', 'I', 'Best', 'If', 'For', 'Skip', 'Choose', 'Go', 'Get'}


def txt(x):
    return html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', x))).strip()


def rooms_from_page(s):
    out = []
    for q, a in re.findall(r'<summary>(.*?)</summary>\s*<div class="hq-a">(.*?)</div>', s, re.S):
        if re.search(r'suite|room', q, re.I) and re.search(r'best|which|book', q, re.I):
            for m in NAME.finditer(txt(a)):
                w = m.group(1).strip().split()
                while w and w[0] in STOP:
                    w = w[1:]
                n = ' '.join(w)
                if len(w) >= 2 and n not in out and n not in NOT_ROOMS:
                    out.append(n)
    return out[:6]


def esc(x):
    return html.escape(html.unescape(x), quote=True)


def block(short, hotel, page, rooms, age):
    req = '<span class="rb-req" aria-hidden="true">*</span>'
    ph = (esc(rooms[0].split(' (')[0]) + ', or &ldquo;not sure yet&rdquo;') if rooms else 'The room you&rsquo;d like, or &ldquo;not sure yet&rdquo;'
    dl = ('<datalist id="rb-rooms">' + ''.join(f'<option value="{esc(r)}">' for r in rooms) + '</datalist>') if rooms else ''
    lst = ' list="rb-rooms"' if rooms else ''
    age_p = f'<p class="rb-hint">{age}</p>' if age else ''
    s_short = esc(short)
    return ('<!--rtb:start-->' + CSS +
        '<details class="rb" id="request-to-book"><summary data-gtag-label="request_to_book_open" data-gtag-location="hotel_cta">Already know your dates and room? Request to book&nbsp;&rarr;</summary>'
        f'<form class="inquire-form rb-form" action="{ENDPOINT}" method="POST">'
        f'<input type="hidden" name="_subject" value="{s_short[:1].upper() + s_short[1:]}: request to book"><input type="hidden" name="form_type" value="request_to_book">'
        f'<input type="hidden" name="hotel_name" value="{esc(hotel)}"><input type="hidden" name="page" value="{esc(page)}">'
        '<input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">'
        f'<p class="rb-h">Request to book {s_short}</p><p class="rb-sub">Same rate as booking direct, with my perks added.</p>'
        '<div class="rb-fields">'
        f'<div class="rb-row"><div><label for="rb-first">First name {req}</label><input id="rb-first" type="text" name="first_name" required autocomplete="given-name"></div>'
        f'<div><label for="rb-last">Last name {req}</label><input id="rb-last" type="text" name="last_name" required autocomplete="family-name"></div></div>'
        f'<label for="rb-email">Email {req}</label><input id="rb-email" type="email" name="email" placeholder="you@example.com" required autocomplete="email">'
        f'<div class="rb-row"><div><label for="rb-in">Check-in {req}</label><input id="rb-in" type="date" name="check_in" required></div>'
        f'<div><label for="rb-out">Check-out {req}</label><input id="rb-out" type="date" name="check_out" required></div></div>'
        f'<label for="rb-room">Room or suite category {req}</label><input id="rb-room" type="text" name="room_category"{lst} placeholder="{ph}" required autocomplete="off">{dl}'
        '<p class="rb-hint">Not sure which room? Say so and I&rsquo;ll book the one I&rsquo;d choose.</p>'
        f'<div class="rb-row"><div><label for="rb-adults">Adults {req}</label><input id="rb-adults" type="number" name="adults" min="1" max="20" value="2" required inputmode="numeric"></div>'
        '<div><label for="rb-kids">Children &amp; ages</label><input id="rb-kids" type="text" name="children" placeholder="None, or 2 (ages 6, 9)" autocomplete="off"></div></div>'
        + age_p +
        '<label for="rb-notes">Anything else I should know?</label><textarea id="rb-notes" name="details" rows="3" placeholder="Occasion, bed type, transfers, loyalty number"></textarea>'
        '</div>'
        '<button type="submit" class="btn" data-gtag-label="request_to_book_send" data-gtag-location="hotel_cta">Request to book</button>'
        f'<p class="rb-promise">{PROMISE}</p>'
        '<p class="rb-status" role="status" aria-live="polite"></p></form></details>' + JS + '<!--rtb:end-->')


def hidden(s, name):
    m = re.search(r'<input type="hidden" name="' + name + r'" value="([^"]*)"', s)
    return m.group(1) if m else None


def run(path, data):
    slug = path.stem
    s = path.read_text()
    s = re.sub(r'\s?<!--rtb:start-->.*?<!--rtb:end-->', '', s, flags=re.S)
    if 'id="request-to-book"' in s:
        return 'skipped: has an unmarked request-to-book form (remove it first)'
    h = data.get(slug, {})
    hotel = hidden(s, 'hotel') or h.get('name') or slug
    page = hidden(s, 'page') or f'hotels/{slug}'
    subj = html.unescape(hidden(s, '_subject') or '')
    short = html.unescape(h.get('short_name') or re.sub(r'\s*[Ii]nquiry$', '', subj) or hotel)
    rooms = ROOMS.get(slug) or [x['name'] for x in (h.get('suite_ladder') or [])] or rooms_from_page(s)
    # no room numbers on the site: drop "(Suite 59)" style tags
    rooms = [re.sub(r'\s*\((?:Suite|Room|No\.?)\s*\d+\)', '', html.unescape(r)) for r in rooms if r not in NOT_ROOMS]
    i = s.find('id="inquire"')
    j = s.find('</form>', i if i >= 0 else 0)
    if j < 0:
        return 'skipped: no enquiry form'
    j += len('</form>')
    s = s[:j] + ' ' + block(short, hotel, page, rooms, AGE.get(slug)) + s[j:]
    path.write_text(s)
    return f'{short} | rooms {len(rooms)}: {"; ".join(rooms)[:90]}'


if __name__ == '__main__':
    data = {h['slug']: h for h in json.loads((ROOT / 'phase1/src/data/hotels.json').read_text())}
    slugs = sys.argv[1:]
    files = [ROOT / f'hotels/{x}.html' for x in slugs] if slugs else sorted((ROOT / 'hotels').glob('*.html'))
    for p in files:
        print(f'{p.stem:44s}', run(p, data))
