#!/usr/bin/env python3
"""Build best-hotels-italy.html from the live best-hotels-greece.html shell.

The Greece top 10 is the page that ranks for "best hotels in Greece", so the
Italy page reuses its exact shell (head, byline, value strip, why-book band,
FAQ, inquiry form, footer) and swaps in the Italy content from
tools/italy_top10_data.py. Then it runs add_ranking_faq.py for the FAQ.

  python3 tools/build_best_hotels_italy.py
"""
import html, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import italy_top10_data as D  # noqa: E402

C = ' data-astro-cid-slg2l3tr'
SITE = "https://suiteswithkeith.com"


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def attr(s):
    return html.escape(plain(s), quote=True).replace("&#x27;", "'")


def cut(s, start, end, new, label):
    """Replace s[start_marker : end_marker) with new. Both markers must be unique."""
    assert s.count(start) == 1, f"{label}: start marker count {s.count(start)}"
    i = s.index(start)
    j = s.index(end, i)
    return s[:i] + new + s[j:]


def sub1(s, old, new, label):
    assert s.count(old) == 1, f"{label}: found {s.count(old)}x"
    return s.replace(old, new, 1)


def toc_link(href, label):
    return f'<a class="toc-link" href="{href}"{C}><span{C}>{label}</span>&nbsp;&rarr;</a>'


def card(i, c):
    notes = "".join(f'<p class="rk-note"{C}><b{C}>{b}</b> <span{C}>{t}</span></p>' for b, t in c["notes"])
    return (f'<article class="rk{" flip" if i % 2 else ""}"{C}> <figure class="reveal rk-media"{C}> '
            f'<img src="{c["img"]}" alt="{c["img_alt"]}" width="1600" height="1100" loading="{"eager" if i == 0 else "lazy"}" decoding="async"{C}>  </figure> '
            f'<div class="reveal"{C}> <span class="rk-num"{C}>{i + 1:02d}</span> '
            f'<h2 class="display-l" style="font-size:clamp(1.792rem,3.808vw,2.688rem); margin-top:8px;"{C}>{c["name"]}</h2> '
            f'<p class="deck" style="margin-top:8px; font-size:1.05rem;"{C}>{c["tag"]}</p> '
            f'<p class="stamp plain rk-bestfor"{C}>{c["bestfor"]}</p> '
            f'<p class="body-2" style="margin-top:16px;"{C}>{c["desc"]}</p> '
            f'<div style="margin-top:20px;"{C}> {notes} </div> '
            f'<div class="verdict" style="margin-top:22px;"{C}><p{C}>{c["take"]}</p></div> '
            f'<p style="margin-top:22px;"{C}><a class="btn btn-ghost" href="{c["href"]}"{C}>Read the full review</a></p> </div> </article>')


def kv(rows, bold=False):
    out = []
    for q, a in rows:
        dd = f'<b style="font-weight:600;"{C}>{a}</b>' if bold else a
        style = 'color:var(--band-ink); font-weight:400;' if bold else 'color:var(--band-ink);'
        out.append(f'<div class="kv-row band-row"{C}><dt style="color:var(--band-ash);"{C}>{q}</dt><dd style="{style}"{C}>{dd}</dd></div>')
    return "".join(out)


def band():
    def col(eyebrow, h2, rows, bold):
        return (f'<div class="reveal"{C}> <div class="sec-head" style="margin-bottom:28px;"{C}> <span class="eyebrow"{C}>{eyebrow}</span> '
                f'<h2 class="display-l" style="font-size:clamp(1.904rem,3.36vw,2.576rem);"{C}>{h2}</h2> </div> '
                f'<dl class="kv"{C}> {kv(rows, bold)} </dl> </div>')
    return (f'<section class="section band on-shadow" id="routes" style="scroll-margin-top:70px;"{C}> <div class="container"{C}> <div class="sb-grid"{C}> '
            + col("Trip design", "How I&rsquo;d route it", D.ROUTES, False) + " "
            + col("The superlatives", "Category winners", D.WINNERS, True)
            + ' </div> </div> </section>')


def transfers():
    tiles = "".join(f'<div class="tr-tile"{C}> <h3{C}>{h}</h3> <p{C}>{p}</p> <a class="toc-link" href="{href}"{C}><span{C}>{label}</span>&nbsp;&rarr;</a> </div>'
                    for h, p, href, label in D.TRANSFERS)
    return (f'<section class="section" id="transfers" style="scroll-margin-top:70px;"{C}> <div class="container"{C}> <div class="sec-head reveal"{C}> '
            f'<span class="eyebrow"{C}>Getting around Italy</span> <h2 class="display-l"{C}>The right hotels only work with the right logistics</h2> </div> '
            f'<div class="tr-grid reveal"{C}> {tiles} </div> </div> </section>')


def versus():
    tiles = "".join(f'<a class="vs-tile" href="{href}"{C}> <span class="vs-names"{C}><span{C}>{a}</span> <em{C}>or</em> <span{C}>{b}</span></span> '
                    f'<span class="vs-q"{C}>{q}</span> <span class="vs-go"{C}>Settle it &rarr;</span> </a>' for href, a, b, q in D.VERSUS)
    return (f'<section class="section" id="head-to-head" style="padding-top:0; scroll-margin-top:70px;"{C}> <div class="container"{C}> <div class="sec-head reveal"{C}> '
            f'<span class="eyebrow"{C}>Stuck between two?</span> <h2 class="display-l"{C}>The head-to-heads</h2> '
            f'<p class="deck" style="margin-top:16px; max-width:46ch;"{C}>The pairs I&rsquo;m asked to choose between most, compared side by side from the same trip.</p> </div> '
            f'<div class="vs-grid reveal"{C}> {tiles} </div> </div> </section>')


WHY = '''<section class="section wk" id="why-keith"> <div class="container"> <div class="wk-head reveal"> <span class="eyebrow">Planning this trip with me</span> <h2 class="display-l">Picking the hotel is the easy part. <em style="font-style:italic; color:var(--brass);">The route is the hard part.</em></h2> <p class="body-2">You can book a hotel in Italy yourself in ten minutes. What you can&rsquo;t book is everything around it: how many stops, in what order, how you get between them, which room to ask for, and a team that already knows your name when you arrive. That&rsquo;s the part I do, and in Italy it&rsquo;s where a trip is won or lost.</p> </div> <div class="wk-grid reveal"> <div class="wk-card"> <span class="eyebrow">Honeymoons</span> <h3>Two hotels, one lake, no wasted days</h3> <p>My Como honeymoon is two nights at Passalacqua and two at Jumeirah Lake Como, ten minutes apart by private boat. On the coast, it&rsquo;s the sunset side of Il San Pietro. I build the route so you&rsquo;re never losing an afternoon to a transfer.</p> <p>Then I tell the teams at the hotels I know best that you&rsquo;re coming, by name, before you arrive. A honeymoon note from me lands differently than a box ticked on a booking form.</p> <a class="wk-go" href="#inquire" data-occasion="Honeymoon" data-gtag-label="why_honeymoon" data-gtag-location="why_keith">Plan my honeymoon &rarr;</a> </div> <div class="wk-card"> <span class="eyebrow">Anniversaries &amp; milestones</span> <h3>The suite, the table, the sunset, handled</h3> <p>A big birthday or an anniversary lives in the details, and hotels go furthest for guests they&rsquo;ve been personally told about. I know the people running these properties, so when I write ahead, it gets read.</p> <p>I&rsquo;ll tell you which room is worth it (I&rsquo;ve stood in them), like the tower suite at Forestis that only a request secures, and which dinners need to be with the concierge weeks out.</p> <a class="wk-go" href="#inquire" data-occasion="Milestone trip" data-gtag-label="why_milestone" data-gtag-location="why_keith">Plan my milestone trip &rarr;</a> </div> <div class="wk-card"> <span class="eyebrow">Families</span> <h3>More moving parts, none of them on you</h3> <p>Age rules, connecting suites, villas, and five people&rsquo;s luggage between cities. Forestis is for guests 14 and over, while Grand Hotel Tremezzo and Airelles Palladio are made for families, and I know which rooms connect.</p> <p>I line up the private drivers and boats door to door, so nobody is hauling bags through a train station, and you have one person to text if anything changes mid-trip.</p> <a class="wk-go" href="#inquire" data-occasion="Family trip" data-gtag-label="why_family" data-gtag-location="why_keith">Plan my family trip &rarr;</a> </div> </div> <div class="wk-always reveal"> <div><b>I&rsquo;ve been there</b><span>Every hotel I recommend is one I&rsquo;ve stayed at or walked myself. No brochures, no lists.</span></div> <div><b>They know me</b><span>I work closely with the teams at the hotels I send you to, so they know you&rsquo;re coming and why.</span></div> <div><b>One plan</b><span>Hotels, private drivers, boats and trains, sequenced together instead of booked in pieces.</span></div> <div><b>One text away</b><span>If something goes sideways in Italy, you message me, not a call center.</span></div> </div> <p class="wk-close reveal">Most of the people I plan for had never used an advisor before. None of them have gone back to booking alone.</p> </div> </section>'''


def main():
    s = (ROOT / "best-hotels-greece.html").read_text()
    url = f"{SITE}/{D.SLUG}.html"
    desc_attr = attr(D.DESCRIPTION)

    # strip the Greece FAQ (re-added by add_ranking_faq.py at the end)
    s = re.sub(r"<!-- swk-faq-head -->.*?<!-- /swk-faq-head -->", "", s, flags=re.S)
    s = re.sub(r"<!-- swk-faq -->.*?<!-- /swk-faq -->", "", s, flags=re.S)
    s = re.sub(r"<!-- swk-faq-toc -->.*?<!-- /swk-faq-toc -->", "", s, flags=re.S)

    # ---- head
    s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(D.TITLE, quote=False)}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc_attr}">', s, count=1)
    s = sub1(s, f'{SITE}/best-hotels-greece.html"><meta property="og:url" content="{SITE}/best-hotels-greece.html">',
             f'{url}"><meta property="og:url" content="{url}">', "canonical/og:url")
    s = re.sub(r'<meta property="og:title" content="[^"]*">',
               f'<meta property="og:title" content="{attr(D.TITLE)} | Suites With Keith">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">',
               f'<meta property="og:description" content="{desc_attr}"><meta property="og:image" content="{SITE}{D.CARDS[0]["img"]}">'
               f'<meta name="twitter:card" content="summary_large_image">', s, count=1)
    s = sub1(s, 'href="/video/gundari-hero-poster.jpg" fetchpriority', f'href="{D.HERO_POSTER}" fetchpriority', "preload")
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": D.TITLE,
                "itemListOrder": "https://schema.org/ItemListOrderAscending", "numberOfItems": len(D.CARDS),
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["list_name"],
                                     "url": SITE + c["href"], "image": SITE + c["img"]} for i, c in enumerate(D.CARDS)]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ItemList".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(itemlist, ensure_ascii=False) + "</script>", s, count=1, flags=re.S)
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "name": D.TITLE, "url": url, "description": plain(D.DESCRIPTION),
               "author": {"@type": "Person", "name": "Keith Pence", "url": f"{SITE}/about.html"},
               "publisher": {"@type": "Organization", "name": "Suites With Keith", "url": f"{SITE}/"},
               "datePublished": D.DATE_PUBLISHED, "dateModified": D.DATE_PUBLISHED, "inLanguage": "en",
               "image": SITE + D.CARDS[0]["img"]}
    s = re.sub(r'<script type="application/ld\+json" data-geo>.*?</script>',
               lambda m: '<script type="application/ld+json" data-geo>' + json.dumps(webpage, ensure_ascii=False) + "</script>", s, count=1, flags=re.S)

    # ---- hero
    s = sub1(s, 'poster="/video/gundari-hero-poster.jpg"', f'poster="{D.HERO_POSTER}"', "hero poster")
    s = sub1(s, 'src="/video/gundari-hero.mp4"', f'src="{D.HERO_VIDEO}"', "hero video")
    s = re.sub(r'(<h1 class="display-l"[^>]*>).*?(</h1>)', lambda m: m.group(1) + D.H1 + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'(<p class="sub" style="margin-top:18px;"[^>]*>).*?(</p>)', lambda m: m.group(1) + D.TAGLINE + m.group(2), s, count=1, flags=re.S)
    stats = " &nbsp;&middot;&nbsp; ".join(f"<b>{n}</b> {l}" for n, l in D.STATS)
    s = re.sub(r'(<p class="hero-stats"[^>]*>).*?(</p>)', lambda m: m.group(1) + stats + m.group(2), s, count=1, flags=re.S)

    # ---- value strip (who's behind the rankings)
    s = sub1(s, '<img src="/images/personal/keith-acropolis-2.jpg" alt="Keith Pence at the Parthenon in Athens" width="1200" height="1600"',
             '<img src="/images/dolomites/forestis/keith-odle-sunset-fire-pit.jpg" alt="Keith Pence at Forestis in the Dolomites" width="907" height="1600"', "vp photo")
    s = sub1(s, "I find the right Greek hotel,", "I find the right Italian hotel,", "vp h2")
    s = sub1(s, "I wrote this list after four weeks on the ground in Greece, touring and staying at 38 hotels across seven islands.",
             "I wrote this list after a month on the ground in Italy, touring and staying at 45 hotels across eight regions.", "vp copy")
    s = sub1(s, "Plan my Greece trip with Keith", "Plan my Italy trip with Keith", "vp btn")
    s = sub1(s, "Island order, ferries, private boats, helicopters and drivers, planned together. One person to text in Greece.",
             "The route, private drivers, boats and trains, planned together. One person to text in Italy.", "vp grid")

    # ---- intro + on this page
    paras = f'<p class="deck" style="max-width:46ch;"{C}>{D.INTRO[0]}</p> ' + "".join(
        f'<p class="body-2" style="margin-top:16px; max-width:58ch;"{C}>{p}</p>' for p in D.INTRO[1:])
    toc = "".join(toc_link(h, l) for h, l in [("#rankings", "The Rankings"), ("#about-keith", "About Keith"), ("#why-keith", "Why Book With Me"),
                                              ("#routes", "How I&rsquo;d Route It"), ("#transfers", "Getting Around Italy"),
                                              ("#head-to-head", "The Head-To-Heads"), ("#inquire", "Planning A Trip")])
    intro = (f'<section class="section"{C}> <div class="container intro-grid"{C}> <div class="reveal"{C}> {paras} </div> '
             f'<div class="reveal" style="display:flex; flex-direction:column; gap:10px;"{C}> '
             f'<p class="stamp plain" style="font-weight:400; color:var(--brass);"{C}>On this page</p> {toc} </div> </div> </section>  ')
    s = cut(s, f'<section class="section"{C}> <div class="container intro-grid"', f'<section class="section" id="rankings"', intro, "intro")

    # ---- rankings (keep the Greece "torn between two" nudge after #03)
    nudge = re.search(r'<div class="rk-nudge reveal">.*?</div>', s, flags=re.S).group(0)
    cards = [card(i, c) for i, c in enumerate(D.CARDS)]
    cards.insert(3, nudge)
    body = f'<section class="section" id="rankings" style="padding-top:0; scroll-margin-top:70px;"{C}> <div class="container"{C}> ' + " ".join(cards) + " </div> </section> "
    s = cut(s, '<section class="section" id="rankings"', "<!-- swk-why:start -->", body, "rankings")

    # ---- why book with me
    s = cut(s, '<section class="section wk" id="why-keith">', "<!-- swk-why:end -->", WHY, "why")

    # ---- routes + winners band, transfers, (no Greece kit), head-to-heads
    tail = band() + transfers() + versus()
    s = cut(s, '<section class="section band on-shadow" id="pairings"', '<section class="section inquire band on-shadow" id="inquire"', tail, "band..h2h")

    # ---- inquiry form
    s = sub1(s, "“Santorini in June” is a complete answer.", f"“{D.ASK_PLACEHOLDER}” is a complete answer.", "ask deck")
    s = sub1(s, 'placeholder="Santorini in June"', f'placeholder="{D.ASK_PLACEHOLDER}"', "ask placeholder")
    s = sub1(s, "Inquiry — best-hotels-greece", f"Inquiry — {D.SLUG}", "subject")
    s = sub1(s, 'name="page" value="best-hotels-greece"', f'name="page" value="{D.SLUG}"', "page field")

    (ROOT / f"{D.SLUG}.html").write_text(s)

    # FAQ data + render
    faqs_path = ROOT / "phase1/src/data/rankingfaqs.json"
    raw = faqs_path.read_text()
    if f'"{D.SLUG}"' not in raw:  # append in the file's own one-pair-per-line style
        pairs = ",\n".join("      " + json.dumps(list(x), ensure_ascii=False) for x in D.FAQ)
        block = (f',\n  "{D.SLUG}": {{\n    "title": {json.dumps(D.FAQ_TITLE)},\n    "faq": [\n{pairs}\n    ]\n  }}\n}}')
        raw = re.sub(r"\n\}\s*$", block + "\n", raw.rstrip() + "\n")
        json.loads(raw)
        faqs_path.write_text(raw)
    subprocess.run([sys.executable, str(ROOT / "tools/add_ranking_faq.py"), D.SLUG], check=True)

    out = (ROOT / f"{D.SLUG}.html").read_text()
    left = [w for w in ("Greece", "Greek", "Santorini", "Cyclades", "Mykonos", "gundari", "Gundari", "ferry", "island") if w in plain(out)]
    print("leftover Greece words:", left or "none")


if __name__ == "__main__":
    main()
