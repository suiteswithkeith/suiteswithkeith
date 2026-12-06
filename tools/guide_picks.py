#!/usr/bin/env python3
"""Swap the city guides' "best hotel for..." grid for the category picker used on the comparison pages.

Paris: tools/paris_guide.py calls section("Paris") directly. London: london.html is edited in place
(the block between the markers, or the old .aw-grid style + #best-of section on first run).

    python3 tools/guide_picks.py london
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import compare_kit as kit  # noqa: E402

START, END = "<!-- swk:picks -->", "<!-- /swk:picks -->"
SRC = {"Paris": ("paris-palaces-compared.py", "/paris-palace-hotels-compared.html", "Every Paris palace, compared"),
       "London": ("london-hotels-compared.py", "/london-hotels-compared.html", "Every London hotel, compared")}


def _mod(f):
    spec = importlib.util.spec_from_file_location(f[:-3].replace("-", "_"), ROOT / "tools/editorials" / f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def section(city):
    f, href, label = SRC[city]
    m = _mod(f)
    name = m.NAME if callable(m.NAME) else (lambda s: m.NAME[s])
    thumb = getattr(m, "THUMB", None) or (lambda s: None)
    body = kit.picks(m.PICKS, name, m.U, thumb, m.IMG)
    return (f'{START}{kit.CSS}<section class="section" id="best-of" style="scroll-margin-top:70px;"><div class="container" id="pk">'
            f'<div class="sec-head reveal"><span class="eyebrow">Keith&rsquo;s {city} awards</span>'
            f'<h2 class="display-l">The best {city} hotel for&hellip;</h2><p class="deck" style="margin-top:16px; max-width:56ch;">'
            f'Pick what matters most. My winner from every hotel I&rsquo;ve stayed at or walked through, and the others I&rsquo;d happily send you to.</p></div>'
            f'{body}<p class="pk-more" style="margin-top:34px;"><a href="{href}">{label}: the room you actually get &rarr;</a></p></div></section>{kit.JS}{END}')


def london():
    p = ROOT / "london.html"
    t = p.read_text()
    if START in t:
        i, j = t.index(START), t.index(END) + len(END)
    else:
        b = t.index('<section class="section" id="best-of"')
        i = t.rfind("<style>.aw-grid", 0, b)
        j = t.index("</section>", b) + len("</section>")
    p.write_text(t[:i] + section("London") + t[j:])
    print("london.html updated")


if __name__ == "__main__":
    if sys.argv[1:] == ["london"]:
        london()
