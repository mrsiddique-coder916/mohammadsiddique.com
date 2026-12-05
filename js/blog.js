/* Blog page: topic filter and search. Without JavaScript every guide stays listed. */
(function () {
  var grid = document.querySelector('.b-grid');
  var topicsBar = document.querySelector('.b-filter');
  if (!grid || !topicsBar) return;
  var tiles = Array.prototype.slice.call(grid.querySelectorAll('.b-tile'));
  var form = document.querySelector('.b-search');
  var input = document.getElementById('q');
  var empty = document.querySelector('.b-empty');
  var hero = document.querySelector('.b-hero');
  var topic = 'all';
  topicsBar.hidden = false;
  if (form) form.hidden = false;

  function apply() {
    var q = (input && input.value || '').trim().toLowerCase();
    var words = q ? q.split(/\s+/) : [];
    var filtering = topic !== 'all' || words.length > 0;
    var shown = 0;
    tiles.forEach(function (t) {
      var featuredCopy = t.hasAttribute('data-featured');
      var okTopic = topic === 'all' || t.getAttribute('data-topic') === topic;
      var text = t.getAttribute('data-text') || '';
      var okText = words.every(function (w) { return text.indexOf(w) !== -1; });
      // The featured guide shows as the large tile until the reader filters
      var show = okTopic && okText && (filtering || !featuredCopy);
      t.hidden = !show;
      if (show) shown++;
    });
    grid.classList.toggle('is-filtered', filtering);
    if (hero) hero.hidden = filtering;
    if (empty) empty.hidden = shown !== 0;
  }

  tiles.forEach(function (t) { if (t.hidden) t.setAttribute('data-featured', ''); });

  topicsBar.addEventListener('click', function (ev) {
    var b = ev.target.closest('button');
    if (!b) return;
    topic = b.getAttribute('data-topic');
    topicsBar.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    apply();
  });
  if (input) input.addEventListener('input', apply);
  if (form) form.addEventListener('submit', function (ev) { ev.preventDefault(); apply(); });
  apply();
})();
