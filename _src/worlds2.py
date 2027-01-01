# -*- coding: utf-8 -*-
"""worlds2: "Shop by world" on the home page, redesigned (Dec 2026).
- One place only: the footer world chips are dropped (the sections menu and this block cover it).
- Bento grid: 4 large world cards (2x2) with a fanned stack of real product photos, and 12
  compact cards with a round product photo. Photos and "from $X" come live from
  /api/products?thumbs=... (shared browser cache with the sections menu), loaded when the block
  scrolls into view. Section chips inside each card link straight to the section page.
- Touches: per-world gradient mesh, cursor spotlight, shine sweep, photos that fan out on hover,
  staggered entrance; all motion off with prefers-reduced-motion.
Server-rendered for ar/en; FR goes through frtr (every English string is registered below)."""
from html import escape as e
import nav2, frtr

TXT = {  # key: (ar, en, fr)
 "h": ("تسوّق حسب العالم", "Shop by world", "Acheter par univers"),
 "kicker": ("🧭 عوالم DoniaNova", "🧭 DoniaNova worlds", "🧭 Univers DoniaNova"),
 "p": ("{w} عالماً و{s} قسماً بصور وأسعار حيّة من علي إكسبريس. اختر عالمك.",
       "{w} worlds and {s} sections with live photos and prices from AliExpress. Pick yours.",
       "{w} univers et {s} rayons avec photos et prix en direct d'AliExpress. Choisissez le vôtre."),
 "secs": ("أقسام", "sections", "rayons"),
 "from": ("ابتداءً من", "from", "dès"),
 "go": ("اكتشف العالم", "Explore", "Explorer"),
 "all": ("كل الأقسام", "All sections", "Tous les rayons"),
 "nova_h": ("لا تعرف ماذا تختار؟", "Not sure what to pick?", "Vous hésitez ?"),
 "nova_p": ("اسأل نوفا: يبحث ويقارن لك بين المنتجات بأسعارها الحالية.",
            "Ask Nova: it searches and compares products at their current prices.",
            "Demandez à Nova : il cherche et compare les produits à leurs prix actuels."),
 "nova_b": ("✨ اسأل نوفا", "✨ Ask Nova", "✨ Demander à Nova"),
}
def t(k, lang): return TXT[k][0] if lang == "ar" else TXT[k][1]

def register_fr():
    for k, (a, b, c) in TXT.items():
        if b not in frtr.FR: frtr.FR[b] = c

BIG = {0, 1, 2, 3}  # Trending, Ramadan, Smart home, Car
# One colour pair per world (hues the "lab" recolor keeps), so the 16 cards are told apart at a glance
PAL = [("#FFA24C", "#C2410C"), ("#FFD27A", "#065F46"), ("#2FD6C8", "#0B7F86"), ("#FF7A7A", "#B91C1C"),
       ("#6FB8FF", "#2457D6"), ("#5CF2FF", "#0A84C6"), ("#7DD3FC", "#1D4ED8"), ("#4ADE80", "#15803D"),
       ("#FBBF24", "#B45309"), ("#38BDF8", "#0369A1"), ("#A3E635", "#4D7C0F"), ("#FB923C", "#9A3412"),
       ("#F87171", "#991B1B"), ("#5EEAD4", "#0F766E"), ("#34D399", "#047857"), ("#FCD34D", "#A16207")]

def section(lang, W, url, ask=True):
    ar = lang == "ar"; ix = 0 if ar else 1
    arrow = "←" if ar else "→"
    NS = len({k for w in W for k, _ in w["items"]})   # unique sections (a section can sit in two worlds)
    cards = []
    for i, w in enumerate(W):
        hook = nav2.WORLD_HOOK[i][ix] if i < len(nav2.WORLD_HOOK) else ""
        big = i in BIG
        side = " wx-e" if big and i % 2 else ""
        n = len(w["items"])
        keys = [k for k, _ in w["items"][:3 if big else 1]]
        photos = "".join(f'<span class="wx-ph wx-ph{j}" data-k="{k}"><i aria-hidden="true">{nav2.ICON.get(k, w["ic"])}</i><img alt="" loading="lazy" hidden></span>'
                         for j, k in enumerate(keys))
        chips = "".join(f'<a class="wx-chip" href="/{lang}/c/{k}/">{e(nm)}</a>' for k, nm in w["items"][:4 if big else 2])
        cards.append(
            f'<div class="wx{" wx-big" if big else ""}{side} tone-{w["tone"]}" style="--d:{i};--t1:{PAL[i % len(PAL)][0]};--t2:{PAL[i % len(PAL)][1]}" data-ks="{",".join(keys)}">'
            f'<span class="wx-mesh" aria-hidden="true"></span><span class="wx-spot" aria-hidden="true"></span><span class="wx-shine" aria-hidden="true"></span>'
            f'<div class="wx-photos" aria-hidden="true">{photos}</div>'
            f'<div class="wx-body"><span class="wx-top"><i class="wx-ic" aria-hidden="true">{w["ic"]}</i><em class="wx-n"><span>{n}</span> {e(t("secs", lang))}</em></span>'
            f'<a class="wx-a" href="{url(lang, "c/")}#w{i}"><b>{e(w["name"])}</b></a>'
            + (f'<small class="wx-hook">{e(hook)}</small>' if hook and big else '')
            + f'<span class="wx-chips">{chips}</span>'
            f'<span class="wx-foot"><span class="wx-from" data-from="{e(t("from", lang))}"></span>'
            f'<span class="wx-go">' + (f'<span>{e(t("go", lang))}</span>' if big else '') + f'<i aria-hidden="true">{arrow}</i></span></span></div></div>')
    fill = lambda x: x.replace("{w}", str(len(W))).replace("{s}", str(NS))
    p = fill(t("p", lang))
    if lang != "ar": frtr.FR.setdefault(p, fill(TXT["p"][2]))
    return (f'<section id="cats" class="wx-s"><div class="wrap">'
            f'<div class="wx-head"><span class="wx-kick">{e(t("kicker", lang))}</span><h2>{e(t("h", lang))}</h2><p>{e(p)}</p>'
            f'<a class="wx-all" href="{url(lang, "c/")}">{e(t("all", lang))} <span aria-hidden="true">{arrow}</span></a></div>'
            f'<div class="wx-grid">{"".join(cards)}</div>'
            + (f'<div class="ask-nova"><div><b>{e(t("nova_h", lang))}</b><p>{e(t("nova_p", lang))}</p></div>'
               f'<button type="button" class="btn btn-gold" onclick="var f=document.querySelector(\'.nova-fab\');if(f)f.click()">{e(t("nova_b", lang))}</button></div>' if ask else '')
            + '</div></section>')

CSS = r"""
/* ---------- worlds2: shop by world ---------- */
.wx-s{padding:70px 0 40px;position:relative}
.wx-head{display:grid;justify-items:center;text-align:center;gap:10px;margin:0 auto 34px;max-width:720px}
.wx-kick{font-size:12.5px;font-weight:800;letter-spacing:.06em;color:#0A84C6;background:linear-gradient(90deg,rgba(92,242,255,.16),rgba(255,210,122,.18));padding:7px 14px;border-radius:999px}
.wx-head h2{font-size:clamp(30px,4.2vw,48px);line-height:1.1;margin:0;letter-spacing:-.02em;background:linear-gradient(100deg,#0A1A3F 10%,#1D4ED8 45%,#0A84C6 70%,#C98A1E 95%);-webkit-background-clip:text;background-clip:text;color:transparent}
.wx-head p{margin:0;color:#52607a;font-size:16px;line-height:1.7}
.wx-all{display:inline-flex;gap:8px;align-items:center;font-weight:700;font-size:14px;color:#0A1A3F;text-decoration:none;padding:9px 18px;border-radius:999px;border:1px solid rgba(10,26,63,.14);background:#fff;box-shadow:0 6px 18px -10px rgba(10,26,63,.35);transition:transform .25s,box-shadow .25s}
.wx-all:hover{transform:translateY(-2px);box-shadow:0 12px 26px -12px rgba(10,26,63,.45)}
.wx-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:minmax(226px,auto);grid-auto-flow:dense;gap:18px}
.wx{position:relative;isolation:isolate;overflow:hidden;border-radius:26px;color:#fff;
 background:linear-gradient(150deg,color-mix(in srgb,var(--t2) 92%,#000) 0%,#0B1838 62%,#081430 100%);
 box-shadow:0 1px 0 rgba(255,255,255,.12) inset,0 18px 40px -22px color-mix(in srgb,var(--t2) 80%,#000);
 transition:transform .45s cubic-bezier(.2,.8,.2,1),box-shadow .45s}
.wx-js .wx{opacity:0;transform:translateY(26px) scale(.98)}
.wx-js.in .wx{opacity:1;transform:none;transition:opacity .7s calc(var(--d)*45ms),transform .7s cubic-bezier(.2,.8,.2,1) calc(var(--d)*45ms),box-shadow .45s}
.wx::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;background:linear-gradient(140deg,color-mix(in srgb,var(--t1) 70%,transparent),rgba(255,255,255,.06) 40%,color-mix(in srgb,var(--t1) 40%,transparent));
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none;z-index:3}
.wx-js.in .wx:hover{transform:translateY(-8px)}
.wx-js.in.done .wx{transition:transform .45s cubic-bezier(.2,.8,.2,1),box-shadow .45s}
.wx-big{grid-column:span 2;grid-row:span 2}
.wx-big.wx-e{grid-column:3/span 2}
.wx-mesh{position:absolute;inset:-30%;z-index:-1;background:
 radial-gradient(40% 40% at 85% 15%,color-mix(in srgb,var(--t1) 55%,transparent),transparent 70%),
 radial-gradient(35% 35% at 10% 90%,color-mix(in srgb,var(--t2) 70%,transparent),transparent 70%),
 radial-gradient(30% 30% at 60% 70%,rgba(255,255,255,.07),transparent 70%);
 animation:wxMesh 14s ease-in-out infinite alternate}
@keyframes wxMesh{to{transform:translate(4%,-3%) rotate(6deg)}}
.wx-spot{position:absolute;inset:0;z-index:0;opacity:0;transition:opacity .35s;pointer-events:none;
 background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),rgba(255,255,255,.16),transparent 60%)}
.wx:hover .wx-spot{opacity:1}
.wx-shine{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.22) 50%,transparent 65%);transform:translateX(-120%)}
.wx:hover .wx-shine{transform:translateX(120%);transition:transform 1s ease}
.wx:hover{transform:translateY(-8px);box-shadow:0 1px 0 rgba(255,255,255,.16) inset,0 34px 60px -26px color-mix(in srgb,var(--t1) 75%,#000)}
.wx-body{position:relative;z-index:1;display:flex;flex-direction:column;gap:8px;height:100%;padding:20px 20px 18px}
.wx-top{display:flex;align-items:center;justify-content:space-between;gap:8px}
.wx-ic{font-style:normal;font-size:24px;width:50px;height:50px;display:grid;place-items:center;border-radius:16px;
 background:linear-gradient(150deg,color-mix(in srgb,var(--t1) 90%,#fff),var(--t2));box-shadow:0 10px 24px -8px color-mix(in srgb,var(--t1) 80%,transparent),0 1px 0 rgba(255,255,255,.5) inset}
.wx-n{font-style:normal;font-size:12px;font-weight:700;padding:5px 11px;border-radius:999px;background:rgba(255,255,255,.12);backdrop-filter:blur(6px);border:1px solid rgba(255,255,255,.14)}
.wx-a{color:#fff;text-decoration:none;margin-top:auto}
.wx-a::after{content:"";position:absolute;inset:0;z-index:0}
.wx-a b{display:block;font-size:19px;line-height:1.3;max-width:62%}
.wx-hook{color:rgba(255,255,255,.75);font-size:14.5px;line-height:1.6;max-width:52%}
.wx-chips{display:flex;flex-wrap:wrap;gap:6px;max-width:62%;position:relative;z-index:2}
.wx-chip{font-size:12px;color:#fff;text-decoration:none;padding:5px 10px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);transition:background .2s,border-color .2s}
.wx-chip:hover{background:color-mix(in srgb,var(--t1) 35%,transparent);border-color:color-mix(in srgb,var(--t1) 70%,transparent)}
.wx-foot{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:6px}
.wx-from{font-size:13px;color:rgba(255,255,255,.7);min-height:1.2em}
.wx-from b{color:var(--t1);font-size:17px;margin-inline-start:4px}
.wx-go{display:inline-flex;align-items:center;gap:8px;font-weight:800;font-size:14px}
.wx-go i{font-style:normal;width:36px;height:36px;display:grid;place-items:center;border-radius:50%;background:#fff;color:#0A1A3F;box-shadow:0 8px 20px -8px color-mix(in srgb,var(--t1) 90%,transparent);transition:transform .35s}
.wx:hover .wx-go i{transform:translateX(var(--gx,6px))}
[dir=rtl] .wx{--gx:-6px}
/* photos */
.wx-photos{position:absolute;z-index:1;pointer-events:none}
.wx-ph{position:absolute;display:grid;place-items:center;overflow:hidden;background:#fff;box-shadow:0 18px 36px -14px rgba(0,0,0,.6),0 0 0 3px rgba(255,255,255,.9);transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.wx-ph i{font-style:normal;font-size:34px;filter:grayscale(.1)}
.wx-ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .5s}
.wx-ph img.on{opacity:1}
.wx-ph.ld{background:linear-gradient(100deg,#eef2f8 30%,#fff 50%,#eef2f8 70%);background-size:300% 100%;animation:wxShim 1.2s linear infinite}
@keyframes wxShim{to{background-position:-150% 0}}
/* small card: round photo top corner */
.wx:not(.wx-big) .wx-photos{inset-inline-end:16px;top:16px;width:84px;height:84px}
.wx:not(.wx-big) .wx-ph{inset:0;border-radius:50%}
.wx:not(.wx-big) .wx-n{display:none}
.wx:not(.wx-big):hover .wx-ph0{transform:scale(1.08) rotate(-4deg)}
.wx:not(.wx-big) .wx-a b,.wx:not(.wx-big) .wx-chips{max-width:100%}
.wx:not(.wx-big) .wx-body{padding-top:112px}
.wx:not(.wx-big) .wx-top{position:absolute;top:20px;inset-inline-start:20px}
/* big card: fanned stack */
.wx-big .wx-body{padding:30px 30px 26px;gap:12px}
.wx-big .wx-ic{width:64px;height:64px;font-size:32px;border-radius:20px}
.wx-big .wx-a b{font-size:clamp(24px,2.4vw,32px);letter-spacing:-.01em}
.wx-big .wx-photos{inset-inline-end:26px;top:50%;width:42%;aspect-ratio:1;transform:translateY(-58%)}
.wx-big .wx-ph{width:62%;aspect-ratio:1;border-radius:22px;inset-inline-start:19%;top:12%}
.wx-big .wx-ph0{z-index:3;animation:wxBob 6s ease-in-out infinite}
.wx-big .wx-ph1{z-index:2;transform:translateX(-30%) rotate(-10deg) scale(.86)}
.wx-big .wx-ph2{z-index:1;transform:translateX(30%) rotate(10deg) scale(.86)}
[dir=rtl] .wx-big .wx-ph1{transform:translateX(30%) rotate(10deg) scale(.86)}
[dir=rtl] .wx-big .wx-ph2{transform:translateX(-30%) rotate(-10deg) scale(.86)}
.wx-big:hover .wx-ph1{transform:translateX(-46%) rotate(-16deg) scale(.88)}
.wx-big:hover .wx-ph2{transform:translateX(46%) rotate(16deg) scale(.88)}
[dir=rtl] .wx-big:hover .wx-ph1{transform:translateX(46%) rotate(16deg) scale(.88)}
[dir=rtl] .wx-big:hover .wx-ph2{transform:translateX(-46%) rotate(-16deg) scale(.88)}
@keyframes wxBob{50%{transform:translateY(-8px)}}
.wx-big .wx-go{padding:8px 8px 8px 18px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);backdrop-filter:blur(6px)}
[dir=rtl] .wx-big .wx-go{padding:8px 18px 8px 8px}
.wx-big .wx-chip{font-size:13px;padding:6px 12px}
@media (max-width:1080px){.wx-grid{grid-template-columns:repeat(2,1fr)}.wx-big,.wx-big.wx-e{grid-column:span 2;grid-row:span 1}.wx-big{min-height:300px}}
@media (max-width:620px){
 .wx-s{padding:46px 0 26px}.wx-head{margin-bottom:22px}.wx-head p{font-size:14.5px}
 .wx-grid{gap:12px;grid-auto-rows:minmax(160px,auto)}
 .wx-body{padding:14px 14px 13px}.wx-ic{width:42px;height:42px;font-size:20px;border-radius:13px}
 .wx-a b{font-size:15.5px}.wx-chips{display:none}
 .wx:not(.wx-big) .wx-photos{width:58px;height:58px;top:12px;inset-inline-end:12px}
 .wx:not(.wx-big) .wx-body{padding-top:80px}.wx:not(.wx-big) .wx-top{top:14px;inset-inline-start:14px}
 .wx-go i{width:30px;height:30px}
 .wx-big{min-height:250px}.wx-big .wx-body{padding:20px 18px}.wx-big .wx-chips{display:flex;max-width:58%}
 .wx-big .wx-ic{width:50px;height:50px;font-size:24px}.wx-big .wx-a b{font-size:22px;max-width:58%}
 .wx-big .wx-hook{max-width:56%;font-size:13px}
 .wx-big .wx-photos{width:44%;inset-inline-end:10px}
 .wx-big .wx-go span{display:none}.wx-big .wx-go{padding:4px;background:none;border:0}
}
@media (prefers-reduced-motion:reduce){.wx-js .wx,.wx-js.in .wx{opacity:1;transform:none;transition:none}.wx-mesh,.wx-big .wx-ph0,.wx-ph.ld{animation:none}.wx-shine{display:none}}
"""

JS = r"""
;(function(){
/* ---- worlds2: live photos + spotlight for the shop-by-world cards ---- */
var s=document.querySelector('.wx-s');if(!s)return;s.classList.add('wx-js');
var L=document.documentElement.lang||'en',cache={},started=0;
try{cache=JSON.parse(sessionStorage.getItem('nv3t_'+L)||'{}')}catch(e){}
function fill(){var used={};[].forEach.call(s.querySelectorAll('.wx'),function(c){
  var low=1e9;(c.dataset.ks||'').split(',').forEach(function(k){var d=cache[k];if(d&&d.low&&+d.low<low)low=+d.low});
  var f=c.querySelector('.wx-from');if(f&&low<1e9&&!f.firstChild){var hl=(document.documentElement.lang||'').slice(0,2);f.textContent=(hl=='fr'?'\u00C0 partir de':f.dataset.from)+' ';var b=document.createElement('b');b.textContent='$'+low;f.appendChild(b)}
  [].forEach.call(c.querySelectorAll('.wx-ph'),function(p){var d=cache[p.dataset.k];p.classList.remove('ld');if(!d)return;var im=p.querySelector('img');if(!im||im.getAttribute('src'))return;
    var src=[d.img].concat(d.alts||[]).filter(function(x){return x&&!used[x]})[0]||d.img;if(!src)return;used[src]=1;
    im.onload=function(){im.classList.add('on');var i=p.querySelector('i');if(i)i.style.visibility='hidden'};im.src=src;im.hidden=false})})}
function load(){if(started)return;started=1;
  var ks=[],seen={};[].forEach.call(s.querySelectorAll('.wx'),function(c){(c.dataset.ks||'').split(',').forEach(function(k){if(k&&!seen[k]&&!cache[k]){seen[k]=1;ks.push(k)}})});
  [].forEach.call(s.querySelectorAll('.wx-ph'),function(p){if(!cache[p.dataset.k])p.classList.add('ld')});
  var pre=window.__dnThumbs;if(pre){ks.forEach(function(k){if(pre[k])cache[k]=pre[k]});return fill()}
  if(!ks.length)return fill();
  var photo=[].map.call(s.querySelectorAll('.wx-ph'),function(p){return p.dataset.k}).filter(function(k){return ks.indexOf(k)>=0});
  var rest=ks.filter(function(k){return photo.indexOf(k)<0}),order=photo.concat(rest),batches=[];
  for(var i=0;i<order.length;i+=12)batches.push(order.slice(i,i+12));
  Promise.all(batches.map(function(b){return fetch('/api/products?thumbs='+b.join(',')+'&lang='+L).then(function(r){return r.ok?r.json():null}).then(function(j){
    if(j&&j.thumbs){for(var k in j.thumbs)cache[k]=j.thumbs[k];fill()}}).catch(function(){})})).then(function(){
    try{sessionStorage.setItem('nv3t_'+L,JSON.stringify(cache))}catch(e){}fill()})}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){s.classList.add('in');setTimeout(function(){s.classList.add('done')},1700);load();io.disconnect()}})},{rootMargin:'300px 0px'});io.observe(s)}
else{s.classList.add('in','done');load()}
s.addEventListener('pointermove',function(ev){var c=ev.target.closest&&ev.target.closest('.wx');if(!c)return;var r=c.getBoundingClientRect();
  c.style.setProperty('--mx',(ev.clientX-r.left)+'px');c.style.setProperty('--my',(ev.clientY-r.top)+'px')});
})();
"""
