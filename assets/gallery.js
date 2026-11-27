// Thư viện ảnh A Chề Camera: danh sách, bài đăng, thả tim, bình luận, đăng ảnh (Firebase).
const CFG = window.ACHE_FIREBASE;
const ADMIN = (window.ACHE_ADMIN_EMAIL || '').toLowerCase();
const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const okImg = (s) => typeof s === 'string' && /^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(s);
const okPhoto = (s) => typeof s === 'string' && /^https:\/\//.test(s);
const ago = (ts) => {
  if (!ts || !ts.toDate) return 'vừa xong';
  const s = (Date.now() - ts.toDate().getTime()) / 1000;
  if (s < 60) return 'vừa xong'; if (s < 3600) return Math.floor(s / 60) + ' phút trước';
  if (s < 86400) return Math.floor(s / 3600) + ' giờ trước'; if (s < 2592000) return Math.floor(s / 86400) + ' ngày trước';
  return ts.toDate().toLocaleDateString('vi-VN');
};
const inApp = /FBAN|FBAV|FB_IAB|Zalo|Instagram|Messenger/i.test(navigator.userAgent || '');
const avatar = (photo, name) => okPhoto(photo)
  ? `<img src="${esc(photo)}" alt="" referrerpolicy="no-referrer" style="width:34px;height:34px;border-radius:50%;object-fit:cover">`
  : `<span style="width:34px;height:34px;border-radius:50%;background:var(--surf2);display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--acct)">${esc((name || '?').trim().charAt(0).toUpperCase())}</span>`;
const GOOGLE = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3z" fill="#4285f4"/><path d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22z" fill="#34a853"/><path d="M6.4 14c-.2-.6-.3-1.3-.3-2s.1-1.4.3-2V7.4H3.1a10 10 0 0 0 0 9.2z" fill="#fbbc05"/><path d="M12 5.9c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.4L6.4 10c.8-2.3 3-4.1 5.6-4.1z" fill="#ea4335"/></svg>';
const HEART = (on) => `<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z" fill="${on ? 'var(--acc)' : 'none'}" stroke="var(--acc)" stroke-width="1.8"/></svg>`;

const soon = $('#gSoon'), live = $('#gLive');
if (!CFG) { if (soon) soon.hidden = false; }
else {
  if (soon) soon.hidden = true; if (live) live.hidden = false;
  const V = '10.12.2';
  const [{ initializeApp }, A, F] = await Promise.all([
    import(`https://www.gstatic.com/firebasejs/${V}/firebase-app.js`),
    import(`https://www.gstatic.com/firebasejs/${V}/firebase-auth.js`),
    import(`https://www.gstatic.com/firebasejs/${V}/firebase-firestore.js`),
  ]);
  const app = initializeApp(CFG);
  const auth = A.getAuth(app); auth.languageCode = 'vi';
  const db = F.getFirestore(app);
  let user = null;
  const isGoogle = () => user && !user.isAnonymous;
  const isAdmin = () => isGoogle() && (user.email || '').toLowerCase() === ADMIN;
  const loginGoogle = async () => {
    const p = new A.GoogleAuthProvider();
    try { await A.signInWithPopup(auth, p); }
    catch (e) { if (String(e.code).includes('popup')) await A.signInWithRedirect(auth, p); else throw e; }
  };
  const ensureUser = async () => { if (!auth.currentUser) await A.signInAnonymously(auth); return auth.currentUser; };
  A.getRedirectResult(auth).catch(() => {});
  const authBox = (el, why) => {
    el.innerHTML = isGoogle()
      ? `<span class="note">Đang đăng nhập: <b style="color:var(--ink)">${esc(user.displayName || user.email)}</b> · <button type="button" class="lnk" id="gOut">Đăng xuất</button></span>`
      : `<div class="box" style="background:var(--surf2);border:0;display:flex;flex-direction:column;gap:8px"><span style="font-size:14px">${why}</span>${inApp ? '<span class="note">Bạn đang mở trong Zalo / Facebook. Nếu không đăng nhập được, bấm ⋯ ở góc trên và chọn Mở bằng trình duyệt.</span>' : ''}<button type="button" class="gbtn" id="gIn">${GOOGLE}Đăng nhập bằng Google</button></div>`;
    const i = $('#gIn', el); if (i) i.onclick = () => loginGoogle().catch((e) => alertBox(el, 'Chưa đăng nhập được: ' + (e.code || e.message)));
    const o = $('#gOut', el); if (o) o.onclick = () => A.signOut(auth);
  };
  const alertBox = (el, t) => { const p = document.createElement('p'); p.className = 'note'; p.textContent = t; el.appendChild(p); };

  // ---- thả tim ----
  const likeState = async (pid) => {
    const [cnt, mine] = await Promise.all([
      F.getCountFromServer(F.collection(db, 'posts', pid, 'likes')).then((s) => s.data().count).catch(() => 0),
      auth.currentUser ? F.getDoc(F.doc(db, 'posts', pid, 'likes', auth.currentUser.uid)).then((d) => d.exists()).catch(() => false) : false,
    ]);
    return { cnt, mine };
  };
  const wireLike = async (btn, pid) => {
    const paint = (s) => { btn.innerHTML = HEART(s.mine) + `<span>${s.cnt}</span>`; btn.setAttribute('aria-pressed', s.mine); btn.dataset.cnt = s.cnt; };
    paint(await likeState(pid));
    btn.onclick = async () => {
      btn.disabled = true;
      try {
        const u = await ensureUser();
        const ref = F.doc(db, 'posts', pid, 'likes', u.uid);
        const on = btn.getAttribute('aria-pressed') === 'true';
        if (on) await F.deleteDoc(ref); else await F.setDoc(ref, { at: F.serverTimestamp() });
        paint({ mine: !on, cnt: Math.max(0, +btn.dataset.cnt + (on ? -1 : 1)) });
      } catch (e) { console.error(e); }
      btn.disabled = false;
    };
  };
  const cmtCount = (pid) => F.getCountFromServer(F.collection(db, 'posts', pid, 'comments')).then((s) => s.data().count).catch(() => 0);

  // ---- danh sách ----
  const feed = $('#feed');
  if (feed) {
    let last = null, done = false;
    const more = $('#feedMore');
    const load = async () => {
      if (done) return; more.disabled = true;
      let q = F.query(F.collection(db, 'posts'), F.orderBy('createdAt', 'desc'), F.limit(8));
      if (last) q = F.query(F.collection(db, 'posts'), F.orderBy('createdAt', 'desc'), F.startAfter(last), F.limit(8));
      const snap = await F.getDocs(q);
      if (!last && snap.empty) feed.innerHTML = '<p class="note">Chưa có ảnh nào. Bạn là người đầu tiên khoe ảnh nhé!</p>';
      snap.forEach((d) => {
        const p = d.data(); if (!okImg(p.img)) return;
        const el = document.createElement('article'); el.className = 'box'; el.style.cssText = 'padding:0;overflow:hidden';
        el.innerHTML = `<div style="padding:10px 12px;display:flex;align-items:center;gap:10px">${avatar(p.photo, p.name)}<div style="display:flex;flex-direction:column"><b style="font-size:14px">${esc(p.name)}</b><span class="note">${esc(p.tone ? 'Tông ' + p.tone + ' · ' : '')}${ago(p.createdAt)}</span></div></div>
<a href="/thu-vien/bai?id=${encodeURIComponent(d.id)}"><img src="${p.img}" alt="${esc(p.caption || 'Ảnh của ' + p.name)}" loading="lazy" style="width:100%;display:block;max-height:560px;object-fit:cover"></a>
<div style="padding:8px 12px 12px;display:flex;flex-direction:column;gap:4px"><div style="display:flex;align-items:center;gap:14px"><button type="button" class="heart" aria-pressed="false" aria-label="Thả tim"></button><a class="cm" href="/thu-vien/bai?id=${encodeURIComponent(d.id)}#binh-luan" style="display:inline-flex;align-items:center;gap:6px;min-height:40px;color:var(--ink);font-weight:700;text-decoration:none"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg><span>…</span></a></div>${p.caption ? `<span style="font-size:14px">${esc(p.caption)}</span>` : ''}</div>`;
        feed.appendChild(el);
        wireLike($('.heart', el), d.id);
        cmtCount(d.id).then((n) => { $('.cm span', el).textContent = n; });
      });
      last = snap.docs[snap.docs.length - 1] || last;
      done = snap.size < 8; more.hidden = done; more.disabled = false;
    };
    more.onclick = load;
    A.onAuthStateChanged(auth, (u) => { user = u; });
    load().catch((e) => { feed.innerHTML = '<p class="note">Chưa tải được Thư viện. Thử lại sau nhé.</p>'; console.error(e); });
  }

  // ---- một bài ----
  const post = $('#post');
  if (post) {
    const pid = new URLSearchParams(location.search).get('id');
    const cmts = $('#cmts'), cbox = $('#cbox');
    const renderPost = async () => {
      const d = pid && await F.getDoc(F.doc(db, 'posts', pid));
      if (!d || !d.exists() || !okImg(d.data().img)) { post.innerHTML = '<p class="note">Ảnh này không còn nữa.</p>'; cbox.hidden = true; return null; }
      const p = d.data();
      document.title = 'Ảnh của ' + p.name + ' · Thư viện A Chề Camera';
      post.innerHTML = `<div style="display:flex;align-items:center;gap:10px;margin-bottom:10px">${avatar(p.photo, p.name)}<div style="display:flex;flex-direction:column;flex:1"><b>${esc(p.name)}</b><span class="note">${esc(p.tone ? 'Tông ' + p.tone + ' · ' : '')}${ago(p.createdAt)}</span></div><span id="pDel"></span></div>
<img src="${p.img}" alt="${esc(p.caption || 'Ảnh của ' + p.name)}" style="width:100%;border-radius:16px;display:block">
<div style="display:flex;align-items:center;gap:14px;margin-top:6px"><button type="button" class="heart" aria-pressed="false" aria-label="Thả tim"></button></div>${p.caption ? `<p style="margin:0">${esc(p.caption)}</p>` : ''}`;
      wireLike($('.heart', post), pid);
      return p;
    };
    const renderCmts = async () => {
      const snap = await F.getDocs(F.query(F.collection(db, 'posts', pid, 'comments'), F.orderBy('createdAt', 'asc'), F.limit(200)));
      $('#cCount').textContent = snap.size;
      cmts.innerHTML = snap.empty ? '<p class="note">Chưa có bình luận.</p>' : '';
      snap.forEach((d) => {
        const c = d.data();
        const el = document.createElement('div'); el.style.cssText = 'display:grid;grid-template-columns:34px minmax(0,1fr) auto;gap:10px;align-items:start';
        el.innerHTML = `${avatar(c.photo, c.name)}<div><b style="font-size:14px">${esc(c.name)}</b> <span class="note">${ago(c.createdAt)}</span><p style="margin:2px 0 0;font-size:14px;white-space:pre-wrap">${esc(c.text)}</p></div>`;
        if (isGoogle() && (c.uid === user.uid || isAdmin())) {
          const b = document.createElement('button'); b.type = 'button'; b.className = 'lnk'; b.textContent = 'Xoá';
          b.onclick = async () => { await F.deleteDoc(F.doc(db, 'posts', pid, 'comments', d.id)); renderCmts(); };
          el.appendChild(b);
        }
        cmts.appendChild(el);
      });
    };
    let p = null;
    A.onAuthStateChanged(auth, async (u) => {
      user = u;
      if (!p) p = await renderPost().catch(() => null);
      if (!p) return;
      const del = $('#pDel');
      del.innerHTML = '';
      if (isGoogle() && (p.uid === user.uid || isAdmin())) {
        const b = document.createElement('button'); b.type = 'button'; b.className = 'lnk'; b.textContent = 'Xoá ảnh';
        b.onclick = async () => { if (b.dataset.sure) { await F.deleteDoc(F.doc(db, 'posts', pid)); location.href = '/thu-vien'; } else { b.dataset.sure = 1; b.textContent = 'Bấm lần nữa để xoá'; } };
        del.appendChild(b);
      }
      authBox($('#cAuth'), 'Đăng nhập Google để bình luận. Thả tim thì không cần.');
      $('#cForm').hidden = !isGoogle();
      renderCmts().catch(console.error);
    });
    $('#cForm').onsubmit = async (e) => {
      e.preventDefault();
      const t = $('#cText').value.trim(); if (!t || !isGoogle()) return;
      const btn = $('#cForm button'); btn.disabled = true;
      try {
        await F.addDoc(F.collection(db, 'posts', pid, 'comments'), { uid: user.uid, name: (user.displayName || 'Khách').slice(0, 60), photo: user.photoURL || '', text: t.slice(0, 500), createdAt: F.serverTimestamp() });
        $('#cText').value = ''; await renderCmts();
      } catch (er) { alertBox($('#cAuth'), 'Chưa gửi được bình luận.'); console.error(er); }
      btn.disabled = false;
    };
  }

  // ---- đăng ảnh ----
  const share = $('#share');
  if (share) {
    let data = null;
    try { data = JSON.parse(sessionStorage.getItem('ache_share') || 'null'); } catch (e) {}
    if (!data || !okImg(data.img)) {
      share.innerHTML = '<div class="box" style="display:flex;flex-direction:column;gap:10px"><b>Chưa có ảnh để khoe</b><span class="note">Vào Chỉnh màu, chỉnh xong rồi bấm “Khoe lên Thư viện”.</span><a class="btn" href="/chinh-mau">Mở Chỉnh màu</a></div>';
    } else {
      $('#sImg').src = data.img; $('#sTone').textContent = data.tone ? 'Tông ' + data.tone : 'Ảnh vừa chỉnh';
      A.onAuthStateChanged(auth, (u) => {
        user = u;
        authBox($('#sAuth'), 'Đăng nhập Google để đăng ảnh. Tên và ảnh đại diện Google sẽ hiện cạnh ảnh của bạn.');
        $('#sForm').hidden = !isGoogle();
      });
      $('#sForm').onsubmit = async (e) => {
        e.preventDefault(); if (!isGoogle()) return;
        const btn = $('#sForm button'); btn.disabled = true; btn.textContent = 'Đang đăng…';
        try {
          const ref = await F.addDoc(F.collection(db, 'posts'), { uid: user.uid, name: (user.displayName || 'Khách').slice(0, 60), photo: user.photoURL || '', img: data.img, tone: String(data.tone || '').slice(0, 40), caption: $('#sCap').value.trim().slice(0, 300), createdAt: F.serverTimestamp() });
          sessionStorage.removeItem('ache_share');
          location.href = '/thu-vien/bai?id=' + encodeURIComponent(ref.id);
        } catch (er) { btn.disabled = false; btn.textContent = 'Đăng lên Thư viện'; alertBox($('#sAuth'), 'Chưa đăng được ảnh. Thử lại nhé.'); console.error(er); }
      };
    }
  }
}
