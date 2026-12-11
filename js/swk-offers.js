/* Offers: hide anything that has expired since the page was built, filter the
   offers page by destination or collection (?d=greece, ?d=dorchester-collection),
   and let "Ask me about it" pre-fill the inquiry form with the hotel and offer. */
(function () {
  var today = new Date();
  var ymd = today.getFullYear() + "-" + String(today.getMonth() + 1).padStart(2, "0") + "-" + String(today.getDate()).padStart(2, "0");
  var all = [].slice.call(document.querySelectorAll(".offer"));

  all.forEach(function (el) {
    var exp = el.getAttribute("data-expires");
    if (exp && exp < ymd) el.setAttribute("data-expired", "");
  });

  /* ---------- filtering (offers page) ---------- */
  var chips = document.querySelector(".offer-chips");
  var list = document.querySelector(".offers-list");

  function apply(filter) {
    all.forEach(function (el) {
      var match = !filter || el.getAttribute("data-region") === filter || el.getAttribute("data-collection") === filter;
      el.hidden = el.hasAttribute("data-expired") || !match;
    });
    document.querySelectorAll("[data-offer-group]").forEach(function (g) {
      g.hidden = !g.querySelector(".offer:not([hidden])");
    });
    if (list) list.classList.toggle("offer-filtered", !!filter);
    document.querySelectorAll("[data-offers-section]").forEach(function (s) {
      if (s.querySelector(".offer:not([hidden])")) return;
      var empty = s.querySelector("[data-offers-empty]");
      if (empty) empty.hidden = false; else s.hidden = true;
    });
    if (chips) {
      chips.querySelectorAll("button").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-filter") === filter));
      });
    }
  }

  function setParam(filter) {
    try {
      var url = new URL(location.href);
      if (filter) url.searchParams.set("d", filter); else url.searchParams.delete("d");
      history.replaceState(null, "", url.pathname + url.search + url.hash);
    } catch (e) {}
  }

  var initial = "";
  if (chips) {
    try { initial = new URL(location.href).searchParams.get("d") || ""; } catch (e) {}
    if (initial && !chips.querySelector('button[data-filter="' + initial.replace(/"/g, "") + '"]')) initial = "";
    chips.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-filter]");
      if (!b) return;
      var f = b.getAttribute("data-filter");
      apply(f);
      setParam(f);
      try { if (window.gtag) gtag("event", "offers_filter", { value: f || "all" }); } catch (er) {}
    });
    /* A pin's "See the offer" jumps to a card in the list: clear the filter first so it's visible. */
    document.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest(".mv-card") && !e.target.closest(".x")) { apply(""); setParam(""); }
    }, true);
  }
  apply(initial);
  if (initial && list && location.hash !== "#map") {
    setTimeout(function () { (document.querySelector(".offer-views") || chips || list).scrollIntoView({ block: "start" }); }, 60);
  }

  /* ---------- "Ask me about it" ---------- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-offer]");
    if (!a) return;
    var form = document.querySelector(".inquire-form");
    if (!form) return;
    var label = a.getAttribute("data-offer");
    var hidden = form.querySelector('input[name="offer"]');
    if (hidden) hidden.value = label;
    var where = form.querySelector('input[name="travel_dates"]');
    if (where) {
      var hotel = label.split(":")[0];
      if (!where.value) where.value = hotel + ", ";
      setTimeout(function () {
        where.focus({ preventScroll: true });
        where.setSelectionRange(where.value.length, where.value.length);
        where.dispatchEvent(new Event("input", { bubbles: true }));
      }, 450);
    }
  });
})();
