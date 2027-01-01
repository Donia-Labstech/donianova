// Previews only: the AliExpress keys live in the Production environment, so preview pages read the
// public API of the live site through this server-side pass-through. It answers nothing in production.
const ALLOWED = /^(products|trending|today|cat|feed)\/?$/;
module.exports = async (req, res) => {
  if (process.env.VERCEL_ENV === 'production' || req.method !== 'GET') return res.status(404).json({ error: 'not_found' });
  const q = Object.assign({}, req.query || {});
  const path = String(q.__p || '').replace(/[^a-z\/]/g, '');
  delete q.__p;
  if (!ALLOWED.test(path)) return res.status(404).json({ error: 'not_found' });
  try {
    const r = await fetch('https://nova.donialabstech.online/api/' + path.replace(/\/$/, '') + '/?' + new URLSearchParams(q).toString());
    res.setHeader('Cache-Control', 'no-store');
    return res.status(r.status).send(await r.text());
  } catch (e) {
    return res.status(502).json({ error: 'fetch_failed' });
  }
};
