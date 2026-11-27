#!/usr/bin/env python3
"""Dựng web A Chề Camera từ tools/folders.json (danh sách thư mục hàng trong Drive).

Cập nhật hàng: làm mới tools/folders.json rồi chạy `python3 tools/build.py`.
Mỗi thư mục Drive đặt tên theo mẫu: "Tên máy - tình trạng - giá" (vd: "Body 60d - màn đẹp - 4tr").
"""
import json, re, os, html, unicodedata, shutil, hashlib
VER = lambda f: hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', f), 'rb').read()).hexdigest()[:8]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = lambda *p: os.path.join(ROOT, *p)
E = html.escape
ZALO = 'https://zalo.me/0339920370'
FB = 'https://www.facebook.com/tranvanthanh2911'
SITE_URL = 'https://www.achecamera.com'
# Dữ liệu cấu trúc (schema.org) — CHỈ ghi thông tin chắc chắn.
STORE = {
    '@type': 'Store', '@id': SITE_URL + '/#store', 'name': 'A Chề Camera',
    'description': 'Cửa hàng máy ảnh Canon DSLR cũ: ảnh thật, bao test 3 ngày, bảo hành thêm 1 tháng, ship COD toàn quốc.',
    'url': SITE_URL + '/', 'image': SITE_URL + '/assets/portrait.jpg', 'logo': SITE_URL + '/icon-512.png',
    'telephone': '+84339920370', 'foundingDate': '2024-06',
    'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 'opens': '08:00', 'closes': '22:00'}], 'currenciesAccepted': 'VND',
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
IMG = lambda i, w: f'https://lh3.googleusercontent.com/d/{i}=w{w}'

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
 '60D': ['APS-C CMOS 18 MP (crop 1.6x)', 'DIGIC 4', '100 – 6400, mở rộng 12800', '9 điểm chữ thập', '5,3 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch xoay lật, 1,04 triệu điểm', 'SD', 'LP-E6', 'Khoảng 755 g (kèm pin, thẻ)', '2010'],
 '50D': ['APS-C CMOS 15,1 MP (crop 1.6x)', 'DIGIC 4', '100 – 3200, mở rộng 12800', '9 điểm chữ thập', '6,3 ảnh/giây', 'Không quay phim', '3 inch, 920.000 điểm', 'CF', 'BP-511A', 'Khoảng 730 g', '2008'],
 '40D': ['APS-C CMOS 10,1 MP (crop 1.6x)', 'DIGIC III', '100 – 1600, mở rộng 3200', '9 điểm chữ thập', '6,5 ảnh/giây', 'Không quay phim', '3 inch, 230.000 điểm, có Live View', 'CF', 'BP-511A', 'Khoảng 740 g', '2007'],
 '30D': ['APS-C CMOS 8,2 MP (crop 1.6x)', 'DIGIC II', '100 – 1600, mở rộng 3200', '9 điểm', '5 ảnh/giây', 'Không quay phim', '2,5 inch, 230.000 điểm', 'CF', 'BP-511A', 'Khoảng 700 g', '2006'],
 '600D': ['APS-C CMOS 18 MP (crop 1.6x)', 'DIGIC 4', '100 – 6400, mở rộng 12800', '9 điểm', '3,7 ảnh/giây', 'Full HD 1080p 30/25/24 hình/giây', '3 inch xoay lật, 1,04 triệu điểm', 'SD', 'LP-E8', 'Khoảng 570 g', '2011'],
 '500D': ['APS-C CMOS 15,1 MP (crop 1.6x)', 'DIGIC 4', '100 – 3200, mở rộng 12800', '9 điểm', '3,4 ảnh/giây', 'Full HD 1080p 20 hình/giây, HD 720p 30 hình/giây', '3 inch, 920.000 điểm', 'SD', 'LP-E5', 'Khoảng 480 g', '2009'],
 '400D': ['APS-C CMOS 10,1 MP (crop 1.6x)', 'DIGIC II', '100 – 1600', '9 điểm', '3 ảnh/giây', 'Không quay phim', '2,5 inch, 230.000 điểm', 'CF', 'NB-2LH', 'Khoảng 510 g', '2006'],
}
ORDER = ['1D Mark IV', '5D Mark III', '5D Mark II', '7D Mark II', '5D', '6D', '7D', '80D', '60D', '50D', '40D', '30D', '600D', '500D', '400D']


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
                imgs=f['images'], img=f['images'][0] if f['images'] else '', folder=f['folder'])

P = [parse(f) for f in json.load(open(T('tools', 'folders.json')))]
seen = {}
for p in P:
    s = slugify(p['name'] + ' ' + (p['cond'] or ''))[:70].strip('-')
    if s in seen: seen[s] += 1; s += f'-{seen[s]}'
    else: seen[s] = 1
    p['slug'] = s

# ---------- khung trang ----------
ZSVG = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="6" fill="#0068ff"/><text x="12" y="15.5" text-anchor="middle" font-family="Arial, sans-serif" font-size="7.6" font-weight="700" fill="#fff">Zalo</text></svg>'
FSVG = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#1877f2"/><path d="M13.2 19v-6h2l.3-2.4h-2.3V9.2c0-.7.2-1.2 1.2-1.2h1.2V5.9a16 16 0 0 0-1.8-.1c-1.8 0-3 1.1-3 3.1v1.7h-2V13h2v6z" fill="#fff"/></svg>'
NAV = [('/', 'Trang chủ', '<path d="M4 11l8-6 8 6v8H4z"/>'), ('/hang-con', 'Hàng còn', '<path d="M4 8h3l2-2h6l2 2h3v11H4z"/><circle cx="12" cy="13" r="3"/>'),
       ('/chinh-mau', 'Chỉnh màu', '<circle cx="8" cy="9" r="4"/><circle cx="16" cy="9" r="4"/><circle cx="12" cy="15.5" r="4"/>'),
       ('/tu-van', 'Tư vấn', '<path d="M4 5h16v11H9l-5 4z"/>'), ('/lien-he', 'Liên hệ', '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>')]

def nav_html(cur):
    return '<nav class="nav" aria-label="Thanh điều hướng"><div>' + ''.join(
        f'<a href="{h}"{" aria-current=page" if h == cur else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{l}</a>' for h, l, ic in NAV) + '</div></nav>'

def page(title, desc, cur, sub, body, extra_head='', extra_js='', ogimg=SITE_URL + '/assets/portrait.jpg'):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#121110">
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
<link rel="stylesheet" href="/assets/site.css?v={VER('site.css')}">
{extra_head}
</head>
<body>
<div class="wrap">
<header class="top">
<img class="av" src="/assets/avatar.jpg" alt="A Chề cầm máy Canon" width="46" height="46">
<div class="nm"><small>{E(sub)}</small><a href="/">A Chề Camera</a></div>
<div class="soc"><a href="{ZALO}" aria-label="Nhắn Zalo cho A Chề">{ZSVG}</a><a href="{FB}" aria-label="Facebook A Chề">{FSVG}</a></div>
</header>
<main class="main">
{body}
</main>
</div>
{nav_html(cur)}
{INSTALL_SHEET}
{extra_js}
<script src="/assets/site.js?v={VER('site.js')}" defer></script>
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

def card(p, lazy=True):
    return (f'<a class="card" href="/san-pham/{p["slug"]}"><div class="ph"><img{" loading=lazy" if lazy else ""} alt="{E(p["name"])}" src="{IMG(p["img"], 600)}" data-id="{p["img"]}" data-w="600" onerror="acheImgFallback(this)"></div>'
            f'<span class="k">{E(p["kind"])}</span><span class="n">{E(p["name"])}</span><span class="c">{E(p["cond"])}</span><span class="p">{p["price"]}</span></a>')

POLICY_STRIP = '<a class="strip" href="/chinh-sach"><span>Ship COD<span>toàn quốc</span></span><span>Bao test<span>3 ngày</span></span><span>Bảo hành<span>thêm 1 tháng</span></span></a>'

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
import sys as _s0; _s0.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import ARTICLES as _ARTS
ART_SEC = '<section class="sec"><div class="row"><h2>Kinh nghiệm máy ảnh</h2><a href="/bai-viet">Tất cả</a></div>' + ''.join(f'<a class="box art-link" href="/bai-viet/{a["slug"]}">{E(a["title"])} ›</a>' for a in _ARTS[:4]) + '</section>'
feat = next((p for p in P if p['model'] == '60D' and p['kind'] == 'Máy'), P[0])
newest = [p for p in P if p['kind'] != 'Phụ kiện'][:6]
counts = {k: sum(1 for p in P if p['kind'] == k) for k in ['Máy', 'Combo', 'Lens', 'Phụ kiện']}
home = f'''
<div class="pad" style="display:flex;flex-direction:column;gap:12px">
<a class="search" href="/hang-con"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/></svg>Tìm 60D, 5D Mark III, lens 50mm…</a>
<div class="chips"><a class="chip" aria-pressed="true" href="/hang-con">Tất cả {len(P)}</a>''' + ''.join(f'<a class="chip" href="/hang-con?loai={E(k)}">{k} {n}</a>' for k, n in counts.items()) + f'''</div>
</div>
<section class="sec" style="padding-top:16px">
<a href="/san-pham/{feat['slug']}" style="display:grid;grid-template-columns:140px minmax(0,1fr);gap:12px;padding:12px;border-radius:18px;background:linear-gradient(135deg,#2a2520,#1c1a18);border:1px solid #3a342d;color:var(--ink);text-decoration:none">
<img src="{IMG(feat['img'], 600)}" data-id="{feat['img']}" data-w="600" onerror="acheImgFallback(this)" alt="{E(feat['name'])}" style="width:140px;height:140px;object-fit:cover;border-radius:12px;background:#f2f2f2">
<div style="display:flex;flex-direction:column;justify-content:center;gap:4px"><span style="align-self:flex-start;padding:3px 8px;border-radius:6px;background:var(--acc);color:var(--onacc);font-size:11px;font-weight:700">Nổi bật tuần này</span>
<b class="serif" style="font-size:21px;line-height:1.15">{E(feat['name'])}</b><span class="sub">{E(feat['cond'])}</span><b style="font-size:18px">{feat['price']}</b></div></a>
</section>
<section class="sec" style="padding-top:12px">{POLICY_STRIP}</section>
<section class="sec"><div class="row"><h2>Hàng mới về</h2><a href="/hang-con">Tất cả</a></div>
<div class="grid">{''.join(card(p, i > 1) for i, p in enumerate(newest))}</div></section>
<section class="sec"><a href="/chinh-mau" style="position:relative;display:block;height:150px;border-radius:18px;overflow:hidden;color:#fff;text-decoration:none">
<img src="/assets/anh-mau.jpg" alt="Ảnh mẫu chỉnh màu bằng app của A Chề Camera" loading="lazy" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%;filter:sepia(.35) saturate(1.1)">
<span style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,17,16,.9),rgba(18,17,16,.2));padding:16px;display:flex;flex-direction:column;justify-content:center;gap:4px"><b style="font-size:18px">Chỉnh màu ảnh miễn phí</b><span style="font-size:13px;color:#e6dccd">Quà tặng từ A Chề ›</span></span></a></section>
<section class="sec"><a href="/tu-van" style="display:flex;align-items:center;justify-content:space-between;gap:10px;padding:16px;border-radius:18px;background:var(--acc);color:var(--onacc);text-decoration:none">
<span style="display:flex;flex-direction:column"><b style="font-size:16px">Chưa biết chọn máy nào?</b><span style="font-size:13px">Để lại số Zalo, A Chề tư vấn</span></span><span style="font-size:22px;font-weight:700">›</span></a></section>
{ART_SEC}
<section class="sec" style="padding-bottom:20px"><button class="btn line" data-install style="width:100%">Thêm A Chề Camera ra màn hình điện thoại</button></section>
'''
write('/', page('A Chề Camera · Máy ảnh Canon cũ Tân Bình', 'Máy ảnh Canon DSLR cũ chọn kỹ từng chiếc, ảnh thật, bao test 3 ngày, ship COD toàn quốc. 65/12 Trần Văn Dư, Tân Bình, HCM.', '/', 'Chào bạn, mình là A Chề', home, extra_head=LD({'@type': 'WebSite', '@id': SITE_URL + '/#website', 'name': 'A Chề Camera', 'url': SITE_URL + '/', 'inLanguage': 'vi', 'publisher': {'@id': SITE_URL + '/#store'}}, STORE)))

# ---------- Hàng còn ----------
pj = json.dumps([dict(slug=p['slug'], name=p['name'], cond=p['cond'], price=p['price'], v=p['v'], kind=p['kind'], img=p['img']) for p in P], ensure_ascii=False).replace('<', '\\u003c')
hang = f'''
<div class="pad" style="display:flex;flex-direction:column;gap:12px">
<div><h1>Hàng còn</h1><p class="sub"><span id="count">{len(P)} món</span> · ảnh thật từng chiếc tại shop</p></div>
<label class="search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/></svg><input id="q" type="search" aria-label="Tìm máy hoặc lens" placeholder="Tìm 60D, 5D Mark III, 50mm…"></label>
<div class="chips" id="kinds" role="group" aria-label="Lọc loại hàng"><button class="chip" data-k="Tất cả" aria-pressed="true">Tất cả {len(P)}</button>''' + ''.join(f'<button class="chip" data-k="{k}" aria-pressed="false">{k} {n}</button>' for k, n in counts.items()) + '''</div>
<div class="chips" id="sorts" role="group" aria-label="Sắp xếp"><button class="chip" data-s="new" aria-pressed="true">Mới nhất</button><button class="chip" data-s="up" aria-pressed="false">Giá thấp → cao</button><button class="chip" data-s="down" aria-pressed="false">Giá cao → thấp</button></div>
</div>
<section class="sec" style="padding-top:14px"><div class="grid" id="list"></div>
<button class="btn line" id="more" style="width:100%;margin-top:12px" hidden>Xem thêm</button></section>
<p class="note pad" style="margin:16px 0 20px">Giá và tình trạng theo từng thư mục ảnh của shop. Hỏi Zalo để biết món còn hay đã bán.</p>
'''
write('/hang-con', page('Hàng còn · A Chề Camera', f'{len(P)} máy ảnh, lens, phụ kiện Canon cũ đang có tại A Chề Camera, Tân Bình.', '/hang-con', 'Hàng còn tại shop', hang, extra_js=f'<script>window.PRODUCTS={pj};</script>'))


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
    paras.append(f'Tình trạng: {p["cond"]}. Ảnh trong trang là ảnh chụp chiếc này tại shop A Chề Camera (65/12 Trần Văn Dư, Tân Bình).')
    paras.append('Bao test 3 ngày kể từ ngày nhận, hết bao test được bảo hành thêm 1 tháng. Ship COD toàn quốc, cọc trước 500.000đ.')
    if not art: art = ('can-test-gi-khi-mua-may-anh-cu', 'Cần test gì khi mua máy ảnh cũ?')
    return paras, art

# ---------- Từng sản phẩm ----------
for p in P:
    imgs = p['imgs'][:8]
    thumbs = ''.join(f'<button type="button" data-id="{i}" aria-pressed="{str(k == 0).lower()}" aria-label="Ảnh {k + 1}"><img loading="lazy" src="{IMG(i, 300)}" data-id="{i}" data-w="300" onerror="acheImgFallback(this)" alt="{E(p['name'])}, ảnh {k + 1}"></button>' for k, i in enumerate(imgs))
    tags = [t.strip() for t in re.split(r',', p['cond']) if t.strip()][:3] + ['Có sẵn tại shop']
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
    dparas, dart = DESCRIBE(p)
    dhtml = '<section class="sec art"><h2 style="margin:0 0 8px">Giới thiệu</h2>' + ''.join(f'<p>{E(x)}</p>' for x in dparas) + f'<p>Đọc thêm: <a href="/bai-viet/{dart[0]}">{E(dart[1])}</a></p></section>'
    rel = [q for q in P if q['kind'] == p['kind'] and q is not p][:4]
    body = f'''
<div class="pad"><a class="back" href="/hang-con">‹ Quay lại hàng còn</a></div>
<section class="pad">
<div class="zoom" id="zoom"><img src="{IMG(p['img'], 2000)}" data-id="{p['img']}" data-w="2000" onerror="acheImgFallback(this)" alt="{E(p['name'])} chụp tại shop A Chề"><span class="hint">Rà chuột hoặc chạm để soi</span></div>
<div class="thumbs">{thumbs}</div>
</section>
<section class="sec" style="display:flex;flex-direction:column;gap:6px;padding-top:16px">
<span class="card" style="all:unset;font-size:12px;font-weight:700;color:var(--acct)">{E(p['kind'])}</span>
<h1 style="margin:0">{E(p['name'])}</h1>
<b style="font-size:28px">{p['price']}</b>
<div class="tags">{''.join(f'<span>{E(t)}</span>' for t in tags)}</div>{note}
</section>
<section class="sec two" style="padding-top:14px"><a class="btn zalo" href="{ZALO}">{ZSVG}Hỏi Zalo</a><a class="btn fb" href="{FB}">{FSVG}Hỏi Facebook</a></section>
{dhtml}
<section class="sec" style="padding-top:12px"><a href="/chinh-sach" style="display:flex;flex-direction:column;gap:8px;padding:12px 14px;border-radius:14px;background:var(--surf);border:1px solid var(--acc);color:var(--ink);text-decoration:none">
<span style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;text-align:center;font-size:12px;color:var(--mut)"><span><b style="display:block;font-size:15px;color:var(--ink)">Bao test 3 ngày</b>từ ngày nhận</span><span><b style="display:block;font-size:15px;color:var(--ink)">BH +1 tháng</b>sau bao test</span><span><b style="display:block;font-size:15px;color:var(--ink)">Ship COD</b>cọc 500.000đ</span></span>
<span style="font-size:13px;color:var(--acct);text-align:center">Xem đầy đủ chính sách ›</span></a></section>
{spec}
<section class="sec" style="padding-bottom:20px"><div class="row"><h2>Món tương tự</h2><a href="/hang-con">Tất cả</a></div><div class="grid">{''.join(card(q) for q in rel)}</div></section>
'''
    purl = f"{SITE_URL}/san-pham/{p['slug']}"
    pdesc = f'{p["name"]}, {p["cond"]}, giá {p["price"]}. Ảnh thật tại shop A Chề Camera, bao test 3 ngày, ship COD toàn quốc.'
    prod = {'@type': 'Product', '@id': purl + '#product', 'name': p['name'], 'url': purl, 'sku': p['slug'],
            'image': [IMG(i, 1200) for i in imgs[:3]], 'description': ' '.join(dparas), 'category': p['kind'],
            'offers': {'@type': 'Offer', 'url': purl, 'price': p['v'], 'priceCurrency': 'VND',
                       'availability': 'https://schema.org/InStock', 'itemCondition': 'https://schema.org/UsedCondition',
                       'seller': {'@id': SITE_URL + '/#store'}}}
    if BRAND(p['name']): prod['brand'] = {'@type': 'Brand', 'name': BRAND(p['name'])}
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE_URL + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Hàng còn', 'item': SITE_URL + '/hang-con'},
        {'@type': 'ListItem', 'position': 3, 'name': p['name'], 'item': purl}]}
    write(f'/san-pham/{p["slug"]}', page(f'{p["name"]} · {p["price"]} · A Chề Camera', pdesc, '/hang-con', 'Hàng còn', body,
          extra_head=LD(prod, crumbs, STORE), ogimg=IMG(p['img'], 1200)))

# ---------- Bài viết (SEO) ----------
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import ARTICLES
def _match(kws, n):
    out = []
    for kw in kws:
        for q in P:
            if kw in q['name'].lower() and q not in out: out.append(q); break
        if len(out) >= n: break
    return out
def _vndate(d):
    y, m, dd = d.split('-'); return f'{int(dd)}/{int(m)}/{y}'
for a in ARTICLES:
    aurl = f"{SITE_URL}/bai-viet/{a['slug']}"
    hero = _match(a['hero_kw'], 1)
    himg = IMG(hero[0]['img'], 1200) if hero else SITE_URL + '/assets/portrait.jpg'
    rel = _match(a['rel_kw'], 4)
    others = [b for b in ARTICLES if b is not a][:3]
    faq_html = ''.join(f'<details class="box art-q"><summary>{E(q)}</summary><p>{E(ans)}</p></details>' for q, ans in a['faq'])
    hero_html = (f'<a href="/san-pham/{hero[0]["slug"]}" class="art-hero"><img src="{IMG(hero[0]["img"], 1200)}" data-id="{hero[0]["img"]}" data-w="1200" onerror="acheImgFallback(this)" alt="{E(hero[0]["name"])} tại A Chề Camera"><span>{E(hero[0]["name"])} · {hero[0]["price"]} ›</span></a>' if hero else '')
    ig_html = f'<p class="note">Bài gốc có hình minh hoạ trên Instagram <a href="{a["ig"]}" rel="noopener">@ache.canonlibrary</a>.</p>' if a.get('ig') else ''
    body = f"""
<div class="pad"><a class="back" href="/bai-viet">‹ Tất cả bài viết</a></div>
<article class="art pad">
<h1>{E(a['title'])}</h1>
<p class="note">A Chề Camera · {_vndate(a['date'])}</p>
{hero_html}
<div class="box art-ans"><b>Trả lời nhanh</b><p>{a['answer']}</p></div>
{a['body']}
<h2>Hỏi đáp nhanh</h2>
{faq_html}
{ig_html}
</article>
<section class="sec two"><a class="btn zalo" href="{ZALO}">{ZSVG}Hỏi Zalo A Chề</a><a class="btn line" href="/tu-van">Nhờ chọn máy</a></section>
{'<section class="sec"><div class="row"><h2>Máy, lens liên quan</h2><a href="/hang-con">Tất cả</a></div><div class="grid">' + ''.join(card(q) for q in rel) + '</div></section>' if rel else ''}
<section class="sec" style="padding-bottom:22px"><h2 style="margin-bottom:10px">Bài viết khác</h2>{''.join(f'<a class="box art-link" href="/bai-viet/{b["slug"]}">{E(b["title"])} ›</a>' for b in others)}</section>
"""
    art = {'@type': 'Article', '@id': aurl + '#article', 'headline': a['title'], 'description': a['desc'], 'image': [himg],
           'datePublished': a['date'], 'dateModified': a['date'], 'inLanguage': 'vi', 'mainEntityOfPage': aurl,
           'author': {'@type': 'Organization', 'name': 'A Chề Camera', 'url': SITE_URL + '/'}, 'publisher': {'@id': SITE_URL + '/#store'}}
    faq = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in a['faq']]}
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE_URL + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Bài viết', 'item': SITE_URL + '/bai-viet'},
        {'@type': 'ListItem', 'position': 3, 'name': a['title'], 'item': aurl}]}
    write(f"/bai-viet/{a['slug']}", page(f"{a['title']} · A Chề Camera", a['desc'], '/lien-he', 'Bài viết', body,
          extra_head=LD(art, faq, crumbs, STORE), ogimg=himg))
idx = '<section class="pad"><h1>Bài viết</h1><p class="sub" style="font-size:15px">Kinh nghiệm chọn, test và dùng máy ảnh Canon từ A Chề Camera.</p></section><section class="sec" style="display:flex;flex-direction:column;gap:10px;padding-bottom:22px">' + ''.join(
    f'<a class="box art-link" href="/bai-viet/{a["slug"]}"><b>{E(a["title"])}</b><span class="note">{E(a["desc"])}</span></a>' for a in ARTICLES) + '</section>'
write('/bai-viet', page('Bài viết · Kinh nghiệm máy ảnh Canon · A Chề Camera', 'Kinh nghiệm chọn máy ảnh Canon cũ, test máy, lens hay body, fullframe hay crop. Viết bởi A Chề Camera, Tân Bình.', '/lien-he', 'Bài viết', idx,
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
write('/tu-van', page('Tư vấn chọn máy · A Chề Camera', 'Để lại số Zalo và nhu cầu chụp, A Chề tư vấn máy ảnh Canon hợp túi tiền.', '/tu-van', 'Tư vấn chọn máy', tuvan))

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
<span style="display:flex;flex-direction:column"><b>65/12 Trần Văn Dư, P.13, Tân Bình, HCM</b><span style="font-size:13px">Mở cửa 8:00–22:00 mỗi ngày</span><span style="font-size:13px;color:var(--acct)">Mở Google Maps chỉ đường ›</span></span></a>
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
{pol('<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', 'Bao test 3 ngày, bảo hành thêm 1 tháng', '<p>Bao test 3 ngày kể từ ngày bạn nhận máy. Hết 3 ngày, máy được bảo hành thêm 1 tháng nữa.</p>')}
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
thuvien_css = '<style>:root{--bg:#fcf7f5;--surf:#fff;--surf2:#f6dcd6;--line:#f0e1dc;--chip:#f7ebe7;--ink:#3b2e2e;--mut:#7f6b67;--soft:#5e4a47;--acc:#e46f7e;--onacc:#fff;--acct:#b0414f;color-scheme:light}.top .nm a{font-family:"Noto Sans",sans-serif}.heart{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 4px;border:0;background:none;color:var(--ink);font-weight:700;cursor:pointer}.lnk{border:0;background:none;color:var(--acct);font-weight:600;cursor:pointer;padding:6px 4px;min-height:36px}.gbtn{display:flex;align-items:center;justify-content:center;gap:10px;min-height:48px;border-radius:12px;background:#fff;border:1px solid #dadce0;color:#3c4043;font-weight:600;cursor:pointer}@media (min-width:900px){body{background:#f3ebe8}}</style><script src="/assets/firebase-config.js?v=' + VER('firebase-config.js') + '"></script>'
gjs = f'<script type="module" src="/assets/gallery.js?v={VER("gallery.js")}"></script>'
seg = lambda a: f'<div class="pad"><div style="display:grid;grid-template-columns:1fr 1fr;padding:4px;border-radius:12px;background:var(--chip)"><a href="/chinh-mau" style="display:flex;align-items:center;justify-content:center;min-height:42px;border-radius:10px;font-weight:700;font-size:14px;text-decoration:none;{"background:var(--surf);color:var(--ink)" if a == 0 else "color:var(--mut)"}">Chỉnh màu</a><a href="/thu-vien" style="display:flex;align-items:center;justify-content:center;min-height:42px;border-radius:10px;font-weight:700;font-size:14px;text-decoration:none;{"background:var(--surf);color:var(--ink)" if a == 1 else "color:var(--mut)"}">Thư viện ảnh</a></div></div>'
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
.acnav{position:fixed;left:0;right:0;bottom:0;z-index:50;background:#fff;border-top:1px solid #f0e1dc;padding:6px 8px calc(10px + env(safe-area-inset-bottom))}
.acnav div{max-width:560px;margin:0 auto;display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}
.acnav a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:52px;color:#7f6b67;font:600 11px "Noto Sans",sans-serif;text-decoration:none}
.acnav a[aria-current=page]{color:#b0414f;font-weight:700}
.acnav svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8}
.acseg{display:grid;grid-template-columns:1fr 1fr;padding:4px;border-radius:12px;background:#f7ebe7;margin:0 0 4px}
.acseg a{display:flex;align-items:center;justify-content:center;min-height:42px;border-radius:10px;font-weight:700;font-size:14px;text-decoration:none;color:#7f6b67}
.acseg a[aria-current=page]{background:#fff;color:#3b2e2e;box-shadow:0 1px 3px rgba(0,0,0,.1)}
body{padding-bottom:84px}
</style>'''
nav_pink = '<nav class="acnav" aria-label="Thanh điều hướng"><div>' + ''.join(f'<a href="{h}"{" aria-current=page" if h == "/chinh-mau" else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{l}</a>' for h, l, ic in NAV) + '</div></nav>'
src = src.replace('</style></head>', '</style>' + inject_css + '\n<script defer src="/_vercel/insights/script.js"></script></head>', 1)
src = src.replace('<div class="app" id="app"', '<div class="app" id="app"', 1)
marker = '<section class="stage" id="stage">'
assert marker in src, 'không tìm thấy khung ảnh trong app chỉnh màu'
src = src.replace(marker, '<div class="acseg"><a href="/chinh-mau" aria-current="page">Chỉnh màu</a><a href="/thu-vien">Thư viện ảnh</a></div>\n' + marker, 1)
share_btn = '<button class="btn" id="shareBtn" type="button" style="background:#fff;color:#b0414f;border:2px solid #e46f7e;margin-top:8px">Khoe lên Thư viện ảnh</button>'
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
open(T('sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc></url>\n' for u in PATHS) + '</urlset>\n')
open(T('robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: ' + SITE + '/sitemap.xml\n')

json.dump([dict(slug=p['slug'], name=p['name'], kind=p['kind'], cond=p['cond'], price=p['price'], model=p['model'], folder=p['folder'], images=p['imgs']) for p in P], open(T('tools', 'products.json'), 'w'), ensure_ascii=False, indent=1)
print(f'Đã dựng {len(P)} sản phẩm:', counts)
print('Body không có thông số:', sorted({p['name'] for p in P if p['kind'] in ('Máy', 'Combo') and not p['model']}))
