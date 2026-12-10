#!/usr/bin/env python3
"""Render the "Offers open now" section on the homepage and the full /offers.html page.

Source of truth: tools/offers/offers.json. To update offers, edit that file and run

    python3 tools/offers/render_offers.py

Each offer:
  slug        hotel page under /hotels/ (links to Keith's write-up; image comes from it)
  hotel       display name
  place       short location ("Lake Como")
  region      grouping on /offers.html ("Greece", "Italy", ...)
  benefit     the headline, guest-facing ("Fourth night free")
  conditions  the fine print in one line
  book_by     last booking date, YYYY-MM-DD, or null
  travel_end  last travel date, YYYY-MM-DD, or null
  image       optional override for the card photo

Offers past their book_by (or travel_end) are left out at build time, and
js/swk-offers.js hides any that expire between builds, so stale offers never show.
"""
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "tools" / "offers" / "offers.json"
HOME = ROOT / "index.html"
PAGE = ROOT / "offers.html"
TEMPLATE = ROOT / "collections.html"  # borrow head/nav/footer/form from a plain inner page
HOME_MAX = 6
START, END = "<!-- offers:start -->", "<!-- offers:end -->"

REGION_ORDER = ["Greece", "Italy", "London", "France", "United States", "Mexico",
                "Maldives", "Japan", "Africa", "Elsewhere"]

CSS = """
.offer-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px 32px; }
.offer { display: flex; flex-direction: column; gap: 10px; margin: 0; }
.offer[hidden] { display: none; }
.offer-img { display: block; }
.offer-img img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block; margin-bottom: 8px; transition: filter var(--dur-2) var(--ease); }
.offer-meta { font-family: var(--stamp); font-size: 13px; letter-spacing: .2em; text-transform: uppercase; color: var(--ash); }
.offer h3 { margin: 0; font-family: var(--display); font-weight: 400; font-size: clamp(1.7rem, 2.4vw, 2.1rem); line-height: 1.05; }
.offer h3 a { color: inherit; text-decoration: none; }
.offer-benefit { margin: 2px 0 0; font-family: var(--display); font-style: italic; font-size: 1.35rem; line-height: 1.25; color: var(--brass); }
.offer-terms { margin: 0; font-size: 1rem; line-height: 1.55; color: var(--ash); }
.offer-deadline { margin: 0; font-family: var(--stamp); font-size: 13px; letter-spacing: .2em; text-transform: uppercase; color: var(--ink); }
.offer-actions { display: flex; flex-wrap: wrap; gap: 8px 22px; margin-top: 6px; }
.offer-actions a { font-family: var(--stamp); font-size: 13px; letter-spacing: .2em; text-transform: uppercase; color: var(--brass); text-decoration: none; }
.offer-actions a:hover { color: var(--ink); }
.offer-fine { margin: 34px 0 0; max-width: 70ch; font-size: .95rem; line-height: 1.6; color: var(--ash); }
.offer-region { margin: clamp(48px, 6vw, 72px) 0 26px; padding-top: 22px; border-top: 1px solid var(--hairline-firm); font-family: var(--stamp); font-size: 13px; letter-spacing: .2em; text-transform: uppercase; color: var(--brass); font-weight: 400; }
.offer-region:first-of-type { margin-top: 0; }
@media (hover: hover) { .offer-img:hover img { filter: brightness(1.07); } .offer h3 a:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 5px; } }
@media (max-width: 1000px) { .offer-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 640px) { .offer-grid { grid-template-columns: 1fr; gap: 48px; } }
""".strip()


def esc(s):
    return html.escape(s or "", quote=True)


def fmt_date(d):
    return f"{d.strftime('%b')} {d.day}, {d.year}" if d else ""


def parse(d):
    return dt.date.fromisoformat(d) if d else None


def hotel_image(o):
    if o.get("image"):
        return o["image"]
    page = ROOT / "hotels" / f"{o['slug']}.html"
    if page.exists():
        m = re.search(r'<meta property="og:image" content="https://suiteswithkeith\.com([^"]+)"',
                      page.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    sys.exit(f"No image for {o['slug']}: add an 'image' to offers.json")


def expires(o):
    """The date after which the offer is no longer usable for a new booking."""
    dates = [d for d in (parse(o.get("book_by")), parse(o.get("travel_end"))) if d]
    return min(dates) if dates else None


def card(o, location):
    exp = expires(o)
    href = f"/hotels/{o['slug']}.html"
    deadline = []
    if o.get("book_by"):
        deadline.append(f"Book by {fmt_date(parse(o['book_by']))}")
    if o.get("travel_end"):
        deadline.append(f"travel by {fmt_date(parse(o['travel_end']))}")
    deadline = " &middot; ".join(deadline)
    if deadline:
        deadline = deadline[0].upper() + deadline[1:]
    return f"""      <article class="offer reveal"{f' data-expires="{exp.isoformat()}"' if exp else ''}>
        <a class="offer-img" href="{href}" tabindex="-1" aria-hidden="true"><img src="{esc(hotel_image(o))}" alt="" width="1200" height="900" loading="lazy" decoding="async"></a>
        <span class="offer-meta">{esc(o['place'])}</span>
        <h3><a href="{href}">{esc(o['hotel'])}</a></h3>
        <p class="offer-benefit">{esc(o['benefit'])}</p>
        <p class="offer-terms">{esc(o['conditions'])}</p>
        {f'<p class="offer-deadline">{deadline}</p>' if deadline else ''}
        <div class="offer-actions">
          <a href="#inquire" data-offer="{esc(o['hotel'])}: {esc(o['benefit'])}" data-gtag-label="offer_ask" data-gtag-location="{location}">Ask me about it &rarr;</a>
          <a href="{href}" data-gtag-label="offer_review" data-gtag-location="{location}">My write-up &rarr;</a>
        </div>
      </article>"""


FINE_PRINT = ("Offers come from the hotels and change often. Each one is subject to availability "
              "and the hotel&rsquo;s own terms, and I&rsquo;ll confirm what applies to your dates "
              "before you book. Some can be combined with my partner perks (breakfast, a hotel credit, "
              "an upgrade when available) and some can&rsquo;t; I&rsquo;ll tell you which.")


def home_section(offers):
    cards = "\n".join(card(o, "home_offers") for o in offers[:HOME_MAX])
    more = len(offers) > HOME_MAX
    return f"""{START}
<style>{CSS}</style>
<section class="section" id="offers" data-offers-section>
  <div class="container">
    <div class="sec-head reveal">
      <span class="eyebrow">Offers open now</span>
      <h2 class="display-l">Hotels I know, <em>running offers right now</em></h2>
      <p class="deck" style="margin-top:16px; max-width:48ch;">Free nights, credits and upgrades at hotels I&rsquo;ve written up on this site. Book through me and you get the offer at the hotel&rsquo;s own rate, and I&rsquo;ll tell you which of my partner perks stack on top.</p>
    </div>
    <div class="offer-grid">
{cards}
    </div>
    <p class="reveal" style="margin-top:34px;"><a class="link-stamp" href="/offers.html" data-gtag-label="all_offers" data-gtag-location="home_offers">{'All ' + str(len(offers)) + ' current offers' if more else 'All current offers'} &rarr;</a></p>
  </div>
</section>
{END}"""


def page(offers, today):
    t = TEMPLATE.read_text(encoding="utf-8")
    head_end = t.index("</head>")
    nav_end = t.index("</nav>", head_end) + len("</nav>")
    inq_start = t.index('<section class="section inquire" id="inquire"')
    tail = t[inq_start:]

    head = t[:head_end]
    title = "Hotel Offers Open Now | Suites With Keith"
    desc = ("Current offers at luxury hotels Keith has written up: free nights, resort credits "
            "and suite offers, booked at the hotel's own rate with his partner perks.")
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head, count=1, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*', rf"\g<1>{desc}", head, count=1)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', r"\1https://suiteswithkeith.com/offers.html", head)
    for prop, val in (("og:title", title), ("og:description", desc),
                      ("og:url", "https://suiteswithkeith.com/offers.html")):
        head = re.sub(rf'(<meta property="{prop}" content=")[^"]*', rf"\g<1>{val}", head)
    # drop the Collections page's own styles and structured data
    head = re.sub(r"<style>.*?</style>", "", head, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>', "", head, flags=re.S)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Hotel offers open now",
          "url": "https://suiteswithkeith.com/offers.html", "description": desc,
          "dateModified": today.isoformat()}
    head += f'<style>{CSS}</style>\n<script type="application/ld+json">{json.dumps(ld)}</script>\n'

    nav = t[head_end:nav_end].replace(' aria-current="page"', "")

    groups = {}
    for o in offers:
        groups.setdefault(o.get("region") or "Elsewhere", []).append(o)
    body = []
    for region in sorted(groups, key=lambda r: REGION_ORDER.index(r) if r in REGION_ORDER else 99):
        cards = "\n".join(card(o, "offers_page") for o in groups[region])
        body.append(f"""  <div data-offer-group>
    <h2 class="offer-region">{esc(region)}</h2>
    <div class="offer-grid">
{cards}
    </div>
  </div>""")

    tail = tail.replace('value="Inquiry — The Collections"', 'value="Inquiry — Offers"')
    tail = tail.replace('name="page" value="collections"', 'name="page" value="offers"')
    tail = tail.replace("If one of these started an idea, I&#39;d love to build the itinerary around you",
                        "Want one of these for your dates?")
    tail = tail.replace("Tell me where and when, and I’ll take it from there.",
                        "Tell me the hotel and roughly when. I&rsquo;ll check the offer, my perks and the rate, and come back with what you&rsquo;d actually pay.")
    tail = tail.replace('placeholder="The Cyclades in June"', 'placeholder="Jumeirah Lake Como in May"')
    tail = tail.replace('<input type="text" name="_gotcha"',
                        '<input type="hidden" name="offer" value=""> <input type="text" name="_gotcha"', 1)
    tail = tail.replace('<p class="col-h">Get first access to future issues</p> <p style="margin-top:0;"><a href="#subscribe">Subscribe to the Collections &rarr;</a></p>',
                        '<p class="col-h">Read the Collections</p> <p style="margin-top:0;"><a href="/collections.html#subscribe">Subscribe to the Collections &rarr;</a></p>')
    tail = tail.replace("</body>", '<script defer src="/js/swk-offers.js"></script>\n</body>', 1)

    return f"""{head}{nav}
<section class="section band on-shadow" style="text-align:center; padding:clamp(70px,10vw,110px) 0;">
  <div class="container" style="max-width:780px;">
    <span class="eyebrow">Updated {fmt_date(today)}</span>
    <h1 class="display-xl" style="margin:18px auto 14px;">Offers open now</h1>
    <p class="body-2" style="margin:22px auto 0; max-width:46ch;">Free nights, credits and upgrades running right now at hotels I&rsquo;ve written up on this site. Same rate as booking direct, and I&rsquo;ll tell you exactly what you get on top.</p>
  </div>
</section>
<section class="section" id="offers" data-offers-section>
  <div class="container">
{chr(10).join(body)}
    <p class="offer-fine" data-offers-empty hidden>Nothing is running right now that I&rsquo;d put my name to. Tell me where you&rsquo;re headed and I&rsquo;ll check what the hotels are offering for your dates.</p>
    <p class="offer-fine">{FINE_PRINT}</p>
  </div>
</section>
{tail}"""


def update_home(offers):
    h = HOME.read_text(encoding="utf-8")
    block = home_section(offers)
    if START in h:
        h = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, h, flags=re.S)
    else:
        anchor = "<!-- 4b · The clients: the panel band -->"
        if anchor not in h:
            sys.exit("Homepage anchor not found; place the offers markers by hand.")
        h = h.replace(anchor, block + "\n\n" + anchor, 1)
    if 'src="/js/swk-offers.js"' not in h:
        h = h.replace('<script defer src="/js/swk-events.js"></script>',
                      '<script defer src="/js/swk-offers.js"></script> <script defer src="/js/swk-events.js"></script>', 1)
    if '<input type="hidden" name="offer"' not in h:
        h = h.replace('<input type="hidden" name="page" value="index" />',
                      '<input type="hidden" name="page" value="index" />\n      <input type="hidden" name="offer" value="" />', 1)
    HOME.write_text(h, encoding="utf-8")


def main():
    today = dt.date.today()
    offers = json.loads(DATA.read_text(encoding="utf-8"))
    live = [o for o in offers if not expires(o) or expires(o) >= today]
    live.sort(key=lambda o: (o.get("order", 50), expires(o) or dt.date.max))
    if not live:
        sys.exit("No live offers in offers.json; homepage left unchanged.")
    update_home(live)
    PAGE.write_text(page(live, today), encoding="utf-8")
    print(f"{len(live)} live offers ({len(offers) - len(live)} expired skipped); "
          f"{min(HOME_MAX, len(live))} on the homepage.")


if __name__ == "__main__":
    main()
