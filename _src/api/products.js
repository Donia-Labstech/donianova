// DoniaNova — live deals endpoint: /api/products?niche=ssd&lang=ar
const ali = require('./_ali.js');

const NICHES = {
  // audio & phone
  audio:     'wireless earbuds ENC microphone',
  phone:     'magnetic phone holder stand',
  charger:   'GaN fast charger USB C 65W',
  powerbank: 'power bank 20000mAh fast charging',
  cable:     'USB C cable 100W fast charging',
  watch:     'smart watch bluetooth call',
  // storage & computer
  ssd:       'external portable SSD 1TB solid state drive',
  hdd:       'external hard drive 1TB USB 3.0 portable HDD',
  flash:     'USB flash drive 128GB metal',
  class:     'usb c hub HDMI',
  keyboard:  'foldable bluetooth keyboard',
  // business & security
  barcode:   'wireless barcode scanner 2D',
  rfid:      'RFID blocking card',
  tracker:   'bluetooth tracker tag',
  car:       'OBD2 scanner',
  // teaching
  board:     'LCD writing tablet',
  presenter: 'wireless presenter laser pointer',
  webcam:    'webcam 1080p microphone',
  mic:       'wireless lavalier microphone',
  // recording & camera
  recorder:  'digital voice recorder',
  ringlight: 'ring light tripod phone',
  gimbal:    'phone gimbal stabilizer',
  actioncam: 'action camera 4K',
  // translation
  translator:'AI voice translator device',
  transbuds: 'translation earbuds AI translator',
  scanpen:   'translation scanning pen',
  // memory
  microsd:   'micro SD card 128GB',
  cardreader:'USB C SD card reader',
  // display (data show)
  projector: 'mini projector portable',
  projscreen:'portable projector screen',
  hdmiwifi:  'wireless HDMI display dongle',
  monitor:   'portable monitor 15.6 inch',
  doccam:    'document camera visualizer',
  // business printing
  labelprn:  'thermal label printer',
  receiptprn:'bluetooth thermal receipt printer',
  // travel
  travel:    'universal travel adapter',
  luggage:   'digital luggage scale',
  organizer: 'electronics organizer travel bag',
  // wireless world
  qrscan:    'wireless QR code scanner bluetooth 2D handheld',
  ringscan:  'wearable ring barcode scanner bluetooth',
  wmouse:    'wireless mouse rechargeable silent bluetooth',
  wcombo:    'wireless keyboard mouse combo',
  wcharge:   '3 in 1 magnetic wireless charger stand',
  btspeaker: 'portable bluetooth speaker waterproof',
  headphone: 'wireless bluetooth headphones noise cancelling over ear',
  btreceiver:'bluetooth 5.3 audio receiver transmitter',
  carplay:   'wireless carplay android auto adapter',
  wifi:      'USB WiFi adapter dual band 5GHz',
  extender:  'WiFi range extender repeater',
  // 🔥 trending: what buyers want most right now
  smartring: 'smart ring health tracker sleep heart rate',
  dashcam:   'dash cam front rear 4K wifi',
  seccam:    'wifi security camera outdoor 4MP night vision',
  ledstrip:  'smart LED strip lights RGB app music',
  carvac:    'cordless car vacuum cleaner portable powerful',
  gamepad:   'wireless game controller bluetooth phone PC',
  massager:  'massage gun deep tissue portable',
  trimmer:   'hair trimmer men cordless professional',
  toothbrush:'sonic electric toothbrush rechargeable',
  neckfan:   'portable neck fan rechargeable bladeless',
  // 📱💻 smart devices
  smartphone:'smartphone global version',
  rugged:    'rugged smartphone global version',
  tablet:    'android tablet 11 inch wifi',
  kidstab:   'kids tablet 8 inch',
  ereader:   'ebook reader e-ink',
  laptop:    'laptop 15.6 inch intel SSD',
  minipc:    'mini PC intel N100',
  // 📺🖨️ TV & printers
  tvbox:     'android tv box 4K',
  tvstick:   'android tv stick 4K',
  airmouse:  'air mouse voice remote control',
  inkjet:    'wifi color inkjet printer',
  a4print:   'portable A4 thermal printer',
  photoprn:  'mini photo printer bluetooth',
  // 🩺 health & wellness
  neckmassager: 'neck shoulder massager electric heat',
  scale:     'smart body fat scale bluetooth app',
  oximeter:  'fingertip pulse oximeter',
  sleepmask: 'bluetooth sleep mask headphones',
  posture:   'posture corrector back brace adjustable',
  flosser:   'water flosser cordless rechargeable',
  eyemassager: 'eye massager heat bluetooth',
  // 🧳 travel & bags
  suitcase:  'hardside suitcase spinner wheels 20 inch',
  travelbp:  'travel backpack anti theft USB charging laptop',
  packcubes: 'packing cubes travel organizer set',
  tsalock:   'TSA luggage lock combination',
  neckpillow: 'memory foam travel neck pillow',
  // 🌙 Ramadan, 🏠 smart home, 🚗 car (Dec 2026)
  tasbih: 'digital tasbih counter ring smart zikr',
  azanclock: 'azan clock',
  quranspk: 'quran speaker',
  ramlight: 'ramadan lantern LED decoration lights',
  kidsquran: 'kids quran learning machine arabic educational',
  smartplug: 'wifi smart plug',
  smartbulb: 'smart bulb',
  irremote: 'tuya ir remote',
  doorbell: 'wifi video doorbell camera wireless',
  smartlock: 'smart door lock fingerprint app',
  tireinflator: 'cordless tire inflator portable air compressor digital',
  jumpstarter: 'car jump starter',
  carhud: 'head up display car',
  carcharger: 'car charger usb c'
};

// Never list spy / covert-surveillance gear (illegal in many countries, against our values)
const BANNED = /\bspy\b|hidden (camera|recorder)|covert|eavesdrop|wiretap|bug detector|تجسس|الجاسوس|جاسوس|تنصت|مخفي|خفية/i;

// Per-niche guards: drop accessories that match the keywords but are not the product itself
const ACCESSORY = /enclosure|case|adapter|caddy|حافظة|علبة|الضميمة|محول|صندوق|غلاف|حاوية/i;
const PHONE_KEEP = /phone|smartphone|mobile|هاتف|جوال|موبايل/i;
const PHONE_DROP = /\bivmi\b|1[5-9] ?pro ?max|s ?2\d ultra|\bcase\b|cover|protector|film|glass|tempered|holder|stand|lens|cable|charger|battery|housing|lcd|display assembly|replacement|parts|dummy|model toy|غلاف|واقي|زجاج|حامل|كابل|شاحن|بطارية|شاشة بديلة/i;
const TAB_KEEP = /tablet|\bpad\b|tab\b|لوح|تابلت/i;
const TAB_DROP = /headrest|car monitor|car tablet|\bcase\b|cover|protector|film|glass|stylus only|pen only|\bstand\b|holder|\bbag\b|sleeve|lcd writing|writing (tablet|board)|drawing tablet|graphics tablet|replacement|غلاف|واقي|حامل|حقيبة|كتابة/i;
const TV_DROP = /ambient|backlight|led strip|sync box|ws2812|replacement|remote control for|bracket|mount|holder|\bcase\b|cover|cable only|antenna|حامل|غطاء/i;
const PRN_DROP = /edible|food|coffee|latte|cake|sublimation|\bdtf\b|\bfor (hp|epson|canon|brother)\b|compatible (with|for)|(cartridge|ink|paper|toner) for|refill|toner|ribbon|print ?head|nozzle|spare|parts|^\d+ ?(rolls?|pcs|pack)|خرطوشة|إعادة تعبئة|رأس الطباعة/i;
const WIRED =/\bwired\b|(?<!لا)سلكي/i;
const RULES = {
  smartring:{ min: 15, keep: /ring|خاتم/i, drop: /sizer|charger only|case|box|مقاس/i },
  dashcam:  { min: 15, drop: /mount|holder|cable|card only|حامل|كابل/i },
  seccam:   { min: 12, drop: /\bspy\b|hidden|mini spy|bracket|mount only|حامل/i },
  ledstrip: { min: 4, keep: /led|strip|light|شريط|إضاءة|اضاءة/i },
  carvac:   { min: 12, keep: /vacuum|مكنسة/i, drop: /filter|hepa|brush head|nozzle|فلتر/i },
  gamepad:  { min: 8, keep: /controller|gamepad|joystick|يد تحكم|ذراع/i, drop: /trigger|grip only|skin|sticker|case|cap|غطاء/i },
  massager: { min: 12, keep: /massage|massager|مدلك|تدليك/i, drop: /head only|heads|attachment|رؤوس/i },
  trimmer:  { min: 6, keep: /trimmer|clipper|shaver|ماكينة|حلاقة|تشذيب/i, drop: /blade only|replacement|guard comb|شفرة بديلة/i },
  toothbrush:{ min: 8, keep: /toothbrush|فرشاة/i, drop: /head|heads|replacement|رؤوس|بديلة/i },
  neckfan:  { min: 5, keep: /fan|مروحة/i },
  qrscan:   { min: 12, keep: /scanner|reader|ماسح|قارئ/i, drop: /\bwired\b|stand only|holder only|cradle only/i },
  ringscan: { min: 15, keep: /ring|finger|wearable|خاتم|إصبع|اصبع/i },
  wmouse:   { min: 4, drop: /pad\b|mat\b|mouse ?pad|\bwired\b|لوحة ماوس|(?<!لا)سلكي/i },
  wcombo:   { min: 10, keep: /mouse|combo|ماوس|فأرة|فارة|مجموعة/i, drop: /keycaps?|key ?cap|أغطية مفاتيح|\bwired\b|(?<!لا)سلكي/i },
  wcharge:  { min: 8, keep: /wireless|magnetic|magsafe|qi|لاسلكي|مغناطيس/i, drop: /case|cable only|غطاء|حافظة/i },
  btspeaker:{ min: 8, drop: /case|bag|cable|حقيبة|غطاء/i },
  headphone:{ min: 10, drop: /ear ?pads?|cushion|case|stand|وسادة|حامل|غطاء/i },
  btreceiver:{ min: 3 },
  carplay:  { min: 15, drop: /cable only|holder|حامل/i },
  wifi:     { min: 3, keep: /wi-?fi|wireless|لاسلكي|واي ?فاي/i },
  extender: { min: 6, keep: /extender|repeater|booster|موسع|مكرر|مقوي/i },
  ssd:      { min: 20, drop: ACCESSORY },
  hdd:      { min: 20, drop: ACCESSORY },
  flash:    { min: 3 },
  barcode:  { min: 8 },
  watch:    { min: 8, drop: /strap|band|protector|سوار|حزام|واقي/i },
  projector:{ min: 25, drop: /screen|bracket|mount|شاشة عرض|حامل/i },
  webcam:   { min: 6, drop: /cover|غطاء/i },
  keyboard: { min: 6 },
  powerbank:{ min: 6, drop: ACCESSORY },
  board:    { min: 3 },
  recorder: { min: 8, drop: /case|bag|حقيبة|غطاء/i },
  ringlight:{ min: 4 },
  gimbal:   { min: 12, keep: /gimbal|stabili[sz]er|osmo|مثبت|جيمبال/i },
  actioncam:{ min: 25, drop: /mount|case|strap|battery|memory card|micro ?sd|tf card|sd card|حامل|بطارية|حزام|بطاقة ذاكرة|مايكرو/i, keep: /camera|cam\b|كاميرا|osmo|gopro|insta360/i },
  translator:{ min: 15, drop: /case|bag|protector|حقيبة|غطاء|واقي/i },
  transbuds:{ min: 8 },
  scanpen:  { min: 15, drop: /refill|case|غطاء/i },
  microsd:  { min: 5, drop: /reader|قارئ|\b(64|128|256|512) ?MB\b/i, keep: /sandisk|samsung|kingston|lexar|netac|kioxia|pny|team ?group|transcend|sandisk|سانديسك|سامسونج|كينغستون|ليكسار|نيتاك/i },
  cardreader:{ min: 2 },
  projscreen:{ min: 8 },
  hdmiwifi: { min: 8 },
  monitor:  { min: 40, drop: /stand|case|bag|حامل|حقيبة|غطاء/i },
  doccam:   { min: 20 },
  labelprn: { min: 18, keep: /printer|maker|طابعة/i, drop: /^\d+ ?(rolls?|pcs|pack)|(paper|stickers?|labels?|rolls?|tape|ribbon) (for|only|compatible)|compatible (with|for)|refill|ribbon|cartridge|ورق ل|لفات/i },
  receiptprn:{ min: 18, drop: /paper|roll|ورق|لفة/i },
  smartphone:{ min: 60, keep: PHONE_KEEP, drop: PHONE_DROP },
  rugged:   { min: 80, keep: PHONE_KEEP, drop: PHONE_DROP },
  tablet:   { min: 60, keep: TAB_KEEP, drop: TAB_DROP },
  kidstab:  { min: 35, keep: TAB_KEEP, drop: TAB_DROP },
  ereader:  { min: 50, keep: /e-?ink|e-?book|e-?reader|reader|قارئ|كتب|حبر/i, drop: /case|cover|sleeve|protector|film|غلاف|واقي/i },
  laptop:   { min: 150, keep: /laptop|notebook|ultrabook|لابتوب|حاسوب|كمبيوتر محمول/i, drop: /dual-?screen|foldable display|portable monitor|ps[45]\b|\bfor (laptop|notebook|macbook)|stand|bag|sleeve|\bcase\b|cooling pad|cooler|skin|sticker|replacement|adapter|charger|keyboard cover|حامل|حقيبة|غلاف|تبريد|شاحن/i },
  minipc:   { min: 90, keep: /mini ?pc|computer|كمبيوتر|حاسوب/i, drop: /\bcase\b|bracket|mount|stand|cable|حامل|كابل/i },
  tvbox:    { min: 15, max: 150, keep: /tv ?box|box|android tv|تلفاز|تلفزيون|بوكس/i, drop: TV_DROP },
  tvstick:  { min: 15, max: 150, keep: /stick|dongle|ستيك|عصا/i, drop: TV_DROP },
  airmouse: { min: 4, keep: /remote|air ?mouse|تحكم/i, drop: /cover|\bcase\b|silicone|sleeve|غطاء|حافظة/i },
  inkjet:   { min: 50, keep: /printer|طابعة/i, drop: PRN_DROP },
  a4print:  { min: 30, keep: /printer|طابعة/i, drop: PRN_DROP },
  photoprn: { min: 15, keep: /(photo|picture|صور).*(printer|طابعة)|(printer|طابعة).*(photo|picture|صور)/i, drop: /\bA4\b|shipping label|zink paper|printer paper|\d+ ?sheets|photo paper(?! printer)|cartridge|refill|ribbon|^\d+ ?(sheets?|pcs|packs?)/i },
  neckmassager: { min: 10, keep: /neck|shoulder|cervical|رقبة|كتف/i, drop: /leg|foot|eye|pillowcase|cover only|replacement|رجل|قدم/i },
  scale:     { min: 8, keep: /scale|ميزان/i, drop: /kitchen|luggage|jewel|food|pocket|baby|pet|battery only|مطبخ|حقائب/i },
  oximeter:  { min: 5, keep: /oximeter|spo2|أكسجين|اكسجين/i, drop: /probe|sensor cable|\bcable\b|ring|watch|كابل/i },
  sleepmask: { min: 6, keep: /mask|headband|eye|قناع|عصابة/i, drop: /spa|gel|cooling only|lash|cream|serum|wired/i },
  posture:   { min: 5, keep: /posture|back brace|ظهر|وضعية|قوام/i, drop: /\bdog\b|\bpet\b|knee|ankle|wrist/i },
  flosser:   { min: 10, keep: /flosser|irrigator|خيط|منظف الأسنان المائي|مائي/i, drop: /tip only|\btips\b|nozzle|replacement|رؤوس|بديلة/i },
  eyemassager: { min: 12, keep: /eye|عين|العين/i, drop: /mask only|sleep mask|eyelash|cream|serum|قناع نوم/i },
  suitcase:  { min: 25, keep: /suitcase|luggage|trolley|حقيبة|حقائب/i, drop: /cover|protector|\btag\b|strap|scale|wheel only|replacement|lock only|organizer|غطاء|ميزان/i },
  travelbp:  { min: 12, keep: /backpack|حقيبة ظهر/i, drop: /kids|children|keychain|\bmini\b|toy|أطفال/i },
  packcubes: { min: 5, keep: /cube|organizer|organiser|منظم|منظّم/i, drop: /makeup only|jewel|drawer|closet|خزانة/i },
  tsalock:   { min: 3, keep: /lock|قفل/i, drop: /bike|bicycle|door|cabinet|gun|دراجة|باب/i },
  neckpillow: { min: 5, keep: /pillow|وسادة|مخدة/i, drop: /cover only|pillowcase|case only|غطاء/i },
  tasbih: { min: 2, keep: /tasbih|tasbeeh|zikr|dhikr|tally|counter|تسبيح|سبحة|مسبحة|عداد/i, drop: /necklace|keychain only|sticker|ملصق/i },
  azanclock: { min: 10, keep: /azan|adhan|athan|prayer|أذان|اذان|صلاة|الصلاة/i, drop: /sticker|decal|wall art|\bwatch\b|wristwatch|smartwatch|chronograph|ملصق/i },
  quranspk: { min: 8, keep: /quran|koran|coran|قرآن|القرآن|قران/i, drop: /book only|stand only|holder|\bcase\b|cover|غلاف|حامل/i },
  ramlight: { min: 3, keep: /ramadan|eid|lantern|crescent|رمضان|فانوس|هلال|عيد/i, drop: /costume|cake topper|balloon|paper plate|tableware|banner flag|بالون|أطباق/i },
  kidsquran: { min: 6, keep: /quran|koran|coran|islamic|muslim|arabic|قرآن|القرآن|إسلامي|عربي|العربية/i, drop: /book only|sticker|poster|ملصق/i },
  smartplug: { min: 4, keep: /plug|socket|outlet|مقبس|قابس|مأخذ/i, drop: /travel adapter|converter only|tester|detector|carplay|camera|charger|battery|lead.?acid|\bpet\b|feeder|محول سفر|شاحن|طعام|حيوان/i },
  smartbulb: { min: 3, keep: /(smart|wifi|tuya|zigbee|alexa|ذكي).*(bulb|lamp|مصباح)|(bulb|lamp|مصباح).*(smart|wifi|tuya|zigbee|alexa|ذكي)/i, drop: /camera|holder only|car|automotive|headlight|strip|night light|كاميرا|سيارة|شريط|ليلي/i },
  irremote: { min: 4, keep: /\bir\b|infrared|remote|تحكم|أشعة/i, drop: /replacement remote for|cover|\bcase\b|battery only|غطاء/i },
  doorbell: { min: 12, keep: /doorbell|door bell|جرس/i, drop: /chime only|battery only|bracket only|cover|sticker|حامل/i },
  smartlock: { min: 25, keep: /lock|قفل/i, drop: /padlock|bike|bicycle|cabinet|drawer|gun|luggage|\bbox\b|دراجة|حقيبة|خزانة/i },
  tireinflator: { min: 15, keep: /inflator|compressor|air pump|منفاخ|ضاغط|مضخة/i, drop: /valve cap|nozzle only|adapter only|gauge only|hose only|bike pump|ball pump only|غطاء صمام/i },
  jumpstarter: { min: 25, keep: /jump|starter|booster|تشغيل|اشتغال/i, drop: /cable only|clamp only|clamps only|كابل فقط/i },
  carhud: { min: 10, keep: /hud|head.?up|شاشة/i, drop: /film only|projection film|sticker|holder only|فيلم/i },
  carcharger: { min: 3, keep: /(car|vehicle|سيارة).*(charger|شاحن)|(charger|شاحن).*(car|vehicle|سيارة)/i, drop: /holder|mount|inverter|jump|wireless pad|battery charger|حامل/i },
};

// Free-text search: Arabic (or mixed) queries are turned into short English keywords,
// because AliExpress matches English titles far better.
async function toKeywords(q, lang) {
  // Arabic and French queries are turned into English keywords (the affiliate search works best in English)
  if (!(/[\u0600-\u06FF]/.test(q) || lang === 'fr') || !process.env.DEEPSEEK_API_KEY) return q;
  try {
    const r = await fetch('https://api.deepseek.com/chat/completions', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + process.env.DEEPSEEK_API_KEY },
      body: JSON.stringify({ model: 'deepseek-chat', temperature: 0, max_tokens: 20, messages: [
        { role: 'system', content: 'Convert the shopping query into 2-6 short English AliExpress search keywords for the product itself (not accessories). Reply with the keywords only.' },
        { role: 'user', content: q } ] })
    });
    const j = await r.json();
    const kw = (j.choices && j.choices[0] && j.choices[0].message.content || '').replace(/[^\w\s\-+.]/g, ' ').replace(/\s+/g, ' ').trim();
    return kw || q;
  } catch (e) { return q; }
}

// French: filter on English titles (rules are EN/AR), then swap in French titles by product id
async function frOverlay(items, kw, lang) {
  if (lang !== 'fr' || !items.length) return items;
  try {
    const fr = await ali.search(kw, { lang: 'fr', size: 50 });
    const m = {}; fr.forEach(p => { m[p.id] = p.title; });
    return items.map(p => m[p.id] ? Object.assign({}, p, { title: m[p.id] }) : p);
  } catch (e) { return items; }
}

async function nicheItems(niche, lang, trace) {
  const items = await nicheItemsEn(niche, lang === 'ar' ? 'ar' : 'en', trace);
  return frOverlay(items, NICHES[niche], lang);
}

// Listings that claim a Core i7/i9 laptop far below any real price are hidden, not shown as bargains.
const implausible = p => /core\s*i[79]|\bi[79][- ]?\d{4,5}/i.test(p.title) && /laptop|notebook|computer|حاسوب|لابتوب|كمبيوتر/i.test(p.title) && Number(p.price) < 350;

async function nicheItemsEn(niche, lang, trace) {
  const rule = RULES[niche] || {};
  return (await ali.search(NICHES[niche], { lang, size: 50, trace }))
    .filter(p => !BANNED.test(p.title) && !implausible(p))
    .filter(p => !(rule.min && Number(p.price) < rule.min))
    .filter(p => !(rule.max && Number(p.price) > rule.max))
    .filter(p => !(rule.drop && rule.drop.test(p.title)))
    .filter(p => !(rule.keep && !rule.keep.test(p.title)))
    // quality guard: hide poorly rated listings (keeps new items that have no rating yet)
    .filter(p => { const r = parseFloat(p.rating); return !(r > 0 && r < 85); })
    .slice(0, 16);
}

module.exports = async (req, res) => {
  if (!process.env.ALIEXPRESS_APP_KEY || !process.env.ALIEXPRESS_APP_SECRET) {
    return res.status(500).json({ error: 'missing_config' });
  }
  const q = req.query || {};
  // Menu photos: /api/products?thumbs=tasbih,smartplug&lang=ar -> top product photo, title, price and lowest price per section
  if (q.thumbs) {
    const lang = q.lang === 'ar' || q.lang === 'fr' ? q.lang : 'en';
    const ks = String(q.thumbs).split(',').map(s => s.replace(/[^a-z0-9]/g, '')).filter(k => NICHES[k]).slice(0, 12);
    const out = {};
    await Promise.all(ks.map(async k => {
      try {
        const it = await nicheItems(k, lang);
        if (!it.length) return;
        const p = it[0], low = Math.min(...it.map(x => Number(x.price) || 1e9));
        out[k] = { img: p.img, alts: it.slice(1, 4).map(x => x.img).filter(Boolean), title: String(p.title || '').slice(0, 80), price: p.price, low: low < 1e9 ? String(+low.toFixed(2)) : p.price };
      } catch (e) {}
    }));
    res.setHeader('Cache-Control', Object.keys(out).length ? 's-maxage=21600, stale-while-revalidate=86400' : 's-maxage=300');
    return res.status(200).json({ thumbs: out });
  }
  const text = String(q.q || '').replace(/[<>"'`]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 60);
  if (text.length >= 2) {
    const lang = q.lang === 'ar' || q.lang === 'fr' ? q.lang : 'en';
    // Device advisor: optional product-type rules (kind) and a budget window (min/max, USD)
    const rule = RULES[q.kind] || null;
    const lo = Math.max(0, Number(q.min) || 0), hi = Math.max(0, Number(q.max) || 0);
    try {
      let kw = await toKeywords(text, lang), raw;
      try { raw = await ali.search(kw, { lang: lang === 'ar' ? 'ar' : 'en', size: 50 }); }
      catch (e) { if (!rule || !NICHES[q.kind]) throw e; raw = []; }
      if (rule && NICHES[q.kind] && raw.length < 8) { kw = NICHES[q.kind]; raw = await ali.search(kw, { lang: lang === 'ar' ? 'ar' : 'en', size: 50 }); }
      let items = raw
        .filter(p => !BANNED.test(p.title) && !implausible(p))
        .filter(p => { const r = parseFloat(p.rating); return !(r > 0 && r < 85); });
      if (rule) items = items
        .filter(p => !(rule.min && Number(p.price) < rule.min))
        .filter(p => !(rule.max && Number(p.price) > rule.max))
        .filter(p => !(rule.drop && rule.drop.test(p.title)))
        .filter(p => !(rule.keep && !rule.keep.test(p.title)));
      let relaxed = false;
      if (lo || hi) {
        const inRange = items.filter(p => { const v = Number(p.price); return v >= lo && (!hi || v <= hi); });
        if (inRange.length >= 4) items = inRange;
        else {
          relaxed = true;
          const dist = v => v < lo ? lo - v : (hi && v > hi ? v - hi : 0);
          items = items.slice().sort((a, b) => dist(Number(a.price)) - dist(Number(b.price))).slice(0, 8);
        }
      }
      items = await frOverlay(items.slice(0, 24), kw, lang);
      res.setHeader('Cache-Control', 's-maxage=3600, stale-while-revalidate=86400');
      return res.status(200).json({ q: text, kw, lang, updated: new Date().toISOString(), relaxed, items });
    } catch (e) {
      return res.status(502).json({ error: e.message === 'upstream' ? 'upstream' : 'fetch_failed' });
    }
  }
  const niche = NICHES[q.niche] ? q.niche : 'audio';
  const lang = q.lang === 'ar' || q.lang === 'fr' ? q.lang : 'en';
  const trace = q.debug ? [] : null;
  try {
    const items = await nicheItems(niche, lang, trace);
    res.setHeader('Cache-Control', 's-maxage=3600, stale-while-revalidate=86400');
    return res.status(200).json({ niche, lang, updated: new Date().toISOString(), items, mode: ali.mode(), trace: trace || undefined });
  } catch (e) {
    return res.status(502).json({ error: e.message === 'upstream' ? 'upstream' : 'fetch_failed', detail: e.detail, trace: trace || undefined });
  }
};
module.exports.NICHES = NICHES;
module.exports.nicheItems = nicheItems;
module.exports.searchText = async (text, lang) => {
  const kw = await toKeywords(text, lang);
  const items = (await ali.search(kw, { lang, size: 50 }))
    .filter(p => !BANNED.test(p.title))
    .filter(p => { const r = parseFloat(p.rating); return !(r > 0 && r < 85); });
  return { kw, items };
};
