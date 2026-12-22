// Nhận thông tin khách để lại ở trang Tư vấn và báo về Telegram của A Chề.
// Cần đặt 2 biến môi trường trên Vercel: TELEGRAM_BOT_TOKEN và TELEGRAM_CHAT_ID.
// OPEN = false: tạm tắt nhận tư vấn (đồng bộ với TUVAN_ON trong tools/build.py).
const OPEN = false;
module.exports = async (req, res) => {
  if (!OPEN) { res.status(503).json({ ok: false, error: 'closed' }); return; }
  if (req.method !== 'POST') { res.status(405).json({ ok: false }); return; }
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  const clip = (v) => String(v || '').trim().slice(0, 200);
  if (b.hp) { res.status(200).json({ ok: true }); return; } // bẫy spam
  const phone = clip(b.phone);
  if (!/^[0-9+ .]{9,15}$/.test(phone)) { res.status(400).json({ ok: false, error: 'phone' }); return; }
  const token = process.env.TELEGRAM_BOT_TOKEN, chat = process.env.TELEGRAM_CHAT_ID;
  if (!token || !chat) { res.status(503).json({ ok: false, error: 'not_configured' }); return; }
  const digits = phone.replace(/\D/g, '');
  const text = 'Khách mới cần tư vấn\n' +
    'Zalo: ' + phone + '\n' +
    'Đã dùng: ' + (clip(b.used) || '-') + '\n' +
    'Muốn mua: ' + (clip(b.want) || '-') + '\n' +
    'Nhu cầu: ' + (clip(b.needs) || '-');
  try {
    const r = await fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ chat_id: chat, text, reply_markup: { inline_keyboard: [[{ text: 'Mở Zalo khách', url: 'https://zalo.me/' + digits }]] } })
    });
    res.status(r.ok ? 200 : 502).json({ ok: r.ok });
  } catch (e) { res.status(502).json({ ok: false }); }
};
