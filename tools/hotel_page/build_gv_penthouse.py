"""Build le-meurice-belle-etoile-suite-paris.html from the Mayfair penthouse page's shell."""
import html as H
import json
import re
from pathlib import Path
from PIL import Image

SRC = Path("mandarin-oriental-mayfair-penthouse-london.html").read_text()
SLUG = "four-seasons-george-v-penthouse-paris"
D = "/images/hotels/four-seasons-george-v-paris/"
CID = "data-astro-cid-o53fgyv7"

TITLE = "The Penthouse at the Four Seasons George V, Paris | Suites With Keith"
DESC = ("Keith's look at the Penthouse at the Four Seasons Hotel George V: a one-bedroom suite at the top of the hotel with "
        "terraces on two sides, a glass garden room and a full Eiffel Tower view, plus the floor plan and the suite that shares its view.")
HERO_ALT = "The Penthouse salon at the Four Seasons George V, a curved sofa, marble fireplace and gilded screens opening to the garden room"

PERKS = ("Book through me and you get Fora perks, including daily breakfast for two and a spending credit for dining, the spa or experiences, "
         "plus someone who has walked the suite and knows the team. Rates are identical to booking direct.")

FAQ = [
    ("How many bedrooms does the Penthouse have?",
     "One. It&rsquo;s a suite for two, with a master bedroom, a living room, an office, a glass garden room and terraces. "
     "For more bedrooms with an Eiffel view, the Eiffel Tower Suite has two and the Eiffel Parisian Suite has three."),
    ("Does the Penthouse have an Eiffel Tower view?",
     "Yes, the full view, from the terrace. It&rsquo;s one of the three headline Eiffel suites at the George V, with the Eiffel Tower Suite and the Eiffel Parisian Suite."),
    ("Is there a less expensive way to get the same view?",
     "Yes. The Premi&egrave;re Suite&rsquo;s balcony has the same Eiffel Tower view as the Penthouse terrace. It&rsquo;s the suite I steer most couples toward."),
    ("How much is the Penthouse?",
     "It depends on dates and season. Send me yours and I&rsquo;ll check it alongside the Premi&egrave;re Suite and the Eiffel suites."),
    ("What comes with staying in the suite?",
     "Everything downstairs: breakfast at Le Cinq until 11, six Michelin stars across Le Cinq, L&rsquo;Orangerie and Le George, and a spa with two pools."),
    ("What do I get booking through you?", PERKS),
]

KV = [
    ("Where", "The top of the Four Seasons Hotel George V, Avenue George V, 8th"),
    ("Bedrooms", "One, with a master bathroom and dressing room"),
    ("Living", "Living room, office, glass garden room, terraces on two sides"),
    ("The view", "The Eiffel Tower, across the rooftops"),
    ("Rate", "On request; send me your dates"),
    ("My visit", "Toured the suite, December 2026"),
]

PH = [  # name, alt, caption
    ("eiffel-view", "The Eiffel Tower rising beyond Paris rooftops from the Penthouse terrace at the Four Seasons George V", "The Eiffel Tower from the terrace"),
    ("suite-garden-room", "The Penthouse garden room at the Four Seasons George V, two armchairs at a round table on a mosaic floor, French doors to the terrace", "The garden room, with terrace on three sides"),
    ("suite-fireplace", "A white marble fireplace beneath a gilt-framed landscape beside green velvet armchairs in the Penthouse at the Four Seasons George V", "Marble and green velvet in the salon"),
    ("bathroom", "The Penthouse bathroom at the Four Seasons George V, a deep travertine tub, a glass-walled rain shower and orchids by the French windows", "The bathroom, in travertine and glass"),
    ("shower", "A travertine rain shower behind bronze-framed glass in the Penthouse at the Four Seasons George V, with orchids and the terrace beyond", "The rain shower, looking out to the terrace"),
    ("courtyard", "Upper-floor terraces with clipped topiary around the courtyard of the Four Seasons George V", "Terraces stacked around the courtyard"),
]
PHOTOS = []
for n, alt, cap in PH:
    w, h = Image.open(f".{D}{n}.jpg").size
    PHOTOS.append((n, alt, cap, w, h))

def a(s):
    return s.replace(">", f" {CID}>", 1) if False else s


s = SRC

# head
s = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", s, count=1)
s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
s = s.replace("https://suiteswithkeith.com/mandarin-oriental-mayfair-penthouse-london.html",
              f"https://suiteswithkeith.com/{SLUG}.html")
s = s.replace("/images/hotels/mandarin-oriental-mayfair/penthouse/living-room.jpg", D + "suite-salon.jpg")

plain = lambda t: H.unescape(re.sub(r"<[^>]+>", "", t))
ld = {"@context": "https://schema.org", "@type": "FAQPage",
      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(ans)}} for q, ans in FAQ]}
s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',
           lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>", s, count=1, flags=re.S)

# body: everything from <header class="hero" to the inquire section is rebuilt
start = s.index('<header class="hero"')
end = s.index('<section class="section inquire band on-shadow"')

kv = "".join(f'<div class="kv-row" {CID}><dt {CID}>{k}</dt><dd {CID}>{v}</dd></div>' for k, v in KV)
figs = "".join(
    f'<figure {CID}><img src="{D}{n}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async" {CID}><figcaption {CID}>{cap}</figcaption></figure>'
    for n, alt, cap, w, h in PHOTOS)
faq = "".join(f'<details {CID}> <summary {CID}>{q}</summary> <p class="body-2" {CID}>{ans}</p> </details>' for q, ans in FAQ)

body = f'''<header class="hero" style="min-height:min(78svh,720px);" {CID}> <img class="hero-img" src="{D}suite-salon.jpg" alt="{HERO_ALT}" width="1600" height="1066" fetchpriority="high" {CID}> <div class="container" {CID}> <p class="eyebrow" {CID}>Paris &middot; Toured December 2026</p> <h1 class="display-xl" style="margin-top:18px;" {CID}>The George V Penthouse</h1> <p class="sub" {CID}>The top of the Four Seasons Hotel George V: one bedroom, terraces on two sides and the Eiffel Tower across the rooftops.</p> <div class="hero-ctas" {CID}> <a class="btn" href="#inquire" data-gtag-label="start_planning" data-gtag-location="hero" {CID}>Ask about the Penthouse</a> <a class="btn btn-ghost on-shadow" href="/hotels/four-seasons-george-v-paris.html" style="border-color:rgba(242,239,230,.4); color:var(--band-ink);" {CID}>Read my George V review</a> </div> </div> </header> <section class="section" {CID}> <div class="container intro-grid" {CID}> <div class="reveal" {CID}> <p class="deck" style="max-width:44ch;" {CID}>A penthouse built for two, and one of the best Eiffel Tower views in Paris.</p> <p class="body-2" style="margin-top:20px; max-width:58ch;" {CID}>The Penthouse sits at the very top of the George V. It&rsquo;s a one-bedroom suite, so it&rsquo;s made for a couple rather than a family, and the space goes into living rather than bedrooms: a salon with a curved sofa and a marble fireplace, an office, and a glass garden room behind gilded filigree screens, with a mosaic floor and French doors on three sides.</p> <p class="body-2" style="margin-top:14px; max-width:58ch;" {CID}>Outside, terraces run along two sides of the suite, planted with clipped topiary, and the Eiffel Tower rises over the rooftops. It&rsquo;s one of three headline Eiffel suites at the hotel, with the two-bedroom Eiffel Tower Suite and the three-bedroom Eiffel Parisian Suite.</p> <p class="body-2" style="margin-top:14px; max-width:58ch;" {CID}>The insider note: the Premi&egrave;re Suite&rsquo;s balcony has the same Eiffel Tower view as the Penthouse terrace, for a fraction of the price. If the view is what you&rsquo;re after rather than the whole floor, that&rsquo;s the suite I&rsquo;d book.</p> </div> <div class="reveal" {CID}> <dl class="kv" {CID}> {kv} </dl> </div> </div> </section> <section class="section" style="padding-top:0;" {CID}> <div class="container" {CID}> <div class="photos" {CID}> {figs} </div> </div> </section> <section class="section" style="padding-top:0;" {CID}> <div class="container" style="max-width:760px;" {CID}> <div class="sec-head reveal" {CID}> <span class="eyebrow" {CID}>The layout</span> <h2 class="display-l" {CID}>Floor plan</h2> </div> <figure class="reveal" style="margin:0;" {CID}><img src="{D}penthouse-floor-plan.png" alt="Floor plan of the George V Penthouse: foyer, master bedroom with bathroom and dressing room, living room, office, and terraces wrapping two sides of the suite" width="1000" height="800" loading="lazy" decoding="async" style="width:100%;height:auto;background:#fff;" {CID}><figcaption class="body-2" style="margin-top:10px;" {CID}>Foyer, master bedroom, living room and office, with terraces on two sides</figcaption></figure> <p class="body-2" style="margin-top:12px; color:var(--ash); font-size:.8rem;" {CID}>Floor plan courtesy of the Four Seasons Hotel George V.</p> </div> </section> <section class="section" {CID}> <div class="container" style="max-width:860px;" {CID}> <div class="sec-head reveal" {CID}> <span class="eyebrow" {CID}>Booking through me</span> <h2 class="display-l" {CID}>What I add</h2> </div> <ul class="why reveal" {CID}> <li {CID}>Fora perks on your stay, including daily breakfast for two and a spending credit for dining, the spa or experiences</li> <li {CID}>Guaranteed early check-in from 9 a.m.</li> <li {CID}>Someone who has walked the suite and knows the team</li> <li {CID}>The details of your arrival set up before you land</li> </ul> <p class="body-2 reveal" style="margin-top:18px; max-width:62ch;" {CID}>Same rate as booking direct.</p> <dl class="kv reveal" style="margin-top:24px;" {CID}> <div class="kv-row" {CID}><dt {CID}>The hotel</dt><dd {CID}><a href="/hotels/four-seasons-george-v-paris.html" {CID}>My Four Seasons George V review</a></dd></div> <div class="kv-row" {CID}><dt {CID}>Comparing Paris?</dt><dd {CID}><a href="/paris.html" {CID}>My Paris guide</a>, <a href="/le-meurice-belle-etoile-suite-paris.html" {CID}>the Belle Etoile Suite</a>, <a href="/mandarin-oriental-lutetia-penthouse-paris.html" {CID}>the Lutetia penthouse</a>, and more <a href="/luxury-villas.html" {CID}>villas &amp; penthouses</a></dd></div> </dl> </div> </section> <section class="section" style="padding-top:0;" {CID}> <div class="container" style="max-width:820px;" {CID}> <div class="sec-head reveal" {CID}> <span class="eyebrow" {CID}>Before you ask</span> <h2 class="display-l" {CID}>The questions I get</h2> </div> <div class="faq reveal" {CID}> {faq} </div> </div> </section> '''
s = s[:start] + body + s[end:]

# inquire form
s = s.replace(f'<span class="eyebrow reveal" style="display:block; margin-bottom:16px;" {CID}>The Mayfair Penthouse</span>',
              f'<span class="eyebrow reveal" style="display:block; margin-bottom:16px;" {CID}>The George V Penthouse</span>')
s = s.replace('value="MO Mayfair Penthouse inquiry"', 'value="George V Penthouse inquiry"')
s = s.replace('value="Mandarin Oriental Mayfair Penthouse, London"', 'value="Four Seasons George V Penthouse, Paris"')
s = s.replace('name="page" value="mandarin-oriental-mayfair-penthouse-london"', f'name="page" value="{SLUG}"')
s = s.replace("placeholder=\"New Year's Eve · 12 guests\"", "placeholder=\"Spring 2027 · 2 guests\"")
s = s.replace('placeholder="Family of six · 5 nights"', 'placeholder="Family celebration · 5 nights"')

for bad in ("Mayfair", "mandarin-oriental-mayfair"):
    for m in re.finditer(bad, s):
        print("LEFTOVER:", s[max(0, m.start() - 80):m.start() + 60])
Path(f"{SLUG}.html").write_text(s)
print("wrote", SLUG, len(s))
