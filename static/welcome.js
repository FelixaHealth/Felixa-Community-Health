/* Welcome screen, the same as Felixa Hermit's: shown once per visit (per browser tab). It has its own script, so it can never lock anyone out of the app.
   The head script (theme.js) puts the class wl-on on the page before the first paint; Start (or Enter) takes it off. */
(function () {
  var w = document.getElementById('welcome'), go = document.getElementById('wl-start'), img = document.getElementById('wl-logo');
  if (!w || !go) return;
  var root = document.documentElement;
  var H = w.querySelector('.wl-h'), P = w.querySelector('.wl-p'), reduce = false;
  try { reduce = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches); } catch (e) { /* no media queries */ }
  var GL = '01ABCDEF23456789#$%&*+=<>/\\|?!@;:~^', cip = [];
  function rnd() { return GL.charAt(Math.floor(Math.random() * GL.length)); }
  /* turn a line of text into one slot per letter: the real letter is locked in later, left to right */
  function cipher(el) {
    var txt = el.textContent;
    el.setAttribute('data-final', txt); el.textContent = '';
    var sr = document.createElement('span'); sr.className = 'wl-sr'; sr.textContent = txt; el.appendChild(sr);
    var vis = document.createElement('span'); vis.setAttribute('aria-hidden', 'true'); el.appendChild(vis);
    var slots = [], words = txt.split(' ');
    words.forEach(function (wd, wi) {
      var ws = document.createElement('span'); ws.className = 'wl-w';
      for (var i = 0; i < wd.length; i++) { var c = document.createElement('span'); c.className = 'wl-ch wl-x'; c.textContent = rnd(); ws.appendChild(c); slots.push({ el: c, ch: wd.charAt(i), at: 0, done: false }); }
      vis.appendChild(ws); if (wi < words.length - 1) vis.appendChild(document.createTextNode(' '));
    });
    /* fix every slot to the width of its real letter, so nothing jumps while it changes */
    slots.forEach(function (sl) { sl.el.className = 'wl-ch'; sl.el.textContent = sl.ch; });
    slots.forEach(function (sl) { sl.wd = sl.el.getBoundingClientRect().width; });
    slots.forEach(function (sl) { sl.el.style.width = sl.wd + 'px'; sl.el.className = 'wl-ch wl-x'; sl.el.textContent = rnd(); });
    var o = { el: el, txt: txt, slots: slots, t0: 0, dur: 0, done: false }; cip.push(o); return o;
  }
  function begin(o, delay, dur) { var now = Date.now(); o.t0 = now + delay; o.dur = dur; var n = o.slots.length; o.slots.forEach(function (sl, i) { sl.at = o.t0 + (i / Math.max(1, n - 1)) * dur * 0.82 + Math.random() * dur * 0.18; }); }
  function finish(o) { o.done = true; o.el.removeAttribute('data-final'); o.el.textContent = o.txt; o.el.setAttribute('data-decoded', '1'); }
  var timer = null, started = false, gen = 0, T = { h: H.textContent, p: P.textContent };
  function tick() {
    var now = Date.now(), all = true;
    cip.forEach(function (o) {
      if (o.done) return; var left = 0;
      o.slots.forEach(function (sl) { if (sl.done) return; if (o.t0 && now >= sl.at) { sl.done = true; sl.el.textContent = sl.ch; sl.el.className = 'wl-ch'; } else { left++; if (Math.random() < 0.55) sl.el.textContent = rnd(); } });
      if (!left) finish(o); else all = false;
    });
    if (all) { clearInterval(timer); w.classList.add('wl-done'); }
  }
  function ready() { if (started) return; started = true; w.classList.add('wl-ready'); if (!reduce && window.__wlc) { begin(window.__wlc.h, 450, 800); begin(window.__wlc.p, 900, 1500); } }
  /* (re)start the whole animation: the text scrambles into code and decodes, the rings turn, the logo rises, Start fades in */
  function play(replay) {
    gen++; var g = gen; cip = []; window.__wlc = null; if (timer) { clearInterval(timer); timer = null; }
    w.classList.remove('wl-ready', 'wl-done', 'wl-out'); started = false;
    H.textContent = T.h; P.textContent = T.p; H.removeAttribute('data-decoded'); P.removeAttribute('data-decoded');
    void w.offsetWidth;
    if (reduce) { w.classList.add('wl-done'); ready(); return; }
    try {
      var oh = cipher(H), op = cipher(P); window.__wlc = { h: oh, p: op }; timer = setInterval(tick, 45);
      setTimeout(function () { if (g !== gen) return; cip.forEach(function (o) { if (!o.done) finish(o); }); w.classList.add('wl-done'); if (timer) clearInterval(timer); }, 7500);
    } catch (e) { w.classList.add('wl-done'); }
    if (replay) ready();
  }
  var seen = !root.classList.contains('wl-on');
  if (seen) { w.classList.add('wl-ready', 'wl-done'); } else { play(false); }
  if (img) { img.onload = ready; if (img.complete && img.naturalWidth) ready(); } else { ready(); }
  setTimeout(ready, 2500);
  w.addEventListener('keydown', function (e) { if (e.key === 'Tab') { e.preventDefault(); go.focus(); } });
  var done = false;
  function start() {
    if (done) return; done = true;
    try { sessionStorage.setItem('phantom-welcomed', '1'); } catch (e) { /* private mode */ }
    w.classList.add('wl-out'); root.classList.remove('wl-on');
    setTimeout(function () { if (done) w.classList.remove('wl-out'); }, 460);
  }
  go.addEventListener('click', start);
  /* the logo of the side menu, and the button in Settings, show the Welcome screen again without reloading the page */
  window.__showWelcome = function (viaKey) {
    if (root.classList.contains('wl-on')) return;
    var side = document.getElementById('side'); if (side) document.body.classList.remove('menu-open');
    root.classList.add('wl-on'); done = false; play(true); if (viaKey) { try { go.focus(); } catch (e) { /* not focusable */ } }
  };
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest && e.target.closest('.side-logo, [data-show-welcome]');
    if (t) { e.preventDefault(); window.__showWelcome(); }
  });
  document.addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.key === ' ') && root.classList.contains('wl-on') && !w.classList.contains('wl-out')) { e.preventDefault(); start(); }
  });
  var logoLink = document.querySelector('.side-logo');
  if (logoLink) { logoLink.setAttribute('title', 'Show the welcome screen'); logoLink.setAttribute('aria-label', 'Felixa Phantom: show the welcome screen'); }
})();
