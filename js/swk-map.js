/* List / Map view for destination guides.
 *
 * A page opts in with:
 *   <div class="mv" data-hide=".region-a, .region-b"></div>   where the toggle goes
 *   <script type="application/json" id="swk-map-data">{ "hotels": [...] }</script>
 * Each hotel: { name, href, img, sub, group, lat, lng, rank? }.
 * "data-hide" lists the elements that make up the list view; they are hidden
 * while the map is showing. Leaflet loads only when the map is first opened.
 */
(function () {
  var root = document.querySelector('.mv');
  var dataEl = document.getElementById('swk-map-data');
  if (!root || !dataEl) return;
  var data;
  try { data = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var hotels = data.hotels || [];
  if (!hotels.length) return;

  var LEAFLET = '/js/vendor/leaflet-1.9.4/';
  var listEls = function () { return root.dataset.hide ? document.querySelectorAll(root.dataset.hide) : []; };
  var track = function (name, params) { try { if (window.gtag) gtag('event', name, params || {}); } catch (e) {} };
  var esc = function (s) { var d = document.createElement('div'); d.innerHTML = s; return d.innerHTML; };

  /* ---------- styles ---------- */
  var css = ''
    + '.mv-toggle{display:inline-flex;border:1px solid var(--hairline-firm,rgba(22,23,18,.32));border-radius:999px;padding:3px;gap:2px;background:var(--lime,#FBFAF6)}'
    + '.mv-toggle button{font-family:var(--display);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--ash,#65665C);background:transparent;border:0;border-radius:999px;padding:9px 20px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;transition:background .2s,color .2s}'
    + '.mv-toggle button svg{width:14px;height:14px}'
    + '.mv-toggle button[aria-pressed="true"]{background:var(--ink,#1F201A);color:var(--plaster,#F2EFE6)}'
    + '.mv-toggle button:focus-visible{outline:2px solid var(--brass,#836229);outline-offset:2px}'
    + '.mv-panel{margin-top:26px}'
    + '.mv-chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:14px;scrollbar-width:none;-webkit-overflow-scrolling:touch}'
    + '.mv-chips::-webkit-scrollbar{display:none}'
    + '.mv-chips button{flex:0 0 auto;font-family:var(--display);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink,#1F201A);background:transparent;border:1px solid var(--hairline,rgba(22,23,18,.15));border-radius:999px;padding:8px 14px;cursor:pointer;transition:border-color .2s,background .2s,color .2s}'
    + '.mv-chips button:hover{border-color:var(--brass,#836229)}'
    + '.mv-chips button[aria-pressed="true"]{background:var(--brass,#836229);border-color:var(--brass,#836229);color:var(--lime,#FBFAF6)}'
    + '.mv-wrap{display:grid;grid-template-columns:360px 1fr;height:min(72vh,680px);border:1px solid var(--hairline,rgba(22,23,18,.15));background:var(--lime,#FBFAF6)}'
    + '.mv-side{overflow-y:auto;border-right:1px solid var(--hairline,rgba(22,23,18,.15));overscroll-behavior:contain}'
    + '.mv-item{display:grid;grid-template-columns:76px 1fr;gap:14px;align-items:center;padding:14px 18px;border-bottom:1px solid var(--hairline,rgba(22,23,18,.15));cursor:pointer;text-align:left;width:100%;background:transparent;border:0;border-bottom:1px solid var(--hairline,rgba(22,23,18,.15));border-left:3px solid transparent;font:inherit;color:inherit}'
    + '.mv-item:hover,.mv-item.on{background:var(--plaster,#F2EFE6);border-left-color:var(--brass,#836229)}'
    + '.mv-item img{width:76px;height:76px;object-fit:cover;display:block}'
    + '.mv-mono{width:76px;height:76px;display:flex;align-items:center;justify-content:center;background:var(--plaster-deep,#E9E5DA);font-family:var(--display);font-size:2rem;color:var(--brass,#836229)}'
    + '.mv-item b{display:block;font-family:var(--display);font-weight:400;font-size:1.2rem;line-height:1.15;color:var(--ink,#1F201A)}'
    + '.mv-item small{display:block;margin-top:4px;font-size:.85rem;line-height:1.4;color:var(--ash,#65665C)}'
    + '.mv-item .mv-rk{font-family:var(--display);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--brass,#836229)}'
    + '.mv-stage{position:relative;min-height:0}'
    + '.mv-map{position:absolute;inset:0;background:#e9e6dc}'
    + '.mv-map .leaflet-control-attribution{font-size:10px;background:rgba(251,250,246,.8)}'
    + '.mv-map .leaflet-bar a{color:var(--ink,#1F201A)}'
    + '.mv-pin{width:16px;height:16px;border-radius:50%;background:var(--brass,#836229);border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.35);transition:transform .2s,background .2s}'
    + '.mv-pin.rk{width:26px;height:26px;display:flex;align-items:center;justify-content:center;font-family:var(--display);font-size:13px;color:#fff;background:var(--ink,#1F201A)}'
    + '.mv-pin.on{background:var(--olive,#4A5040);transform:scale(1.35)}'
    + '.mv-card{position:absolute;left:16px;bottom:16px;z-index:500;width:min(340px,calc(100% - 32px));background:var(--lime,#FBFAF6);box-shadow:0 8px 30px rgba(22,23,18,.22);display:none;text-decoration:none;color:inherit}'
    + '.mv-card.show{display:block}'
    + '.mv-card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}'
    + '.mv-card .p{padding:16px 44px 18px 18px}'
    + '.mv-card .g{font-family:var(--display);font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass,#836229)}'
    + '.mv-card b{display:block;margin-top:6px;font-family:var(--display);font-weight:400;font-size:1.45rem;line-height:1.15;color:var(--ink,#1F201A)}'
    + '.mv-card small{display:block;margin-top:6px;font-size:.92rem;line-height:1.45;color:var(--ash,#65665C)}'
    + '.mv-card .go{display:inline-block;margin-top:12px;font-family:var(--display);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--brass,#836229)}'
    + '.mv-card .x{position:absolute;top:8px;right:8px;width:30px;height:30px;border-radius:50%;border:0;background:rgba(251,250,246,.92);font-size:18px;line-height:30px;cursor:pointer;color:var(--ink,#1F201A)}'
    + '.mv-note{margin-top:10px;font-size:.8rem;color:var(--ash,#65665C)}'
    + '@media (max-width:860px){.mv-wrap{grid-template-columns:1fr;height:72svh}.mv-side{display:none}'
    + '.mv-card{left:10px;right:10px;bottom:10px;width:auto;display:none}.mv-card.show{display:grid;grid-template-columns:110px 1fr}.mv-card.noimg.show{grid-template-columns:1fr}'
    + '.mv-card img{aspect-ratio:auto;height:100%;min-height:120px}.mv-card .p{padding:12px 40px 14px 14px}.mv-card b{font-size:1.2rem}.mv-card small{font-size:.85rem}.mv-card .go{margin-top:8px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  /* ---------- toggle ---------- */
  var icList = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 4h12M2 8h12M2 12h12"/></svg>';
  var icMap = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M8 14.5s-4.5-4.2-4.5-7.8a4.5 4.5 0 0 1 9 0c0 3.6-4.5 7.8-4.5 7.8z"/><circle cx="8" cy="6.6" r="1.6"/></svg>';
  root.innerHTML = '<div class="mv-toggle" role="group" aria-label="View hotels as">'
    + '<button type="button" data-v="list" aria-pressed="true">' + icList + 'List</button>'
    + '<button type="button" data-v="map" aria-pressed="false">' + icMap + 'Map</button></div>';

  var groups = [];
  hotels.forEach(function (h) { if (h.group && groups.indexOf(h.group) < 0) groups.push(h.group); });

  var panel = document.createElement('div');
  panel.className = 'mv-panel'; panel.hidden = true;
  panel.innerHTML = (groups.length > 1 ? '<div class="mv-chips" role="group" aria-label="Region"><button type="button" aria-pressed="true" data-g="">All</button>'
      + groups.map(function (g) { return '<button type="button" aria-pressed="false" data-g="' + esc(g) + '">' + esc(g) + '</button>'; }).join('') + '</div>' : '')
    + '<div class="mv-wrap"><div class="mv-side"></div><div class="mv-stage"><div class="mv-map" role="region" aria-label="Map of hotels"></div>'
    + '<a class="mv-card"></a></div></div>'
    + (data.note ? '<p class="mv-note">' + data.note + '</p>' : '');
  root.parentNode.insertBefore(panel, root.nextSibling);

  var side = panel.querySelector('.mv-side');
  var card = panel.querySelector('.mv-card');
  var mapEl = panel.querySelector('.mv-map');

  side.innerHTML = hotels.map(function (h, i) {
    return '<button type="button" class="mv-item" data-i="' + i + '">' + thumb(h) + '<span>'
      + (h.rank ? '<span class="mv-rk">No. ' + h.rank + ' in ' + (data.country || 'my list') + '</span>' : '')
      + '<b>' + h.name + '</b><small>' + h.sub + '</small></span></button>';
  }).join('');

  function thumb(h) {
    if (h.img) return '<img src="' + h.img + '" alt="" loading="lazy" decoding="async">';
    var t = document.createElement('div'); t.innerHTML = h.name;
    var w = t.textContent.replace(/^The\s+/i, '');
    return '<span class="mv-mono" aria-hidden="true">' + w.charAt(0) + '</span>';
  }

  var map, markers = [], current = -1, group = '', loading = null;

  function loadLeaflet() {
    if (window.L) return Promise.resolve();
    if (loading) return loading;
    loading = new Promise(function (res, rej) {
      var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = LEAFLET + 'leaflet.css'; document.head.appendChild(l);
      var s = document.createElement('script'); s.src = LEAFLET + 'leaflet.js'; s.onload = res; s.onerror = rej; document.head.appendChild(s);
    });
    return loading;
  }

  function icon(h, on) {
    return L.divIcon({
      className: '', iconSize: h.rank ? [26, 26] : [16, 16],
      html: '<div class="mv-pin' + (h.rank ? ' rk' : '') + (on ? ' on' : '') + '">' + (h.rank || '') + '</div>'
    });
  }

  function visible(i) { return !group || hotels[i].group === group; }

  function fit() {
    var pts = hotels.filter(function (h, i) { return visible(i); }).map(function (h) { return [h.lat, h.lng]; });
    if (!pts.length) return;
    if (pts.length === 1) map.setView(pts[0], 14); else map.fitBounds(pts, { padding: [40, 40], maxZoom: 15 });
  }

  function select(i, pan) {
    if (current > -1 && markers[current]) { markers[current].setIcon(icon(hotels[current], false)); markers[current].setZIndexOffset(0); }
    side.querySelectorAll('.mv-item.on').forEach(function (e) { e.classList.remove('on'); });
    current = i;
    if (i < 0) { card.classList.remove('show'); return; }
    var h = hotels[i];
    markers[i].setIcon(icon(h, true)); markers[i].setZIndexOffset(1000);
    var item = side.querySelector('[data-i="' + i + '"]');
    if (item) { item.classList.add('on'); if (!pan) item.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
    card.href = h.href;
    card.innerHTML = (h.img ? '<img src="' + h.img + '" alt="" decoding="async">' : '') + '<div class="p">'
      + '<span class="g">' + [h.rank ? 'No. ' + h.rank : '', h.group || ''].filter(Boolean).join(' &middot; ') + '</span>'
      + '<b>' + h.name + '</b><small>' + h.sub + '</small><span class="go">' + (h.cta || 'Read the review') + ' &rarr;</span></div>'
      + '<button type="button" class="x" aria-label="Close">&times;</button>';
    card.classList.toggle('noimg', !h.img);
    card.classList.add('show');
    var small = window.matchMedia('(max-width:860px)').matches;
    if (pan || small) {
      var pt = map.latLngToContainerPoint([h.lat, h.lng]);
      var size = map.getSize();
      var target = L.point(size.x / 2, small ? (size.y - card.offsetHeight - 20) / 2 : size.y / 2);
      if (pan || pt.y > size.y - card.offsetHeight - 30) map.panBy(pt.subtract(target), { animate: true });
    }
    track('map_hotel_select', { hotel: h.name.replace(/&[^;]+;/g, '') });
  }

  function build() {
    map = L.map(mapEl, { scrollWheelZoom: false, zoomControl: true, attributionControl: true });
    map.attributionControl.setPrefix('<a href="https://leafletjs.com">Leaflet</a>');
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}', {
      maxZoom: 16,
      attribution: 'Tiles &copy; Esri, HERE, Garmin, &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Reference/MapServer/tile/{z}/{y}/{x}', { maxZoom: 16 }).addTo(map);
    hotels.forEach(function (h, i) {
      var m = L.marker([h.lat, h.lng], { icon: icon(h, false), title: h.name.replace(/&[^;]+;/g, ''), riseOnHover: true, zIndexOffset: h.rank ? 500 : 0 }).addTo(map);
      m.on('click', function () { select(i, false); });
      markers.push(m);
    });
    map.on('click', function () { select(-1); });
    mapEl.addEventListener('focus', function () { map.scrollWheelZoom.enable(); });
    mapEl.addEventListener('mouseleave', function () { map.scrollWheelZoom.disable(); });
    mapEl.addEventListener('click', function () { map.scrollWheelZoom.enable(); });
    fit();
  }

  function setView(v, fromHash) {
    root.querySelectorAll('.mv-toggle button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.v === v)); });
    var isMap = v === 'map';
    panel.hidden = !isMap;
    listEls().forEach(function (e) { e.hidden = isMap; });
    if (!fromHash) { try { history.replaceState(null, '', isMap ? '#map' : location.pathname + location.search); } catch (e) {} }
    if (isMap) {
      loadLeaflet().then(function () { if (!map) build(); else { map.invalidateSize(); } })
        .catch(function () { mapEl.innerHTML = '<p style="padding:24px">The map didn&rsquo;t load. The list view has every hotel.</p>'; });
      track('hotel_view_toggle', { view: 'map' });
    } else if (!fromHash) track('hotel_view_toggle', { view: 'list' });
  }

  root.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-v]'); if (!b) return;
    setView(b.dataset.v);
    if (b.dataset.v === 'list') root.scrollIntoView({ block: 'start' });
  });
  side.addEventListener('click', function (e) { var it = e.target.closest('.mv-item'); if (it && map) select(+it.dataset.i, true); });
  side.addEventListener('mouseover', function (e) {
    var it = e.target.closest('.mv-item'); if (!it || !map) return;
    var i = +it.dataset.i; markers.forEach(function (m, j) { if (j !== current) m.setIcon(icon(hotels[j], j === i)); });
  });
  side.addEventListener('mouseleave', function () { if (map) markers.forEach(function (m, j) { m.setIcon(icon(hotels[j], j === current)); }); });
  card.addEventListener('click', function (e) {
    if (e.target.closest('.x')) { e.preventDefault(); e.stopPropagation(); select(-1); return; }
    var href = card.getAttribute('href') || '';
    if (href.charAt(0) === '#') {
      e.preventDefault();
      setView('list');
      var t = document.querySelector(href);
      if (t) { t.scrollIntoView({ block: 'start' }); try { history.replaceState(null, '', href); } catch (er) {} }
    }
  });
  panel.addEventListener('click', function (e) {
    var c = e.target.closest('.mv-chips button'); if (!c) return;
    group = c.dataset.g;
    panel.querySelectorAll('.mv-chips button').forEach(function (b) { b.setAttribute('aria-pressed', String(b === c)); });
    side.querySelectorAll('.mv-item').forEach(function (it) { it.hidden = !visible(+it.dataset.i); });
    if (map) {
      markers.forEach(function (m, i) { if (visible(i)) m.addTo(map); else m.remove(); });
      if (current > -1 && !visible(current)) select(-1);
      fit();
    }
    track('map_region_filter', { region: group || 'all' });
  });
  document.querySelectorAll('a[href="#map"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); setView('map'); root.scrollIntoView({ block: 'start', behavior: 'smooth' }); });
  });

  window.addEventListener('hashchange', function () { if (location.hash === '#map') { setView('map', true); root.scrollIntoView({ block: 'start' }); } });
  if (location.hash === '#map') { setView('map', true); setTimeout(function () { root.scrollIntoView({ block: 'start' }); }, 50); }
})();
