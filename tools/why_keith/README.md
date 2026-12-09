# Why Keith block

`greece.html` is the "Planning this trip with me" section (honeymoon / milestone / family cards)
shown above the inquiry form on Greece pages. It's a post-build pass on the live HTML:

    python3 tools/why_keith/inject.py greece <page.html> ...

Re-run it on any Greece page rebuilt from phase1. Skipped on pages built around hotels Keith
hasn't seen in person yet (Four Seasons Mykonos, Rosewood Blue Palace, One&Only Kea, new openings).
