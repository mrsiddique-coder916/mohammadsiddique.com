/* Blog page: topic filter and search. Without JavaScript every guide stays listed. */
(function () {
  var list = document.querySelector('.bcards');
  if (!list) return;
  var cards = Array.prototype.slice.call(list.querySelectorAll('.bcard'));
  var chips = document.querySelector('.chips');
  var form = document.querySelector('.blog-search');
  var input = document.getElementById('q');
  var empty = document.querySelector('.blog-empty');
  var topic = 'all';
  if (chips) chips.hidden = false;
  if (form) form.hidden = false;

  function apply() {
    var q = (input && input.value || '').trim().toLowerCase();
    var words = q ? q.split(/\s+/) : [];
    var shown = 0;
    cards.forEach(function (c) {
      var okTopic = topic === 'all' || c.getAttribute('data-topic') === topic;
      var text = c.getAttribute('data-text') || '';
      var okText = words.every(function (w) { return text.indexOf(w) !== -1; });
      // The featured guide repeats at the top of the list only while filtering
      var dup = c.classList.contains('is-featured') && topic === 'all' && !words.length;
      var show = okTopic && okText && !dup;
      c.hidden = !show;
      if (show) shown++;
    });
    if (empty) empty.hidden = shown !== 0;
  }

  if (chips) chips.addEventListener('click', function (ev) {
    var b = ev.target.closest('.chip');
    if (!b) return;
    topic = b.getAttribute('data-topic');
    chips.querySelectorAll('.chip').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    apply();
  });
  if (input) input.addEventListener('input', apply);
  if (form) form.addEventListener('submit', function (ev) { ev.preventDefault(); apply(); list.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  apply();
})();
