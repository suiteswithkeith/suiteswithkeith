/* Suites With Keith hotel review header: photo carousel. Vanilla JS, no library. */
(function () {
  function pad(n) { return String(n).padStart(2, '0'); }

  function init(root) {
    var stage = root.querySelector('.cn-stage');
    var slides = Array.prototype.slice.call(root.querySelectorAll('.cn-slide'));
    var caption = root.querySelector('.cn-caption');
    var counter = root.querySelector('.cn-counter');
    var prev = root.querySelector('.cn-prev');
    var next = root.querySelector('.cn-next');
    var wide = window.matchMedia('(min-width: 701px)');
    var views = [];   // each view is one or two slide indexes
    var at = 0;
    if (!stage || slides.length < 2 || !prev || !next) return;

    // At desktop widths two portrait frames share the stage; on a phone every
    // frame is its own slide.
    function layout() {
      var open = null;
      views = [];
      slides.forEach(function (s, k) {
        if (wide.matches && s.classList.contains('is-portrait')) {
          if (open !== null) { views[open].push(k); open = null; }
          else { open = views.length; views.push([k]); }
        } else {
          views.push([k]);
        }
      });
    }

    // Hidden slides are display:none, so their loading="lazy" images are not
    // fetched until shown. Warm the neighbours so the swap is instant.
    function warm(v) {
      views[(v + views.length) % views.length].forEach(function (k) {
        var img = slides[k].querySelector('img');
        if (img && !img.complete && !img.dataset.warmed) {
          img.dataset.warmed = '1';
          new Image().src = img.currentSrc || img.src;
        }
      });
    }

    function show(v) {
      at = (v + views.length) % views.length;
      var on = views[at];
      slides.forEach(function (s, k) {
        var pos = on.indexOf(k);
        s.hidden = pos === -1;
        s.classList.toggle('is-left', on.length === 2 && pos === 0);
        s.classList.toggle('is-right', on.length === 2 && pos === 1);
        var vid = s.querySelector('video');   // a video only plays while on screen
        if (vid) {
          if (pos === -1) vid.pause();
          else { var p = vid.play(); if (p && p.catch) p.catch(function () {}); }
        }
      });
      caption.textContent = on.map(function (k) { return slides[k].getAttribute('data-caption'); })
        .filter(Boolean).join(' · ');
      if (counter) counter.textContent = pad(at + 1) + ' / ' + pad(views.length);
      warm(at + 1);
      warm(at - 1);
    }

    prev.addEventListener('click', function () { show(at - 1); });
    next.addEventListener('click', function () { show(at + 1); });

    // Arrow keys work while focus is anywhere inside the carousel.
    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(at - 1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); show(at + 1); }
    });

    var x0 = null, y0 = null;
    stage.addEventListener('touchstart', function (e) {
      if (e.touches.length !== 1) { x0 = null; return; }
      x0 = e.touches[0].clientX; y0 = e.touches[0].clientY;
    }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      var dy = e.changedTouches[0].clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) show(dx < 0 ? at + 1 : at - 1);
    }, { passive: true });

    function relayout() {
      var first = views.length ? views[at][0] : 0;
      layout();
      var v = 0;
      views.forEach(function (list, idx) { if (list.indexOf(first) !== -1) v = idx; });
      show(v);
    }
    if (wide.addEventListener) wide.addEventListener('change', relayout);
    else if (wide.addListener) wide.addListener(relayout);
    relayout();
  }

  Array.prototype.forEach.call(document.querySelectorAll('.cn-carousel'), init);
})();
