// DoniaNova Telegram bot (webhook).
// Env: TELEGRAM_BOT_TOKEN (from @BotFather), CRON_SECRET (already set), optional TELEGRAM_CHANNEL (e.g. @donianova_deals)
// One-time setup: open /api/telegram?setup=1&key=CRON_SECRET
const crypto = require('crypto');
const products = require('./products.js');
const ali = require('./_ali.js');
const NAMES = require('./_names.js');
const SITE = 'https://nova.donialabstech.online';
const TG = m => `https://api.telegram.org/bot${process.env.TELEGRAM_BOT_TOKEN}/${m}`;
// derived from the bot token (stable), so changing CRON_SECRET never breaks the bot
const hookSecret = () => crypto.createHash('sha256').update('tg-hook:' + (process.env.TELEGRAM_BOT_TOKEN || '')).digest('hex').slice(0, 48);

async function api(method, body) {
  const r = await fetch(TG(method), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(20000) });
  return r.json();
}
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// Featured sections shown as buttons
const MENU = ['qrscan', 'wcharge', 'headphone', 'barcode', 'ssd', 'projector', 'translator', 'powerbank', 'audio', 'board', 'charger', 'actioncam', 'travel'];
function menuKeyboard() {
  const rows = [];
  for (let i = 0; i < MENU.length; i += 2) rows.push(MENU.slice(i, i + 2).map(k => ({ text: NAMES.ar[k] || k, callback_data: 'cat:' + k })));
  rows.unshift([{ text: '🏆 مقارنة اليوم', callback_data: 'today' }]);
  rows.push([{ text: '🌐 كل الأقسام في الموقع', url: SITE + '/ar/deals/' }]);
  rows.push([{ text: '📢 قناة العروض اليومية', url: 'https://t.me/donianova_deals' }]);
  return { inline_keyboard: rows };
}

function caption(p) {
  const price = Number(p.price) || 0, orig = Number(p.orig) || price;
  const off = orig > price ? Math.round((1 - price / orig) * 100) : 0;
  const trusted = off > 0 && off < 60;
  const lines = [`<b>${esc(p.title.slice(0, 120))}</b>`, '',
    `💰 <b>$${price}</b>` + (trusted ? `  <s>$${orig}</s>  (‑${off}%)` : ''),
    (p.rating ? `⭐ ${esc(p.rating)}` : '⭐ جديد') + (p.sold ? `   🛒 ${p.sold} مبيع` : '')];
  return lines.join('\n');
}

async function sendProducts(chat, items, title) {
  const top = items.slice(0, 4);
  if (!top.length) return api('sendMessage', { chat_id: chat, text: 'لم أجد نتائج مناسبة 😕 جرّب كلمة أبسط، أو اختر قسماً:', reply_markup: menuKeyboard() });
  await api('sendMessage', { chat_id: chat, text: title, parse_mode: 'HTML' });
  const links = await Promise.all(top.map(p => ali.shortLink(p.id)));
  for (let i = 0; i < top.length; i++) {
    const p = top[i], link = links[i] || SITE + '/ar/deals/';
    await api('sendPhoto', { chat_id: chat, photo: p.img, caption: caption(p), parse_mode: 'HTML',
      reply_markup: { inline_keyboard: [[{ text: '🛒 اطلبه الآن', url: link }]] } });
  }
  return api('sendMessage', { chat_id: chat, text: '🔎 ابحث عن منتج آخر بكتابة اسمه، أو اختر قسماً:', reply_markup: menuKeyboard() });
}

// The first call of the day builds the comparison (AliExpress + DeepSeek) and can be slow,
// so each wait is capped: a hung request must never eat the whole function time.
async function getToday() {
  for (const ms of [90000, 30000]) {
    try {
      const r = await fetch(SITE + '/api/today/', { headers: { 'cache-control': 'no-cache' }, signal: AbortSignal.timeout(ms) });
      if (r.ok) { const t = await r.json(); if (t && t.winner && t.post) return t; }
    } catch (e) {}
  }
  try { // fallback: build it here directly
    const t = await require('./daily.js').buildToday();
    if (t && !t.skipped && t.winner && t.post) return t;
  } catch (e) {}
  return null;
}

// returns {ok:true} only when the real comparison photo was sent
async function sendToday(chat, isChannel) {
  const t = await getToday();
  if (!t) {
    if (!isChannel) await api('sendMessage', { chat_id: chat, text: 'مقارنة اليوم قيد التحضير، حاول بعد قليل 🙏' });
    return { ok: false, description: 'مقارنة اليوم غير جاهزة بعد' };
  }
  const markup = { inline_keyboard: [[{ text: '🛒 اطلب اختيار اليوم', url: t.winner.link }], [{ text: '🔎 قارن القسم كاملاً', url: `${SITE}/ar/deals/#${t.niche}` }]] };
  let r = await api('sendPhoto', { chat_id: chat, photo: t.winner.img, caption: esc(t.post).slice(0, 1000), parse_mode: 'HTML', reply_markup: markup });
  if (!r || !r.ok) r = await api('sendMessage', { chat_id: chat, text: esc(t.post).slice(0, 3800), parse_mode: 'HTML', reply_markup: markup });
  return r;
}

const WELCOME = '👋 أهلاً بك في <b>DoniaNova</b>\n\nأساعدك تختار أجهزة التقنية والتعليم والسفر من علي إكسبريس <b>بأرقام حقيقية</b>: السعر، التقييم، والمبيعات.\n\n✍️ اكتب اسم أي منتج (مثلاً: <i>قارئ باركود</i> أو <i>SSD 1TB</i>)\n👇 أو اختر قسماً:';

// Point Telegram to this endpoint (idempotent; it can only ever point to our own URL).
async function ensureWebhook() {
  await api('setMyCommands', { commands: [
    { command: 'start', description: 'البداية والأقسام' }, { command: 'today', description: 'مقارنة اليوم' }, { command: 'deals', description: 'تصفّح الأقسام' }] });
  return api('setWebhook', { url: SITE + '/api/telegram/', secret_token: hookSecret(), allowed_updates: ['message', 'callback_query'] });
}

module.exports = async (req, res) => {
  const q = req.query || {};
  const key = process.env.CRON_SECRET;
  // public link used by the site: redirect to the bot's t.me page
  if (q.go) {
    let to = SITE + '/ar/';
    try {
      if (process.env.TELEGRAM_BOT_TOKEN) {
        const me = await api('getMe', {}); if (me.result && me.result.username) to = 'https://t.me/' + me.result.username;
        await ensureWebhook();   // self-setup: no secret link needed
      }
    } catch (e) {}
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('Location', to);
    return res.status(302).end();
  }
  if (!process.env.TELEGRAM_BOT_TOKEN) return res.status(500).json({ error: 'missing TELEGRAM_BOT_TOKEN' });

  // one-time webhook setup
  if (q.setup) {
    if (!key || q.key !== key) return res.status(401).json({ error: 'unauthorized' });
    const a = await api('setWebhook', { url: SITE + '/api/telegram/', secret_token: hookSecret(), allowed_updates: ['message', 'callback_query'] });
    const b = await api('setMyCommands', { commands: [
      { command: 'start', description: 'البداية والأقسام' }, { command: 'today', description: 'مقارنة اليوم' }, { command: 'deals', description: 'تصفّح الأقسام' }] });
    const me = await api('getMe', {});
    return res.status(200).json({ webhook: a, commands: b, bot: me.result && me.result.username });
  }

  // daily post to a channel (Vercel Cron)
  if (q.daily) {
    if (!key || (req.headers.authorization !== 'Bearer ' + key && q.key !== key)) {
      console.log('tg-daily ' + JSON.stringify({ ok: false, error: key ? 'unauthorized' : 'no CRON_SECRET', ua: String(req.headers['user-agent'] || '').slice(0, 40) }));
      return res.status(401).json({ error: 'unauthorized' });
    }
    if (!process.env.TELEGRAM_CHANNEL) { console.log('tg-daily ' + JSON.stringify({ ok: false, error: 'no channel' })); return res.status(200).json({ skipped: 'no channel' }); }
    // one retry after a short pause: AliExpress / DeepSeek / Telegram can fail transiently
    // a deadline below maxDuration (300s in vercel.json) so the log line below is always written
    const started = Date.now(), DEADLINE = 270000;
    const timeLeft = () => DEADLINE - (Date.now() - started);
    let r = null, tries = 0;
    for (; tries < 2; tries++) {
      let timer;
      const timeout = new Promise(f => { timer = setTimeout(() => f({ ok: false, description: 'timeout after ' + Math.round((Date.now() - started) / 1000) + 's' }), Math.max(1000, timeLeft())); });
      try { r = await Promise.race([sendToday(process.env.TELEGRAM_CHANNEL, true), timeout]); } catch (e) { r = { ok: false, description: String(e.message || e) }; }
      clearTimeout(timer);
      if (r && r.ok) break;
      if (tries === 0) { if (timeLeft() < 120000) { tries++; break; } await new Promise(f => setTimeout(f, 15000)); }
    }
    // one greppable line per run, read by the daily monitor (Vercel runtime logs)
    console.log('tg-daily ' + JSON.stringify({ ok: !!(r && r.ok), tries: tries + (r && r.ok ? 1 : 0), error: r && !r.ok ? (r.description || 'unknown') : undefined, msg: r && r.result && r.result.message_id, secs: Math.round((Date.now() - started) / 1000) }));
    return res.status(200).json(r);
  }

  // webhook updates from Telegram
  if (req.headers['x-telegram-bot-api-secret-token'] !== hookSecret()) return res.status(401).end();
  const u = req.body || {};
  try {
    if (u.callback_query) {
      const cq = u.callback_query, chat = cq.message.chat.id, data = cq.data || '';
      await api('answerCallbackQuery', { callback_query_id: cq.id });
      if (data === 'today') await sendToday(chat);
      else if (data.startsWith('cat:') && products.NICHES[data.slice(4)]) {
        const n = data.slice(4);
        await sendProducts(chat, await products.nicheItems(n, 'ar'), `🔥 أفضل عروض <b>${esc(NAMES.ar[n] || n)}</b> الآن:`);
      }
    } else if (u.message && u.message.text) {
      const chat = u.message.chat.id, text = u.message.text.trim();
      if (/^\/start|^\/deals/.test(text)) await api('sendMessage', { chat_id: chat, text: WELCOME, parse_mode: 'HTML', reply_markup: menuKeyboard() });
      else if (/^\/today/.test(text)) await sendToday(chat);
      else if (/^\/post/.test(text)) {
        // owner-only: publish today's comparison to the channel now (checked against channel admins)
        const ch = process.env.TELEGRAM_CHANNEL;
        if (!ch) { await api('sendMessage', { chat_id: chat, text: '⚠️ لم يُضبط TELEGRAM_CHANNEL في Vercel بعد.' }); }
        else {
          const m = await api('getChatMember', { chat_id: ch, user_id: u.message.from.id });
          const st = m.result && m.result.status;
          if (st === 'creator' || st === 'administrator') {
            const r = await sendToday(ch, true);
            await api('sendMessage', { chat_id: chat, text: r && r.ok ? '✅ نُشرت مقارنة اليوم في ' + ch : '❌ تعذّر النشر: ' + ((r && r.description) || (m && m.description) || 'خطأ غير معروف') });
          } else {
            await api('sendMessage', { chat_id: chat, text: m.ok ? '⛔ هذا الأمر لمشرفي القناة فقط.' : '❌ لا أستطيع الوصول إلى ' + ch + ': ' + (m.description || '') + '\nتأكد أن البوت مشرف في القناة وأن الاسم صحيح.' });
          }
        }
      }
      else if (text.length >= 2 && text.length <= 80) {
        await api('sendChatAction', { chat_id: chat, action: 'typing' });
        const { items } = await products.searchText(text, 'ar');
        await sendProducts(chat, items, `🔎 نتائج «${esc(text)}» — الأكثر مبيعاً والأعلى تقييماً:`);
      }
    }
  } catch (e) { /* never make Telegram retry forever */ }
  return res.status(200).json({ ok: true });
};
