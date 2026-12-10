"""Quiet 'book through me' band for hotel review pages.

Swaps the bordered relationship-first box (.swk-why, from relationship_first.py) for a dark,
centered band in the style of the original booking band: one headline, one short paragraph,
the Fora perks as a single quiet line, the client quote and the button. Same message as the
box, much less to read.

    python3 tools/hotel_page/quiet_band.py hotels/canaves-epitome-santorini.html "One paragraph..."

The headline, hotel name, perks and quote are taken from the page's existing box; the
paragraph is passed in, written per hotel.
"""
import re
import sys

CSS = ('<style>body{overflow-x:clip}'
       '.swk-band{margin:40px calc(50% - 50vw) 48px;padding:clamp(52px,8vw,88px) 24px;background:var(--shadow);color:var(--band-ink);text-align:center}'
       '.swk-band>div{max-width:580px;margin:0 auto}'
       '.swk-band img{display:block;width:76px;height:76px;border-radius:50%;object-fit:cover;object-position:50% 30%;margin:0 auto 20px}'
       '.swk-band .eb{margin:0 0 16px;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--brass-lit)}'
       '.swk-band h3{margin:0 0 20px;font-family:var(--display);font-weight:400;font-size:clamp(1.9rem,6vw,2.6rem);line-height:1.08;color:var(--band-ink)}'
       '.swk-band .p{margin:0;font-size:1.05rem;line-height:1.65;color:var(--band-ash)}'
       '.swk-band .perks{margin:22px 0 0;font-size:.95rem;line-height:1.6;color:var(--band-ash)}'
       '.swk-band .perks b{display:block;margin-bottom:4px;font-weight:400;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--brass-lit)}'
       '.swk-band blockquote{margin:32px 0 0;padding-top:28px;border-top:1px solid var(--band-hairline);font-style:italic;font-size:1.08rem;line-height:1.55;color:var(--band-ink)}'
       '.swk-band blockquote small{display:block;margin-top:12px;font-style:normal;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--band-ash)}'
       '.swk-band .btn{margin-top:30px;background:transparent;border:1px solid var(--brass-lit);color:var(--band-ink)}'
       '.swk-band .note{margin:12px 0 0;font-size:.9rem;color:var(--band-ash)}</style>')


def apply(path, paragraph):
    s = open(path).read()
    i = s.find('<div class="cn-perks"><div class="swk-why">')
    assert i >= 0, 'no .swk-why box'
    j = s.find('</article>', i)
    box = s[i:j]
    hotel = re.search(r'<div class="who">.*?<p>Book (.*?)<br>through me</p>', box, re.S).group(1)
    headline = re.search(r'<h3>(.*?)</h3>', box, re.S).group(1)
    plus = re.search(r'<div class="plus">(.*?)</div>', box, re.S)
    perks = re.findall(r'<li>(.*?)</li>', plus.group(1)) if plus else []
    q = re.search(r'<blockquote>.*?</blockquote>', box, re.S)
    band = (CSS + '<div class="cn-perks"><div class="swk-band"><div>'
            '<img src="/images/personal/keith-headshot-square.jpg" alt="Keith Pence" width="320" height="320" loading="lazy" decoding="async">'
            f'<p class="eb">Book {hotel} through me</p><h3>{headline}</h3><p class="p">{paragraph}</p>'
            + (f'<p class="perks"><b>Plus, through Fora</b>{" &middot; ".join(perks)}</p>' if perks else '')
            + (q.group(0) if q else '')
            + '<a class="btn" href="#inquire" data-gtag-label="why_box" data-gtag-location="hotel_top">Plan my stay with Keith</a>'
            '<p class="note">Same rate as booking direct.</p></div></div></div>\n')
    # drop the old box's stylesheet (it sits right before the box)
    css_at = s.rfind('<style>.swk-why{', 0, i)
    start = css_at if css_at >= 0 and s.find('</style>', css_at) < i else i
    keep = ''
    if start != i:
        # keep the drop-cap reset that rode along in the old stylesheet
        keep = '<style>body .cn-body.cn-cont p:first-child::first-letter{float:none;font-size:inherit;line-height:inherit;padding:0;margin:0;color:inherit;font-family:inherit;font-style:inherit}</style>'
    s = s[:start] + keep + band + s[j:]
    open(path, 'w').write(s)


if __name__ == '__main__':
    apply(sys.argv[1], sys.argv[2])
