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
/* ---- fresh: the Guides button lights up now and then ---- */
.mainnav a.nav-guide{position:relative;display:inline-flex;align-items:center;gap:6px;overflow:hidden;isolation:isolate;
 border:1px solid rgba(242,194,102,.28);padding-inline:12px 14px;animation:fxGlow 7s ease-in-out infinite}
.mainnav a.nav-guide .fx-ic{display:inline-block;font-size:16px;line-height:1;animation:fxIc 7s ease-in-out infinite}
.mainnav a.nav-guide .fx-tx{background:linear-gradient(100deg,#fff 0 40%,#FFE3A0 48%,#fff 56% 100%);background-size:250% 100%;background-position:100% 0;
 -webkit-background-clip:text;background-clip:text;color:transparent;font-weight:700;animation:fxText 7s ease-in-out infinite}
.mainnav a.nav-guide::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;transform:translateX(-130%);
 background:linear-gradient(100deg,transparent 30%,rgba(255,236,180,.35) 50%,transparent 70%);animation:fxSweep 7s ease-in-out infinite}
html[dir=rtl] .mainnav a.nav-guide::after{animation-name:fxSweepR}
@keyframes fxGlow{0%,70%,100%{box-shadow:0 0 0 0 rgba(242,194,102,0);border-color:rgba(242,194,102,.28)}
 80%{box-shadow:0 0 18px 2px rgba(242,194,102,.55),inset 0 0 10px rgba(242,194,102,.25);border-color:rgba(242,194,102,.9)}}
@keyframes fxIc{0%,72%,100%{transform:none}78%{transform:translateY(-3px) rotate(-8deg) scale(1.15)}86%{transform:rotate(6deg)}}
@keyframes fxText{0%,70%{background-position:100% 0}90%,100%{background-position:-60% 0}}
@keyframes fxSweep{0%,70%{transform:translateX(-130%)}92%,100%{transform:translateX(130%)}}
@keyframes fxSweepR{0%,70%{transform:translateX(130%)}92%,100%{transform:translateX(-130%)}}
.mainnav a.nav-guide.fx-on{animation-duration:4.5s;border-color:rgba(242,194,102,.6)}
.mainnav a.nav-guide.fx-on .fx-ic,.mainnav a.nav-guide.fx-on .fx-tx,.mainnav a.nav-guide.fx-on::after{animation-duration:4.5s}
.mainnav a.nav-guide[aria-current="page"] .fx-tx{background:none;color:#fff}
.fx-new{font-size:10.5px;font-weight:800;line-height:1;padding:4px 7px;border-radius:999px;margin-inline-start:2px;
 background:linear-gradient(135deg,#FF7A59,#FF3D6E);color:#fff;box-shadow:0 0 0 0 rgba(255,61,110,.6);animation:fxPing 2s ease-out infinite}
@keyframes fxPing{0%{box-shadow:0 0 0 0 rgba(255,61,110,.6)}70%,100%{box-shadow:0 0 0 9px rgba(255,61,110,0)}}

/* ---- fresh: live dot on Deals once a day ---- */
.fx-dot{position:absolute;top:5px;inset-inline-end:7px;width:9px;height:9px;border-radius:50%;background:#FF3D6E;border:2px solid #1B1155;animation:fxPing 2s ease-out infinite}
.bbar a{position:relative}.bbar .fx-dot{top:4px;inset-inline-end:calc(50% - 16px)}

/* ---- fresh: floating "new on the site" card ---- */
.fx-card{position:fixed;z-index:49;inset-inline-start:max(16px,env(safe-area-inset-left,0px));bottom:calc(18px + env(safe-area-inset-bottom,0px));
 width:min(340px,calc(100vw - 32px));padding:14px 14px 12px;border-radius:20px;color:#EEF0F8;
 background:linear-gradient(160deg,rgba(27,17,85,.97),rgba(10,8,38,.97));border:1px solid rgba(242,194,102,.45);
 box-shadow:0 24px 50px -16px rgba(0,0,0,.7),0 0 0 1px rgba(255,255,255,.04) inset,0 0 30px -8px rgba(59,212,207,.35);
 opacity:0;transform:translateY(24px) scale(.96);transition:opacity .4s cubic-bezier(.2,.8,.2,1),transform .45s cubic-bezier(.2,.8,.2,1)}
.fx-card.in{opacity:1;transform:none}
.fx-card::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;
 background:linear-gradient(120deg,transparent 20%,rgba(255,227,160,.9) 45%,rgba(59,212,207,.8) 55%,transparent 80%) border-box;background-size:250% 100%;
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:fxBorder 4s linear infinite}
@keyframes fxBorder{from{background-position:150% 0}to{background-position:-100% 0}}
.fx-hd{display:flex;align-items:center;gap:8px;margin-bottom:8px}
.fx-hd b{font-size:14px;color:#FFE3A0;flex:1}
.fx-spark{display:inline-block;animation:fxIc 3s ease-in-out infinite}
.fx-x{border:0;background:rgba(255,255,255,.08);color:#fff;width:28px;height:28px;border-radius:50%;cursor:pointer;font-size:16px;line-height:1}
.fx-x:hover{background:rgba(255,255,255,.18)}
.fx-row{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:14px;text-decoration:none;color:inherit;
 background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.07);transition:background .25s,transform .25s}
.fx-row+.fx-row{margin-top:7px}
.fx-row:hover{background:rgba(242,194,102,.12);transform:translateX(var(--fx-mv,3px))}
html[dir=rtl] .fx-row{--fx-mv:-3px}
.fx-row i{font-style:normal;font-size:22px;width:40px;height:40px;flex:none;display:grid;place-items:center;border-radius:12px;background:rgba(242,194,102,.14)}
.fx-row img{width:40px;height:40px;flex:none;border-radius:12px;object-fit:cover;background:#fff}
.fx-row span{display:grid;gap:2px;min-width:0}
.fx-row small{font-size:11px;font-weight:700;color:#3BD4CF;letter-spacing:.2px}
.fx-row em{font-style:normal;font-size:13.5px;font-weight:600;line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.fx-row em u{text-decoration:none;color:#F2C266;font-weight:800;margin-inline-start:4px}
.fx-bub{position:fixed;z-index:49;inset-inline-start:max(16px,env(safe-area-inset-left,0px));bottom:calc(18px + env(safe-area-inset-bottom,0px));
 width:52px;height:52px;border-radius:50%;border:1px solid rgba(242,194,102,.6);cursor:pointer;font-size:22px;color:#fff;
 background:radial-gradient(circle at 35% 30%,#3B2BA0,#140D42);box-shadow:0 14px 30px -10px rgba(0,0,0,.7),0 0 18px -4px rgba(242,194,102,.6);
 transform:scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.fx-bub.in{transform:scale(1)}
.fx-bub b{position:absolute;top:-4px;inset-inline-end:-4px;min-width:20px;height:20px;padding:0 5px;border-radius:999px;font-size:11px;line-height:20px;
 background:#FF3D6E;color:#fff;animation:fxPing 2s ease-out infinite}
@media (max-width:760px){.fx-card,.fx-bub{bottom:calc(92px + env(safe-area-inset-bottom,0px));inset-inline-start:10px}.fx-card{width:auto;left:10px;right:10px}}
@media print{.fx-card,.fx-bub{display:none!important}}
@media (prefers-reduced-motion: reduce){
 .mainnav a.nav-guide,.mainnav a.nav-guide .fx-ic,.mainnav a.nav-guide .fx-tx,.mainnav a.nav-guide::after,.fx-new,.fx-dot,.fx-card::before,.fx-spark,.fx-bub b{animation:none!important}
 .mainnav a.nav-guide{box-shadow:0 0 10px rgba(242,194,102,.35)}.mainnav a.nav-guide .fx-tx{background:none;color:#FFE3A0}
 .fx-card,.fx-bub{transition:none}
}
"""

FRESH_JS = r"""
/* fresh: guides button badge, deals live dot, floating "new" card */
(function(){
 try{
  var D=document,LG=(D.documentElement.lang||'en').slice(0,2),K=LG==='ar'?'ar':LG==='fr'?'fr':'en',F=window.DN_FRESH||{g:[]};
  var T={ar:{h:'جديد في DoniaNova',g:'دليل جديد',d:'مقارنة اليوم',t:'أقوى تخفيض الآن',c:'إغلاق',o:'افتح الجديد',n:'جديد'},
         en:{h:'New on DoniaNova',g:'New guide',d:"Today's comparison",t:'Biggest price drop now',c:'Close',o:'Show what is new',n:'New'},
         fr:{h:'Nouveau sur DoniaNova',g:'Nouveau guide',d:'Le comparatif du jour',t:'La plus forte baisse du moment',c:'Fermer',o:'Voir les nouveautés',n:'Nouveau'}}[K];
  var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  var today=new Date().toISOString().slice(0,10), path=location.pathname;

  /* guides: the visitor has seen the new guides once they open the guides list or one of them */
  var onGuides=/\/guides\//.test(path);
  if(F.key&&onGuides)LS.set('dn-fx-g',F.key);
  var guideNew=F.key&&LS.get('dn-fx-g')!==F.key;
  D.querySelectorAll('a.nav-guide').forEach(function(a){
    var b=a.querySelector('.fx-new'); if(b&&guideNew){b.hidden=false;a.classList.add('fx-on');}
    a.addEventListener('click',function(){if(F.key)LS.set('dn-fx-g',F.key)});
  });

  /* deals: one small live dot per day, until the deals are opened */
  var onDeals=/\/(deals|c)\//.test(path);
  if(onDeals)LS.set('dn-fx-d',today);
  if(LS.get('dn-fx-d')!==today){
    D.querySelectorAll('a.nav-hot,.bbar a[href$="/deals/"]').forEach(function(a){
      var s=D.createElement('span');s.className='fx-dot';s.setAttribute('aria-hidden','true');a.appendChild(s);
      a.addEventListener('click',function(){LS.set('dn-fx-d',today)});
    });
  }

  /* floating card: at most once a day, never on top of the welcome window or Nova */
  if(LS.get('dn-fx-c')===today||/[?&]q=/.test(location.search))return;
  var rows=[];
  if(guideNew&&!onGuides)F.g.forEach(function(g){rows.push({h:'/'+LG+'/guides/'+g.slug+'/',i:'📘',s:T.g,t:g[K]||g.en,k:'g'})});
  var card,bub,timer,shown=false;
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function busy(){return D.querySelector('.ovl.in')||D.querySelector('.nova:not([hidden])')||D.querySelector('.wb.in')||D.body.classList.contains('sheet-mega')||D.body.classList.contains('sheet-tg')}
  function build(){
    card=D.createElement('aside');card.className='fx-card';card.setAttribute('aria-label',T.h);card.hidden=true;
    card.innerHTML='<div class="fx-hd"><span class="fx-spark" aria-hidden="true">✨</span><b>'+esc(T.h)+'</b><button type="button" class="fx-x" aria-label="'+esc(T.c)+'">×</button></div>'+
      rows.map(function(r){return '<a class="fx-row" href="'+esc(r.h)+'" data-k="'+r.k+'">'+(r.img?'<img src="'+esc(r.img)+'" alt="" width="40" height="40" loading="lazy">':'<i aria-hidden="true">'+r.i+'</i>')+
        '<span><small>'+esc(r.s)+'</small><em>'+esc(r.t)+(r.p?'<u>'+esc(r.p)+'</u>':'')+'</em></span></a>'}).join('');
    bub=D.createElement('button');bub.type='button';bub.className='fx-bub';bub.hidden=true;bub.setAttribute('aria-label',T.o);
    bub.innerHTML='<span aria-hidden="true">✨</span><b>'+rows.length+'</b>';
    D.body.appendChild(card);D.body.appendChild(bub);
    card.querySelector('.fx-x').addEventListener('click',function(){done();});
    card.querySelectorAll('.fx-row').forEach(function(a){a.addEventListener('click',function(){
      if(a.dataset.k==='g'&&F.key)LS.set('dn-fx-g',F.key); if(a.dataset.k==='d')LS.set('dn-fx-d',today); LS.set('dn-fx-c',today);})});
    bub.addEventListener('click',function(){bub.classList.remove('in');setTimeout(function(){bub.hidden=true},300);open(false)});
    card.addEventListener('mouseenter',function(){clearTimeout(timer)});
    card.addEventListener('focusin',function(){clearTimeout(timer)});
  }
  function open(auto){
    card.hidden=false;requestAnimationFrame(function(){requestAnimationFrame(function(){card.classList.add('in')})});
    clearTimeout(timer);timer=setTimeout(fold,auto?12000:20000);
  }
  function fold(){ /* fold into a small bubble the visitor can open again */
    card.classList.remove('in');setTimeout(function(){card.hidden=true;bub.hidden=false;requestAnimationFrame(function(){bub.classList.add('in')})},400);
  }
  function done(){ /* closed: nothing more today */
    LS.set('dn-fx-c',today);clearTimeout(timer);card.classList.remove('in');bub.classList.remove('in');
    setTimeout(function(){card.hidden=true;bub.hidden=true},400);
  }
  function show(){
    if(shown||!rows.length)return;
    if(busy()){setTimeout(show,4000);return;}
    shown=true;LS.set('dn-fx-c',today);build();open(true);
  }
  function arm(){
    var t=setTimeout(show,9000);
    function sc(){if(scrollY>innerHeight*.6){removeEventListener('scroll',sc);clearTimeout(t);setTimeout(show,600);}}
    addEventListener('scroll',sc,{passive:true});
  }
  /* today's deal, live: today's comparison, or else the biggest price drop among the most wanted */
  function j(u){return fetch(u).then(function(r){return r.ok?r.json():null}).catch(function(){return null})}
  if(LS.get('dn-fx-d')!==today&&!onDeals){
    j('/api/today/').then(function(t){
      if(t&&t.winner&&t.niche){var nm=((t.names&&t.names[K])||[])[+t.wi||0]||'';
        rows.push({h:'/'+LG+'/c/'+t.niche+'/',img:t.winner.img,s:'🔥 '+T.d,t:nm||T.d,p:t.winner.price?'$'+t.winner.price:'',k:'d'});return;}
      return j('/api/trending/?lang='+LG).then(function(h){
        var it=((h&&h.items)||[]).slice(0,12).filter(function(p){return p&&p.niche&&p.img&&parseFloat(p.discount)>0});
        if(!it.length)return;
        it.sort(function(a,b){return parseFloat(b.discount)-parseFloat(a.discount)});var p=it[0];
        rows.push({h:'/'+LG+'/c/'+p.niche+'/',img:p.img,s:'🔥 '+T.t,t:p.title,p:'$'+p.price+' · -'+parseFloat(p.discount)+'%',k:'d'});
      });
    }).then(function(){if(rows.length)arm();});
  } else if(rows.length) arm();
 }catch(e){}
})();
"""
