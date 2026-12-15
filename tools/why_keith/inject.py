#!/usr/bin/env python3
"""Insert the 'Planning this trip with me' block above the inquiry form on live pages
(or refresh it in place where a page already has it).

    python3 tools/why_keith/inject.py greece canaves-vs-andronis.html ...

Idempotent: replaces an existing block between the swk-why markers.
Also swaps the old perks-led inquiry line for the relationship-led one.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START, END = "<!-- swk-why:start -->", "<!-- swk-why:end -->"

OLD_DECK = ("Book through me for Fora X perks and a hotel that knows you&rsquo;re coming, "
            "at the same rate as booking direct.")
NEW_DECK = ("The rate is the same as booking direct. The difference is a hotel team "
            "that knows you&rsquo;re coming, and why.")


def inject(path, block):
    s = path.read_text()
    existing = re.search(re.escape(START) + ".*?" + re.escape(END), s, flags=re.S)
    if existing:  # keep the block wherever the page already places it
        s = s[:existing.start()] + START + block.strip() + END + s[existing.end():]
        s = s.replace(OLD_DECK, NEW_DECK)
        path.write_text(s)
        print("ok (in place):", path.relative_to(ROOT))
        return True
    s = re.sub(re.escape(START) + ".*?" + re.escape(END) + r"\s*", "", s, flags=re.S)
    m = re.search(r'<section[^>]*id="inquire"[^>]*>', s) or re.search(r'<section class="section inquire"', s)
    i = m.start() if m else -1
    nl = s.rfind('<div data-swk-newsletter-inline></div>', 0, i) if i != -1 else -1
    if nl != -1 and i - nl < 80:
        i = nl
    if i == -1:
        print("skip (no inquiry section):", path.relative_to(ROOT))
        return False
    s = s[:i] + START + block.strip() + END + " " + s[i:]
    s = s.replace(OLD_DECK, NEW_DECK)
    path.write_text(s)
    print("ok:", path.relative_to(ROOT))
    return True


if __name__ == "__main__":
    block = (Path(__file__).with_name(sys.argv[1] + ".html")).read_text()
    for p in sys.argv[2:]:
        if p != "greece-collection.html":  # block lives on one page only (see README)
            print("skip (one page only):", p)
            continue
        inject(ROOT / p, block)
