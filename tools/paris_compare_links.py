#!/usr/bin/env python3
"""Add (or refresh) a "Compare" row of head-to-head links on each Paris hotel page, just above the inquiry form.

Pairs come from tools/maps/vs-pages.json. Safe to run again: the block sits between marker comments.

    python3 tools/paris_compare_links.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import paris_guide as g  # noqa: E402

PAIRS = json.loads((ROOT / "tools/maps/vs-pages.json").read_text())
START, END = "<!-- swk:compare -->", "<!-- /swk:compare -->"
SHORT = {g.CR: "the Crillon", g.RZ: "the Ritz", g.LM: "Le Meurice", g.PA: "the Plaza Ath&eacute;n&eacute;e", g.GV: "the George V", g.FQ: "Fouquet&rsquo;s",
         g.BG: "Bulgari", g.BR: "Le Bristol", g.LR: "La R&eacute;serve", g.CB: "Cheval Blanc", g.LU: "Lutetia", g.JK: "J.K. Place"}
CSS = ("<style>.swk-cmp{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:0 32px;margin-top:26px;border-top:1px solid rgba(0,0,0,.12)}"
       ".swk-cmp a{display:flex;justify-content:space-between;gap:12px;padding:14px 0;border-bottom:1px solid rgba(0,0,0,.12);color:inherit;text-decoration:none;font-family:var(--display);font-size:1.12rem}"
       ".swk-cmp a span{color:var(--brass)}.swk-cmp a:hover{color:var(--brass)}"
       ".swk-cmp-all{margin-top:22px;font-size:.8rem;letter-spacing:.16em;text-transform:uppercase}.swk-cmp-all a{color:var(--brass);text-decoration:none}</style>")


def cap(s): return s[0].upper() + s[1:]


def block(s):
    others = []
    for slug, pr in PAIRS.items():
        if len(pr) != 2:
            continue
        a, b = pr
        if s in (a, b) and (ROOT / f"{slug}.html").exists():
            o = b if a == s else a
            if o in SHORT:
                others.append((g.ORDER.index(o), slug, o))
    if not others:
        return ""
    links = "".join(f'<a href="/{slug}.html">{cap(SHORT[s])} or {SHORT[o]}<span>&rarr;</span></a>' for _, slug, o in sorted(others))
    return (f'{START}{CSS}<section class="section" id="compare" style="scroll-margin-top:70px;"><div class="container">'
            f'<div class="sec-head reveal"><span class="eyebrow">Head-to-head</span><h2 class="display-l">Compare {SHORT[s]}</h2>'
            f'<p class="deck" style="margin-top:14px; max-width:52ch;">Deciding between {SHORT[s]} and another Paris hotel? My side-by-sides, from my own visits.</p></div>'
            f'<div class="swk-cmp">{links}</div>'
            f'<p class="swk-cmp-all"><a href="/paris-palace-hotels-compared.html">Every Paris palace, compared &rarr;</a></p><p class="swk-cmp-all" style="margin-top:10px;"><a href="/paris-hotels-eiffel-tower-view.html">Which rooms see the Eiffel Tower &rarr;</a></p></div></section>{END}\n')


for s in g.ORDER:
    p = ROOT / "hotels" / f"{s}.html"
    t = p.read_text()
    t = re.sub(re.escape(START) + ".*?" + re.escape(END) + r"\n?", "", t, flags=re.S)
    b = block(s)
    i = t.find('<section class="section inquire"')
    if i < 0 or not b:
        print("skip", s)
        continue
    p.write_text(t[:i] + b + t[i:])
    print(s, b.count('<a href="/') - 1)
