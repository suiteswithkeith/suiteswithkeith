/* Turn <select data-chips> filters into a row of refined chip buttons.
 * The select stays in the DOM (visually hidden) so existing change handlers keep working. */
(function () {
  var css = '.swk-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}'
    + '.swk-chips button{font-family:var(--body,Georgia,serif);border:1px solid var(--brass,#BE975A);background:transparent;color:var(--brass,#836229);padding:9px 15px;font-size:11px;letter-spacing:.16em;text-transform:uppercase;cursor:pointer;white-space:nowrap;transition:background .2s,color .2s}'
    + '.swk-chips button span{opacity:.65;margin-left:6px}'
    + '.swk-chips button:hover{background:rgba(190,151,90,.08)}'
    + '.swk-chips button[aria-pressed="true"]{background:#4A5040;border-color:#4A5040;color:#F2EFE6}'
    + '.swk-chips-label{display:block;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--brass,#836229)}'
    + '.swk-vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}'
    + '.swk-chips.center{justify-content:center}@media(max-width:700px){.swk-chips{gap:7px}.swk-chips button{padding:8px 12px;font-size:10.5px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  [].forEach.call(document.querySelectorAll('select[data-chips]'), function (sel) {
    var row = document.createElement('div'); row.className = 'swk-chips';
    var host = sel.closest('.villa-filter'); if (host && getComputedStyle(host).textAlign === 'center') row.className += ' center'; row.setAttribute('role', 'group');
    var lab = sel.id && document.querySelector('label[for="' + sel.id + '"]');
    if (lab) row.setAttribute('aria-label', lab.textContent);
    [].forEach.call(sel.options, function (o) {
      var b = document.createElement('button'); b.type = 'button'; b.dataset.v = o.value;
      var m = o.textContent.match(/^(.*?)\s*\((\d+)\)\s*$/);
      var name = m ? m[1] : o.textContent;
      if (/^All /.test(name)) name = 'All';
      b.innerHTML = name.replace(/</g, '&lt;') + (m ? '<span>' + m[2] + '</span>' : '');
      b.setAttribute('aria-pressed', o.selected ? 'true' : 'false');
      b.addEventListener('click', function () {
        sel.value = o.value; sel.dispatchEvent(new Event('change', { bubbles: true }));
        [].forEach.call(row.children, function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        if (window.gtag) gtag('event', 'filter_chip', { filter: sel.id, value: o.value || 'all' });
      });
      row.appendChild(b);
    });
    sel.classList.add('swk-vh'); sel.tabIndex = -1; sel.setAttribute('aria-hidden', 'true');
    var wrap = sel.closest('.guide-select') || sel;
    wrap.parentNode.insertBefore(row, wrap.nextSibling);
    if (wrap !== sel) wrap.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)';
    if (lab) lab.classList.add('swk-chips-label');
    sel.addEventListener('change', function () {
      [].forEach.call(row.children, function (x) { x.setAttribute('aria-pressed', x.dataset.v === sel.value ? 'true' : 'false'); });
    });
  });
})();
