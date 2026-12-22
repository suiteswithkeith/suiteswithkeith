#!/usr/bin/env python3
"""Give hotel pages the Suites With Keith review header.

Replaces everything from the hero through the review intro with the title block,
photo carousel, byline, standfirst, facts strip and drop-cap intro, and leaves the
rest of the page as it is. Styles live in /cn-front.css (scoped to body.cn-front)
and the carousel in /js/cn-front.js.

    python3 tools/build_cn_front.py --live             # convert hotels/*.html in place
    python3 tools/build_cn_front.py --live hotel-eden-rome
    python3 tools/build_cn_front.py                    # noindex copies in hotels/_preview/

It is safe to run again: a page that is already converted has no hero block and is
skipped. RUN IT WITH --live AFTER ANY ASTRO REBUILD of the hotel pages, because a
rebuild writes the old hero back.
"""
import html
import json
import re
import sys
from pathlib import Path


def _esc(s, quote=True):
    """Escape for HTML without double-encoding entities already in the source (&rsquo; -> &amp;rsquo;)."""
    return html.escape(html.unescape(s), quote=quote)

ROOT = Path(__file__).resolve().parent.parent
LIVE = "--live" in sys.argv
OUT = ROOT / "hotels" if LIVE else ROOT / "hotels" / "_preview"

# Pages Keith has stayed at whose page label has not caught up yet (Dec 3 2026:
# "everything in napa i have stayed at"). No stay dates given yet.
STAYED = {"macarthur-place-sonoma", "madrona-manor-healdsburg", "montage-healdsburg",
          "alila-napa-valley", "auberge-du-soleil-napa", "carneros-resort-napa", "four-seasons-napa-valley",
          "meadowood-napa-valley", "solage-calistoga", "stanly-ranch-napa"}
MAX_SLIDES = 8

DISCLOSURE = ("Every hotel on Suites With Keith is one I&rsquo;ve stayed at or toured in person. "
              "If you book through me, you pay the same rate as booking direct.")

# Pages for hotels Keith hasn't stayed at yet, where he knows the team personally.
SOFT_DISCLOSURE = {
    "four-seasons-mykonos": "I haven&rsquo;t stayed at Four Seasons Mykonos yet, but I know the team here personally, so they&rsquo;ll know you&rsquo;re coming. If you book through me, you pay the same rate as booking direct.",
    "one-and-only-kea": "I haven&rsquo;t stayed at One&amp;Only Kea yet, but I know the team here personally, so they&rsquo;ll know you&rsquo;re coming. If you book through me, you pay the same rate as booking direct.",
}

# Hand-set values for pages where the automatic pick was not good enough.
# Any key left out falls back to what the page itself says.
_extra = Path(__file__).with_name("cn_extra_slides.json")
EXTRA = json.loads(_extra.read_text()) if _extra.exists() else {}

OVERRIDES = {
    # Paris, December 2026 (slides follow PHOTOS in tools/paris_data.py)
    "hotel-de-crillon-paris": {
        "eyebrow": "Place de la Concorde, Paris",
        "facts": [("Neighborhood", "Place de la Concorde, 8th"),
                  ("Style", "Residential palace (Rosewood)"),
                  ("Rooms", "124, no two alike, a butler for each"),
                  ("Perfect for", "Classic Paris, families, celebrations")],
    },
    "cheval-blanc-paris": {
        "eyebrow": "Pont Neuf, Paris",
        "facts": [("Neighborhood", "Pont Neuf and the Louvre, 1st"),
                  ("Style", "Contemporary palace (LVMH)"),
                  ("Dining", "Four restaurants, six Michelin stars"),
                  ("Perfect for", "Design lovers, food lovers, families")],
    },
    "mandarin-oriental-lutetia-paris": {
        "eyebrow": "Saint-Germain, Paris",
        "facts": [("Neighborhood", "Saint-Germain-des-Pr&eacute;s, 6th"),
                  ("Style", "The Left Bank&rsquo;s only palace"),
                  ("Built", "1910, by the family behind Le Bon March&eacute;"),
                  ("Perfect for", "Return visitors, families, food lovers")],
    },
    "jk-place-paris": {
        "eyebrow": "Rue de Lille, Paris",
        "facts": [("Neighborhood", "Rue de Lille, 7th"),
                  ("Style", "Boutique mansion (J.K. Place)"),
                  ("Rooms", "29, the largest J.K. Place"),
                  ("Perfect for", "Couples, return visitors, being known by name")],
    },
    "st-clement-london": {
        "eyebrow": "The Strand, London",
        "slides": ["loft-living", "loft-library", "room", "bed", "bathroom-tub",
                   "lounge-view", "bar", "dining-room"],
        "rank": "My value pick of 25+ London hotels",
        "facts": [("Neighborhood", "Temple, on the Strand"),
                  ("Opened", "2026, by Nick Jones"),
                  ("Rooms", "105 keys, including 15 River Lofts"),
                  ("Perfect for", "Value seekers, couples, theater lovers")],
    },
    "the-dorchester-london": {
        "slides": ["bedroom", "suite-bedroom", "promenade", "suite-bathtub",
                   "grill-chandelier", "bar-lounge", "exterior-christmas"],
        "facts": [("Neighborhood", "Park Lane, Mayfair"),
                  ("Style", "Renovated Park Lane grande dame"),
                  ("Dining", "Alain Ducasse, three Michelin stars"),
                  ("Perfect for", "Afternoon tea lovers, food lovers, celebrations")],
    },
    "the-emory-london": {
        "slides": ["HERO", "sofa-park-view", "bedroom", "suite-dining", "bathroom-tub",
                   "bathroom-vanity", "spa-pool"],
        "facts": [("Neighborhood", "Knightsbridge, on Hyde Park"),
                  ("Style", "All-suite modern landmark"),
                  ("Rooms", "60 suites, from 50 square meters"),
                  ("Perfect for", "Privacy-seekers, wellness travelers, anyone who wants space in London")],
    },
}

COUNTRIES = ("Italy|England|Greece|France|Mexico|Japan|South Africa|Kenya|Switzerland|Indonesia|"
             "Australia|Tanzania|Botswana|Spain|Montenegro|USA|United States")
CITY_WORDS = {"Rome": ["Rome", "Roma"], "Florence": ["Florence", "Firenze"],
              "Venice": ["Venice", "Venezia"]}
VIDEO_PLACES = ("Rome", "Venice", "Amalfi", "Positano", "Ravello")

GOOD = ("view", "suite", "terrace", "loft", "pool", "bedroom", "room", "bed", "lake", "sea",
        "garden", "canal", "park", "balcony", "sunset", "villa", "facade")
BAD = ("lobby", "gym", "entrance", "exterior", "drawer", "vanity", "kit", "sign", "plan",
       "corridor", "hallway", "detail", "bedside", "curtain", "amenit", "menu", "weights", "racks")

CHEV_PREV = ('<svg viewBox="0 0 26 40" aria-hidden="true"><path d="M22 2 4 20l18 18" fill="none" '
             'stroke="currentColor" stroke-width="1.5"/></svg>')
CHEV_NEXT = ('<svg viewBox="0 0 26 40" aria-hidden="true"><path d="M4 2l18 18L4 38" fill="none" '
             'stroke="currentColor" stroke-width="1.5"/></svg>')


class Skip(Exception):
    pass


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def img_size(src):
    try:
        from PIL import Image
        with Image.open(ROOT / src.lstrip("/")) as im:
            return im.size
    except Exception:
        return None


def trim_fact(label, value):
    v = re.sub(r"\s*\([^)]*\)", "", value).strip()
    v = re.sub(r",\s*(Italy|England|London)$", "", v)
    if label.lower() == "perfect for":
        parts = [p.strip() for p in v.split(",")]
        return ", ".join(parts[:3])
    if len(v) > 64:
        for sep, least in ((":", 8), (";", 8), (",", 14)):
            head = v.split(sep)[0].strip()
            if least <= len(head) < len(v):
                return head
    return v


def split_standfirst(verdict):
    """Return (plain, italic, leftover deck). Works on the page's own verdict copy."""
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z&])", verdict.strip())
    lead, rest = [], list(sentences)
    while rest and (not lead or len(" ".join(lead + [rest[0]])) <= 170):
        lead.append(rest.pop(0))
    deck = " ".join(rest)
    if len(lead) > 1:
        plain, ital = " ".join(lead[:-1]), lead[-1]
    else:
        s = lead[0]
        # Break at a real clause (", with ...", ", and ..."), not in the middle of a list.
        cuts = [m.start() for m in re.finditer(r", (?=(?:and|with|but|for|where|so|plus|without|while) )", s)]
        colon = s.find(": ")
        plain, ital = s, ""
        if cuts and len(s[:cuts[-1]].split()) >= 3 and len(s[cuts[-1]:].split()) >= 4:
            plain, ital = s[:cuts[-1] + 1], s[cuts[-1] + 2:]
        elif colon > 0 and len(s[colon:].split()) >= 3:
            plain, ital = s[:colon + 1], s[colon + 2:]
    if "<" not in plain + ital:  # keep hyphenated words on one line
        nb = lambda t: re.sub(r"\b(\w+(?:-\w+)+)\b", r'<span class="cn-nb">\1</span>', t)
        plain, ital = nb(plain), nb(ital)
    return plain, ital, deck


def place_bits(slug, name, kind, loc, facts_raw):
    """Eyebrow place and the H1, from the page's own location line."""
    loc = re.sub(r",\s*(" + COUNTRIES + r")$", "", loc).strip()
    parts = [p.strip() for p in loc.split(",") if p.strip()]
    city = parts[0] if parts[-1] == "Amalfi Coast" else parts[-1]
    place = loc if len(parts) <= 2 else f"{parts[0]}, {parts[-1]}"
    if city == "London":
        hood = dict(facts_raw).get("Neighborhood", "")
        hp = [p.strip() for p in hood.split(",")
              if p.strip() and p.strip() != "London" and not re.match(r"(\d|on |near )", p.strip())]
        place = f"{hp[-1]}, London" if hp else "London"
    for word in CITY_WORDS.get(city, [city]):
        if re.search(rf"\b{re.escape(word)}\b", name):
            h1 = re.sub(rf"\b{re.escape(word)}\b", f"<i>{word}</i>", _esc(name, quote=False), count=1)
            break
    else:
        h1 = f"{_esc(name, quote=False)}, <i>{city}</i>"
    return place, h1


def parse(slug):
    src = (ROOT / "hotels" / f"{slug}.html").read_text()
    hero = re.search(r'<header class="hero".*?</header>', src, re.S)
    if not hero:
        raise Skip("no hero block")
    h = hero.group(0)
    eb = re.search(r'<p class="eyebrow">(.*?)</p>', h, re.S)
    eb_parts = [p.strip() for p in text(eb.group(1)).split("·")] if eb else []
    if not eb_parts:
        raise Skip("no eyebrow")
    # Review / Preview are first-hand. Records and guides are not, and never get the
    # "stayed at or toured" disclosure line.
    kind = {"Hotel review": "Review", "Hotel preview": "Preview", "Hotel record": "Hotel record",
            "Hotel Guides": "Hotel guide", "Suite record": "Suite"}.get(eb_parts[0])
    if not kind:
        raise Skip(f"unknown page type ({eb_parts[0]})")
    visit = next((x for x in eb_parts[1:-1] if re.match(r"(Stayed|Visited|Toured|Hard-hat)", x)), "")
    loc = eb_parts[-1]
    name = re.sub(r"\s+(review|preview)$", "", text(re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1)))
    stamp = re.search(r'<p class="stamp"[^>]*>(.*?)</p>', h, re.S)
    stamp = text(stamp.group(1)) if stamp else ""
    title = text(re.search(r"<title>(.*?)</title>", src, re.S).group(1))

    hb = re.compile(r'\s*<section class="section">\s*<div class="container hb-intro">').match(src, hero.end())
    if hb:
        body = parse_hb(src, hero, h)
    else:
        body = parse_std(src, hero)

    figs = []
    for m in re.finditer(r"<figure(?! class=\"swk-quote)[^>]*>\s*(<img [^>]*>)\s*(?:<figcaption[^>]*>(.*?)</figcaption>)?\s*</figure>",
                         src[hero.end():], re.S):
        tag, cap = m.group(1), (m.group(2) or "").strip()
        fsrc = attr(tag, "src")
        if not fsrc or not fsrc.startswith("/") or not (ROOT / fsrc.lstrip("/")).exists():
            continue
        w, hh = attr(tag, "width"), attr(tag, "height")
        size = (int(w), int(hh)) if w and hh else img_size(fsrc)
        if not size:
            continue
        pos = re.search(r"object-position:\s*([^;\"]+)", attr(tag, "style") or "")
        figs.append({"src": fsrc, "alt": attr(tag, "alt") or "", "w": size[0], "h": size[1],
                     "cap": cap, "pos": pos.group(1).strip() if pos else None})

    hero_media = None
    vid = re.search(r"<video[^>]*>.*?</video>", h, re.S)
    himg = re.search(r'<img class="hero-img"[^>]*>', h)
    if vid:
        hero_media = {"video": vid.group(0)}
    elif himg and (ROOT / attr(himg.group(0), "src").lstrip("/")).exists():
        tag = himg.group(0)
        size = img_size(attr(tag, "src")) or (1600, 1000)
        pos = re.search(r"object-position:\s*([^;\"]+)", attr(tag, "style") or "")
        hero_media = {"src": attr(tag, "src"), "alt": attr(tag, "alt") or "", "w": size[0], "h": size[1],
                      "cap": "", "pos": pos.group(1).strip() if pos else None}

    body.update({"src": src, "start": hero.start(), "kind": kind, "visit": visit, "loc": loc, "name": name,
                 "title": title, "figs": figs, "hero": hero_media})
    body.setdefault("stamp", stamp)
    return body


def parse_hb(src, hero, h):
    """The hand-built "hotel brief" layout: sub line and stats in the hero, deck and facts side by side."""
    sec = re.compile(r'\s*<section class="section">\s*<div class="container hb-intro">\s*<div class="reveal">(.*?)</div>'
                     r'\s*<div class="reveal">\s*<dl class="kv">(.*?)</dl>\s*</div>\s*</div>\s*</section>', re.S).match(src, hero.end())
    sub = re.search(r'<p class="sub"[^>]*>(.*?)</p>', h, re.S)
    if not sec or not sub:
        raise Skip("hotel-brief layout not as expected")
    paras = re.findall(r"<p[^>]*>(.*?)</p>", sec.group(1), re.S)
    if "<div" in sec.group(1) or not paras:
        raise Skip("hotel-brief intro has nested blocks")
    intro = "".join(f"<p>{x.strip()}</p>" for x in paras)
    kv = []
    for k, v in re.findall(r"<dt>(.*?)</dt><dd[^>]*>(.*?)</dd>", sec.group(2), re.S):
        k, v = text(k), v.strip()
        if k.lower() == "perfect for":
            k = "Perfect for"
        elif k.lower() == "my ranking":
            k, v = "My ranking", re.sub(r"\s*(&rarr;|→)", "", v)
        elif k.lower() == "featured in":
            k, v = "My ranking", re.sub(r">\s*", ">Featured in ", re.sub(r"\s*(&rarr;|→)", "", v), count=1)
        elif text(v).endswith("→"):
            continue  # a link to a guide, not a fact
        kv.append((k, v))
    end, perks = sec.end(), ""
    ps = re.compile(r'\s*<section class="section"[^>]*>\s*<div class="container"[^>]*>\s*(<div class="swk-perks".*?</div>)'
                    r'\s*</div>\s*</section>', re.S).match(src, end)
    if ps:
        perks, end = ps.group(1), ps.end()
    stats = re.search(r'<p class="hb-stats"[^>]*>(.*?)</p>', h, re.S)
    return {"end": end, "tail_open": False, "verdict": sub.group(1).strip(), "kv": kv, "perks": perks,
            "intro": intro, "moved": "", "stamp": text(stats.group(1)) if stats else ""}


def parse_std(src, hero):
    # Section one: verdict, key facts, perks box.
    sec1 = re.compile(r'\s*<section class="section">\s*<div class="container">\s*<div class="verdict.*?</section>',
                      re.S).match(src, hero.end())
    if not sec1:
        raise Skip("verdict section not where expected")
    s1 = sec1.group(0)
    verdict = re.search(r'class="verdict[^"]*">\s*<p>(.*?)</p>', s1, re.S).group(1).strip()
    kv = re.search(r'<dl class="kv[^"]*"[^>]*>(.*?)</dl>', s1, re.S)
    kv_rows = re.findall(r"<dt>(.*?)</dt><dd[^>]*>(.*?)</dd>", kv.group(1), re.S) if kv else []
    perks = re.search(r'<div[^>]*border:1px solid var\(--brass\)[^>]*>.*?</div>', s1, re.S)
    perks = perks.group(0) if perks else ""
    client = re.search(r'<figure class="swk-tm".*?</figure>', s1, re.S)  # "From a client" card
    client = client.group(0) if client else ""

    # Section two: the review intro.
    sec2 = re.compile(r'\s*<section class="section">\s*<div class="container">(.*?)'
                      r'<div class="reveal" style="max-width:62ch;">(.*?)</div>', re.S).match(src, sec1.end())
    if not sec2:
        raise Skip("review intro not where expected")
    dropped, intro = sec2.group(1), sec2.group(2).strip()
    if "<div" in intro:
        raise Skip("review intro has nested blocks")
    dropped = re.sub(r'<div class="sec-head.*?</div>', "", dropped, flags=re.S)
    moved = re.search(r'<div class="photos"[^>]*>.*?</div>', dropped, re.S)  # a gallery above the intro moves below it
    moved = moved.group(0) if moved else ""
    if re.search(r"<(img|figure|p|ul|dl)\b", dropped.replace(moved, "")):
        raise Skip("content between section head and intro")
    intro = re.sub(r'<p style="margin-bottom:16px;">', "<p>", intro)
    tail = re.compile(r"\s*</div>\s*</section>").match(src, sec2.end())  # nothing left in the section
    end = tail.end() if tail else sec2.end()

    return {"end": end, "tail_open": not tail, "verdict": verdict,
            "kv": [(text(a), b.strip()) for a, b in kv_rows], "perks": perks, "client": client, "intro": intro,
            "moved": moved}


def pick_slides(p, ov):
    by_name = {Path(f["src"]).stem: f for f in p["figs"]}
    hero = p["hero"]
    if "slides" in ov:
        out = []
        for n in ov["slides"]:
            if n == "HERO":
                out.append(hero)
            elif n in by_name:
                out.append(by_name[n])
            else:
                raise Skip(f"override slide {n} not on page")
        return out

    def score(f):
        key = (Path(f["src"]).stem + " " + text(f["cap"])).lower()
        s = sum(2 for g in GOOD if g in key) - sum(3 for b in BAD if b in key)
        return s + (2 if f["w"] > f["h"] else 0)

    seen, gallery = set(), []
    for f in p["figs"]:
        if f["src"] not in seen and not (hero and f["src"] == hero.get("src")):
            seen.add(f["src"])
            gallery.append(f)
    room = MAX_SLIDES - (1 if hero else 0)
    keep = sorted(gallery, key=score, reverse=True)[:room]
    keep = [f for f in gallery if f in keep]  # back to page order
    if not hero and keep:  # no hero media: lead with the best landscape frame
        best = max(keep, key=score)
        keep.remove(best)
        keep.insert(0, best)
    out = ([hero] if hero else []) + keep
    # hotel-supplied photos (Fora portal) top up thin carousels, after the page's own
    for e in EXTRA.get(p.get("slug", ""), []):
        if len(out) >= MAX_SLIDES:
            break
        out.append({"src": e["src"], "alt": e.get("alt", ""), "cap": e.get("cap", ""),
                    "w": e["w"], "h": e["h"]})
    return out


def slide_html(f, n, total):
    hidden = "" if n == 0 else " hidden"
    label = f'role="group" aria-roledescription="slide" aria-label="{n + 1} of {total}"'
    if "video" in f:
        v = re.sub(r'class="hero-img"', 'class="cn-video"', f["video"])
        return f'<figure class="cn-slide is-video" {label} data-caption=""{hidden}>{v}</figure>'
    cap_attr = _esc(text(f["cap"]), quote=True)
    load = 'fetchpriority="high" decoding="async"' if n == 0 else 'loading="lazy" decoding="async"'
    style = f' style="object-position:{f["pos"]}"' if f.get("pos") else ""
    cls = "cn-slide is-portrait" if f["h"] > f["w"] else "cn-slide"
    return (f'<figure class="{cls}" {label} data-caption="{cap_attr}"{hidden}>'
            f'<img src="{f["src"]}" alt="{f["alt"]}" width="{f["w"]}" height="{f["h"]}" {load}{style}></figure>')


def build(slug):
    p = parse(slug)
    ov = OVERRIDES.get(slug, {})
    notes = []
    name = p["name"]

    kv = dict(p["kv"])
    facts_raw = [(k, text(v)) for k, v in p["kv"]
                 if k.lower() not in ("my ranking", "visited", "stayed", "toured")]
    place, h1 = place_bits(slug, name, p["kind"], p["loc"], facts_raw)
    place = ov.get("eyebrow", place)

    # Byline. Where the page says it was a stay, it is a stay.
    visit = p["visit"]
    said = " ".join(text(kv.get(k, "")) for k in ("Visited", "Stayed", "Toured"))
    if visit.startswith("Visited") and (re.search(r"\bStay\b", p["title"]) or said.startswith("Stayed")
                                        or "Stayed" in kv):
        visit = visit.replace("Visited", "Stayed", 1)
        notes.append("byline set to Stayed (page title or facts say stay)")
    if not visit:
        m = re.match(r"(Stayed|Toured|Visited)\b.*?((?:[A-Z][a-z]+ )?\d{4})", said.strip())
        if m:
            visit = f"{m.group(1)} {m.group(2)}"
            notes.append("byline date taken from the key facts")
        else:
            notes.append("no visit date on page")
    if slug in STAYED and not visit:
        visit = "Stayed"
        notes.append("marked Stayed on Keith's word, no date yet")
    firsthand = p["kind"] in ("Review", "Preview") or bool(visit)
    kind = "Review" if (p["kind"] in ("Suite", "Hotel record") and visit) else p["kind"]
    if not firsthand:
        notes.append("not marked as visited: no disclosure line")
    byline = "By Keith Pence" + (f" &middot; {_esc(visit)}" if visit else "")

    rank_html = ""
    if "My ranking" in kv:
        a = re.search(r'href="([^"]+)"', kv["My ranking"])
        rank = re.sub(r"\s*·\s*[^·]*guide$", "", text(kv["My ranking"]))
        rank = ov.get("rank", rank)
        rank_html = (f'<a href="{a.group(1)}">{_esc(rank, quote=False)}</a>' if a
                     else f'<span class="cn-rank">{_esc(rank, quote=False)}</span>')
    else:
        notes.append("no ranking line on page (byline right side empty)")

    plain, ital, deck = split_standfirst(p["verdict"])
    standfirst = plain + (f" <i>{ital}</i>" if ital else "")
    if not ital:
        notes.append("standfirst has no second clause to italicize")
    deck_html = f'<p class="cn-deck">{deck}</p>' if deck else ""

    if "facts" in ov:
        facts = ov["facts"]
    else:
        core = ("neighborhood", "where", "region", "style", "the feel", "rooms", "size", "perfect for",
                "the palazzo", "the estate")
        facts = [(k, trim_fact(k, v)) for k, v in facts_raw if k.lower() in core]
        if len(facts) < 3:
            facts = [(k, trim_fact(k, v)) for k, v in facts_raw]
        rooms = re.search(r"(?:^|·)\s*(\d+) (Rooms|Keys|Suites)( & Suites)?", p["stamp"])
        if rooms and len(facts) < 4 and not any(k.lower() in ("rooms", "size") for k, _ in facts):
            val = f"{rooms.group(1)} {rooms.group(2).lower()}" + (" and suites" if rooms.group(3) else "")
            facts.insert(max(len(facts) - 1, 0), ("Rooms", val))
        facts = facts[:4]
        if len(facts) < 4:
            notes.append(f"only {len(facts)} key facts on page")
    facts_html = "".join(f"<div><dt>{_esc(k, quote=False)}</dt><dd>{_esc(v, quote=False)}</dd></div>"
                         for k, v in facts)

    p["slug"] = slug
    slides = pick_slides(p, ov)
    total = len(slides)
    if total == 0:
        notes.append("NO PHOTOS: no carousel")
    elif total < 5:
        notes.append(f"only {total} slide{'s' if total != 1 else ''}")
    lead_video = bool(slides) and "video" in slides[0]
    if lead_video:
        notes.append("video is slide 1")
    portrait = sum(1 for f in slides if "video" not in f and f["h"] > f["w"])
    if portrait:
        notes.append(f"{portrait} portrait slide{'s' if portrait != 1 else ''}")
    blank = sum(1 for f in slides if "video" not in f and not text(f["cap"]))
    if blank:
        notes.append(f"{blank} slide{'s' if blank != 1 else ''} without a caption")

    carousel = ""
    if slides:
        first_cap = "" if lead_video else slides[0]["cap"]
        arrows = (f'<button type="button" class="cn-arw cn-prev" aria-label="Previous photo">{CHEV_PREV}</button>\n'
                  f'<button type="button" class="cn-arw cn-next" aria-label="Next photo">{CHEV_NEXT}</button>'
                  if total > 1 else "")
        counter = f'<p class="cn-counter">01 / {total:02d}</p>' if total > 1 else ""
        carousel = f'''<section class="cn-carousel" aria-roledescription="carousel" aria-label="Photos of {_esc(name, quote=True)}">
<div class="cn-stage">
{"".join(slide_html(f, n, total) for n, f in enumerate(slides))}
{arrows}
</div>
<div class="cn-capbar"><p class="cn-caption" aria-live="polite">{first_cap}</p>{counter}</div>
</section>'''

    perks_html = f'<div class="cn-perks">{p["perks"]}</div>' if p["perks"] else ""
    if p["tail_open"]:
        reopen = '<section class="section"> <div class="container"> ' + p["moved"]
    else:
        reopen = f'<section class="section"> <div class="container"> {p["moved"]} </div> </section>' if p["moved"] else ""
    front = f'''<header class="cn-title"><div class="container">
<p class="cn-eyebrow">{kind} &middot; {_esc(place, quote=False)}</p>
<h1 class="cn-h1">{h1}</h1>
{'<p class="cn-disclosure">' + SOFT_DISCLOSURE.get(slug, DISCLOSURE) + '</p>' if firsthand else ''}
</div></header>
{carousel}
<div class="container cn-byline-wrap"><div class="cn-byline"><span>{byline}</span>{rank_html}</div></div>
<article class="cn-col">
<p class="cn-standfirst">{standfirst}</p>{deck_html}
<dl class="cn-facts cn-facts-{len(facts)}">{facts_html}</dl>
<div class="cn-body">{p["intro"]}</div>
{p.get("client", "")}
{perks_html}
</article>
{reopen}'''

    src = p["src"]
    out = src[:p["start"]] + front + src[p["end"]:]

    # Head: keep title/meta/canonical, add noindex, preload the first slide, load the scoped assets.
    if not LIVE:
        out = re.sub(r'<meta name="robots"[^>]*>', "", out)
        out = out.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow"><meta name="viewport"', 1)
    out = re.sub(r'<link rel="preload" as="image" href="[^"]+"[^>]*>', "", out, count=1)
    first = ""
    if slides:
        first = attr(slides[0]["video"], "poster") if lead_video else slides[0]["src"]
    preload = f'<link rel="preload" as="image" href="{first}" fetchpriority="high">' if first else ""
    out = out.replace("</head>", preload + '<link rel="stylesheet" href="/cn-front.css">'
                                           '<script defer src="/js/cn-front.js"></script></head>', 1)
    out, n = re.subn(r"<body(?=[ >])", '<body data-cn="1"', out, count=1)
    m = re.search(r'<body data-cn="1"([^>]*)>', out)
    if n != 1 or not m:
        raise Skip("could not tag body")
    rest = m.group(1)
    if 'class="' in rest:
        new = "<body" + rest.replace('class="', 'class="cn-front ', 1) + ">"
    else:
        new = '<body class="cn-front"' + rest + ">"
    out = out.replace(m.group(0), new, 1)

    # Sibling-relative links (the-emory-london.html) would break one folder down.
    if not LIVE:
        out = re.sub(r'href="(?!/|#|https?:|mailto:|tel:)([^"]+\.html)"', r'href="/hotels/\1"', out)

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{slug}.html").write_text(out)
    return {"slug": slug, "name": name, "firsthand": firsthand, "place": place, "slides": total, "video": lead_video,
            "byline": text(byline), "notes": notes}


GROUPS = ("London", "Italy", "Rome, Venice and Amalfi", "Greece", "Rest of the world", "Not visited (records and guides)")


def group_of(loc, firsthand):
    if not firsthand:
        return GROUPS[5]
    if "London" in loc:
        return "London"
    if any(w in loc for w in VIDEO_PLACES):
        return "Rome, Venice and Amalfi"
    if re.search(r"Italy|Florence$", loc):
        return "Italy"
    if re.search(r"Greece|Crete", loc):
        return "Greece"
    return GROUPS[4]


def targets():
    for f in sorted((ROOT / "hotels").glob("*.html")):
        s = f.read_text()
        eb = re.search(r'<header class="hero".*?<p class="eyebrow">(.*?)</p>', s, re.S)
        if not eb:
            continue
        yield f.stem, text(eb.group(1)).split("·")[-1].strip()


def write_index(done, skipped):
    groups = {}
    for d in done:
        groups.setdefault(d["group"], []).append(d)
    rows = []
    for g in GROUPS:
        if g not in groups:
            continue
        rows.append(f'<h2>{g} <span>{len(groups[g])} pages</span></h2><ul>')
        for d in groups[g]:
            note = "; ".join(d["notes"])
            rows.append(f'<li><a href="/hotels/_preview/{d["slug"]}.html">{_esc(d["name"])}</a>'
                        f'<span class="m">{d["slides"]} slides &middot; {_esc(d["byline"])}</span>'
                        f'<span class="n">{_esc(note)}</span></li>')
        rows.append("</ul>")
    if skipped:
        rows.append(f"<h2>Not built <span>{len(skipped)} pages</span></h2><ul>")
        rows += [f'<li><a href="/hotels/{s}.html">{s}</a><span class="n">{_esc(why)}</span></li>'
                 for s, why in skipped]
        rows.append("</ul>")
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Review front previews</title>
<link rel="stylesheet" href="/assets/athens-excursions.BH3h5UD9.css">
<style>main{{max-width:980px;margin:0 auto;padding:56px 24px 96px}}h1{{font-family:var(--display);font-weight:400;font-size:56px;line-height:1}}
h2{{font-family:var(--stamp);font-weight:400;font-size:14px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass);margin:48px 0 8px}}
h2 span{{color:var(--ash)}}ul{{list-style:none;margin:0;padding:0;border-top:1px solid var(--hairline)}}
li{{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:2px 20px;padding:12px 0;border-bottom:1px solid var(--hairline)}}
li a{{font-size:19px}}.m{{font-size:15px;color:var(--ash)}}.n{{grid-column:1/-1;font-size:15px;color:var(--ash);font-style:italic}}
.n:empty{{display:none}}@media(max-width:700px){{li{{grid-template-columns:1fr}}}}</style></head>
<body><main><p class="eyebrow">Test only &middot; not indexed</p><h1>Review front <i>previews</i></h1>
{"".join(rows)}</main></body></html>'''
    (OUT / "index.html").write_text(page)


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    done, skipped = [], []
    for slug, loc in targets():
        if only and slug not in only:
            continue
        try:
            d = build(slug)
            d["group"] = group_of(loc, d["firsthand"])
            done.append(d)
        except Skip as e:
            skipped.append((slug, str(e)))
    if not only and not LIVE:
        write_index(done, skipped)
    if not LIVE:
        (OUT / "_report.json").write_text(json.dumps({"done": done, "skipped": skipped}, indent=1))
    for d in done:
        print(f'{d["group"][:6]:6} {d["slug"]:44} {d["slides"]} slides  {d["byline"][15:]:28} {"; ".join(d["notes"])}')
    for s, why in skipped:
        print(f"SKIP   {s:44} {why}")
    print(len(done), "built,", len(skipped), "skipped")
