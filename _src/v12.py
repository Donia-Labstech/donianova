# DoniaNova v12: professional footer (brand + trust, Telegram CTA, crawlable section links,
# guides, site links, socials, language switch, back-to-top). Server-rendered (ar/en), FR via frtr.
from html import escape as e

SVG = {
 "fb": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8.1v3h2.5V21h2.9z"/></svg>',
 "tg": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M21.4 4.3 18.3 19c-.2 1-.8 1.3-1.7.8l-4.6-3.4-2.2 2.1c-.3.3-.5.5-1 .5l.3-4.8 8.7-7.9c.4-.3-.1-.5-.6-.2L6.4 12.9l-4.6-1.4c-1-.3-1-1 .2-1.5l18-6.9c.8-.3 1.6.2 1.4 1.2z"/></svg>',
 "bot": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M11 2h2v3h4a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V8a3 3 0 0 1 3-3h4V2zm-2 8.5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3zm6 0a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3zM1 10h2v5H1v-5zm20 0h2v5h-2v-5z"/></svg>',
 "rss": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M5 17a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM3 10a11 11 0 0 1 11 11h-3a8 8 0 0 0-8-8v-3zm0-6a17 17 0 0 1 17 17h-3A14 14 0 0 0 3 7V4z"/></svg>',
 "up": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M6 14l6-6 6 6"/></svg>',
 "star": '<svg viewBox="0 0 32 32" width="34" height="34" aria-hidden="true"><path d="M16 3 L18.6 13.4 L29 16 L18.6 18.6 L16 29 L13.4 18.6 L3 16 L13.4 13.4 Z" fill="#E6B95B"/></svg>',
}

SECS = [("tvbox","أجهزة Android TV","Android TV boxes"),("laptop","حواسيب محمولة","Laptops"),("smartphone","هواتف ذكية","Smartphones"),
        ("tablet","أجهزة لوحية","Tablets"),("inkjet","طابعات","Printers"),("barcode","قارئ الباركود","Barcode scanners"),
        ("ssd","أقراص SSD محمولة","Portable SSDs"),("projector","بروجكتور داتاشو","Projectors")]

def footer_v12(lang, guides, url, t, year, worlds=None):
    ar = lang == "ar"
    L = (lambda a, b: a if ar else b)
    arrow = "←" if ar else "→"
    secs = "".join(f'<a href="{url(lang, "c/"+k+"/")}">{e(L(a, b))}</a>' for k, a, b in SECS)
    gs = sorted(guides, key=lambda g: g.get("date", ""), reverse=True)[:5]
    gl = "".join(f'<a href="{url(lang, "guides/"+g["slug"]+"/")}">{e(g["ar" if ar else "en"]["card"])}</a>' for g in gs)
    site = "".join(f'<a href="{h}">{e(n)}</a>' for h, n in [
        (url(lang), L("الرئيسية","Home")), (url(lang, "deals/"), L("عروض اليوم","Today's deals")),
        (url(lang, "c/"), L("كل الأقسام","All sections")), (url(lang) + "#devices", L("المستشار الذكي للأجهزة","Smart device advisor")),
        (url(lang, "guides/"), L("كل أدلة الشراء","All buying guides")), ("https://donialabstech.online/ramadan/", L("رمضان العائلة","Family Ramadan planner")), ("/privacy/", L("سياسة الخصوصية","Privacy policy"))])
    soc = (f'<a class="fs-b fs-fb" href="https://www.facebook.com/305535802642278" target="_blank" rel="noopener" aria-label="Facebook">{SVG["fb"]}</a>'
           f'<a class="fs-b fs-tg" href="https://t.me/donianova_deals" target="_blank" rel="noopener" aria-label="{e(L("قناة تيليغرام","Telegram channel"))}">{SVG["tg"]}</a>'
           f'<a class="fs-b fs-bot" href="/api/telegram?go=1" target="_blank" rel="noopener" aria-label="{e(L("بوت تيليغرام","Telegram bot"))}">{SVG["bot"]}</a>'
           f'<a class="fs-b fs-rss" href="/daily.xml" aria-label="{e(L("مقارنة اليوم (RSS)","Daily comparison (RSS)"))}">{SVG["rss"]}</a>')
    trust = "".join(f'<li><i aria-hidden="true">{ic}</i><span>{e(L(a, b))}</span></li>' for ic, a, b in [
        ("✓","مختارة بعناية","Hand-picked"), ("★","تقييم 85% فأكثر","Rated 85%+"), ("⚡","أسعار حيّة","Live prices"), ("🌍","3 لغات","3 languages")])
    langs = "".join(f'<a href="/{c}/" lang="{c}"{" aria-current=\"true\"" if c == lang else ""}>{n}</a>'
                    for c, n in [("ar", "العربية"), ("en", "English"), ("fr", "Français")])
    if worlds:
        from nav2 import footer_nav
        site_l = [(h, n) for h, n in [
            (url(lang), L("الرئيسية","Home")), (url(lang, "deals/"), L("عروض اليوم","Today's deals")),
            (url(lang) + "#devices", L("المستشار الذكي للأجهزة","Smart device advisor")),
            (url(lang, "guides/"), L("كل أدلة الشراء","All buying guides")), ("https://donialabstech.online/ramadan/", L("رمضان العائلة","Family Ramadan planner")), ("/privacy/", L("سياسة الخصوصية","Privacy policy"))]]
        cols = footer_nav(lang, worlds, url, SECS, guides, site_l); grid_cls = " fx3"
    else:
        grid_cls = ""
        cols = (f' <nav class="fx2-col" aria-label="{e(L("الأقسام الأكثر طلباً","Most wanted sections"))}"><h4>{e(L("الأقسام الأكثر طلباً","Most wanted sections"))}</h4>{secs}<a class="fx2-more" href="{url(lang, "c/")}">{e(L("كل الأقسام","All sections"))} {arrow}</a></nav>'
                f' <nav class="fx2-col" aria-label="{e(L("أدلة الشراء","Buying guides"))}"><h4>{e(L("أحدث أدلة الشراء","Latest buying guides"))}</h4>{gl}<a class="fx2-more" href="{url(lang, "guides/")}">{e(L("كل الأدلة","All guides"))} {arrow}</a></nav>'
                f' <nav class="fx2-col" aria-label="{e(L("الموقع","Site"))}"><h4>{e(L("الموقع","Site"))}</h4>{site}</nav>')
    return f"""<footer class="fx fx2"><div class="fx2-glow" aria-hidden="true"></div><div class="wrap">
<div class="fx2-cta">
 <div class="fx2-cta-t"><span class="fx2-cta-ic" aria-hidden="true">{SVG["tg"]}</span><div><b>{e(L("عروض مختارة كل صباح على تيليغرام","Hand-picked deals every morning on Telegram"))}</b><span>{e(L("مقارنة يومية صادقة لأفضل 3 منتجات في قسم واحد. مجاناً، وبدون إزعاج.","An honest daily comparison of the top 3 products in one section. Free, no spam."))}</span></div></div>
 <a class="fx2-cta-b" href="https://t.me/donianova_deals" target="_blank" rel="noopener">{e(L("انضم للقناة","Join the channel"))} {arrow}</a>
</div>
<div class="fx2-grid{grid_cls}">
 <div class="fx2-brand">
  <a class="fx2-logo" href="{url(lang)}">{SVG["star"]}<b>Donia<i>Nova</i></b></a>
  <p>{e(L("مختارات تقنية صادقة للعمل والتعليم والسفر والبيت، بأسعار حيّة من علي إكسبريس، بالعربية والفرنسية والإنجليزية.","Honest tech picks for work, study, travel and home, with live AliExpress prices, in Arabic, French and English."))}</p>
  <ul class="fx2-trust">{trust}</ul>
  <div class="fx2-soc">{soc}</div>
 </div>
{cols}
</div>
<p class="fx2-disc">{e(L("إفصاح: روابط الشراء روابط عمولة من برنامج علي إكسبريس للمسوّقين. إذا اشتريت عبرها قد نحصل على عمولة صغيرة دون أي تكلفة إضافية عليك، ولا يغيّر ذلك اختياراتنا. الأسعار تتغيّر، فتأكّد من السعر النهائي على صفحة المنتج.","Disclosure: buy links are AliExpress Affiliate Program links. If you buy through them we may earn a small commission at no extra cost to you, and it never changes our picks. Prices change, so check the final price on the product page."))}</p>
<div class="fx2-bot">
 <span>© {year} DoniaNova · {e(t["by"])}</span>
 <div class="fx2-lang" aria-label="{e(L("اللغة","Language"))}">{langs}</div>
 <button type="button" class="fx2-top" onclick="window.scrollTo({{top:0,behavior:'smooth'}})" aria-label="{e(L("العودة إلى الأعلى","Back to top"))}">{SVG["up"]}<span>{e(L("للأعلى","Top"))}</span></button>
</div>
</div></footer>"""

CSS_FOOT = r"""
/* ---------- v12 footer ---------- */
.fx2{position:relative;overflow:hidden;padding-top:0!important;background:radial-gradient(90% 60% at 100% 0%,rgba(91,59,224,.35),transparent 60%),radial-gradient(70% 50% at 0% 100%,rgba(42,171,238,.14),transparent 60%),linear-gradient(170deg,#1B1155 0%,#0E0A2E 55%,#06041A 100%)!important;color:rgba(255,255,255,.72)}
.fx2::before{content:"";position:absolute;inset:0 0 auto 0;height:2px;background:linear-gradient(90deg,transparent,#E6B95B 25%,#7FE9FF 50%,#FF8FCB 75%,transparent)}
.fx2-glow{position:absolute;inset:auto -10% -40% auto;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(230,185,91,.12),transparent 65%);pointer-events:none}
.fx2 .wrap{position:relative}
.fx2-cta{display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;margin:36px 0 34px;padding:18px 22px;border-radius:22px;background:linear-gradient(120deg,rgba(42,171,238,.22),rgba(91,59,224,.18));border:1px solid rgba(127,233,255,.25);box-shadow:inset 0 1px 0 rgba(255,255,255,.08)}
.fx2-cta-t{display:flex;align-items:center;gap:14px;flex:1;min-width:240px}
.fx2-cta-ic{flex:none;width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:#2AABEE;color:#fff;box-shadow:0 10px 24px -10px rgba(42,171,238,.9)}
.fx2-cta-ic svg{width:24px;height:24px}
.fx2-cta-t b{display:block;color:#fff;font-size:17px;margin-bottom:2px}.fx2-cta-t span{font-size:14px;line-height:1.6}
.fx2-cta-b{flex:none;padding:11px 20px;border-radius:999px;background:#fff;color:#1B1155!important;font-weight:800;text-decoration:none;transition:transform .2s,box-shadow .2s}
.fx2-cta-b:hover{transform:translateY(-2px);box-shadow:0 12px 26px -12px rgba(255,255,255,.6)}
.fx2-grid{display:grid;grid-template-columns:1.35fr 1fr 1fr .85fr;gap:34px}
.fx2-logo{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:#fff}
.fx2-logo b{font-family:var(--f-display,inherit);font-size:28px;letter-spacing:-.01em}.fx2-logo i{font-style:normal;color:#E6B95B}
.fx2-logo svg{filter:drop-shadow(0 0 10px rgba(230,185,91,.55))}
.fx2-brand p{margin:12px 0 16px;line-height:1.8;font-size:14.5px;max-width:42ch}
.fx2-trust{list-style:none;margin:0 0 18px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.fx2-trust li{display:inline-flex;align-items:center;gap:6px;padding:6px 11px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);font-size:12.5px;color:rgba(255,255,255,.85)}
.fx2-trust i{font-style:normal;color:#E6B95B}
.fx2-soc{display:flex;gap:10px}
.fs-b{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);transition:transform .2s,background .2s}
.fs-b:hover{transform:translateY(-3px)}.fs-fb:hover{background:#1877F2}.fs-tg:hover,.fs-bot:hover{background:#2AABEE}.fs-rss:hover{background:#F2994A}
.fx2-col{display:flex;flex-direction:column;gap:3px}
.fx2-col h4{margin:4px 0 12px;color:#fff;font-size:15px;position:relative;padding-bottom:10px}
.fx2-col h4::after{content:"";position:absolute;inset-inline-start:0;bottom:0;width:28px;height:2px;border-radius:2px;background:#E6B95B}
.fx2-col a{color:rgba(255,255,255,.72);text-decoration:none;font-size:14.5px;padding:5px 0;transition:color .2s,transform .2s;width:fit-content}
.fx2-col a:hover{color:#fff;transform:translateX(-3px)}[dir="ltr"] .fx2-col a:hover{transform:translateX(3px)}
.fx2-col a.fx2-more{color:#E6B95B;font-weight:700;margin-top:4px}
.fx2-disc{margin:34px 0 0;padding:14px 16px;border-radius:14px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);font-size:12.5px;line-height:1.75;color:rgba(255,255,255,.58)}
.fx2-bot{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;margin-top:18px;padding-top:18px;border-top:1px solid rgba(255,255,255,.1);font-size:13px;color:rgba(255,255,255,.6)}
.fx2-lang{display:flex;gap:4px;padding:3px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1)}
.fx2-lang a{padding:5px 12px;border-radius:999px;color:rgba(255,255,255,.75);text-decoration:none;font-size:12.5px;font-weight:600}
.fx2-lang a[aria-current]{background:#E6B95B;color:#1B1155}
.fx2-top{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;padding:7px 13px;border-radius:999px;border:1px solid rgba(255,255,255,.18);color:#fff;font-size:13px;font-weight:600;transition:background .2s}
.fx2-top:hover{background:rgba(255,255,255,.1)}.fx2-top:focus-visible,.fx2 a:focus-visible{outline:2px solid #E6B95B;outline-offset:3px}
@media (max-width:980px){.fx2-grid{grid-template-columns:1fr 1fr}.fx2-brand{grid-column:1/-1}}
@media (max-width:560px){.fx2-grid{grid-template-columns:1fr 1fr;gap:26px 18px}.fx2-cta{margin-top:28px}.fx2-cta-b{width:100%;text-align:center}.fx2-bot{justify-content:center;text-align:center}}
"""
