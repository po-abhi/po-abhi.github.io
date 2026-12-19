// One expand/collapse-all toggle icon button + print with everything expanded.
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll("details.card"));
  function setAll(open) { cards.forEach(function (d) { d.open = open; }); }
  function allOpen() { return cards.length > 0 && cards.every(function (d) { return d.open; }); }

  var toggle = document.getElementById("toggle-all");
  var printBtn = document.getElementById("print-page");

  function syncToggle() {
    if (!toggle) return;
    var expanded = allOpen();
    toggle.setAttribute("aria-pressed", expanded ? "true" : "false");
    toggle.setAttribute("aria-label", expanded ? "Collapse all sections" : "Expand all sections");
    toggle.title = expanded ? "Collapse all" : "Expand all";
    var expandIcon = toggle.querySelector(".icon-expand");
    var collapseIcon = toggle.querySelector(".icon-collapse");
    if (expandIcon) expandIcon.hidden = expanded;
    if (collapseIcon) collapseIcon.hidden = !expanded;
  }

  if (toggle) {
    toggle.addEventListener("click", function () { setAll(!allOpen()); syncToggle(); });
    cards.forEach(function (d) { d.addEventListener("toggle", syncToggle); });
    syncToggle();
  }
  if (printBtn) printBtn.addEventListener("click", function () { window.print(); });

  // Expand everything before printing and restore afterwards.
  var wasOpen = [];
  window.addEventListener("beforeprint", function () {
    wasOpen = cards.map(function (d) { return d.open; });
    setAll(true);
  });
  window.addEventListener("afterprint", function () {
    cards.forEach(function (d, i) { d.open = wasOpen[i]; });
    syncToggle();
  });
})();

// Animate skill proficiency bars when a (default-collapsed) skill group expands.
(function () {
  var groups = document.querySelectorAll("details.skill-group");
  groups.forEach(function (g) {
    g.addEventListener("toggle", function () {
      if (g.open) {
        // Next frame so the bars start from 0 and transition to their level.
        requestAnimationFrame(function () {
          requestAnimationFrame(function () { g.classList.add("inview"); });
        });
      } else {
        g.classList.remove("inview"); // reset so they re-animate next expand
      }
    });
    if (g.open) g.classList.add("inview");
  });
})();
