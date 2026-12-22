"""PWA + Android app layer (hooked at the end of build.py main()).
Makes the site installable and ready for the Google Play app (Trusted Web Activity):
- manifest.webmanifest, sw.js (network-first, offline page), offline.html
- /.well-known/assetlinks.json (lets the Android app open the site full screen, no browser bar)
- adds manifest, theme-color, apple icon and the service-worker registration to every HTML page.
Icons live in _src/img/app/ (copied with the rest of img/)."""
import json, os

PKG = "online.donialabstech.donianova"
# SHA-256 of the app signing certificates. 1st = upload key made for DoniaNova.
# Add the "App signing key" SHA-256 from Play Console (Setup > App integrity) here too.
FINGERPRINTS = [
    "9D:E3:00:50:76:03:AF:67:59:08:E6:66:C3:BE:CE:93:F7:3B:35:34:C3:68:B0:70:73:A1:CD:72:79:C8:32:7A",  # upload key
    "22:86:94:69:DB:64:09:C9:F2:D8:F7:EC:6B:55:6E:DD:11:26:35:2E:16:A1:61:46:ED:85:C3:4E:B0:17:9A:29",  # Play App Signing key
]
THEME, BG = "#101634", "#0B1028"

MANIFEST = {
    "id": "/", "name": "DoniaNova — أفضل عروض التقنية", "short_name": "DoniaNova",
    "description": "Top-rated tech deals from AliExpress with live prices, honest buying guides, voice search. Arabic, English, French.",
    "start_url": "/", "scope": "/", "display": "standalone", "orientation": "portrait",
    "theme_color": THEME, "background_color": BG, "lang": "ar", "dir": "auto",
    "categories": ["shopping", "lifestyle"],
    "icons": [
        {"src": "/img/app/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/img/app/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/img/app/maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
        {"src": "/img/app/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
    "shortcuts": [
        {"name": "العروض", "short_name": "العروض", "url": "/ar/c/", "icons": [{"src": "/img/app/icon-96.png", "sizes": "96x96"}]},
        {"name": "Deals", "short_name": "Deals", "url": "/en/c/", "icons": [{"src": "/img/app/icon-96.png", "sizes": "96x96"}]},
        {"name": "Offres", "short_name": "Offres", "url": "/fr/c/", "icons": [{"src": "/img/app/icon-96.png", "sizes": "96x96"}]},
    ],
}

SW = r"""/* DoniaNova service worker: network first, cached copy when offline. Never caches /api/. */
const C='dn-v1', OFF='/offline.html';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll([OFF,'/style.css','/site.js','/img/app/icon-192.png'])).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/api/')||u.pathname.startsWith('/pv/')||u.pathname.startsWith('/_vercel/'))return;
 e.respondWith(fetch(r).then(res=>{if(res.ok&&res.type==='basic'){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res})
  .catch(()=>caches.match(r).then(m=>m||(r.mode==='navigate'?caches.match(OFF):Response.error()))))});
"""

OFFLINE = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DoniaNova · غير متصل</title><meta name="theme-color" content="#101634"><link rel="stylesheet" href="/style.css">
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0B1028;color:#EEF0F8;font-family:system-ui,sans-serif;text-align:center}
.b{padding:32px;max-width:420px}img{width:96px;border-radius:24px}h1{color:#F2CF7E;margin:18px 0 8px}p{opacity:.85;line-height:1.8}
button{margin-top:14px;padding:12px 24px;border-radius:999px;border:0;font-weight:700;background:linear-gradient(135deg,#F2CF7E,#E6B95B);color:#101634}</style></head>
<body><div class="b"><img src="/img/app/icon-192.png" alt="DoniaNova"><h1>لا يوجد اتصال بالإنترنت</h1>
<p>تحقق من الاتصال ثم أعد المحاولة.<br>No internet connection. · Pas de connexion internet.</p>
<button onclick="location.reload()">أعد المحاولة · Retry</button></div></body></html>
"""

HEAD = ('<link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#101634">'
        '<link rel="apple-touch-icon" href="/img/app/icon-180.png"><meta name="mobile-web-app-capable" content="yes">'
        "<script>if('serviceWorker' in navigator)addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})})</script>")


PRIVACY_APP = """<section id="app" style="margin-top:32px">
<h2>تطبيق DoniaNova على أندرويد</h2>
<p>تطبيق DoniaNova على Google Play يفتح هذا الموقع نفسه داخل متصفح Chrome، وتنطبق عليه هذه السياسة كاملة. التطبيق لا يطلب حساباً، ولا يقرأ جهات الاتصال أو الصور أو الموقع الجغرافي.</p>
<ul>
<li><b>الميكروفون:</b> يُستعمل فقط عندما تضغط زر البحث بالصوت، ويحوّل المتصفح كلامك إلى نص عبر خدمة التعرّف على الكلام الخاصة به. لا نسجّل صوتك ولا نحفظه.</li>
<li><b>البحث بالصورة:</b> الصورة التي تختارها تُرسل إلى خدمة Google Gemini للتعرّف على المنتج فقط، ولا نحفظها.</li>
<li><b>الإحصاءات:</b> نستعمل Vercel Web Analytics لعدّ الزيارات دون ملفات تعريف الارتباط (كوكيز) ودون بيانات شخصية.</li>
<li><b>العمل دون اتصال:</b> يحفظ التطبيق نسخة من الصفحات في هاتفك فقط لتظهر عند انقطاع الإنترنت.</li>
</ul>
<h2>DoniaNova Android app</h2>
<p>The DoniaNova app on Google Play opens this same website in Chrome, and this policy applies to it in full. No account is needed; the app does not read contacts, photos or location. The microphone is used only when you tap voice search, and your browser turns speech into text with its own speech service; we do not record or keep audio. Photos you choose for image search are sent to Google Gemini only to identify the product and are not stored. Vercel Web Analytics counts visits without cookies or personal data. The app keeps a copy of pages on your phone only so they open offline.</p>
<p>Application Android : l'application DoniaNova sur Google Play ouvre ce même site dans Chrome et cette politique s'y applique entièrement. Aucun compte, aucune lecture des contacts, photos ou position. Le micro sert uniquement à la recherche vocale (reconnaissance vocale du navigateur, rien n'est enregistré). Les photos de la recherche par image sont envoyées à Google Gemini uniquement pour identifier le produit, sans stockage. Vercel Web Analytics compte les visites sans cookies ni données personnelles.</p>
<p>Contact: contact@donialabstech.online</p>
</section>"""


def apply(out):
    def w(rel, txt):
        p = os.path.join(out, rel); os.makedirs(os.path.dirname(p) or out, exist_ok=True)
        open(p, "w", encoding="utf-8").write(txt)
    w("manifest.webmanifest", json.dumps(MANIFEST, ensure_ascii=False, indent=1))
    w("sw.js", SW); w("offline.html", OFFLINE)
    w(".well-known/assetlinks.json", json.dumps([{
        "relation": ["delegate_permission/common.handle_all_urls"],
        "target": {"namespace": "android_app", "package_name": PKG, "sha256_cert_fingerprints": FINGERPRINTS}}], indent=1))
    pv = os.path.join(out, "privacy", "index.html")
    if os.path.exists(pv):
        t = open(pv, encoding="utf-8").read()
        if 'id="app"' not in t and "</main>" in t:
            open(pv, "w", encoding="utf-8").write(t.replace("</main>", PRIVACY_APP + "</main>", 1))
    n = 0
    for d, _, files in os.walk(out):
        for f in files:
            if not f.endswith(".html") or f == "offline.html" or f.startswith("google"): continue
            p = os.path.join(d, f); s = open(p, encoding="utf-8").read()
            if 'rel="manifest"' in s or "</head>" not in s: continue
            head = HEAD if 'name="theme-color"' not in s else HEAD.replace('<meta name="theme-color" content="#101634">', '')
            s = s.replace("</head>", head + "</head>", 1)
            open(p, "w", encoding="utf-8").write(s); n += 1
    print(f"pwa: manifest, sw, assetlinks + {n} pages")
