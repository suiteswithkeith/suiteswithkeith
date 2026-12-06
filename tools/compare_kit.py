"""Shared pieces for the "<city> hotels compared" pages: the room-size chart and the category picker.

rooms(ROWS, name, url, thumb): ROWS = [(key, book, get, min_m2, max_m2, how, from_usd, note)], how in HOW.
picks(PICKS, name, url, thumb, img): PICKS = [(key, chip, title, winner, image_path, why, [(key, line)], (href, text) or None)].
A winner may be a (href, label) tuple for pages that aren't hotel reviews.
"""
HOW = {"guaranteed": "Upgrade guaranteed at booking", "arrival": "Upgrade on arrival, when available",
       "same": "Next room up at the same price", "suite": "Every room is a suite", "none": "No upgrade program"}


def sqft(m): return round(m * 10.764 / 5) * 5


def _thumb(src):
    return f'<img src="{src}" alt="" loading="lazy" decoding="async">' if src else '<span class="rg-noimg"></span>'


def rooms(rows, name, url, thumb, scale=None):
    scale = scale or max(r[4] for r in rows) * 1.04
    out = ""
    for s, book, get, lo, hi, how, price, note in rows:
        size = f"{lo}&ndash;{hi} m&sup2;" if lo != hi else f"{lo} m&sup2;"
        ft = f"{sqft(lo)}&ndash;{sqft(hi)} sq ft" if lo != hi else f"{sqft(lo)} sq ft"
        if how == "same":
            got = f'Book the <b>{get}</b> at the {book} price'
        elif book and book != get.replace(" Room", "").replace(" Suite", "") and book != get:
            got = f'Book the {book}, sleep in the <b>{get}</b>'
        else:
            got = f'<b>{get}</b>'
        pr = f'From about ${price:,} a night' if price else "Rate on request"
        out += (f'<div class="rg-row reveal"><a class="rg-hotel" href="{url(s)}">{_thumb(thumb(s))}'
                f'<span><span class="rg-name">{name(s)}</span><span class="rg-price">{pr}</span></span></a>'
                f'<div class="rg-main"><div class="rg-bar" role="img" aria-label="{name(s)}: {size.replace("&ndash;", " to ").replace("&sup2;", "²")}">'
                f'<span class="rg-fill" style="width:{lo / scale * 100:.1f}%"></span>'
                + (f'<span class="rg-range" style="left:{lo / scale * 100:.1f}%;width:{(hi - lo) / scale * 100:.1f}%"></span>' if hi > lo else "")
                + f'<span class="rg-size" style="left:{hi / scale * 100:.1f}%">{size}<i>{ft}</i></span></div>'
                f'<p class="rg-got">{got} <span class="rg-how rg-{how}">{HOW[how]}</span></p>'
                f'<p class="rg-note">{note}</p></div></div>')
    return f'<div class="rg-list">{out}</div>'


def picks(data, name, url, thumb, img):
    def link(w):
        return (w[0], w[1]) if isinstance(w, tuple) else (url(w), name(w))
    chips = "".join(f'<button type="button" class="pk-chip{" on" if i == 0 else ""}" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}">{lab}</button>'
                    for i, (k, lab, *_r) in enumerate(data))
    panels = ""
    for i, (k, lab, title, s, pic, why, ru, extra) in enumerate(data):
        rus = ""
        for x, t in ru:
            h, n = link(x)
            rus += (f'<a class="pk-ru" href="{h}">{_thumb(thumb(x) if not isinstance(x, tuple) else (x[2] if len(x) > 2 else None))}'
                    f'<span><b>{n}</b><span>{t}</span></span></a>')
        more = f'<p class="pk-more"><a href="{extra[0]}">{extra[1]} &rarr;</a></p>' if extra else ""
        h, n = link(s)
        panels += (f'<article class="pk-panel{" on" if i == 0 else ""}" data-k="{k}" id="pick-{k}">'
                   f'<a class="pk-img" href="{h}"><img src="{img(pic)}" alt="{n}" loading="{"eager" if i == 0 else "lazy"}" decoding="async"></a>'
                   f'<div class="pk-txt"><span class="pk-cat">{title}</span><h3 class="pk-win"><a href="{h}">{n}</a></h3>'
                   f'<p class="pk-why">{why}</p>' + (f'<p class="pk-also">Also great</p><div class="pk-rus">{rus}</div>' if rus else "")
                   + f'{more}</div></article>')
    return f'<div class="pk-chips" role="toolbar" aria-label="Choose a category">{chips}</div><div class="pk-panels">{panels}</div>'


CSS = """<style>
.rg-key{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:22px;font-size:.85rem;color:var(--ash)}
.rg-key span{display:inline-flex;align-items:center;gap:8px}
.rg-key i{display:inline-block;width:22px;height:8px;background:var(--brass)}.rg-key i.r{background:repeating-linear-gradient(90deg,var(--brass) 0 3px,transparent 3px 6px)}
.rg-list{margin-top:34px;border-top:1px solid rgba(0,0,0,.12)}
.rg-row{display:grid;grid-template-columns:minmax(220px,300px) 1fr;gap:16px 36px;padding:24px 0;border-bottom:1px solid rgba(0,0,0,.12);align-items:start}
.rg-hotel{display:flex;gap:14px;align-items:center;text-decoration:none;color:inherit}
.rg-noimg{width:72px;height:72px;flex:none;background:#E9E3D6}.rg-hotel img{width:72px;height:72px;object-fit:cover;flex:none}
.rg-name{display:block;font-family:var(--display);font-size:1.3rem;line-height:1.15}
.rg-hotel:hover .rg-name{text-decoration:underline;text-decoration-color:var(--brass);text-underline-offset:3px}
.rg-price{display:block;font-size:.85rem;color:var(--ash);margin-top:6px;letter-spacing:.02em}
.rg-bar{position:relative;height:12px;background:rgba(0,0,0,.06);margin:10px 130px 0 0}
.rg-fill{position:absolute;left:0;top:0;bottom:0;background:var(--brass)}
.rg-range{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(90deg,var(--brass) 0 3px,transparent 3px 6px)}
.rg-size{position:absolute;top:50%;transform:translateY(-50%);padding-left:12px;white-space:nowrap;font-family:var(--display);font-size:1.15rem}
.rg-size i{font-style:normal;font-family:var(--body);font-size:.75rem;color:var(--ash);margin-left:8px}
.rg-got{margin-top:16px;font-size:.98rem}
.rg-how{display:inline-block;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;padding:3px 8px;margin-left:6px;border:1px solid currentColor;vertical-align:2px}
.rg-guaranteed,.rg-same{color:#6b5a2e}.rg-arrival{color:var(--ash)}
.rg-note{margin-top:8px;font-size:.92rem;color:var(--ash);max-width:62ch;line-height:1.55}
.rg-fine{margin-top:20px;font-size:.82rem;color:var(--ash);max-width:70ch}
@media(max-width:760px){.rg-row{grid-template-columns:1fr}.rg-noimg,.rg-hotel img{width:56px;height:56px}.rg-bar{margin-right:118px}.rg-size i{display:block;margin:2px 0 0}}
.pk-chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:28px}
.pk-chip{font:inherit;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;padding:10px 16px;border:1px solid rgba(0,0,0,.18);background:transparent;color:inherit;cursor:pointer}
.pk-chip:hover{border-color:var(--brass)}.pk-chip.on{background:var(--ink,#1d1b17);border-color:var(--ink,#1d1b17);color:#f4f1ea}
.pk-panels{margin-top:28px}
.pk-panel{display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(24px,4vw,56px);align-items:center}
.js-pk .pk-panel{display:none}.js-pk .pk-panel.on{display:grid;animation:pkin .35s ease}
.pk-panel+.pk-panel{margin-top:56px}.js-pk .pk-panel+.pk-panel{margin-top:0}
@keyframes pkin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.pk-img img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.pk-cat{font-size:.75rem;letter-spacing:.2em;text-transform:uppercase;color:var(--brass)}
.pk-win{font-family:var(--display);font-weight:400;font-size:clamp(2rem,4vw,2.8rem);line-height:1.1;margin-top:10px}
.pk-win a{color:inherit;text-decoration:none}.pk-win a:hover{text-decoration:underline;text-decoration-color:var(--brass);text-underline-offset:4px}
.pk-why{margin-top:14px;font-size:1.05rem;line-height:1.6;max-width:44ch}
.pk-also{margin-top:26px;font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:var(--ash)}
.pk-rus{margin-top:10px;border-top:1px solid rgba(0,0,0,.12)}
.pk-ru{display:flex;gap:14px;align-items:center;padding:12px 0;border-bottom:1px solid rgba(0,0,0,.12);text-decoration:none;color:inherit}
.pk-ru .rg-noimg{width:52px;height:52px}.pk-ru img{width:52px;height:52px;object-fit:cover;flex:none}
.pk-ru b{display:block;font-family:var(--display);font-weight:400;font-size:1.1rem}
.pk-ru span span{display:block;font-size:.88rem;color:var(--ash);line-height:1.45;margin-top:2px}
.pk-ru:hover b{text-decoration:underline;text-decoration-color:var(--brass);text-underline-offset:3px}
.pk-more{margin-top:18px}.pk-more a{color:var(--brass);font-size:.8rem;letter-spacing:.16em;text-transform:uppercase;text-decoration:none}
@media(max-width:760px){.pk-chips{flex-wrap:nowrap;overflow-x:auto;margin-left:calc(-1*var(--gutter,20px));margin-right:calc(-1*var(--gutter,20px));padding:0 var(--gutter,20px) 6px;scrollbar-width:none}
.pk-chip{flex:none}.pk-panel{grid-template-columns:1fr}}
</style>"""

JS = """<script>(function(){var r=document.getElementById('pk');if(!r)return;r.classList.add('js-pk');
function show(k,push){r.querySelectorAll('.pk-chip').forEach(function(c){var on=c.dataset.k===k;c.classList.toggle('on',on);c.setAttribute('aria-pressed',on)});
r.querySelectorAll('.pk-panel').forEach(function(p){p.classList.toggle('on',p.dataset.k===k)});if(push)history.replaceState(null,'','#pick-'+k);}
r.querySelectorAll('.pk-chip').forEach(function(c){c.addEventListener('click',function(){show(c.dataset.k,true)})});
var h=location.hash.replace('#pick-','');if(h&&r.querySelector('.pk-panel[data-k="'+h+'"]'))show(h,false);})();</script>"""
