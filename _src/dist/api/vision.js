// Image search: identify the product in a photo and return search keywords.
// Uses Google Gemini (vision) when GEMINI_API_KEY is set; otherwise answers 503 and the
// browser falls back to on-device recognition. The photo is never stored.
const MODEL = process.env.GEMINI_MODEL || 'gemini-2.5-flash';

// Voice search: transcribe a short spoken query (darija, Arabic, French, English). Audio is never stored.
const HITS = new Map();
function limited(req) {
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'x';
  const now = Date.now(), h = (HITS.get(ip) || []).filter(t => now - t < 10 * 60e3);
  h.push(now); HITS.set(ip, h);
  if (HITS.size > 5000) HITS.clear();
  return h.length > 20;
}
async function voice(body, key, req, res) {
  if (limited(req)) return res.status(429).json({ error: 'rate' });
  const m = String(body.audio).match(/^data:(audio\/(?:webm|ogg|mp4|mpeg|aac|wav|x-m4a))(?:;[^,]*)?;base64,([A-Za-z0-9+/=]+)$/);
  if (!m || m[2].length > 1000000) return res.status(400).json({ error: 'bad_audio' });
  const mime = m[1] === 'audio/x-m4a' ? 'audio/mp4' : m[1];
  const prompt = [
    'This is a short voice message from a shopper on an online shopping guide (tech, health and travel products).',
    'The visitor is on the ' + ({ ar: 'Arabic', fr: 'French', en: 'English' })[['ar','fr','en'].includes(body.lang) ? body.lang : 'ar'] + ' version of the site and almost always speaks Arabic, Algerian/Maghrebi darija, French or English (never Russian or other languages).',
    'Transcribe exactly what is said, in the original language and script: Algerian or Maghrebi darija and Arabic in Arabic script, French in Latin script, English as is. Mixed languages are normal, keep them. Arabic and darija words must be written in Arabic letters, never in Latin letters.',
    'Do not translate, do not answer the question, do not add words. Fix only obvious spelling.',
    'Return JSON only: {"ok":true,"text":"<transcript>","lang":"ar|fr|en"}. If there is no clear speech, return {"ok":false}.'
  ].join('\n');
  try {
    const call = () => fetch(`https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent?key=${encodeURIComponent(key)}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ role: 'user', parts: [{ text: prompt }, { inline_data: { mime_type: mime, data: m[2] } }] }],
        generationConfig: { temperature: 0, maxOutputTokens: 300, responseMimeType: 'application/json', thinkingConfig: { thinkingBudget: 0 } }
      })
    }).then(r => r.json());
    let j = await call();
    if (j.error && /UNAVAILABLE|RESOURCE_EXHAUSTED|INTERNAL|50\d/.test(String(j.error.status || j.error.code))) { await new Promise(r => setTimeout(r, 900)); j = await call(); }
    if (j.error) return res.status(502).json({ error: 'gemini', status: j.error.status || j.error.code });
    const txt = (((j.candidates || [])[0] || {}).content || {}).parts ? j.candidates[0].content.parts.map(p => p.text || '').join('') : '';
    const out = JSON.parse((txt.match(/\{[\s\S]*\}/) || ['{}'])[0]);
    const text = String(out.text || '').replace(/[<>]/g, '').replace(/\s+/g, ' ').trim().slice(0, 200);
    if (!out.ok || text.length < 2 || /[\u0400-\u04FF\u4E00-\u9FFF\u3040-\u30FF\u0E00-\u0E7F]/.test(text)) return res.status(200).json({ ok: false });
    return res.status(200).json({ ok: true, text, lang: ['ar', 'fr', 'en'].includes(out.lang) ? out.lang : null });
  } catch (e) {
    return res.status(502).json({ error: 'upstream' });
  }
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ error: 'method' });
  const key = process.env.GEMINI_API_KEY;
  if (!key) return res.status(503).json({ error: 'no_vision' });
  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  body = body || {};
  const lang = ['ar', 'en', 'fr'].includes(body.lang) ? body.lang : 'ar';
  if (body.audio) return voice(body, key, req, res);
  const m = String(body.img || '').match(/^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/);
  if (!m || m[2].length > 1400000) return res.status(400).json({ error: 'bad_image' });

  const prompt = [
    'You help shoppers find a product on AliExpress from a photo.',
    'Identify the main product in the photo (type, key feature, brand only if clearly visible).',
    'Return JSON only: {"ok":true,"q":"<2-6 English AliExpress search keywords>","name":"<short product name in ' +
      ({ ar: 'Arabic', en: 'English', fr: 'French' })[lang] + '>","alts":[{"q":"...","name":"..."}, {"q":"...","name":"..."}]}',
    'alts = two other plausible matches (more generic or a close variant).',
    'If there is no recognisable product (person, landscape, document, unsafe content), return {"ok":false}.',
    'Never identify people. Never suggest weapons, drugs, spy or covert-surveillance devices.'
  ].join('\n');

  try {
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent?key=${encodeURIComponent(key)}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ role: 'user', parts: [{ text: prompt }, { inline_data: { mime_type: m[1], data: m[2] } }] }],
        generationConfig: { temperature: 0.2, maxOutputTokens: 800, responseMimeType: 'application/json', thinkingConfig: { thinkingBudget: 0 } }
      })
    });
    const j = await r.json();
    if (j.error) return res.status(502).json({ error: 'gemini', status: j.error.status || j.error.code, model: MODEL });
    const txt = (((j.candidates || [])[0] || {}).content || {}).parts ? j.candidates[0].content.parts.map(p => p.text || '').join('') : '';
    const out = JSON.parse((txt.match(/\{[\s\S]*\}/) || ['{}'])[0]);
    if (!out.ok || !out.q) return res.status(200).json({ ok: false });
    const clean = s => String(s || '').replace(/[<>]/g, '').slice(0, 80).trim();
    const BAN = /\bspy\b|hidden camera|covert|weapon|gun\b|knife|drug/i;
    const list = [{ q: clean(out.q), name: clean(out.name || out.q) }]
      .concat((out.alts || []).map(a => ({ q: clean(a.q), name: clean(a.name || a.q) })))
      .filter(x => x.q.length > 1 && !BAN.test(x.q)).slice(0, 3);
    if (!list.length) return res.status(200).json({ ok: false });
    return res.status(200).json({ ok: true, items: list });
  } catch (e) {
    return res.status(502).json({ error: 'upstream' });
  }
};
