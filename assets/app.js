// Expand/collapse all accordions + print with everything expanded.
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll("details.card"));
  function setAll(open) { cards.forEach(function (d) { d.open = open; }); }

  var expand = document.getElementById("expand-all");
  var collapse = document.getElementById("collapse-all");
  var printBtn = document.getElementById("print-page");
  if (expand) expand.addEventListener("click", function () { setAll(true); });
  if (collapse) collapse.addEventListener("click", function () { setAll(false); });
  if (printBtn) printBtn.addEventListener("click", function () { window.print(); });

  // Open a card if the URL hash points at it, e.g. #lgd — summaries carry ids via data.
  // Also expand everything before printing and restore afterwards.
  var wasOpen = [];
  window.addEventListener("beforeprint", function () {
    wasOpen = cards.map(function (d) { return d.open; });
    setAll(true);
  });
  window.addEventListener("afterprint", function () {
    cards.forEach(function (d, i) { d.open = wasOpen[i]; });
  });
})();

// Animate skill proficiency bars when their group scrolls into view.
(function () {
  var groups = document.querySelectorAll(".skill-group");
  if (!("IntersectionObserver" in window) ||
      window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    groups.forEach(function (g) { g.classList.add("inview"); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("inview"); io.unobserve(e.target); }
    });
  }, { threshold: 0.25 });
  groups.forEach(function (g) { io.observe(g); });
})();
