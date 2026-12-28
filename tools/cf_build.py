#!/usr/bin/env python3
"""Dựng thư mục dist/ cho Cloudflare Pages từ web đã build (chạy sau tools/build.py).
- Giữ nguyên mọi đường dẫn như trên Vercel: X/index.html -> X.html để link /X không có dấu / ở cuối.
- Đổi redirects/headers trong vercel.json sang _redirects/_headers.
"""
import json, os, re, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'dist')
SKIP = {'.git', '.github', '.gitignore', '.claude', 'tools', 'api', 'functions', 'dist', 'README.md', 'vercel.json', 'node_modules'}
shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
n = 0
for top in sorted(os.listdir(R)):
    if top in SKIP or top.startswith('.'): continue
    p = os.path.join(R, top)
    files = [p] if os.path.isfile(p) else [os.path.join(b, f) for b, _, fs in os.walk(p) for f in fs]
    for f in files:
        rel = os.path.relpath(f, R)
        if rel.endswith('/index.html'): rel = rel[:-len('/index.html')] + '.html'
        out = os.path.join(D, rel); os.makedirs(os.path.dirname(out), exist_ok=True)
        if f.endswith('.html'):
            s = open(f, encoding='utf-8').read()
            s = re.sub(r'<script[^>]*src="/_vercel/insights/script\.js"[^>]*></script>', '', s)  # thống kê của Vercel, không chạy ở đây
            open(out, 'w', encoding='utf-8').write(s)
        else: shutil.copyfile(f, out)
        n += 1
v = json.load(open(os.path.join(R, 'vercel.json')))
red = v.get('redirects', [])
assert not [r for r in red if ':' in r['source'] or '(' in r['source']], 'redirect có mẫu, cần chuyển tay'
open(os.path.join(D, '_redirects'), 'w').write(''.join(f"{r['source']} {r['destination']} {308 if r.get('permanent') else 307}\n" for r in red))
open(os.path.join(D, '_headers'), 'w').write('/assets/*\n  Cache-Control: public, max-age=3600\n/sw.js\n  Cache-Control: no-cache\n')
open(os.path.join(D, '404.html'), 'w', encoding='utf-8').write('<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Không tìm thấy trang | A Chề Camera</title><body style="font-family:system-ui,sans-serif;text-align:center;padding:80px 20px"><h1>Không tìm thấy trang này</h1><p>Món này có thể đã được dời hoặc gỡ.</p><p><a href="/hang-con">Xem hàng còn</a> · <a href="/">Trang chủ</a></p></body></html>')
print('dist:', n, 'file,', len(red), 'redirect')
