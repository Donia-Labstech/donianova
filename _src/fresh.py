# -*- coding: utf-8 -*-
"""Fresh layer: tells the visitor that something new is on the site.
- the "Guides" button in the top menu lights up every few seconds, and carries a
  "New" badge while there is a guide the visitor has not opened yet;
- the "Deals" button gets a small live dot once a day, until the visitor opens the deals;
- a small floating card ("New on DoniaNova") names the newest guide(s) and today's
  comparison, once a day at most, and folds into a small bubble after a few seconds.
The newest guides are read from GUIDES at build time, so every rebuild (the agents
included) keeps it current. Today's deal comes live from /api/today."""
import json, datetime

FRESH_DAYS = 14   # a guide counts as new for two weeks (same rule as the cards' "New" badge)

def newest(GUIDES):
    """The guides published on the newest date (at most 2), if that date is recent."""
    dated = [g for g in GUIDES if g.get("date")]
    if not dated: return []
    top = max(g["date"] for g in dated)
    try:
        if (datetime.date.today() - datetime.date.fromisoformat(top)).days > FRESH_DAYS: return []
    except Exception: return []
    return [g for g in dated if g["date"] == top][-2:]

def guides_link(lang, href, current, GUIDES):
    ar = lang == "ar"
    new = newest(GUIDES)
    badge = f'<span class="fx-new" hidden>{"جديد" if ar else "New"}</span>' if new else ""
    key = (new[0]["date"] + ":" + ",".join(g["slug"] for g in new)) if new else ""
    cur = ' aria-current="page"' if current else ""
    return (f'<a href="{href}" class="nav-guide" data-fx="{key}"{cur}><span class="fx-ic" aria-hidden="true">📘</span>'
            f'<span class="fx-tx">{"أدلة الشراء" if ar else "Guides"}</span>{badge}</a>')

def fresh_js(GUIDES):
    from frtr import tr_text
    new = newest(GUIDES)
    data = {"key": (new[0]["date"] + ":" + ",".join(g["slug"] for g in new)) if new else "",
            "g": [{"slug": g["slug"],
                   "ar": g["ar"]["card"], "en": g["en"]["card"], "fr": tr_text(g["en"]["card"])} for g in new]}
    return "\nvar DN_FRESH=" + json.dumps(data, ensure_ascii=False) + ";\n" + FRESH_JS

CSS_FRESH = r"""
/* ==== fresh (pro): DONIA LABS palette — navy, electric blue, cyan glow, gold ==== */
@property --fxa{syntax:"<angle>";inherits:false;initial-value:0deg}
@keyframes fxSpin{to{--fxa:360deg}}
@keyframes fxPing{0%{box-shadow:0 0 0 0 rgba(242,194,102,.55)}70%,100%{box-shadow:0 0 0 9px rgba(242,194,102,0)}}

/* ---- Guides button: a living gold-and-cyan edge, a light sweep, a gold "New" seal ---- */
.mainnav a.nav-guide{position:relative;display:inline-flex;align-items:center;gap:7px;isolation:isolate;overflow:hidden;
 padding-inline:12px 14px;border:1px solid transparent;
 background:linear-gradient(180deg,rgba(20,32,78,.92),rgba(11,19,52,.92)) padding-box,
  conic-gradient(from var(--fxa),rgba(242,194,102,.15),rgba(242,194,102,.95),rgba(91,227,255,.85),rgba(79,140,255,.5),rgba(242,194,102,.15)) border-box;
 animation:fxSpin 6s linear infinite;transition:transform .25s,box-shadow .35s}
.mainnav a.nav-guide:hover{transform:translateY(-1px);box-shadow:0 10px 28px -10px rgba(242,194,102,.7),0 0 0 1px rgba(242,194,102,.3)}
.mainnav a.nav-guide .fx-ic{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:7px;font-size:13px;line-height:1;
 background:linear-gradient(135deg,rgba(242,194,102,.28),rgba(91,227,255,.18));box-shadow:inset 0 0 0 1px rgba(255,227,160,.35);animation:fxIc 6s ease-in-out infinite}
.mainnav a.nav-guide .fx-tx{background:linear-gradient(100deg,#fff 0 42%,#FFE3A0 48%,#9FF0FF 52%,#fff 58% 100%);background-size:260% 100%;background-position:100% 0;
 -webkit-background-clip:text;background-clip:text;color:transparent;font-weight:700;animation:fxText 6s cubic-bezier(.6,0,.2,1) infinite}
.mainnav a.nav-guide::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;transform:translateX(-140%) skewX(-18deg);
 background:linear-gradient(100deg,transparent 25%,rgba(255,236,180,.28) 45%,rgba(160,240,255,.22) 55%,transparent 75%);animation:fxSweep 6s cubic-bezier(.6,0,.2,1) infinite}
html[dir=rtl] .mainnav a.nav-guide::after{animation-name:fxSweepR}
@keyframes fxIc{0%,74%,100%{transform:none}80%{transform:translateY(-2px) rotate(-10deg) scale(1.12)}88%{transform:rotate(5deg)}}
@keyframes fxText{0%,68%{background-position:100% 0}92%,100%{background-position:-60% 0}}
@keyframes fxSweep{0%,68%{transform:translateX(-140%) skewX(-18deg)}92%,100%{transform:translateX(140%) skewX(-18deg)}}
@keyframes fxSweepR{0%,68%{transform:translateX(140%) skewX(-18deg)}92%,100%{transform:translateX(-140%) skewX(-18deg)}}
.mainnav a.nav-guide.fx-on{animation-duration:3.6s;box-shadow:0 0 22px -6px rgba(242,194,102,.65)}
.mainnav a.nav-guide.fx-on .fx-ic,.mainnav a.nav-guide.fx-on .fx-tx,.mainnav a.nav-guide.fx-on::after{animation-duration:4.5s}
.mainnav a.nav-guide[aria-current="page"] .fx-tx{background:none;color:#FFE3A0}
.fx-new{position:relative;display:inline-flex;align-items:center;gap:3px;font-size:10.5px;font-weight:800;line-height:1;padding:4px 8px 4px 7px;border-radius:999px;margin-inline-start:2px;
 color:#0B1330;background:linear-gradient(135deg,#FFF1C7,#F2C266 55%,#E0A23C);box-shadow:0 0 0 1px rgba(255,241,199,.6) inset,0 4px 12px -4px rgba(242,194,102,.8);
 overflow:hidden;animation:fxPing 2.4s ease-out infinite}
.fx-new::before{content:"✦";font-size:9px;color:#1D4ED8}
.fx-new::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.85) 50%,transparent 70%);transform:translateX(-120%);animation:fxShine 3s ease-in-out infinite}
@keyframes fxShine{0%,55%{transform:translateX(-120%)}85%,100%{transform:translateX(120%)}}

/* ---- Deals: a small live signal (cyan core, two radar rings) once a day ---- */
.fx-dot{position:absolute;top:5px;inset-inline-end:6px;width:9px;height:9px;border-radius:50%;pointer-events:none;
 background:radial-gradient(circle at 35% 35%,#CFFAFF,#22D3EE 55%,#0891B2);box-shadow:0 0 10px 2px rgba(34,211,238,.7),0 0 0 2px #0B1330}
.fx-dot::before,.fx-dot::after{content:"";position:absolute;inset:-2px;border-radius:50%;border:1.5px solid rgba(34,211,238,.8);animation:fxRadar 2.2s cubic-bezier(.2,.6,.3,1) infinite}
.fx-dot::after{animation-delay:1.1s}
@keyframes fxRadar{from{transform:scale(1);opacity:.9}to{transform:scale(3.2);opacity:0}}
.bbar a{position:relative}.bbar .fx-dot{top:4px;inset-inline-end:calc(50% - 17px)}

/* ---- Newest guide cards: a gold spotlight frame ---- */
a.guide:has(.g-new){position:relative;isolation:isolate;border-color:transparent!important;
 background:linear-gradient(var(--card,#101a3f),var(--card,#101a3f)) padding-box,conic-gradient(from var(--fxa),rgba(242,194,102,.25),#F2C266,#5BE3FF,rgba(79,140,255,.4),rgba(242,194,102,.25)) border-box!important;
 border:1.5px solid transparent!important;animation:fxSpin 7s linear infinite;box-shadow:0 18px 40px -22px rgba(242,194,102,.55)}
a.guide .g-new{background:linear-gradient(135deg,#FFF1C7,#F2C266 55%,#E0A23C)!important;color:#0B1330!important;font-weight:800;border:0!important;box-shadow:0 4px 14px -4px rgba(242,194,102,.8)}

/* ---- Floating "new today" card: glass, living edge, spotlight, countdown line ---- */
.fx-card{position:fixed;z-index:49;inset-inline-start:max(18px,env(safe-area-inset-left,0px));bottom:calc(20px + env(safe-area-inset-bottom,0px));
 width:min(360px,calc(100vw - 36px));padding:16px 14px 0;border-radius:22px;color:#EEF2FF;overflow:hidden;isolation:isolate;
 background:radial-gradient(300px 160px at var(--mx,85%) var(--my,0%),rgba(242,194,102,.16),transparent 70%),
  radial-gradient(260px 180px at 0% 100%,rgba(34,211,238,.14),transparent 70%),linear-gradient(165deg,rgba(18,30,74,.86),rgba(8,13,38,.92));
 -webkit-backdrop-filter:blur(18px) saturate(1.4);backdrop-filter:blur(18px) saturate(1.4);
 box-shadow:0 30px 60px -20px rgba(0,0,0,.75),0 0 0 1px rgba(255,255,255,.06) inset,0 0 40px -14px rgba(79,140,255,.55);
 opacity:0;filter:blur(8px);transform:translateY(28px) scale(.94);transform-origin:bottom left;
 transition:opacity .45s cubic-bezier(.2,.8,.2,1),transform .6s cubic-bezier(.2,1.25,.3,1),filter .45s}
html[dir=rtl] .fx-card{transform-origin:bottom right}
.fx-card.in{opacity:1;filter:none;transform:none}
.fx-card::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1.5px;pointer-events:none;z-index:2;
 background:conic-gradient(from var(--fxa),rgba(242,194,102,.12),#F2C266 18%,rgba(255,241,199,.9) 24%,rgba(91,227,255,.9) 40%,rgba(79,140,255,.35) 55%,rgba(242,194,102,.12) 75%);
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:fxSpin 5s linear infinite}
.fx-hd{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.fx-logo{position:relative;flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-size:17px;color:#FFE3A0;
 background:radial-gradient(circle at 35% 30%,#24398F,#0B1330 72%);text-shadow:0 0 12px rgba(242,194,102,.9);box-shadow:0 0 18px -4px rgba(91,227,255,.6)}
.fx-logo::before{content:"";position:absolute;inset:-2px;border-radius:50%;z-index:-1;background:conic-gradient(from var(--fxa),#F2C266,#5BE3FF,#4F8CFF,#F2C266);animation:fxSpin 3.5s linear infinite}
.fx-logo i{font-style:normal;animation:fxTw 2.4s ease-in-out infinite alternate}
@keyframes fxTw{from{transform:scale(.88) rotate(-8deg);opacity:.8}to{transform:scale(1.08) rotate(8deg);opacity:1}}
.fx-ttl{flex:1;min-width:0;display:grid;gap:1px}
.fx-ttl b{font-size:15px;letter-spacing:.2px;background:linear-gradient(90deg,#FFE3A0,#fff 50%,#9FF0FF);-webkit-background-clip:text;background-clip:text;color:transparent}
.fx-ttl small{font-size:11.5px;color:rgba(214,224,255,.65)}
.fx-x{flex:none;border:0;background:rgba(255,255,255,.07);color:#fff;width:30px;height:30px;border-radius:50%;cursor:pointer;font-size:17px;line-height:1;transition:background .2s,transform .3s}
.fx-x:hover{background:rgba(255,255,255,.16);transform:rotate(90deg)}
.fx-row{position:relative;display:flex;align-items:center;gap:11px;padding:10px 10px;border-radius:15px;text-decoration:none;color:inherit;
 background:linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.025));border:1px solid rgba(255,255,255,.08);
 opacity:0;transform:translateY(10px);transition:background .25s,border-color .25s,transform .3s}
.fx-card.in .fx-row{animation:fxRowIn .55s cubic-bezier(.2,.9,.25,1) forwards}
.fx-card.in .fx-row:nth-of-type(2){animation-delay:.09s}.fx-card.in .fx-row:nth-of-type(3){animation-delay:.18s}
@keyframes fxRowIn{to{opacity:1;transform:none}}
.fx-row+.fx-row{margin-top:8px}
.fx-row:hover{background:linear-gradient(180deg,rgba(242,194,102,.14),rgba(242,194,102,.05));border-color:rgba(242,194,102,.4)}
.fx-row i{font-style:normal;font-size:20px;width:44px;height:44px;flex:none;display:grid;place-items:center;border-radius:13px;
 background:linear-gradient(140deg,#2A47B8,#13205A);box-shadow:inset 0 0 0 1px rgba(159,240,255,.25),0 6px 16px -8px rgba(79,140,255,.9)}
.fx-row img{width:44px;height:44px;flex:none;border-radius:13px;object-fit:cover;background:#fff;box-shadow:0 0 0 1px rgba(255,227,160,.5),0 6px 16px -8px rgba(242,194,102,.9)}
.fx-row .fx-b{display:grid;gap:3px;min-width:0;flex:1}
.fx-row small{font-size:10.5px;font-weight:800;letter-spacing:.4px;color:#5BE3FF;text-transform:uppercase}
.fx-row em{font-style:normal;font-size:13.5px;font-weight:600;line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.fx-pr{display:flex;align-items:baseline;gap:6px;flex-wrap:wrap}
.fx-pr b{font-size:15px;color:#FFD27A;font-weight:800}
.fx-pr s{font-size:11.5px;color:rgba(214,224,255,.5)}
.fx-pr u{text-decoration:none;font-size:10.5px;font-weight:800;color:#06281F;background:linear-gradient(135deg,#6EF2C0,#22C58B);padding:2px 6px;border-radius:999px}
.fx-go{flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:14px;color:#FFE3A0;background:rgba(242,194,102,.1);transition:transform .3s,background .3s}
html[dir=rtl] .fx-go{transform:scaleX(-1)}
.fx-row:hover .fx-go{background:#F2C266;color:#0B1330;transform:translateX(3px)}
html[dir=rtl] .fx-row:hover .fx-go{transform:scaleX(-1) translateX(3px)}
.fx-ft{display:flex;gap:8px;margin:12px 0 14px}
.fx-ft a{flex:1;text-align:center;font-size:12.5px;font-weight:700;padding:8px 6px;border-radius:12px;text-decoration:none;color:#FFE3A0;
 border:1px solid rgba(242,194,102,.35);background:rgba(242,194,102,.06);transition:background .25s,color .25s}
.fx-ft a:hover{background:#F2C266;color:#0B1330}
.fx-bar{position:absolute;inset-inline:0;bottom:0;height:3px;background:rgba(255,255,255,.06)}
.fx-bar i{display:block;height:100%;transform-origin:left;background:linear-gradient(90deg,#F2C266,#5BE3FF);box-shadow:0 0 10px rgba(91,227,255,.8)}
html[dir=rtl] .fx-bar i{transform-origin:right}
.fx-card.in .fx-bar i{animation:fxBar var(--fxt,12s) linear forwards}
.fx-card:hover .fx-bar i,.fx-card:focus-within .fx-bar i{animation-play-state:paused}
@keyframes fxBar{from{transform:scaleX(1)}to{transform:scaleX(0)}}

/* ---- the bubble it folds into ---- */
.fx-bub{position:fixed;z-index:49;inset-inline-start:max(18px,env(safe-area-inset-left,0px));bottom:calc(20px + env(safe-area-inset-bottom,0px));
 width:56px;height:56px;border-radius:50%;border:0;cursor:pointer;color:#FFE3A0;font-size:22px;isolation:isolate;
 background:radial-gradient(circle at 35% 30%,#2B44A8,#0B1330 72%);box-shadow:0 16px 32px -12px rgba(0,0,0,.8),0 0 26px -6px rgba(91,227,255,.6);
 transform:scale(0) rotate(-30deg);transition:transform .5s cubic-bezier(.3,1.6,.5,1)}
.fx-bub::before{content:"";position:absolute;inset:-2px;border-radius:50%;z-index:-1;background:conic-gradient(from var(--fxa),#F2C266,#5BE3FF,#4F8CFF,#F2C266);animation:fxSpin 3s linear infinite}
.fx-bub::after{content:"";position:absolute;inset:0;border-radius:50%;z-index:-2;box-shadow:0 0 0 0 rgba(242,194,102,.5);animation:fxPing 2.6s ease-out infinite}
.fx-bub.in{transform:none;animation:fxBob 4s ease-in-out .6s infinite}
@keyframes fxBob{0%,100%{translate:0 0}50%{translate:0 -4px}}
.fx-bub>span{display:inline-block;text-shadow:0 0 14px rgba(242,194,102,.9);animation:fxTw 2.4s ease-in-out infinite alternate}
.fx-bub b{position:absolute;top:-3px;inset-inline-end:-3px;min-width:21px;height:21px;padding:0 5px;border-radius:999px;font-size:11px;line-height:21px;font-weight:800;
 color:#0B1330;background:linear-gradient(135deg,#FFF1C7,#F2C266);box-shadow:0 0 0 2px #0B1330}
.fx-bub em{position:absolute;bottom:calc(100% + 10px);inset-inline-start:50%;translate:-50% 0;white-space:nowrap;font-style:normal;font-size:12px;font-weight:700;
 padding:6px 10px;border-radius:10px;color:#0B1330;background:#FFE3A0;opacity:0;pointer-events:none;transform:translateY(4px);transition:opacity .2s,transform .2s}
html[dir=rtl] .fx-bub em{translate:50% 0}
.fx-bub:hover em,.fx-bub:focus-visible em{opacity:1;transform:none}

@media (max-width:760px){.fx-card,.fx-bub{bottom:calc(92px + env(safe-area-inset-bottom,0px));inset-inline-start:10px}.fx-card{width:auto;left:10px;right:10px}}
@media print{.fx-card,.fx-bub{display:none!important}}
@media (prefers-reduced-motion: reduce){
 .mainnav a.nav-guide,.mainnav a.nav-guide .fx-ic,.mainnav a.nav-guide .fx-tx,.mainnav a.nav-guide::after,.fx-new,.fx-new::after,.fx-dot::before,.fx-dot::after,
 a.guide:has(.g-new),.fx-card::before,.fx-logo::before,.fx-logo i,.fx-bub,.fx-bub::before,.fx-bub::after,.fx-bub>span,.fx-card.in .fx-row,.fx-card.in .fx-bar i{animation:none!important}
 .fx-row{opacity:1;transform:none}.mainnav a.nav-guide .fx-tx{background:none;color:#FFE3A0}
 .fx-card,.fx-bub{transition:none;filter:none}
}
"""

FRESH_JS = r"""
/* fresh (pro): guides button seal, deals live signal, floating "new today" card */
(function(){
 try{
  var D=document,LG=(D.documentElement.lang||'en').slice(0,2),K=LG==='ar'?'ar':LG==='fr'?'fr':'en',F=window.DN_FRESH||{g:[]};
  var T={ar:{h:'جديد في DoniaNova',g:'دليل جديد',d:'مقارنة اليوم',t:'أقوى تخفيض الآن',c:'إغلاق',o:'جديد اليوم',ag:'كل الأدلة',ad:'كل العروض',loc:'ar-u-nu-latn'},
         en:{h:'New on DoniaNova',g:'New guide',d:"Today's comparison",t:'Biggest price drop now',c:'Close',o:'New today',ag:'All guides',ad:'All deals',loc:'en-GB'},
         fr:{h:'Nouveau sur DoniaNova',g:'Nouveau guide',d:'Le comparatif du jour',t:'La plus forte baisse du moment',c:'Fermer',o:'Nouveau aujourd’hui',ag:'Tous les guides',ad:'Toutes les offres',loc:'fr-FR'}}[K];
  var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  var today=new Date().toISOString().slice(0,10), path=location.pathname;
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* guides: the visitor has seen the new guides once they open the guides list or one of them */
  var onGuides=/\/guides\//.test(path);
  if(F.key&&onGuides)LS.set('dn-fx-g',F.key);
  var guideNew=F.key&&LS.get('dn-fx-g')!==F.key;
  D.querySelectorAll('a.nav-guide').forEach(function(a){
    var b=a.querySelector('.fx-new'); if(b&&guideNew){b.hidden=false;a.classList.add('fx-on');}
    a.addEventListener('click',function(){if(F.key)LS.set('dn-fx-g',F.key)});
  });

  /* deals: one small live signal per day, until the deals are opened */
  var onDeals=/\/(deals|c)\//.test(path);
  if(onDeals)LS.set('dn-fx-d',today);
  if(LS.get('dn-fx-d')!==today){
    D.querySelectorAll('a.nav-hot,.bbar a[href$="/deals/"]').forEach(function(a){
      var s=D.createElement('span');s.className='fx-dot';s.setAttribute('aria-hidden','true');a.appendChild(s);
      a.addEventListener('click',function(){LS.set('dn-fx-d',today)});
    });
  }

  /* floating card: at most once a day, never on top of the welcome window or Nova */
  var force=/[?&]fresh\b/.test(location.search);
  if(!force&&(LS.get('dn-fx-c')===today||/[?&]q=/.test(location.search)))return;
  var rows=[];
  if((guideNew||force)&&!onGuides)F.g.forEach(function(g){rows.push({h:'/'+LG+'/guides/'+g.slug+'/',i:'📘',s:T.g,t:g[K]||g.en,k:'g'})});
  var card,bub,bar,timer,shown=false;
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function busy(){return D.querySelector('.ovl.in')||D.querySelector('.nova:not([hidden])')||D.querySelector('.wb.in')||D.body.classList.contains('sheet-mega')||D.body.classList.contains('sheet-tg')}
  function when(){try{return new Intl.DateTimeFormat(T.loc,{weekday:'long',day:'numeric',month:'long'}).format(new Date())}catch(e){return ''}}
  function row(r){
    var pr=r.p?'<span class="fx-pr"><b>$'+esc(r.p)+'</b>'+(r.o?'<s>$'+esc(r.o)+'</s>':'')+(r.off?'<u>-'+esc(r.off)+'%</u>':'')+'</span>':'';
    return '<a class="fx-row" href="'+esc(r.h)+'" data-k="'+r.k+'">'+(r.img?'<img src="'+esc(r.img)+'" alt="" width="44" height="44" loading="lazy">':'<i aria-hidden="true">'+r.i+'</i>')+
      '<span class="fx-b"><small>'+esc(r.s)+'</small><em>'+esc(r.t)+'</em>'+pr+'</span><span class="fx-go" aria-hidden="true">→</span></a>';
  }
  function build(){
    card=D.createElement('aside');card.className='fx-card';card.setAttribute('aria-label',T.h);card.hidden=true;
    card.innerHTML='<div class="fx-hd"><span class="fx-logo" aria-hidden="true"><i>✦</i></span><span class="fx-ttl"><b>'+esc(T.h)+'</b><small>'+esc(when())+'</small></span>'+
      '<button type="button" class="fx-x" aria-label="'+esc(T.c)+'">×</button></div>'+rows.map(row).join('')+
      '<div class="fx-ft"><a href="/'+LG+'/guides/">'+esc(T.ag)+'</a><a href="/'+LG+'/deals/" data-k="d">'+esc(T.ad)+'</a></div><div class="fx-bar" aria-hidden="true"><i></i></div>';
    bub=D.createElement('button');bub.type='button';bub.className='fx-bub';bub.hidden=true;bub.setAttribute('aria-label',T.o+' ('+rows.length+')');
    bub.innerHTML='<span aria-hidden="true">✦</span><b>'+rows.length+'</b><em aria-hidden="true">'+esc(T.o)+'</em>';
    D.body.appendChild(card);D.body.appendChild(bub);bar=card.querySelector('.fx-bar i');
    card.querySelector('.fx-x').addEventListener('click',function(){done();});
    card.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){
      if(a.dataset.k==='g'&&F.key)LS.set('dn-fx-g',F.key); if(a.dataset.k==='d')LS.set('dn-fx-d',today); LS.set('dn-fx-c',today);})});
    bub.addEventListener('click',function(){bub.classList.remove('in');setTimeout(function(){bub.hidden=true},300);open(false)});
    /* the countdown line runs out, then the card folds; it waits while the visitor reads */
    bar.addEventListener('animationend',function(){if(card.classList.contains('in'))fold();});
    card.addEventListener('mousemove',function(ev){var r=card.getBoundingClientRect();
      card.style.setProperty('--mx',((ev.clientX-r.left)/r.width*100).toFixed(1)+'%');card.style.setProperty('--my',((ev.clientY-r.top)/r.height*100).toFixed(1)+'%');});
    card.addEventListener('mouseenter',function(){clearTimeout(timer)});
  }
  function open(auto){
    var secs=auto?12:20;card.style.setProperty('--fxt',secs+'s');
    card.hidden=false;requestAnimationFrame(function(){requestAnimationFrame(function(){card.classList.add('in')})});
    clearTimeout(timer);if(still)timer=setTimeout(fold,secs*1000);
  }
  function fold(){ /* fold into a small bubble the visitor can open again */
    clearTimeout(timer);card.classList.remove('in');setTimeout(function(){card.hidden=true;bub.hidden=false;requestAnimationFrame(function(){bub.classList.add('in')})},450);
  }
  function done(){ /* closed: nothing more today */
    LS.set('dn-fx-c',today);clearTimeout(timer);card.classList.remove('in');bub.classList.remove('in');
    setTimeout(function(){card.hidden=true;bub.hidden=true},450);
  }
  function show(){
    if(shown||!rows.length)return;
    if(busy()){setTimeout(show,4000);return;}
    shown=true;LS.set('dn-fx-c',today);build();open(true);
  }
  function arm(){
    var t=setTimeout(show,force?1500:9000);
    function sc(){if(scrollY>innerHeight*.6){removeEventListener('scroll',sc);clearTimeout(t);setTimeout(show,600);}}
    addEventListener('scroll',sc,{passive:true});
  }
  /* today's deal, live: today's comparison, or else the biggest price drop among the most wanted */
  function j(u){return fetch(u).then(function(r){return r.ok?r.json():null}).catch(function(){return null})}
  if((force||LS.get('dn-fx-d')!==today)&&!onDeals){
    j('/api/today/').then(function(t){
      if(t&&t.winner&&t.niche){var nm=((t.names&&t.names[K])||[])[+t.wi||0]||'';
        rows.push({h:'/'+LG+'/c/'+t.niche+'/',img:t.winner.img,s:'🔥 '+T.d,t:nm||t.winner.title||T.d,p:t.winner.price||'',k:'d'});return;}
      return j('/api/trending/?lang='+LG).then(function(h){
        var it=((h&&h.items)||[]).slice(0,12).filter(function(p){return p&&p.niche&&p.img&&parseFloat(p.discount)>0});
        if(!it.length)return;
        it.sort(function(a,b){return parseFloat(b.discount)-parseFloat(a.discount)});var p=it[0];
        var o=(+p.orig>+p.price*1.05&&+p.orig<+p.price*2.5)?p.orig:'';
        rows.push({h:'/'+LG+'/c/'+p.niche+'/',img:p.img,s:'🔥 '+T.t,t:p.title,p:p.price,o:o,off:Math.round(parseFloat(p.discount)),k:'d'});
      });
    }).then(function(){if(rows.length)arm();});
  } else if(rows.length) arm();
 }catch(e){}
})();
"""
