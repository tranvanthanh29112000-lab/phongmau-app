# ---------- Máy ảnh film SLR (combo máy + lens / body / lens) ----------
# Chạy bên trong build.py (exec), dùng lại page(), write(), LD(), E, STORE, SITE_URL, ZALO, FB...
# Dữ liệu: tools/slr.json (lấy từ thư mục Drive "A Chề Camera - Kho máy SLR"). Giá trong file = giá web.
SLR = json.load(open(T('tools', 'slr.json')))
SLR.sort(key=lambda s: bool(s.get('sold')))  # món đã bán xuống cuối danh sách, vẫn giữ trang
SLR_KINDS = [('Combo', 'Combo máy + lens'), ('Body', 'Chỉ body'), ('Lens', 'Chỉ lens')]
SLR_MOUNT = {'Canon': 'Canon EF', 'Minolta': 'Minolta A (dùng chung ngàm Sony A)', 'Nikon': 'Nikon F', 'Pentax': 'Pentax K', 'Kyocera': 'Pentax K'}
def _vnd(v): return f'{v:,}'.replace(',', '.') + 'đ'

SLR_STRIP = ('<div class="strip" style="pointer-events:none"><span>Bao test<span>14 ngày</span></span><span>Máy<span>film 35mm</span></span>'
             '<span>Không kèm<span>pin, film</span></span></div>')

SLR_STRIP_BODY = SLR_STRIP.replace('pin, film', 'lens, pin, film')

def slr_card(s, lazy=True):
    warn = f'<span class="slr-bad">{E(s["defects"][0])}</span>' if s['defects'] and not s.get('sold') else ''
    if s.get('noflash') and not s['defects'] and not s.get('sold'): warn += '<span class="slr-note">Máy không có flash</span>'
    if s.get('sold'): warn += '<span class="slr-sold">ĐÃ BÁN</span>'
    return (f'<a class="card" href="/may-film/{s["slug"]}" data-k="{s["kind"]}" data-b="{E(s["brand"])}" data-v="{s["web"]}"><div class="ph" style="position:relative">'
            f'<img{" loading=lazy" if lazy else ""} alt="{E(s["name"])}, máy ảnh film cũ tại A Chề Camera" src="{s["imgs"][0]}" data-id="{s["imgs"][0]}" style="object-fit:contain;object-position:50% 50%">{warn}</div>'
            f'<div class="cap"><span><span class="n">{E(s["name"].replace("Body Canon ", "Body "))}</span><span class="p">{_vnd(s["web"])}</span></span>{GO}</div></a>')

SLR_CSS = '''<style>
@media (min-width:1000px){.slr-art{max-width:1376px;margin:0 auto;padding:32px 32px 0}.slr-art .art{padding:0 0 0 274px;max-width:1050px}.slr-art .sec:last-of-type{padding:16px 0 0 274px}}
.slr-bad{position:absolute;left:8px;bottom:8px;right:8px;text-align:center;padding:4px 8px;border-radius:10px;background:#c62828;color:#fff;font-size:11px;font-weight:800;line-height:1.25;text-transform:uppercase}
.slr-note{position:absolute;left:8px;bottom:8px;right:8px;text-align:center;padding:4px 8px;border-radius:10px;background:#1f2937;color:#fff;font-size:11px;font-weight:800;line-height:1.25}
.slr-info{background:#fff7e0;border:2px solid #e0a100;border-radius:16px;padding:12px 14px;color:#4a3800;display:flex;flex-direction:column;gap:10px;font-size:14px;line-height:1.45}
.slr-info b{display:block;font-size:18px;line-height:1.25;text-transform:uppercase;color:#1f1a00}
.card[data-k="Body"] .n{white-space:normal;overflow:visible;line-height:1.2}
.slr-warn{background:#fdecea;border:2px solid #c62828;border-radius:16px;padding:12px 14px;color:#8e1b1b}
.slr-warn b{display:block;font-size:20px;line-height:1.25;text-transform:uppercase;color:#c62828}
.slr-sold{position:absolute;right:10px;top:10px;padding:7px 14px;border-radius:10px;background:#e02424;color:#fff;font-size:14px;font-weight:900;letter-spacing:.5px;z-index:2;border:2px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.25)}
.zoom .slr-sold{font-size:22px;padding:10px 20px;right:14px;top:14px}
.slr-desc p{margin:0 0 8px;font-size:15px;line-height:1.55}
</style>'''

_cnt = {k: sum(1 for s in SLR if s['kind'] == k and not s.get('sold')) for k, _ in SLR_KINDS}
_brands = sorted({s['brand'] for s in SLR})
slr_list = f'''<div class="cat"><aside class="cat-s" aria-label="Bộ lọc">{kinds_bar(film=True)}
<div class="o3"><p class="fl donly">Bộ hay body</p><div class="chips" id="slrK" role="group" aria-label="Bộ hay body"><button class="chip" data-k="" aria-pressed="true"><span>Bộ và body</span>&nbsp;{SLR_LEFT}</button>''' + ''.join(
    f'<button class="chip" data-k="{k}" aria-pressed="false"><span>{l}</span>&nbsp;{_cnt[k]}</button>' for k, l in SLR_KINDS if _cnt[k]) + '''</div></div>
<div class="o3"><p class="fl donly">Hãng</p><div class="chips" id="slrB" role="group" aria-label="Lọc theo hãng"><button class="chip" data-b="" aria-pressed="true">Mọi hãng</button>''' + ''.join(
    f'<button class="chip" data-b="{b}" aria-pressed="false">{b}</button>' for b in _brands) + f'''</div></div></aside>
<div class="cat-m"><div class="cat-t o1"><h1>Máy ảnh film SLR cũ</h1><p class="sub">{sum(1 for s in SLR if not s.get("sold"))} món còn hàng · máy film 35mm Canon, Minolta, Nikon, Pentax · ảnh thật tại shop</p></div>
<label class="search o2">{SICO}<input id="slrQ" type="search" aria-label="Tìm máy film" placeholder="Tìm EOS 650, Minolta, 28-80…"></label>
<div class="cat-r o4"><span id="slrN" role="status">{SLR_LEFT} món còn hàng</span><select id="slrS" aria-label="Sắp xếp"><option value="">Mới nhất</option><option value="up">Giá thấp đến cao</option><option value="down">Giá cao đến thấp</option></select></div>
<div class="cat-l o5">''' + SLR_STRIP.replace('style="', 'style="margin-bottom:16px;') + '''<div class="grid" id="slrList">''' + ''.join(slr_card(s, i > 3) for i, s in enumerate(SLR)) + '''</div>
<p class="note" id="slrNone" hidden>Chưa có máy film nào khớp. Bạn thử gõ ngắn hơn, hoặc nhắn Zalo để shop báo khi có hàng.</p></div></div></div>
<div class="slr-art"><section class="sec art"><h2 style="margin:0 0 8px">Mua máy film cũ ở A Chề cần biết</h2>
<p>Đây là máy ảnh film SLR 35mm, chụp bằng cuộn film, không phải máy ảnh số. Máy bán không kèm pin và film.</p>
<p>Mỗi máy đã được shop test. Lỗi của từng máy (nếu có) ghi bằng chữ in hoa ở đầu trang sản phẩm và trên ảnh đại diện.</p>
<p>Bao test 14 ngày kể từ ngày nhận máy. Giá thanh lý, shop không thu mua lại máy. Bạn quay video lúc mở hàng để shop hỗ trợ nhanh khi cần.</p>
<p>Ảnh cuối của mỗi sản phẩm là phần <b>lưu ý trước khi mua</b>, bạn đọc kỹ giúp shop nhé.</p></section>
<section class="sec" style="padding-bottom:20px"><a class="box" href="/hang-con" style="display:flex;justify-content:space-between;text-decoration:none;color:var(--ink);font-weight:700">Xem máy ảnh Canon số (DSLR) <span>›</span></a></section>
</div><script>(function(){var L=document.getElementById('slrList'),C=[].slice.call(L.children),k='',b='',s='',q='',Q=document.getElementById('slrQ');
function nm(t){return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/đ/g,'d').replace(/α/g,'a')}
C.forEach(function(c){c._t=nm(c.querySelector('.n').textContent+' '+c.dataset.b+' '+c.dataset.k)});
function run(){var w=nm(q).split(/\\s+/).filter(Boolean),v=C.filter(function(c){return(!k||c.dataset.k===k)&&(!b||c.dataset.b===b)&&w.every(function(x){return c._t.indexOf(x)>=0})});if(s)v.sort(function(x,y){return s==='up'?x.dataset.v-y.dataset.v:y.dataset.v-x.dataset.v});
C.forEach(function(c){c.hidden=true});v.forEach(function(c){c.hidden=false;L.appendChild(c)});document.getElementById('slrNone').hidden=!!v.length;document.getElementById('slrN').textContent=v.filter(function(c){return !c.querySelector('.slr-sold')}).length+' món còn hàng'}
function grp(id,a,set){[].forEach.call(document.querySelectorAll('#'+id+' .chip'),function(x){x.addEventListener('click',function(){[].forEach.call(document.querySelectorAll('#'+id+' .chip'),function(y){y.setAttribute('aria-pressed',y===x)});set(x.dataset[a]);run()})})}
grp('slrK','k',function(v){k=v});grp('slrB','b',function(v){b=v});document.getElementById('slrS').addEventListener('change',function(e){s=e.target.value;run()});
Q.addEventListener('input',function(){q=Q.value;run()});var p=new URLSearchParams(location.search).get('q');if(p){Q.value=q=p;run()}})();</script>
'''
_il = {'@type': 'ItemList', 'name': 'Máy ảnh film SLR cũ tại A Chề Camera', 'numberOfItems': len(SLR),
       'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE_URL}/may-film/{s["slug"]}', 'name': s['name']} for i, s in enumerate(SLR)]}
write('/may-film', page('Máy ảnh film SLR cũ · A Chề Camera', f'{len(SLR)} máy ảnh film SLR 35mm cũ Canon, Minolta, Nikon, Pentax: combo kèm lens và body lẻ. Ảnh thật, lỗi ghi rõ, bao test 14 ngày. Tân Bình, HCM.',
                          '/may-film', 'Máy ảnh film', slr_list, cls='pg-cat', extra_head=SLR_CSS + LD(_il, STORE), ogimg=SITE_URL + SLR[0]['imgs'][0]))

for s in SLR:
    url = f'{SITE_URL}/may-film/{s["slug"]}'
    imgs = s['imgs']
    thumbs = ''.join(f'<button type="button" data-id="{i}" aria-pressed="{str(k == 0).lower()}" aria-label="Ảnh {k + 1}"><img loading="lazy" src="{i}" data-id="{i}" alt="{E(s["name"])}, ảnh {k + 1}"></button>' for k, i in enumerate(imgs))
    lines = [l for l in s['desc'].split('\n')]
    if s['defects']:
        lines = lines[lines.index('') + 1:] if '' in lines else lines  # cảnh báo đã hiện riêng ở hộp đỏ
    lines = [l for l in lines if not l.startswith('A Chề Camera –')]
    desc_html = ''.join(f'<p>{"<b>" + E(l) + "</b>" if l.isupper() or l.endswith(":") else E(l)}</p>' for l in lines if l.strip())
    warn = ''
    if s['defects']:
        warn = '<section class="sec" style="padding-top:12px"><div class="slr-warn">' + ''.join(f'<b>⚠️ {E(d)}</b>' for d in s['defects']) + '<span style="font-size:14px">Bạn xem kỹ ảnh và hỏi shop trước khi đặt.</span></div></section>'
    isb = s['kind'] == 'Body'
    if (isb or s.get('noflash')) and not s.get('sold'):
        info = '<div><b>Chỉ bán thân máy</b>Không kèm lens, không kèm pin, không kèm film.</div>' if isb else ''
        if s.get('noflash'): info += '<div><b>Máy này không có flash</b>(Kiểu máy này của hãng vốn không có flash, không phải lỗi hay hư flash.) Cần đánh đèn thì bạn gắn flash rời vào chân flash trên đỉnh máy.</div>'
        warn += '<section class="sec" style="padding-top:12px"><div class="slr-info">' + info + '</div></section>'
    tags = (['Đã bán'] if s.get('sold') else []) + ['Máy film 35mm', 'Ngàm ' + SLR_MOUNT.get(s['brand'], ''), 'Lens MF (lấy nét tay)' if s['mf'] else 'Lấy nét tự động'] + (['Không có flash'] if s.get('noflash') else []) + ['Không kèm lens, pin, film' if isb else 'Không kèm pin, film']
    rel = sorted([q for q in SLR if q is not s and q['brand'] == s['brand'] and not q.get('sold')], key=lambda q: q['kind'] != s['kind'])[:4]
    SOLD_BADGE = '<span class="slr-sold">ĐÃ BÁN</span>' if s.get('sold') else ''
    BUY = (f'<section class="sec" style="padding-top:14px"><div class="box" style="text-align:center"><b style="font-size:17px">Máy này đã bán</b><p style="margin:6px 0 10px;font-size:14px">Nhắn shop để tìm máy film tương tự nhé.</p><div class="two"><a class="btn zalo" href="{ZALO}">{ZSVG}Hỏi qua Zalo</a><a class="btn line" href="/may-film">Xem máy còn hàng</a></div></div></section>' if s.get('sold') else f'<section class="sec two" style="padding-top:14px"><a class="btn zalo" href="{ZALO}">{ZSVG}Đặt hàng qua Zalo</a><a class="btn fb" href="{FB}">{FSVG}Đặt hàng qua Facebook</a></section>')
    body = f'''
<div class="pad sp-b"><a class="back" href="/may-film">‹ Quay lại máy film</a></div>
<section class="pad sp-g">
<div class="zoom" id="zoom"><img src="{imgs[0]}" data-id="{imgs[0]}" alt="{E(s["name"])} chụp tại shop A Chề">{SOLD_BADGE}<span class="hint">Rà chuột hoặc chạm để soi</span></div>
<div class="thumbs">{thumbs}</div>
</section>{warn}
<section class="sec" style="display:flex;flex-direction:column;gap:6px;padding-top:16px">
<span style="font-size:12px;font-weight:700;color:var(--acct)">{'Body máy film (chỉ thân máy)' if isb else 'Combo máy film + lens'}</span>
<h1 style="margin:0">{E(s["name"])}</h1>
<b style="font-size:28px">{_vnd(s["web"])}</b>
<div class="tags">{''.join(f'<span>{E(t)}</span>' for t in tags)}</div>
</section>
{BUY}
<section class="sec" style="padding-top:12px">{SLR_STRIP_BODY if isb else SLR_STRIP}</section>
<section class="sec art slr-desc"><h2 style="margin:0 0 8px">Mô tả</h2>{desc_html}
<p>Shop: A Chề Camera, 65/12 Trần Văn Dư, P.13, Tân Bình, TP.HCM. <a href="/lien-he">Chỉ đường</a></p></section>
<section class="sec sp-rel" style="padding-bottom:20px"><div class="row"><h2>Máy film {E(s["brand"])} khác</h2><a href="/may-film">Tất cả</a></div><div class="grid">{''.join(slr_card(q) for q in rel)}</div></section>
'''
    prod = {'@type': 'Product', '@id': url + '#product', 'name': s['name'], 'url': url, 'sku': s['sku'],
            'image': [SITE_URL + i for i in imgs[:3]], 'description': ' '.join(l for l in s['desc'].split('\n') if l.strip())[:900],
            'category': 'Máy ảnh film', 'brand': {'@type': 'Brand', 'name': s['brand']},
            'offers': {'@type': 'Offer', 'url': url, 'price': s['web'], 'priceCurrency': 'VND', 'availability': 'https://schema.org/SoldOut' if s.get('sold') else 'https://schema.org/InStock',
                       'itemCondition': 'https://schema.org/UsedCondition', 'seller': {'@id': SITE_URL + '/#store'}}}
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE_URL + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Máy ảnh film', 'item': SITE_URL + '/may-film'},
        {'@type': 'ListItem', 'position': 3, 'name': s['name'], 'item': url}]}
    short = s['body'] + (' + ' + s['lens'].split(' ngàm')[0] if s['lens'] else '')
    ttl = f'{short} cũ · {_vnd(s["web"])} · A Chề Camera'
    if len(ttl) > 60: ttl = f'{s["body"]}{"" if isb else " kèm lens"} · {_vnd(s["web"])} · A Chề Camera'
    pdesc = ('Đã bán. ' if s.get('sold') else '') + f'Máy ảnh film {s["name"]} cũ, giá {_vnd(s["web"])}.' + (f' Lưu ý: {", ".join(s["defects"]).lower()}.' if s['defects'] else ' Bán riêng thân máy.' if isb else ' Shop đã test.') + (' Máy không có flash (thiết kế của hãng).' if s.get('noflash') else '') + (' Không kèm lens, pin, film.' if isb else ' Không kèm pin, film.') + ' Bao test 14 ngày, Tân Bình HCM.'
    write(f'/may-film/{s["slug"]}', page(ttl, pdesc, '/may-film', 'Máy ảnh film', body, cls='pg-sp', extra_head=SLR_CSS + LD(prod, crumbs, STORE), ogimg=SITE_URL + imgs[0]))
print('Máy film:', len(SLR), _cnt)
