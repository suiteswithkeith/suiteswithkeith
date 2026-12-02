/* Compare up to 4 hotels on a destination guide.
 * Expects .hl-row[data-slug] rows, a .hl-cmp checkbox in each, and
 * <script type="application/json" id="hl-data"> keyed by slug. */
(function () {
  var dataEl = document.getElementById('hl-data');
  if (!dataEl) return;
  var D; try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var MAX = 4, sel = [];
  function ev(n, p) { if (window.gtag) gtag('event', n, p || {}); }
  function esc(s) { var d = document.createElement('div'); d.textContent = s == null ? '' : String(s); return d.innerHTML; }

  var css = '.hl-cmp{display:inline-flex;align-items:center;gap:8px;float:right;margin-top:6px;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--brass,#836229);cursor:pointer;user-select:none}'
    + '.hl-cmp input{appearance:none;-webkit-appearance:none;width:20px;height:20px;border:1.5px solid var(--brass,#836229);background:#FBFAF6;margin:0;cursor:pointer;display:grid;place-content:center}'
    + '.hl-cmp input:checked{background:#1f1d19;border-color:#1f1d19}.hl-cmp input:checked:after{content:"";width:6px;height:11px;border:solid #FBFAF6;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}'
    + '.hl-cmp input:disabled{opacity:.35;cursor:not-allowed}'
    + '.cmp-tray{position:fixed;left:0;right:0;bottom:0;z-index:60;background:rgba(251,250,246,.97);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-top:1px solid rgba(131,98,41,.25);box-shadow:0 -14px 34px -24px rgba(0,0,0,.45);padding:10px 16px calc(10px + env(safe-area-inset-bottom));transform:translateY(110%);transition:transform .25s ease}'
    + '.cmp-tray.on{transform:none}.cmp-in{max-width:1180px;margin:0 auto;display:flex;gap:14px;align-items:center}'
    + '.cmp-slots{display:flex;gap:8px}.cmp-slot{position:relative;width:44px;height:44px;border-radius:50%;border:1px dashed rgba(131,98,41,.5);background:#F2EFE6;flex:0 0 44px}'
    + '.cmp-slot.f{border:1.5px solid #836229;background:#ddd center/cover no-repeat}'
    + '.cmp-slot button{position:absolute;top:-4px;right:-4px;width:18px;height:18px;border-radius:50%;border:0;background:#1f1d19;color:#FBFAF6;font-size:12px;line-height:18px;padding:0;cursor:pointer}'
    + '.cmp-txt{flex:1;min-width:0;line-height:1.25}.cmp-lab{display:block;font-family:var(--display);font-size:1.05rem;color:#1f1d19;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
    + '.cmp-sub{display:block;white-space:nowrap;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:#836229;margin-top:3px}.cmp-clear{background:none;border:0;padding:0;font:inherit;letter-spacing:inherit;text-transform:inherit;color:#6b675c;text-decoration:underline;cursor:pointer;margin-left:8px}'
    + '.cmp-go{flex:0 0 auto;background:#1f1d19;color:#FBFAF6;border:0;border-radius:999px;padding:12px 20px;font-size:11px;letter-spacing:.18em;text-transform:uppercase;cursor:pointer}.cmp-go:disabled{background:transparent;color:#836229;border:1px solid rgba(131,98,41,.45);cursor:default}'
    + '@media(max-width:520px){.cmp-in{gap:10px}.cmp-slots{gap:5px}.cmp-slot{width:36px;height:36px;flex-basis:36px}.cmp-lab{display:none}.cmp-sub{margin:0;font-size:10px}.cmp-clear{display:block;margin:4px 0 0}.cmp-go{padding:11px 16px}}'
    + '.cmp-ov{position:fixed;inset:0;z-index:80;background:#1b1a17;display:none;flex-direction:column}.cmp-ov.on{display:flex}'
    + '.cmp-hd{display:flex;justify-content:space-between;align-items:center;padding:18px 20px;color:#F2EFE6}.cmp-hd h2{font-family:var(--display);font-weight:400;font-size:clamp(1.5rem,4vw,2.1rem);margin:0;color:#F2EFE6}'
    + '.cmp-x{background:none;border:0;color:#F2EFE6;font-size:12px;letter-spacing:.2em;text-transform:uppercase;cursor:pointer;display:flex;gap:8px;align-items:center}.cmp-x span{font-size:26px;line-height:1}'
    + '.cmp-cols{flex:1;display:flex;gap:14px;overflow-x:auto;padding:0 20px 24px;scroll-snap-type:x mandatory}'
    + '.cmp-col{flex:0 0 min(84vw,330px);background:#FBFAF6;scroll-snap-align:start;display:flex;flex-direction:column;overflow-y:auto}'
    + '.cmp-col img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;background:#E9E3D6}.cmp-b{padding:18px 20px 22px;display:flex;flex-direction:column;gap:12px}'
    + '.cmp-br{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--brass,#836229)}.cmp-nm{font-family:var(--display);font-size:1.6rem;line-height:1.15;color:#1f1d19}'
    + '.cmp-vd{font-style:italic;line-height:1.5;color:#3c3a33;margin:0}.cmp-dl{margin:0;border-top:1px solid rgba(0,0,0,.1)}.cmp-dl div{padding:10px 0;border-bottom:1px solid rgba(0,0,0,.1)}'
    + '.cmp-dl dt{font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass,#836229);margin-bottom:3px}.cmp-dl dd{margin:0;font-size:.92rem;line-height:1.5;color:#2b2a26}'
    + '.cmp-btn{display:block;text-align:center;border-radius:999px;padding:12px 14px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none}.cmp-p{background:#836229;color:#FBFAF6}.cmp-s{border:1px solid #BE975A;color:#1f1d19}'
    + 'body.cmp-lock{overflow:hidden}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var tray = document.createElement('div'); tray.className = 'cmp-tray'; tray.setAttribute('role', 'region'); tray.setAttribute('aria-label', 'Compare hotels');
  tray.innerHTML = '<div class="cmp-in"><div class="cmp-slots"></div><div class="cmp-txt"><span class="cmp-lab"></span><span class="cmp-sub"><span class="cmp-hint"></span><button type="button" class="cmp-clear">Clear</button></span></div><button type="button" class="cmp-go">Compare</button></div>';
  document.body.appendChild(tray);
  var ov = document.createElement('div'); ov.className = 'cmp-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true');
  ov.innerHTML = '<div class="cmp-hd"><h2>Compare hotels</h2><button type="button" class="cmp-x" aria-label="Close comparison"><span>&times;</span>Close</button></div><div class="cmp-cols"></div>';
  document.body.appendChild(ov);

  var boxes = Array.prototype.slice.call(document.querySelectorAll('.hl-cmp input'));
  function sync() {
    boxes.forEach(function (b) { b.checked = sel.indexOf(b.value) >= 0; b.disabled = !b.checked && sel.length >= MAX; });
    tray.classList.toggle('on', sel.length > 0);
    var names = sel.map(function (s) { return D[s].name; });
    tray.querySelector('.cmp-lab').textContent = sel.length === 1 ? names[0] : names.join(' · ');
    tray.querySelector('.cmp-hint').textContent = sel.length < 2 ? 'Add 1 more' : sel.length + ' of ' + MAX;
    tray.querySelector('.cmp-go').disabled = sel.length < 2;
    var slots = '';
    for (var i = 0; i < MAX; i++) {
      var s = sel[i];
      slots += s ? '<span class="cmp-slot f" style="background-image:url(\'' + (D[s].img || '') + '\')"><button type="button" aria-label="Remove ' + esc(D[s].name) + '" data-s="' + s + '">&times;</button></span>' : '<span class="cmp-slot" aria-hidden="true"></span>';
    }
    tray.querySelector('.cmp-slots').innerHTML = slots;
    var sticky = document.querySelector('.swk-sticky, .sticky-cta, [data-sticky-cta]');
    if (sticky) sticky.style.visibility = sel.length ? 'hidden' : '';
  }
  boxes.forEach(function (b) {
    b.addEventListener('change', function () {
      var i = sel.indexOf(b.value);
      if (b.checked && i < 0 && sel.length < MAX) { sel.push(b.value); ev('compare_add', { hotel: D[b.value].name }); }
      if (!b.checked && i >= 0) sel.splice(i, 1);
      sync();
    });
  });
  tray.addEventListener('click', function (e) {
    var s = e.target.getAttribute && e.target.getAttribute('data-s');
    if (s) { sel.splice(sel.indexOf(s), 1); sync(); return; }
    if (e.target.classList.contains('cmp-clear')) { sel = []; sync(); return; }
    if (e.target.classList.contains('cmp-go') && sel.length >= 2) open();
  });
  function row(k, v) { return v ? '<div><dt>' + k + '</dt><dd>' + v + '</dd></div>' : ''; }
  function open() {
    ov.querySelector('h2').textContent = 'Compare hotels (' + sel.length + '/' + MAX + ')';
    ov.querySelector('.cmp-cols').innerHTML = sel.map(function (s) {
      var h = D[s];
      return '<article class="cmp-col">' + (h.img ? '<img src="' + h.img + '" alt="' + esc(h.name) + '" loading="lazy">' : '') +
        '<div class="cmp-b"><span class="cmp-br">' + (h.brand || '') + '</span><span class="cmp-nm">' + h.name_html + '</span>' +
        (h.verdict ? '<p class="cmp-vd">' + h.verdict + '</p>' : '') +
        '<dl class="cmp-dl">' + row('Where', h.where) + row('Feel', h.style) + row('Best for', h.best_for) + row('Size', h.stat) +
        row('Signature suite', h.suite) + row('Through me', h.perks) + row('My visit', h.visit) + '</dl>' +
        '<a class="cmp-btn cmp-p" href="' + h.url + '" data-gtag-label="compare_review">Read my review</a>' +
        '<a class="cmp-btn cmp-s" href="#inquire" data-cmp-ask="1">Ask me about these</a></div></article>';
    }).join('');
    ov.classList.add('on'); document.body.classList.add('cmp-lock');
    ev('compare_open', { hotels: sel.map(function (s) { return D[s].name; }).join(' | ') });
  }
  function close() { ov.classList.remove('on'); document.body.classList.remove('cmp-lock'); }
  ov.addEventListener('click', function (e) {
    if (e.target.closest('.cmp-x')) { close(); return; }
    var a = e.target.closest('[data-cmp-ask]');
    if (a) {
      var f = document.querySelector('#inquire form');
      if (f) {
        var h = f.querySelector('input[name="compared_hotels"]');
        if (!h) { h = document.createElement('input'); h.type = 'hidden'; h.name = 'compared_hotels'; f.appendChild(h); }
        h.value = sel.map(function (s) { return D[s].name; }).join(', ');
        var d = f.querySelector('input[name="details"]');
        if (d && !d.value) d.value = 'Comparing ' + h.value;
      }
      close(); ev('compare_ask', { hotels: h ? h.value : '' });
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && ov.classList.contains('on')) close(); });
  sync();
})();
