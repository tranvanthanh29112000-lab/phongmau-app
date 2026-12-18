/* So sánh tối đa 3 sản phẩm ngay trên trang sản phẩm */
(function () {
  var root = document.getElementById('cmp');
  var dataEl = document.getElementById('cmp-data');
  if (!root || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var btn = root.querySelector('[data-open]'), panel = root.querySelector('.cmp-panel');
  var s1 = root.querySelector('.cmp-s1'), s2 = root.querySelector('.cmp-s2'), addBtn = root.querySelector('[data-add]');
  var out = root.querySelector('.cmp-out');
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var img = function (i) { return i.charAt(0) === '/' ? i : 'https://lh3.googleusercontent.com/d/' + i + '=w400'; };
  var fmt = function (x) { return String(x).replace('.', ','); };
  var num = function (s) { var m = /(\d+(?:,\d+)?)/.exec(s || ''); return m ? parseFloat(m[1].replace(',', '.')) : null; };
  var mpOf = function (s) { var m = /(\d+(?:,\d+)?)\s*MP/.exec(s || ''); return m ? parseFloat(m[1].replace(',', '.')) : null; };
  var mpTxt = function (s) { var m = /(\d+(?:,\d+)?)\s*MP/.exec(s || ''); return m ? m[1] + ' MP' : '—'; };
  var ROWS = D.rows.map(function (r) {
    return [r[0], function (it) { var v = D.specs[it.key][r[1]]; if (r[2] === 'mp') return mpTxt(v); return v == null ? '—' : v; }];
  });
  var up = function (t) { return t.charAt(0).toUpperCase() + t.slice(1); };

  /* ---------- điểm mạnh so với các máy / lens còn lại ---------- */
  var kindOf = function (s) { return s.indexOf('Full-frame') === 0 ? 3 : (s.indexOf('APS-H') === 0 ? 2 : 1); };
  var cropOf = function (s) { var m = /crop ([\d.]+)x/.exec(s); return m ? m[1] : null; };
  var gramsOf = function (w) { var m = /(\d+(?:,\d+)?)\s*(kg|g)\b/.exec(w); if (!m) return null; var v = parseFloat(m[1].replace(',', '.')); return m[2] === 'kg' ? v * 1000 : v; };
  var isoMax = function (s) { var m = /–\s*([\d.]+)/.exec(s); return m ? parseInt(m[1].replace(/\./g, ''), 10) : null; };
  var afN = function (s) { var m = /^(\d+)/.exec(s); return m ? parseInt(m[1], 10) : null; };
  var extras = function (y) { return y.indexOf('·') >= 0 ? y.split('·')[1].trim() : ''; };
  var maxOf = function (a) { return Math.max.apply(null, a); };
  var minOf = function (a) { return Math.min.apply(null, a); };
  var bodyPros = function (x, ys) {
    var X = D.specs[x.key], Y = ys.map(function (y) { return D.specs[y.key]; }), r = [];
    var kx = kindOf(X[0]);
    if (Y.every(function (s) { return kx > kindOf(s[0]); })) r.push('Cảm biến lớn hơn: chụp thiếu sáng và xóa phông tốt hơn');
    else if (Y.every(function (s) { return kx < kindOf(s[0]); }) && cropOf(X[0])) r.push('Cảm biến crop ' + cropOf(X[0]) + 'x: lens tele "dài" hơn ' + cropOf(X[0]) + 'x');
    var mx = mpOf(X[0]), my = maxOf(Y.map(function (s) { return mpOf(s[0]); }));
    if (mx > my * 1.05) r.push('Nhiều megapixel hơn (' + fmt(mx) + ' so với ' + fmt(my) + ' MP)');
    var fx = num(X[4]), fy = maxOf(Y.map(function (s) { return num(s[4]); }));
    if (fx - fy >= 1) r.push('Chụp nhanh hơn (' + fmt(fx) + ' so với ' + fmt(fy) + ' ảnh/giây)');
    var ax = afN(X[3]), ay = maxOf(Y.map(function (s) { return afN(s[3]) || 0; }));
    if (ax && ax > ay) r.push('Nhiều điểm lấy nét hơn (' + ax + ' so với ' + ay + ')');
    if (X[3].indexOf('Dual Pixel') >= 0 && Y.every(function (s) { return s[3].indexOf('Dual Pixel') < 0; })) r.push('Có Dual Pixel AF, quay phim lấy nét mượt');
    var ix = isoMax(X[2]), iy = maxOf(Y.map(function (s) { return isoMax(s[2]) || 0; }));
    if (ix && iy && ix >= 2 * iy) r.push('ISO cao hơn (' + ix + ' so với ' + iy + ')');
    if (X[6].indexOf('xoay lật') >= 0 && Y.every(function (s) { return s[6].indexOf('xoay lật') < 0; })) r.push('Màn hình xoay lật');
    if (X[6].indexOf('cảm ứng') >= 0 && Y.every(function (s) { return s[6].indexOf('cảm ứng') < 0; })) r.push('Màn hình cảm ứng');
    var gx = gramsOf(X[9]), gy = minOf(Y.map(function (s) { return gramsOf(s[9]) || 99999; }));
    if (gx && gy - gx >= 100) r.push('Nhẹ hơn khoảng ' + (Math.round((gy - gx) / 10) * 10) + ' g');
    var ex = extras(X[10]);
    if (ex && Y.every(function (s) { return extras(s[10]) !== ex; })) r.push('Có ' + ex.replace('có ', ''));
    if (X[7].indexOf('2 khe') >= 0 && Y.every(function (s) { return s[7].indexOf('2 khe') < 0; })) r.push('2 khe thẻ (' + X[7].replace(' (2 khe)', '') + '), ghi dự phòng');
    else if (X[7] === 'SD' && Y.every(function (s) { return s[7] === 'CF'; })) r.push('Thẻ SD dễ mua hơn thẻ CF');
    var yx = parseInt(X[10].slice(0, 4), 10), yy = maxOf(Y.map(function (s) { return parseInt(s[10].slice(0, 4), 10); }));
    if (yx - yy >= 3) r.push('Đời mới hơn (' + yx + ' so với ' + yy + ')');
    r = r.slice(0, 6);
    return r.length ? r : ['Không hơn rõ rệt trên giấy, chọn theo tình trạng và giá'];
  };
  var lensPros = function (x, ys) {
    var X = D.prof[x.ak], Y = ys.map(function (y) { return D.prof[y.ak]; }), r = [];
    if (X.hi && !X.prime && Y.every(function (p) { return p.hi && X.hi > p.hi; })) r.push('Với tới xa hơn (' + X.hi + ' mm)');
    if (X.lo && !X.prime && Y.every(function (p) { return p.lo && X.lo < p.lo; })) r.push('Góc rộng hơn (' + X.lo + ' mm)');
    if (X.a1 && Y.every(function (p) { return p.a1 && X.a1 < p.a1; })) r.push('Khẩu sáng hơn (f/' + fmt(X.a1) + ')');
    if (X.stab && Y.every(function (p) { return !p.stab; })) r.push('Chống rung');
    if (X.usm && Y.every(function (p) { return !p.usm; })) r.push('Lấy nét êm và nhanh hơn nhờ motor siêu âm');
    if (X.ef && Y.every(function (p) { return p.efs; })) r.push('Gắn được cả máy full-frame lẫn crop');
    return r.length ? r : ['Không hơn rõ rệt trên giấy, chọn theo tình trạng và giá'];
  };

  /* ---------- vẽ ---------- */
  var cols = function () {
    var c = [D.cur, D.items[s1.value]];
    if (!s2.hidden && s2.value !== '-1') c.push(D.items[s2.value]);
    return c;
  };
  var head = function (it, i) {
    return '<a class="cmp-h" href="/san-pham/' + esc(it.slug) + '"><span class="cmp-tag">' + (i === 0 ? 'Đang xem' : 'So với') + '</span><img src="' + esc(img(it.img)) + '" alt="' + esc(it.name) + '" loading="lazy"><b>' + esc(it.name) + '</b><span>' + esc(it.price) + '</span></a>';
  };
  var ul = function (l) { return '<ul>' + l.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>'; };
  var advice = function (c) {
    var n = c.length, body = D.mode === 'body', what = body ? 'máy' : 'lens';
    var same = c.every(function (x) { return x.ak === c[0].ak; });
    var seen = {};
    var luu = function (x) {
      return D.prof[x.ak].luu.map(function (t) {
        if (t.length > 60 && seen[t]) return 'Như cột bên trái.';
        seen[t] = 1; return t;
      });
    };
    var sum;
    if (same) sum = 'Các ' + what + ' này cùng là ' + (body ? 'Canon ' + c[0].ak : c[0].short) + ' nên thông số giống hệt nhau. Khác ở ngoại hình, tình trạng và giá: bạn xem ảnh thật và mô tả từng cây rồi chọn cây hợp ngân sách.';
    var rows = [];
    var others = function (i) { return c.filter(function (_, j) { return j !== i; }); };
    var hop = c.map(function (x, i) { return body ? D.prof[x.ak].hop : D.prof[x.ak].use; });
    var dupHop = false;
    if (!body && !same) {
      var dup = hop.some(function (h, i) { return hop.indexOf(h) !== i; });
      dupHop = dup;
      if (dup) hop = c.map(function (x, i) { var p = lensPros(x, others(i)).slice(0, 2).join(', ').toLowerCase(); return p || hop[i]; });
    }
    if (!same) {
      var lead = body ? 'bạn ' : 'bạn cần ';
      sum = c.map(function (x, i) { return 'Chọn ' + x.short + ' nếu ' + lead + (body ? D.prof[x.ak].hops : hop[i].toLowerCase()) + '.'; }).join(' ');
      if (!dupHop) rows.push([body ? 'Hợp nếu bạn' : 'Hợp nếu bạn cần', hop.map(function (h) { return [up(h)]; })]);
      rows.push([body ? 'Điểm mạnh hơn máy khác' : 'Điểm mạnh hơn lens khác', c.map(function (x, i) { return (body ? bodyPros : lensPros)(x, others(i)); })]);
    }
    rows.push(['Cần biết trước khi mua', c.map(luu)]);
    rows.push([body ? 'Nên thử khi xem máy' : 'Nên thử khi xem lens', c.map(function (x) { return [D.prof[x.ak].xem]; })]);
    var h = '<div class="cmp-adv"><h3>Lời khuyên</h3><p class="cmp-sum">' + esc(sum) + '</p>';
    h += rows.map(function (r) { return '<div class="cmp-ar"><div class="cmp-l">' + esc(r[0]) + '</div>' + r[1].map(ul).join('') + '</div>'; }).join('');
    if (n === 2 && !same) {
      var more = D.hand[c[1].ak];
      if (more && more.length) h += '<details class="cmp-more"><summary>Phân tích thêm</summary>' + more.map(function (x) { return '<p><b>' + esc(x[0]) + '</b> ' + esc(x[1]) + '</p>'; }).join('') + '</details>';
    }
    return h + '<p class="cmp-bh">' + esc(D.bh) + '</p></div>';
  };
  var draw = function () {
    var c = cols(), n = c.length;
    out.style.setProperty('--n', n);
    out.className = 'cmp-out n' + n;
    var hh = document.querySelector('.top'); out.style.setProperty('--hh', (hh ? hh.offsetHeight : 58) + 'px');
    var html = '<div class="cmp-names">' + c.map(function (x) { return '<div><b>' + esc(x.short) + '</b><span>' + esc(x.price) + '</span></div>'; }).join('') + '</div>';
    html += '<div class="cmp-top">' + c.map(head).join('') + '</div>';
    var rows = [['Tình trạng', function (it) { return it.cond || '—'; }]].concat(ROWS);
    rows.forEach(function (r) {
      var v = c.map(r[1]), diff = v.some(function (z) { return z !== v[0]; });
      html += '<div class="cmp-r' + (diff ? ' diff' : '') + '"><div class="cmp-l">' + esc(r[0]) + '</div>' + v.map(function (z) { return '<div class="cmp-v">' + esc(z) + '</div>'; }).join('') + '</div>';
    });
    out.innerHTML = html + advice(c);
  };
  var fill2 = function () {
    var keep = s2.value, a = s1.value, h = '<option value="-1">— Chọn ' + D.what + ' thứ 3 —</option>';
    D.items.forEach(function (it, i) { if (String(i) !== a) h += '<option value="' + i + '">' + esc(it.name + ' · ' + (it.cond || '') + ' · ' + it.price) + '</option>'; });
    s2.innerHTML = h; s2.value = keep !== a && s2.querySelector('option[value="' + keep + '"]') ? keep : '-1';
  };
  s1.innerHTML = D.items.map(function (it, i) { return '<option value="' + i + '">' + esc(it.name + ' · ' + (it.cond || '') + ' · ' + it.price) + '</option>'; }).join('');
  s1.addEventListener('change', function () { fill2(); draw(); });
  s2.addEventListener('change', draw);
  addBtn.addEventListener('click', function () {
    var show = s2.hidden; s2.hidden = !show;
    addBtn.textContent = show ? '− Bỏ ' + D.what + ' thứ 3' : '+ Thêm ' + D.what + ' thứ 3 để so sánh (tối đa 3)';
    if (show) fill2(); else s2.value = '-1';
    draw();
  });
  btn.addEventListener('click', function () {
    var open = panel.hidden;
    panel.hidden = !open; btn.setAttribute('aria-expanded', open); btn.textContent = open ? 'Đóng so sánh' : 'So sánh với ' + D.what + ' khác';
    if (open && !out.innerHTML) { fill2(); draw(); }
  });
})();
