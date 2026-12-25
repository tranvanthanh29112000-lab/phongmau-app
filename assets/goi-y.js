/* Bộ não chọn máy của A Chề Camera. Luật đầy đủ: tools/LUAT-GOI-Y.md. Thử: node tools/thu_goi_y.js
   Không gọi AI, không bịa: chỉ dùng số liệu trong assets/gear.json (dựng từ hàng trên web). */
(function (root) {
  var TR = 1e6;
  var NEED = { cd: 'chụp chân dung', pc: 'chụp phong cảnh', dl: 'đi du lịch, chụp hằng ngày', tt: 'chụp thể thao, chụp xa', sk: 'chụp sự kiện, đám cưới', qp: 'quay phim, vlog', mo: 'mới tập chụp', toi: 'chụp tối, trong nhà' };
  var TIERS = [[3, 5], [5, 7], [7, 10]];
  var CHIPS = [3, 4, 5, 6, 7, 8, 9, 10];
  var norm = function (s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/\s+/g, ' ').trim(); };
  var money = function (v) { var t = Math.round(v / 1e5), a = Math.floor(t / 10), b = t % 10; return a ? a + (b ? 'tr' + b : ' triệu') : b + '00k'; };
  var range = function (lo, hi) { return lo === hi ? money(lo) : money(lo) + ' tới ' + money(hi); };

  /* ---------- Chấm điểm lens theo nhu cầu, tính theo máy gắn vào (crop x1.6) ---------- */
  function lensScore(l, ff, n) {
    var w = l.a * ff, t = l.b * ff, prime = l.a === l.b, f = l.f || 5.6, s;
    if (n === 'cd') s = f <= 1.8 ? 5 : f <= 2.8 ? 4.2 : (t >= 80 && w <= 90) ? (ff === 1 ? 2.9 : 2.2) : t >= 80 ? 1.8 : 1;
    else if (n === 'pc') s = prime ? 1.2 : w <= 29 ? 5 : w <= 33 ? 4.3 : w <= 37 ? 3.4 : w <= 46 ? 2 : 0.5;
    else if (n === 'dl') s = prime ? 1.8 : w > 60 ? 0.6 : (w <= 33 ? 3.4 : 2.4) + (t >= 200 ? 1.4 : t >= 130 ? 1 : t >= 80 ? 0.6 : 0);
    else if (n === 'tt') s = t >= 380 ? 5 : t >= 300 ? 4.3 : t >= 200 ? 3.4 : t >= 130 ? 2 : 0.6;
    else if (n === 'sk') s = prime ? 2.6 : f <= 2.8 && w <= 46 ? 5 : w <= 33 ? 3.3 : w <= 46 ? 2.8 : 1.4;
    else if (n === 'qp') s = (prime ? 2.6 : w <= 33 ? 3.4 : w <= 46 ? 2.3 : 0.6) + (f <= 2.8 ? 0.6 : 0) + (l.st ? 1 : 0);
    else if (n === 'mo') s = prime ? 2 : w > 60 ? 0.6 : w <= 33 ? 4.4 : 3;
    else s = f <= 1.8 ? 5 : f <= 2.8 ? 4.2 : 1.8 + (l.st ? 0.8 : 0);
    if (!prime && l.b / l.a >= 6 && n !== 'dl' && n !== 'tt' && n !== 'mo') s -= 0.7;   // siêu zoom: tiện nhưng ảnh không nét bằng
    return Math.min(5, s) + Math.min(t, 300) / 2000 - (l.pen || 0);
  }
  var blend = function (xs) { var m = Math.min.apply(0, xs), a = xs.reduce(function (p, c) { return p + c; }, 0) / xs.length; return a * 0.75 + m * 0.25; };
  var fits = function (b, l) { return !(l.crop && b.ff < 1.6); };

  /* ---------- Lời tư vấn cho lens: rút từ tiêu cự và khẩu độ, không nói tình trạng ---------- */
  function lensText(l, ff) {
    var w = l.a * ff, t = l.b * ff, st = l.st ? ' Có chống rung.' : '';
    if (l.a === l.b) return (l.f && l.f <= 1.8 ? 'Lens khẩu lớn f/' + l.f + ', xóa phông mạnh, chụp tối tốt.' : 'Lens một tiêu cự, gọn nhẹ, ảnh nét.') + ' Không zoom được.';
    if (l.f && l.f <= 2.8) return 'Lens khẩu lớn f/' + l.f + ', xóa phông khá, chụp thiếu sáng đỡ hơn.' + st;
    if (w > 60) return 'Lens chụp xa, hợp thể thao, sân khấu, chân dung ngoài trời.' + st;
    if (l.b / l.a >= 6) return 'Một lens chụp từ rộng tới xa, đi chơi khỏi thay lens.' + st;
    if (t < 60 && w <= 24) return 'Lens góc rộng, hợp phong cảnh, nhà cửa, chụp nhóm đông.' + st;
    if (t < 60) return 'Lens tầm ngắn, hợp đường phố, sinh hoạt hằng ngày.' + st;
    if (w <= 33) return 'Lens đa dụng, chụp từ rộng tới gần, cảnh hay người đều được.' + st;
    return 'Lens tầm trung, hợp chân dung, đời thường; góc rộng hơi hạn chế.' + st;
  }
  function describe(set, needs) {
    var b = set.body, L = [needs.indexOf('qp') >= 0 && b.hq ? b.hq : b.hay];
    set.lens.forEach(function (l) { L.push((set.lens.length > 1 ? l.n.replace(/^Canon (EF-S|EF) /, '') + ': ' : '') + lensText(l, b.ff)); });
    L.push(b.luuy);
    return L;
  }
  var link = function (set) { return '/xem-bo?b=' + set.body.id + '&l=' + set.lens.map(function (l) { return l.id; }).join(','); };

  /* ---------- Ghép tất cả bộ hợp lệ ---------- */
  function allSets(G, needs, bodies) {
    var out = [], ns = needs.length ? needs : ['dl', 'cd'];
    G.body.forEach(function (b) {
      if (bodies && bodies.length && bodies.indexOf(b.m) < 0) return;
      if (ns.indexOf('qp') >= 0 && !b.d.qp) return;                       // máy không quay phim thì loại hẳn
      var bs = blend(ns.map(function (n) { return b.d[n]; })), ls = G.lens.filter(function (l) { return fits(b, l); });
      var add = function (lens) {
        var s = blend(ns.map(function (n) { return Math.max.apply(0, lens.map(function (l) { return lensScore(l, b.ff, n); })); }));
        var lo = b.lo, hi = b.hi; lens.forEach(function (l) { lo += l.lo; hi += l.hi; });
        var mid = (lo + hi) / 2;
        // tầm cao thì ưu tiên máy full-frame, trừ khi khách cần chụp nhanh, quay phim hay mới tập
        var small = mid >= 7.3 * TR && b.ff >= 1.6 && !ns.some(function (n) { return n === 'tt' || n === 'qp' || n === 'mo'; }) ? 4.5 : 0;
        out.push({ body: b, lens: lens, lo: lo, hi: hi, mid: mid, s: 2 * bs + 2.2 * s - small });
      };
      ls.forEach(function (l, i) {
        if (l.a * b.ff <= 90 || ns.indexOf('tt') >= 0) add([l]);          // lens chụp xa chỉ đi một mình khi khách cần chụp xa
        ls.slice(i + 1).forEach(function (k) {                            // bộ 2 lens: phải bù cho nhau
          var z = l.a === l.b ? k : l, o = z === l ? k : l;
          if (z.a === z.b || z.a * b.ff > 46) { var y = z; z = o; o = y; }
          if (z.a === z.b || z.a * b.ff > 46) return;
          if ((o.a === o.b && o.f <= 1.8) || o.a >= z.b * 0.8 || (o.b * b.ff <= 60 && z.a * b.ff > 27)) add([z, o]);
        });
      });
    });
    return out;
  }
  /* Lấy k bộ điểm cao nhưng khác nhau: trùng body hay trùng lens thì bị trừ điểm */
  function pick(list, k, had) {
    var got = [], used = (had || []).slice();
    while (got.length < k) {
      var best = null, bv = -1e9;
      list.forEach(function (x) {
        if (used.indexOf(x) >= 0) return;
        var v = x.v;
        used.forEach(function (u) { if (u.body === x.body) v -= 3; x.lens.forEach(function (l) { if (u.lens.indexOf(l) >= 0) v -= 2.4; }); });
        if (v > bv) { bv = v; best = x; }
      });
      if (!best) break;
      got.push(best); used.push(best);
    }
    return got;
  }

  /* ---------- 3 bộ theo phân khúc (khách chưa nói tiền) ---------- */
  function byTier(G, needs, bodies) {
    var all = allSets(G, needs, bodies), got = [];
    TIERS.forEach(function (t) {
      var c = all.filter(function (x) { return x.mid >= t[0] * TR && x.mid < t[1] * TR && (x.lens.length === 1 || x.mid >= 7.5 * TR); });
      c.forEach(function (x) { x.v = x.s - (x.lens.length - 1) * 0.6; });
      var p = pick(c, 1, got)[0];
      if (p) got.push(p);
    });
    if (got.length < 3) {                                                 // dòng máy khách hỏi không trải đủ 3 phân khúc
      all.forEach(function (x) { x.v = x.s - (x.lens.length - 1); });
      got = got.concat(pick(all, 3 - got.length, got));
    }
    got.forEach(function (x) { var t = TIERS.filter(function (y) { return x.mid >= y[0] * TR && x.mid < y[1] * TR; })[0]; x.tier = t ? 'Tầm ' + t[0] + ' tới ' + t[1] + ' triệu' : x.mid < 3 * TR ? 'Dưới 3 triệu' : 'Trên 10 triệu'; });
    return got.sort(function (a, b) { return a.mid - b.mid; });
  }
  /* ---------- 3 bộ sát số tiền khách chọn: lệch tối đa 500 ngàn, thiếu thì nới dần và ghi rõ ---------- */
  function byBudget(G, needs, B, bodies) {
    var all = allSets(G, needs, bodies).filter(function (x) { return x.lens.length === 1 || B >= 8 * TR; }), got = [];
    all.forEach(function (x) {
      x.gap = B < x.lo ? x.lo - B : B > x.hi ? B - x.hi : 0;
      x.v = x.s - 3 * x.gap / TR - 0.9 * Math.abs(x.mid - B) / TR - (x.lens.length - 1) * 0.3;
    });
    [0.5, 1, 1.6, 2.5, 99].forEach(function (g) {
      if (got.length < 3) got = got.concat(pick(all.filter(function (x) { return x.gap <= g * TR + 1; }), 3 - got.length, got));
    });
    got.forEach(function (x) { x.tier = x.gap <= 0.5 * TR + 1 ? 'Sát tầm ' + money(B) : B < x.lo ? 'Hơn tầm một chút' : 'Rẻ hơn tầm của bạn'; });
    return got.sort(function (a, b) { return a.mid - b.mid; });
  }
  /* ---------- Khách có máy rồi, cần thêm lens ---------- */
  function lensFor(G, model, needs, B) {
    var b = G.all.filter(function (x) { return x.m === model; })[0] || { ff: 1.6 };
    var c = G.lens.filter(function (l) { return fits(b, l); });
    if (B) { var d = c.filter(function (l) { return l.lo <= B + 0.5 * TR; }); if (d.length) c = d; }
    var kinds = needs.length ? [needs, needs, needs] : [['cd', 'toi'], ['dl'], ['tt']], got = [];
    kinds.forEach(function (ns) {
      var best = null, bv = -1e9;
      c.forEach(function (l) { if (got.indexOf(l) >= 0) return; var v = blend(ns.map(function (n) { return lensScore(l, b.ff, n); })) + l.units.length * 0.02; if (v > bv) { bv = v; best = l; } });
      if (best) got.push(best);
    });
    return got.map(function (l) { return { lens: l, text: lensText(l, b.ff), ff: b.ff }; });
  }
  /* ---------- Máy film ---------- */
  function films(G, B, brand) {
    var c = G.film.filter(function (f) { return f.k === 'Combo' && !f.x && (!brand || norm(f.b) === brand); });
    if (!c.length) c = G.film.filter(function (f) { return !f.x && (!brand || norm(f.b) === brand); });
    c = c.slice().sort(function (a, b) { return a.p - b.p; });
    if (B) { var d = c.filter(function (f) { return f.p <= B + 2e5; }); c = d.length ? d : c.slice(0, 3); d = c.filter(function (f) { return f.p >= B * 0.6; }); if (d.length > 2) c = d; return [c[0], c[Math.floor((c.length - 1) / 2)], c[c.length - 1]].filter(uniq); }
    return [c[0], c[Math.floor(c.length / 2)], c[c.length - 1]].filter(uniq);
  }
  var uniq = function (x, i, a) { return x && a.indexOf(x) === i; };

  /* ---------- Hiểu câu khách gõ ---------- */
  var NUM = { mot: 1, hai: 2, ba: 3, bon: 4, tu: 4, nam: 5, sau: 6, bay: 7, tam: 8, chin: 9, muoi: 10 };
  function budget(t) {
    var m, n = function (a, b) { return (+a + (b ? +b / 10 : 0)) * TR; };
    if ((m = t.match(/\b(\d{1,3})[.,](\d{3})[.,]\d{3}\b/))) return +(m[1] + m[2]) * 1000;
    if ((m = t.match(/\b(\d{7,8})\b/))) return +m[1];
    if ((m = t.match(/\b(\d{1,2})(?:[.,](\d))?\s*(?:tr|trieu|cu)?\s*(?:-|den|toi|hoac)\s*(\d{1,2})(?:[.,](\d))?\s*(?:tr|trieu|cu)\b/))) return (n(m[1], m[2]) + n(m[3], m[4])) / 2;
    if ((m = t.match(/\b(\d{1,2})\s*(?:tr|trieu|cu)\s*ruoi\b/))) return n(m[1], 5);
    if ((m = t.match(/\b(\d{1,2})\s*(?:tr|trieu)(\d)(?!\d)/))) return n(m[1], m[2]);
    if ((m = t.match(/\b(\d{1,2})(?:[.,](\d))?\s*(?:tr|trieu|cu|chai)\b/))) return n(m[1], m[2]);
    if ((m = t.match(/\b(\d{3})\s*(?:k|nghin|ngan)\b/))) return +m[1] * 1000;
    if ((m = t.match(/\b(mot|hai|ba|bon|tu|nam|sau|bay|tam|chin|muoi)\s*(?:trieu|cu)\b(\s*ruoi)?/))) return n(NUM[m[1]], m[2] ? 5 : 0);
    if ((m = t.match(/(?:\btam|khoang|tai chinh|ngan sach|gia|duoi|tren|co)\s+(\d{1,2})(?![\d.,]*\s*(?:d\b|mm|mark|mk|[-\d]|cai|may|lens|cay|mon|nguoi|nam|thang|ngay|anh|cham))\b/))) return n(m[1]);
    return 0;
  }
  var NEED_RE = [
    ['cd', /chan dung|portrait|xoa phong|xoa mo|nguoi yeu|chup nguoi(?! moi)|nguoi mau|em be|chup be\b|chup con\b|ky yeu|chup gai|gia dinh/],
    ['pc', /phong canh|landscape|chup canh|canh dep|kien truc|nha cua|bat dong san|\bnui\b|\bbien\b|goc rong/],
    ['dl', /du lich|di choi|phuot|gon nhe|\bnhe\b|travel|da dung|hang ngay|doi thuong|\bpho\b|duong pho/],
    ['tt', /the thao|da banh|bong da|da bong|bong chuyen|cau long|\bchim\b|dong vat|xe dua|san khau|concert|ca nhac|chup xa|\btele\b/],
    ['sk', /su kien|dam cuoi|\bcuoi\b|\btiec\b|hoi nghi|dam tiec|san pham|chup do an/],
    ['qp', /\bquay\b|video|vlog|youtube|tiktok|\breels?\b/],
    ['mo', /moi tap|nguoi moi|tap choi|moi choi|moi bat dau|hoc chup|tap chup|newbie|nhap mon|lan dau/],
    ['toi', /ban dem|buoi toi|thieu sang|chup dem|chup toi|trong nha|ca phe|cafe/]
  ];
  function models(t, all) {
    var got = [];
    all.forEach(function (x) {
      var p = x.m.match(/^(\d+D)(?: Mark (I+V?))?$/), d = p[1].toLowerCase(), r = p[2], num = { II: 2, III: 3, IV: 4 }[r];
      var re = r ? new RegExp('\\b' + d + '\\s*(?:mark|mk|m)?\\s*(?:' + num + '|' + r.toLowerCase() + ')(?![\\di]|\\s*(?:tr|cu\\b|lens))')
        : new RegExp('\\b' + d + '\\b(?!\\s*(?:mark|mk|m)\\s*[\\di]|\\s*(?:ii|iii|iv)\\b' + (all.some(function (y) { return y.m.indexOf(p[1] + ' Mark') === 0; }) ? '|\\s*[234]\\b(?!\\s*(?:tr|cu\\b|lens))' : '') + ')');
      if (re.test(t)) got.push(x.m);
    });
    return got;
  }
  function parse(raw, G) {
    var t = norm(raw), q = { t: t, needs: [], models: models(t, G.all), B: budget(t) };
    NEED_RE.forEach(function (n) { if (n[1].test(t)) q.needs.push(n[0]); });
    q.film = /\bfilm\b|may phim|chup phim|cuon phim|phim nhua|\bslr\b/.test(t);
    var br = t.match(/\b(nikon|minolta|pentax|kyocera)\b/); q.fb = br ? br[1] : '';
    q.lens = /\blens\b|ong kinh|\blen\b/.test(t);
    q.zalo = /giam gia|\bbot\b|gia tot hon|fix gia|tra gop|\bgop\b|thu mua|thu lai|thu may|ban lai|muon ban|can ban|len doi|doi may|trao doi|cho thue|\bthue\b|sua may|sua lens|sua chua|hoa don|\bvat\b|bi loi|bi hu|khieu nai/.test(t);
    q.con = /con khong|con hang|con may|co san|con ko|\bcon k\b|het hang/.test(t);
    q.other = /\b(sony|fuji|fujifilm|lumix|panasonic|olympus|leica|iphone|samsung|gopro|flycam|dji|mirrorless|r5|r6|r7|r8|r10|r50|r100|rp|m50|m10|m100|m200|m6)\b/.test(t);
    var ft = t.match(/\b(\d{2,3})\s*(?:-|den)\s*(\d{2,3})\b/) || t.match(/\b(\d{2,3})(?:\s*mm|\s*f\s*\/?\s*\d|\s+1[.,][248])/);
    if (ft && +ft[1] >= 10) q.mm = [+ft[1], +(ft[2] || ft[1])];
    q.odd = q.models.length ? '' : (t.match(/\b\d{1,4}d\b/) || [''])[0];
    q.info = /bao hanh|bao test|doi tra/.test(t) ? 'bh' : /\bship\b|\bcod\b|giao hang|\bcoc\b|gui hang/.test(t) ? 'ship' : /dia chi|o dau|duong di|ghe shop|mo cua|may gio/.test(t) ? 'dc' : '';
    q.hi = /^(xin )?(chao|hi|hello|alo|hey|shop oi|ad oi)\b/.test(t);
    return q;
  }

  /* ---------- Từ câu hỏi ra câu trả lời ----------
     ctx: nhu cầu, máy, tiền khách đã nói trước đó. Trả về {say, sets|lenses|films, ask, zalo, ctx} */
  function answer(raw, G, ctx) {
    var q = parse(raw, G); ctx = ctx || {};
    var z = function (say) { return { say: say, zalo: 1, ctx: ctx }; };
    if (q.zalo) return z('Câu này để A Chề trả lời bạn cho chắc nha.');
    if (q.info === 'bh') return { say: 'Máy ảnh số DSLR và lens: bao test 3 ngày, hết bao test được bảo hành thêm 1 tháng. Máy film: bao test 14 ngày, không có bảo hành thêm.', more: ['/chinh-sach', 'Xem đầy đủ chính sách'], ctx: ctx };
    if (q.info === 'ship') return { say: 'Shop ship COD toàn quốc. Bạn cọc trước 500.000đ để shop lên đơn, phần còn lại trả khi nhận hàng.', more: ['/chinh-sach', 'Xem đầy đủ chính sách'], ctx: ctx };
    if (q.info === 'dc') return { say: 'Shop ở 65/12 Trần Văn Dư, P.13, Tân Bình, TP.HCM. Bạn nhắn Zalo hẹn giờ trước để A Chề đón nha.', more: ['/lien-he', 'Xem chỉ đường'], zalo: 1, ctx: ctx };
    if (q.film || (q.fb && !q.models.length)) return film(G, q.B, q.fb, ctx);
    if (q.other) return z('Shop chuyên máy ảnh Canon DSLR cũ và máy film. Dòng bạn hỏi thì nhắn A Chề hỏi giúp cho chắc nha.');
    if (q.odd) return { say: 'Canon ' + q.odd.toUpperCase() + ' hiện chưa có trên web. Bạn nhắn A Chề hỏi giúp, hoặc bấm số tiền bên dưới để coi bộ khác.', zalo: 1, ask: 1, ctx: { needs: q.needs, models: [], B: 0 } };
    var have = q.models.filter(function (m) { return G.body.some(function (b) { return b.m === m; }); });
    if (q.mm && !q.needs.length) {
      var L = G.lens.filter(function (l) { return l.a === q.mm[0] && l.b === q.mm[1]; });
      if (L.length) return { say: 'Trên web đang có dòng lens này, bạn bấm vào coi từng cây nha.', lenses: L.slice(0, 3).map(function (l) { return { lens: l, text: lensText(l, 1.6), ff: 1.6 }; }), zalo: q.con ? 1 : 0, ctx: ctx };
      return z('Lens ' + q.mm.filter(uniq).join('-') + 'mm hiện chưa có trên web. Bạn nhắn A Chề hỏi giúp nha.');
    }
    if (q.lens && (q.models.length || /them lens|mua lens|lens nao|lens gi/.test(q.t)) && !/kem lens|may (va|voi|kem) lens|bo may/.test(q.t))
      return lensAnswer(G, q.models[0] || '', q.needs, q.B, ctx);
    if (q.models.length && !have.length) return { say: 'Canon ' + q.models.join(', ') + ' hiện chưa có trên web. Bạn nhắn A Chề hỏi giúp, hoặc coi 3 bộ gần giống dưới đây.', sets: byTier(G, q.needs, null), needs: q.needs, zalo: 1, ask: 1, ctx: { needs: q.needs, models: [], B: 0 } };
    if (q.needs.length || q.B || have.length) {
      var c = { needs: q.needs.length ? q.needs : ctx.needs || [], models: have.length ? have : (q.needs.length ? [] : ctx.models || []), B: q.B || (q.needs.length || have.length ? 0 : ctx.B || 0) };
      return sets(G, c, q.con);
    }
    if (q.hi) return { say: 'Chào bạn! Bạn chọn câu có sẵn ở trên, hoặc gõ số tiền với nhu cầu chụp để mình gợi ý nha.', ctx: ctx };
    if (q.con) return z('Máy thay đổi mỗi ngày, bạn nhắn A Chề để hỏi đúng cây đó còn không nha.');
    if (/may anh|mua may|chon may|tu van|goi y|bo nao|may nao/.test(q.t)) return sets(G, { needs: [], models: [], B: 0 });
    return z('Câu này mình chưa rành. Bạn nhắn thẳng A Chề nha, hoặc gõ kiểu "4 triệu chụp chân dung".');
  }
  function film(G, B, brand, ctx) {
    var f = films(G, B, brand);
    if (!f.length) return { say: 'Hãng này hiện chưa có máy film trên web, bạn nhắn A Chề hỏi giúp nha.', zalo: 1, ctx: ctx };
    return { say: 'Máy film bán không kèm pin và film, bao test 14 ngày. Bạn coi thử 3 bộ này:', films: f, more: ['/may-film' + (brand ? '?q=' + brand : ''), 'Xem tất cả máy film'], ctx: ctx };
  }
  function lensAnswer(G, model, needs, B, ctx) {
    return { say: (model ? 'Cho Canon ' + model + (needs.length ? ', ' + names(needs) : '') + ', bạn coi mấy lens này:' : 'Bạn coi mấy lens này. Cho mình biết bạn đang xài máy gì thì gợi ý sát hơn nha:'),
      lenses: lensFor(G, model, needs, B), ctx: ctx || {} };
  }
  var names = function (ns) { return ns.map(function (n) { return NEED[n]; }).join(', '); };
  function sets(G, c, con) {
    var r = { needs: c.needs, ctx: c, ask: 1, zalo: con ? 1 : 0 }, top = Math.max.apply(0, allSets(G, c.needs, c.models).map(function (x) { return x.hi; }));
    if (c.B && c.B < 2.8 * TR && !c.models.length) {
      var f = film(G, c.B, '', c);
      f.say = 'Tầm ' + money(c.B) + ' thì chưa đủ một bộ máy số kèm lens. Bạn coi thử máy film kèm lens (không kèm pin, film), hoặc bấm từ 3 triệu trở lên để coi máy số:';
      f.ask = 1; return f;
    }
    var what = (c.models.length ? 'Canon ' + c.models.join(', ') : '') + (c.needs.length ? (c.models.length ? ', ' : '') + names(c.needs) : '');
    if (c.B) {
      r.sets = byBudget(G, c.needs, c.B, c.models);
      r.say = c.B > top + 0.5 * TR ? 'Trên web hiện bộ cao nhất khoảng ' + money(top) + '. Bạn cần cao hơn thì nhắn A Chề nha.' : 'Tầm ' + money(c.B) + (what ? ', ' + what : '') + ', bạn coi 3 bộ này:';
      if (c.B > top + 0.5 * TR) r.zalo = 1;
    } else {
      r.sets = byTier(G, c.needs, c.models);
      r.say = (c.needs.length ? 'Bạn ' + names(c.needs) + ' thì' : 'Bạn') + ' coi 3 bộ này nha:';
      if (c.models.length) {
        r.say = c.models.map(function (m) { var b = G.body.filter(function (x) { return x.m === m; })[0]; return b.n + ' trên web có ' + b.units.length + ' cây, riêng body ' + (b.lo === b.hi ? '' : 'từ ') + range(b.lo, b.hi) + '.'; }).join(' ') + ' Ghép thêm lens' + (c.needs.length ? ' để ' + names(c.needs) : '') + ' thì bạn coi mấy bộ này:';
      }
    }
    return r;
  }

  var api = { NEED: NEED, CHIPS: CHIPS, norm: norm, money: money, range: range, parse: parse, answer: answer, sets: sets, lensAnswer: lensAnswer, describe: describe, link: link, lensText: lensText, fits: fits, allSets: allSets, byTier: byTier, byBudget: byBudget };
  if (typeof module !== 'undefined') module.exports = api; else root.AcheGoiY = api;
})(this);
