/* Khung chat chọn máy (góc dưới bên phải) và trang /xem-bo. Bộ não nằm ở assets/goi-y.js */
(function () {
  var A = window.AcheGoiY, me = document.currentScript, SRC = me ? me.dataset.gear : '/assets/gear.json', ZALO = 'https://zalo.me/0339920370', G = null, wait = null;
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var load = function () { if (!wait) wait = fetch(SRC).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (g) { G = g; return g; }).catch(function (e) { wait = null; throw e; }); return wait; };
  var full = function (v) { return String(v).replace(/\B(?=(\d{3})+$)/g, '.') + 'đ'; };
  var ico = function (d, w) { return '<svg width="' + (w || 20) + '" height="' + (w || 20) + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var CHAT = 'M4 5h16v11H10l-5 4v-4H4z';

  /* ---------- Trang xem bộ ---------- */
  var xb = document.getElementById('xem-bo');
  if (xb) load().then(function () {
    var p = new URLSearchParams(location.search), b = G.body.filter(function (x) { return x.id === p.get('b'); })[0];
    var ls = (p.get('l') || '').split(',').map(function (i) { return G.lens.filter(function (l) { return l.id === i; })[0]; }).filter(Boolean);
    var parts = (b ? [b] : []).concat(ls), ff = b ? b.ff : 1.6;
    if (!parts.length) { xb.innerHTML = '<div class="hd"><h1>Bộ này hiện không còn trên web</h1><p>Bạn bấm nút Hỏi chọn máy để coi bộ khác, hoặc nhắn A Chề.</p><p><a class="btn" style="display:inline-flex" href="/hang-con">Xem hàng còn</a></p></div>'; return; }
    var name = parts.map(function (x) { return x.n; }).join(' + ');
    document.title = name + ' · A Chề Camera';
    var bad = b && ls.some(function (l) { return !A.fits(b, l); });
    xb.innerHTML = '<div class="hd"><h1>' + esc(name) + '</h1><ul class="ds">' + (b ? A.describe({ body: b, lens: ls }, []) : ls.map(function (l) { return A.lensText(l, ff); })).map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') +
      ls.filter(function (l) { return l.note; }).map(function (l) { return '<li>' + esc(l.note) + '</li>'; }).join('') + (bad ? '<li><b>Lens này không gắn được lên ' + esc(b.n) + '.</b></li>' : '') + '</ul></div>' +
      parts.map(function (x, k) {
        return '<fieldset class="pt"><legend>' + (k || !b ? 'Lens ' : 'Body ') + esc(x.n) + '</legend><p class="hp1">' + (x.units.length > 1 ? 'Có ' + x.units.length + ' cây, bạn chọn một. Cây trầy thì rẻ hơn, cây đẹp thì mắc hơn.' : 'Trên web đang có 1 cây.') + '</p>' +
          x.units.map(function (u, i) { return '<label class="xb-u"><input type="radio" name="p' + k + '" value="' + i + '"' + (i ? '' : ' checked') + '><img src="' + esc(u.i) + '" alt="" loading="lazy"><span class="c">' + esc(u.c) + '<br><a href="/san-pham/' + esc(u.u) + '">Xem hình thật cây này</a></span><b>' + full(u.p) + '</b></label>'; }).join('') + '</fieldset>';
      }).join('') + '<aside class="xb-s"><div class="xb-p"><div class="r"><span>Tổng bộ bạn chọn</span><b id="xbT" aria-live="polite"></b></div><a class="gy-a" id="xbZ" href="' + ZALO + '">Hỏi mua qua Zalo</a></div><div class="xb-i"><p>Bấm hỏi mua là web chép sẵn tên bộ, qua Zalo bạn dán vào khung nhắn là xong.</p><p>Nếu cây này vừa bán thì A Chề chỉ bạn cây tương đương.</p></div></aside>';
    var sel = function () { return parts.map(function (x, k) { return x.units[+xb.querySelector('input[name=p' + k + ']:checked').value]; }); };
    var sum = function () { return sel().reduce(function (a, u) { return a + u.p; }, 0); };
    var draw = function () { document.getElementById('xbT').textContent = full(sum()); };
    xb.addEventListener('change', draw); draw();
    document.getElementById('xbZ').addEventListener('click', function () {
      var t = 'Chào A Chề, mình muốn hỏi bộ:\n' + sel().map(function (u, k) { return '- ' + parts[k].n + ' (' + u.c + '): ' + full(u.p) + '\n  ' + location.origin + '/san-pham/' + u.u; }).join('\n') + '\nTổng: ' + full(sum());
      try { navigator.clipboard.writeText(t); } catch (e) {}
    });
  }).catch(function () { xb.innerHTML = '<div class="hd"><h1>Chưa mở được bộ này</h1><p>Bạn tải lại trang, hoặc nhắn A Chề qua Zalo nha.</p><p><a class="btn" style="display:inline-flex" href="' + ZALO + '">Nhắn Zalo</a></p></div>'; });

  /* ---------- Khung chat ---------- */
  var fab = document.createElement('button'), box = null, body, ctx = {}, money = 4, model = '60D', need = 'cd', KEY = 'ache_gy';
  fab.type = 'button'; fab.className = 'gy-fab'; fab.setAttribute('aria-haspopup', 'dialog');
  fab.innerHTML = ico(CHAT, 24) + '<span>Hỏi chọn máy</span>'; fab.setAttribute('aria-label', 'Hỏi chọn máy');
  if (xb) fab.classList.add('hide');
  document.body.appendChild(fab);
  var last = 0;
  window.addEventListener('scroll', function () { var y = window.scrollY; if (window.innerWidth < 1000) fab.classList.toggle('min', y > 160 && y >= last); last = y; }, { passive: true });
  fab.addEventListener('click', function () { open(); });
  document.addEventListener('click', function (e) { var t = e.target.closest('[data-chat]'); if (t) { e.preventDefault(); open(); } });

  function save(q) { try { sessionStorage.setItem(KEY, JSON.stringify(q)); } catch (e) {} }
  function open() {
    if (box) { box.hidden = false; fab.hidden = true; box.querySelector('.gy-x').focus(); return; }
    box = document.createElement('section'); box.className = 'gy'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Hỏi chọn máy');
    box.innerHTML = '<div class="gy-h"><img src="/assets/avatar.jpg" alt=""><span><b>Hỏi A Chề chọn máy</b><small>Trả lời tự động theo hàng trên web</small></span><button type="button" class="gy-x" aria-label="Đóng">' + ico('M6 6l12 12M18 6L6 18', 22) + '</button></div><div class="gy-b" aria-live="polite"></div>' +
      '<form class="gy-f"><input type="text" maxlength="160" autocomplete="off" enterkeyhint="send" aria-label="Câu hỏi của bạn" placeholder="4 triệu chụp chân dung…"><button aria-label="Gửi">' + ico('M4 12h15M13 6l6 6-6 6', 22) + '</button></form>';
    document.body.appendChild(box); fab.hidden = true; body = box.querySelector('.gy-b');
    box.querySelector('.gy-x').addEventListener('click', close);
    box.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    box.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); var i = this.querySelector('input'), q = i.value.trim(); if (!q) return; i.value = ''; if (window.innerWidth < 1000) i.blur(); ask(q, function () { return A.answer(q, G, ctx); }, { t: q }); });
    body.addEventListener('click', tap); body.addEventListener('change', function (e) { if (e.target.dataset.s === 'need') need = e.target.value; if (e.target.dataset.s === 'model') model = e.target.value; });
    body.innerHTML = '<p class="gy-m">Đang mở…</p>';
    load().then(function () {
      if (!G.all.some(function (x) { return x.m === model; })) model = G.all[0].m;
      body.innerHTML = ''; intro();
      var old = null; try { old = JSON.parse(sessionStorage.getItem(KEY)); } catch (e) {}
      if (old) { ctx = old.c || {}; replay(old); }
    }).catch(function () { body.innerHTML = '<p class="gy-m">Chưa tải được danh sách máy. Bạn thử lại, hoặc nhắn Zalo nha.</p>' + zalo(); });
    box.querySelector('.gy-x').focus();
  }
  function replay(o) {                                 // khách vừa xem một bộ rồi quay lại: hiện lại câu trả lời gần nhất
    if (o.t) { var c0 = o.c0 || {}; ask(o.t, function () { return A.answer(o.t, G, c0); }, o, 1); }
    else if (o.set) ask(o.l, function () { return A.sets(G, o.set); }, o, 1);
    else if (o.lens) ask(o.l, function () { return A.lensAnswer(G, o.lens, [], 0, ctx); }, o, 1);
  }
  function close() { box.hidden = true; fab.hidden = false; fab.focus(); }
  function add(h) { var d = document.createElement('div'); d.innerHTML = h; var f = d.firstElementChild; while (d.firstChild) body.appendChild(d.firstChild); return f; }
  function intro() {
    var opt = function (xs, cur) { return xs.map(function (x) { return '<option value="' + esc(x[0]) + '"' + (x[0] === cur ? ' selected' : '') + '>' + esc(x[1]) + '</option>'; }).join(''); };
    var go = '<button type="button" class="gy-go" data-q="';
    var f = add('<p class="gy-m">Chào bạn! Bạn bấm Hỏi ở câu hợp ý (chỗ màu đỏ đổi được), hoặc gõ câu của bạn ở khung dưới cùng.</p>' +
      '<div class="gy-q"><p>Tài chính tầm <span class="gy-n"><button type="button" data-m="-1" aria-label="Giảm 1 triệu">' + ico('M6 9l6 6 6-6', 18) + '</button><b aria-live="polite">' + money + ' triệu</b><button type="button" data-m="1" aria-label="Tăng 1 triệu">' + ico('M6 15l6-6 6 6', 18) + '</button></span> thì nên mua bộ nào?</p>' + go + '1">Hỏi</button></div>' +
      '<div class="gy-q"><p>Mình <select data-s="need" aria-label="Nhu cầu chụp">' + opt(Object.keys(A.NEED).map(function (k) { return [k, A.NEED[k]]; }), need) + '</select> thì chọn máy nào?</p>' + go + '2">Hỏi</button></div>' +
      '<div class="gy-q"><p>Mình có <select data-s="model" aria-label="Máy bạn đang có">' + opt(G.all.map(function (x) { return [x.m, 'Canon ' + x.m]; }), model) + '</select> rồi, nên thêm lens nào?</p>' + go + '3">Hỏi</button></div>');
    return f;
  }
  function step(d) {
    money = Math.max(1, Math.min(12, money + d));
    [].forEach.call(body.querySelectorAll('.gy-n'), function (n) { n.querySelector('b').textContent = money + ' triệu'; n.querySelector('[data-m="-1"]').disabled = money <= 1; n.querySelector('[data-m="1"]').disabled = money >= 12; });
  }
  function tap(e) {
    var t = e.target.closest('button'); if (!t) return;
    if (t.dataset.m) return step(+t.dataset.m);
    if (t.dataset.back) { intro().scrollIntoView({ block: 'start' }); return; }
    var c, l;
    if (t.dataset.q === '1') { c = { needs: [], models: [], B: money * 1e6 }; l = 'Tài chính tầm ' + money + ' triệu thì nên mua bộ nào?'; }
    else if (t.dataset.q === '2') { c = { needs: [need], models: [], B: 0 }; l = 'Mình ' + A.NEED[need] + ' thì chọn máy nào?'; }
    else if (t.dataset.q === '3') { var m = model; l = 'Mình có Canon ' + m + ' rồi, nên thêm lens nào?'; return ask(l, function () { return A.lensAnswer(G, m, [], 0, ctx); }, { lens: m, l: l }); }
    else if (t.dataset.b) { c = { needs: ctx.needs || [], models: ctx.models || [], B: +t.dataset.b * 1e6 }; l = 'Tầm ' + t.dataset.b + ' triệu'; }
    if (c) ask(l, function () { return A.sets(G, c); }, { set: c, l: l });
  }
  var zalo = function () { return '<a class="gy-a" href="' + ZALO + '">Nhắn Zalo cho A Chề</a>'; };
  function card(tier, name, imgs, lines, price, href, btn, whole) {
    return '<article class="gy-c">' + (tier ? '<div class="t">' + esc(tier) + '</div>' : '') + '<h3>' + esc(name) + '</h3><div class="im">' + imgs.map(function (i) { return '<img src="' + esc(i) + '" alt=""' + (whole ? ' class="full"' : '') + '>'; }).join('') + '</div>' +
      lines.map(function (x) { return '<p>' + esc(x) + '</p>'; }).join('') + '<p class="pr">' + price + '</p><a class="gy-a ln" href="' + esc(href) + '">' + btn + '</a></article>';
  }
  function ask(q, run, rec, quiet) {
    var first = add('<p class="gy-m gy-u gy-in">' + esc(q) + '</p>'), r;
    if (rec && !quiet) rec.c0 = ctx;
    try { r = run(); } catch (e) { r = { say: 'Câu này để A Chề trả lời bạn cho chắc nha.', zalo: 1 }; }
    if (r.ctx) ctx = r.ctx;
    var h = '<p class="gy-m gy-in">' + esc(r.say) + '</p>', pr = function (lo, hi) { return 'Giá khoảng <b>' + A.range(lo, hi) + '</b>'; };
    (r.sets || []).forEach(function (s) { h += card(s.tier, [s.body].concat(s.lens).map(function (x) { return x.n; }).join(' + '), [s.body].concat(s.lens).map(function (x) { return x.units[0].i; }), A.describe(s, (r.needs || [])), pr(s.lo, s.hi), A.link(s), 'Xem bộ này'); });
    (r.lenses || []).forEach(function (x) { h += card('', x.lens.n, [x.lens.units[0].i], [x.text], pr(x.lens.lo, x.lens.hi), '/xem-bo?l=' + x.lens.id, 'Xem lens này'); });
    (r.films || []).forEach(function (f) { h += card('Máy film', f.n, [f.i], [], '<b>' + full(f.p) + '</b>', '/may-film/' + f.u, 'Xem máy này', 1); });
    if (r.sets) h += '<p class="gy-s">Giá tùy tình trạng từng cây, bạn bấm vào bộ để xem chi tiết.</p>';
    if (r.more) h += '<a class="gy-a ln" href="' + esc(r.more[0]) + '">' + esc(r.more[1]) + '</a>';
    if (r.zalo) h += zalo();
    if (r.ask) h += '<p class="gy-t">Bạn tính tầm bao nhiêu triệu?</p><div class="gy-ch">' + A.CHIPS.map(function (n) { return '<button type="button" data-b="' + n + '" aria-label="' + n + ' triệu" aria-pressed="' + (ctx.B === n * 1e6) + '">' + n + '</button>'; }).join('') + '</div>';
    h += '<button type="button" class="gy-back" data-back="1">Hỏi câu có sẵn khác</button>';
    [].forEach.call(body.querySelectorAll('.gy-back'), function (x) { x.remove(); });
    add(h); if (rec) { rec.c = ctx; save(rec); }
    body.scrollTop = first.offsetTop - body.offsetTop - 12;
  }
})();
