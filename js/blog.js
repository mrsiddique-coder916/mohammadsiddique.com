/* Blog page: 1% vs 5% calculator, topic filter and search.
   Without JavaScript the calculator shows the $750,000 example and every guide stays listed. */
(function () {
  // ---------- Calculator ----------
  var price = document.getElementById('price');
  if (price) {
    var out = {
      one: document.querySelector('[data-out="one"]'),
      five: document.querySelector('[data-out="five"]'),
      keep: document.querySelector('[data-out="keep"]')
    };
    var fmt = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
    var calc = function () {
      var digits = price.value.replace(/[^0-9]/g, '');
      var v = digits ? parseInt(digits, 10) : 0;
      if (v > 99999999) v = 99999999;
      out.one.textContent = fmt(v * 0.01);
      out.five.textContent = fmt(v * 0.05);
      out.keep.textContent = fmt(v * 0.04);
    };
    price.addEventListener('input', function () {
      var digits = price.value.replace(/[^0-9]/g, '').slice(0, 8);
      price.value = digits ? parseInt(digits, 10).toLocaleString('en-US') : '';
      calc();
    });
    calc();
  }

  // ---------- Filter and search ----------
  var moreGrid = document.querySelector('.b-grid:not([data-pillars])');
  var filterBar = document.querySelector('.b-filter');
  if (!moreGrid || !filterBar) return;
  var allTiles = Array.prototype.slice.call(document.querySelectorAll('.b-grid .b-tile'));
  var form = document.querySelector('.b-search');
  var input = document.getElementById('q');
  var empty = document.querySelector('.b-empty');
  var hero = document.querySelector('.b-hero');
  var calcBox = document.querySelector('.b-calc');
  var pillarGrid = document.querySelector('.b-grid[data-pillars]');
  var topic = 'all';
  filterBar.hidden = false;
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

  filterBar.addEventListener('click', function (ev) {
    var b = ev.target.closest('button');
    if (!b) return;
    topic = b.getAttribute('data-topic');
    filterBar.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    apply();
  });
  if (input) input.addEventListener('input', apply);
  if (form) form.addEventListener('submit', function (ev) { ev.preventDefault(); apply(); });
  apply();
})();
