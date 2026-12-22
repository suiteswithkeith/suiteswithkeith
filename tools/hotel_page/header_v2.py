#!/usr/bin/env python3
"""Header v2 + "Ready to book?" for every hotel page (hotels/*.html). Safe to re-run.

Header (pages with body.cn-front, styled by the .rv2 rules in /cn-front.css):
  - label "Keith's review", city on its own line inside the h1, verdict under the headline
  - slideshow arrows in the caption row instead of on the photo
Booking (every hotel page):
  - the hotel booking form (request_to_book.py) is open and replaces "When are you thinking?"
  - the "Book X through me" button reads "Ready to book?" and jumps to it

Run LAST, after build_cn_front.py --live, layout_v2.py and request_to_book.py, because those
write the older versions back.

    python3 tools/hotel_page/header_v2.py              # every hotel page
    python3 tools/hotel_page/header_v2.py forestis-dolomites
"""
import re, sys
from pathlib import Path

HOTELS = Path(__file__).resolve().parent.parent.parent / "hotels"
PREV, NEXT = "M31 7H1M7 1 1 7l6 6", "M1 7h30M25 1l6 6-6 6"
TRIP = ('<p class="rb-trip">Planning more than the hotel? <a href="/planning-with-swk.html#inquire" '
        'data-gtag-label="whole_trip" data-gtag-location="hotel_cta">Tell me about the whole trip&nbsp;&rarr;</a></p>')


SKIP = {"rosewood-blue-palace-crete"}  # opening news, not a hotel review page
# Hotels Keith hasn't stayed at yet: the label stays plain "Review", next to the note saying so.
NOT_STAYED = {"four-seasons-mykonos", "one-and-only-kea", "erema-milos"}
# The part of the name set in italics, where the last word is the wrong pick.
ITALIC = ["Boutique", "Luxury", "Villa San Michele", "Castello di Casole", "Castello del Nero", "Carneros", "Chileno Bay",
          "Er\u0113ma", "George V", "Ham Yard", "Crillon", "Santa Caterina", "de la Ville", "de Russie", "Mamula", "Hyde Park",
          "Lago di Como", "Mauna Kea", "Minos Beach", "Naviva", "Kea Island", "Palazzo Don\u00e0 Giovannelli", "La Minerva",
          "St. Clement", "Soho", "White Pebble", "Castiglion del Bosco", "\u00cele de Bendor", "Rosa Alpina", "Cap Estel",
          "Las Ventanas", "San Felice", "Doge", "Villa Serbelloni", "Astir Palace", "Auberge du Soleil"]


def italicize(name):
    if name == "Canaves Oia Suites":
        return "Canaves <i>Oia</i> Suites"
    for w in ITALIC:
        if w in name:
            return name.replace(w, f"<i>{w}</i>", 1)
    head, _, last = name.rpartition(" ")
    return (head + " " if head else "") + f"<i>{last}</i>"


def arrow(cls, label, d):
    return (f'<button type="button" class="cn-arw cn-{cls}" aria-label="{label} photo"><svg viewBox="0 0 32 14" '
            f'aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.2"/></svg></button>')


def once(s, pat, rep, what):
    s, n = re.subn(pat, lambda m: rep(m) if callable(rep) else rep, s, flags=re.S)
    if n != 1:
        raise ValueError(f"{what}: {n} matches")
    return s


def header(s, slug):
    s = s.replace('<body class="cn-front', '<body class="cn-front rv2', 1)
    city = None
    h1 = re.search(r'<h1 class="cn-h1">(.*?)</h1>', s, re.S)
    m = re.fullmatch(r"(.+), <i>([^<]+)</i>", h1[1], re.S)
    if m:
        name, city = m[1], m[2]
        if name.endswith(" " + city):  # "Bulgari Hotel Paris, Paris": say it once
            new, city = name[: -len(city)] + f"<i>{city}</i>", None
        else:
            new = italicize(name) + f' <span class="rv-city">{city}</span>'
        s = s.replace(h1[0], f'<h1 class="cn-h1">{new}</h1>', 1)

    def label(m):
        kind, _, place = m[1].partition(" &middot; ")
        kind = {"Review": "Keith&rsquo;s review", "Preview": "Keith&rsquo;s preview"}.get(kind, kind) if slug not in NOT_STAYED else kind
        if city:  # the city already has its own line
            place = ", ".join(p for p in place.split(", ") if p != city)
        return f'<p class="cn-eyebrow">{kind}{" &middot; " + place if place else ""}</p>'
    s = once(s, r'<p class="cn-eyebrow">(.*?)</p>', label, "eyebrow")

    st = re.search(r'<p class="cn-standfirst">(.*?)</p>\n?', s, re.S)
    verdict = re.sub(r"</?i>", "", st[1])
    s = s.replace(st[0], "", 1)
    dk = re.search(r'<p class="cn-deck">(.*?)</p>\n?', s, re.S)  # the rest of the verdict moves up with it
    deck = ""
    if dk:
        s = s.replace(dk[0], "", 1)
        if verdict.endswith("St."):  # split mid-sentence at "St. Mark's"
            verdict += " " + dk[1]
        else:
            deck = f'\n<p class="rv-deck">{dk[1]}</p>'
    d = re.search(r'<p class="cn-disclosure">(.*?)</p>', s, re.S)
    keep = d[0] if d and "haven&rsquo;t stayed" in d[1] else ""  # honest note on hotels not stayed at
    if d:
        s = s.replace(d[0], "", 1)
    s = once(s, r"(<h1 class=\"cn-h1\">.*?</h1>)", lambda m: m[1] + f'\n<p class="rv-verdict">{verdict}</p>{deck}{keep}', "h1")

    if "cn-arw cn-prev" in s:
        s = once(s, r'<button type="button" class="cn-arw cn-prev".*?</button>\s*<button type="button" class="cn-arw cn-next".*?</button>\n?', "", "arrows")
        s = once(s, r'(<p class="cn-counter">.*?</p>)</div>',
                 lambda m: f'<div class="rv-nav">{arrow("prev", "Previous", PREV)}{m[1]}{arrow("next", "Next", NEXT)}</div></div>', "counter")
    return s


def booking(s):
    i = s.index('id="inquire"')
    a, b = s.rfind("<section", 0, i), s.index("</section>", i)
    sec = s[a:b]
    rtb = re.search(r"<!--rtb:start-->(.*?)<!--rtb:end-->", sec, re.S)
    name = re.search(r'<p class="rb-h">Request to book (.*?)</p>', rtb[1])[1]
    new = rtb[1]
    new = once(new, r'<details class="rb" id="request-to-book">\s*<summary.*?</summary>', '<div class="rb" id="request-to-book">', "summary")
    new = once(new, r"</form>\s*</details>", "</form>" + TRIP + "</div>", "details end")
    new = once(new, r'<p class="rb-h">.*?</p>', "", "rb-h")
    # This is now the page's first .inquire-form, which the shared page script also submits:
    # stop there so each request is sent once.
    new = once(new, r'"submit",function\(e\)\{e\.preventDefault\(\);', '"submit",function(e){e.preventDefault();e.stopImmediatePropagation();', "submit")
    sec = sec.replace(rtb[1], new, 1)
    form = re.search(r'<form class="inquire-form(?! rb-form)[^>]*>.*?</form>', sec, re.S)
    sec = sec.replace(form[0], "", 1)
    h2 = re.search(r"<h2[^>]*>(.*?)</h2>", sec, re.S)
    head = f'<span class="eyebrow reveal" style="display:block; margin-bottom:16px;">Hotel booking</span> <h2 class="display-l reveal">Ready to book {name}?</h2>'
    if len(re.sub(r"<[^>]+>", "", h2[1])) > 60 and 'class="deck' not in sec:  # a sentence, not a heading
        head += f' <p class="deck reveal" style="margin:18px auto 0; max-width:44ch;">{h2[1]}</p>'
    sec = sec.replace(h2[0], head, 1)
    s = s[:a] + sec + s[b:]
    return re.sub(r'(<a class="btn" href="#inquire" data-gtag-label="why_box"[^>]*>)[^<]*</a>', r"\1Ready to book?</a>", s)


if __name__ == "__main__":
    pick = set(sys.argv[1:])
    for f in sorted(HOTELS.glob("*.html")):
        if (pick and f.stem not in pick) or f.stem in SKIP:
            continue
        s = old = f.read_text(encoding="utf-8")
        try:
            if 'class="cn-front' in s and "rv2" not in s.split("cn-front", 1)[1][:400] and '<p class="cn-standfirst">' in s:
                s = header(s, f.stem)
            if '<details class="rb"' in s:
                s = booking(s)
        except Exception as e:
            print("SKIPPED", f.stem, repr(e))
            continue
        if s != old:
            f.write_text(s, encoding="utf-8")
            print("ok", f.stem)
