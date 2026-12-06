/* Blog page: 1% vs 5% calculator and search.
   Without JavaScript the calculator shows the $750,000 example and every guide stays listed. */
(function () {
  // ---------- Calculator: slider ----------
  var range = document.getElementById('price-range');
  if (range) {
    var out = {
      price: document.getElementById('price-out'),
      one: document.querySelector('[data-out="one"]'),
      five: document.querySelector('[data-out="five"]'),
      keep: document.querySelector('[data-out="keep"]')
    };
    var fmt = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
    var calc = function () {
      var v = parseInt(range.value, 10) || 0;
      var pct = (v - range.min) / (range.max - range.min) * 100;
      range.style.setProperty('--pct', pct + '%');
      range.setAttribute('aria-valuetext', fmt(v));
      out.price.textContent = fmt(v);
      out.one.textContent = fmt(v * 0.01);
      out.five.textContent = fmt(v * 0.05);
      out.keep.textContent = fmt(v * 0.04);
    };
    range.addEventListener('input', calc);
    calc();
  }

  // ---------- Search (index page only) ----------
  var moreGrid = document.querySelector('.b-grid:not([data-pillars])');
  var form = document.querySelector('.b-search');
  if (!moreGrid || !form) return;
  var allTiles = Array.prototype.slice.call(document.querySelectorAll('.b-grid .b-tile'));
  var input = document.getElementById('q');
  var empty = document.querySelector('.b-empty');
  var hero = document.querySelector('.b-hero');
  var calcBox = document.querySelector('.b-calc:not(.b-calc-top)');
  var pillarGrid = document.querySelector('.b-grid[data-pillars]');
  var topic = 'all';
  if (form) form.hidden = false;
  allTiles.forEach(function (t) { if (t.hidden) t.setAttribute('data-featured', ''); });

  function apply() {
    var q = (input && input.value || '').trim().toLowerCase();
    var words = q ? q.split(/\s+/) : [];
    var searching = words.length > 0;
    var shown = 0;
    allTiles.forEach(function (t) {
      var inPillars = pillarGrid && pillarGrid.contains(t);
      var text = t.getAttribute('data-text') || '';
      var okText = words.every(function (w) { return text.indexOf(w) !== -1; });
      var okTopic = inPillars || topic === 'all' || t.getAttribute('data-topic') === topic;
      // The featured guide shows as the large tile unless the reader is searching
      var featuredCopy = t.hasAttribute('data-featured');
      var show = okText && okTopic && (searching || !featuredCopy);
      t.hidden = !show;
      if (show) shown++;
    });
    moreGrid.classList.toggle('is-filtered', topic !== 'all' || searching);
    if (pillarGrid) pillarGrid.classList.toggle('is-filtered', searching);
    if (hero) hero.hidden = searching;
    if (calcBox) calcBox.hidden = searching;
    if (empty) empty.hidden = shown !== 0;
  }

  if (input) input.addEventListener('input', apply);
  if (form) form.addEventListener('submit', function (ev) { ev.preventDefault(); apply(); });
  apply();
})();
