# DoniaNova v13: world-class hero (aurora, focused headline, search centerpiece, quick sections,
# live "pick of the day" showcase from /api/today) + unified top bar. FR via frtr (server-rendered text).
from html import escape as e

CATS5 = [("tvbox","📺","تي في بوكس","TV boxes"),("laptop","💻","حواسيب","Laptops"),("smartphone","📱","هواتف","Phones"),
         ("tablet","📲","تابلت","Tablets"),("inkjet","🖨️","طابعات","Printers")]

def hero_v13(lang, search_html, url, fallback):
    import json as _j, os as _o
    NSEC = len(_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "catpages.json"), encoding="utf-8")))
    """fallback: list of up to 3 dicts {img, name, cat} from the reviewed picks (shown until /api/today loads)."""
    ar = lang == "ar"
    L = (lambda a, b: a if ar else b)
    arrow = "←" if ar else "→"
    cats = "".join(f'<a class="hx-cat" href="{url(lang, "c/"+k+"/")}"><i aria-hidden="true">{ic}</i><span>{e(L(a, b))}</span></a>' for k, ic, a, b in CATS5)
    cats += f'<a class="hx-cat hx-cat-all" href="{url(lang, "c/")}"><i aria-hidden="true">🧭</i><span>{e(L("كل الأقسام","All sections"))}</span></a>'
    f = (fallback + [fallback[0]] * 3)[:3] if fallback else [{"img": "/img/og.jpg", "name": "DoniaNova", "cat": ""}] * 3
    mini = lambda cls, p: (f'<article class="hx-card hx-mini {cls}" aria-hidden="true"><img src="{e(p["img"])}" alt="" width="64" height="64">'
                           f'<div><b>{e(p["name"])}</b><span class="hx-mp">{e(p["cat"])}</span></div></article>')
    return f"""<div class="hx">
<div class="hx-txt">
 <span class="hx-eyebrow"><i class="hx-dot" aria-hidden="true"></i>{e(L("أسعار حيّة من علي إكسبريس · تتحدث كل ساعة","Live AliExpress prices · updated hourly"))}</span>
 <h1 class="hx-h">{e(L("اختيارات ذكية لحياتك:","Smart picks for your life:"))}<br><span class="hx-grad">{e(L("تقنية، صحة وسفر، مختارة بالأرقام.","tech, health and travel, picked by the numbers."))}</span></h1>
 <p class="hx-p">{e(L("نقارن التقييم والمبيعات والسعر الحقيقي، ونقول لك بصدق لمن يناسب كل منتج ولمن لا يناسب.","We compare real ratings, sales and prices, and tell you honestly who each product suits, and who it does not."))}</p>
 {search_html}
 <nav class="hx-cats" aria-label="{e(L("أقسام سريعة","Quick sections"))}">{cats}</nav>
 <ul class="hx-stats">
  <li><b>85%+</b><span>{e(L("حدّ أدنى للتقييم","minimum rating"))}</span></li>
  <li><b>{NSEC}</b><span>{e(L("قسماً","sections"))}</span></li>
  <li><b>3</b><span>{e(L("لغات","languages"))}</span></li>
  <li><b>24/7</b><span>{e(L("أسعار محدّثة","fresh prices"))}</span></li>
 </ul>
</div>
<div class="hx-art">
 <div class="hx-halo" aria-hidden="true"></div><div class="hx-ring" aria-hidden="true"><i></i><i></i><i></i></div>
 <article class="hx-card hx-main" id="hxMain">
  <div class="hx-badge"><span>🏆 {e(L("اختيار اليوم","Pick of the day"))}</span><em id="hxLive"><i class="hx-dot" aria-hidden="true"></i>{e(L("مباشر","Live"))}</em></div>
  <div class="hx-img"><img id="hxImg" src="{e(f[0]["img"])}" alt="" width="300" height="300"></div>
  <h2 id="hxName">{e(f[0]["name"])}</h2>
  <div class="hx-meta"><b id="hxPrice"></b><span id="hxRate"></span><span id="hxSold"></span></div>
  <div class="hx-acts"><a class="hx-buy" id="hxBuy" href="{url(lang, "deals/")}" target="_blank" rel="sponsored nofollow noopener">{e(L("🛒 اطلبه الآن","🛒 Order now"))}</a><a class="hx-cmp" id="hxCmp" href="{url(lang, "deals/")}">{e(L("قارن القسم","Compare section"))} {arrow}</a></div>
 </article>
 {mini("hx-m1", f[1])}
 {mini("hx-m2", f[2])}
 <span hidden id="hxTxt"><span class="t-sold">{e(L("مبيع","sold"))}</span></span>
</div>
</div>"""

HERO_JS = r"""
/* ---------- v13 hero: live pick of the day ---------- */
(function(){
  var main=document.getElementById('hxMain'); if(!main)return;
  var LG=document.documentElement.lang||'en', K=LG==='ar'?'ar':LG==='fr'?'fr':'en';
  var sold=(document.querySelector('#hxTxt .t-sold')||{}).textContent||'';
  function set(id,v){var n=document.getElementById(id);if(n)n.textContent=v;}
  fetch('/api/today/').then(function(r){return r.ok?r.json():null}).then(function(t){
    if(!t||!t.winner)return;
    var w=t.winner, names=(t.names&&t.names[K])||[], wi=+t.wi||0, top=t.top||[];
    var img=document.getElementById('hxImg'); img.src=w.img; img.alt=names[wi]||'';
    set('hxName',names[wi]||'');
    set('hxPrice','$'+w.price); set('hxRate',w.rating?'★ '+w.rating:''); set('hxSold',w.sold?w.sold+' '+sold:'');
    document.getElementById('hxBuy').href=w.link;
    document.getElementById('hxCmp').href='/'+LG+'/c/'+t.niche+'/';
    var others=top.map(function(p,i){return {p:p,n:names[i]||''}}).filter(function(x,i){return i!==wi});
    ['hx-m1','hx-m2'].forEach(function(c,i){var m=document.querySelector('.'+c),o=others[i];if(!m||!o)return;
      m.querySelector('img').src=o.p.img; m.querySelector('b').textContent=(o.n||'').slice(0,28); m.querySelector('.hx-mp').textContent='$'+o.p.price;});
    main.classList.add('ready');
  }).catch(function(){});
})();
"""

CSS_HERO = r"""
/* ---------- v13 hero + unified top bar ---------- */
.mast{background:linear-gradient(165deg,#170E4A 0%,#0D0930 52%,#05031A 100%)!important;isolation:isolate}
.mast::before{display:none!important}
.mast::after{content:"";position:absolute;inset:-25%;z-index:-1;pointer-events:none;filter:blur(60px);opacity:.9;
 background:radial-gradient(28% 32% at 22% 28%,rgba(124,92,255,.55),transparent 70%),radial-gradient(24% 28% at 78% 22%,rgba(255,92,170,.28),transparent 70%),
 radial-gradient(30% 30% at 70% 78%,rgba(42,171,238,.32),transparent 70%),radial-gradient(22% 24% at 30% 82%,rgba(230,185,91,.22),transparent 70%);
 animation:aurora 22s ease-in-out infinite alternate}
@keyframes aurora{0%{transform:translate3d(0,0,0) rotate(0deg) scale(1)}50%{transform:translate3d(3%,-2%,0) rotate(8deg) scale(1.06)}100%{transform:translate3d(-3%,2%,0) rotate(-6deg) scale(1.02)}}
#sky{opacity:.45}
/* unified top bar: one primary (Deals), others quiet */
.mainnav a[aria-current="page"]:not(.nav-hot){background:none!important;color:#fff!important;font-weight:700;position:relative}
.mainnav a[aria-current="page"]:not(.nav-hot)::after{content:"";position:absolute;inset-inline:40%;bottom:2px;height:3px;border-radius:3px;background:#E6B95B}
.mainnav a.nav-hot{background:linear-gradient(135deg,#FFE3A0,#E6B95B)!important;box-shadow:0 8px 22px -10px rgba(230,185,91,.9)}
.mainnav a.nav-hot .neon{color:#140D42!important;animation:none!important}
.mainnav a.nav-hot .lamp{filter:none!important}
.tg-pill{background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.16)!important;box-shadow:none!important}
.tg-pill svg{color:#5CC8FF}
.tg-pill:hover{background:rgba(42,171,238,.22)!important}
.lang{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)!important}
.msearch:not(:focus-within){background:rgba(255,255,255,.06)}
/* hero */
.hx{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:48px;align-items:center;padding-block:34px 70px}
.hx-txt{min-width:0}
.hx-eyebrow{display:inline-flex;align-items:center;gap:8px;padding:7px 14px;border-radius:999px;font-size:13.5px;font-weight:600;color:#FFE7A8;background:rgba(230,185,91,.12);border:1px solid rgba(230,185,91,.3)}
.hx-dot{width:8px;height:8px;border-radius:50%;background:#3DDC97;box-shadow:0 0 0 0 rgba(61,220,151,.7);animation:hxPulse 2s infinite;display:inline-block;flex:none}
@keyframes hxPulse{70%{box-shadow:0 0 0 9px rgba(61,220,151,0)}100%{box-shadow:0 0 0 0 rgba(61,220,151,0)}}
.hx-h{margin:18px 0 14px;font-size:clamp(34px,4.4vw,60px)!important;line-height:1.18!important;color:#fff;letter-spacing:-.015em;font-weight:800}
[dir="rtl"] .hx-h{letter-spacing:0;line-height:1.35!important}
.hx-grad{background:linear-gradient(90deg,#FFE3A0,#F2C266 30%,#FF9ACB 60%,#8FE9FF 85%,#FFE3A0);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:hxShine 9s linear infinite}
@keyframes hxShine{to{background-position:250% 0}}
.hx-p{font-size:clamp(16px,1.35vw,18.5px);line-height:1.75;color:rgba(255,255,255,.78);max-width:56ch;margin:0}
.hx .hsearch{margin-top:26px;max-width:620px;box-shadow:0 24px 60px -24px rgba(0,0,0,.75),0 0 0 6px rgba(255,255,255,.06)!important}
.hx .hpop{display:none}
.hx-cats{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.hx-cat{display:inline-flex;align-items:center;gap:8px;padding:9px 14px 9px 12px;border-radius:14px;text-decoration:none;color:#fff;font-weight:600;font-size:14.5px;
 background:linear-gradient(160deg,rgba(255,255,255,.1),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(8px);transition:transform .25s,border-color .25s,background .25s}
.hx-cat i{font-style:normal;font-size:19px;line-height:1}
.hx-cat:hover{transform:translateY(-3px);border-color:rgba(230,185,91,.7);background:rgba(230,185,91,.12)}
.hx-cat-all{color:#FFE7A8}
.hx-stats{list-style:none;padding:0;margin:26px 0 0;display:flex;flex-wrap:wrap;gap:8px 26px}
.hx-stats li{display:flex;align-items:baseline;gap:7px}
.hx-stats b{font-size:21px;color:#fff;font-weight:800}
.hx-stats span{font-size:13px;color:rgba(255,255,255,.62)}
/* showcase */
.hx-art{position:relative;min-height:500px;display:grid;place-items:center}
.hx-halo{position:absolute;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,rgba(230,185,91,.35),rgba(124,92,255,.18) 45%,transparent 70%);filter:blur(10px)}
.hx-ring{position:absolute;width:460px;height:460px;border-radius:50%;border:1px dashed rgba(255,255,255,.16);animation:hxSpin 40s linear infinite}
.hx-ring i{position:absolute;width:10px;height:10px;border-radius:50%;background:#E6B95B;box-shadow:0 0 14px #E6B95B}
.hx-ring i:nth-child(1){top:-5px;left:calc(50% - 5px)}.hx-ring i:nth-child(2){bottom:20%;left:2%;background:#8FE9FF;box-shadow:0 0 14px #8FE9FF}.hx-ring i:nth-child(3){bottom:12%;right:6%;background:#FF9ACB;box-shadow:0 0 14px #FF9ACB}
@keyframes hxSpin{to{transform:rotate(360deg)}}
.hx-card{position:relative;background:rgba(255,255,255,.96);color:#17123D;border-radius:26px;box-shadow:0 40px 80px -30px rgba(0,0,0,.8),0 0 0 1px rgba(255,255,255,.6) inset}
.hx-main{width:min(330px,100%);padding:16px 16px 18px;animation:hxFloat 7s ease-in-out infinite;z-index:2}
@keyframes hxFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.hx-badge{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:12px}
.hx-badge span{font-weight:800;font-size:13.5px;padding:6px 11px;border-radius:999px;background:linear-gradient(135deg,#FFE3A0,#F2C266);color:#3A2600}
.hx-badge em{font-style:normal;display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;color:#0F8A5F}
.hx-img{aspect-ratio:1/1;border-radius:18px;overflow:hidden;background:radial-gradient(circle at 50% 40%,#fff,#EEF0FA)}
.hx-img img{width:100%;height:100%;object-fit:contain;transition:transform .6s}
.hx-main:hover .hx-img img{transform:scale(1.05)}
.hx-main h2{font-size:17px;line-height:1.45;margin:12px 2px 6px;color:#17123D;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.9em}
.hx-meta{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0 2px 12px;font-size:13px;color:#5C5880;min-height:24px}
.hx-meta b{font-size:24px;color:#17123D;font-weight:800}
.hx-acts{display:flex;gap:8px;flex-wrap:wrap}.hx-acts a{white-space:nowrap;font-size:14.5px}.hx-cmp{flex:1;text-align:center}
.hx-buy{flex:1;text-align:center;padding:11px 12px;border-radius:14px;font-weight:800;text-decoration:none;color:#1A1250;background:linear-gradient(135deg,#FFE3A0,#F2C266);box-shadow:0 10px 22px -12px rgba(230,185,91,.9)}
.hx-cmp{padding:11px 12px;border-radius:14px;font-weight:700;text-decoration:none;color:#4B2FD0;background:#F0EDFF;white-space:nowrap}
.hx-main:not(.ready) .hx-meta,.hx-main:not(.ready) #hxLive{visibility:hidden}
.hx-mini{position:absolute;display:flex;align-items:center;gap:10px;padding:10px 14px 10px 10px;border-radius:18px;width:220px;z-index:3;animation:hxFloat 8s ease-in-out infinite}
.hx-mini img{width:52px;height:52px;border-radius:12px;object-fit:contain;background:#F3F4FB;flex:none}
.hx-mini b{display:block;font-size:13px;line-height:1.35;color:#17123D;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.hx-mp{font-size:13px;font-weight:800;color:#4B2FD0}
.hx-mini{width:190px}
.hx-m1{top:20%;inset-inline-end:-2%;animation-delay:-2s}
.hx-m2{top:50%;inset-inline-start:-2%;animation-delay:-5s}
@media (max-width:1180px){.hx-mini{width:160px}.hx-mini img{width:44px;height:44px}}
@media (max-width:1040px) and (min-width:901px){.hx-mini{display:none}}
@media (max-width:900px){.hx{grid-template-columns:1fr;gap:24px;padding-block:20px 50px}.hx-art{min-height:440px}.hx-ring{width:380px;height:380px}.hx-halo{width:340px;height:340px}}
@media (max-width:560px){.hx-h{font-size:32px!important}.hx-cat{padding:8px 11px;font-size:13.5px}.hx-cats{gap:8px}.hx-stats{gap:6px 18px}.hx-stats b{font-size:18px}
 .hx-art{min-height:auto;padding-block:10px}.hx-mini,.hx-ring{display:none}.hx-halo{width:280px;height:280px}}
@media (prefers-reduced-motion: reduce){.mast::after,.hx-grad,.hx-ring,.hx-main,.hx-mini,.hx-dot{animation:none!important}}
"""
