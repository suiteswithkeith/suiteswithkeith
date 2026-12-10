/* Offers: hide anything that has expired since the page was built, and let
   "Ask me about it" pre-fill the inquiry form with the hotel and the offer. */
(function () {
  var today = new Date();
  var ymd = today.getFullYear() + "-" + String(today.getMonth() + 1).padStart(2, "0") + "-" + String(today.getDate()).padStart(2, "0");

  document.querySelectorAll(".offer[data-expires]").forEach(function (el) {
    if (el.getAttribute("data-expires") < ymd) el.hidden = true;
  });
  document.querySelectorAll("[data-offer-group]").forEach(function (g) {
    if (!g.querySelector(".offer:not([hidden])")) g.hidden = true;
  });
  document.querySelectorAll("[data-offers-section]").forEach(function (s) {
    if (s.querySelector(".offer:not([hidden])")) return;
    var empty = s.querySelector("[data-offers-empty]");
    if (empty) empty.hidden = false; else s.hidden = true;
  });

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
