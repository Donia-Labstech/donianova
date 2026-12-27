# -*- coding: utf-8 -*-
"""nav3: world-class sections menu and section pages (Dec 2026).
- Mega menu: gradient world tiles, a featured "today's top deal" tile per world and a real
  product photo + "from $X" price on every section card, loaded live from
  /api/products?thumbs=... the first time a world is opened (cached in the browser for the visit).
- A solid panel and a dimmed page behind it, so page text never shows through the menu.
- Section pages: a gradient hero with live figures (offers, lowest price, best rating), sort chips,
  a highlighted top pick, a words-only read-aloud button and a QR code to share the section.
Server-rendered for ar/en; FR goes through frtr (every English string is registered below)."""
from html import escape as e
import nav2, frtr

TXT = {  # key: (ar, en, fr)
 "feat": ("🔥 أفضل عرض اليوم في هذا العالم", "🔥 Today's top deal in this world", "🔥 La meilleure offre du jour dans cet univers"),
 "shop": ("تسوّق القسم", "Shop the section", "Voir le rayon"),
 "from": ("ابتداءً من", "from", "dès"),
 "offers": ("عرضاً اليوم", "offers today", "offres aujourd'hui"),
 "low": ("أقل سعر", "lowest price", "prix le plus bas"),
 "best": ("أعلى تقييم", "best rating", "meilleure note"),
 "sort": ("رتّب حسب", "Sort by", "Trier par"),
 "s_sold": ("🛒 الأكثر مبيعاً", "🛒 Best sellers", "🛒 Meilleures ventes"),
 "s_low": ("💰 الأقل سعراً", "💰 Lowest price", "💰 Prix le plus bas"),
 "s_rate": ("⭐ الأعلى تقييماً", "⭐ Top rated", "⭐ Mieux notés"),
 "pick": ("🏆 اختيارنا", "🏆 Our pick", "🏆 Notre choix"),
 "listen": ("استمع", "Listen", "Écouter"),
 "stop": ("إيقاف", "Stop", "Arrêter"),
 "share": ("شارك هذا القسم", "Share this section", "Partager ce rayon"),
 "shareP": ("امسح الرمز بكاميرا الهاتف لفتح القسم، أو أرسله لصديق.", "Scan the code with a phone camera to open this section, or send it to a friend.", "Scannez le code avec l'appareil photo du téléphone pour ouvrir ce rayon, ou envoyez-le à un ami."),
 "copy": ("🔗 نسخ الرابط", "🔗 Copy link", "🔗 Copier le lien"),
 "copied": ("تم النسخ ✓", "Copied ✓", "Copié ✓"),
}
def t(k, lang): return TXT[k][0] if lang == "ar" else TXT[k][1]

def register_fr():
    for k, (a, b, c) in TXT.items():
        if b not in frtr.FR: frtr.FR[b] = c

def mega(lang, W, url, card):
    ar = lang == "ar"; ix = 0 if ar else 1
    tabs, panes = [], []
    for i, w in enumerate(W):
        hook = nav2.WORLD_HOOK[i][ix] if i < len(nav2.WORLD_HOOK) else ""
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button type="button" class="nv-tab tone-{w["tone"]}" role="tab" id="nvt{i}" aria-controls="nvp{i}" aria-selected="{sel}" data-i="{i}">'
                    f'<i class="nv-ic" aria-hidden="true">{w["ic"]}</i><span><b>{e(w["name"])}</b><small><span>{len(w["items"])}</span> {e(nav2.T["secs"][ix])}</small></span></button>')
        k0, n0 = w["items"][0]
        feat = (f'<a class="nv-feat" href="/{lang}/c/{k0}/" data-k="{k0}"><span class="nv-fimg"><i aria-hidden="true">{nav2.ICON.get(k0, w["ic"])}</i><img alt="" hidden></span>'
                f'<span class="nv-fx"><em class="nv-fb">{e(t("feat", lang))}</em><b class="nv-ft">{e(n0)}</b><span class="nv-fn"></span>'
                f'<span class="nv-fp"></span><span class="nv-go">{e(t("shop", lang))} <span aria-hidden="true">{"←" if ar else "→"}</span></span></span></a>')
        cards = "".join(
            f'<a class="nv-c" href="/{lang}/c/{k}/" data-k="{k}"><span class="nv-img"><i aria-hidden="true">{nav2.ICON.get(k, w["ic"])}</i><img alt="" hidden></span>'
            f'<span class="nv-t"><b>{e(n)}</b>' + (f'<small>{e(nav2._hook(k, lang, card))}</small>' if nav2._hook(k, lang, card) else '')
            + '<em class="nv-p"></em></span></a>' for k, n in w["items"])
        panes.append(f'<section class="nv-pane tone-{w["tone"]}" role="tabpanel" id="nvp{i}" aria-labelledby="nvt{i}" data-i="{i}"{"" if i == 0 else " hidden"}>'
                     f'<div class="nv-ph"><i class="nv-ic" aria-hidden="true">{w["ic"]}</i><div><b>{e(w["name"])}</b><span>{e(hook)}</span></div>'
                     f'<a class="nv-deals" href="/{lang}/deals/#{k0}">🔥 <span>{e(nav2.T["deals"][ix])}</span></a></div>'
                     f'<div class="nv-body">{feat}<div class="nv-cards">{cards}</div></div></section>')
    return (f'<div class="mg-grid nv nv3"><span class="nv-from" hidden>{e(t("from", lang))}</span>'
            f'<div class="nv-tabs" role="tablist" aria-label="{e(nav2.T["all"][ix])}">{"".join(tabs)}'
            f'<a class="nv-hub" href="{url(lang, "c/")}">🧭 <span>{e(nav2.T["all"][ix])}</span></a></div>'
            f'<div class="nv-panes">{"".join(panes)}</div></div>')

def cat_extras(lang):
    """Blocks added to a section page: figures in the hero, sort chips, read-aloud and QR share."""
    stats = (f'<div class="cp3-stats" id="cp3Stats" hidden><span><b data-s="n">0</b> {e(t("offers", lang))}</span>'
             f'<span><b data-s="low">-</b> {e(t("low", lang))}</span><span><b data-s="rate">-</b> {e(t("best", lang))}</span></div>')
    tools = (f'<div class="cp3-tools"><div class="cp3-sort" role="group" aria-label="{e(t("sort", lang))}">'
             f'<button type="button" class="on" data-sort="sold">{e(t("s_sold", lang))}</button>'
             f'<button type="button" data-sort="low">{e(t("s_low", lang))}</button>'
             f'<button type="button" data-sort="rate">{e(t("s_rate", lang))}</button></div>'
             f'<button type="button" class="cp3-say" id="cp3Say" aria-pressed="false"><span aria-hidden="true">🔊</span> <span class="l1">{e(t("listen", lang))}</span><span class="l2" hidden>{e(t("stop", lang))}</span></button>'
             f'<span class="cp3-pick" hidden>{e(t("pick", lang))}</span></div>')
    share = (f'<div class="cp3-share"><div class="cp3-qr" id="cp3Qr" aria-hidden="true"></div><div><h2>{e(t("share", lang))}</h2>'
             f'<p>{e(t("shareP", lang))}</p><span id="cp3Ok" hidden>{e(t("copied", lang))}</span><div class="cp3-sb"><button type="button" id="cp3Copy">{e(t("copy", lang))}</button>'
             f'<a id="cp3Wa" href="#" target="_blank" rel="noopener">WhatsApp</a><a id="cp3Tg" href="#" target="_blank" rel="noopener">Telegram</a></div></div></div>')
    return stats, tools, share

CSS = r"""
/* ---------- nav3: world-class sections menu ---------- */
.tone-cyan{--t1:#7FE9FF;--t2:#1594C9}
.mega{background:linear-gradient(180deg,#0A1A3F 0%,#081430 100%)!important;backdrop-filter:none!important}
.nv3-veil{position:fixed;inset:0;z-index:59;background:rgba(3,8,22,.62);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);opacity:0;pointer-events:none;transition:opacity .25s}
body.nv3-open .nv3-veil{opacity:1;pointer-events:auto}
.nv3 .nv-ic{font-style:normal;display:grid;place-items:center;position:relative;overflow:hidden;color:#fff;
  background:linear-gradient(145deg,var(--t1,#FFD27A),var(--t2,#C98A1E));box-shadow:0 10px 22px -12px var(--t2,#C98A1E),inset 0 1px 0 rgba(255,255,255,.45),inset 0 -6px 12px rgba(0,0,0,.18)}
.nv3 .nv-ic::after{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.45),transparent 45%);pointer-events:none}
.nv3 .nv-tab i.nv-ic{width:38px;height:38px;border-radius:13px;font-size:18px;filter:saturate(.85)}
.nv3 .nv-tab[aria-selected="true"] i.nv-ic{background:linear-gradient(145deg,var(--t1),var(--t2));transform:scale(1.08) rotate(-4deg);filter:none}
.nv3 .nv-tab[aria-selected="true"]{background:linear-gradient(90deg,color-mix(in srgb,var(--t1) 22%,transparent),transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--t1) 45%,transparent)}
.nv3 .nv-ph>i.nv-ic{width:56px;height:56px;border-radius:18px;font-size:28px}
.nv3 .nv-ph b{font-size:21px;letter-spacing:-.2px}
.nv3 .nv-deals{background:linear-gradient(135deg,#FFE3A0,#F2C266)}
.nv-body{display:grid;grid-template-columns:minmax(230px,280px) 1fr;gap:14px;align-items:start}
.nv-feat{position:relative;display:flex;flex-direction:column;border-radius:22px;overflow:hidden;text-decoration:none;color:#fff;min-height:100%;
  background:radial-gradient(120% 80% at 50% 0%,color-mix(in srgb,var(--t1) 35%,transparent),transparent 65%),linear-gradient(170deg,#132A5C,#0A1A3F);
  border:1px solid color-mix(in srgb,var(--t1) 45%,transparent);box-shadow:0 24px 50px -28px var(--t2);transition:transform .3s cubic-bezier(.2,.7,.2,1),box-shadow .3s}
.nv-feat:hover{transform:translateY(-4px);box-shadow:0 30px 60px -26px var(--t2)}
.nv-fimg{position:relative;display:grid;place-items:center;aspect-ratio:1/1;margin:12px 12px 0;border-radius:16px;background:radial-gradient(circle at 50% 40%,#fff,#E9EEF9);overflow:hidden}
.nv-fimg i{font-style:normal;font-size:64px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.25))}
.nv-fimg img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:8px;transition:transform .6s}
.nv-feat:hover .nv-fimg img{transform:scale(1.06)}
.nv-fx{display:flex;flex-direction:column;gap:5px;padding:12px 14px 14px}
.nv-fb{font-style:normal;font-size:11.5px;font-weight:700;color:#FFE3A0;letter-spacing:.2px}
.nv-ft{font-size:16px}
.nv-fn{font-size:12.5px;color:rgba(255,255,255,.65);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:0}
.nv-fp{font-size:22px;font-weight:800;color:#fff;min-height:0}
.nv-go{margin-top:4px;align-self:flex-start;font-size:13px;font-weight:700;padding:7px 13px;border-radius:999px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18)}
.nv-feat:hover .nv-go{background:#F2C266;color:#1A1250;border-color:#F2C266}
.nv3 .nv-cards{grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}
.nv3 .nv-c{flex-direction:column;align-items:stretch;gap:0;padding:0;overflow:hidden;border-radius:18px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08)}
.nv-img{position:relative;display:grid;place-items:center;aspect-ratio:16/11;background:linear-gradient(150deg,color-mix(in srgb,var(--t1) 30%,#13285A),#0C1D45);overflow:hidden}
.nv-img i{font-style:normal;font-size:34px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.35));transition:transform .35s}
.nv-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:8px;background:radial-gradient(circle at 50% 45%,#fff,#E9EEF9);opacity:0;transition:opacity .4s,transform .5s}
.nv-img img.on{opacity:1}
.nv-t{display:flex;flex-direction:column;gap:3px;padding:10px 12px 12px}
.nv3 .nv-c b{font-size:14px}
.nv3 .nv-c small{font-size:12px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.nv-p{font-style:normal;font-size:12.5px;font-weight:700;color:#7FE9FF;min-height:16px}
.nv3 .nv-c:hover{transform:translateY(-4px);border-color:color-mix(in srgb,var(--t1) 60%,transparent);box-shadow:0 18px 36px -20px var(--t2)}
.nv3 .nv-c:hover .nv-img img{transform:scale(1.07)}
.nv3 .nv-c:hover .nv-img i{transform:scale(1.15) rotate(-6deg)}
.nv-c.ld .nv-img::after,.nv-feat.ld .nv-fimg::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.16) 50%,transparent 70%);background-size:200% 100%;animation:nv3sh 1.1s linear infinite}
@keyframes nv3sh{from{background-position:120% 0}to{background-position:-80% 0}}
@media (max-width:1100px){.nv-body{grid-template-columns:1fr}.nv-feat{flex-direction:row;min-height:0}.nv-fimg{width:150px;flex:none;margin:12px}.nv-fx{justify-content:center}}
@media (max-width:980px){
 .nv3 .nv-tab i.nv-ic{width:30px;height:30px;font-size:15px;border-radius:999px}
 .nv3 .nv-cards{grid-template-columns:1fr 1fr;gap:10px}
 .nv3 .nv-c{flex-direction:column;padding:0}
 .nv3 .nv-c small{display:none}
 .nv-fimg{width:112px;margin:10px}.nv-fimg i{font-size:44px}.nv-ft{font-size:15px}.nv-fp{font-size:19px}
 .nv3 .nv-ph>i.nv-ic{width:44px;height:44px;font-size:22px;border-radius:14px}.nv3 .nv-ph b{font-size:17px}}
@media (prefers-reduced-motion:reduce){.nv-feat,.nv3 .nv-c,.nv-img img,.nv-fimg img,.nv-img i{transition:none}.nv-c.ld .nv-img::after,.nv-feat.ld .nv-fimg::after{animation:none}}

/* ---------- nav3: section pages ---------- */
.cp3-hero{position:relative}
.cp3-ic{font-style:normal;width:72px;height:72px;border-radius:22px;font-size:36px;display:grid;place-items:center;margin-bottom:14px;position:relative;overflow:hidden;
  background:linear-gradient(145deg,var(--t1,#FFD27A),var(--t2,#C98A1E));box-shadow:0 18px 36px -16px var(--t2,#C98A1E),inset 0 1px 0 rgba(255,255,255,.5),inset 0 -8px 16px rgba(0,0,0,.18)}
.cp3-ic::after{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.5),transparent 45%)}
.cp3-stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.cp3-stats span{display:inline-flex;align-items:baseline;gap:6px;padding:9px 14px;border-radius:14px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);color:rgba(255,255,255,.75);font-size:13.5px}
.cp3-stats b{color:#fff;font-size:19px;font-weight:800}
.cp3-tools{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:4px 0 16px}
.cp3-sort{display:flex;gap:6px;flex-wrap:wrap;padding:4px;border-radius:999px;background:var(--surface);border:1px solid var(--line)}
.cp3-sort button,.cp3-say{font:inherit;font-size:13.5px;font-weight:600;border:0;border-radius:999px;padding:8px 14px;cursor:pointer;background:transparent;color:inherit;transition:background .2s,color .2s}
.cp3-sort button.on{background:linear-gradient(135deg,#FFE3A0,#F2C266);color:#1A1250}
.cp3-say{margin-inline-start:auto;background:var(--surface);border:1px solid var(--line)}
.cp3-say[aria-pressed="true"]{background:#0A1A3F;color:#fff}
#cpGrid.cp3 article.deal{transition:transform .3s cubic-bezier(.2,.7,.2,1),box-shadow .3s}
#cpGrid.cp3 article.deal:hover{transform:translateY(-5px);box-shadow:0 24px 44px -26px rgba(10,26,63,.55)}
#cpGrid.cp3 article.deal .shot{background:radial-gradient(circle at 50% 45%,#fff,#EEF2FA);border-radius:16px}
#cpGrid.cp3 article.cp3-top{position:relative;outline:2px solid #F2C266;outline-offset:-2px}
#cpGrid.cp3 article.cp3-top .cp3-b{position:absolute;top:12px;inset-inline-start:12px;z-index:2;font-size:12.5px;font-weight:800;padding:6px 11px;border-radius:999px;background:linear-gradient(135deg,#FFE3A0,#F2C266);color:#3A2600;box-shadow:0 8px 18px -8px rgba(242,194,102,.9)}
#cpGrid.cp3 article.cp3-top .cp3-b{z-index:5}
@media (min-width:900px){#cpGrid.cp3 article.cp3-top{grid-column:span 2;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:20px;align-content:center;grid-auto-rows:min-content}
 #cpGrid.cp3 article.cp3-top>a:first-of-type{grid-row:1/span 4;align-self:center}#cpGrid.cp3 article.cp3-top .shot{width:100%;max-height:300px;object-fit:contain}
 #cpGrid.cp3 article.cp3-top h3{font-size:19px;-webkit-line-clamp:4}#cpGrid.cp3 article.cp3-top .priceRow b{font-size:28px}}
.cp3-show{display:none}
@media (min-width:1000px){.cp3-hero{max-width:none!important;width:100%}.cp3-hero>h1,.cp3-hero>p,.cp3-hero>.cp3-stats{max-width:min(680px,calc(100% - 340px))}
 .cp3-show{display:flex;flex-direction:column;gap:8px;position:absolute;inset-inline-end:0;top:50%;transform:translateY(-50%) rotate(-2deg);width:270px;padding:14px;border-radius:26px;text-decoration:none;color:#17123D;
  background:rgba(255,255,255,.96);box-shadow:0 40px 80px -30px rgba(0,0,0,.85),0 0 0 6px color-mix(in srgb,var(--t1) 35%,transparent);animation:cp3f 7s ease-in-out infinite}
 .cp3-show img{width:100%;aspect-ratio:1/1;object-fit:contain;border-radius:18px;background:radial-gradient(circle at 50% 40%,#fff,#EEF0FA)}
 .cp3-show b{font-size:15px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
 .cp3-show em{font-style:normal;font-size:24px;font-weight:800}
 .cp3-show span{align-self:flex-start;font-size:12.5px;font-weight:800;padding:5px 10px;border-radius:999px;background:linear-gradient(135deg,#FFE3A0,#F2C266);color:#3A2600}}
@keyframes cp3f{0%,100%{transform:translateY(-50%) rotate(-2deg)}50%{transform:translateY(calc(-50% - 10px)) rotate(-1deg)}}
@media (prefers-reduced-motion:reduce){.cp3-show{animation:none}}
.cp3-share{display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:center;margin-top:22px;background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:18px 22px}
.cp3-share h2{font-size:18px;margin:0 0 6px}.cp3-share p{margin:0 0 12px;opacity:.8}
.cp3-qr{width:132px;height:132px;padding:8px;border-radius:16px;background:#fff;display:grid;place-items:center}
.cp3-qr img,.cp3-qr canvas,.cp3-qr svg{width:100%;height:100%}
.cp3-sb{display:flex;flex-wrap:wrap;gap:8px}
.cp3-sb button,.cp3-sb a{font:inherit;font-size:13.5px;font-weight:700;padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:transparent;color:inherit;text-decoration:none;cursor:pointer}
.cp3-sb button{background:linear-gradient(135deg,#FFE3A0,#F2C266);color:#1A1250;border:0}
@media (max-width:560px){.cp3-sort{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;max-width:100%}.cp3-sort::-webkit-scrollbar{display:none}.cp3-sort button{white-space:nowrap;flex:none}.cp3-share{grid-template-columns:1fr;justify-items:start}.cp3-say{margin-inline-start:0}.cp3-ic{width:58px;height:58px;font-size:29px;border-radius:18px}}
"""

JS = r"""
;(function(){
/* ---- nav3: menu photos and prices, dimmed page behind the menu ---- */
var mega=document.getElementById('mega'),grid=document.querySelector('.mg-grid.nv3');if(!mega||!grid)return;
var L=document.documentElement.lang||'en',FROM=((grid.querySelector('.nv-from')||{}).textContent||'').trim(),cache={},done={};
try{cache=JSON.parse(sessionStorage.getItem('nv3t_'+L)||'{}')}catch(e){}
var veil=document.createElement('div');veil.className='nv3-veil';document.body.appendChild(veil);
function sync(){var open=!mega.hidden&&!document.body.classList.contains('sheet-mega');document.body.classList.toggle('nv3-open',open);if(!mega.hidden)load(cur())}
function cur(){return grid.querySelector('.nv-pane:not([hidden])')}
function fill(p){var ks=[].slice.call(p.querySelectorAll('[data-k]')),used={};ks.forEach(function(a){var d=cache[a.dataset.k];a.classList.remove('ld');if(!d)return;
  var im=a.querySelector('img'),src=[d.img].concat(d.alts||[]).filter(function(x){return x&&!used[x]})[0]||d.img;
  used[src]=1;
  if(im&&src&&!im.getAttribute('src')){im.onload=function(){im.classList.add('on')};im.src=src;im.hidden=false}
  var pr=a.querySelector('.nv-p');if(pr&&d.low)pr.textContent=FROM+' $'+d.low;
  if(a.classList.contains('nv-feat')){var n=a.querySelector('.nv-fn'),f=a.querySelector('.nv-fp');if(n&&d.title)n.textContent=d.title;if(f&&d.price)f.textContent='$'+d.price}})}
function load(p){if(!p)return;var i=p.dataset.i;if(done[i])return fill(p);done[i]=1;
  var ks=[],seen={};[].forEach.call(p.querySelectorAll('[data-k]'),function(a){var k=a.dataset.k;if(!seen[k]){seen[k]=1;if(!cache[k])ks.push(k)}});
  if(!ks.length)return fill(p);
  [].forEach.call(p.querySelectorAll('[data-k]'),function(a){if(!cache[a.dataset.k])a.classList.add('ld')});
  var pre=window.__dnThumbs;if(pre){ks.forEach(function(k){if(pre[k])cache[k]=pre[k]});return fill(p)}
  fetch('/api/products?thumbs='+ks.slice(0,12).join(',')+'&lang='+L).then(function(r){return r.ok?r.json():null}).then(function(j){
    if(j&&j.thumbs){for(var k in j.thumbs)cache[k]=j.thumbs[k];try{sessionStorage.setItem('nv3t_'+L,JSON.stringify(cache))}catch(e){}}
    fill(p)}).catch(function(){fill(p)})}
new MutationObserver(sync).observe(mega,{attributes:true,attributeFilter:['hidden']});
new MutationObserver(function(){if(!mega.hidden)load(cur())}).observe(grid.querySelector('.nv-panes'),{subtree:true,attributes:true,attributeFilter:['hidden']});
new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:['class']});
veil.addEventListener('click',function(){var b=document.querySelector('.mg-btn');if(b&&!mega.hidden)b.click()});
})();
;(function(){
/* ---- nav3: section pages ---- */
var g=document.getElementById('cpGrid');if(!g)return;g.classList.add('cp3');
var L=document.documentElement.lang||'en',st=document.getElementById('cp3Stats'),pick=(document.querySelector('.cp3-pick')||{}).textContent||'';
function num(s){var m=String(s||'').replace(/,/g,'').match(/[\d.]+/);return m?parseFloat(m[0]):0}
function info(a){var pr=a.querySelector('.priceRow b'),me=(a.querySelector('.meta')||{}).textContent||'';
  var r=me.match(/★\s*([\d.]+)/),s=me.match(/([\d,.]+)\s*[^\d★·]/);return {p:num(pr&&pr.textContent),r:r?parseFloat(r[1]):0,s:s?num(s[1]):0}}
function badge(a){[].forEach.call(g.querySelectorAll('.cp3-top'),function(x){x.classList.remove('cp3-top');var b=x.querySelector('.cp3-b');if(b)b.remove()});a.classList.add('cp3-top');var b=document.createElement('span');b.className='cp3-b';b.textContent=pick;a.insertBefore(b,a.firstChild)}
function decorate(){var it=[].slice.call(g.querySelectorAll('article.deal'));if(!it.length)return false;
  it.forEach(function(a,i){a._i=a._i==null?i:a._i;a._d=info(a)});
  var low=Math.min.apply(null,it.map(function(a){return a._d.p||1e9})),rate=Math.max.apply(null,it.map(function(a){return a._d.r}));
  if(st){st.querySelector('[data-s="n"]').textContent=it.length;st.querySelector('[data-s="low"]').textContent=low<1e9?'$'+low:'-';
    st.querySelector('[data-s="rate"]').textContent=rate?(rate>5?rate+'%':'★ '+rate):'-';st.hidden=false}
  badge(it[0]);
  var h=document.querySelector('.cp3-hero'),a0=it[0].querySelector('a'),im=it[0].querySelector('img');
  if(h&&a0&&im&&!h.querySelector('.cp3-show')){var c=document.createElement('a');c.className='cp3-show';c.href=a0.href;c.target='_blank';c.rel='sponsored nofollow noopener';
    var i2=document.createElement('img');i2.src=im.src;i2.alt='';var sp=document.createElement('span');sp.textContent=pick;var b=document.createElement('b');b.textContent=(it[0].querySelector('h3')||{}).textContent||'';
    var em=document.createElement('em');em.textContent=(it[0].querySelector('.priceRow b')||{}).textContent||'';c.appendChild(i2);c.appendChild(sp);c.appendChild(b);c.appendChild(em);h.appendChild(c)}
  return true}
if(!decorate()){new MutationObserver(function(m,o){if(decorate())o.disconnect()}).observe(g,{childList:true})}
[].forEach.call(document.querySelectorAll('.cp3-sort button'),function(b){b.addEventListener('click',function(){
  [].forEach.call(document.querySelectorAll('.cp3-sort button'),function(x){x.classList.toggle('on',x===b)});
  var it=[].slice.call(g.querySelectorAll('article.deal')),k=b.dataset.sort;
  it.sort(function(a,c){return k==='low'?(a._d.p-c._d.p):k==='rate'?(c._d.r-a._d.r):(a._i-c._i)});
  it.forEach(function(a){g.appendChild(a)});if(it[0])badge(it[0])})});
/* read aloud: words only (no emoji, symbols or links) */
var say=document.getElementById('cp3Say');
function clean(s){return String(s||'').replace(/https?:\/\/\S+|www\.\S+/g,' ').replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u{200D}]/gu,' ').replace(/[★☆•·→←⚠️#*_|<>\[\]{}~^=+\/\\]/g,' ').replace(/\s+/g,' ').trim()}
if(say&&window.speechSynthesis){say.addEventListener('click',function(){var on=say.getAttribute('aria-pressed')==='true';speechSynthesis.cancel();
  function set(v){say.setAttribute('aria-pressed',v?'true':'false');say.querySelector('.l1').hidden=v;say.querySelector('.l2').hidden=!v}
  if(on)return set(false);
  var parts=[document.querySelector('.hero h1'),document.querySelector('.hero p')].concat([].slice.call(document.querySelectorAll('.cp-tips li,.cp-avoid')))
    .map(function(n){return n?clean(n.textContent):''}).filter(Boolean);
  var vs=speechSynthesis.getVoices(),lc=L==='ar'?'ar':L==='fr'?'fr':'en',v=vs.filter(function(x){return (x.lang||'').toLowerCase().indexOf(lc)===0})[0];
  set(true);parts.forEach(function(p,i){var u=new SpeechSynthesisUtterance(p);u.lang=L==='ar'?'ar-SA':L==='fr'?'fr-FR':'en-US';if(v)u.voice=v;
    if(i===parts.length-1)u.onend=function(){set(false)};speechSynthesis.speak(u)})})}else if(say){say.hidden=true}
/* share: QR code, copy, WhatsApp, Telegram */
var url=location.origin+location.pathname,title=document.title,qr=document.getElementById('cp3Qr');
var wa=document.getElementById('cp3Wa'),tg=document.getElementById('cp3Tg'),cp=document.getElementById('cp3Copy');
if(wa)wa.href='https://wa.me/?text='+encodeURIComponent(title+' '+url);
if(tg)tg.href='https://t.me/share/url?url='+encodeURIComponent(url)+'&text='+encodeURIComponent(title);
if(cp)cp.addEventListener('click',function(){var t=cp.textContent;(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(function(){cp.textContent=((document.getElementById('cp3Ok')||{}).textContent||'✓');setTimeout(function(){cp.textContent=t},1600)}).catch(function(){})});
if(qr){var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js';s.async=true;
  s.onload=function(){try{var q=qrcode(0,'M');q.addData(url);q.make();qr.innerHTML=q.createSvgTag({cellSize:4,margin:0,scalable:true})}catch(e){}};document.head.appendChild(s)}
})();
"""
