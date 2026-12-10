"""Build /ig.html, the Instagram link-in-bio page.

The page mirrors the @suiteswithkeith grid: each tile is a post, and tapping it
opens the page on this site that the post is about.

To add a post: put a new entry at the TOP of POSTS (below the pinned ones),
then run  python3 tools/build_ig_page.py  from the repo root.

Thumbnails are cropped to 4:5 and saved small in images/ig/<slug>.jpg so the
page stays fast on a phone. To use the actual Instagram cover instead of a site
photo, export the cover from Instagram/Canva, save it anywhere in the repo and
point "img" at it (any size or ratio; it gets cropped and shrunk).
"""
from html import escape
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
THUMB_DIR = ROOT / "images" / "ig"
THUMB_W, THUMB_H = 480, 600

# Pinned posts first (same order as on Instagram), then newest to oldest.
# focus: where to crop, as (x, y) from 0 to 1. Default is the centre.
POSTS = [
    dict(slug="greek-islands-real-trip", pinned=True, kicker="A real trip",
         title="The Greek Islands", url="/greece-collection.html",
         img="images/islands/cover.jpg"),
    dict(slug="meet-keith", pinned=True, kicker="Start here",
         title="Meet Keith", url="/about.html",
         img="images/personal/keith-portrait-garden.jpg", focus=(0.5, 0.3)),
    dict(slug="northern-italy-real-trip", pinned=True, kicker="A real trip",
         title="Northern Italy", url="/sample-itinerary-italy.html",
         img="images/venice/rialto-grand-canal.jpg"),

    dict(slug="best-hotels-2026", kicker="2026 awards",
         title="The best hotels of 2026", url="/best-of-2026.html",
         img="images/hotels/airelles-versailles-le-grand-controle/keith-hall-of-mirrors.jpg",
         focus=(0.5, 0.45)),
    dict(slug="le-grand-controle", kicker="Versailles",
         title="Le Grand Contrôle",
         url="/hotels/airelles-versailles-le-grand-controle.html",
         img="images/hotels/airelles-versailles-le-grand-controle/palace-orangerie-sunset.jpg"),
    dict(slug="greece-private-boat", kicker="Greece by boat",
         title="The best day of your trip", url="/private-boat-transfers.html",
         img="images/transfers/private-boat-hero.jpg"),
    dict(slug="st-clement", kicker="London, new",
         title="St. Clement", url="/hotels/st-clement-london.html",
         img="images/hotels/st-clement/lounge-fireplace.jpg"),
    dict(slug="london-hard-hat-tours", kicker="Hard-hat tour",
         title="Cambridge House vs Admiralty Arch",
         url="/waldorf-astoria-admiralty-arch-vs-cambridge-house.html",
         img="images/hotels/cambridge-house/hard-hat-facade.jpg"),
    dict(slug="rosewood-blue-palace", kicker="Now open",
         title="Greece’s first Rosewood", url="/hotels/rosewood-blue-palace-crete.html",
         img="images/hotels/rosewood-blue-palace/rosewood-blue-palace-crete-pool-terrace.jpg"),
    dict(slug="why-an-advisor", kicker="New here?",
         title="It’s not the perks", url="/planning-with-swk.html",
         img="images/proposals/lake-como/passalacqua/garden-car-film.jpg"),
    dict(slug="napa-which-hotel", kicker="Napa & Sonoma",
         title="Which hotel should you book?", url="/napa-sonoma.html",
         img="images/personal/napa-sunset-path.jpg"),
    dict(slug="napa-top-9", kicker="Reel",
         title="The top 9 hotels in Napa & Sonoma", url="/napa-sonoma.html",
         img="video/napa-hero-poster.jpg"),
    dict(slug="napa-sonoma-collection", kicker="Out now",
         title="Napa & Sonoma Collection", url="/napa-sonoma-collection.html",
         img="images/napa/collection-cover.jpg"),
    dict(slug="santorini-best-9", kicker="Ranked",
         title="The 9 best hotels in Santorini", url="/santorini-hotels-ranked.html",
         img="images/personal/canaves-oia-user-1.jpg"),
    dict(slug="dream-greece-honeymoon", kicker="Zero ferries",
         title="My dream Greece honeymoon", url="/greece-honeymoon.html",
         img="images/personal/santorini-rooftop.jpg"),
    dict(slug="napa-ranked-by-tucker", kicker="Tucker’s picks",
         title="Wine country, dog-friendly", url="/napa-sonoma-collection.html",
         img="images/napa/meadowood-1.jpg"),
    dict(slug="greek-island-matrix", kicker="The guide",
         title="The Greek Island Matrix", url="/greek-island-matrix.html",
         img="images/personal/santorini-window.jpg"),
    dict(slug="italy-toured-in-person", kicker="Italy",
         title="Where to stay in Italy", url="/italy.html",
         img="images/lake-como/grand-hotel-tremezzo/floating-pool-film.jpg"),
]

PORTAL = "https://trips.foratravel.com/suites-with-keith/book"

QUICK_LINKS = [
    ("Working with SWK", "/planning-with-swk.html", "working_with_swk", True),
    ("The best hotels of 2026", "/best-of-2026.html", "best_of_2026", False),
    ("The Greece Collection", "/greece-collection.html", "greece_collection", False),
    ("Where to stay in Italy", "/italy.html", "italy", False),
    ("Private boat transfers", "/private-boat-transfers.html", "boats", False),
]


def make_thumb(post):
    src = ROOT / post["img"]
    out = THUMB_DIR / f"{post['slug']}.jpg"
    im = Image.open(src)
    im = ImageOps.exif_transpose(im).convert("RGB")
    im = ImageOps.fit(im, (THUMB_W, THUMB_H), Image.LANCZOS,
                      centering=post.get("focus", (0.5, 0.5)))
    im.save(out, "JPEG", quality=78, progressive=True)
    return f"/images/ig/{post['slug']}.jpg"


def tile(post, i):
    thumb = make_thumb(post)
    pin = '<span class="ig-pin">Pinned</span>' if post.get("pinned") else ""
    loading = "eager" if i < 6 else "lazy"
    return (
        f'<a class="ig-tile" href="{escape(post["url"])}" '
        f'data-gtag-label="ig_{post["slug"].replace("-", "_")}" data-gtag-location="ig_grid">'
        f'<span class="ig-img"><img src="{thumb}" alt="" width="{THUMB_W}" height="{THUMB_H}" '
        f'loading="{loading}" decoding="async">{pin}</span>'
        f'<span class="ig-cap"><span class="ig-k">{escape(post["kicker"])}</span>'
        f'<span class="ig-t">{escape(post["title"])}</span></span></a>'
    )


def quick(label, href, key, primary):
    cls = "ig-btn ig-btn-primary" if primary else "ig-btn"
    return (f'<a class="{cls}" href="{href}" data-gtag-label="ig_link_{key}" '
            f'data-gtag-location="ig_links">{escape(label)}</a>')


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@suiteswithkeith | Suites With Keith</title>
<meta name="description" content="Every Suites With Keith Instagram post, linked to the full review, guide or comparison on the site.">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://suiteswithkeith.com/ig.html">
<meta property="og:title" content="@suiteswithkeith">
<meta property="og:description" content="Tap any post to read the full piece.">
<meta property="og:image" content="https://suiteswithkeith.com/images/islands/cover.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Newsreader:ital,opsz,wght@0,6..72,400;1,6..72,400&display=swap">
<link rel="stylesheet" href="/assets/plaster-shadow.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0J39101CS2"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-0J39101CS2');
</script>
<style>
*{box-sizing:border-box}
html,body{margin:0;background:#F2EFE6;color:#1F201A}
body{font-family:'Newsreader',Georgia,serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
.ig-wrap{max-width:640px;margin:0 auto;padding:0 0 56px}
.ig-head{padding:40px 20px 28px;text-align:center}
.ig-mark{display:inline-flex;align-items:center;gap:10px;text-decoration:none;font-family:'Instrument Serif',Georgia,serif;font-size:22px}
.ig-mark svg text{font-family:'Instrument Serif',Georgia,serif}
.ig-handle{margin:14px 0 0;font-family:'Instrument Serif',Georgia,serif;font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:#836229}
.ig-h1{font-family:'Instrument Serif',Georgia,serif;font-weight:400;font-size:clamp(2.1rem,8vw,2.8rem);line-height:1.04;margin:14px 0 0}
.ig-h1 em{font-style:italic}
.ig-sub{margin:12px auto 0;max-width:34ch;font-size:1.02rem;line-height:1.55;color:#65665C}
.ig-book{display:block;margin:0 20px 10px;padding:22px 22px 20px;background:#161712;color:#F2EFE6;text-decoration:none;text-align:center}
.ig-book-k{display:block;font-family:'Instrument Serif',Georgia,serif;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:#BE975A}
.ig-book-h{display:block;margin-top:6px;font-family:'Instrument Serif',Georgia,serif;font-size:1.9rem;line-height:1.05}
.ig-book-h em{font-style:italic}
.ig-book-p{display:block;margin:10px auto 0;max-width:34ch;font-size:.98rem;line-height:1.5;color:#9A9B90}
.ig-book-go{display:inline-block;margin-top:16px;padding:12px 18px;background:#4A5040;font-family:'Instrument Serif',Georgia,serif;font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:#F2EFE6}
.ig-book:hover .ig-book-go{background:#3B4033}
.ig-links{display:grid;gap:8px;padding:0 20px 32px}
.ig-btn{display:block;padding:15px 18px;border:1px solid rgba(22,23,18,.32);text-align:center;text-decoration:none;font-family:'Instrument Serif',Georgia,serif;font-size:14px;letter-spacing:.18em;text-transform:uppercase;color:#1F201A;background:#FBFAF6}
.ig-btn:hover{border-color:#1F201A}
.ig-btn-primary{background:#4A5040;border-color:#4A5040;color:#F2EFE6}
.ig-btn-primary:hover{background:#3B4033;border-color:#3B4033}
.ig-grid-head{display:flex;justify-content:space-between;align-items:baseline;padding:0 20px 12px;border-top:1px solid rgba(22,23,18,.15);padding-top:22px;font-family:'Instrument Serif',Georgia,serif;font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:#65665C}
.ig-grid-head b{font-weight:400;color:#836229}
.ig-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px}
.ig-tile{display:block;text-decoration:none;background:#161712;color:#F2EFE6}
.ig-img{position:relative;display:block;aspect-ratio:4/5;overflow:hidden;background:#22231C}
.ig-img img{display:block;width:100%;height:100%;object-fit:cover}
.ig-pin{position:absolute;top:6px;left:6px;padding:3px 6px;background:#161712;color:#F2EFE6;font-family:'Instrument Serif',Georgia,serif;font-size:10px;letter-spacing:.16em;text-transform:uppercase}
.ig-cap{display:block;padding:8px 8px 10px;min-height:68px}
.ig-k{display:block;font-family:'Instrument Serif',Georgia,serif;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#BE975A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ig-t{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-top:3px;font-family:'Instrument Serif',Georgia,serif;font-size:15px;line-height:1.12}
.ig-tile:hover .ig-t{color:#BE975A}
.ig-foot{padding:36px 20px 0;text-align:center;font-size:.95rem;color:#65665C;line-height:1.7}
.ig-foot a{color:#836229}
@media(min-width:560px){.ig-t{font-size:17px}.ig-k{font-size:11px}.ig-cap{padding:10px 10px 12px}}
</style>
</head>
<body>
<main class="ig-wrap">
  <header class="ig-head">
    <a class="ig-mark" href="/index.html" data-gtag-label="ig_home" data-gtag-location="ig_header"><svg viewBox="0 0 200 200" width="34" height="34" aria-hidden="true"><circle cx="100" cy="100" r="94" fill="none" stroke="#1F201A" stroke-width="2.5"></circle><text x="100" y="118" text-anchor="middle" font-size="52" letter-spacing="4" fill="#1F201A">SWK</text></svg>Suites With Keith</a>
    <p class="ig-handle">@suiteswithkeith</p>
    <h1 class="ig-h1">From the <em>grid</em></h1>
    <p class="ig-sub">Tap any post to read the full review, guide or comparison.</p>
  </header>
  <a class="ig-book" href="{portal}" target="_blank" rel="noopener" data-gtag-label="ig_hotel_only_booking" data-gtag-location="ig_banner">
    <span class="ig-book-k">Complimentary</span>
    <span class="ig-book-h">Hotel-only <em>booking</em></span>
    <span class="ig-book-p">Book your hotel yourself in my client portal, still booked through me. No planning fee.</span>
    <span class="ig-book-go">Open the booking portal &rarr;</span>
  </a>
  <nav class="ig-links" aria-label="Start here">
{links}
  </nav>
  <div class="ig-grid-head"><span>The posts</span><b>{count} linked</b></div>
  <div class="ig-grid">
{tiles}
  </div>
  <footer class="ig-foot">
    <p>Every hotel on this site is one I&rsquo;ve stayed at or personally vetted.<br><a href="/index.html" data-gtag-label="ig_full_site" data-gtag-location="ig_footer">Explore the full site &rarr;</a></p>
  </footer>
</main>
<script defer src="/js/swk-events.js"></script>
</body>
</html>
"""


def main():
    THUMB_DIR.mkdir(parents=True, exist_ok=True)
    tiles = "\n".join("    " + tile(p, i) for i, p in enumerate(POSTS))
    links = "\n".join("    " + quick(*q) for q in QUICK_LINKS)
    html = PAGE.replace("{links}", links).replace("{tiles}", tiles).replace("{count}", str(len(POSTS))).replace("{portal}", PORTAL)
    (ROOT / "ig.html").write_text(html, encoding="utf-8")
    print(f"ig.html written with {len(POSTS)} posts")


if __name__ == "__main__":
    main()
