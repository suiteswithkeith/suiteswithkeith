#!/usr/bin/env python3
"""Keep one hotel list per guide: the at-a-glance list with the sliding photos.

For guides whose glance list is not built by build_glance.py (London, Rome, and
Paris via paris_guide.py). Removes the older "Hotel by hotel" section (#hotels),
moves its List / Map toggle to the top of the glance list, and repoints map pins
and in-page links at the cards. Safe to rerun.

    python3 tools/one_hotel_list.py            # london, rome
    python3 tools/one_hotel_list.py london
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["london", "rome"]


def fix(page):
    m = re.search(r'\s*<section class="section" id="hotels".*?</section>', page, re.S)
    if m:
        # old anchor -> hotel slug, read from each entry's link to its review
        pairs = re.findall(r'class="hp-block" id="([^"]+)".*?href="/hotels/([^"/]+)\.html"', m.group(0), re.S)
        page = page[:m.start()] + page[m.end():]
        for old, slug in pairs:
            if old != slug:
                page = page.replace(f'"#{old}"', f'"#{slug}"')
    page = re.sub(r'\s*<a class="toc-link" href="#hotels">.*?</a>', "", page)
    page = page.replace('href="#hotels"', 'href="#all-hotels"')

    a = page.index('<section class="section" id="all-hotels"')
    b = page.index("</section>", a)
    sec = page[a:b]
    sec = re.sub(r'<div class="hl-row" data-area="([^"]*)">(.*?<input type="checkbox" value="([^"]+)")',
                 r'<div class="hl-row" id="\3" data-area="\1">\2', sec, flags=re.S)
    if 'class="hl-list"' not in sec:
        sec = sec.replace('<div class="hl-chips">',
                          '<div class="mv" data-hide=".hl-list" style="margin-top:26px;"></div>'
                          '<div class="hl-list"><div class="hl-chips">', 1)
        cut = sec.rindex("</div>")
        sec = sec[:cut] + "</div>" + sec[cut:]
    page = page[:a] + sec + page[b:]
    return page.replace(".hl-row{margin-bottom:26px}", ".hl-row{margin-bottom:26px;scroll-margin-top:84px}")


if __name__ == "__main__":
    for name in sys.argv[1:] or PAGES:
        p = ROOT / f"{name}.html"
        p.write_text(fix(p.read_text()))
        print(f"{name}.html: one list")
