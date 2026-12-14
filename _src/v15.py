# DoniaNova v15: "Nova Night" visual layer + engagement hooks.
# Additive only: appended after every earlier CSS/JS block, no markup the agents write is changed.
#  - one continuous night sky for the whole site (dark-first tokens, starfield, aurora)
#  - Alexandria display face (free, Google Fonts) for Arabic and Latin headings
#  - the hero "pick of the day" becomes a glowing star card with a live countdown to the next pick
#  - wishlist (hearts on every product card, saved in the browser), scroll progress,
#    visit streak + welcome back note, a gentle Telegram follow sheet (once a week at most)
# Respects prefers-reduced-motion. No paid assets, no external libraries.

FONT_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@500;600;700;800'
             '&family=Readex+Pro:wght@300;400;500;600&display=swap">')

CSS_V15 = r"""
/* ================= v15 · Nova Night ================= */
:root,:root:not([data-theme="light"]){
  --bg:#09071E; --surface:#131033; --surface-2:#1A1645; --ink:#F1EFFF; --muted:#ABA6D2; --line:rgba(190,180,255,.13);
  --night:#07051A; --night-ink:#F1EFFF; --gold:#F5C76E; --gold-soft:rgba(245,199,110,.13); --chip:#1C1748;
  --violet:#A28CFF; --violet-soft:rgba(162,140,255,.14); --teal:#5FE3C8; --rose:#FF6F91;
  --f-display:"Alexandria","Readex Pro","Segoe UI",system-ui,sans-serif;
  --f-display-ar:"Alexandria","Readex Pro","Segoe UI",Tahoma,sans-serif;
  --nv-glow:0 0 0 1px rgba(245,199,110,.55),0 18px 50px -18px rgba(245,199,110,.45);
  color-scheme:dark}
html{background:var(--bg)}
body{background:
   radial-gradient(1200px 700px at 85% -10%,rgba(124,92,255,.20),transparent 60%),
   radial-gradient(900px 600px at -10% 40%,rgba(31,160,190,.10),transparent 60%),
   radial-gradient(1000px 700px at 110% 85%,rgba(255,111,145,.07),transparent 60%),
   var(--bg);color:var(--ink)}
/* far stars, painted once, fixed behind everything */
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;opacity:.55;
  background-image:radial-gradient(1px 1px at 20px 30px,#fff,transparent),radial-gradient(1px 1px at 140px 90px,rgba(255,255,255,.8),transparent),
   radial-gradient(1.5px 1.5px at 260px 160px,rgba(245,199,110,.9),transparent),radial-gradient(1px 1px at 330px 40px,rgba(255,255,255,.7),transparent),
   radial-gradient(1px 1px at 80px 220px,rgba(143,233,255,.8),transparent),radial-gradient(1px 1px at 200px 280px,rgba(255,255,255,.6),transparent);
  background-size:360px 320px}
h1,h2,h3,h4{color:var(--ink);font-weight:700;letter-spacing:-.01em}
[dir="rtl"] h1,[dir="rtl"] h2,[dir="rtl"] h3{letter-spacing:0;line-height:1.35}
section h2{font-size:clamp(24px,2.6vw,34px)}
p{color:inherit}
a{text-underline-offset:3px}
::selection{background:var(--gold);color:#140F33}
.go{color:#140F33}
.wc{background:var(--surface)}.ovl-card .btn-ghost{color:inherit}.imgs-chip{background:transparent;color:inherit;border-color:var(--line)}


/* cards: quiet glass, product photos sit in a soft white well */
.card{background:linear-gradient(180deg,rgba(255,255,255,.055),rgba(255,255,255,.02));border:1px solid var(--line);
  border-radius:20px;box-shadow:none;transition:border-color .3s,transform .3s,box-shadow .3s;position:relative}
.card:hover{border-color:rgba(245,199,110,.5);transform:translateY(-3px);box-shadow:0 22px 44px -26px rgba(0,0,0,.9),0 0 0 1px rgba(245,199,110,.25)}
.card .shot,.fc img,.tw img,.tmini img{background:#fff;border-radius:14px}
.card p,.card .meta{color:var(--muted)}
.card .tag,.tag{background:var(--violet-soft);color:#D9D0FF}
.card .best{color:var(--ink);background:var(--gold-soft);border-radius:10px;padding:8px 10px;font-size:13.5px}
.priceRow b{color:var(--gold)}
.go{background:linear-gradient(135deg,#FFE3A0,#F5C76E 55%,#D9A441);border:0;color:#140F33;font-weight:700;border-radius:12px}
.go:hover{filter:brightness(1.06)}
.trust>div,.trust>*{background:var(--surface);border-color:var(--line);color:var(--ink)}
.filters button,.chip{background:var(--chip);color:var(--ink);border-color:var(--line)}
.filters button[aria-pressed="true"]{background:var(--gold);color:#140F33;border-color:var(--gold)}
input,select,textarea{color-scheme:dark}

/* ---- hero: the star card ---- */
.hx-card{background:linear-gradient(170deg,rgba(38,30,92,.92),rgba(17,13,48,.96));color:var(--ink);
  box-shadow:0 40px 90px -30px rgba(0,0,0,.9),inset 0 0 0 1px rgba(255,255,255,.08)}
.hx-main{isolation:isolate}
.hx-main::before{content:"";position:absolute;inset:-1.5px;border-radius:27px;z-index:-1;padding:1.5px;
  background:conic-gradient(from var(--nv-a,0deg),rgba(245,199,110,0) 0deg,#F5C76E 70deg,#FF9ACB 140deg,rgba(143,233,255,.9) 210deg,rgba(245,199,110,0) 300deg);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;
  animation:nvSpin 6s linear infinite}
@property --nv-a{syntax:"<angle>";inherits:false;initial-value:0deg}
@keyframes nvSpin{to{--nv-a:360deg}}
.hx-main h2,.hx-meta b,.hx-mini b{color:var(--ink)}
.hx-meta{color:var(--muted)}
.hx-img{background:radial-gradient(circle at 50% 40%,#fff,#EDEBFA)}
.hx-cmp{background:rgba(255,255,255,.08);color:#E9E4FF}
.hx-mini img{background:#fff}
.hx-mp{color:#C7B8FF}
.hx-badge em{color:#5FE3C8}
.nv-cd{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:-2px 0 12px;padding:8px 12px;border-radius:12px;
  background:rgba(255,111,145,.10);border:1px solid rgba(255,111,145,.28);font-size:12.5px;color:#FFD3DE}
.nv-cd b{font-variant-numeric:tabular-nums;font-size:15px;color:#fff;letter-spacing:.04em;direction:ltr;unicode-bidi:isolate}

/* ---- wishlist ---- */
.nv-heart{position:absolute;top:12px;inset-inline-start:12px;z-index:4;width:38px;height:38px;border-radius:50%;
  display:grid;place-items:center;border:1px solid rgba(255,255,255,.16);background:rgba(12,9,34,.62);backdrop-filter:blur(6px);
  color:#fff;padding:0;transition:transform .2s,background .2s}
.nv-heart svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2}
.nv-heart:hover{transform:scale(1.08)}
.nv-heart[aria-pressed="true"]{background:var(--rose);border-color:var(--rose)}
.nv-heart[aria-pressed="true"] svg{fill:#fff;stroke:#fff}
.nv-heart.pop{animation:nvPop .45s cubic-bezier(.2,1.6,.4,1)}
@keyframes nvPop{40%{transform:scale(1.35)}100%{transform:scale(1)}}
.nv-wl{position:relative;display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.16);
  background:rgba(255,255,255,.06);color:#fff;padding:0;flex:none}
.nv-wl svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2}
.nv-wl i{position:absolute;top:-4px;inset-inline-end:-4px;min-width:19px;height:19px;padding:0 5px;border-radius:999px;background:var(--rose);
  color:#fff;font:700 11px/19px var(--f-body);font-style:normal;text-align:center}
.nv-wl i:empty{display:none}
.nv-drawer{position:fixed;inset-block:0;inset-inline-end:0;width:min(400px,92vw);z-index:120;background:#110D2E;border-inline-start:1px solid var(--line);
  box-shadow:-30px 0 80px rgba(0,0,0,.6);display:flex;flex-direction:column;transform:translateX(105%);transition:transform .35s cubic-bezier(.2,.8,.2,1)}
[dir="rtl"] .nv-drawer{transform:translateX(-105%)}
.nv-drawer.open{transform:none}
.nv-scrim{position:fixed;inset:0;z-index:110;background:rgba(5,3,18,.6);opacity:0;pointer-events:none;transition:opacity .3s}
.nv-scrim.open{opacity:1;pointer-events:auto}
.nv-dh{display:flex;align-items:center;justify-content:space-between;padding:18px 20px;border-bottom:1px solid var(--line)}
.nv-dh h2{font-size:19px;margin:0}
.nv-x{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);background:transparent;color:var(--ink);font-size:20px;line-height:1}
.nv-list{list-style:none;margin:0;padding:12px 16px;overflow:auto;flex:1;display:grid;gap:10px;align-content:start}
.nv-list li{display:grid;grid-template-columns:60px 1fr auto;gap:12px;align-items:center;padding:10px;border-radius:14px;background:var(--surface);border:1px solid var(--line)}
.nv-list img{width:60px;height:60px;border-radius:10px;object-fit:contain;background:#fff}
.nv-list a{color:var(--ink);text-decoration:none;font-size:14px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.nv-list a:hover{text-decoration:underline}
.nv-list button{border:0;background:transparent;color:var(--muted);font-size:13px;padding:6px}
.nv-empty{padding:28px 22px;color:var(--muted);line-height:1.8}

/* ---- scroll progress ---- */
.nv-prog{position:fixed;top:0;inset-inline:0;height:3px;z-index:200;transform-origin:var(--nv-o,left);transform:scaleX(0);
  background:linear-gradient(90deg,#5FE3C8,#F5C76E,#FF6F91);pointer-events:none}
[dir="rtl"] .nv-prog{--nv-o:right}

/* ---- toast + telegram sheet ---- */
.nv-toast{position:fixed;bottom:22px;inset-inline-start:50%;translate:-50% 0;z-index:130;max-width:min(440px,92vw);padding:13px 18px;border-radius:16px;
  background:#1B1547;border:1px solid rgba(245,199,110,.4);color:var(--ink);font-size:14.5px;box-shadow:0 20px 50px -20px #000;
  opacity:0;transform:translateY(16px);transition:opacity .35s,transform .35s;pointer-events:none}
[dir="rtl"] .nv-toast{translate:50% 0}
.nv-toast.show{opacity:1;transform:none}
.nv-sheet{position:fixed;bottom:18px;inset-inline-end:18px;z-index:125;width:min(360px,calc(100vw - 36px));padding:18px;border-radius:20px;
  background:linear-gradient(160deg,#1E2A6B,#15104A);border:1px solid rgba(143,233,255,.25);box-shadow:0 30px 70px -24px #000;color:#fff;
  opacity:0;transform:translateY(24px);transition:opacity .4s,transform .4s;pointer-events:none}
.nv-sheet.show{opacity:1;transform:none;pointer-events:auto}
.nv-sheet b{display:block;font-family:var(--f-display-ar);font-size:17px;margin:0 0 6px}
.nv-sheet p{margin:0 0 14px;font-size:14px;line-height:1.7;color:rgba(255,255,255,.8)}
.nv-sheet .nv-row{display:flex;gap:8px}
.nv-sheet a{flex:1;text-align:center;padding:11px 12px;border-radius:12px;background:#2AABEE;color:#fff;font-weight:700;text-decoration:none}
.nv-sheet button{padding:11px 14px;border-radius:12px;border:1px solid rgba(255,255,255,.2);background:transparent;color:#fff}
@media (max-width:640px){.nv-sheet{inset-inline:12px;bottom:84px;width:auto}}

@media (prefers-reduced-motion:reduce){
  .hx-main::before,.nv-heart.pop{animation:none}
  .card,.nv-drawer,.nv-toast,.nv-sheet{transition:none}
}
"""

V15_JS = r"""
/* ---------- v15 Nova Night: engagement ---------- */
(function(){
  var LG=(document.documentElement.lang||'en').slice(0,2), K=LG==='ar'?'ar':LG==='fr'?'fr':'en';
  var T={
    ar:{next:'الاختيار التالي بعد',saved:'محفوظاتي',save:'احفظ المنتج',unsave:'أزل من المحفوظات',remove:'إزالة',
        empty:'لم تحفظ شيئاً بعد. اضغط القلب على أي منتج يعجبك، وستجده هنا في زيارتك القادمة.',
        added:'حُفظ في محفوظاتك',back:'مرحباً بعودتك! هذه زيارتك رقم {n} على التوالي',close:'إغلاق',
        tgT:'لا تفوّت اختيار الغد',tgP:'مقارنة جديدة صادقة كل صباح على قناتنا في تيليغرام، مجاناً.',tgGo:'انضم للقناة',tgNo:'لاحقاً'},
    en:{next:'Next pick in',saved:'My saved items',save:'Save item',unsave:'Remove from saved',remove:'Remove',
        empty:'Nothing saved yet. Tap the heart on any product you like and it will be here on your next visit.',
        added:'Saved to your list',back:'Welcome back! Day {n} in a row',close:'Close',
        tgT:"Don't miss tomorrow's pick",tgP:'A fresh, honest comparison every morning on our Telegram channel. Free.',tgGo:'Join the channel',tgNo:'Later'},
    fr:{next:'Prochain choix dans',saved:'Mes favoris',save:'Ajouter aux favoris',unsave:'Retirer des favoris',remove:'Retirer',
        empty:"Aucun favori pour l'instant. Touchez le cœur d'un produit qui vous plaît : il vous attendra à votre prochaine visite.",
        added:'Ajouté à vos favoris',back:'Bon retour ! {n} jours de suite',close:'Fermer',
        tgT:'Ne manquez pas le choix de demain',tgP:'Une comparaison honnête chaque matin sur notre chaîne Telegram. Gratuit.',tgGo:'Rejoindre la chaîne',tgNo:'Plus tard'}
  }[K];
  var LS={get:function(k,d){try{var v=localStorage.getItem('dn_'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},
          set:function(k,v){try{localStorage.setItem('dn_'+k,JSON.stringify(v))}catch(e){}}};
  var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HEART='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-9.3-9.4C1.4 7.6 3.7 4 7.3 4c2 0 3.6 1.1 4.7 2.7C13.1 5.1 14.7 4 16.7 4c3.6 0 5.9 3.6 4.6 7.1-1.8 4.8-9.3 9.4-9.3 9.4z"/></svg>';
  function el(t,c,h){var n=document.createElement(t);if(c)n.className=c;if(h!=null)n.innerHTML=h;return n}
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  /* scroll progress */
  var bar=el('div','nv-prog');bar.setAttribute('aria-hidden','true');document.body.appendChild(bar);
  var tick=false;function prog(){tick=false;var h=document.documentElement,m=h.scrollHeight-h.clientHeight;bar.style.transform='scaleX('+(m>0?Math.min(1,h.scrollTop/m):0)+')'}
  addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(prog)}},{passive:true});

  /* toast */
  var toast=el('div','nv-toast');toast.setAttribute('role','status');document.body.appendChild(toast);var tt;
  function say(msg){toast.textContent=msg;toast.classList.add('show');clearTimeout(tt);tt=setTimeout(function(){toast.classList.remove('show')},3200)}

  /* countdown to the next pick of the day (the comparison changes at UTC midnight) */
  var main=document.getElementById('hxMain');
  if(main){
    var cd=el('div','nv-cd','<span>'+esc(T.next)+'</span><b>--:--:--</b>');var badge=main.querySelector('.hx-badge');
    if(badge)badge.insertAdjacentElement('afterend',cd);var cb=cd.querySelector('b');
    var pad=function(n){return(n<10?'0':'')+n};
    var run=function(){var now=new Date(),end=Date.UTC(now.getUTCFullYear(),now.getUTCMonth(),now.getUTCDate()+1),s=Math.max(0,Math.floor((end-now)/1000));
      cb.textContent=pad(Math.floor(s/3600))+':'+pad(Math.floor(s%3600/60))+':'+pad(s%60)};
    run();setInterval(run,1000);
  }

  /* wishlist */
  var W=LS.get('wish',[]);
  function has(u){for(var i=0;i<W.length;i++)if(W[i].u===u)return true;return false}
  function save(){LS.set('wish',W);count();renderList();syncHearts()}
  var wl=el('button','nv-wl',HEART+'<i></i>');wl.type='button';wl.setAttribute('aria-label',T.saved);wl.title=T.saved;
  var tr=document.querySelector('.tright');if(tr)tr.insertBefore(wl,tr.firstChild);
  function count(){var i=wl.querySelector('i');i.textContent=W.length?String(W.length):''}
  var scrim=el('div','nv-scrim'),dr=el('aside','nv-drawer');dr.setAttribute('aria-label',T.saved);dr.setAttribute('aria-hidden','true');
  dr.innerHTML='<div class="nv-dh"><h2>'+esc(T.saved)+'</h2><button type="button" class="nv-x" aria-label="'+esc(T.close)+'">×</button></div><ul class="nv-list"></ul>';
  document.body.appendChild(scrim);document.body.appendChild(dr);
  var list=dr.querySelector('.nv-list'),lastF=null;
  function renderList(){
    if(!W.length){list.innerHTML='<li class="nv-empty" style="display:block;background:none;border:0">'+esc(T.empty)+'</li>';return}
    list.innerHTML=W.map(function(p,i){return '<li><img src="'+esc(p.i)+'" alt="" loading="lazy"><a href="'+esc(p.u)+'"'+(/^https?:/.test(p.u)&&p.u.indexOf(location.host)<0?' target="_blank" rel="sponsored nofollow noopener"':'')+'>'+esc(p.t)+'</a><button type="button" data-i="'+i+'">'+esc(T.remove)+'</button></li>'}).join('')}
  function openD(o){dr.classList.toggle('open',o);scrim.classList.toggle('open',o);dr.setAttribute('aria-hidden',o?'false':'true');
    if(o){lastF=document.activeElement;renderList();dr.querySelector('.nv-x').focus()}else if(lastF)lastF.focus()}
  wl.addEventListener('click',function(){openD(true)});scrim.addEventListener('click',function(){openD(false)});
  dr.querySelector('.nv-x').addEventListener('click',function(){openD(false)});
  addEventListener('keydown',function(e){if(e.key==='Escape'&&dr.classList.contains('open'))openD(false)});
  list.addEventListener('click',function(e){var b=e.target.closest('button[data-i]');if(!b)return;W.splice(+b.getAttribute('data-i'),1);save()});

  function info(card){
    var h=card.querySelector('h3 a')||card.querySelector('a.go,a.buy,a[href]');var t=(card.querySelector('h3')||{}).textContent||'';
    var u=h&&h.getAttribute('href');var im=card.querySelector('img');
    return u?{u:h.href||u,t:t.trim().slice(0,140),i:im?(im.currentSrc||im.src):''}:null}
  function syncHearts(){document.querySelectorAll('.nv-heart').forEach(function(b){var on=has(b.getAttribute('data-u'));
    b.setAttribute('aria-pressed',on?'true':'false');b.setAttribute('aria-label',on?T.unsave:T.save);b.title=on?T.unsave:T.save})}
  function arm(card){
    if(card.querySelector('.nv-heart'))return;var p=info(card);if(!p||!p.t)return;
    var b=el('button','nv-heart',HEART);b.type='button';b.setAttribute('data-u',p.u);card.appendChild(b);
    b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();var q=info(card)||p;
      if(has(q.u)){W=W.filter(function(x){return x.u!==q.u})}else{W.unshift(q);W=W.slice(0,60);if(!RM){b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop')}say(T.added)}
      save()});
  }
  function scan(root){(root||document).querySelectorAll('article.card').forEach(arm);syncHearts()}
  count();scan();
  if('MutationObserver' in window){var mt;new MutationObserver(function(){clearTimeout(mt);mt=setTimeout(scan,120)}).observe(document.body,{childList:true,subtree:true})}

  /* visit streak + welcome back */
  var today=new Date().toISOString().slice(0,10),st=LS.get('streak',{d:'',n:0});
  if(st.d!==today){var y=new Date(Date.now()-864e5).toISOString().slice(0,10);var n=st.d===y?st.n+1:1;
    if(n>1)setTimeout(function(){say(T.back.replace('{n}',n))},1800);LS.set('streak',{d:today,n:n})}

  /* telegram follow sheet: after real interest, at most once a week, never after they joined */
  var tg='https://t.me/donianova_deals',seen=LS.get('tgSheet',0),joined=LS.get('tgJoined',false);
  document.addEventListener('click',function(e){var a=e.target.closest('a[href*="t.me/donianova"]');if(a)LS.set('tgJoined',true)});
  if(!joined&&Date.now()-seen>7*864e5){
    var sh=el('div','nv-sheet');sh.setAttribute('role','dialog');sh.setAttribute('aria-label',T.tgT);
    sh.innerHTML='<b>'+esc(T.tgT)+' ✈️</b><p>'+esc(T.tgP)+'</p><div class="nv-row"><a href="'+tg+'" target="_blank" rel="noopener">'+esc(T.tgGo)+'</a><button type="button">'+esc(T.tgNo)+'</button></div>';
    var shown=false;function show(){if(shown)return;shown=true;document.body.appendChild(sh);requestAnimationFrame(function(){sh.classList.add('show')});LS.set('tgSheet',Date.now())}
    sh.querySelector('button').addEventListener('click',function(){sh.classList.remove('show')});
    sh.querySelector('a').addEventListener('click',function(){LS.set('tgJoined',true);sh.classList.remove('show')});
    var t0=Date.now();addEventListener('scroll',function on(){var h=document.documentElement;
      if(h.scrollTop/(h.scrollHeight-h.clientHeight)>.45&&Date.now()-t0>20000){removeEventListener('scroll',on);show()}},{passive:true});
  }
})();
"""
