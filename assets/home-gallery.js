// Trang chủ: thay ảnh mẫu trong khung "Khách chỉnh màu" bằng ảnh khách thật trong Thư viện (khi đã có từ 4 ảnh).
const CFG = window.ACHE_FIREBASE;
const box = document.querySelector('#homeGal .cols');
const okImg = (s) => typeof s === 'string' && /^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(s);
if (CFG && box) {
  try {
    const V = '10.12.2';
    const [{ initializeApp }, F] = await Promise.all([
      import(`https://www.gstatic.com/firebasejs/${V}/firebase-app.js`),
      import(`https://www.gstatic.com/firebasejs/${V}/firebase-firestore.js`),
    ]);
    const db = F.getFirestore(initializeApp(CFG, 'home'));
    const snap = await F.getDocs(F.query(F.collection(db, 'posts'), F.orderBy('createdAt', 'desc'), F.limit(8)));
    const posts = snap.docs.map((d) => ({ id: d.id, ...d.data() })).filter((p) => okImg(p.img));
    if (posts.length >= 4) {
      const H = [200, 170, 220, 180, 180, 210, 170, 200];
      const tile = (p, k, hide) => {
        const a = document.createElement('a');
        a.href = '/thu-vien/bai?id=' + encodeURIComponent(p.id);
        if (hide) { a.setAttribute('aria-hidden', 'true'); a.tabIndex = -1; }
        const im = document.createElement('img');
        im.src = p.img; im.alt = 'Ảnh khách chỉnh màu'; im.loading = 'lazy'; im.style.height = H[k % 8] + 'px';
        a.appendChild(im); return a;
      };
      const cols = box.querySelectorAll(':scope > div');
      [0, 1].forEach((c) => {
        const list = [0, 1, 2, 3].map((i) => posts[(c * 4 + i) % posts.length]);
        cols[c].replaceChildren(...list.map((p, i) => tile(p, c * 4 + i, false)), ...list.map((p, i) => tile(p, c * 4 + i, true)));
      });
    }
  } catch (e) { console.warn('home gallery', e); }
}
