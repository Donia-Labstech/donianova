// RSS feed with today's comparison, for Zapier "RSS by Zapier -> Facebook Pages".
// One item per day (guid = date + category), cached at the edge until the next UTC midnight,
// so DeepSeek is called about once a day.
const daily = require('./daily.js');
const SITE = 'https://nova.donialabstech.online';

// /go?u=<affiliate link>&i=<image>&t=<title>: a small page on our domain that Facebook can read
// (big product image, title), then sends the visitor straight to AliExpress. Only AliExpress links/images.
const OK_LINK = /^https:\/\/(s\.click\.aliexpress\.com|[a-z]+\.aliexpress\.com|donianova\.vercel\.app)\//;
const OK_IMG = /^https:\/\/([a-z0-9-]+\.)*(aliexpress-media\.com|alicdn\.com|aliexpress\.com)\//;
function goPage(q, res) {
  const u = OK_LINK.test(q.u || '') ? q.u : `${SITE}/ar/deals/`;
  const img = OK_IMG.test(q.i || '') ? q.i : `${SITE}/img/og.jpg`;
  const t = String(q.t || 'DoniaNova · اختيار اليوم').slice(0, 160);
  const d = String(q.d || 'مقارنة يومية صادقة: الأعلى تقييماً والأكثر مبيعاً بأفضل سعر على علي إكسبريس').slice(0, 300);
  const e = (x) => daily.esc(x).replace(/"/g, '&quot;').replace(/'/g, '&#39;'), self = `${SITE}/go/?` + new URLSearchParams({ u, i: img, t }).toString();
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.setHeader('Cache-Control', 'public, s-maxage=86400');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.status(200).send(`<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>${e(t)}</title><meta name="viewport" content="width=device-width,initial-scale=1">
<meta property="og:type" content="website"><meta property="og:site_name" content="DoniaNova">
<meta property="og:title" content="${e(t)}"><meta property="og:description" content="${e(d)}">
<meta property="og:url" content="${e(self)}"><meta property="og:image" content="${e(img)}">
<meta property="og:image:width" content="800"><meta property="og:image:height" content="800">
<meta name="twitter:card" content="summary_large_image"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="1;url=${e(u)}">
<style>body{font-family:system-ui,sans-serif;background:#0b1020;color:#eef;text-align:center;padding:40px 16px}img{max-width:260px;border-radius:18px}a{color:#ffcf5c}</style>
</head><body><img src="${e(img)}" alt=""><h1 style="font-size:20px">${e(t)}</h1>
<p>جارٍ نقلك إلى علي إكسبريس… <a href="${e(u)}" rel="nofollow sponsored">اضغط هنا إن لم يتم النقل</a></p>
<script>setTimeout(function(){location.replace(${JSON.stringify(u).replace(/</g, '\\u003c')})},300)</script></body></html>`);
}

module.exports = async (req, res) => {
  if (req.query && req.query.go) return goPage(req.query, res);
  const now = new Date();
  const day = now.toISOString().slice(0, 10);
  const secsLeft = Math.max(300, Math.floor((Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1) - now) / 1000));
  let item = '';
  try {
    const t = await daily.buildToday();
    if (!t.skipped) {
      const title = (t.post.split('\n')[0] || 'مقارنة اليوم').replace(/[#*]/g, '').trim();
      const go = `${SITE}/go/?` + new URLSearchParams({ u: t.winner.link, i: t.winner.img || '', t: title }).toString();
      item = `<item><title>${daily.esc(title)}</title><link>${daily.esc(go)}</link>` +
        `<guid isPermaLink="false">donianova-${day}-${t.niche}</guid><pubDate>${now.toUTCString()}</pubDate>` +
        `<description>${daily.esc(t.message)}</description>` +
        (t.winner.img ? `<enclosure url="${daily.esc(t.winner.img)}" type="image/jpeg" length="1"/>` +
          `<media:content url="${daily.esc(t.winner.img)}" medium="image" type="image/jpeg"/><media:thumbnail url="${daily.esc(t.winner.img)}"/>` : '') +
        `</item>`;
    }
  } catch (e) { /* empty feed on failure: Zapier simply posts nothing that day */ }
  res.setHeader('Content-Type', 'application/rss+xml; charset=utf-8');
  res.setHeader('Cache-Control', item ? `s-maxage=${secsLeft}` : 's-maxage=300');
  res.status(200).send(`<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>DoniaNova · مقارنة اليوم</title><link>${SITE}/ar/deals/</link>
<description>مقارنة يومية صادقة لمنتجات التقنية من علي إكسبريس</description><language>ar</language>${item}</channel></rss>`);
};
