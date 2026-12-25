/* Tự thử khung chat sau mỗi lần dựng web (build.py tự gọi). Chạy tay: node tools/thu_goi_y.js "câu muốn thử" */
const A = require('../assets/goi-y.js'), G = require('../assets/gear.json');
if (process.argv[2]) {
  const r = A.answer(process.argv[2], G, {}); console.log('> ' + r.say + (r.zalo ? ' [nút Zalo]' : ''));
  (r.sets || []).forEach(s => console.log(' -', s.tier, '|', s.body.n, '+', s.lens.map(l => l.n).join(' + '), '|', A.range(s.lo, s.hi), '\n    ' + A.describe(s, r.needs || []).join('\n    ')));
  (r.lenses || []).forEach(l => console.log(' -', l.lens.n, A.range(l.lens.lo, l.lens.hi), '|', l.text)); (r.films || []).forEach(f => console.log(' -', f.n, f.p)); process.exit(0);
}
let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; console.log('  SAI:', m); } };
const NS = [[], ...Object.keys(A.NEED).map(k => [k]), ['cd', 'pc'], ['dl', 'qp'], ['tt', 'sk']];
const chk = (r, w, B) => {
  ok(r.sets && r.sets.length === 3, w + ': không đủ 3 bộ'); if (!r.sets) return;
  ok(new Set(r.sets.map(A.link)).size === 3, w + ': trùng bộ');
  r.sets.forEach(s => {
    s.lens.forEach(l => ok(A.fits(s.body, l), w + ': lens không gắn được ' + s.body.n + ' + ' + l.n));
    const lo = s.lens.reduce((a, l) => a + l.lo, s.body.lo), hi = s.lens.reduce((a, l) => a + l.hi, s.body.hi); ok(lo === s.lo && hi === s.hi, w + ': cộng giá sai');
    if ((r.needs || []).includes('qp')) ok(s.body.d.qp > 0, w + ': máy không quay phim ' + s.body.n);
    A.describe(s, r.needs || []).forEach(t => { const k = t.split(' ').length; ok(k >= 5 && k <= 22, w + ': dòng tư vấn dài/ngắn quá: ' + t); });
    if (B) ok(s.gap <= 1.6e6 || /Hơn|Rẻ/.test(s.tier), w + ': lệch tiền quá xa ' + A.link(s));
  });
};
NS.forEach(ns => { chk(A.sets(G, { needs: ns, models: [], B: 0 }), 'nhu cầu ' + (ns.join('+') || 'chung')); A.CHIPS.forEach(b => chk(A.sets(G, { needs: ns, models: [], B: b * 1e6 }), (ns.join('+') || 'chung') + ' ' + b + 'tr', b)); });
G.all.forEach(x => { const r = A.lensAnswer(G, x.m, [], 0, {}); ok(r.lenses.length === 3, 'lens cho ' + x.m); r.lenses.forEach(l => ok(!(l.lens.crop && x.ff < 1.6), 'lens crop cho ' + x.m)); });
const P = (q, f, m) => ok(f(A.parse(q, G)), 'hiểu câu "' + q + '": ' + m);
[['tầm 4 triệu chụp chân dung', 4e6], ['4tr5', 4.5e6], ['3.5 triệu', 3.5e6], ['4-5 triệu', 4.5e6], ['tài chính 6', 6e6], ['4.000.000', 4e6], ['bốn triệu rưỡi', 4.5e6], ['5d2 giá sao', 0], ['7 củ', 7e6], ['có 2 lens không', 0], ['500k', 5e5], ['canon 50d', 0]].forEach(([q, v]) => P(q, r => r.B === v, 'số tiền phải là ' + v));
[['5d2', '5D Mark II'], ['5d mark 3', '5D Mark III'], ['5D cũ', '5D'], ['60d', '60D'], ['7d 4 triệu', '7D'], ['5d 2 triệu', '5D'], ['canon 5d mark ii', '5D Mark II'], ['6D còn không', '6D']].forEach(([q, m]) => P(q, r => r.models.join() === m, 'phải ra ' + m));
['bớt giá không shop', 'có trả góp không', 'thu mua máy cũ không', 'sony a7', 'hôm nay trời đẹp', 'máy bị lỗi'].forEach(q => { const r = A.answer(q, G, {}); ok(r.zalo && !r.sets, 'câu "' + q + '" phải mời qua Zalo'); });
ok((A.answer('2 triệu', G, {}).films || []).length > 0, 'dưới 3 triệu phải gợi ý máy film');
console.log(bad ? `Khung chat: ${bad}/${n} chỗ SAI` : `Khung chat: thử ${n} chỗ, đúng hết`); process.exit(bad ? 1 : 0);
