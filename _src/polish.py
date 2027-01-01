# -*- coding: utf-8 -*-
"""Polish layer: motion and micro-interactions on top of the current design.
Adds nothing to the data and changes no markup on the server side; everything
here is CSS plus a small progressive-enhancement script. If the script fails,
the page looks exactly like before."""

CSS_POLISH = r"""
/* ---- polish: smooth page change ---- */
.topbar{view-transition-name:dn-top}
::view-transition-old(root){animation:pzOut .26s cubic-bezier(.4,0,1,1) both}
::view-transition-new(root){animation:pzIn .5s cubic-bezier(.2,.8,.2,1) both}
@keyframes pzOut{to{opacity:0;transform:translateY(-10px) scale(.992);filter:blur(2px)}}
@keyframes pzIn{from{opacity:0;transform:translateY(16px);filter:blur(3px)}}

/* ---- polish: gold reading-progress line ---- */
.pz-prog{position:fixed;top:0;inset-inline:0;height:3px;z-index:70;pointer-events:none;transform-origin:var(--pz-o,right);transform:scaleX(var(--p,0));
 background:linear-gradient(90deg,#C9952E,#F2CF7E,#FFF3C9,#F2CF7E,#C9952E);box-shadow:0 0 12px rgba(242,194,102,.8)}
html[dir=ltr] .pz-prog{--pz-o:left}

/* ---- polish: staggered reveal while scrolling ---- */
.pz .pz-r{opacity:0;translate:0 28px;scale:.97;
 transition:opacity .7s cubic-bezier(.2,.8,.2,1) var(--d,0s),translate .9s cubic-bezier(.2,.8,.2,1) var(--d,0s),scale .9s cubic-bezier(.2,.8,.2,1) var(--d,0s),transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s}
.pz .pz-r.pz-in{opacity:1;translate:0 0;scale:1}
.pz .hot-card.pz-r{animation:none}
.pz .head.pz-r h2::after{width:0;transition:width 1s cubic-bezier(.2,.8,.2,1) calc(var(--d,0s) + .25s)}
.pz .head.pz-r.pz-in h2::after{width:64px}

/* ---- polish: buttons ---- */
.btn-gold{position:relative;overflow:hidden;isolation:isolate}
.btn-gold::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;transform:translateX(-130%);
 background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.65) 50%,transparent 70%);animation:pzSheen 6s ease-in-out infinite}
.btn-gold:hover::after{animation-duration:1.4s}
@keyframes pzSheen{0%,72%{transform:translateX(-130%)}100%{transform:translateX(130%)}}
.btn,.go,.filters button,.hx-cat{-webkit-tap-highlight-color:transparent}
.btn:active,.go:active,.filters button:active,.hx-cat:active{scale:.96;transition:scale .08s}
.pz-rp{position:absolute;border-radius:50%;pointer-events:none;width:12px;height:12px;margin:-6px 0 0 -6px;z-index:3;
 background:radial-gradient(circle,rgba(255,255,255,.85),rgba(255,236,180,.45) 45%,rgba(255,236,180,0) 70%);animation:pzRp .65s ease-out forwards}
@keyframes pzRp{to{transform:scale(var(--s,28));opacity:0}}
.filters button[aria-pressed="true"]{animation:pzPick .45s cubic-bezier(.3,1.6,.5,1)}
@keyframes pzPick{0%{scale:.9}100%{scale:1}}
.btn-gold,.go{translate:var(--tx,0) var(--ty,0);transition:transform .25s,box-shadow .25s,background .25s,translate .25s cubic-bezier(.2,.8,.2,1)}

/* ---- polish: gold details on product cards ---- */
.bd-best{background:linear-gradient(110deg,#C9952E 0%,#F2CF7E 30%,#FFF3C9 45%,#F2CF7E 60%,#C9952E 100%);background-size:250% 100%;animation:pzGold 3.6s linear infinite}
@keyframes pzGold{from{background-position:100% 0}to{background-position:-150% 0}}
.hot-card:nth-child(1) .hot-rank{box-shadow:0 0 0 0 rgba(242,194,102,.7),0 6px 14px -6px rgba(0,0,0,.5);animation:pzRank 2.2s ease-out infinite}
.hot-card:nth-child(1) .hot-rank::before{content:"👑";margin-inline-end:4px}
@keyframes pzRank{0%{box-shadow:0 0 0 0 rgba(242,194,102,.75),0 6px 14px -6px rgba(0,0,0,.5)}70%,100%{box-shadow:0 0 0 12px rgba(242,194,102,0),0 6px 14px -6px rgba(0,0,0,.5)}}
.priceRow{align-items:center}
.priceRow b{font-variant-numeric:tabular-nums}
.priceRow b.pz-tick{color:#C9952E}
.pz-off{display:inline-block;font-style:normal;font-weight:800;font-size:12px;line-height:1;padding:5px 8px;border-radius:999px;margin-inline-start:6px;
 background:linear-gradient(135deg,#FFE9B0,#F2C266);color:#5A3B00;scale:0;animation:pzOffIn .5s cubic-bezier(.3,1.7,.5,1) forwards}
@keyframes pzOffIn{to{scale:1}}
.priceRow s.pz-cut{position:relative;text-decoration:none}
.priceRow s.pz-cut::after{content:"";position:absolute;inset-inline-start:0;top:52%;height:1.5px;background:currentColor;width:0;animation:pzCut .5s ease-out forwards}
@keyframes pzCut{to{width:100%}}

@media (prefers-reduced-motion: reduce){
 ::view-transition-old(root),::view-transition-new(root){animation:none}
 .pz .pz-r{opacity:1;translate:0 0;scale:1;transition:none}
 .btn-gold::after,.bd-best,.hot-card:nth-child(1) .hot-rank,.pz-rp,.filters button[aria-pressed="true"]{animation:none}
 .pz-off{scale:1;animation:none}.priceRow s.pz-cut{text-decoration:line-through}.priceRow s.pz-cut::after{display:none}
 .pz-prog{display:none}
}
"""

POLISH_JS = r"""
/* polish: reveal, progress line, ripple, magnetic buttons, price drop */
(function(){
 try{
  var D=document,R=D.documentElement;
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* gold reading-progress line */
  var bar=D.createElement('div');bar.className='pz-prog';bar.setAttribute('aria-hidden','true');D.body.appendChild(bar);
  var ticking=false;
  function prog(){ticking=false;var h=R.scrollHeight-innerHeight;bar.style.setProperty('--p',h>0?Math.min(1,scrollY/h).toFixed(4):0);}
  addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(prog);}},{passive:true});prog();

  /* click ripple */
  var RSEL='.btn,.go,.filters button,.hx-cat';
  D.addEventListener('pointerdown',function(ev){
   if(reduce)return;var el=ev.target.closest&&ev.target.closest(RSEL);if(!el)return;
   var cs=getComputedStyle(el);if(cs.position==='static')el.style.position='relative';if(cs.overflow!=='hidden')el.style.overflow='hidden';
   var b=el.getBoundingClientRect(),s=D.createElement('span');s.className='pz-rp';
   s.style.left=(ev.clientX-b.left)+'px';s.style.top=(ev.clientY-b.top)+'px';s.style.setProperty('--s',Math.ceil(Math.max(b.width,b.height)/5));
   el.appendChild(s);setTimeout(function(){s.remove()},700);
  },{passive:true});

  /* magnetic pull on gold buttons (mouse only) */
  if(!reduce&&matchMedia('(hover:hover) and (pointer:fine)').matches){
   D.addEventListener('pointermove',function(ev){
    var el=ev.target.closest&&ev.target.closest('.btn-gold,.go');if(!el)return;
    var b=el.getBoundingClientRect();
    el.style.setProperty('--tx',((ev.clientX-b.left-b.width/2)*.14).toFixed(1)+'px');
    el.style.setProperty('--ty',((ev.clientY-b.top-b.height/2)*.22).toFixed(1)+'px');
   },{passive:true});
   D.addEventListener('pointerout',function(ev){
    var el=ev.target.closest&&ev.target.closest('.btn-gold,.go');if(!el)return;
    if(ev.relatedTarget&&el.contains(ev.relatedTarget))return;el.style.setProperty('--tx','0px');el.style.setProperty('--ty','0px');
   },{passive:true});
  }

  /* price drop: count from the old price down to today's price, then show the saving */
  function money(n){return '$'+n.toFixed(2)}
  function drop(card){
   if(card._pz)return;var b=card.querySelector('.priceRow b'),s=card.querySelector('.priceRow s');
   if(!b||!s)return;var now=parseFloat((b.textContent||'').replace(/[^0-9.]/g,'')),was=parseFloat((s.textContent||'').replace(/[^0-9.]/g,''));
   if(!(now>0&&was>now))return;card._pz=1;
   var off=Math.round((1-now/was)*100),final=b.textContent;
   function chip(){if(off>=5&&!b.parentNode.querySelector('.pz-off')){var c=D.createElement('em');c.className='pz-off';c.textContent='-'+off+'%';b.parentNode.appendChild(c);}}
   if(reduce){chip();return;}
   s.classList.add('pz-cut');var t0=null,dur=1100;b.classList.add('pz-tick');
   function step(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);
    b.textContent=money(was-(was-now)*e);if(k<1)requestAnimationFrame(step);else{b.textContent=final;b.classList.remove('pz-tick');chip();}}
   requestAnimationFrame(step);
  }

  /* staggered reveal */
  var SEL='.card,.cc,.head,.hx-cat,.pr-c,.wt,.guide,.wl-tile,.dv-q,.mg-col,.fx2-col';
  if(!('IntersectionObserver' in window)){D.querySelectorAll('.hot-card').forEach(drop);return;}
  R.classList.add('pz');
  var batch=[],timer=null;
  function flush(){timer=null;batch.sort(function(a,b){var p=a.getBoundingClientRect(),q=b.getBoundingClientRect();return (p.top-q.top)||(p.left-q.left)});
   batch.forEach(function(el,i){el.style.setProperty('--d',Math.min(i*.07,.6)+'s');el.classList.add('pz-in');
    if(el.classList.contains('hot-card'))setTimeout(function(){drop(el)},250+i*70);
    setTimeout(function(){el.classList.remove('pz-r','pz-in');el.style.removeProperty('--d')},1700+i*70);});batch=[];}
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){io.unobserve(en.target);batch.push(en.target);}});
   if(batch.length&&!timer)timer=setTimeout(flush,30);},{rootMargin:'0px 0px -8% 0px',threshold:.08});
  function mark(root){(root.querySelectorAll?root:D).querySelectorAll(SEL).forEach(function(el){
    if(el._pzm||el.closest('.ovl,.ovl-card,#nova,.nova-box'))return;el._pzm=1;el.classList.add('pz-r');io.observe(el);});
   if(root.matches&&root.matches(SEL)&&!root._pzm){root._pzm=1;root.classList.add('pz-r');io.observe(root);}}
  mark(D);
  new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType===1)mark(n)})})}).observe(D.body,{childList:true,subtree:true});
  /* safety net: never leave anything hidden */
  setTimeout(function(){D.querySelectorAll('.pz-r:not(.pz-in)').forEach(function(el){var b=el.getBoundingClientRect();if(b.top<innerHeight)batch.push(el)});if(batch.length)flush();},2500);
 }catch(e){document.documentElement.classList.remove('pz');}
})();
"""

# Preview deployments have no API keys, so on a *.vercel.app host other than the
# production one, send /api/ calls to production through the /pv/ rewrite.
# Does nothing on donianova.vercel.app.
PREVIEW_JS = r"""
(function(){var h=location.hostname;
  if(/\.vercel\.app$/.test(h)&&h!=='donianova.vercel.app'&&window.fetch){var f=window.fetch;
    window.fetch=function(u,o){if(typeof u==='string'&&u.indexOf('/api/')===0){var q=u.slice(5).split('?');u='/api/pvproxy/?__p='+encodeURIComponent(q[0])+(q[1]?'&'+q[1]:'')}return f.call(this,u,o)}}
})();
"""

# ---------------------------------------------------------------------------
# Palette "Emerald & Gold": the same stylesheet with violets moved to emerald
# and pinks moved to aqua. Gold, white, black, reds and brand blues stay.
import re as _re, colorsys as _cs

def _shift(r, g, b, mode="emerald"):
    h, l, s = _cs.rgb_to_hls(r / 255, g / 255, b / 255)
    H = h * 360
    if s < 0.12:
        return r, g, b
    if mode == "lab":           # DONIA LABS TECH logo: royal/electric blue, cyan neon, gold stays
        if 235 <= H < 300:
            H = 221 + (H - 255) * 0.15
            s = min(1, s * 1.05)
        elif 300 <= H < 350:
            H = 192 + (H - 325) * 0.15
        else:
            return r, g, b
        R, G, B = _cs.hls_to_rgb((H % 360) / 360, l, s)
        return round(R * 255), round(G * 255), round(B * 255)
    if 235 <= H < 300:          # violet / indigo -> emerald
        H = 158 + (H - 255) * 0.25
        s = min(s * 0.92, 0.72 if l > 0.55 else 1)
    elif 300 <= H < 350:        # pink / magenta -> aqua
        H = 174 + (H - 325) * 0.2
    else:
        return r, g, b
    R, G, B = _cs.hls_to_rgb((H % 360) / 360, l, s)
    return round(R * 255), round(G * 255), round(B * 255)

def recolor(css, mode="emerald"):
    def hx(m):
        v = m.group(1)
        if len(v) == 3:
            v = "".join(c * 2 for c in v)
        r, g, b = (int(v[i:i + 2], 16) for i in (0, 2, 4))
        return "#%02X%02X%02X" % _shift(r, g, b, mode)
    css = _re.sub(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b(?![0-9A-Fa-f])", hx, css)
    def rg(m):
        r, g, b = _shift(int(m.group(2)), int(m.group(3)), int(m.group(4)), mode)
        return "%s(%d,%d,%d" % (m.group(1), r, g, b)
    css = _re.sub(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", rg, css)
    return css

# Preview only: a small switch to compare the current colours with the new ones.
PALETTE_JS = r"""
(function(){var h=location.hostname;
 if(!/\.vercel\.app$/.test(h)||h==='donianova.vercel.app')return;
 var k='dn-pal2',p=localStorage.getItem(k)||'lab',L=document.querySelector('link[href^="/style"]');
 function set(v){p=v;localStorage.setItem(k,v);if(L)L.href=v==='lab'?'/style-lab.css':v==='emerald'?'/style-emerald.css':'/style.css';
  document.querySelectorAll('.pz-pal button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.v===v)})}
 var w=document.createElement('div');w.className='pz-pal';
 w.innerHTML='<span>🎨 الألوان</span><button type="button" data-v="lab">ألوان المختبر</button><button type="button" data-v="emerald">زمرد وذهب</button><button type="button" data-v="old">الحالية</button>';
 w.addEventListener('click',function(e){var b=e.target.closest('button');if(b)set(b.dataset.v)});
 document.body.appendChild(w);set(p);
})();
"""
CSS_PAL = r"""
.pz-pal{position:fixed;bottom:18px;left:50%;translate:-50% 0;z-index:80;display:flex;gap:6px;align-items:center;padding:6px 6px 6px 14px;border-radius:999px;
 background:rgba(10,10,20,.82);color:#fff;font-size:13px;backdrop-filter:blur(8px);box-shadow:0 10px 30px -10px rgba(0,0,0,.6)}
.pz-pal button{border:0;border-radius:999px;padding:7px 14px;font:inherit;font-weight:700;cursor:pointer;background:rgba(255,255,255,.12);color:#fff}
.pz-pal button[aria-pressed="true"]{background:linear-gradient(135deg,#F2CF7E,#C9952E);color:#1a1200}
"""
