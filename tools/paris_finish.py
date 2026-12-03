#!/usr/bin/env python3
"""Bring freshly built Astro pages in line with the live site, and add Quick answers.

The live HTML in the repo root has had post-build passes that are not in the Astro
layout (no Google Fonts links, shared CSS bundle, no nav logo or nav button, sticky
bar script, Quick answers below the inquiry form). This script copies pages from
phase1/dist, applies those passes, and runs the Conde Nast front on hotel pages.

    python3 tools/paris_finish.py hotels/lutetia-paris.html jk-place-vs-lutetia.html ...

Quick answers come from tools/paris_quick_answers.json (slug -> list of {q, a} where
a is HTML, or {q, ladder: [{name, size, f}], note}).
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "phase1" / "dist"
LIVE_CSS = "/assets/athens-excursions.BH3h5UD9.css"
QA_FILE = Path(__file__).with_name("paris_quick_answers.json")

QA_STYLE_SRC = ROOT / "hotels" / "st-clement-london.html"


def qa_style():
    s = QA_STYLE_SRC.read_text()
    m = re.search(r"<style>\s*\.hq\{.*?</style>", s, re.S)
    return m.group(0) if m else ""


def normalize(s):
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"( crossorigin)?>', "", s)
    s = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">', "", s)
    s = re.sub(r'/assets/_slug_\.[A-Za-z0-9_-]+\.css', LIVE_CSS, s)
    s = re.sub(r'/assets/[a-z0-9-]+\.[A-Za-z0-9_-]+\.css', LIVE_CSS, s)
    s = re.sub(r'<svg class="logo-mark".*?</svg>', "", s, flags=re.S)
    s = re.sub(r'<a class="btn btn-sm nav-cta"[^>]*>.*?</a>', "", s, flags=re.S)
    if "/js/swk-sticky.js" not in s:
        s = s.replace('<script defer src="/js/swk-events.js"></script>',
                      '<script defer src="/js/swk-events.js"></script> <script defer src="/js/swk-sticky.js"></script>', 1)
    return s


def strip_tags(t):
    return html.unescape(re.sub(r"<[^>]+>", " ", t)).replace("  ", " ").strip()


def qa_block(items):
    parts, ld = [], []
    for it in items:
        if "ladder" in it:
            lis = "".join(
                f'<li><b>{x["name"]}</b>' + (f' <span>{x["size"]}</span>' if x.get("size") else "") +
                f' &middot; {x["f"]}</li>' for x in it["ladder"])
            note = f'<p class="hq-note">{it["note"]}</p>' if it.get("note") else ""
            body = f'<ul class="hq-ladder">{lis}</ul>{note}'
        else:
            body = f'<p>{it["a"]}</p>'
        parts.append(f'<details><summary>{it["q"]}</summary><div class="hq-a">{body}</div></details>')
        ld.append({"@type": "Question", "name": strip_tags(it["q"]),
                   "acceptedAnswer": {"@type": "Answer", "text": strip_tags(body)}})
    ldj = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ld}, ensure_ascii=False)
    return (qa_style() +
            '<section class="section" id="quick-answers" style="scroll-margin-top:70px;"><div class="container">'
            '<div class="sec-head"><span class="eyebrow">Quick answers</span>'
            '<h2 class="display-l" style="font-size:clamp(1.6rem,3vw,2.2rem);">Before you ask</h2></div>'
            f'<div class="hq">{"".join(parts)}</div></div></section> '
            f'<script type="application/ld+json" id="hq-ld">{ldj}</script> ')


def add_quick_answers(s, slug):
    qa = json.loads(QA_FILE.read_text()) if QA_FILE.exists() else {}
    if slug not in qa or 'id="quick-answers"' in s:
        return s
    i = s.find('<footer class="site">')
    return s[:i] + qa_block(qa[slug]) + s[i:]


def main(paths):
    hotels = []
    for p in paths:
        src, dst = DIST / p, ROOT / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
        if p.startswith("hotels/"):
            hotels.append(Path(p).stem)
    if hotels:
        subprocess.run([sys.executable, str(ROOT / "tools" / "build_cn_front.py"), "--live", *hotels], check=True)
    for p in paths:
        dst = ROOT / p
        s = normalize(dst.read_text())
        if p.startswith("hotels/"):
            s = add_quick_answers(s, Path(p).stem)
        dst.write_text(s)
        print("finished", p)


if __name__ == "__main__":
    main(sys.argv[1:])
