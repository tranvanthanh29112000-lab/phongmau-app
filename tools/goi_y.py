# -*- coding: utf-8 -*-
"""LUẬT GỢI Ý BỘ MÁY cho khung chat trên web (đọc kèm tools/LUAT-GOI-Y.md).

build.py gọi make() mỗi lần dựng web. File này:
  1. gom hàng trong folders.json thành TỪNG DÒNG (5D Mark II, EF 28-105mm…), mỗi dòng có nhiều cây;
  2. gắn lời tư vấn theo dòng (chủ shop dặn: chat KHÔNG nói tình trạng từng cây);
  3. ghi ra assets/gear.json cho assets/goi-y.js (chọn bộ) và assets/chat.js (giao diện) đọc.

Thêm hàng mới:
  - body thuộc dòng đã có trong BODY: tự chạy, không cần sửa gì.
  - body dòng lạ: build in cảnh báo, chat bỏ qua dòng đó tới khi thêm vào BODY.
  - lens: tự hiểu từ tên thư mục (phải có tiêu cự "17-50mm", nên có khẩu "f/2.8").
"""
import json, os, re

NEEDS = ['cd', 'pc', 'dl', 'tt', 'sk', 'qp', 'mo', 'toi']
# cd chân dung · pc phong cảnh · dl du lịch, hằng ngày · tt thể thao · sk sự kiện · qp quay phim · mo mới tập · toi thiếu sáng
# Điểm 0-5. qp = 0 nghĩa là máy KHÔNG quay phim được, chat sẽ không bao giờ đưa ra khi khách cần quay.
# hay: điểm mạnh · hay_tt / hay_qp: nói riêng khi khách hỏi thể thao / quay phim · luuy: điều cần biết (nói nhẹ nhàng, nói thật)
BODY = {
 '1D Mark IV': dict(ff=1.3, d=[3, 2, 1, 5, 4, 2, 1, 4], hay='Máy chuyên nghiệp, 45 điểm nét, chụp 10 ảnh mỗi giây.',
   luuy='Máy to và nặng khoảng 1,2 kg, đeo cả ngày sẽ hơi mỏi.'),
 '5D Mark III': dict(ff=1, d=[5, 5, 3, 4, 5, 4, 2, 5], hay='Máy full-frame chuyên nghiệp, 61 điểm nét, hợp cưới, sự kiện.',
   luuy='Máy khá nặng, bù lại cầm rất chắc và lấy nét tin cậy.'),
 '5D Mark II': dict(ff=1, d=[5, 5, 3, 1, 3, 3, 2, 4], hay='Máy full-frame, ảnh trong, xóa phông dễ hơn máy cảm biến nhỏ.',
   luuy='Lấy nét hơi chậm, hợp chụp người đứng yên hơn chủ thể chạy.'),
 '7D Mark II': dict(ff=1.6, d=[3, 3, 2, 5, 4, 4, 2, 4], hay='Máy bắt nét 65 điểm, chụp 10 ảnh mỗi giây, rất nhanh.',
   luuy='Thân máy nặng tay, hợp người chụp chuyển động nhiều.'),
 '5D': dict(ff=1, d=[4, 4, 2, 1, 2, 0, 2, 2], hay='Máy full-frame giá mềm nhất, màu ảnh dịu, chụp tĩnh đẹp.',
   luuy='Máy đời 2005, màn hình nhỏ, chụp chậm, không quay phim.'),
 '6D': dict(ff=1, d=[5, 5, 5, 2, 4, 4, 4, 5], hay='Máy full-frame gọn nhẹ, chụp tối tốt, có Wi-Fi chuyển ảnh.',
   luuy='Có 11 điểm nét, chụp chủ thể chạy nhanh sẽ khó hơn chút.'),
 '7D': dict(ff=1.6, d=[3, 3, 3, 5, 4, 3, 2, 3], hay='Máy chắc tay, 19 điểm nét, chụp 8 ảnh mỗi giây.',
   luuy='Máy hơi nặng, dùng thẻ CF nên cần đầu đọc riêng.'),
 '80D': dict(ff=1.6, d=[4, 4, 4, 4, 4, 5, 4, 4], hay='Máy 24 chấm, 45 điểm nét, màn xoay lật cảm ứng.',
   hay_qp='Quay phim bám nét mượt, màn xoay lật tự quay mình tiện.', luuy='Màn xoay lật dùng lâu năm có thể tối góc, nên coi kỹ.'),
 '70D': dict(ff=1.6, d=[4, 3, 4, 4, 4, 5, 4, 3], hay='Máy lấy nét nhanh, màn xoay lật cảm ứng, có Wi-Fi.',
   hay_qp='Quay phim bám nét tốt, màn xoay lật tự quay mình tiện.', luuy='Dòng này có cây gặp lỗi main, bạn nên test kỹ khi nhận.'),
 '60D': dict(ff=1.6, d=[3, 3, 4, 3, 3, 4, 4, 3], hay='Máy dễ xài, pin trâu, màn xoay lật chụp góc nào cũng tiện.',
   hay_qp='Quay Full HD, màn xoay lật tiện tự quay mình.', luuy='Màn xoay lật dùng lâu có thể tối góc, ảnh chụp vẫn bình thường.'),
 '50D': dict(ff=1.6, d=[3, 3, 3, 4, 3, 0, 3, 2], hay='Máy cầm chắc tay, chụp hơn 6 ảnh mỗi giây, thao tác nhanh.',
   luuy='Máy không quay phim, dùng thẻ CF nên cần đầu đọc riêng.'),
 '40D': dict(ff=1.6, d=[3, 3, 3, 3, 2, 0, 3, 1], hay='Máy bền, màu đẹp, chụp hơn 6 ảnh mỗi giây, giá mềm.',
   luuy='Ảnh 10 chấm, đủ đăng mạng và in vừa; không quay phim.'),
 '30D': dict(ff=1.6, d=[2, 2, 2, 2, 2, 0, 3, 1], hay='Máy giá rẻ, cầm chắc, hợp tập chỉnh tay từ đầu.',
   luuy='Ảnh 8 chấm, màn hình nhỏ, không quay phim, hợp để học.'),
 '700D': dict(ff=1.6, d=[3, 3, 5, 3, 3, 5, 5, 3], hay='Máy nhỏ nhẹ, dễ xài, màn cảm ứng xoay lật.',
   hay_qp='Quay Full HD, màn cảm ứng xoay lật, tự quay mình tiện.', luuy='Màn xoay lật dùng lâu có thể tối nhẹ, ảnh chụp vẫn bình thường.'),
 '600D': dict(ff=1.6, d=[3, 3, 4, 2, 2, 4, 5, 2], hay='Máy nhẹ, menu dễ hiểu, màn xoay lật, hợp người mới.',
   hay_qp='Quay Full HD, màn xoay lật tiện tự quay mình.', luuy='Chụp liên tiếp chậm, không hợp thể thao. Màn có thể tối nhẹ.'),
 '500D': dict(ff=1.6, d=[2, 3, 4, 1, 2, 2, 4, 2], hay='Máy rất nhẹ, dễ mang theo, ảnh 15 chấm đủ xài.',
   luuy='Chụp liên tiếp chậm, quay phim ở mức cơ bản.'),
 '450D': dict(ff=1.6, d=[2, 3, 4, 1, 1, 0, 4, 1], hay='Máy nhẹ, dễ học, ảnh 12 chấm, giá dễ chịu.',
   luuy='Chụp tối hơi yếu, không quay phim, hợp chụp ban ngày.'),
 '400D': dict(ff=1.6, d=[2, 2, 4, 1, 1, 0, 3, 1], hay='Máy nhỏ gọn, giá rẻ, hợp tập chụp ban ngày.',
   luuy='Ảnh 10 chấm, màn nhỏ, không quay phim.'),
}
# Dòng lens shop biết hay có bệnh: vẫn gợi ý được nhưng xếp sau lens tương đương, và nói rõ ở trang xem bộ.
LENS_NOTE = {
 r'17-85': (0.7, 'Dòng 17-85 có cây bị đứt cáp khẩu sau nhiều năm, bạn nên chụp thử nhiều khẩu độ khi nhận.'),
 r'24-105': (0.4, 'Dòng 24-105L có cây bị đứt cáp khẩu sau nhiều năm, bạn nên chụp thử nhiều khẩu độ khi nhận.'),
 r'55-200': (0.3, 'Dòng 55-200 dùng lâu có thể yếu motor lấy nét, bạn nên zoom và lấy nét thử nhiều lần.'),
}

def lens_line(name):
    """Tên thư mục lens -> dòng lens. Không đọc được tiêu cự thì trả None (chat bỏ qua)."""
    n = re.sub(r'^Lens\s+', '', name)
    fl = re.search(r'(\d+)(?:-(\d+))?\s*mm', n)
    if not fl: return None
    a, b = int(fl.group(1)), int(fl.group(2) or fl.group(1))
    ap = re.search(r'f/([\d.]+)(?:-([\d.]+))?', n)
    f1 = float(ap.group(1)) if ap else None
    f2 = float(ap.group(2)) if ap and ap.group(2) else f1
    brand = next((x for x in ('Canon', 'Tamron', 'Sigma', 'Tokina') if x in n), '')
    crop = bool(re.search(r'EF-S|\bDC\b|Di II\b', n))          # chỉ gắn máy crop
    st = re.search(r'\b(IS|VC|OS)\b', n)
    mount = 'EF-S' if 'EF-S' in n else 'EF' if brand == 'Canon' else ''
    mm = f'{a}-{b}mm' if b != a else f'{a}mm'
    fs = (f'f/{f1:g}' + (f'-{f2:g}' if f2 != f1 else '')) if f1 else ''
    show = ' '.join(x for x in (brand if brand != 'Canon' else 'Canon ' + mount, mm, fs if (f2 or 9) <= 2.8 else '', st.group(1) if st else '') if x)
    key = re.sub(r'[^a-z0-9]+', '-', f'{brand} {mount} {mm} {f1 if (f2 or 9) <= 2.8 else ""} {st.group(1) if st else ""}'.lower()).strip('-')
    pen, note = next(((p, t) for r, (p, t) in LENS_NOTE.items() if re.search(r, mm)), (0, ''))
    return dict(id=key, n=show, a=a, b=b, f=f2, crop=crop, st=bool(st), pen=pen, note=note)

def make(P, SLR, root, img, specs):
    bodies, lenses, lo = {}, {}, []
    unit = lambda p: dict(c=p['cond'], p=p['v'], u=p['slug'], i=p['img'])
    slug = lambda m: re.sub(r'[^a-z0-9]+', '-', m.lower())
    for p in P:
        if not p['v']: continue
        if p['kind'] == 'Máy':
            if p['model'] in BODY:
                B = BODY[p['model']]
                x = bodies.setdefault(p['model'], dict(id=slug(p['model']), n='Canon ' + p['model'], m=p['model'], ff=B['ff'],
                    d=dict(zip(NEEDS, B['d'])), hay=B['hay'], hq=B.get('hay_qp', ''), luuy=B['luuy'], units=[]))
                x['units'].append(unit(p))
            else: lo.append('body ' + p['name'])
        elif p['kind'] == 'Lens':
            L = lens_line(p['name'])
            if L: lenses.setdefault(L['id'], dict(L, units=[]))['units'].append(unit(p))
            else: lo.append('lens ' + p['name'])
    out = dict(all=[dict(m=m, ff=BODY[m]['ff']) for m in specs if m in BODY],
               body=list(bodies.values()), lens=list(lenses.values()),
               film=[dict(n=s['name'], p=s['web'], u=s['slug'], k=s['kind'], b=s['brand'], x=int(bool(s['defects'])), i=s['imgs'][0]) for s in SLR if not s.get('sold')])
    # ảnh nhỏ cho khung chat
    from PIL import Image
    os.makedirs(os.path.join(root, 'assets', 'gy'), exist_ok=True)
    def thumb(i):
        if not i.startswith('/'): return i
        t = '/assets/gy/' + re.sub(r'[^A-Za-z0-9]+', '-', i.split('/assets/')[-1].rsplit('.', 1)[0]) + '.jpg'
        if not os.path.exists(root + t):
            im = Image.open(root + i).convert('RGB'); im.thumbnail((260, 260)); im.save(root + t, quality=80)
        return t
    for x in out['body'] + out['lens']:
        x['units'].sort(key=lambda q: -q['p'])
        x['lo'], x['hi'] = x['units'][-1]['p'], x['units'][0]['p']
        for q in x['units']: q['i'] = thumb(q['i'])
    for s in out['film']: s['i'] = thumb(s['i'])
    used = {x['i'].split('/')[-1] for g in ('body', 'lens') for y in out[g] for x in y['units']} | {s['i'].split('/')[-1] for s in out['film']}
    for fn in os.listdir(os.path.join(root, 'assets', 'gy')):
        if fn not in used: os.remove(os.path.join(root, 'assets', 'gy', fn))
    json.dump(out, open(os.path.join(root, 'assets', 'gear.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f'Chat gợi ý: {len(bodies)} dòng body, {len(lenses)} dòng lens, {len(out["film"])} máy film')
    if lo: print('!! CHAT CHƯA BIẾT các món này, thêm vào tools/goi_y.py:', sorted(set(lo)))
    return out
