# v16 "Nova Constellation" — the magic layer on top of v15 Nova Night.
#  - hero becomes a living sky: interactive constellation canvas (stars link to the pointer),
#    shooting stars, pointer parallax, a glowing nova star behind the pick of the day,
#    3D orbits with the two runner-up products circling the pick, a planet horizon at the bottom
#  - one orchestrated entrance for the headline, glowing animated ring around the search
#  - pick card: 3D tilt + holographic sheen; product cards: tilt, light spotlight, shine on buttons
#  - sections rise softly into view while scrolling; soft light that follows the pointer
#  - preview helper: on Vercel preview hosts only, /api/* calls go through /pv/* (production data)
# Everything is free (no paid fonts/libraries). Reduced-motion users get a calm, static version.
import math


def _orbit_kf(name):
    out = [f"@keyframes {name}{{"]
    n = 16
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        depth = (s + 1) / 2
        out.append(f"{i*100/n:.2f}%{{translate:calc(var(--rx)*{c:.3f}) calc(var(--ry)*{s:.3f});"
                   f"scale:{0.72+0.36*depth:.3f};opacity:{0.55+0.45*depth:.2f};z-index:{4 if s > 0.05 else 1}}}")
    out.append("}")
    return "".join(out)


# runs first in site.js: preview data helper + retire the old hero canvas (v16 draws its own)
PRE_JS = r"""
(function(){var h=location.hostname;
  if(/\.vercel\.app$/.test(h)&&h!=='donianova.vercel.app'&&window.fetch){var f=window.fetch;
    window.fetch=function(u,o){if(typeof u==='string'&&u.indexOf('/api/')===0)u='/pv/'+u.slice(5);return f.call(this,u,o)}}
  try{var s=document.getElementById('sky');if(s&&document.querySelector('.hx'))s.remove()}catch(e){}
})();
"""

CSS_V16 = r"""
/* ================= v16 Nova Constellation ================= */
/* ---- the living sky (hero) ---- */
.mast{position:relative;overflow:hidden;isolation:isolate;
  background:radial-gradient(120% 90% at 50% 0%,#1B1258 0%,#0D0835 45%,#05031A 100%)!important}
.mast::after{opacity:.75}
.nv-cos{position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
.nv-horizon{position:absolute;left:50%;bottom:-62vw;width:150vw;height:70vw;translate:-50% 0;border-radius:50%;z-index:-1;pointer-events:none;
  background:radial-gradient(closest-side,#07041C 97%,transparent 100%);
  box-shadow:0 -2px 0 rgba(255,227,160,.55),0 -18px 60px -10px rgba(245,199,110,.45),0 -60px 140px -20px rgba(162,140,255,.45),0 -120px 220px -40px rgba(95,227,200,.25)}
.hx{min-height:calc(min(100svh,960px) - 74px);padding-block:40px 120px!important;gap:clamp(28px,4vw,64px)!important}
.hx-h{font-size:clamp(38px,5.1vw,74px)!important;text-shadow:0 0 42px rgba(162,140,255,.35)}
.hx-grad{filter:drop-shadow(0 0 22px rgba(245,199,110,.35))}
/* the one orchestrated moment: the headline arrives like starlight */
.nv-go .hx-txt>*{animation:nvRise 1s cubic-bezier(.2,.75,.2,1) both}
.nv-go .hx-txt>*:nth-child(2){animation-delay:.12s}.nv-go .hx-txt>*:nth-child(3){animation-delay:.24s}
.nv-go .hx-txt>*:nth-child(4){animation-delay:.36s}.nv-go .hx-txt>*:nth-child(n+5){animation-delay:.48s}
.nv-go .hx-art{animation:nvBloom 1.4s .15s cubic-bezier(.2,.75,.2,1) both}
@keyframes nvRise{from{opacity:0;translate:0 26px;filter:blur(8px)}to{opacity:1;translate:0 0;filter:none}}
@keyframes nvBloom{from{opacity:0;scale:.86;filter:blur(10px)}to{opacity:1;scale:1;filter:none}}
/* search with a glowing ring that circles it */
.hx .hsearch{position:relative;isolation:isolate}
.hx .hsearch::before{content:"";position:absolute;inset:-2px;border-radius:inherit;z-index:-1;padding:2px;pointer-events:none;
  background:conic-gradient(from var(--nv-a,0deg),#F5C76E,#FF6F91,#A28CFF,#5FE3C8,#F5C76E);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;
  animation:nvSpin 5s linear infinite;opacity:.9}
.hx .hsearch::after{content:"";position:absolute;inset:-14px;border-radius:inherit;z-index:-2;pointer-events:none;
  background:conic-gradient(from var(--nv-a,0deg),rgba(245,199,110,.35),rgba(255,111,145,.3),rgba(162,140,255,.35),rgba(95,227,200,.3),rgba(245,199,110,.35));
  filter:blur(18px);animation:nvSpin 5s linear infinite;opacity:.55}
.hx-cat{transition:transform .3s cubic-bezier(.2,.75,.2,1),border-color .3s,box-shadow .3s,background .3s!important}
.hx-cat:hover{box-shadow:0 12px 30px -12px rgba(245,199,110,.7),0 0 0 1px rgba(245,199,110,.5) inset}
/* the stage: nova star + 3D orbits + the pick of the day */
.hx-art{perspective:1100px;min-height:560px!important;
  transform:translate3d(calc(var(--px,0)*-16px),calc(var(--py,0)*-12px),0);transition:transform .5s cubic-bezier(.2,.75,.2,1)}
.hx-halo,.hx-ring{display:none!important}
.nv-nova{position:absolute;left:50%;top:50%;width:560px;height:560px;translate:-50% -50%;pointer-events:none;z-index:0;
  transform:translate3d(calc(var(--px,0)*24px),calc(var(--py,0)*18px),0)}
.nv-nova i{position:absolute;inset:0;border-radius:50%}
.nv-core{background:radial-gradient(circle,rgba(255,244,214,.95) 0%,rgba(245,199,110,.75) 9%,rgba(255,111,145,.32) 24%,rgba(162,140,255,.22) 40%,transparent 66%);
  animation:nvPulse 5.5s ease-in-out infinite}
.nv-rays{background:repeating-conic-gradient(from 0deg,rgba(255,232,180,.22) 0deg 2deg,transparent 2deg 15deg);
  -webkit-mask:radial-gradient(circle,#000 8%,rgba(0,0,0,.5) 30%,transparent 62%);mask:radial-gradient(circle,#000 8%,rgba(0,0,0,.5) 30%,transparent 62%);
  animation:nvTurn 70s linear infinite}
.nv-rays.r2{background:repeating-conic-gradient(from 7deg,rgba(143,233,255,.16) 0deg 1deg,transparent 1deg 22deg);animation-duration:110s;animation-direction:reverse}
@keyframes nvPulse{0%,100%{scale:1;opacity:.9}50%{scale:1.07;opacity:1}}
@keyframes nvTurn{to{rotate:360deg}}
.nv-orbit{position:absolute;left:50%;top:50%;width:var(--ow);height:var(--ow);translate:-50% -50%;pointer-events:none;z-index:1;
  border-radius:50%;border:1px solid rgba(255,255,255,.14);transform:rotateX(74deg) rotateZ(var(--oz,0deg));transform-style:preserve-3d}
.nv-orbit::before{content:"";position:absolute;inset:-1px;border-radius:50%;padding:1.5px;
  background:conic-gradient(from var(--nv-a,0deg),transparent 0 70%,rgba(245,199,110,.95) 88%,#fff 90%,transparent 91%);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;
  animation:nvSpin 9s linear infinite}
.nv-orbit.o1{--ow:560px;--oz:-8deg}
.nv-orbit.o2{--ow:700px;--oz:14deg;border-color:rgba(162,140,255,.14)}
.nv-orbit.o2::before{animation-duration:14s;animation-direction:reverse;
  background:conic-gradient(from var(--nv-a,0deg),transparent 0 75%,rgba(95,227,200,.9) 90%,#fff 91%,transparent 92%)}
/* the pick of the day: floating glass with tilt + holographic light */
.hx-main{animation:nvFloat 7s ease-in-out infinite!important;z-index:2!important;
  transform:perspective(900px) rotateX(var(--tx,0deg)) rotateY(var(--ty,0deg));transition:transform .25s ease-out;
  box-shadow:0 50px 110px -30px rgba(0,0,0,.95),0 0 80px -10px rgba(245,199,110,.35),inset 0 0 0 1px rgba(255,255,255,.1)!important}
@keyframes nvFloat{0%,100%{translate:0 0}50%{translate:0 -14px}}
.hx-main::after{content:"";position:absolute;inset:0;border-radius:26px;pointer-events:none;z-index:5;mix-blend-mode:screen;
  background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.16) 44%,rgba(143,233,255,.14) 50%,rgba(255,154,203,.12) 55%,transparent 66%);
  background-size:260% 100%;background-position:var(--sh,120%) 0;transition:background-position .35s ease-out}
/* the runner-ups orbit around the pick */
.hx-mini{--rx:250px;--ry:150px;top:50%!important;left:50%!important;right:auto!important;bottom:auto!important;
  margin:-36px 0 0 -95px;animation:nvOrbit 26s linear infinite!important;
  background:linear-gradient(160deg,rgba(46,36,110,.85),rgba(18,14,52,.9))!important;backdrop-filter:blur(10px);
  box-shadow:0 20px 50px -20px rgba(0,0,0,.9),0 0 30px -8px rgba(162,140,255,.45),inset 0 0 0 1px rgba(255,255,255,.12)!important}
.hx-m2{animation-delay:-13s!important}
""" + _orbit_kf("nvOrbit") + r"""
@media (max-width:1180px){.hx-mini{--rx:200px;--ry:130px}}
@media (max-width:1040px) and (min-width:901px){.hx-mini{display:flex!important;--rx:170px;--ry:120px}}
@media (max-width:900px){
  .hx{min-height:0;padding-block:18px 90px!important}
  .hx-art{min-height:420px!important}
  .nv-nova{width:380px;height:380px}.nv-orbit.o1{--ow:360px}.nv-orbit.o2{--ow:440px}
  .nv-horizon{bottom:-90vw;width:220vw;height:110vw}
}
/* ---- product cards: deeper glow, image zoom, shine on the buttons (tilt/glare come from the existing TILT_JS) ---- */
.card:hover{box-shadow:0 30px 60px -28px rgba(0,0,0,.95),0 0 40px -12px rgba(162,140,255,.5),0 0 0 1px rgba(245,199,110,.35)!important}
.card .shot img,.card img{transition:transform .6s cubic-bezier(.2,.75,.2,1)}
.card:hover .shot img{transform:scale(1.06)}
.go,.hx-buy{position:relative;overflow:hidden}
.go::after,.hx-buy::after{content:"";position:absolute;top:0;bottom:0;width:45%;left:-60%;pointer-events:none;
  background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-18deg);transition:left .7s cubic-bezier(.2,.75,.2,1)}
.go:hover::after,.hx-buy:hover::after,.card:hover .go::after{left:120%}
.hx-buy::after{animation:nvGlint 4.5s 2s ease-in-out infinite}
@keyframes nvGlint{0%,70%{left:-60%}100%{left:120%}}
/* ---- sections rise into view ---- */
.nv-rv{opacity:0;translate:0 34px;filter:blur(6px);transition:opacity .9s cubic-bezier(.2,.75,.2,1),translate .9s cubic-bezier(.2,.75,.2,1),filter .9s}
.nv-rv.nv-in{opacity:1;translate:0 0;filter:none}
.nv-in .card:not(.enter){animation:nvRise .8s cubic-bezier(.2,.75,.2,1) both;animation-delay:calc(var(--i,0)*70ms)}
/* ---- soft light following the pointer ---- */
.nv-glow{position:fixed;left:0;top:0;width:640px;height:640px;margin:-320px 0 0 -320px;border-radius:50%;pointer-events:none;z-index:0;
  background:radial-gradient(circle,rgba(162,140,255,.13),rgba(245,199,110,.05) 40%,transparent 68%);mix-blend-mode:screen;
  transform:translate3d(var(--gx,-999px),var(--gy,-999px),0);transition:opacity .4s;opacity:0}
.nv-glow.on{opacity:1}
main h2{text-shadow:0 0 28px rgba(162,140,255,.28)}
@media (prefers-reduced-motion: reduce){
  .nv-go .hx-txt>*,.nv-go .hx-art,.nv-core,.nv-rays,.nv-orbit::before,.hx-main,.hx-mini,.hx .hsearch::before,.hx .hsearch::after,.hx-buy::after,.nv-in .card{animation:none!important}
  .nv-rv{opacity:1;translate:none;filter:none;transition:none}
  .hx-mini{display:none!important}.nv-glow{display:none}
  .hx-art{transform:none}
}
"""

V16_JS = r"""
(function(){
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
  var mast=document.querySelector('.mast'),hx=document.querySelector('.hx');
  function el(t,c,h){var e=document.createElement(t);e.className=c;if(h)e.innerHTML=h;return e}
  /* ---------- the living sky ---------- */
  if(mast&&hx){
    var art=hx.querySelector('.hx-art');
    if(art){art.insertBefore(el('div','nv-orbit o2'),art.firstChild);art.insertBefore(el('div','nv-orbit o1'),art.firstChild);
      var nv=el('div','nv-nova','<i class="nv-rays"></i><i class="nv-rays r2"></i><i class="nv-core"></i>');nv.setAttribute('aria-hidden','true');art.insertBefore(nv,art.firstChild);}
    var hz=el('div','nv-horizon');hz.setAttribute('aria-hidden','true');mast.appendChild(hz);
    if(!still){document.documentElement.classList.add('nv-go')}
    var cv=el('canvas','nv-cos');cv.setAttribute('aria-hidden','true');mast.insertBefore(cv,mast.firstChild);
    var x=cv.getContext('2d'),W=0,H=0,stars=[],shoots=[],P={x:-9999,y:-9999,on:false},PX=0,PY=0,vis=true,raf=0,nextShoot=0;
    var tints=['255,255,255','255,232,180','190,225,255','255,200,225'];
    function size(){var r=mast.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0);
      var n=Math.min(520,Math.round(W*H/3200));stars=[];
      for(var i=0;i<n;i++){var z=Math.random();stars.push({x:Math.random()*W,y:Math.random()*H,z:z,r:.3+z*1.5,p:Math.random()*6.28,s:.4+Math.random()*1.6,c:tints[Math.random()<.78?0:1+(Math.random()*3|0)]})}}
    function shoot(){var fromR=Math.random()<.5;shoots.push({x:fromR?W*(.55+Math.random()*.45):W*Math.random()*.45,y:Math.random()*H*.35,
      vx:(fromR?-1:1)*(7+Math.random()*5),vy:3+Math.random()*2.5,life:1})}
    function frame(t){
      x.clearRect(0,0,W,H);
      var near=[];
      for(var i=0;i<stars.length;i++){var s=stars[i];
        var sx=s.x-PX*s.z*18,sy=s.y-PY*s.z*14;
        var a=.25+.6*(.5+.5*Math.sin(s.p+t/1000*s.s));
        x.fillStyle='rgba('+s.c+','+a.toFixed(3)+')';x.beginPath();x.arc(sx,sy,s.r,0,6.283);x.fill();
        if(s.z>.55&&s.r>1.1&&a>.7){x.fillStyle='rgba('+s.c+','+(a*.18).toFixed(3)+')';x.beginPath();x.arc(sx,sy,s.r*3.2,0,6.283);x.fill()}
        if(P.on){var dx=sx-P.x,dy=sy-P.y,d=dx*dx+dy*dy;if(d<26000)near.push([sx,sy,d])}
      }
      if(P.on&&near.length){near.sort(function(a,b){return a[2]-b[2]});near=near.slice(0,14);x.lineWidth=.8;
        for(var j=0;j<near.length;j++){var q=near[j],al=(1-Math.sqrt(q[2])/161)*.55;
          x.strokeStyle='rgba(245,199,110,'+al.toFixed(3)+')';x.beginPath();x.moveTo(P.x,P.y);x.lineTo(q[0],q[1]);x.stroke();
          for(var k=j+1;k<near.length;k++){var o=near[k],ex=o[0]-q[0],ey=o[1]-q[1],dd=ex*ex+ey*ey;
            if(dd<7000){x.strokeStyle='rgba(190,225,255,'+((1-dd/7000)*.35).toFixed(3)+')';x.beginPath();x.moveTo(q[0],q[1]);x.lineTo(o[0],o[1]);x.stroke()}}}
        var g=x.createRadialGradient(P.x,P.y,0,P.x,P.y,46);g.addColorStop(0,'rgba(255,236,190,.35)');g.addColorStop(1,'rgba(255,236,190,0)');x.fillStyle=g;x.beginPath();x.arc(P.x,P.y,46,0,6.283);x.fill();}
      if(t>nextShoot){shoot();nextShoot=t+2600+Math.random()*4200}
      for(var m=shoots.length-1;m>=0;m--){var h=shoots[m];h.x+=h.vx;h.y+=h.vy;h.life-=.012;
        if(h.life<=0||h.y>H||h.x<-50||h.x>W+50){shoots.splice(m,1);continue}
        var tl=x.createLinearGradient(h.x,h.y,h.x-h.vx*14,h.y-h.vy*14);tl.addColorStop(0,'rgba(255,245,220,'+h.life.toFixed(2)+')');tl.addColorStop(1,'rgba(255,245,220,0)');
        x.strokeStyle=tl;x.lineWidth=1.8;x.beginPath();x.moveTo(h.x,h.y);x.lineTo(h.x-h.vx*14,h.y-h.vy*14);x.stroke()}
      raf=(vis&&!document.hidden&&!still)?requestAnimationFrame(frame):0;
    }
    function kick(){if(!raf&&vis&&!document.hidden&&!still)raf=requestAnimationFrame(frame)}
    size();if(still){frame(0)}else{kick()}
    var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){size();if(still)frame(0)},150)});
    document.addEventListener('visibilitychange',kick);
    if('IntersectionObserver' in window){new IntersectionObserver(function(es){vis=es[0].isIntersecting;kick()}).observe(mast)}
    if(fine&&!still){
      mast.addEventListener('pointermove',function(e){var r=mast.getBoundingClientRect();P.x=e.clientX-r.left;P.y=e.clientY-r.top;P.on=true;
        PX=(P.x/W-.5)*2;PY=(P.y/H-.5)*2;mast.style.setProperty('--px',PX.toFixed(3));mast.style.setProperty('--py',PY.toFixed(3))});
      mast.addEventListener('pointerleave',function(){P.on=false;PX=PY=0;mast.style.setProperty('--px',0);mast.style.setProperty('--py',0)});
    }
  }
  /* ---------- tilt + holographic light on the pick and on product cards ---------- */
  function tilt(k,max,sheen){k.addEventListener('pointermove',function(e){var r=k.getBoundingClientRect(),u=(e.clientX-r.left)/r.width,v=(e.clientY-r.top)/r.height;
      k.style.setProperty('--ty',((u-.5)*max).toFixed(2)+'deg');k.style.setProperty('--tx',((.5-v)*max).toFixed(2)+'deg');
      if(sheen)k.style.setProperty('--sh',(120-u*140).toFixed(1)+'%');k.classList.add('nv-t')});
    k.addEventListener('pointerleave',function(){k.style.setProperty('--tx','0deg');k.style.setProperty('--ty','0deg');k.style.removeProperty('--sh');k.classList.remove('nv-t')})}
  if(fine&&!still){var pick=document.getElementById('hxMain');if(pick)tilt(pick,14,true);
    /* soft light following the pointer */
    var gl=el('div','nv-glow');gl.setAttribute('aria-hidden','true');document.body.appendChild(gl);var gq=0,gx=0,gy=0;
    addEventListener('pointermove',function(e){gx=e.clientX;gy=e.clientY;if(!gq){gq=requestAnimationFrame(function(){gq=0;gl.style.setProperty('--gx',gx+'px');gl.style.setProperty('--gy',gy+'px');gl.classList.add('on')})}},{passive:true});
    document.addEventListener('pointerleave',function(){gl.classList.remove('on')});
  }
  /* ---------- sections rise into view ---------- */
  if(!still&&'IntersectionObserver' in window){
    var secs=[].slice.call(document.querySelectorAll('main>.wrap>*,main>section'));
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){var t=en.target;
        t.querySelectorAll('.card').forEach(function(c,i){c.style.setProperty('--i',Math.min(i,10))});t.classList.add('nv-in');io.unobserve(t)}})},{rootMargin:'0px 0px -6% 0px',threshold:.04});
    secs.forEach(function(s){var r=s.getBoundingClientRect();if(r.top<innerHeight*.92)return;s.classList.add('nv-rv');io.observe(s)});
  }
})();
"""
