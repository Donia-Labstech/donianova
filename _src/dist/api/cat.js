// DoniaNova section pages: /ar/c/tvbox/ -> (rewrite) /api/cat?lang=ar&niche=tvbox
// Serves the pre-built page (_cat/<lang>/<niche>.html) with today's best products rendered
// into the HTML, so search engines see real content. Cached at the edge for 6 hours.
const fs = require('fs');
const path = require('path');
const products = require('./products.js');

const T = {
  ar: { go: '🛒 اشترِ الآن', sold: 'مبيع', off: 'خصم' },
  en: { go: '🛒 Buy now', sold: 'sold', off: 'off' },
  fr: { go: '🛒 Acheter', sold: 'vendus', off: 'de remise' }
};
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function readTpl(lang, niche) {
  for (const base of [path.join(__dirname, '..', '_cat'), path.join(process.cwd(), '_cat')]) {
    try { return fs.readFileSync(path.join(base, lang, niche + '.html'), 'utf8'); } catch (e) {}
  }
  return null;
}

function card(p, t, i) {
  const d = parseInt(String(p.discount || '0').replace(/[^0-9]/g, ''), 10) || 0;
  const orig = p.orig && p.orig !== p.price ? `<s>$${esc(p.orig)}</s>` : '';
  const off = d && d < 60 ? `<span class="off">-${d}%</span>` : '';
  const meta = [];
  if (+p.sold) meta.push(`${esc(p.sold)} ${t.sold}`);
  if (p.rating) meta.push(`★ ${esc(p.rating)}`);
  return `<article class="card deal"><a href="${esc(p.link)}" target="_blank" rel="sponsored nofollow noopener">`
    + `<img class="shot" src="${esc(p.img)}" alt="${esc(String(p.title || '').slice(0, 90))}" loading="${i < 4 ? 'eager' : 'lazy'}" width="350" height="350"></a>`
    + `<h3>${esc(p.title)}</h3><div class="priceRow"><b>$${esc(p.price)}</b>${orig}${off}</div>`
    + `<div class="meta">${meta.join(' · ')}</div>`
    + `<div style="margin-top:auto"><a class="go buy" href="${esc(p.link)}" target="_blank" rel="sponsored nofollow noopener">${t.go}</a></div></article>`;
}

const RETIRED = new Set(['bpmonitor', 'thermo']);

module.exports = async (req, res) => {
  const q = req.query || {};
  const lang = ['ar', 'en', 'fr'].includes(q.lang) ? q.lang : 'en';
  const niche = String(q.niche || '').replace(/[^a-z0-9]/g, '');
  const tpl = products.NICHES[niche] ? readTpl(lang, niche) : null;
  if (!tpl) {
    // retired sections move permanently to the sections index; unknown ones are a real 404 (no soft-404 for Google)
    if (RETIRED.has(niche)) { res.setHeader('Location', `/${lang}/c/`); return res.status(301).end(); }
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    res.setHeader('Cache-Control', 'public, s-maxage=86400');
    const msg = { ar: ['الصفحة غير موجودة', 'تصفّح كل الأقسام'], en: ['Page not found', 'Browse all sections'], fr: ['Page introuvable', 'Voir toutes les rubriques'] }[lang];
    return res.status(404).send(`<!doctype html><html lang="${lang}"${lang === 'ar' ? ' dir="rtl"' : ''}><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 · DoniaNova</title></head><body style="font-family:system-ui;background:#140C3D;color:#fff;text-align:center;padding:60px 16px"><h1>${msg[0]}</h1><p><a style="color:#F2C266" href="/${lang}/c/">${msg[1]}</a></p></body></html>`);
  }
  let html = '';
  try {
    const items = (await products.nicheItems(niche, lang)).slice(0, 12);
    html = items.map((p, i) => card(p, T[lang], i)).join('');
  } catch (e) { /* the page's own script loads the products in the browser */ }
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.setHeader('Cache-Control', html ? 's-maxage=21600, stale-while-revalidate=86400' : 's-maxage=300');
  return res.status(200).send(tpl.replace('<!--DN-PRODUCTS-->', html));
};
