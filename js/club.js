// mohammadsiddique.com: the 1% Club home page.
// Panels, the savings slider, the menu and the request form. Nothing is sent anywhere by this file.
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

  // ---- Panels: one open at a time on a wide screen; the same accordion top to bottom on a phone, opened by scrolling ----
  var panels = all('.panel');
  var dots = all('.pager .dot');
  var arrows = all('.pager-arrow');
  var wide = window.matchMedia('(min-width: 861px)');
  var current = 0;

  var track = $('stage-track');
  // Show panel i as the open one.
  function show(i) {
    current = i;
    panels.forEach(function (p, n) { p.classList.toggle('is-active', n === i); });
    dots.forEach(function (d, n) { if (n === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    arrows.forEach(function (a) { var to = i + Number(a.getAttribute('data-step')); a.disabled = to < 0 || to >= panels.length; });
  }
  // On a phone the accordion is pinned while the page scrolls through the section;
  // each panel owns an equal stretch of that scroll.
  function stretch() {
    if (!stage || !track || panels.length < 2) return 0;
    return (stage.offsetHeight - track.offsetHeight) / (panels.length - 1);
  }
  function stageTop() { return stage.getBoundingClientRect().top + window.scrollY; }
  function open(i, focus) {
    if (i < 0 || i >= panels.length) return;
    var step = wide.matches ? 0 : stretch();
    if (step > 0) {
      // Move the page to that panel's stretch; the scroll handler opens it.
      var smooth = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top: Math.round(stageTop() + i * step), behavior: smooth ? 'smooth' : 'auto' });
    } else {
      show(i);
    }
    if (focus) {
      var target = panels[i].querySelector('.panel-body a, .panel-body button');
      if (target) target.focus({ preventScroll: true });
    }
  }
  var pending = false;
  function followScroll() {
    pending = false;
    if (wide.matches) return;
    var step = stretch();
    if (step <= 0) return;
    var i = Math.round((window.scrollY - stageTop()) / step);
    i = Math.max(0, Math.min(panels.length - 1, i));
    if (i !== current) show(i);
  }
  window.addEventListener('scroll', function () {
    if (pending) return;
    pending = true;
    requestAnimationFrame(followScroll);
  }, { passive: true });
  panels.forEach(function (p, i) {
    var tab = p.querySelector('.panel-tab');
    if (tab) tab.addEventListener('click', function () { open(i, true); });
  });
  dots.forEach(function (d, i) { d.addEventListener('click', function () { open(i, false); }); });
  arrows.forEach(function (a) { a.addEventListener('click', function () { open(current + Number(a.getAttribute('data-step')), false); }); });
  if (panels.length) show(0);
  followScroll();

  // Swipe left or right anywhere on the panels, on any screen size. Up and down still scrolls the page.
  if (stage) {
    var sx = 0, sy = 0, st = 0, tracking = false;
    stage.addEventListener('touchstart', function (e) {
      if (e.touches.length !== 1) { tracking = false; return; }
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

  // ---- Savings slider: the 1% total against a traditional 5% total commission ----
  var price = $('sv-price');
  if (price) {
    var RATE = 5;
    var out = { price: $('sv-price-out'), keep: $('sv-keep'), keepBar: $('sv-keep-bar'), other: $('sv-other'), one: $('sv-one') };
    var presets = all('.saver-presets button');
    var money = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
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
      var p = Number(price.value);
      var one = p * 0.01, other = p * RATE / 100, keep = other - one;
      paint(price);
      out.price.textContent = money(p);
      price.setAttribute('aria-valuetext', money(p));
      out.one.textContent = money(one);
      out.other.textContent = money(other);
      out.keepBar.textContent = money(keep);
      if (animate) tween(keep); else { shown = keep; out.keep.textContent = money(keep); }
      presets.forEach(function (b) { b.setAttribute('aria-pressed', Number(b.getAttribute('data-price')) === p ? 'true' : 'false'); });
    };
    price.addEventListener('input', function () { update(true); });
    presets.forEach(function (b) {
      b.addEventListener('click', function () { price.value = b.getAttribute('data-price'); update(true); });
    });
    update(false);
  }

  // ---- Request form: sent to Mohammad by Web3Forms; falls back to the visitor's email app ----
  var FORM_KEY = 'fc34c7ab-2e68-4a90-91d3-c7163297335f';
  var TO = 'mohammad.siddique@joystapp.com';
  all('form[data-form]').forEach(function (form) {
    // Return or Next on the keyboard moves to the next box; on the last box it sends.
    var boxes = all('input:not([type=hidden]):not([type=checkbox]):not([hidden]), select, textarea', form);
    boxes.forEach(function (el, i) {
      if (el.tagName === 'INPUT') el.setAttribute('enterkeyhint', i === boxes.length - 1 ? 'send' : 'next');
      el.addEventListener('keydown', function (ev) {
        if (ev.key !== 'Enter' || el.tagName === 'TEXTAREA' || ev.isComposing) return;
        ev.preventDefault();
        var next = boxes[i + 1];
        if (next) next.focus(); else if (form.requestSubmit) form.requestSubmit(); else form.submit();
      });
    });
    var note = form.querySelector('.form-status');
    var button = form.querySelector('button[type="submit"]');
    var say = function (text) { if (note) { note.textContent = text; note.style.display = 'block'; } };
    var fields = function () {
      var out = [];
      all('input, select, textarea', form).forEach(function (el) {
        if (!el.name || !el.value || el.name === 'botcheck') return;
        var label = form.querySelector('label[for="' + el.id + '"]');
        out.push([label ? label.textContent : el.name, el.value]);
      });
      return out;
    };
    var mailto = function (subject, rows) {
      window.location.href = 'mailto:' + TO + '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(rows.map(function (r) { return r[0] + ': ' + r[1]; }).join('\n'));
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bot = form.querySelector('[name="botcheck"]');
      if (bot && bot.checked) return;
      var subject = form.getAttribute('data-subject') || 'Request from mohammadsiddique.com';
      var rows = fields();
      var data = { access_key: FORM_KEY, subject: subject, from_name: 'mohammadsiddique.com', page: location.pathname };
      rows.forEach(function (r) { data[r[0]] = r[1]; });
      // Standard names, used by Web3Forms for the sender's name and any confirmation email.
      var nameBox = form.querySelector('input[name="name"]');
      if (nameBox && nameBox.value) data.name = nameBox.value;
      var email = form.querySelector('input[type="email"]');
      if (email && email.value) { data.email = email.value; data.replyto = email.value; }
      if (button) button.disabled = true;
      say('Sending...');
      fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) { return r.json(); }).then(function (res) {
        if (!res || !res.success) throw new Error('not sent');
        var who = nameBox && nameBox.value ? nameBox.value.split(' ')[0] : '';
        var sentTo = email && email.value ? email.value : '';
        var when = new Date().toLocaleString('en-US', { weekday: 'long', hour: 'numeric', minute: '2-digit' });
        var done = document.createElement('div');
        done.className = 'form-done';
        done.setAttribute('role', 'status');
        done.setAttribute('tabindex', '-1');
        done.innerHTML = '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" stroke-width="2"/><path d="M14 25l7 7 14-15" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
          '<h3></h3><p class="form-done-text"></p><p class="form-done-help">If you do not hear back, call or text <a href="tel:+19164105098">916-410-5098</a> or email <a href="mailto:mohammad.siddique@joystapp.com">mohammad.siddique@joystapp.com</a>.</p>' +
          '<p class="form-done-dre">Mohammad Siddique, CalDRE #01372236</p>' +
          '<button type="button" class="btn btn-line form-again">Send another request</button>';
        done.querySelector('h3').textContent = 'Request sent' + (who ? ', thank you ' + who : '') + '.';
        done.querySelector('.form-done-text').textContent = 'Mohammad received your request on ' + when + '.' + (sentTo ? ' Any reply will go to ' + sentTo + '.' : '');
        form.reset();
        if (note) note.style.display = 'none';
        Array.prototype.forEach.call(form.children, function (c) { c.hidden = true; });
        form.appendChild(done);
        done.focus();
        done.scrollIntoView({ behavior: 'smooth', block: 'center' });
        done.querySelector('.form-again').addEventListener('click', function () {
          form.removeChild(done);
          Array.prototype.forEach.call(form.children, function (c) { if (!c.classList.contains('form-status') && c.name !== 'botcheck') c.hidden = false; });
        });
      }).catch(function () {
        say('The form could not send just now, so your email app will open with your details. Press send there, or call 916-410-5098.');
        mailto(subject, rows);
      }).then(function () { if (button) button.disabled = false; });
    });
  });
});
