#!/usr/bin/env python3
"""Put the "Ready to book?" form on the black panel (/rb-dark.css) on every hotel page. Safe to re-run.

Run after header_v2.py.

    python3 tools/hotel_page/dark_booking.py              # every hotel page
    python3 tools/hotel_page/dark_booking.py le-meurice-paris
"""
import re, sys
from pathlib import Path

HOTELS = Path(__file__).resolve().parent.parent.parent / "hotels"
SKIP = {"rosewood-blue-palace-crete"}  # opening news, not a hotel review page
CSS = '<link rel="stylesheet" href="/rb-dark.css">'


def dark(s):
    i = s.index('id="inquire"')
    a = s.index('<span class="eyebrow', i)
    end = "<!--rtb:end-->"
    b = s.index(end, a) + len(end)
    sec = s[a:b]
    if "</section" in sec or '<details class="rb"' in sec:
        raise ValueError("unexpected booking section")
    sec, n = re.subn(r"(<h2[^>]*>Ready to book )(?!<em>)(.*?)(</h2>)", r"\1<em>\2</em>\3", sec, count=1, flags=re.S)
    if n != 1:
        raise ValueError("no booking heading")
    s = s[:a] + '<div class="rb-panel">' + sec + "</div>" + s[b:]
    return s.replace("</head>", CSS + "</head>", 1)


if __name__ == "__main__":
    pick = set(sys.argv[1:])
    done = 0
    for f in sorted(HOTELS.glob("*.html")):
        if (pick and f.stem not in pick) or f.stem in SKIP:
            continue
        s = f.read_text(encoding="utf-8")
        if 'class="rb-panel"' in s:
            continue
        try:
            new = dark(s)
            if CSS not in new:
                raise ValueError("no </head>")
        except Exception as e:
            print("SKIPPED", f.stem, repr(e))
            continue
        f.write_text(new, encoding="utf-8")
        done += 1
    print("updated", done)
