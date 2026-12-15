# Why Keith block

`greece.html` is the "Planning this trip with me" section (honeymoon / milestone / family cards)
shown above the inquiry form.

It lives on ONE page only: `greece-collection.html`. Do not inject it into hotel, comparison,
island or excursion pages: the same copy on 90+ pages reads as duplicate content and the
Greece-wide framing doesn't fit single-hotel pages (removed Dec 15 2026).

To refresh it on the collection page after editing greece.html:

    python3 tools/why_keith/inject.py greece greece-collection.html
