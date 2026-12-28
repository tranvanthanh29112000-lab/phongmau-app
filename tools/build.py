#!/usr/bin/env python3
"""Dựng web A Chề Camera từ tools/folders.json (danh sách thư mục hàng trong Drive).

Cập nhật hàng: làm mới tools/folders.json rồi chạy `python3 tools/build.py`.
Mỗi thư mục Drive đặt tên theo mẫu: "Tên máy - tình trạng - giá" (vd: "Body 60d - màn đẹp - 4tr").
"""
import json, re, os, html, unicodedata, shutil, hashlib
sys_path_fix = __import__("sys").path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from advice import advice, lens_advice, advice_struct, lens_struct, body_payload, lens_payload
VER = lambda f: hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', f), 'rb').read()).hexdigest()[:8]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = lambda *p: os.path.join(ROOT, *p)
E = html.escape
ZALO = 'https://zalo.me/0339920370'
# Trang Tư vấn (form để lại số Zalo). False = tạm ẩn: bỏ khỏi menu, trang chủ, bài viết, sitemap; trang /tu-van chỉ còn lời nhắn Zalo.
# Mở lại: đổi thành True ở đây VÀ đổi OPEN = true trong api/lead.js, rồi build lại.
TUVAN_ON = False
FB = 'https://www.facebook.com/tranvanthanh2911'
SITE_URL = 'https://www.achecamera.com'
# Dữ liệu cấu trúc (schema.org) — CHỈ ghi thông tin chắc chắn.
STORE = {
    '@type': 'Store', '@id': SITE_URL + '/#store', 'name': 'A Chề Camera',
    'description': 'Cửa hàng máy ảnh Canon DSLR cũ và máy ảnh film SLR cũ: ảnh thật, máy DSLR bao test 3 ngày + bảo hành thêm 1 tháng, máy film SLR bao test 14 ngày, ship COD toàn quốc.',
    'url': SITE_URL + '/', 'image': SITE_URL + '/assets/portrait.jpg', 'logo': SITE_URL + '/icon-512.png',
    'telephone': '+84339920370', 'foundingDate': '2024-06',
    'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 'opens': '00:00', 'closes': '23:59'}], 'currenciesAccepted': 'VND',
    'address': {'@type': 'PostalAddress', 'streetAddress': '65/12 Trần Văn Dư, Phường 13', 'addressLocality': 'Tân Bình',
                'addressRegion': 'TP. Hồ Chí Minh', 'addressCountry': 'VN'},
    'sameAs': ['https://www.facebook.com/tranvanthanh2911', 'https://www.tiktok.com/@achecamera',
               'https://www.instagram.com/ache.canonlibrary/', 'https://zalo.me/0339920370'],
}
def LD(*objs):
    g = [dict(o) for o in objs]
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
def BRAND(name):
    n = name.lower()
    for b in ('Tamron', 'Sigma', 'Tokina', 'Yongnuo'):
        if b.lower() in n: return b
    return 'Canon' if 'canon' in n or re.search(r'\b(eos|ef|ef-s)\b', n) else None
MAPS = 'https://www.google.com/maps/place/A+Ch%E1%BB%81+Camera/@10.8050833,106.6412525,17z/data=!3m1!4b1!4m6!3m5!1s0x3175295e9f98fb3d:0xecae566cdbcb6761!8m2!3d10.805078!4d106.6438274!16s%2Fg%2F11whr62788'
GROUP = 'https://www.facebook.com/share/g/1E3NZUEn2M/'
IMG = lambda i, w: i if i.startswith('/') else f'https://lh3.googleusercontent.com/d/{i}=w{w}'
ABS = lambda u: SITE_URL + u if u.startswith('/') else u  # ảnh nội bộ (assets/sp) cần đường dẫn tuyệt đối cho schema/og

# ---------- thông số body (nguồn: Canon, DPReview, Imaging Resource, Wikipedia) ----------
F = ['Cảm biến', 'Bộ xử lý', 'ISO', 'Lấy nét', 'Chụp liên tiếp', 'Quay phim', 'Màn hình', 'Thẻ nhớ', 'Pin', 'Trọng lượng', 'Ra mắt']
SPECS = {
 '1D Mark IV': ['APS-H CMOS 16,1 MP (crop 1.3x)', 'Dual DIGIC 4', '100 – 12800, mở rộng 50 – 102400', '45 điểm (39 điểm chữ thập)', '10 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch, 920.000 điểm', 'CF + SD', 'LP-E4', 'Khoảng 1,2 kg', '2009'],
 '5D Mark III': ['Full-frame CMOS 22,3 MP', 'DIGIC 5+', '100 – 25600, mở rộng 50 – 102400', '61 điểm (41 điểm chữ thập)', '6 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3,2 inch, 1,04 triệu điểm', 'CF + SD (2 khe)', 'LP-E6', 'Khoảng 950 g', '2012'],
 '5D Mark II': ['Full-frame CMOS 21,1 MP', 'DIGIC 4', '100 – 6400, mở rộng 50 – 25600', '9 điểm + 6 điểm hỗ trợ', '3,9 ảnh/giây', 'Full HD 1080p 30 hình/giây', '3 inch, 920.000 điểm', 'CF', 'LP-E6', 'Khoảng 810 g', '2008'],
 '5D': ['Full-frame CMOS 12,8 MP', 'DIGIC II', '100 – 1600, mở rộng 50 – 3200', '9 điểm + 6 điểm hỗ trợ', '3 ảnh/giây', 'Không quay phim', '2,5 inch, 230.000 điểm', 'CF', 'BP-511A', 'Khoảng 810 g', '2005'],
 '6D': ['Full-frame CMOS 20,2 MP', 'DIGIC 5+', '100 – 25600, mở rộng 50 – 102400', '11 điểm (điểm giữa chữ thập, nét được ở -3 EV)', '4,5 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch, 1,04 triệu điểm', 'SD', 'LP-E6', 'Khoảng 770 g (kèm pin)', '2012 · có Wi-Fi, GPS'],
 '7D Mark II': ['APS-C CMOS 20,2 MP (crop 1.6x)', 'Dual DIGIC 6', '100 – 16000, mở rộng 51200', '65 điểm chữ thập + Dual Pixel AF', '10 ảnh/giây', 'Full HD 1080p 60 hình/giây', '3 inch, 1,04 triệu điểm', 'CF + SD (2 khe)', 'LP-E6N', 'Khoảng 910 g', '2014 · có GPS'],
 '7D': ['APS-C CMOS 18 MP (crop 1.6x)', 'Dual DIGIC 4', '100 – 6400, mở rộng 12800', '19 điểm chữ thập', '8 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch, 920.000 điểm', 'CF', 'LP-E6', 'Khoảng 820 g', '2009'],
 '80D': ['APS-C CMOS 24,2 MP (crop 1.6x)', 'DIGIC 6', '100 – 16000, mở rộng 25600', '45 điểm chữ thập + Dual Pixel AF', '7 ảnh/giây', 'Full HD 1080p 60 hình/giây', '3 inch xoay lật cảm ứng, 1,04 triệu điểm', 'SD', 'LP-E6N', 'Khoảng 730 g', '2016 · có Wi-Fi, NFC'],
 '70D': ['APS-C CMOS 20,2 MP (crop 1.6x)', 'DIGIC 5+', '100 – 12800, mở rộng 25600', '19 điểm cross-type + Dual Pixel AF', '7 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch cảm ứng xoay lật, 1,04 triệu điểm', 'SD', 'LP-E6', 'Khoảng 755 g (kèm pin, thẻ)', '2013 · có Wi-Fi'],
 '60D': ['APS-C CMOS 18 MP (crop 1.6x)', 'DIGIC 4', '100 – 6400, mở rộng 12800', '9 điểm chữ thập', '5,3 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch xoay lật, 1,04 triệu điểm', 'SD', 'LP-E6', 'Khoảng 755 g (kèm pin, thẻ)', '2010'],
 '50D': ['APS-C CMOS 15,1 MP (crop 1.6x)', 'DIGIC 4', '100 – 3200, mở rộng 12800', '9 điểm chữ thập', '6,3 ảnh/giây', 'Không quay phim', '3 inch, 920.000 điểm', 'CF', 'BP-511A', 'Khoảng 730 g', '2008'],
 '40D': ['APS-C CMOS 10,1 MP (crop 1.6x)', 'DIGIC III', '100 – 1600, mở rộng 3200', '9 điểm chữ thập', '6,5 ảnh/giây', 'Không quay phim', '3 inch, 230.000 điểm, có Live View', 'CF', 'BP-511A', 'Khoảng 740 g', '2007'],
 '30D': ['APS-C CMOS 8,2 MP (crop 1.6x)', 'DIGIC II', '100 – 1600, mở rộng 3200', '9 điểm', '5 ảnh/giây', 'Không quay phim', '2,5 inch, 230.000 điểm', 'CF', 'BP-511A', 'Khoảng 700 g', '2006'],
 '700D': ['APS-C CMOS 18 MP (crop 1.6x)', 'DIGIC 5', '100 – 12800, mở rộng 25600', '9 điểm cross-type', '5 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch cảm ứng xoay lật, 1,04 triệu điểm', 'SD', 'LP-E8', 'Khoảng 580 g', '2013'],
 '600D': ['APS-C CMOS 18 MP (crop 1.6x)', 'DIGIC 4', '100 – 6400, mở rộng 12800', '9 điểm', '3,7 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch xoay lật, 1,04 triệu điểm', 'SD', 'LP-E8', 'Khoảng 570 g', '2011'],
 '500D': ['APS-C CMOS 15,1 MP (crop 1.6x)', 'DIGIC 4', '100 – 3200, mở rộng 12800', '9 điểm', '3,4 ảnh/giây', 'Full HD 1080p 20 hình/giây, HD 720p 30 hình/giây', '3 inch, 920.000 điểm', 'SD', 'LP-E5', 'Khoảng 480 g', '2009'],
 '450D': ['APS-C CMOS 12,2 MP (crop 1.6x)', 'DIGIC III', '100 – 1600', '9 điểm', '3,5 ảnh/giây', 'Không quay phim', '3 inch, 230.000 điểm', 'SD', 'LP-E5', 'Khoảng 475 g', '2008'],
 '400D': ['APS-C CMOS 10,1 MP (crop 1.6x)', 'DIGIC II', '100 – 1600', '9 điểm', '3 ảnh/giây', 'Không quay phim', '2,5 inch, 230.000 điểm', 'CF', 'NB-2LH', 'Khoảng 510 g', '2006'],
}
ORDER = ['1D Mark IV', '5D Mark III', '5D Mark II', '7D Mark II', '5D', '6D', '7D', '80D', '70D', '60D', '50D', '40D', '30D', '700D', '600D', '500D', '450D', '400D']


# Thông số lens: CHỈ thêm khi chắc chắn đúng phiên bản (theo hãng). Lens mơ hồ thì bỏ trống.
LF = ['Tên đầy đủ', 'Dùng cho', 'Chống rung', 'Motor lấy nét', 'Lấy nét gần nhất', 'Filter', 'Trọng lượng', 'Ra mắt']
LENS_SPECS = {
    'lens 17-50f2.8 vc tamron': ['Tamron SP AF 17-50mm F/2.8 XR Di II VC (B005)', 'Máy crop APS-C', 'Có, VC', 'Motor tích hợp', '0,29 m', '72 mm', '570 g', '2009'],
    'lens tamron 28-75f2.8 ef': ['Tamron SP AF 28-75mm F/2.8 XR Di (A09)', 'Full-frame và crop', 'Không', 'Motor DC tích hợp', None, '67 mm', '510 g', '2003'],
    'lens sigma 30art f1.4': ['Sigma 30mm F1.4 DC HSM | Art', 'Máy crop APS-C', 'Không', 'HSM', '0,3 m', '62 mm', '435 g', '2013'],
    'lens 50f1.8 ii': ['Canon EF 50mm f/1.8 II', 'Full-frame và crop', 'Không', 'Micro motor', '0,45 m', '52 mm', '130 g', None],
    'lens 50f1.4 usm': ['Canon EF 50mm f/1.4 USM', 'Full-frame và crop', 'Không', 'Micro USM', '0,45 m', '58 mm', '290 g', None],
    'lens 55-250 is': ['Canon EF-S 55-250mm f/4-5.6 IS', 'Máy crop APS-C', 'Có, khoảng 4 stop', 'Micro motor', '1,1 m', '58 mm', '390 g', None],
    'lens 55-250 is ii': ['Canon EF-S 55-250mm f/4-5.6 IS II', 'Máy crop APS-C', 'Có, khoảng 4 stop', 'Micro motor', '1,1 m', '58 mm', '390 g', '2011'],
    'lens 18-200 is': ['Canon EF-S 18-200mm f/3.5-5.6 IS', 'Máy crop APS-C', 'Có, khoảng 4 stop', 'Micro motor', '0,45 m', '72 mm', '595 g', '2008'],
    'lens 18-135 is': ['Canon EF-S 18-135mm f/3.5-5.6 IS', 'Máy crop APS-C', 'Có, khoảng 4 stop', 'Micro motor', '0,45 m', '67 mm', '455 g', '2009'],
    'lens 70-200f4 non is l': ['Canon EF 70-200mm f/4L USM', 'Full-frame và crop', 'Không', 'Ring USM', '1,2 m', '67 mm', '705 g', '1999'],
    'lens 100-200f4.5 canon': ['Canon EF 100-200mm f/4.5A', 'Full-frame và crop', 'Không', None, '1,9 m', '58 mm', '520 g', '1988'],
}


def slugify(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def money(s):
    if re.fullmatch(r'[\d.]+', s.strip()) and len(s.strip()) >= 5:
        return int(s.strip().replace('.', ''))
    m = re.search(r'(\d+)\s*tr\s*(\d*)', s)
    if m:
        v = int(m.group(1)) * 1_000_000 + (int(m.group(2)[0]) * 100_000 if m.group(2) else 0)
        return v
    m = re.search(r'(\d+)\s*k\b', s)
    return int(m.group(1)) * 1000 if m else 0

fmt = lambda v: f'{v:,}'.replace(',', '.') + 'đ' if v else 'Liên hệ'

def nice(n):
    n = n.strip()
    n = re.sub(r'(?i)1d mark 4', '1D Mark IV', n)
    n = re.sub(r'(?i)\b(\d+)d(\d)\b', lambda m: m.group(1) + 'D Mark ' + ['', 'I', 'II', 'III', 'IV'][int(m.group(2))], n)
    n = re.sub(r'(?i)\b(\d+)d\b', lambda m: m.group(1) + 'D', n)
    n = re.sub(r'(?i)^body\s+(canon\s+)?', 'Canon ', n)
    n = re.sub(r'(?i)\bkiss x3\b', 'Kiss X3', n)
    return n[0].upper() + n[1:]

def model_of(name):
    for m in ORDER:
        if re.search(r'(?i)\b' + re.escape(m) + r'(?![\w])', name):
            return m
    return None

def parse(f):
    t = f['title']
    note = ''
    m = re.search(r'\(([^)]*không bán lẻ[^)]*)\)', t)
    if m: note = m.group(1)[0].upper() + m.group(1)[1:]; t = t.replace(m.group(0), '')
    parts = [p.strip() for p in t.split(' - ') if p.strip()]
    price = money(parts[-1]) if len(parts) > 1 else 0
    if len(parts) == 2 and not price:
        price = money(parts[1])
    raw = parts[0]
    cond = ', '.join(parts[1:-1]) if len(parts) > 2 else re.sub(r'\d+\s*tr\s*\d*|\d+\s*k\b', '', parts[-1]).strip(' ,') if len(parts) == 2 else ''
    low = raw.lower()
    kind = 'Lens' if low.startswith('lens') else 'Phụ kiện' if low.startswith(('flash', 'trigger', 'gopro')) else 'Combo' if 'kèm' in low else 'Máy'
    name = nice(raw)
    lens = ''
    if kind == 'Combo':
        mm = re.search(r'(?i)kèm\s+(lens\s+)?(.*)$', name)
        lens = ('Lens ' + mm.group(2)) if mm else ''
    model = model_of(name) if kind in ('Máy', 'Combo') else None
    cond = cond[:1].upper() + cond[1:] if cond else ''
    return dict(name=name, cond=cond, v=price, price=fmt(price), kind=kind, note=note, model=model, lens=lens,
                imgs=f['images'], img=f['images'][0] if f['images'] else '', folder=f['folder'], sold=bool(f.get('sold')))

P = [parse(f) for f in json.load(open(T('tools', 'folders.json')))]
seen = {}
for p in P:
    s = slugify(p['name'] + ' ' + (p['cond'] or ''))[:70].strip('-')
    if s in seen: seen[s] += 1; s += f'-{seen[s]}'
    else: seen[s] = 1
    p['slug'] = s
    mc = re.search(r'/(\d+)-\d+\.jpg$', p['img'] or '')
    p['code'] = mc.group(1) if mc else ''
# Món đã bán ("sold": true trong folders.json): giữ trang, gắn nhãn ĐÃ BÁN, không tính vào hàng còn, chat, bài viết
SOLD = [p for p in P if p['sold']]
P = [p for p in P if not p['sold']]

import sys as _sg; _sg.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import goi_y
GEAR = goi_y.make(P, json.load(open(T('tools', 'slr.json'))), ROOT, IMG, ORDER)  # dữ liệu cho khung chat chọn máy (tools/LUAT-GOI-Y.md)

# ---------- khung trang ----------
ZSVG = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="6" fill="#0068ff"/><text x="12" y="15.5" text-anchor="middle" font-family="Arial, sans-serif" font-size="7.6" font-weight="700" fill="#fff">Zalo</text></svg>'
FSVG = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#1877f2"/><path d="M13.2 19v-6h2l.3-2.4h-2.3V9.2c0-.7.2-1.2 1.2-1.2h1.2V5.9a16 16 0 0 0-1.8-.1c-1.8 0-3 1.1-3 3.1v1.7h-2V13h2v6z" fill="#fff"/></svg>'
NAV = [('/', 'Trang chủ', '<path d="M4 11l8-6 8 6v8H4z"/>'), ('/hang-con', 'Hàng còn', '<path d="M4 8h3l2-2h6l2 2h3v11H4z"/><circle cx="12" cy="13" r="3"/>'),
       ('/chinh-mau', 'Chỉnh màu', '<circle cx="8" cy="9" r="4"/><circle cx="16" cy="9" r="4"/><circle cx="12" cy="15.5" r="4"/>'),
       *([('/tu-van', 'Tư vấn', '<path d="M4 5h16v11H9l-5 4z"/>')] if TUVAN_ON else []), ('/lien-he', 'Liên hệ', '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>')]

def nav_html(cur):
    return '<nav class="nav" aria-label="Thanh điều hướng"><div>' + ''.join(
        f'<a href="{h}"{" aria-current=page" if h == {"/may-film": "/hang-con", "/bai-viet": "/lien-he"}.get(cur, cur) else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{l}</a>' for h, l, ic in NAV) + '</div></nav>'

# ---------- phần chỉ hiện trên laptop (assets/desk.css) ----------
DBAR = f'<div class="dbar donly"><div><span>Bao test 3 ngày, bảo hành thêm 1 tháng</span><span>Ship COD toàn quốc</span><span>Google Maps 5.0 ★</span><a href="{E(MAPS)}">65/12 Trần Văn Dư, Tân Bình</a></div></div>'
SICO = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>'
def dtop(cur):
    links = [('/hang-con', 'Hàng còn'), ('/may-film', 'Máy film'), ('/chinh-mau', 'Chỉnh màu'), ('/bai-viet', 'Kinh nghiệm'), ('/lien-he', 'Liên hệ')]
    return (f'<form class="dsearch donly" role="search" action="/hang-con">{SICO}<input id="dq" name="q" type="search" autocomplete="off" aria-label="Tìm máy hoặc lens" placeholder="Tìm 60D, 5D Mark III, 50mm…"></form>'
            '<nav class="dnav donly" aria-label="Menu chính">' + ''.join(f'<a href="{h}"{" class=x" if h == "/bai-viet" else ""}{" aria-current=page" if h == cur else ""}>{l}</a>' for h, l in links) + '</nav>'
            f'<a class="dzalo donly" href="{ZALO}">Nhắn Zalo</a>')
DFOOT = f'<footer class="dfoot donly"><div><span><b>A Chề Camera</b> · 65/12 Trần Văn Dư, P.13, Tân Bình, TP.HCM</span><nav aria-label="Cuối trang"><a href="{ZALO}">Zalo 0339 920 370</a><a href="{FB}">Facebook</a><a href="/chinh-sach">Chính sách</a><a href="/thu-vien">Thư viện ảnh</a></nav></div></footer>'
# Thanh chọn loại hàng dùng chung cho Hàng còn, trang chủ laptop và Máy film (máy film là 1 tag ngang hàng, không làm banner)
KN = {'Máy': 'Máy DSLR', 'Combo': 'Combo máy + lens', 'Lens': 'Lens', 'Phụ kiện': 'Phụ kiện'}
SLR_LEFT = sum(1 for s in json.load(open(T('tools', 'slr.json'))) if not s.get('sold'))
def kinds_bar(film=False):
    cn = {k: sum(1 for p in P if p['kind'] == k) for k in KN}
    it = [('Tất cả', 'Tất cả', len(P))] + [(k, KN[k], n) for k, n in cn.items() if n]
    fl = f'<a class="chip" href="/may-film"{" aria-pressed=true aria-current=page" if film else ""}><span>Máy film SLR</span>&nbsp;{SLR_LEFT}</a>'
    if film:
        from urllib.parse import quote
        a = ''.join(f'<a class="chip" href="/hang-con{"?loai=" + quote(k) if k != "Tất cả" else ""}"><span>{l}</span>&nbsp;{n}</a>' for k, l, n in it)
    else: a = ''.join(f'<button class="chip" data-k="{k}" aria-pressed="{str(k == "Tất cả").lower()}"><span>{l}</span>&nbsp;{n}</button>' for k, l, n in it)
    return f'<div class="o3"><p class="fl donly">Loại hàng</p><div class="chips"{"" if film else " id=kinds"} role="group" aria-label="Loại hàng">{a}{fl}</div></div>'
HELP = '<div class="help donly"><img src="/assets/portrait.jpg" alt="A Chề cầm máy ảnh Canon" loading="lazy"><b>Chưa biết chọn máy nào?</b><p>Cho biết tầm tiền và bạn hay chụp gì, web gợi ý liền 3 bộ.</p><button type="button" data-chat>Hỏi chọn máy</button></div>'
def catalog(title, sub):
    return f'''<div class="cat"><aside class="cat-s" aria-label="Bộ lọc">{kinds_bar()}
<div class="donly"><p class="fl">Tầm giá</p><div class="chips" id="prices" role="group" aria-label="Tầm giá"><button class="chip" data-p="" aria-pressed="true">Giá nào cũng được</button><button class="chip" data-p="0-2.5" aria-pressed="false">Dưới 2,5 triệu</button><button class="chip" data-p="2.5-4" aria-pressed="false">2,5 tới 4 triệu</button><button class="chip" data-p="4-99" aria-pressed="false">Từ 4 triệu</button></div></div>{HELP}</aside>
<div class="cat-m"><div class="cat-t o1">{title}{sub}</div>
<label class="search o2">{SICO}<input id="q" type="search" aria-label="Tìm máy hoặc lens" placeholder="Tìm 60D, 5D Mark III, 50mm…"></label>
<div class="cat-r o4"><span id="count" role="status">{len(P)} món</span><select id="sorts" aria-label="Sắp xếp"><option value="new">Mới nhất</option><option value="up">Giá thấp đến cao</option><option value="down">Giá cao đến thấp</option></select></div>
<div class="cat-l o5"><div class="grid" id="list"></div><button class="btn line" id="more" style="width:100%;margin-top:24px" hidden>Xem thêm</button>
<p class="note" style="margin:16px 0 0">Giá và tình trạng theo từng thư mục ảnh của shop. Hỏi Zalo để biết món còn hay đã bán.</p></div></div></div>'''

def page(title, desc, cur, sub, body, extra_head='', extra_js='', ogimg=SITE_URL + '/assets/portrait.jpg', cls='pg-doc'):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#fafaf8">
<meta name="google-site-verification" content="aV-FJvoBG7v7bHCOHziqO1-FYMG3Bb6kC1QuAzWvBt8">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{ogimg}">
<meta property="og:type" content="website">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="A Chề Camera">
<link rel="manifest" href="/manifest.json">
<link rel="icon" href="/favicon.png?v=2">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="A Chề Camera">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet" media="(min-width:1000px)">
<link rel="stylesheet" href="/assets/site.css?v={VER('site.css')}">
<link rel="stylesheet" href="/assets/desk.css?v={VER('desk.css')}">
<link rel="stylesheet" href="/assets/chat.css?v={VER('chat.css')}">
{extra_head}
</head>
<body>
<div class="wrap">
{DBAR}
<header class="top">
<img class="av" src="/assets/avatar.jpg" alt="A Chề cầm máy Canon" width="46" height="46">
<div class="nm"><small>{E(sub)}</small><a href="/">A Chề Camera</a></div>
<div class="soc"><a href="{ZALO}" aria-label="Nhắn Zalo cho A Chề">{ZSVG}</a><a href="{FB}" aria-label="Facebook A Chề">{FSVG}</a></div>
{dtop(cur)}
</header>
<main class="main {cls}">
{body}
</main>
{DFOOT}
</div>
{nav_html(cur)}
{INSTALL_SHEET}
{extra_js}
<script src="/assets/site.js?v={VER('site.js')}" defer></script>
<script src="/assets/goi-y.js?v={VER('goi-y.js')}" defer></script>
<script src="/assets/chat.js?v={VER('chat.js')}" data-gear="/assets/gear.json?v={VER('gear.json')}" defer></script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''

INSTALL_SHEET = '''<div class="sheet" id="installSheet" hidden><div role="dialog" aria-labelledby="insT">
<h2 id="insT">Đưa A Chề Camera ra màn hình điện thoại</h2>
<p class="sub" style="margin-top:6px">Làm một lần, lần sau bấm biểu tượng trên màn hình là mở được ngay như một app.</p>
<p class="box" id="inApp" hidden style="margin-top:12px;font-size:14px">Bạn đang mở trong Zalo / Facebook. Bấm nút <b>⋯</b> ở góc trên, chọn <b>Mở bằng trình duyệt</b> rồi làm theo các bước dưới.</p>
<div class="tabs2" role="tablist"><button data-os="ios" aria-selected="true">iPhone</button><button data-os="and" aria-selected="false">Android</button></div>
<ol id="st-ios"><li>Mở trang bằng <b>Safari</b>.</li><li>Bấm nút <b>Chia sẻ</b> (ô vuông có mũi tên lên).</li><li>Chọn <b>Thêm vào MH chính</b>.</li><li>Bấm <b>Thêm</b>.</li></ol>
<ol id="st-and" hidden><li>Mở trang bằng <b>Chrome</b>.</li><li>Bấm nút <b>⋮</b> ở góc trên bên phải.</li><li>Chọn <b>Thêm vào màn hình chính</b> hoặc <b>Cài đặt ứng dụng</b>.</li><li>Bấm <b>Thêm</b>.</li></ol>
<button class="btn" data-close style="width:100%;margin-top:16px">Đã hiểu</button>
</div></div>'''

# Ảnh lens/phụ kiện: hiện nguyên hình, nền ô vuông lấy đúng màu phông trên/dưới của ảnh (đo lúc build, có cache).
EDGE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'edge_colors.json')
try: EDGE = json.load(open(EDGE_FILE))
except Exception: EDGE = {}
def edge(img_id):
    if img_id in EDGE: return EDGE[img_id]
    if img_id.startswith('/'):
        from PIL import Image
        im = Image.open(T(img_id.lstrip('/'))).convert('RGB').resize((60, 40))
        avg = lambda box: '#%02x%02x%02x' % im.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))
        EDGE[img_id] = [avg((0, 8, 60, 13)), avg((0, 32, 60, 40))]
        return EDGE[img_id]
    try:
        import urllib.request, io
        from PIL import Image
        raw = urllib.request.urlopen(IMG(img_id, 120), timeout=20).read()
        im = Image.open(io.BytesIO(raw)).convert('RGB').resize((60, 40))
        def avg(box):
            return '#%02x%02x%02x' % im.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))
        EDGE[img_id] = [avg((0, 0, 60, 5)), avg((0, 32, 60, 40))]
    except Exception:
        EDGE[img_id] = ['#f3f1f5', '#ebe9ea']
    return EDGE[img_id]
FITKINDS = ('Lens', 'Phụ kiện')
def ph_attrs(p):
    if p['kind'] in FITKINDS:
        t, b = edge(p['img'])
        return f' class="ph fit" style="background:linear-gradient({t} 0%,{t} 30%,{b} 70%,{b} 100%)"'
    return ' class="ph"'
GO = '<span class="go" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#1b1b1b" stroke-width="2"><path d="M7 17L17 7M9 7h8v8"/></svg></span>'
def card(p, lazy=True):
    return (f'<a class="card" href="/san-pham/{p["slug"]}"><div{ph_attrs(p)}><img{" loading=lazy" if lazy else ""} alt="{E(p["name"])}, {E(p["cond"])}" src="{IMG(p["img"], 600)}" data-id="{p["img"]}" data-w="600" onerror="acheImgFallback(this)"></div>'
            f'<div class="cap"><span><span class="n">{E(p["name"])}</span><span class="c">{E(p["cond"])}</span><span class="p">{p["price"]}</span></span>{GO}</div></a>')

POLICY_STRIP = '<a class="strip" href="/chinh-sach"><span>Bao test<span>3 ngày</span></span><span>Bảo hành<span>+1 tháng</span></span><span>Ship<span>COD</span></span></a>'

SITE = 'https://www.achecamera.com'
PATHS = []

def write(path, s):
    u = SITE + (path if path != '/' else '/')
    if '/thu-vien/' not in path:
        PATHS.append(u)
    s = s.replace('</head>', f'<link rel="canonical" href="{u}">\n<meta property="og:url" content="{u}">\n</head>', 1)
    full = T(*path.strip('/').split('/'), 'index.html') if path != '/' else T('index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

# ---------- Trang chủ ----------
TUVAN_BOX = '<section class="sec" style="padding-top:20px"><a class="box" href="/tu-van" style="display:flex;align-items:center;justify-content:space-between;gap:10px;background:#1b1b1b;color:#fff;text-decoration:none"><span style="display:flex;flex-direction:column"><b style="font-size:16px">Chưa biết chọn máy nào?</b><span style="font-size:13px;color:#d6d6d1">Để lại số Zalo, A Chề tư vấn</span></span><span style="font-size:22px">›</span></a></section>' if TUVAN_ON else ''
import sys as _s0; _s0.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import ARTICLES as _ARTS
ART_SEC = '<section class="sec"><div class="lbl"><span>Kinh nghiệm máy ảnh</span><a href="/bai-viet">Tất cả ›</a></div>' + ''.join(f'<a class="box art-link" href="/bai-viet/{a["slug"]}" style="font-weight:700;line-height:1.35">{E(a["title"])} ›</a>' for a in _ARTS[:4]) + '</section>'
_pref = ['5D Mark III', '6D', '60D', '5D Mark II', '80D', '7D Mark II']
FEAT = [next(p for p in P if p['model'] == m and p['kind'] == 'Máy') for m in _pref if any(p['model'] == m and p['kind'] == 'Máy' for p in P)][:3]
if len(FEAT) < 3:
    FEAT += [p for p in sorted([q for q in P if q['kind'] == 'Máy' and q not in FEAT], key=lambda q: -q['v'])][:3 - len(FEAT)]
newest = [p for p in P if p['kind'] != 'Phụ kiện'][:4]
counts = {k: sum(1 for p in P if p['kind'] == k) for k in ['Máy', 'Combo', 'Lens', 'Phụ kiện']}
fj = json.dumps([dict(n=p['name'], p=p['price'], u='/san-pham/' + p['slug']) for p in FEAT], ensure_ascii=False).replace('"', '&quot;')
ARW = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#1b1b1b" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
G1 = [('g1', 200), ('g2', 170), ('g3', 220), ('g4', 180)]
G2 = [('g5', 180), ('g6', 210), ('g7', 170), ('g8', 200)]
def gcol(items, cls):
    one = ''.join(f'<a href="/thu-vien"><img src="/assets/mau/{g}.jpg" alt="Ảnh mẫu chỉnh màu bằng web A Chề" loading="lazy" style="height:{h}px"><span class="tag">{"Ảnh mẫu · Nguồn: Pinterest" if int(g[1:]) % 2 else "Ảnh mẫu"}</span></a>' for g, h in items)
    dup = one.replace('<a ', '<a aria-hidden="true" tabindex="-1" ')
    return '<div class="' + cls + '">' + one + dup + '</div>'
home = f"""
<section class="hero" id="hero" data-f="{fj}">
<div class="chips"><a class="chip" aria-pressed="true" href="/">Trang chủ</a><a class="chip" href="/hang-con" style="border:1px solid #d6d6d1">Hàng còn {len(P)}</a><a class="chip" href="/may-film" style="border:1px solid #d6d6d1">Máy film</a><a class="chip" href="/chinh-mau" style="border:1px solid #d6d6d1">Chỉnh màu</a></div>
<div class="stage">
<div class="pic"><img src="/assets/portrait.jpg" alt="A Chề cầm máy ảnh Canon tại shop" width="660" height="600"></div>
<div class="sw" role="group" aria-label="Máy nổi bật">""" + ''.join(f'<button type="button" data-i="{k}" aria-pressed="{str(k == 0).lower()}" aria-label="{E(p["name"])}"><img src="{IMG(p["img"], 200)}" data-id="{p["img"]}" data-w="200" onerror="acheImgFallback(this)" alt=""></button>' for k, p in enumerate(FEAT)) + f"""</div>
<div class="word" aria-hidden="true">a chề.</div>
<div class="bot"><div class="fi" id="feat"><h1>A Chề Camera · máy ảnh Canon cũ Tân Bình</h1><span class="fn">{E(FEAT[0]['name'])}</span><span class="fp">{FEAT[0]['price']}</span></div>
<a class="buy" id="featBuy" href="/san-pham/{FEAT[0]['slug']}">Hỏi mua <i>{ARW}</i></a></div>
</div>
</section>
<section class="sec" style="padding-top:28px"><div class="lbl"><span>Hàng còn</span><a href="/hang-con">Xem tất cả {len(P)} ›</a></div>
<div class="grid">{''.join(card(p, i > 1) for i, p in enumerate(newest))}</div></section>
<section class="sec" style="padding-top:32px"><div class="lbl" style="margin:0"><span>Thư viện ảnh</span><a href="/thu-vien">Mở thư viện ›</a></div></section>
<section class="gal" id="homeGal">
<h2>Khách chỉnh màu,<br>khoe tại đây</h2>
<div class="cols">{gcol(G1, 'd')}{gcol(G2, 'u')}</div>
<div class="stats"><div><span>Bao test</span><b>3 ngày</b></div><div><span>Bảo hành thêm</span><b>1 tháng</b></div><div><span>Giao hàng</span><b>COD toàn quốc</b></div><div><span>Google Maps</span><b>5.0 ★</b></div></div>
<div class="two" style="margin:20px 16px 0"><a class="btn" href="/chinh-mau">Chỉnh màu miễn phí</a><a class="btn line" href="/thu-vien">Xem thư viện ↗</a></div>
</section>
<section class="sec" style="padding-top:30px"><div class="lbl"><span>Kinh nghiệm máy ảnh</span><a href="/bai-viet">Tất cả ›</a></div>""" + ''.join(f'<a class="box art-link" href="/bai-viet/{a["slug"]}" style="font-weight:700;line-height:1.35">{E(a["title"])} ›</a>' for a in _ARTS[:3]) + f"""</section>
{TUVAN_BOX}
<section class="sec" style="padding-bottom:20px"><button class="btn line" data-install style="width:100%">Thêm A Chề Camera ra màn hình điện thoại</button></section>
"""
HOMEJS = '<script src="/assets/firebase-config.js?v=' + VER('firebase-config.js') + '"></script><script type="module" src="/assets/home-gallery.js?v=' + VER('home-gallery.js') + '"></script>'
_prods = json.dumps([dict(slug=p['slug'], name=p['name'], cond=p['cond'], price=p['price'], v=p['v'], kind=p['kind'], img=p['img'], bg=(edge(p['img']) if p['kind'] in FITKINDS else None), **({'sold': 1} if p['sold'] else {})) for p in P + SOLD], ensure_ascii=False).replace('<', '\\u003c')
PJS = f'<script>window.PRODUCTS={_prods};</script>'
_bodymin = min([s['web'] for s in json.load(open(T('tools', 'slr.json'))) if s['kind'] == 'Body' and not s.get('sold')] or [0])
home = '<div class="monly">' + home + '</div><div class="donly">' + catalog('<div class="h1" role="heading" aria-level="1">Máy ảnh Canon cũ, ảnh thật từng chiếc</div>', '') + f"""
<section class="dfilm"><div><div><h2>{SLR_LEFT} máy film SLR đang có tại shop</h2><p>{f"Body lẻ từ {fmt(_bodymin)}. " if _bodymin else ""}Có bộ máy kèm lens Canon, Minolta, Nikon, Pentax. Bao test 14 ngày.</p><a class="btn" href="/may-film">Xem máy film</a></div>
<div class="im"><img src="/assets/cut/ckiss.webp" alt="Máy film Canon EOS Kiss" loading="lazy"><img src="/assets/cut/ceos5.webp" alt="Máy film Canon EOS 5" loading="lazy"><img src="/assets/cut/c100qd.webp" alt="Máy film Canon EOS 100 QD" loading="lazy"></div></div></section>
<section class="dgal"><div class="im">""" + ''.join(f'<a href="/thu-vien"><img src="/assets/mau/{g}.jpg" alt="Ảnh mẫu chỉnh màu bằng web A Chề" loading="lazy"><span>{"Ảnh mẫu · Nguồn: Pinterest" if int(g[1:]) % 2 else "Ảnh mẫu"}</span></a>' for g in ('g1', 'g2', 'g3')) + """</div><div><h2>Khách chỉnh màu, khoe tại đây</h2><p>Công cụ chỉnh màu miễn phí ngay trên web. Chỉnh xong bạn khoe ảnh vào thư viện.</p><a class="btn" href="/chinh-mau">Chỉnh màu miễn phí</a></div></section>
<section class="dart"><h2>Kinh nghiệm máy ảnh</h2><ul>""" + ''.join(f'<li><a href="/bai-viet/{a["slug"]}">{E(a["title"])}<span aria-hidden="true">›</span></a></li>' for a in _ARTS[:6]) + '</ul></section></div>'
write('/', page('A Chề Camera · Máy ảnh Canon cũ Tân Bình', 'Máy ảnh Canon DSLR cũ chọn kỹ từng chiếc, ảnh thật, bao test 3 ngày, ship COD toàn quốc. 65/12 Trần Văn Dư, Tân Bình, HCM.', '/', 'Chào bạn, mình là A Chề', home, cls='pg-cat pg-hang pg-home', extra_js=PJS + HOMEJS, extra_head=LD({'@type': 'WebSite', '@id': SITE_URL + '/#website', 'name': 'A Chề Camera', 'url': SITE_URL + '/', 'inLanguage': 'vi', 'publisher': {'@id': SITE_URL + '/#store'}}, STORE)))

# ---------- Hàng còn ----------
hang = catalog('<h1>Hàng còn</h1>', '<p class="sub">Ảnh thật từng chiếc tại shop</p>')
write('/hang-con', page('Hàng còn · A Chề Camera', f'{len(P)} máy ảnh, lens, phụ kiện Canon cũ đang có tại A Chề Camera, Tân Bình.', '/hang-con', 'Hàng còn tại shop', hang, cls='pg-cat pg-hang', extra_js=PJS))


# ---------- Mô tả riêng từng sản phẩm (chỉ dùng dữ liệu chắc chắn: thông số hãng, tình trạng, chính sách shop) ----------
def DESCRIBE(p):
    paras = []; art = None
    name = p['name']
    if p['model'] and p['model'] in SPECS:
        sp = SPECS[p['model']]; sensor, video, year = sp[0], sp[5], sp[10].split(' ·')[0]
        v = 'không quay phim' if video.lower().startswith('không') else f'quay phim {video}'
        paras.append(f'Canon {p["model"]} là máy ảnh DSLR Canon ra mắt năm {year}, cảm biến {sensor}, chụp liên tiếp {sp[4]}, {v}.')
        if sensor.startswith('Full-frame'):
            paras.append('Cảm biến full-frame thu sáng tốt, ít noise khi chụp thiếu sáng và dễ xoá phông, hợp chụp chân dung, sự kiện, chụp trong nhà.')
            art = ('fullframe-co-giup-anh-dep-hon', 'Fullframe có giúp ảnh đẹp hơn không?')
        elif sensor.startswith('APS-H'):
            paras.append(f'Máy dòng 1D chuyên nghiệp: lấy nét {sp[3]}, chụp {sp[4]}, hợp chụp thể thao, sự kiện cần tốc độ.')
        else:
            paras.append('Cảm biến crop APS-C (1.6x) giúp máy và lens gọn, giá dễ chịu, lens tele "dài" hơn; hợp người mới, du lịch, chụp hằng ngày.')
        if p['kind'] == 'Combo':
            paras.append(f'Mua combo nhận đủ 8 món: máy, lens {re.sub(r'(?i)^lens\s+', '', p["lens"]) if p["lens"] else "kèm theo"}, pin, sạc, thẻ nhớ, đầu đọc thẻ, dây đeo và túi máy.')
    elif p['kind'] == 'Lens':
        ls = LENS_SPECS.get(name.strip().lower())
        n = name.lower()
        m = re.search(r'(\d{2,3})\s*-\s*(\d{2,3})', n); f1 = re.search(r'\b(\d{2,3})\s*(?:mm)?\s*f\s*(\d(?:\.\d)?)', n) or re.search(r'\b(\d{2,3})art', n)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if b >= 135: paras.append(f'Lens zoom tele {a}-{b}mm: chụp được chủ thể ở xa, hợp chụp thể thao, sự kiện, chân dung nén hậu cảnh.')
            elif a <= 24: paras.append(f'Lens zoom {a}-{b}mm, dải tiêu cự từ góc rộng tới chân dung, hợp đi du lịch, chụp phong cảnh và chụp hằng ngày.')
            else: paras.append(f'Lens zoom {a}-{b}mm, dải tiêu cự đa dụng, hợp chụp hằng ngày, chân dung, sự kiện.')
        elif f1:
            ap = float(f1.group(2)) if f1.lastindex and f1.lastindex >= 2 else None
            if ap is not None and ap <= 2:
                paras.append(f'Lens fix (một tiêu cự) {f1.group(1)}mm khẩu f/{f1.group(2)}: khẩu độ lớn giúp xoá phông đẹp và chụp thiếu sáng tốt, hợp chụp chân dung.')
            else:
                paras.append(f'Lens fix (một tiêu cự) {f1.group(1)}mm.')
        if ls:
            bits = [f'dùng cho {ls[1].lower()}' if ls[1] else '', f'chống rung: {ls[2].lower()}' if ls[2] else '', f'filter {ls[5]}' if ls[5] else '', f'nặng {ls[6]}' if ls[6] else '']
            paras.append(f'{ls[0]}: ' + ', '.join(x for x in bits if x) + '.')
        art = ('lens-va-body-cai-nao-quan-trong-hon', 'Lens và body, cái nào quan trọng hơn?')
    if p['model'] and p['model'] in SPECS:
        sp = SPECS[p['model']]
        paras.append(f'Điểm chính của Canon {p["model"]}: lấy nét {sp[3]}, màn hình {sp[6]}, dùng thẻ {sp[7]}, pin {sp[8]}, thân máy nặng {sp[9].lower()}.')
        same = [q for q in P if q['model'] == p['model'] and q['kind'] == p['kind'] and q['v']]
        if len(same) > 1 and not p['sold']:
            lo, hi = min(q['v'] for q in same), max(q['v'] for q in same)
            kind_txt = 'combo ' if p['kind'] == 'Combo' else 'body '
            rng = f'giá từ {fmt(lo)} đến {fmt(hi)} tuỳ tình trạng' if lo != hi else f'cùng giá {fmt(lo)}'
            paras.append(f'Hiện shop có {len(same)} chiếc {kind_txt}Canon {p["model"]}, {rng}. Chiếc này giá {p["price"]}; so ảnh và tình trạng từng chiếc ở trang Hàng còn để chọn chiếc hợp túi tiền.')
    paras.append(f'Tình trạng: {p["cond"]}. Ảnh trong trang là ảnh chụp chiếc này tại shop A Chề Camera (65/12 Trần Văn Dư, Tân Bình).')
    if p.get('code') and not p['sold']:
        paras.append(f'Mã hàng: {p["code"]}. Nhắn mã này qua Zalo 033.992.0370 để A Chề kiểm tra đúng chiếc này còn hay đã bán.')
    paras.append('Bao test 3 ngày kể từ ngày nhận, hết bao test được bảo hành thêm 1 tháng. Ship COD toàn quốc, cọc trước 500.000đ.')
    MODEL_ART = {'700D': ('canon-700d-cu-gia-bao-nhieu-co-dang-mua', 'Canon 700D cũ giá bao nhiêu, còn đáng mua không?'),
                 '60D': ('canon-60d-co-dang-mua-khong', 'Canon 60D có đáng mua không?'),
                 '70D': ('canon-70d-co-dang-mua-khong', 'Canon 70D có đáng mua không?'),
                 '5D Mark II': ('canon-5d-mark-ii-cu-co-dang-mua', 'Canon 5D Mark II cũ có đáng mua không?'),
                 '7D': ('canon-7d-cu-co-dang-mua-khong', 'Canon 7D cũ có đáng mua không?'),
                 '600D': ('canon-600d-co-dang-mua-khong', 'Canon 600D cũ có đáng mua không?')}
    if p['model'] in MODEL_ART: art = MODEL_ART[p['model']]
    elif p['model'] and not art: art = ('canon-d-map-cac-dong-may-anh-canon-dslr', 'Canon D Map: các dòng máy ảnh Canon DSLR')
    if not art: art = ('can-test-gi-khi-mua-may-anh-cu', 'Cách test máy ảnh cũ trước khi mua')
    return paras, art

def ptitle(p):
    short = (p['cond'] or '').split(',')[0].strip()
    base = f'{p["name"]} cũ'
    t = f'{base}, {short.lower()} · {p["price"]}' if short and len(f'{base}, {short} · {p["price"]}') <= 44 else f'{base} · {p["price"]}'
    if sum(1 for q in P if q['name'] == p['name'] and q['cond'] == p['cond']) > 1 and p.get('code'):
        t += f' · mã {p["code"]}'
    return t + ' · A Chề Camera'

# ---------- Từng sản phẩm ----------
for p in P + SOLD:
    imgs = p['imgs'][:8]
    thumbs = ''.join(f'<button type="button" data-id="{i}" aria-pressed="{str(k == 0).lower()}" aria-label="Ảnh {k + 1}"><img loading="lazy" src="{IMG(i, 300)}" data-id="{i}" data-w="300" onerror="acheImgFallback(this)" alt="{E(p['name'])}, ảnh {k + 1}"></button>' for k, i in enumerate(imgs))
    tags = [t.strip() for t in re.split(r',', p['cond']) if t.strip()][:3] + ['Đã bán' if p['sold'] else 'Có sẵn tại shop']
    spec = ''
    if p['model'] and p['model'] in SPECS:
        rows = ''.join(f'<dt>{a}</dt><dd>{E(b)}</dd>' for a, b in zip(F, SPECS[p['model']]))
        lensline = f'<p class="note" style="margin:10px 0 0">Lens kèm: <b style="color:var(--ink)">{E(p["lens"])}</b></p>' if p['lens'] else ''
        spec = f'<section class="sec"><div class="box"><h2 style="margin-bottom:10px">Thông số Canon {p["model"]}</h2><dl class="spec" style="margin:0">{rows}</dl>{lensline}<p class="note" style="margin:12px 0 0">Thông số theo hãng Canon. Lens bán kèm chỉ ghi tên.</p></div></section>'
    ls = LENS_SPECS.get(p['name'].strip().lower()) if p['kind'] == 'Lens' else None
    if ls:
        rows = ''.join(f'<dt>{a}</dt><dd>{E(b)}</dd>' for a, b in zip(LF, ls) if b)
        spec = f'<section class="sec"><div class="box"><h2 style="margin-bottom:10px">Thông số lens</h2><dl class="spec" style="margin:0">{rows}</dl><p class="note" style="margin:12px 0 0">Thông số theo hãng sản xuất.</p></div></section>'
    note = f'<p class="box" style="margin:12px 0 0;font-size:14px">{E(p["note"])}</p>' if p['note'] else ''
    cmp_html = ''
    def _cmp(p, pool, key, specs, rows, what, extra=None, ak=None, short=None):
        _oth = [q for q in pool if q is not p]
        if not _oth: return ''
        _it = lambda q: dict(slug=q['slug'], name=q['name'], short=short(q), cond=q['cond'], price=q['price'], key=key(q), ak=ak(q), img=q['img'])
        _d = dict(cur=_it(p), items=[_it(q) for q in _oth], rows=rows, specs={key(q): specs(q) for q in [p] + _oth}, what=what)
        _d.update(extra or {})
        _cd = json.dumps(_d, ensure_ascii=False).replace('<', '\\u003c')
        return f'<section class="sec" id="cmp" style="padding-top:12px"><button type="button" class="btn line cmp-btn" data-open aria-expanded="false">So sánh với {what} khác</button><div class="cmp-panel" hidden><select class="cmp-s1" aria-label="Chọn {what} để so sánh"></select><button type="button" class="cmp-add" data-add>+ Thêm {what} thứ 3 để so sánh (tối đa 3)</button><select class="cmp-s2" aria-label="Chọn {what} thứ 3" hidden></select><div class="cmp-out"></div><p class="cmp-note">Ô nền xám là chỗ các {what} khác nhau. {'Thông số theo hãng Canon.' if what == 'máy' else 'Chỉ ghi thông tin có trong tên lens; chỗ có dấu — là chưa có thông tin chắc chắn.'}</p></div><script type="application/json" id="cmp-data">{_cd}</script></section>'
    _BR = [['Megapixel', 0, 'mp'], ['Cảm biến', 0], ['ISO (độ nhạy sáng)', 2], ['Lấy nét', 3], ['Chụp liên tiếp', 4], ['Quay phim', 5], ['Màn hình', 6], ['Thẻ nhớ', 7], ['Trọng lượng', 9], ['Ra mắt', 10]]
    _LR = [['Tên đầy đủ', 0], ['Dùng cho', 1], ['Chống rung', 2], ['Motor lấy nét', 3], ['Lấy nét gần nhất', 4], ['Filter', 5], ['Trọng lượng', 6], ['Ra mắt', 7]]
    if p['kind'] in ('Máy', 'Combo') and p['model'] in SPECS:
        _pool = [q for q in P if q['kind'] in ('Máy', 'Combo') and q['model'] in SPECS]
        _pool.sort(key=lambda q: (q['model'] == p['model'], ORDER.index(q['model'])))
        cmp_html = _cmp(p, _pool, lambda q: q['model'], lambda q: SPECS[q['model']], _BR, 'máy', extra=body_payload(p['model'], {q['model'] for q in _pool}), ak=lambda q: q['model'], short=lambda q: q['name'].replace('Canon ', ''))
    elif p['kind'] == 'Lens':
        # Chỉ rút từ chính tên lens (chắc chắn); không bịa thông số
        def _lsp(q):
            n = q['name']
            brand = 'Canon' if 'Canon' in n else 'Sigma' if 'Sigma' in n else 'Tamron' if 'Tamron' in n else None
            fl = re.search(r'(\d+(?:-\d+)?)\s*mm', n)
            ap = re.search(r'f/([\d.]+(?:-[\d.]+)?)', n)
            mount = 'EF-S (chỉ máy crop APS-C)' if 'EF-S' in n else ('EF (full-frame và crop)' if re.search(r'\bEF\b', n) else None)
            stab = 'Có (IS)' if re.search(r'\bIS\b', n) else 'Có (VC)' if re.search(r'\bVC\b', n) else 'Có (OS)' if re.search(r'\bOS\b', n) else None
            mot = 'USM' if 'USM' in n else 'HSM' if 'HSM' in n else None
            return [brand, (fl.group(1) + ' mm') if fl else None, ('f/' + ap.group(1)) if ap else None, mount, stab, mot]
        _LN = [['Hãng', 0], ['Tiêu cự', 1], ['Khẩu độ', 2], ['Ngàm', 3], ['Chống rung', 4], ['Motor lấy nét (USM/HSM)', 5]]
        _pool = [q for q in P if q['kind'] == 'Lens']
        cmp_html = _cmp(p, _pool, lambda q: q['slug'], _lsp, _LN, 'lens', extra=lens_payload({q['name'] for q in _pool}), ak=lambda q: q['name'].strip().lower(), short=lambda q: re.sub(r'^Lens\s+', '', q['name']).replace('Canon ', ''))
    dparas, dart = DESCRIBE(p)
    dhtml = '<section class="sec art"><h2 style="margin:0 0 8px">Giới thiệu</h2>' + ''.join(f'<p>{E(x)}</p>' for x in dparas) + f'<p>Đọc thêm: <a href="/bai-viet/{dart[0]}">{E(dart[1])}</a></p>' + ('' if dart[0] == 'can-test-gi-khi-mua-may-anh-cu' else '<p>Trước khi mua đồ cũ: <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ</a></p>') + '</section>'
    rel = ([q for q in P if q['model'] and q['model'] == p['model'] and q is not p] + [q for q in P if q['kind'] == p['kind'] and q is not p and not (q['model'] and q['model'] == p['model'])])[:4]
    BUY = (f'<section class="sec" style="padding-top:14px"><div class="box" style="text-align:center"><b style="font-size:17px">Món này đã bán</b><p style="margin:6px 0 10px;font-size:14px">Nhắn shop để tìm món tương tự nhé.</p><div class="two"><a class="btn zalo" href="{ZALO}">{ZSVG}Hỏi qua Zalo</a><a class="btn line" href="/hang-con">Xem hàng còn</a></div></div></section>' if p['sold'] else f'<section class="sec two" style="padding-top:14px"><a class="btn zalo" href="{ZALO}">{ZSVG}Đặt hàng qua Zalo</a><a class="btn fb" href="{FB}">{FSVG}Đặt hàng qua Facebook</a></section>')
    body = f'''
<div class="pad sp-b"><a class="back" href="/hang-con">‹ Quay lại hàng còn</a></div>
<section class="pad sp-g">
<div class="zoom" id="zoom"><img src="{IMG(p['img'], 2000)}" data-id="{p['img']}" data-w="2000" onerror="acheImgFallback(this)" alt="{E(p['name'])} chụp tại shop A Chề">{'<span class="sold-tag">ĐÃ BÁN</span>' if p['sold'] else ''}<span class="hint">Rà chuột hoặc chạm để soi</span></div>
<div class="thumbs">{thumbs}</div>
</section>
<section class="sec" style="display:flex;flex-direction:column;gap:6px;padding-top:16px">
<span class="card" style="all:unset;font-size:12px;font-weight:700;color:var(--acct)">{E(p['kind'])}</span>
<h1 style="margin:0">{E(p['name'])}</h1>
<b style="font-size:28px">{p['price']}</b>
<div class="tags">{''.join(f'<span>{E(t)}</span>' for t in tags)}</div>{note}
</section>
{BUY}
{cmp_html}
{dhtml}
<section class="sec" style="padding-top:12px"><a href="/chinh-sach" style="display:flex;flex-direction:column;gap:8px;padding:12px 14px;border-radius:14px;background:var(--surf);border:1px solid var(--acc);color:var(--ink);text-decoration:none">
<span style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;text-align:center;font-size:12px;color:var(--mut)"><span><b style="display:block;font-size:15px;color:var(--ink)">Bao test 3 ngày</b>từ ngày nhận</span><span><b style="display:block;font-size:15px;color:var(--ink)">BH +1 tháng</b>sau bao test</span><span><b style="display:block;font-size:15px;color:var(--ink)">Ship COD</b>cọc 500.000đ</span></span>
<span style="font-size:13px;color:var(--acct);text-align:center">Xem đầy đủ chính sách ›</span></a></section>
{spec}
<section class="sec sp-rel" style="padding-bottom:20px"><div class="row"><h2>Món tương tự</h2><a href="/hang-con">Tất cả</a></div><div class="grid">{''.join(card(q) for q in rel)}</div></section>
'''
    purl = f"{SITE_URL}/san-pham/{p['slug']}"
    pdesc = ('Đã bán. ' if p['sold'] else '') + f'{p["name"]} cũ, {p["cond"]}, giá {p["price"]}' + (f', mã {p["code"]}' if p.get('code') else '') + '. Ảnh thật tại shop A Chề Camera Tân Bình, bao test 3 ngày, ship COD toàn quốc.'
    prod = {'@type': 'Product', '@id': purl + '#product', 'name': p['name'], 'url': purl, 'sku': p['slug'],
            'image': [ABS(IMG(i, 1200)) for i in imgs[:3]], 'description': ' '.join(dparas), 'category': p['kind'],
            'offers': {'@type': 'Offer', 'url': purl, 'price': p['v'], 'priceCurrency': 'VND',
                       'availability': 'https://schema.org/SoldOut' if p['sold'] else 'https://schema.org/InStock', 'itemCondition': 'https://schema.org/UsedCondition',
                       'seller': {'@id': SITE_URL + '/#store'}}}
    if BRAND(p['name']): prod['brand'] = {'@type': 'Brand', 'name': BRAND(p['name'])}
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE_URL + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Hàng còn', 'item': SITE_URL + '/hang-con'},
        {'@type': 'ListItem', 'position': 3, 'name': p['name'], 'item': purl}]}
    write(f'/san-pham/{p["slug"]}', page(ptitle(p), pdesc, '/hang-con', 'Hàng còn', body, cls='pg-sp',
          extra_head=LD(prod, crumbs, STORE), ogimg=ABS(IMG(p['img'], 1200)),
          extra_js=(f'<script src="/assets/compare.js?v={VER("compare.js")}" defer></script>' if cmp_html else '')))

# ---------- Bài viết (SEO) ----------
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import ARTICLES
def _match(kws, n):
    out = []
    for kw in kws:
        exact = [q for q in P if q['name'].lower() == kw and q not in out]
        if exact: out.append(exact[0])
        else:
            for q in P:
                if kw in q['name'].lower() and q not in out: out.append(q); break
        if len(out) >= n: break
    return out
def _vndate(d):
    y, m, dd = d.split('-'); return f'{int(dd)}/{int(m)}/{y}'
def _gia(m):
    model, kind = m.group(1), ('Combo' if m.group(2) == 'COMBO' else 'Máy')
    vs = [q['v'] for q in P if q['model'] == model and q['kind'] == kind and q['v']]
    if not vs: return 'đang tạm hết hàng, nhắn Zalo để A Chề báo khi có máy'
    lo, hi = min(vs), max(vs)
    return (f'từ {fmt(lo)} đến {fmt(hi)}' if lo != hi else f'{fmt(lo)}') + f' ({len(vs)} chiếc đang có)'
def _fill(t):
    return re.sub(r'\{\{GIA:([^:}]+):(BODY|COMBO)\}\}', _gia, t)
for a in ARTICLES:
    a['answer'] = _fill(a['answer']); a['body'] = _fill(a['body']); a['faq'] = [(_fill(q), _fill(x)) for q, x in a['faq']]
for a in ARTICLES:
    aurl = f"{SITE_URL}/bai-viet/{a['slug']}"
    hero = _match(a['hero_kw'], 1)
    himg = ABS(IMG(hero[0]['img'], 1200)) if hero else SITE_URL + '/assets/portrait.jpg'
    rel = _match(a['rel_kw'], a.get('rel_n', 4))
    others = [b for b in ARTICLES if b is not a][:3]
    faq_html = ''.join(f'<details class="box art-q"><summary>{E(q)}</summary><p>{E(ans)}</p></details>' for q, ans in a['faq'])
    hero_html = (f'<a href="/san-pham/{hero[0]["slug"]}" class="art-hero"><img src="{IMG(hero[0]["img"], 1200)}" data-id="{hero[0]["img"]}" data-w="1200" onerror="acheImgFallback(this)" alt="{E(hero[0]["name"])} tại A Chề Camera"><span>{E(hero[0]["name"])} · {hero[0]["price"]} ›</span></a>' if hero else '')
    ig_html = f'<p class="note">Bài gốc có hình minh hoạ trên Instagram <a href="{a["ig"]}" rel="noopener">@ache.canonlibrary</a>.</p>' if a.get('ig') else ''
    body = f"""
<div class="pad"><a class="back" href="/bai-viet">‹ Tất cả bài viết</a></div>
<article class="art pad">
<h1>{E(a['title'])}</h1>
<p class="note">A Chề Camera · {_vndate(a['date'])}{' · cập nhật ' + _vndate(a['updated']) if a.get('updated') else ''}</p>
{hero_html}
<div class="box art-ans"><b>Trả lời nhanh</b><p>{a['answer']}</p></div>
{a['body']}
<h2>Hỏi đáp nhanh</h2>
{faq_html}
{ig_html}
</article>
<section class="sec{' two' if TUVAN_ON else ''}"><a class="btn zalo" href="{ZALO}">{ZSVG}Hỏi Zalo A Chề</a>{'<a class="btn line" href="/tu-van">Nhờ chọn máy</a>' if TUVAN_ON else ''}</section>
{'<section class="sec"><div class="row"><h2>Máy, lens liên quan</h2><a href="/hang-con">Tất cả</a></div><div class="grid">' + ''.join(card(q) for q in rel) + '</div></section>' if rel else ''}
<section class="sec" style="padding-bottom:22px"><h2 style="margin-bottom:10px">Bài viết khác</h2>{''.join(f'<a class="box art-link" href="/bai-viet/{b["slug"]}">{E(b["title"])} ›</a>' for b in others)}</section>
"""
    art = {'@type': 'Article', '@id': aurl + '#article', 'headline': a['title'], 'description': a['desc'], 'image': [himg],
           'datePublished': a['date'], 'dateModified': a.get('updated', a['date']), 'inLanguage': 'vi', 'mainEntityOfPage': aurl,
           'author': {'@type': 'Organization', 'name': 'A Chề Camera', 'url': SITE_URL + '/'}, 'publisher': {'@id': SITE_URL + '/#store'}}
    faq = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in a['faq']]}
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE_URL + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Bài viết', 'item': SITE_URL + '/bai-viet'},
        {'@type': 'ListItem', 'position': 3, 'name': a['title'], 'item': aurl}]}
    write(f"/bai-viet/{a['slug']}", page(f"{a['title']} · A Chề Camera", a['desc'], '/bai-viet', 'Bài viết', body,
          extra_head=LD(art, faq, crumbs, STORE), ogimg=himg))
idx = '<section class="pad"><h1>Bài viết</h1><p class="sub" style="font-size:15px">Kinh nghiệm chọn, test và dùng máy ảnh Canon từ A Chề Camera.</p></section><section class="sec" style="display:flex;flex-direction:column;gap:10px;padding-bottom:22px">' + ''.join(
    f'<a class="box art-link" href="/bai-viet/{a["slug"]}"><b>{E(a["title"])}</b><span class="note">{E(a["desc"])}</span></a>' for a in ARTICLES) + '</section>'
write('/bai-viet', page('Bài viết · Kinh nghiệm máy ảnh Canon · A Chề Camera', 'Kinh nghiệm chọn máy ảnh Canon cũ, test máy, lens hay body, fullframe hay crop. Viết bởi A Chề Camera, Tân Bình.', '/bai-viet', 'Bài viết', idx,
      extra_head=LD({'@type': 'CollectionPage', 'name': 'Bài viết A Chề Camera', 'url': SITE_URL + '/bai-viet', 'hasPart': [{'@type': 'Article', 'headline': a['title'], 'url': f"{SITE_URL}/bai-viet/{a['slug']}"} for a in ARTICLES]})))

# ---------- Tư vấn ----------
goals = ['Chân dung', 'Du lịch', 'Sản phẩm, bán hàng', 'Quay vlog', 'Sự kiện, tiệc', 'Học chụp ảnh']
tuvan = f'''
<section class="pad"><h1>Nhờ A Chề chọn máy</h1><p class="sub" style="font-size:15px">Điền 4 ô, A Chề nhắn Zalo cho bạn trong ngày.</p></section>
<form id="lead" class="sec" style="display:flex;flex-direction:column;gap:14px" novalidate>
<label class="f">1. Số điện thoại Zalo<input name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="Ví dụ: 0901 234 567" required></label>
<label class="f">2. Máy bạn đã từng dùng<input name="used" type="text" maxlength="200" placeholder="Chưa có / điện thoại / Canon 1100D…"></label>
<label class="f">3. Máy bạn muốn mua sắp tới<input name="want" type="text" maxlength="200" placeholder="Ví dụ: 60D, 6D, chưa biết chọn gì…"></label>
<div class="f">4. Nhu cầu chụp của bạn<div class="chips" role="group" aria-label="Chọn nhanh nhu cầu">{''.join(f'<button type="button" class="pick" aria-pressed="false">{g}</button>' for g in goals)}</div>
<input name="other" type="text" maxlength="200" aria-label="Nhu cầu khác" placeholder="Khác, ghi thêm nếu muốn…"></div>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn" type="submit" style="min-height:54px;font-size:17px">Gửi cho A Chề</button>
<p id="leadMsg" class="note" role="status" style="text-align:center;margin:0"></p>
<p class="note" style="text-align:center;margin:0">Thông tin chỉ dùng để A Chề liên hệ tư vấn.</p>
</form>
<div id="leadOk" class="sec" hidden><div class="box" style="text-align:center;display:flex;flex-direction:column;align-items:center;gap:10px;padding:26px 18px">
<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="var(--acc)" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M7.5 12.5l3 3 6-6.5"/></svg>
<h2>Đã gửi cho A Chề!</h2><p class="sub" style="font-size:15px">A Chề sẽ nhắn Zalo cho bạn sớm.</p><a class="btn" href="/hang-con">Xem hàng còn</a></div></div>
<div style="height:20px"></div>
'''
if not TUVAN_ON:
    tuvan = f'''
<section class="pad"><h1>Hỏi A Chề qua Zalo</h1><p class="sub" style="font-size:15px">Hiện A Chề tạm ngưng nhận tư vấn qua form trên web. Bạn cần hỏi máy nào, nhắn thẳng Zalo cho A Chề, hoặc ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử.</p></section>
<section class="sec" style="display:flex;flex-direction:column;gap:10px;padding-bottom:22px"><a class="btn zalo" href="{ZALO}">{ZSVG}Nhắn Zalo A Chề</a><a class="btn line" href="/hang-con">Xem hàng còn</a></section>
'''
write('/tu-van', page('Tư vấn chọn máy · A Chề Camera', 'Để lại số Zalo và nhu cầu chụp, A Chề tư vấn máy ảnh Canon hợp túi tiền.', '/tu-van', 'Tư vấn chọn máy', tuvan))

# ---------- Xem bộ máy + lens (mở từ khung chat) ----------
xembo = '<div class="pad" style="display:flex;justify-content:space-between;align-items:center;gap:12px"><a class="back" href="/hang-con">‹ Hàng còn</a><button type="button" class="chip" data-chat style="border:1px solid #1b1b1b">Coi bộ khác</button></div><div class="xb" id="xem-bo"><div class="hd"><h1>Đang mở bộ máy…</h1></div></div>'
write('/xem-bo', page('Xem bộ máy và lens · A Chề Camera', 'Coi từng cây máy, từng cây lens trong bộ, chọn cây hợp túi tiền và hỏi mua qua Zalo.', '/hang-con', 'Xem bộ', xembo, cls='pg-bo', extra_head='<meta name="robots" content="noindex">'))

# ---------- Liên hệ + giới thiệu ----------
lienhe = f'''
<section class="pad" style="display:flex;flex-direction:column;gap:10px">
<img src="/assets/portrait.jpg" alt="A Chề cầm máy Canon" style="width:100%;height:230px;object-fit:cover;object-position:50% 25%;border-radius:18px">
<h1 style="margin:4px 0 0">A Chề Camera, mở cửa từ tháng 6/2024</h1>
<p style="margin:0;color:var(--soft)">Tiệm máy ảnh Canon DSLR cũ ở Tân Bình. Mỗi máy đều được A Chề chụp ảnh thật, test kỹ và nói thật tình trạng.</p>
</section>
<section class="sec" style="display:flex;flex-direction:column;gap:8px"><b style="font-size:15px">A Chề Camera trên mạng</b>
<div class="tiles">
<a class="tile" href="{MAPS}"><b>5.0★</b><span>46 đánh giá Google Maps</span></a>
<a class="tile hl" href="{FB}"><b>3,2K</b><span>theo dõi Facebook</span></a>
<a class="tile" href="https://www.tiktok.com/@achecamera"><b>2,3K</b><span>theo dõi TikTok</span></a>
<a class="tile" href="{GROUP}"><b>10K+</b><span>thành viên group cho thuê máy</span></a>
<a class="tile" href="https://www.instagram.com/ache.canonlibrary/"><b style="font-size:17px">Thư viện Canon</b><span>thương hiệu trên Instagram</span></a>
<a class="tile" href="https://www.tiktok.com/@achecamera"><b style="font-size:17px">19h–21h</b><span>live TikTok mỗi tối</span></a>
</div></section>
<section class="sec" style="display:flex;flex-direction:column;gap:8px"><b style="font-size:15px">Ngoài máy ảnh, A Chề còn mê chơi game</b>
<p style="margin:0;font-size:14px;color:var(--soft)">Tối nào rảnh là A Chề live game, ghé chơi cùng cho vui nha.</p>
<div class="two">
<a class="box" href="https://www.tiktok.com/@achemechoi" style="display:flex;flex-direction:column;gap:4px;color:var(--ink);text-decoration:none"><span style="font-size:12px;font-weight:700;color:#ff6b6b">● Live game tối</span><b>TikTok</b><span style="font-size:13px;color:var(--acct)">@achemechoi ›</span></a>
<a class="box" href="https://www.youtube.com/@AChemechoi" style="display:flex;flex-direction:column;gap:4px;color:var(--ink);text-decoration:none"><span style="font-size:12px;font-weight:700;color:#ff6b6b">● Live game tối</span><b>YouTube</b><span style="font-size:13px;color:var(--acct)">@AChemechoi ›</span></a>
</div><span class="note">Hay chơi: Liên Minh Huyền Thoại, FC Online</span></section>
<section class="sec" style="display:flex;flex-direction:column;gap:8px"><h2>Liên hệ A Chề</h2>
<div class="two"><a class="btn zalo" href="{ZALO}">{ZSVG}Zalo</a><a class="btn fb" href="{FB}">{FSVG}Facebook</a></div>
<a class="box" href="{MAPS}" style="display:grid;grid-template-columns:52px minmax(0,1fr);gap:12px;align-items:center;color:var(--ink);text-decoration:none">
<span style="width:52px;height:52px;border-radius:12px;background:var(--chip);display:flex;align-items:center;justify-content:center"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="var(--acc)" stroke-width="1.7" aria-hidden="true"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/></svg></span>
<span style="display:flex;flex-direction:column"><b>65/12 Trần Văn Dư, P.13, Tân Bình, HCM</b><span style="font-size:13px">Mở cửa cả ngày, 24/7</span><span style="font-size:13px;color:var(--acct)">Mở Google Maps chỉ đường ›</span></span></a>
<div class="box" style="font-size:14px">Điện thoại / Zalo: <a href="tel:0339920370" style="color:var(--ink);font-weight:700">033.992.0370</a></div>
<a class="btn" href="/chinh-sach" style="justify-content:space-between;min-height:56px"><span>Chính sách mua hàng, bảo hành, ship COD</span><span style="font-size:20px">›</span></a>
<button class="btn line" data-install>Thêm A Chề Camera ra màn hình điện thoại</button>
</section><div style="height:20px"></div>
{ART_SEC}
'''
write('/lien-he', page('Liên hệ · A Chề Camera', 'A Chề Camera mở cửa từ 6/2024 tại 65/12 Trần Văn Dư, Tân Bình, HCM. Zalo 033.992.0370.', '/lien-he', 'Giới thiệu và liên hệ', lienhe, extra_head=LD(STORE)))

# ---------- Chính sách ----------
def pol(icon, title, inner):
    return f'<div class="pol"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></span><div style="display:flex;flex-direction:column;gap:6px"><b style="font-size:16px">{title}</b>{inner}</div></div>'
combo = ['Máy ảnh', '1 ống kính (lens)', '1 pin', '1 sạc', '1 thẻ nhớ', '1 đầu đọc thẻ để lấy ảnh ra điện thoại', '1 dây đeo', '1 túi máy ảnh']
chinhsach = f'''
<div class="pad"><a class="back" href="/lien-he">‹ Quay lại Liên hệ</a></div>
<section class="pad" style="display:flex;flex-direction:column;gap:10px"><h1 style="margin:0">Mua máy ở A Chề, bạn được gì</h1>
<div class="tiles"><div class="tile hl"><b>3 ngày</b><span>bao test</span></div><div class="tile"><b>+1 tháng</b><span>bảo hành</span></div><div class="tile"><b>COD</b><span>ship toàn quốc</span></div></div></section>
<section class="sec" style="display:flex;flex-direction:column;gap:10px">
{pol('<path d="M4 8l8-4 8 4v9l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v9"/>', 'Mua combo máy + lens, nhận đủ 8 món', '<div class="tags">' + ''.join(f'<span>{c}</span>' for c in combo) + '</div>')}
{pol('<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', 'Máy ảnh số DSLR: bao test 3 ngày, bảo hành thêm 1 tháng', '<p>Bao test 3 ngày kể từ ngày bạn nhận máy. Hết 3 ngày, máy được bảo hành thêm 1 tháng nữa.</p>')}
{pol('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>', 'Máy ảnh film SLR (mọi hãng, kể cả Canon): bao test 14 ngày', '<p>Máy film bao test 14 ngày kể từ ngày nhận máy, không kèm pin và film. Máy film không áp dụng bảo hành thêm 1 tháng. <a href="/may-film">Xem máy film</a></p>')}
{pol('<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>', 'Ship COD toàn quốc', '<ul><li>Mọi đơn ship cần cọc trước 500.000đ thì shop mới lên đơn.</li><li>Phần còn lại trả khi nhận hàng (COD).</li></ul>')}
{pol('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>', 'Kiểm tra khi nhận hàng', '<ul><li>Mở hàng kiểm tra ngay với shipper xem có bể vỡ gì không.</li><li>Nếu bể vỡ: trả lại luôn cho shipper. A Chề tự làm việc và đòi đền bù với đơn vị vận chuyển.</li><li>Nếu hàng bình thường: cứ nhận, bạn vẫn được bao test 3 ngày như trên.</li></ul>')}
{pol('<path d="M4 5h16v11H9l-5 4z"/>', 'Hướng dẫn đầy đủ, hỏi gì cũng được', '<ul><li>Được hướng dẫn cách dùng máy đầy đủ.</li><li>Không biết gì cứ nhắn Zalo cho A Chề để hỏi.</li><li>Được dùng miễn phí web chỉnh màu ảnh của shop.</li></ul>')}
</section>
<section class="sec two" style="padding-bottom:20px"><a class="btn zalo" href="{ZALO}">{ZSVG}Hỏi qua Zalo</a><a class="btn line" href="/chinh-mau">Web chỉnh màu</a></section>
'''
write('/chinh-sach', page('Chính sách mua hàng · A Chề Camera', 'Bao test 3 ngày, bảo hành thêm 1 tháng, ship COD toàn quốc (cọc 500.000đ), combo kèm đủ 8 món.', '/lien-he', 'Chính sách mua hàng', chinhsach, extra_head=LD({'@type': 'FAQPage', 'mainEntity': [
 {'@type': 'Question', 'name': 'Mua combo máy ảnh ở A Chề Camera được những gì?', 'acceptedAnswer': {'@type': 'Answer', 'text': 'Combo máy + lens gồm đủ 8 món: máy ảnh, 1 ống kính, 1 pin, 1 sạc, 1 thẻ nhớ, 1 đầu đọc thẻ, 1 dây đeo và 1 túi máy ảnh.'}},
 {'@type': 'Question', 'name': 'A Chề Camera bao test và bảo hành bao lâu?', 'acceptedAnswer': {'@type': 'Answer', 'text': 'Bao test 3 ngày kể từ ngày nhận máy. Hết 3 ngày, máy được bảo hành thêm 1 tháng.'}},
 {'@type': 'Question', 'name': 'A Chề Camera có ship COD toàn quốc không?', 'acceptedAnswer': {'@type': 'Answer', 'text': 'Có. Mọi đơn ship cần cọc trước 500.000đ thì shop mới lên đơn, phần còn lại trả khi nhận hàng (COD).'}},
 {'@type': 'Question', 'name': 'Nhận hàng bị bể vỡ thì làm sao?', 'acceptedAnswer': {'@type': 'Answer', 'text': 'Mở hàng kiểm tra ngay với shipper. Nếu bể vỡ thì trả lại luôn cho shipper, A Chề tự làm việc và đòi đền bù với đơn vị vận chuyển. Nếu hàng bình thường thì cứ nhận, vẫn được bao test 3 ngày.'}}]}, STORE)))

# ---------- Thư viện ảnh ----------
thuvien_css = '<style>:root{--surf2:#f1f1ee;--acc:#e0475b}.heart{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 4px;border:0;background:none;color:var(--ink);font-weight:700;cursor:pointer}.lnk{border:0;background:none;color:var(--acct);font-weight:600;cursor:pointer;padding:6px 4px;min-height:36px}.gbtn{display:flex;align-items:center;justify-content:center;gap:10px;min-height:48px;border-radius:12px;background:#fff;border:1px solid #dadce0;color:#3c4043;font-weight:600;cursor:pointer}</style><script src="/assets/firebase-config.js?v=' + VER('firebase-config.js') + '"></script>'
gjs = f'<script type="module" src="/assets/gallery.js?v={VER("gallery.js")}"></script>'
seg = lambda a: f'<div class="pad" style="padding-top:12px"><div style="display:grid;grid-template-columns:1fr 1fr;padding:4px;border-radius:999px;background:#fff;border:1px solid var(--line)"><a href="/chinh-mau" style="display:flex;align-items:center;justify-content:center;min-height:40px;border-radius:999px;font-weight:700;font-size:13.5px;text-decoration:none;{"background:#1b1b1b;color:#fff" if a == 0 else "color:var(--ink)"}">Chỉnh màu</a><a href="/thu-vien" style="display:flex;align-items:center;justify-content:center;min-height:40px;border-radius:999px;font-weight:700;font-size:13.5px;text-decoration:none;{"background:#1b1b1b;color:#fff" if a == 1 else "color:var(--ink)"}">Thư viện ảnh</a></div></div>'
SOON = '<section class="sec" id="gSoon" hidden><div class="box" style="background:var(--surf2);border:0;display:flex;flex-direction:column;gap:8px"><b style="font-size:17px">Thư viện ảnh sắp mở</b><p style="margin:0;font-size:14px;color:var(--soft)">Chỉnh màu xong, bạn sẽ khoe được ảnh lên đây. Ai cũng xem và thả tim được. Đăng nhập Google để đăng ảnh và bình luận.</p><a class="btn" href="/chinh-mau" style="align-self:flex-start">Chỉnh màu ảnh ngay</a></div></section>'
thuvien = seg(1) + SOON + '''
<div id="gLive" hidden>
<section class="sec"><div class="box" style="background:var(--surf2);border:0;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center">
<span style="font-size:13px;line-height:1.4">Ai cũng thả tim được. <b>Đăng nhập Google</b> để đăng ảnh và bình luận.</span>
<a class="btn" href="/chinh-mau" style="min-height:40px;padding:0 12px;font-size:13px;background:var(--ink);color:#fff">Khoe ảnh</a></div></section>
<section class="sec" style="display:flex;flex-direction:column;gap:14px"><div id="feed" style="display:flex;flex-direction:column;gap:14px"></div>
<button class="btn line" id="feedMore" hidden>Xem thêm ảnh</button></section></div><div style="height:20px"></div>
'''
write('/thu-vien', page('Thư viện ảnh · A Chề Camera', 'Ảnh khách chỉnh màu bằng app của A Chề Camera. Xem, thả tim, bình luận.', '/chinh-mau', 'Thư viện ảnh của khách', thuvien, extra_head=thuvien_css, extra_js=gjs))
bai = '''<div class="pad"><a class="back" href="/thu-vien">‹ Quay lại Thư viện</a></div>''' + SOON + '''
<div id="gLive" hidden><section class="sec" style="padding-top:4px"><div id="post" style="display:flex;flex-direction:column;gap:6px"><p class="note">Đang tải ảnh…</p></div></section>
<section class="sec" id="binh-luan" style="display:flex;flex-direction:column;gap:12px"><b style="font-size:16px">Bình luận (<span id="cCount">0</span>)</b><div id="cmts" style="display:flex;flex-direction:column;gap:12px"></div>
<div id="cbox" style="display:flex;flex-direction:column;gap:8px"><div id="cAuth"></div>
<form id="cForm" hidden style="display:flex;flex-direction:column;gap:8px"><label class="f">Viết bình luận<textarea id="cText" rows="3" maxlength="500" style="padding:12px 14px" placeholder="Ảnh đẹp quá…"></textarea></label><button class="btn" type="submit">Gửi bình luận</button></form></div></section></div><div style="height:20px"></div>'''
write('/thu-vien/bai', page('Ảnh trong Thư viện · A Chề Camera', 'Ảnh khách chỉnh màu bằng app của A Chề Camera.', '/chinh-mau', 'Thư viện ảnh của khách', bai, extra_head=thuvien_css, extra_js=gjs))
dang = '''<div class="pad"><a class="back" href="/chinh-mau">‹ Quay lại chỉnh màu</a></div>''' + SOON + '''
<div id="gLive" hidden><section class="sec" style="padding-top:4px" id="share">
<h1 style="font-family:'Noto Sans',sans-serif;font-size:26px">Khoe ảnh vừa chỉnh</h1>
<div style="display:grid;grid-template-columns:120px minmax(0,1fr);gap:12px;align-items:center;margin-bottom:14px"><img id="sImg" alt="Ảnh vừa chỉnh" style="width:120px;height:150px;object-fit:cover;border-radius:12px;background:var(--chip)"><div style="display:flex;flex-direction:column;gap:4px"><b id="sTone">Ảnh vừa chỉnh</b><span class="note">Ảnh sẽ hiện trong Thư viện cho mọi người xem, thả tim và bình luận.</span></div></div>
<div id="sAuth"></div>
<form id="sForm" hidden style="display:flex;flex-direction:column;gap:12px;margin-top:12px"><label class="f">Viết vài dòng<textarea id="sCap" rows="3" maxlength="300" style="padding:12px 14px" placeholder="Chụp ở đâu, máy gì…"></textarea></label><button class="btn" type="submit" style="min-height:52px">Đăng lên Thư viện</button></form>
<p class="note" style="margin-top:12px">A Chề có thể ẩn ảnh hoặc bình luận không phù hợp.</p></section></div><div style="height:20px"></div>'''
write('/thu-vien/dang-anh', page('Khoe ảnh lên Thư viện · A Chề Camera', 'Đăng ảnh vừa chỉnh màu lên Thư viện của A Chề Camera.', '/chinh-mau', 'Khoe ảnh lên Thư viện', dang, extra_head=thuvien_css, extra_js=gjs))

# ---------- Chỉnh màu: chèn đường dẫn quay về web chính ----------
src = open(T('tools', 'chinh-mau-src.html')).read()
inject_css = '''<style>
:root[data-pal="6"]{--sw:61px;color-scheme:light;--bg:#f1f1ee;--card:#fff;--ink:#1b1b1b;--mut:#5b5b57;--line:#e4e4df;--chip:#fafaf8;--red:#1b1b1b;--redt:#1b1b1b;--top:#f1f1ee;--topink:#1b1b1b;--topmut:#5b5b57;--onred:#fff}
body{padding-bottom:96px;background:var(--bg)}
.actop{position:sticky;top:0;z-index:35;display:flex;align-items:center;gap:10px;padding:10px 16px;background:rgba(250,250,248,.94);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.actop .av{width:38px;height:38px;border-radius:50%;object-fit:cover;border:1px solid #d8d8d3;flex:none}
.actop .nm{flex:1;font:800 16px/1.1 "Noto Sans",sans-serif;color:var(--ink);text-decoration:none;white-space:nowrap;letter-spacing:-.01em}
.actop .soc{display:flex;gap:6px}
.actop .soc a{width:40px;height:40px;border-radius:50%;background:#fff;border:1px solid #dcdcd7;display:flex;align-items:center;justify-content:center}
.actop .soc svg{width:24px;height:24px}
.hd .brand{display:none!important}
.hd{background:transparent!important;color:var(--ink)!important;padding:14px 0 2px!important;margin:0!important}
.hd h1{font-size:28px;line-height:1.1;letter-spacing:-.02em}
.hd p.addr{color:var(--mut)!important;font-size:13px}.hd .addr a{color:var(--ink)!important}
.stage{background:#fff!important;border:1px solid var(--line);border-radius:22px!important;box-shadow:0 0 0 12px var(--bg)!important}
.cmp .src{position:absolute;right:8px;bottom:8px;z-index:3;padding:2px 8px;border-radius:99px;background:rgba(0,0,0,.45);color:#fff;font:500 10.5px/1.5 "Noto Sans",sans-serif;pointer-events:none}
.cmp .src[hidden]{display:none}
.card{border-radius:22px!important}
.btn{border-radius:999px!important}
.drop{border-radius:22px!important}
.tabs,.os{border-radius:999px!important;background:#fff!important;border:1px solid var(--line)}
.tabs button,.os button{border-radius:999px!important}
.tabs button[aria-selected=true],.os button[aria-selected=true]{background:#1b1b1b!important;color:#fff!important;box-shadow:none!important}
.pr{border-radius:16px!important}.pr canvas{border-radius:12px!important}
.inst button{border-radius:999px!important;border:1px solid #1b1b1b!important}
.inst svg{stroke:#1b1b1b!important}
.acnav{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:50;pointer-events:none}
.acnav div{pointer-events:auto;max-width:536px;margin:0 auto;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#1b1b1b;border-radius:999px;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.acnav a{display:flex;align-items:center;justify-content:center;min-height:44px;border-radius:999px;color:#e8e8e3;font:600 12px "Noto Sans",sans-serif;text-decoration:none;white-space:nowrap}
.acnav a[aria-current=page]{background:#fafaf8;color:#1b1b1b;font-weight:700}
.acnav svg{display:none}
.acd{display:none}
@media (min-width:1000px){.acnav{display:none}.actop{padding:14px max(32px,calc((100vw - 1312px)/2));background:#fff}.actop .nm{font-size:22px}.acd{display:flex;gap:24px;margin-right:20px}.acd a{display:flex;align-items:center;min-height:44px;color:#15181c;font:600 15px "Noto Sans",sans-serif;text-decoration:none;border-bottom:3px solid transparent;border-top:3px solid transparent}.acd a[aria-current=page]{border-bottom-color:#c8321a}.acd a:hover{color:#a5260f}}
.acseg{display:grid;grid-template-columns:1fr 1fr;padding:4px;border-radius:999px;background:#fff;border:1px solid var(--line);margin:12px 0 4px}
.acseg a{display:flex;align-items:center;justify-content:center;min-height:40px;border-radius:999px;font-weight:700;font-size:13.5px;text-decoration:none;color:var(--ink)}
.acseg a[aria-current=page]{background:#1b1b1b;color:#fff}
</style>'''
nav_pink = '<nav class="acnav" aria-label="Thanh điều hướng"><div>' + ''.join(f'<a href="{h}"{" aria-current=page" if h == "/chinh-mau" else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{l}</a>' for h, l, ic in NAV) + '</div></nav>'
src = src.replace('</style></head>', '</style>' + inject_css + '\n<script defer src="/_vercel/insights/script.js"></script></head>', 1)
top_html = f'<header class="actop"><img class="av" src="/assets/avatar.jpg" alt="A Chề cầm máy Canon" width="46" height="46"><a class="nm" href="/">A Chề Camera</a><nav class="acd" aria-label="Menu chính"><a href="/hang-con">Hàng còn</a><a href="/may-film">Máy film</a><a href="/chinh-mau" aria-current="page">Chỉnh màu</a><a href="/bai-viet">Kinh nghiệm</a><a href="/lien-he">Liên hệ</a></nav><div class="soc"><a href="{ZALO}" aria-label="Nhắn Zalo cho A Chề">{ZSVG}</a><a href="{FB}" aria-label="Facebook A Chề">{FSVG}</a></div></header>'
assert '<div class="app" id="app"' in src
src = src.replace('<div class="app" id="app"', top_html + '\n<div class="app" id="app"', 1)
marker = '<section class="stage" id="stage">'
assert marker in src, 'không tìm thấy khung ảnh trong app chỉnh màu'
src = src.replace(marker, '<div class="acseg"><a href="/chinh-mau" aria-current="page">Chỉnh màu</a><a href="/thu-vien">Thư viện ảnh</a></div>\n' + marker, 1)
share_btn = '<button class="btn" id="shareBtn" type="button" style="background:#fff;color:#1b1b1b;border:1px solid #1b1b1b;margin-top:8px">Khoe lên Thư viện ảnh</button>'
key_dl = '<button class="btn" id="dl">Tải ảnh về máy</button>'
assert key_dl in src, 'không thấy nút tải ảnh'
src = src.replace(key_dl, key_dl + share_btn, 1)
share_js = '''
$('#shareBtn').addEventListener('click',()=>{const b=$('#shareBtn');b.disabled=true;b.textContent='Đang chuẩn bị ảnh…';
  try{const id=grab(st.src,1080);apply(makeLUT(st.sS,tgt(),st.s),id.data,id.data);const c=document.createElement('canvas');c.width=id.width;c.height=id.height;c.getContext('2d').putImageData(id,0,0);
    let q=.82,url=c.toDataURL('image/jpeg',q);while(url.length>850000&&q>.4){q-=.1;url=c.toDataURL('image/jpeg',q)}
    const tone=st.mode==='ref'?'Theo ảnh mẫu':PRE[st.pi].n;
    sessionStorage.setItem('ache_share',JSON.stringify({img:url,tone:tone}));location.href='/thu-vien/dang-anh'}
  catch(e){msg('Chưa chuẩn bị được ảnh. Thử ảnh nhỏ hơn nhé.');b.disabled=false;b.textContent='Khoe lên Thư viện ảnh'}});
'''
key_js = "$('#ovX').addEventListener('click',()=>{$('#ov').hidden=true});"
assert key_js in src, 'không thấy mã nút đóng'
src = src.replace(key_js, key_js + share_js, 1)
src = src.replace('</body></html>', nav_pink + '\n</body></html>')
src = src.replace('<link rel="manifest" href="/manifest.json">', '<link rel="manifest" href="/manifest.json">\n<link rel="canonical" href="https://www.achecamera.com/chinh-mau">')
os.makedirs(T('chinh-mau'), exist_ok=True)
open(T('chinh-mau', 'index.html'), 'w').write(src)
PATHS.append(SITE + '/chinh-mau')
exec(open(T('tools', 'slr.py'), encoding='utf-8').read())
open(T('sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc></url>\n' for u in PATHS if not u.endswith('/xem-bo') and (TUVAN_ON or not u.endswith('/tu-van'))) + '</urlset>\n')
open(T('robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: ' + SITE + '/sitemap.xml\n')

json.dump([dict(slug=p['slug'], name=p['name'], kind=p['kind'], cond=p['cond'], price=p['price'], model=p['model'], folder=p['folder'], images=p['imgs']) for p in P], open(T('tools', 'products.json'), 'w'), ensure_ascii=False, indent=1)
print(f'Đã dựng {len(P)} sản phẩm còn hàng, {len(SOLD)} đã bán:', counts)
print('Body không có thông số:', sorted({p['name'] for p in P if p['kind'] in ('Máy', 'Combo') and not p['model']}))
json.dump(EDGE, open(EDGE_FILE, 'w'), ensure_ascii=False, indent=0)

# ---------- Dọn trang sản phẩm đã bán: xoá thư mục cũ, chuyển hướng về /hang-con ----------
import shutil as _sh
_live = {p['slug'] for p in P + SOLD}
_vj = json.load(open(T('vercel.json')))
_red = _vj.setdefault('redirects', [])
_have = {r['source'] for r in _red}
for _d in sorted(os.listdir(T('san-pham'))):
    if _d not in _live and os.path.isdir(T('san-pham', _d)):
        _sh.rmtree(T('san-pham', _d))
        if f'/san-pham/{_d}' not in _have:
            _red.append({'source': f'/san-pham/{_d}', 'destination': '/hang-con', 'permanent': False})
json.dump(_vj, open(T('vercel.json'), 'w'), ensure_ascii=False, indent=2)

# ---------- Thử khung chat bằng hàng vừa dựng: sai luật là báo ngay, đừng đẩy lên web ----------
import subprocess as _sp
if _sh.which('node'):
    _t = _sp.run(['node', T('tools', 'thu_goi_y.js')], capture_output=True, text=True)
    print(_t.stdout.strip() or _t.stderr.strip())
    if _t.returncode: raise SystemExit('KHUNG CHAT GỢI Ý SAI, xem lỗi ở trên và tools/LUAT-GOI-Y.md')
else: print('!! Máy này không có node, chưa thử được khung chat')
