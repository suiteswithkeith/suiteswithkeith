"""Undo double-escaped HTML entities (&amp;eacute; -> &eacute;) that render as literal text.

Usage: git ls-files "*.html" | xargs python3 tools/fix_double_entities.py
"""
import re, sys, html.entities, pathlib
NAMES = {k.rstrip(';') for k in html.entities.html5}
pat = re.compile(r"&amp;(#\d+|#x[0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")
def fix(t):
    return pat.sub(lambda m: f"&{m.group(1)};" if m.group(1).startswith('#') or m.group(1) in NAMES else m.group(0), t)
n=0
for p in sys.argv[1:]:
    f=pathlib.Path(p); t=f.read_text(encoding='utf-8'); u=fix(t)
    if u!=t: f.write_text(u,encoding='utf-8'); n+=1
print("fixed",n)
