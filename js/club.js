// mohammadsiddique.com: the 1% Club home page.
// Panels, the listing-fee sliders, the menu and the request form. Nothing is sent anywhere by this file.
document.addEventListener('DOMContentLoaded', function () {
  var $ = function (id) { return document.getElementById(id); };
  var all = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  // ---- Menu (phones) ----
  var menuBtn = document.querySelector('.menu-btn');
  var nav = $('nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    all('a', nav).forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); });
    });
  }

  // ---- Header goes solid once the panels are behind it ----
  var top = $('top');
  var stage = $('club');
  function onScroll() {
    if (!top || !stage) return;
    top.classList.toggle('is-solid', window.scrollY > stage.offsetHeight - 90);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // ---- Panels: one open at a time on a wide screen ----
  var panels = all('.panel');
  var dots = all('.pager .dot');
  var arrows = all('.pager-arrow');
  var wide = window.matchMedia('(min-width: 861px)');
  var current = 0;

  function open(i, focus) {
    if (i < 0 || i >= panels.length) return;
    current = i;
    panels.forEach(function (p, n) { p.classList.toggle('is-active', n === i); });
    dots.forEach(function (d, n) { if (n === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    arrows.forEach(function (a) { var to = i + Number(a.getAttribute('data-step')); a.disabled = to < 0 || to >= panels.length; });
    if (focus) {
      var target = panels[i].querySelector('.panel-body a, .panel-body button');
      if (target) target.focus({ preventScroll: true });
    }
  }
  panels.forEach(function (p, i) {
    var tab = p.querySelector('.panel-tab');
    if (tab) tab.addEventListener('click', function () { open(i, true); });
  });
  dots.forEach(function (d, i) { d.addEventListener('click', function () { open(i, false); }); });
  arrows.forEach(function (a) { a.addEventListener('click', function () { open(current + Number(a.getAttribute('data-step')), false); }); });
  open(0, false);

  // Swipe left or right anywhere on the panels. Up and down still scrolls the page.
  if (stage) {
    var sx = 0, sy = 0, st = 0, tracking = false;
    stage.addEventListener('touchstart', function (e) {
      if (!wide.matches || e.touches.length !== 1) { tracking = false; return; }
      tracking = true; sx = e.touches[0].clientX; sy = e.touches[0].clientY; st = Date.now();
    }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (!tracking) return;
      tracking = false;
      var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy) * 1.3 || Date.now() - st > 900) return;
      open(current + (dx < 0 ? 1 : -1), false);
    }, { passive: true });
    stage.addEventListener('touchcancel', function () { tracking = false; }, { passive: true });

    // Two-finger sideways scroll on a trackpad does the same.
    var acc = 0, locked = false;
    stage.addEventListener('wheel', function (e) {
      if (!wide.matches || Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
      e.preventDefault();
      if (locked) return;
      acc += e.deltaX;
      if (Math.abs(acc) < 60) return;
      open(current + (acc > 0 ? 1 : -1), false);
      acc = 0; locked = true;
      setTimeout(function () { locked = false; acc = 0; }, 650);
    }, { passive: false });
  }

  document.addEventListener('keydown', function (e) {
    if (!wide.matches || !stage) return;
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    var el = document.activeElement;
    if (el && /^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)) return;
    if (window.scrollY > stage.offsetHeight * 0.6) return;
    e.preventDefault();
    open(current + (e.key === 'ArrowRight' ? 1 : -1), false);
  });

  // ---- Fee sliders: the 1% total against a total commission elsewhere (both sides) ----
  var price = $('sv-price');
  var rate = $('sv-rate');
  if (price && rate) {
    var out = {
      price: $('sv-price-out'), rate: $('sv-rate-out'), keep: $('sv-keep'), sub: $('sv-keep-sub'),
      other: $('sv-other'), otherLabel: $('sv-other-label'), one: $('sv-one'),
      otherFill: $('sv-other-fill'), oneFill: $('sv-one-fill')
    };
    var presets = all('.saver-presets button');
    var money = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
    var pct = function (r) { return (Math.round(r * 100) / 100).toString().replace(/\.0+$/, '') + '%'; };
    var shown = 0;
    var raf = null;

    var paint = function (input) {
      var min = Number(input.min), max = Number(input.max), v = Number(input.value);
      input.style.setProperty('--pct', ((v - min) / (max - min) * 100) + '%');
    };
    // The large figure counts to its new value, so a drag reads as motion.
    var tween = function (to) {
      if (raf) cancelAnimationFrame(raf);
      var from = shown, start = performance.now(), ms = 260;
      var step = function (now) {
        var t = Math.min(1, (now - start) / ms), e = 1 - Math.pow(1 - t, 3);
        shown = from + (to - from) * e;
        out.keep.textContent = money(shown);
        if (t < 1) raf = requestAnimationFrame(step); else shown = to;
      };
      raf = requestAnimationFrame(step);
    };
    var update = function (animate) {
      var p = Number(price.value), r = Number(rate.value);
      var one = p * 0.01, other = p * r / 100, keep = Math.max(0, other - one);
      paint(price); paint(rate);
      out.price.textContent = money(p);
      price.setAttribute('aria-valuetext', money(p));
      out.rate.textContent = pct(r);
      rate.setAttribute('aria-valuetext', pct(r) + ' total commission');
      out.one.textContent = money(one);
      out.other.textContent = money(other);
      out.otherLabel.textContent = pct(r) + ' total commission';
      var topVal = Math.max(one, other) || 1;
      out.otherFill.style.width = (other / topVal * 100) + '%';
      out.oneFill.style.width = (one / topVal * 100) + '%';
      out.sub.textContent = 'on a ' + money(p) + ' sale, compared with a ' + pct(r) + ' total commission';
      if (animate) tween(keep); else { shown = keep; out.keep.textContent = money(keep); }
      presets.forEach(function (b) { b.setAttribute('aria-pressed', Number(b.getAttribute('data-price')) === p ? 'true' : 'false'); });
    };
    price.addEventListener('input', function () { update(true); });
    rate.addEventListener('input', function () { update(true); });
    presets.forEach(function (b) {
      b.addEventListener('click', function () { price.value = b.getAttribute('data-price'); update(true); });
    });
    update(false);
  }

  // ---- Request form: opens the visitor's own email app, addressed to Mohammad ----
  all('form[data-form]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var subject = encodeURIComponent(form.getAttribute('data-subject') || 'Request from mohammadsiddique.com');
      var lines = [];
      all('input, select, textarea', form).forEach(function (el) {
        if (!el.name || !el.value) return;
        var label = form.querySelector('label[for="' + el.id + '"]');
        lines.push((label ? label.textContent : el.name) + ': ' + el.value);
      });
      window.location.href = 'mailto:mohammad@developsacramento.com?subject=' + subject + '&body=' + encodeURIComponent(lines.join('\n'));
      var note = form.querySelector('.form-status');
      if (note) { note.textContent = 'Opening your email app. Press send there to reach Mohammad.'; note.style.display = 'block'; }
    });
  });
});
