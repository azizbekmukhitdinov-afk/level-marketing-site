(function () {
  'use strict';
  var D = document, U = {"gads": "AW-300446964", "lead": "AW-300446964/h2TSCL_Im7YdEPTpoY8B", "modal": "<div class=\"lm-modal\" id=\"lead-modal\" hidden role=\"dialog\" aria-modal=\"true\" aria-label=\"Записаться на бесплатный аудит\">\n  <form class=\"lead-form lm-box\" action=\"https://hook.eu2.make.com/an8o5307xfa32qt9kxvrnjtibu878iyi\" method=\"post\" data-lang=\"ru\" data-phone-bad=\"Введите номер телефона полностью\" data-need-label=\"Что вам нужно?\">\n    <button class=\"lm-x\" type=\"button\" aria-label=\"×\">×</button>\n    <div class=\"lf-fields\">\n      <h2>Записаться на бесплатный аудит</h2>\n      <p class=\"muted\">Свяжемся в течение 30 минут в рабочее время</p>\n      <label>Ваше имя<input name=\"name\" required maxlength=\"80\" autocomplete=\"name\"></label>\n      <label>Телефон<input name=\"phone\" type=\"tel\" required maxlength=\"25\" autocomplete=\"tel\" value=\"+998 \" inputmode=\"tel\"></label>\n      <label>Ваш бизнес и задача<input name=\"niche\" required maxlength=\"200\" placeholder=\"Например: ресторан, нужно больше заявок из Instagram\"></label>\n      <fieldset class=\"need\"><legend>Что вам нужно?</legend><label class=\"opt\"><input type=\"radio\" name=\"need\" value=\"Таргетированная реклама\" required><span>Таргетированная реклама</span></label><label class=\"opt\"><input type=\"radio\" name=\"need\" value=\"SMM и контент\"><span>SMM и контент</span></label><label class=\"opt\"><input type=\"radio\" name=\"need\" value=\"Reels / видео\"><span>Reels / видео</span></label><label class=\"opt\"><input type=\"radio\" name=\"need\" value=\"Всё вместе\"><span>Всё вместе</span></label></fieldset>\n      <input class=\"hp\" name=\"hp\" tabindex=\"-1\" autocomplete=\"off\" aria-hidden=\"true\">\n      <button class=\"btn\" type=\"submit\">Отправить заявку</button>\n      <p class=\"consent\">Нажимая кнопку, вы соглашаетесь с <a href=\"/ru/konfidencialnost/\">политикой конфиденциальности</a>.</p>\n      <p class=\"lf-err\" role=\"alert\">Не получилось отправить. Позвоните или напишите нам в Telegram: <a href=\"tel:+998874259090\">+998 87 425 90 90</a> · <a href=\"https://t.me/levelhr\" target=\"_blank\" rel=\"noopener\">@levelhr</a></p>\n    </div>\n    <div class=\"lf-ok\"><h2>Спасибо, заявка принята!</h2><p>Маркетолог свяжется с вами в течение 30 минут в рабочее время.</p></div>\n  </form>\n</div>", "bar": "<nav class=\"mbar\" aria-label=\"Связаться с нами\"><a href=\"tel:+998874259090\"><svg viewBox=\"0 0 24 24\" width=\"20\" height=\"20\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M5 3.5h4l1.6 4.6-2.3 1.7a13 13 0 0 0 5.9 5.9l1.7-2.3 4.6 1.6v4a1.8 1.8 0 0 1-2 1.8A17 17 0 0 1 3.200 5.500a1.8 1.8 0 0 1 1.8-2Z\"/></svg>Позвонить</a><a href=\"https://t.me/levelhr\" target=\"_blank\" rel=\"noopener\"><svg viewBox=\"0 0 24 24\" width=\"20\" height=\"20\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\" stroke-linecap=\"round\" aria-hidden=\"true\"><path d=\"M21 4 3 11.200l6 2.100L11.300 20l3.200-4 4.500 3.300L21 4ZM9 13.300 16.500 8\"/></svg>Telegram</a><a class=\"btn\" href=\"/ru/zayavka/\" data-lead>Бесплатный аудит</a></nav>"};
  /* Google tag: conversions work at once, the heavy script itself waits until the reader does something */
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date()); gtag('config', U.gads); window.LM_GADS = U.lead;
  var tagged = false;
  function loadTag() {
    if (tagged || !U.gads) return; tagged = true;
    var s = D.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + U.gads; D.head.appendChild(s);
  }
  if (D.documentElement.hasAttribute('data-ads') || /[?&](gclid|gbraid|wbraid|gad_source|gad_campaignid|utm_source)=/.test(location.search)) loadTag();
  else {
    ['pointerdown', 'keydown', 'touchstart'].forEach(function (e) { addEventListener(e, loadTag, {once: true, passive: true}); });
    var later = function () { setTimeout(loadTag, 5000); };
    if (D.readyState === 'complete') later(); else addEventListener('load', later);
  }
  D.body.insertAdjacentHTML('beforeend', U.modal + U.bar);
  /* the bar with three ways to reach us: on a phone, after the first screen, and only while no other button or form is in sight */
  var bar = D.querySelector('.mbar'), near = new Set(), tick = false;
  if (bar && window.IntersectionObserver) {
    var place = function () { tick = false; bar.classList.toggle('on', scrollY > innerHeight * .8 && !near.size); };
    var io = new IntersectionObserver(function (list) { list.forEach(function (e) { near[e.isIntersecting ? 'add' : 'delete'](e.target); }); place(); });
    D.querySelectorAll('.lead-hero, .final, .foot, .post-cta, .c-out, #contact, .nbox, .vrow, main .btn').forEach(function (e) { io.observe(e); });
    addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(place); } }, {passive: true});
  }
})();
(function () {
  var q = new URLSearchParams(location.search), us = (q.get('utm_source') || '').toLowerCase(), src = '';
  if (us.indexOf('yandex') > -1 || q.get('yclid')) src = 'Yandex';
  else if (us.indexOf('google') > -1 || q.get('gclid') || q.get('gbraid') || q.get('wbraid')) src = 'Google';
  else if (us.indexOf('linkedin') > -1) src = 'LinkedIn';
  else if (us.indexOf('facebook') > -1) src = 'Facebook';
  var keep = {};
  if (src) keep = {source: src, utm_source: us, utm_campaign: q.get('utm_campaign') || '', utm_term: q.get('utm_term') || ''};
  try {
    if (src) localStorage.setItem('lm_src', JSON.stringify(keep));
    else keep = JSON.parse(localStorage.getItem('lm_src') || '{}') || {};
  } catch (e) {}
  document.querySelectorAll('form.lead-form').forEach(function (f) {
    var phone = f.querySelector('[name=phone]');
    phone.addEventListener('input', function () { phone.setCustomValidity(''); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = phone.value.replace(/[^\d+]/g, ''), n;
      while (/^\+?998(\+\d{11}|00\d{10}|998\d{8}|[78][79]\d{9}$)/.test(v)) v = v.replace(/^\+?998/, '');
      n = v.replace(/\D/g, '').replace(/^00/, '').replace(/^8(?=[79]\d{9}$)/, '7');
      if (n.length === 9 && v[0] !== '+') n = '998' + n;
      if (n.length < (v[0] === '+' ? 10 : 11) || n.length > 15 || /^(998)?0/.test(n) || (n.indexOf('998') === 0 && n.length !== 12)) {
        phone.setCustomValidity(f.dataset.phoneBad); phone.reportValidity(); return;
      }
      var d = new URLSearchParams(new FormData(f));
      d.set('phone', '+' + n);
      var need = f.querySelector('[name=need]:checked');
      if (need) d.set('niche', (d.get('niche') || '') + ' | ' + f.dataset.needLabel + ': ' + need.value);
      d.delete('need');
      f.querySelectorAll('[data-add]').forEach(function (x) {
        var c = x.tagName === 'SELECT' ? x : x.querySelector(':checked');
        if (c && c.value) d.set('niche', (d.get('niche') || '') + ' | ' + x.dataset.add + ': ' + c.value);
      });
      d.delete('how'); d.delete('budget');
      d.set('source', keep.source || 'Sayt levelm.uz');
      d.set('utm_source', keep.utm_source || '');
      d.set('utm_campaign', keep.utm_campaign || '');
      d.set('utm_term', keep.utm_term || '');
      d.set('lang', f.dataset.lang);
      d.set('page', location.origin + location.pathname);
      var btn = f.querySelector('button[type=submit]');
      btn.disabled = true; f.classList.remove('failed');
      fetch(f.action, {method: 'POST', body: d}).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        f.classList.add('sent');
        try {
          if (window.ym && window.LM_YM) ym(window.LM_YM, 'reachGoal', 'lead');
          if (window.gtag && window.LM_GADS) gtag('event', 'conversion', {send_to: window.LM_GADS});
        } catch (x) {}
      }).catch(function () { f.classList.add('failed'); btn.disabled = false; f.querySelector('.lf-err').scrollIntoView({block: 'center'}); });
    });
  });
  var m = document.getElementById('lead-modal'), last = null;
  if (!m) return;
  /* while the form is open, Tab stays inside it; after closing the reader is back at the button */
  function hold(on) { document.querySelectorAll('body > :not(.lm-modal):not(.s-panel):not(script)').forEach(function (e) { e.inert = on; }); }
  function close() {
    m.hidden = true; document.body.classList.remove('lm-open'); hold(false);
    if (last && !last.getClientRects().length) last = document.querySelector('.burger');
    if (last) last.focus();
  }
  document.querySelectorAll('a[data-lead]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var own = document.querySelector('.lead-hero .lead-form input[name=name]');
      if (own) { own.scrollIntoView({behavior: 'smooth', block: 'center'}); own.focus(); return; }
      last = a; m.hidden = false; document.body.classList.add('lm-open'); hold(true);
      var first = m.querySelector('input[name=name]'); if (first) setTimeout(function () { first.focus(); }, 50);
    });
  });
  m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.lm-x')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) close(); });
})();
(function () {
  'use strict';
  var D = document, U = {"index": "/search/ru.json", "blog": "/ru/blog/", "none": "Ничего не нашлось. Попробуйте другое слово или выберите тему.", "topics": ["Таргет", "Instagram", "Видео и Reels", "Заявки", "SMM", "Telegram", "Google и SEO", "Ниши", "Выбор агентства", "Бренд", "Продажи", "CRM и KPI", "Нейросети", "Открыть дело", "Финансы", "Налоги и документы", "Торговля и импорт", "Команда", "Профессии", "Приложения", "Безопасность", "Кейс"], "panel": "<div class=\"s-panel\" id=\"s-panel\" hidden role=\"dialog\" aria-modal=\"true\" aria-label=\"Поиск\"><div class=\"s-box\"><button class=\"s-x\" type=\"button\" aria-label=\"Закрыть\">×</button><form class=\"search\" id=\"s-form\" role=\"search\" action=\"/ru/blog/\" method=\"get\"><label><svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" aria-hidden=\"true\"><circle cx=\"11\" cy=\"11\" r=\"7\"/><path d=\"M16.2 16.2 21 21\"/></svg><input type=\"search\" name=\"q\" placeholder=\"Например: цена таргета\" aria-label=\"Поиск\" autocomplete=\"off\" enterkeyhint=\"search\"></label><div class=\"s-out\" hidden></div></form><div class=\"chips wraps\"><a class=\"chip\" href=\"/ru/tema/targetirovannaya-reklama/\">Таргет</a><a class=\"chip\" href=\"/ru/tema/instagram/\">Instagram</a><a class=\"chip\" href=\"/ru/tema/video-i-reels/\">Видео и Reels</a><a class=\"chip\" href=\"/ru/tema/zayavki-i-lidy/\">Заявки</a><a class=\"chip\" href=\"/ru/tema/smm-i-kontent/\">SMM</a><a class=\"chip\" href=\"/ru/tema/telegram/\">Telegram</a><a class=\"chip\" href=\"/ru/tema/google-i-seo/\">Google и SEO</a><a class=\"chip\" href=\"/ru/tema/marketing-po-nisham/\">Ниши</a><a class=\"chip\" href=\"/ru/tema/marketingovoe-agentstvo/\">Выбор агентства</a><a class=\"chip\" href=\"/ru/tema/brend-i-dizajn/\">Бренд</a><a class=\"chip\" href=\"/ru/tema/prodazhi/\">Продажи</a><a class=\"chip\" href=\"/ru/tema/crm-i-analitika/\">CRM и KPI</a></div></div></div>"};
  /* menu */
  var burger = D.querySelector('.burger');
  function shut() { D.body.classList.remove('menu-open'); if (burger) burger.setAttribute('aria-expanded', false); }
  if (burger) {
    burger.addEventListener('click', function () { this.setAttribute('aria-expanded', D.body.classList.toggle('menu-open')); });
    D.querySelectorAll('#menu a').forEach(function (a) { a.addEventListener('click', shut); });
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && D.body.classList.contains('menu-open')) { shut(); burger.focus(); } });
  }
  /* pages open faster: the browser fetches a page when the reader is about to open it */
  if (window.HTMLScriptElement && HTMLScriptElement.supports && HTMLScriptElement.supports('speculationrules')) {
    var r = D.createElement('script'); r.type = 'speculationrules';
    r.textContent = JSON.stringify({prefetch: [{where: {and: [{href_matches: '/*'}, {not: {href_matches: '/*.(jpg|xml|json|mp4)'}}]}, eagerness: 'moderate'}]});
    D.head.appendChild(r);
  }
  /* search: the list of titles is loaded only when somebody searches */
  var index = null, loading = null;
  var CYR = {'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ж':'j','з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'x','ц':'s','ч':'ch','ш':'sh','щ':'sh','ы':'i','ъ':'','ь':'','э':'e','ю':'yu','я':'ya','ё':'yo','ў':'o','қ':'q','ғ':'g','ҳ':'h'};
  function lat(x) { return D.documentElement.lang === 'uz' ? x.toLowerCase().replace(/[а-яёўқғҳ]/g, function (c) { return CYR[c] || ''; }) : x; }
  function norm(x) { x = lat(x); return x.toLowerCase().replace(/ё/g, 'е').replace(/[‘’ʻʼ'`]/g, '').replace(/ў/g, 'о').replace(/[^a-zа-я0-9ғқҳ]+/g, ' ').trim(); }
  function load() {
    if (!loading) loading = fetch(U.index).then(function (r) { return r.json(); }).then(function (j) {
      index = j.map(function (x) { var n = norm(x[0]); return {t: x[0], s: x[1], c: x[2], m: x[3] || 0, n: ' ' + n + ' ', k: ' ' + n + ' ' + x[1].replace(/-/g, ' ')}; });
    }).catch(function () { loading = null; });
    return loading;
  }
  function find(q, limit) {
    var words = norm(q).split(' ').filter(Boolean);
    if (!words.length || !index) return [];
    function run(ws, less) {
      var out = [];
      index.forEach(function (x) {
        var score = 0;
        for (var i = 0; i < ws.length; i++) {
          var at = x.k.indexOf(' ' + ws[i]);
          if (at < 0) return;
          score += (x.n.indexOf(' ' + ws[i] + ' ') >= 0 ? 6 : 3) + (at < 2 ? 5 : at < 24 ? 2 : 0);
        }
        out.push([score - x.t.length / 60 + x.m * 5 - less, x]);
      });
      return out;
    }
    /* the words as typed and without their endings; the main articles of a topic (m) go first */
    var seen = {}, res = run(words, 0).concat(run(words.map(function (w) { return w.length > 5 ? w.slice(0, -2) : w.length > 3 ? w.slice(0, -1) : w; }), 2));
    res = res.sort(function (a, b) { return b[0] - a[0]; }).filter(function (x) { var k = x[1].s; return seen[k] ? false : seen[k] = true; });
    return res.slice(0, limit).map(function (x) { return x[1]; });
  }
  function esc(x) { return x.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function bind(form) {
    var input = form.querySelector('input'), box = form.querySelector('.s-out'), n = 0;
    function show(limit) {
      var q = input.value, my = ++n;
      if (norm(q).length < 2) { box.innerHTML = ''; box.hidden = true; return; }
      load().then(function () {
        if (my !== n || !index) return;
        var res = find(q, limit);
        box.innerHTML = res.length ? res.map(function (x) { return '<a href="' + U.blog + x.s + '/"><span>' + esc(x.t) + '</span><small>' + esc(U.topics[x.c] || '') + '</small></a>'; }).join('') : '<p>' + esc(U.none) + '</p>';
        box.hidden = false;
      });
    }
    input.addEventListener('focus', function () { load(); if (box.innerHTML) box.hidden = false; });
    if (form.closest('main')) D.addEventListener('pointerdown', function (e) { if (!form.contains(e.target)) box.hidden = true; });
    input.addEventListener('input', function () { show(8); });
    form.addEventListener('submit', function (e) { e.preventDefault(); show(40); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { var a = box.querySelector('a'); if (a) { e.preventDefault(); a.focus(); } }
    });
    box.addEventListener('keydown', function (e) {
      var a = D.activeElement, to = e.key === 'ArrowDown' ? a.nextElementSibling : e.key === 'ArrowUp' ? (a.previousElementSibling || input) : null;
      if (to) { e.preventDefault(); to.focus(); }
    });
    return {input: input, show: show};
  }
  var own = D.querySelector('main form.search'), ownSearch = own && bind(own), panel = null, ps;
  if (own) {
    var q0 = new URLSearchParams(location.search).get('q');
    if (q0) { ownSearch.input.value = q0; ownSearch.show(40); }
  }
  /* while the panel is open, Tab stays inside it; after closing the reader is back where they were */
  var last = null;
  function hold(on) { D.querySelectorAll('body > :not(.lm-modal):not(.s-panel):not(script)').forEach(function (e) { e.inert = on; }); }
  function closePanel() { panel.hidden = true; D.body.classList.remove('s-open'); hold(false); if (last) last.focus(); }
  D.querySelectorAll('[data-search]').forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.preventDefault(); shut();
      if (own) { own.scrollIntoView({block: 'center'}); ownSearch.input.focus(); return; }
      if (!panel) {
        D.body.insertAdjacentHTML('beforeend', U.panel); panel = D.getElementById('s-panel'); ps = bind(panel.querySelector('form'));
        panel.addEventListener('click', function (e) { if (e.target === panel || e.target.closest('.s-x')) closePanel(); });
        D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) closePanel(); });
      }
      last = b; panel.hidden = false; D.body.classList.add('s-open'); hold(true); ps.input.focus();
    });
  });
  /* client videos play inside their own card, one at a time */
  D.querySelectorAll('[data-video]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      var box = D.createElement('div'), subs = JSON.parse(a.dataset.video), v; box.className = 'vbox';
      box.innerHTML = '<video controls playsinline preload="auto" src="' + a.getAttribute('href') + '" poster="' + a.querySelector('img').getAttribute('src') + '" aria-label="' + a.getAttribute('aria-label').replace(/"/g, '&quot;') + '">'
        + subs.map(function (s) { return '<track kind="subtitles" srclang="' + s[0] + '" label="' + s[1] + '" src="' + s[2] + '"' + (s[3] ? ' default' : '') + '>'; }).join('') + '</video>';
      a.hidden = true; a.parentNode.insertBefore(box, a); v = box.firstChild;
      v.addEventListener('play', function () { D.querySelectorAll('.vbox video').forEach(function (o) { if (o !== v) o.pause(); }); });
      /* Safari switches every track off while it loads the file: turn the right one on once more when the video starts */
      function captions() { subs.forEach(function (s, i) { if (v.textTracks[i]) v.textTracks[i].mode = s[3] ? 'showing' : 'disabled'; }); }
      captions(); v.addEventListener('playing', captions, {once: true});
      /* at the end the cover is back; in full screen only after leaving it */
      function done() {
        if (!v.ended || !box.parentNode || D.fullscreenElement || v.webkitDisplayingFullscreen) return;
        var f = box.contains(D.activeElement); box.remove(); a.hidden = false; if (f) a.focus({preventScroll: true});
      }
      ['ended', 'fullscreenchange', 'webkitendfullscreen'].forEach(function (n) { v.addEventListener(n, done); });
      v.addEventListener('webkitbeginfullscreen', function () { v.className = 'big'; });
      v.addEventListener('webkitendfullscreen', function () { v.className = ''; });
      var p = v.play(); if (p && p.catch) p.catch(function () {});
      v.focus({preventScroll: true}); box.scrollIntoView({block: 'nearest', inline: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
    });
  });
  /* the chip of the open topic is in view */
  var on = D.querySelector('.chips .chip.on'); if (on) on.parentNode.scrollLeft = on.offsetLeft - on.parentNode.offsetLeft - 16;
  /* share and copy */
  D.querySelectorAll('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (navigator.share) { navigator.share({title: D.title, url: location.origin + location.pathname}).catch(function () {}); return; }
      window.open('https://t.me/share/url?url=' + encodeURIComponent(location.origin + location.pathname) + '&text=' + encodeURIComponent(D.querySelector('h1').textContent), '_blank', 'noopener');
    });
  });
  D.querySelectorAll('[data-copy]').forEach(function (b) {
    var old = b.textContent;
    b.addEventListener('click', function () {
      var from = D.getElementById(b.dataset.copy), text = from ? from.innerText.replace(/\t/g, ': ') : location.origin + location.pathname;
      navigator.clipboard.writeText(text).then(function () { b.textContent = b.dataset.done; setTimeout(function () { b.textContent = old; }, 1800); });
    });
  });
})();
