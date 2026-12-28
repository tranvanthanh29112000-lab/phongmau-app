(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var IMG = function (id, w) { return id.charAt(0) === '/' ? id : 'https://lh3.googleusercontent.com/d/' + id + '=w' + w; };
  window.acheImgFallback = function (el) {
    if (el.dataset.fb || el.dataset.id.charAt(0) === '/') return; el.dataset.fb = 1;
    el.src = 'https://drive.google.com/thumbnail?id=' + el.dataset.id + '&sz=w' + (el.dataset.w || 800);
  };

  /* ---- Hàng còn: lọc, tìm, xem thêm ---- */
  var listEl = $('#list');
  if (listEl && window.PRODUCTS) {
    var all = window.PRODUCTS, state = { k: 'Tất cả', q: '', n: 12, sort: 'new', p: null };
    var qs = $$('#q,#dq'), PG = window.innerWidth >= 1000 ? 16 : 12; state.n = PG;
    var params = new URLSearchParams(location.search);
    if (params.get('loai')) state.k = params.get('loai');
    if (params.get('q')) { state.q = params.get('q'); qs.forEach(function (i) { i.value = state.q; }); }
    var norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd'); };
    var render = function () {
      var list = all.filter(function (p) { return (state.k === 'Tất cả' || p.kind === state.k) && (!state.p || (p.v >= state.p[0] * 1e6 && p.v < state.p[1] * 1e6)) && norm(state.q).split(/\s+/).every(function (w) { return norm(p.name + ' ' + p.cond).indexOf(w) >= 0; }); });
      if (state.sort === 'up') list = list.slice().sort(function (a, b) { return a.v - b.v; });
      if (state.sort === 'down') list = list.slice().sort(function (a, b) { return b.v - a.v; });
      list = list.filter(function (p) { return !p.sold; }).concat(list.filter(function (p) { return p.sold; }));
      var show = list.slice(0, state.n);
      listEl.innerHTML = show.map(function (p) {
        var ph = p.bg ? '<div class="ph fit" style="background:linear-gradient(' + p.bg[0] + ' 0%,' + p.bg[0] + ' 30%,' + p.bg[1] + ' 70%,' + p.bg[1] + ' 100%)">' : '<div class="ph">';
        return '<a class="card" href="/san-pham/' + esc(p.slug) + '">' + ph + '<img loading="lazy" alt="' + esc(p.name + ', ' + p.cond) + '" src="' + IMG(p.img, 600) + '" data-id="' + esc(p.img) + '" data-w="600" onerror="acheImgFallback(this)">' + (p.sold ? '<span class="sold-tag">ĐÃ BÁN</span>' : '') + '</div>' +
          '<div class="cap"><span><span class="n">' + esc(p.name) + '</span><span class="c">' + esc(p.cond) + '</span><span class="p">' + esc(p.price) + '</span></span><span class="go" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#1b1b1b" stroke-width="2"><path d="M7 17L17 7M9 7h8v8"/></svg></span></div></a>';
      }).join('') || '<p style="grid-column:1/-1;margin:20px 0">Chưa có món nào khớp. ' + (state.q ? '<a href="/may-film?q=' + encodeURIComponent(state.q) + '">Tìm “' + esc(state.q) + '” trong máy film</a>, hoặc nhắn' : 'Bạn đổi bộ lọc, hoặc nhắn') + ' <a href="https://zalo.me/0339920370">Zalo</a> để A Chề tìm giúp nha.</p>';
      $('#count').textContent = list.filter(function (p) { return !p.sold; }).length + ' món';
      var more = $('#more');
      more.hidden = list.length <= show.length;
      more.textContent = 'Xem thêm ' + (list.length - show.length) + ' món';
      $$('#kinds .chip').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.k === state.k); });
      $$('#prices .chip').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.p === (state.p ? state.p.join('-') : '')); });
    };
    $('#kinds').addEventListener('click', function (e) { var b = e.target.closest('button.chip'); if (!b) return; state.k = b.dataset.k; state.n = PG; render(); });
    $('#sorts').addEventListener('change', function (e) { state.sort = e.target.value; render(); });
    if ($('#prices')) $('#prices').addEventListener('click', function (e) { var b = e.target.closest('.chip'); if (!b) return; state.p = b.dataset.p ? b.dataset.p.split('-').map(Number) : null; state.n = PG; render(); });
    qs.forEach(function (i) { i.addEventListener('input', function () { state.q = i.value.trim(); state.n = PG; render(); }); });
    var df = $('.dsearch'); if (df) df.addEventListener('submit', function (e) { e.preventDefault(); listEl.scrollIntoView({ block: 'center' }); });
    $('#more').addEventListener('click', function () { state.n += PG; render(); });
    render();
  }


  /* ---- Trang chủ: máy nổi bật tự đổi mỗi 3 giây ---- */
  var hero = $('#hero');
  if (hero && hero.dataset.f) {
    var F = JSON.parse(hero.dataset.f), hi = 0, timer = null, sw = $$('.sw button', hero), feat = $('#feat'), buy = $('#featBuy');
    var show = function (k) {
      hi = k; var f = F[k];
      $('.fn', feat).textContent = f.n; $('.fp', feat).textContent = f.p; buy.href = f.u;
      feat.classList.remove('fi'); void feat.offsetWidth; feat.classList.add('fi');
      sw.forEach(function (b, j) { b.setAttribute('aria-pressed', j === k); });
    };
    var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var start = function () { if (!still && F.length > 1) timer = setInterval(function () { show((hi + 1) % F.length); }, 3000); };
    sw.forEach(function (b) { b.addEventListener('click', function () { clearInterval(timer); show(+b.dataset.i); start(); }); });
    start();
  }

  /* ---- Sản phẩm: soi zoom ---- */
  var z = $('#zoom');
  if (z) {
    var img = $('img', z), hint = $('.hint', z);
    var at = function (cx, cy) { var r = z.getBoundingClientRect(); var x = Math.max(0, Math.min(100, (cx - r.left) / r.width * 100)), y = Math.max(0, Math.min(100, (cy - r.top) / r.height * 100)); img.style.transformOrigin = x + '% ' + y + '%'; img.style.transform = 'scale(2.6)'; hint.textContent = 'Đang soi gần'; };
    var off = function () { img.style.transform = 'scale(1)'; hint.textContent = 'Rà chuột hoặc chạm để soi'; };
    z.addEventListener('mousemove', function (e) { at(e.clientX, e.clientY); });
    z.addEventListener('mouseleave', off);
    z.addEventListener('touchstart', function (e) { var t = e.touches[0]; at(t.clientX, t.clientY); }, { passive: true });
    z.addEventListener('touchmove', function (e) { var t = e.touches[0]; at(t.clientX, t.clientY); e.preventDefault(); }, { passive: false });
    z.addEventListener('touchend', off);
    $$('.thumbs button').forEach(function (b) {
      b.addEventListener('click', function () {
        img.dataset.fb = ''; img.dataset.id = b.dataset.id; img.src = IMG(b.dataset.id, 2000);
        $$('.thumbs button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      });
    });
  }

  /* ---- Tư vấn: gửi form ---- */
  var form = $('#lead');
  if (form) {
    $$('.pick', form).forEach(function (b) { b.addEventListener('click', function () { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); }); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('#leadMsg'), btn = $('button[type=submit]', form);
      var phone = form.phone.value.trim();
      if (!/^[0-9+ .]{9,15}$/.test(phone)) { msg.textContent = 'Bạn nhập giúp số điện thoại Zalo hợp lệ nhé.'; form.phone.focus(); return; }
      var needs = $$('.pick[aria-pressed=true]', form).map(function (b) { return b.textContent; });
      if (form.other.value.trim()) needs.push(form.other.value.trim());
      btn.disabled = true; btn.textContent = 'Đang gửi…'; msg.textContent = '';
      fetch('/api/lead', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ phone: phone, used: form.used.value.trim(), want: form.want.value.trim(), needs: needs.join(', '), hp: form.website.value }) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function () { form.hidden = true; $('#leadOk').hidden = false; })
        .catch(function () { msg.innerHTML = 'Chưa gửi được. Bạn nhắn thẳng Zalo cho A Chề nhé: <a href="https://zalo.me/0339920370">033.992.0370</a>'; })
        .then(function () { btn.disabled = false; btn.textContent = 'Gửi cho A Chề'; });
    });
  }

  /* ---- Cài app ra màn hình ---- */
  var dp = null;
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); dp = e; });
  var standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  $$('[data-install]').forEach(function (b) {
    if (standalone) { b.hidden = true; return; }
    b.addEventListener('click', function () {
      if (dp) { dp.prompt(); dp = null; return; }
      var sh = $('#installSheet'); if (sh) sh.hidden = false;
    });
  });
  var sh = $('#installSheet');
  if (sh) {
    var ua = navigator.userAgent || '';
    var os = function (t) { $$('.tabs2 button', sh).forEach(function (b) { b.setAttribute('aria-selected', b.dataset.os === t); }); $('#st-ios').hidden = t !== 'ios'; $('#st-and').hidden = t !== 'and'; };
    os(/Android/i.test(ua) ? 'and' : 'ios');
    $('#inApp').hidden = !/FBAN|FBAV|FB_IAB|Zalo|Instagram|Messenger/i.test(ua);
    $('.tabs2', sh).addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) os(b.dataset.os); });
    sh.addEventListener('click', function (e) { if (e.target === sh || e.target.closest('[data-close]')) sh.hidden = true; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') sh.hidden = true; });
  }
  if ('serviceWorker' in navigator) window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
})();
