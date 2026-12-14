
(function(){var h=location.hostname;
  if(/\.vercel\.app$/.test(h)&&h!=='donianova.vercel.app'&&window.fetch){var f=window.fetch;
    window.fetch=function(u,o){if(typeof u==='string'&&u.indexOf('/api/')===0)u='/pv/'+u.slice(5);return f.call(this,u,o)}}
  try{var s=document.getElementById('sky');if(s&&document.querySelector('.hx'))s.remove()}catch(e){}
})();

(function(){
  var f=document.getElementById('filters');
  document.documentElement.classList.add('js');
  (function(){var u=location.href.split('#')[0],en=encodeURIComponent(u);
    document.querySelectorAll('.sb[data-net]').forEach(function(a){var n=a.dataset.net;
      a.href=n==='wa'?'https://wa.me/?text='+encodeURIComponent(document.title+' '+u):n==='fb'?'https://www.facebook.com/sharer/sharer.php?u='+en:'https://t.me/share/url?url='+en+'&text='+encodeURIComponent(document.title);});
    var c=document.querySelector('.sb-copy');if(c)c.addEventListener('click',function(){var sp=c.querySelector('span'),o=sp.textContent;
      var done=function(){sp.textContent=c.dataset.copied;setTimeout(function(){sp.textContent=o},1800)};
      if(navigator.clipboard)navigator.clipboard.writeText(u).then(done,function(){prompt('',u)});else prompt('',u);});})();
  var still0=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(f){f.addEventListener('click',function(ev){var b=ev.target.closest('button[data-cat]');if(!b)return;var c=b.dataset.cat;
    f.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
    var n=0,i=0;
    document.querySelectorAll('#grid .card').forEach(function(k){var show=(c==='all'||k.dataset.cat===c);k.hidden=!show;k.classList.remove('enter');
      if(show){n++;if(!still0){void k.offsetWidth;k.style.animationDelay=(i++*45)+'ms';k.classList.add('enter');}}});
    var ct=document.getElementById('count');if(ct)ct.textContent=ct.dataset.tpl.replace('{n}',n);
    var g=document.getElementById('picks');if(g&&g.getBoundingClientRect().top<0)g.scrollIntoView({behavior:still0?'auto':'smooth'});});}
  document.querySelectorAll('.card').forEach(function(k){k.addEventListener('pointermove',function(ev){var r=k.getBoundingClientRect();
    k.style.setProperty('--mx',(ev.clientX-r.left)+'px');k.style.setProperty('--my',(ev.clientY-r.top)+'px');});});
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}})},{rootMargin:'0px 0px -8% 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});}
  else{document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')});}
  try{document.querySelectorAll('.lang a').forEach(function(a){a.addEventListener('click',function(){localStorage.setItem('dn-lang',a.getAttribute('hreflang'))})})}catch(e){}
  var c=document.getElementById('sky');if(!c)return;var x=c.getContext('2d');
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches,stars=[],w,h;
  function size(){var r=c.getBoundingClientRect(),d=devicePixelRatio||1;w=r.width;h=r.height;c.width=w*d;c.height=h*d;x.setTransform(d,0,0,d,0,0);
    stars=Array.from({length:Math.round(w*h/5000)},function(){return{x:Math.random()*w,y:Math.random()*h,r:Math.random()*1.2+.2,p:Math.random()*6.28}})}
  function draw(t){x.clearRect(0,0,w,h);var nx=document.documentElement.dir==='rtl'?w*.16:w*.84,ny=h*.42;
    var g=x.createRadialGradient(nx,ny,0,nx,ny,Math.min(w,h)*.55);g.addColorStop(0,'rgba(230,185,91,.35)');g.addColorStop(.35,'rgba(230,185,91,.08)');g.addColorStop(1,'rgba(230,185,91,0)');
    x.fillStyle=g;x.fillRect(0,0,w,h);stars.forEach(function(s){x.fillStyle='rgba(238,240,248,'+(.35+.45*Math.sin(s.p+(t||0)/1400))+')';x.beginPath();x.arc(s.x,s.y,s.r,0,6.28);x.fill()});
    if(!still)requestAnimationFrame(draw)}
  size();addEventListener('resize',size);draw(0);
})();

(function(){
  var LG=document.documentElement.lang||'ar',ar=LG==='ar';
  var NOVA_FR={fab:'Demander à Nova',title:'Nova, votre assistant intelligent',sub:'Il cherche, compare et vous conseille',hi:'Bonjour 👋 Je suis Nova. Je cherche sur AliExpress et compare les produits à leur prix actuel : lecteurs de codes-barres, disques, accessoires de téléphone, matériel pour enseigner et voyager… Dites-moi ce dont vous avez besoin et votre budget.',ph:'Écrivez votre question…',send:'Envoyer',chips:['Compare les meilleurs SSD portables','Lecteur de codes-barres sans fil pour une petite boutique','De bons écouteurs pour les cours en ligne','Chargeur rapide et batterie externe pour voyager'],err:'Pas de réponse pour le moment. Réessayez dans un instant.',rate:'Limite de questions atteinte pour le moment. Réessayez dans quelques minutes.',fine:"L'assistant peut se tromper. Le prix final est sur AliExpress."};
  var T=LG==='fr'?NOVA_FR:ar?{fab:'اسأل نوفا',title:'نوفا، مساعدك الذكي',sub:'يبحث، يقارن ويقترح لك الأنسب',hi:'أهلاً 👋 أنا نوفا. أبحث لك في علي إكسبريس وأقارن بين المنتجات بأسعارها الحالية: قارئ باركود، أقراص صلبة، لواحق الهاتف، أدوات التعليم والسفر… أخبرني ماذا تحتاج وميزانيتك.',ph:'اكتب سؤالك…',send:'إرسال',chips:['قارن لي بين أفضل أقراص SSD المحمولة','قارئ باركود لاسلكي لمحل صغير','سماعة جيدة للحصص عن بعد','شاحن سريع وبطارية للسفر'],err:'تعذّر الرد الآن. جرّب بعد قليل.',rate:'وصلت إلى الحد المؤقت للأسئلة، جرّب بعد دقائق.',fine:'قد يخطئ المساعد. السعر النهائي على علي إكسبريس.'}
          :{fab:'Ask Nova',title:'Nova, your smart assistant',sub:'Searches, compares and suggests',hi:'Hi 👋 I am Nova. I search AliExpress and compare products at their current prices: barcode scanners, drives, phone accessories, teaching and travel gear… Tell me what you need and your budget.',ph:'Type your question…',send:'Send',chips:['Compare the best portable SSDs','Wireless barcode scanner for a small shop','Good earbuds for online classes','Fast charger and power bank for travel'],err:'No reply right now. Please try again shortly.',rate:'Question limit reached for now. Try again in a few minutes.',fine:'The assistant can make mistakes. Final price is on AliExpress.'};
  var hist=[];try{hist=JSON.parse(sessionStorage.getItem('nova')||'[]')}catch(e){}
  var star='<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 1 L19 13 L31 16 L19 19 L16 31 L13 19 L1 16 L13 13 Z" fill="#E6B95B"/></svg>';
  var fab=document.createElement('button');fab.className='nova-fab';fab.type='button';fab.innerHTML=star+'<span>'+T.fab+'</span>';fab.setAttribute('aria-expanded','false');
  document.body.appendChild(fab);
  var box=null,log,inp,busy=false;
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function inl(s){s=esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
    return s.replace(/(https?:\/\/[^\s)<]+|\/(?:ar|en|fr)\/(?:p\/[a-z0-9-]+\/|deals\/))/g,function(u){var ext=u.indexOf('http')===0;return '<a href="'+u+'"'+(ext?' target="_blank" rel="sponsored nofollow noopener"':'')+'>'+(ext?(ar?'عرض المنتج ↗':LG==='fr'?'Voir le produit ↗':'View product ↗'):(ar?'افتح الصفحة':LG==='fr'?'Ouvrir la page':'Open page'))+'</a>'});}
  function fmt(s){var L=s.split('\n'),o='',i=0;
    while(i<L.length){var l=L[i].trim();
      if(/^\|.*\|$/.test(l)){var rows=[];while(i<L.length&&/^\|.*\|$/.test(L[i].trim())){rows.push(L[i].trim());i++;}
        rows=rows.filter(function(r){return !/^\|[\s:\-|]+\|$/.test(r)});
        o+='<div class="tbl"><table>'+rows.map(function(r,ri){var c=r.slice(1,-1).split('|');return '<tr>'+c.map(function(x){return ri?'<td>'+inl(x.trim())+'</td>':'<th>'+inl(x.trim())+'</th>'}).join('')+'</tr>'}).join('')+'</table></div>';continue;}
      if(/^[-•*]\s+/.test(l)){o+='<ul>';while(i<L.length&&/^[-•*]\s+/.test(L[i].trim())){o+='<li>'+inl(L[i].trim().replace(/^[-•*]\s+/,''))+'</li>';i++;}o+='</ul>';continue;}
      if(/^#{1,4}\s/.test(l)){o+='<p><b>'+inl(l.replace(/^#+\s/,''))+'</b></p>';i++;continue;}
      if(l)o+='<p>'+inl(l)+'</p>';i++;}
    return o;}
  function add(role,text,cls){var d=document.createElement('div');d.className='m '+(role==='user'?'u':'a')+(cls?' '+cls:'');d.innerHTML=role==='user'?esc(text):fmt(text);log.appendChild(d);log.scrollTop=log.scrollHeight;return d;}
  function save(){try{sessionStorage.setItem('nova',JSON.stringify(hist.slice(-12)))}catch(e){}}
  function send(q){q=(q||'').trim();if(!q||busy)return;busy=true;inp.value='';add('user',q);hist.push({role:'user',content:q});save();
    var t=add('assistant','…','typing');
    fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lang:LG,messages:hist})})
      .then(function(r){return r.json().then(function(j){return{s:r.status,j:j}})})
      .then(function(x){t.remove();if(x.j.reply){add('assistant',x.j.reply);hist.push({role:'assistant',content:x.j.reply});save();}else add('assistant',x.s===429?T.rate:T.err);})
      .catch(function(){t.remove();add('assistant',T.err);}).then(function(){busy=false;inp.focus();});}
  function open(){
    if(box){box.hidden=!box.hidden;fab.setAttribute('aria-expanded',String(!box.hidden));if(!box.hidden)inp.focus();return;}
    box=document.createElement('section');box.className='nova';box.setAttribute('aria-label',T.title);
    box.innerHTML='<header>'+star.replace('<svg','<svg width="26" height="26"')+'<div><b>'+T.title+'</b><small>'+T.sub+'</small></div><button type="button" aria-label="close">×</button></header><div class="log" aria-live="polite"></div><div class="chips"></div><form><input id="nova-q" maxlength="600" autocomplete="off" placeholder="'+T.ph+'"><button type="submit">'+T.send+'</button></form><div class="fine">'+T.fine+'</div>';
    document.body.appendChild(box);log=box.querySelector('.log');inp=box.querySelector('input');
    add('assistant',T.hi);hist.forEach(function(m){add(m.role,m.content)});
    var ch=box.querySelector('.chips');if(!hist.length)T.chips.forEach(function(c){var b=document.createElement('button');b.type='button';b.textContent=c;b.onclick=function(){ch.remove();send(c)};ch.appendChild(b)});
    box.querySelector('header button').onclick=function(){box.hidden=true;fab.setAttribute('aria-expanded','false')};
    box.querySelector('form').onsubmit=function(ev){ev.preventDefault();var c=box.querySelector('.chips');if(c)c.remove();send(inp.value)};
    fab.setAttribute('aria-expanded','true');inp.focus();}
  fab.addEventListener('click',open);
})();

/* 3D tilt + glare + glowing rim for product and category cards */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce)return;
  var SEL='.card,.cc', MAX=9;
  function prep(el){if(el._t)return;el._t=1;el.classList.add('tilt');
    var g=document.createElement('span');g.className='glare';g.setAttribute('aria-hidden','true');el.appendChild(g);
    var r=document.createElement('span');r.className='rim';r.setAttribute('aria-hidden','true');el.appendChild(r);}
  function move(el,x,y){var b=el.getBoundingClientRect(),px=(x-b.left)/b.width,py=(y-b.top)/b.height;
    if(px<0||px>1||py<0||py>1)return;
    el.style.setProperty('--ry',((px-.5)*2*MAX).toFixed(2)+'deg');
    el.style.setProperty('--rx',((.5-py)*2*MAX).toFixed(2)+'deg');
    el.style.setProperty('--gx',(px*100).toFixed(1)+'%');el.style.setProperty('--gy',(py*100).toFixed(1)+'%');
    el.style.setProperty('--mx',(x-b.left)+'px');el.style.setProperty('--my',(y-b.top)+'px');}
  function on(el){prep(el);el.classList.remove('enter');el.classList.add('tilting');}
  function off(el){el.classList.remove('tilting');el.style.setProperty('--rx','0deg');el.style.setProperty('--ry','0deg');}
  var cur=null;
  document.addEventListener('pointerover',function(ev){var el=ev.target.closest&&ev.target.closest(SEL);if(!el||el===cur)return;if(cur)off(cur);cur=el;on(el);},{passive:true});
  document.addEventListener('pointermove',function(ev){if(cur)move(cur,ev.clientX,ev.clientY);},{passive:true});
  document.addEventListener('pointerout',function(ev){if(!cur)return;var to=ev.relatedTarget;if(to&&cur.contains(to))return;off(cur);cur=null;},{passive:true});
  document.addEventListener('touchend',function(){if(cur){off(cur);cur=null;}},{passive:true});
  document.addEventListener('animationend',function(ev){var t=ev.target;if(t.classList&&t.classList.contains('enter')&&t.matches(SEL))t.classList.remove('enter');});
  function all(){document.querySelectorAll(SEL).forEach(prep);}
  all(); if('MutationObserver' in window){new MutationObserver(function(){all()}).observe(document.body,{childList:true,subtree:true});}
})();

(function(){
  var tb=document.getElementById('topbar'),mega=document.getElementById('mega'),mb=document.querySelector('.mg-btn'),dd=document.querySelector('.tgdd'),tp=dd&&dd.querySelector('.tg-pill'),tm=dd&&dd.querySelector('.tgmenu');
  var veil=document.createElement('div');veil.className='veil';veil.hidden=true;document.body.appendChild(veil);
  function onS(){if(tb)tb.classList.toggle('stuck',scrollY>40)}onS();addEventListener('scroll',onS,{passive:true});
  function closeAll(){if(mega){mega.hidden=true;if(mb)mb.setAttribute('aria-expanded','false');}if(tm){tm.hidden=true;tp.setAttribute('aria-expanded','false');}document.body.classList.remove('sheet-mega','sheet-tg');veil.hidden=true;}
  function openMega(sheet){var o=mega.hidden;closeAll();if(!o)return;mega.hidden=false;if(mb)mb.setAttribute('aria-expanded','true');if(sheet){document.body.classList.add('sheet-mega');veil.hidden=false;}if(tb)tb.classList.add('stuck');}
  function openTg(sheet){var o=tm.hidden;closeAll();if(!o)return;tm.hidden=false;tp.setAttribute('aria-expanded','true');if(sheet){document.body.classList.add('sheet-tg');veil.hidden=false;}}
  if(mb&&mega)mb.addEventListener('click',function(ev){ev.stopPropagation();openMega(false)});
  if(tp&&tm)tp.addEventListener('click',function(ev){ev.stopPropagation();openTg(false)});
  document.addEventListener('click',function(ev){if(ev.target.closest('.mega .mg-grid,.tgmenu,.bbar'))return;if((mega&&!mega.hidden)||(tm&&!tm.hidden))closeAll();});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape')closeAll()});
  if(mega)mega.addEventListener('click',function(ev){if(ev.target.closest('a'))closeAll()});
  var bs=document.querySelector('.bb-sec'),bn=document.querySelector('.bb-nova'),bt=document.querySelector('.bb-tg');
  if(bs)bs.addEventListener('click',function(ev){ev.stopPropagation();openMega(true)});
  if(bt)bt.addEventListener('click',function(ev){ev.stopPropagation();openTg(true)});
  if(bn)bn.addEventListener('click',function(){closeAll();var f=document.querySelector('.nova-fab');if(f)f.click()});
  veil.addEventListener('click',closeAll);
  document.querySelectorAll('.backbtn').forEach(function(b){b.addEventListener('click',function(){
    var same=document.referrer&&document.referrer.indexOf(location.origin)===0;
    if(same&&history.length>1)history.back();else location.href=b.dataset.home;});});
})();

/* ---------- v10: welcome, most wanted, image search ---------- */
(function(){
  var LG=document.documentElement.lang||'ar';
  function $(id){return document.getElementById(id)}
  function open(o){if(!o)return;o.hidden=false;document.body.classList.add('ovl-on');requestAnimationFrame(function(){o.classList.add('in')});}
  function close(o){if(!o)return;o.classList.remove('in');document.body.classList.remove('ovl-on');setTimeout(function(){o.hidden=true},220);}
  document.querySelectorAll('.ovl').forEach(function(o){
    o.addEventListener('click',function(ev){if(ev.target===o||ev.target.closest('[data-close]'))close(o)});
  });
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape')document.querySelectorAll('.ovl.in').forEach(close)});

  /* welcome: first visit (with a language offer when the phone speaks another of our languages);
     returning visitors (6h+ later) get a small "welcome back" note instead */
  var W=$('welcome');
  try{
    var seen=localStorage.getItem('dn-wel'), last=+localStorage.getItem('dn-last')||0, now=Date.now();
    var nav=(navigator.language||'').slice(0,2), want=(nav==='ar'||nav==='fr')?nav:'en';
    if(W && !seen && !/[?&]q=/.test(location.search)){
      if(want!==LG && !localStorage.getItem('dn-lang')){
        var LT={ar:['تفضّل الموقع بالعربية؟','العربية'],fr:['Vous préférez le site en français ?','Français'],en:['Prefer the site in English?','English']}[want];
        var wl=$('wl-lang'), a=document.createElement('a');
        a.href=location.pathname.replace(/^\/(ar|en|fr)\//,'/'+want+'/')+location.search; a.textContent='🌐 '+LT[1]; a.lang=want;
        a.addEventListener('click',function(){try{localStorage.setItem('dn-lang',want)}catch(e){}});
        var sp=document.createElement('span'); sp.textContent=LT[0]; sp.lang=want; sp.dir=want==='ar'?'rtl':'ltr'; a.dir=sp.dir; wl.appendChild(sp); wl.appendChild(a); wl.hidden=false;
      }
      setTimeout(function(){open(W)},1400); localStorage.setItem('dn-wel','1');
    } else if(seen && last && now-last>6*36e5){
      var B=$('wb');
      if(B){ setTimeout(function(){B.hidden=false;requestAnimationFrame(function(){B.classList.add('in')})},1600);
        var hide=function(){B.classList.remove('in');setTimeout(function(){B.hidden=true},300)};
        B.querySelector('.wb-x').addEventListener('click',hide); setTimeout(hide,12000); }
    }
    localStorage.setItem('dn-last',String(now));
  }catch(e){}

  /* most wanted */
  var grid=$('hotGrid'), tpl=$('hotTpl'), data=[];
  function fmt(n){n=+n||0;return n>=1000?(n/1000).toFixed(n>=10000?0:1).replace('.0','')+'k':String(n)}
  function draw(by){
    var items=data.slice();
    if(by==='rate')items.sort(function(a,b){return (parseFloat(b.rating)||0)-(parseFloat(a.rating)||0)||(+b.sold-+a.sold)});
    else if(by==='price')items.sort(function(a,b){return (+a.price)-(+b.price)});
    else items.sort(function(a,b){return (+b.sold)-(+a.sold)});
    var maxSold=Math.max.apply(null,data.map(function(p){return +p.sold||0}));
    var maxRate=Math.max.apply(null,data.map(function(p){return parseFloat(p.rating)||0}));
    grid.innerHTML='';
    items.slice(0,12).forEach(function(p,i){
      var n=tpl.content.firstElementChild.cloneNode(true), r=parseFloat(p.rating)||0;
      n.querySelector('.hot-rank').textContent='#'+(i+1);
      n.querySelectorAll('a').forEach(function(a){a.href=p.link});
      n.querySelector('img').src=p.img;
      n.querySelector('h3').textContent=p.title;
      n.querySelector('.priceRow b').textContent='$'+p.price;
      var s=n.querySelector('.priceRow s'); if(p.orig&&+p.orig>+p.price*1.05&&+p.orig<+p.price*2.5)s.textContent='$'+p.orig; else s.remove();
      n.querySelector('.m-sold').textContent=fmt(p.sold);
      n.querySelector('.m-rate').textContent=r?r.toFixed(1).replace('.0','')+'%':'—';
      var keep=(+p.sold===maxSold||+p.sold>=5000)?'best':(r>=maxRate-0.2&&r>=97?'top':'hot');
      n.querySelectorAll('[data-b]').forEach(function(b){if(b.getAttribute('data-b')!==keep)b.remove()});
      n.style.animationDelay=(i*35)+'ms';
      grid.appendChild(n);
    });
  }
  if(grid&&tpl){
    fetch('/api/trending/?lang='+LG).then(function(r){return r.json()}).then(function(j){
      data=(j&&j.items)||[]; if(!data.length)throw 0; draw('sold');
    }).catch(function(){var s=$('hot');if(s)s.hidden=true;});
    var sb=$('hotSort');
    if(sb)sb.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b||!data.length)return;
      sb.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});draw(b.getAttribute('data-s'));});
  }

  /* image search (on-device MobileNet, nothing is uploaded) */
  var I=$('imgs'); if(!I)return;
  var MODEL='https://storage.googleapis.com/tfjs-models/tfjs/mobilenet_v1_0.50_224/model.json';
  var TF='https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.22.0/dist/tf.min.js';
  var M={ /* ImageNet label -> [search keywords, Arabic, French] */
    'cellular telephone':['smartphone','هاتف ذكي','smartphone'],'iPod':['wireless earbuds','سماعات لاسلكية','écouteurs sans fil'],
    'computer keyboard':['wireless keyboard','لوحة مفاتيح','clavier sans fil'],'typewriter keyboard':['mechanical keyboard','لوحة مفاتيح ميكانيكية','clavier mécanique'],
    'space bar':['wireless keyboard','لوحة مفاتيح','clavier sans fil'],'mouse':['wireless mouse','فأرة لاسلكية','souris sans fil'],
    'laptop':['laptop stand','حامل لابتوب','support ordinateur portable'],'notebook':['laptop stand','حامل لابتوب','support ordinateur portable'],
    'monitor':['portable monitor','شاشة محمولة','écran portable'],'screen':['portable monitor','شاشة','écran'],'desktop computer':['mini PC','حاسوب مكتبي صغير','mini PC'],
    'television':['smart TV box','جهاز تلفاز ذكي','box TV'],'remote control':['remote control','جهاز تحكم','télécommande'],
    'joystick':['game controller','يد تحكم','manette de jeu'],'loudspeaker':['bluetooth speaker','مكبر صوت','enceinte bluetooth'],
    'microphone':['wireless microphone','ميكروفون','micro sans fil'],'digital watch':['smart watch','ساعة ذكية','montre connectée'],
    'analog clock':['smart watch','ساعة','montre'],'stopwatch':['smart watch','ساعة','montre'],'reflex camera':['action camera','كاميرا','caméra'],
    'Polaroid camera':['instant camera','كاميرا فورية','appareil photo instantané'],'projector':['mini projector','بروجكتور داتاشو','vidéoprojecteur'],
    'printer':['thermal printer','طابعة','imprimante'],'hard disc':['portable SSD','قرص صلب','disque dur'],'modem':['wifi router','راوتر واي فاي','routeur wifi'],
    'electric fan':['portable fan','مروحة','ventilateur'],'hair drier':['hair dryer','مجفف شعر','sèche-cheveux'],'vacuum':['cordless vacuum cleaner','مكنسة كهربائية','aspirateur sans fil'],
    'iron':['steam iron','مكواة','fer à repasser'],'sunglasses':['sunglasses','نظارات شمسية','lunettes de soleil'],'backpack':['laptop backpack','حقيبة ظهر','sac à dos'],
    'wallet':['RFID wallet','محفظة','portefeuille'],'purse':['wallet','محفظة','porte-monnaie'],'running shoe':['running shoes','حذاء رياضي','chaussures de course'],
    'binoculars':['monocular telescope','منظار','monoculaire'],'flashlight':['LED flashlight','مصباح يدوي','lampe torche'],'torch':['LED flashlight','مصباح يدوي','lampe torche'],
    'table lamp':['LED desk lamp','مصباح مكتب','lampe de bureau'],'lampshade':['LED lamp','مصباح','lampe'],'spotlight':['LED light','إضاءة LED','lumière LED'],
    'power drill':['cordless drill','مثقاب','perceuse sans fil'],'screwdriver':['electric screwdriver set','مفك براغي','tournevis'],
    'scale':['digital scale','ميزان رقمي','balance numérique'],'water bottle':['smart water bottle','قارورة ماء','gourde'],'vacuum flask':['thermos bottle','ترمس','thermos'],
    'coffeemaker':['coffee maker','آلة قهوة','cafetière'],'espresso maker':['portable espresso maker','آلة إسبريسو','machine espresso'],
    'car mirror':['dash cam','كاميرا السيارة','dashcam'],'sports car':['car accessories','إكسسوارات السيارة','accessoires voiture'],
    'tripod':['phone tripod','حامل ثلاثي','trépied'],'lens cap':['camera lens','عدسة كاميرا','objectif'],'radio':['bluetooth radio speaker','راديو','radio'],
    'CD player':['bluetooth receiver','جهاز صوت','récepteur bluetooth'],'cassette player':['bluetooth speaker','جهاز صوت','enceinte'],
    'hand-held computer':['tablet','جهاز لوحي','tablette'],'web site':['tablet','شاشة','tablette'],'padlock':['smart lock','قفل ذكي','cadenas connecté'],
    'combination lock':['smart lock','قفل ذكي','cadenas connecté'],'safe':['smart safe','خزنة','coffre-fort'],'ballpoint':['smart pen','قلم','stylo'],
    'fountain pen':['pen','قلم','stylo'],'pencil box':['pencil case','مقلمة','trousse'],'umbrella':['umbrella','مظلة','parapluie'],'mailbag':['travel bag','حقيبة سفر','sac de voyage'],
    'switch':['smart switch','مفتاح ذكي','interrupteur connecté'],'electric guitar':['guitar','غيتار','guitare'],'acoustic guitar':['guitar','غيتار','guitare'],
    'toaster':['toaster','محمصة خبز','grille-pain'],'microwave':['microwave','ميكروويف','micro-ondes'],'mug':['smart mug','كوب','tasse'],
    'refrigerator':['mini fridge','ثلاجة صغيرة','mini frigo'],'washer':['portable washing machine','غسالة','lave-linge'],'oscilloscope':['multimeter','جهاز قياس','multimètre'],
    'barbell':['fitness equipment','أدوات رياضة','fitness'],'dumbbell':['dumbbell','دمبل','haltère'],'syringe':['','',''],'band aid':['','','']
  };
  var labels=null, model=null, loading=null;
  function st(id){var s=$('imgs-s-'+id);$('imgs-st').textContent=s?s.textContent:'';}
  function script(src){return new Promise(function(ok,ko){var s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=ko;document.head.appendChild(s);})}
  function ready(){
    if(!loading)loading=(window.tf?Promise.resolve():script(TF)).then(function(){
      return Promise.all([tf.loadLayersModel(MODEL),fetch('/img/labels.json').then(function(r){return r.json()})]);
    }).then(function(r){model=r[0];labels=r[1];});
    return loading;
  }
  function go(q){q=String(q||'').trim();if(q.length<2)return;location.href='/'+LG+'/deals/?q='+encodeURIComponent(q);}
  function classify(img){
    return tf.tidy(function(){
      var t=tf.browser.fromPixels(img).resizeBilinear([224,224]).toFloat().div(127.5).sub(1).expandDims(0);
      return model.predict(t).dataSync();
    });
  }
  function chips(out){
    var g=$('imgs-guess'); g.innerHTML='';
    if(!out.length){st('fail');$('imgs-q').focus();return;}
    st('done'); $('imgs-q').value=out[0].t;
    out.forEach(function(o,i){var b=document.createElement('button');b.type='button';b.className='imgs-chip'+(i===0?' on':'');
      b.innerHTML='<b></b>'+(o.p?'<small></small>':'');b.querySelector('b').textContent=o.t;if(o.p)b.querySelector('small').textContent=Math.round(o.p*100)+'%';
      b.onclick=function(){go(o.q)};g.appendChild(b);});
  }
  function shrink(img){ /* max 640px JPEG, enough to recognise a product */
    var k=Math.min(1,640/Math.max(img.naturalWidth,img.naturalHeight)),c=document.createElement('canvas');
    c.width=Math.round(img.naturalWidth*k);c.height=Math.round(img.naturalHeight*k);
    c.getContext('2d').drawImage(img,0,0,c.width,c.height);return c.toDataURL('image/jpeg',0.82);
  }
  function onDevice(img){
    st(model?'think':'load');
    return ready().then(function(){st('think');return new Promise(function(ok){setTimeout(ok,30)})}).then(function(){
      var p=classify(img), idx=Array.prototype.slice.call(p).map(function(v,i){return [v,i]}).sort(function(a,b){return b[0]-a[0]}).slice(0,8);
      var seen={}, mapped=[], raw=[];
      idx.forEach(function(x){
        var lab=labels[x[1]]||'', first=lab.split(',')[0].trim();
        var key=Object.keys(M).find(function(k){return lab.indexOf(k)===0||first===k});
        if(key){var m=M[key];if(!m[0]||seen[m[0]])return;seen[m[0]]=1;mapped.push({q:m[0],t:LG==='ar'?m[1]:LG==='fr'?m[2]:m[0],p:x[0]});}
        else if(x[0]>0.25&&LG==='en'){raw.push({q:first,t:first,p:x[0]});}
      });
      chips(mapped.concat(raw).slice(0,4));
    });
  }
  function handle(file){
    if(!file)return;
    var url=URL.createObjectURL(file), img=$('imgs-prev');
    $('imgs-stage').hidden=false; $('imgs-guess').innerHTML=''; img.src=url; st('think');
    new Promise(function(ok){if(img.complete&&img.naturalWidth)ok();else img.onload=ok;}).then(function(){
      return fetch('/api/vision/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lang:LG,img:shrink(img)})})
        .then(function(r){if(r.status!==200)throw 0;return r.json()})
        .then(function(j){
          if(!j.ok){chips([]);return;}
          chips(j.items.map(function(x){return {q:x.q,t:x.name||x.q}}));
        })
        .catch(function(){return onDevice(img)});
    }).catch(function(){st('fail');$('imgs-q').focus();});
  }
  ['imgs-cam','imgs-file'].forEach(function(id){var x=$(id);if(x)x.addEventListener('change',function(){handle(x.files&&x.files[0]);x.value='';})});
  $('imgs-form').addEventListener('submit',function(ev){ev.preventDefault();var v=$('imgs-q').value;
    var on=document.querySelector('.imgs-chip.on b'); if(on&&on.textContent===v){var c=document.querySelector('.imgs-chip.on');c.click();return;} go(v);});
  document.addEventListener('click',function(ev){var b=ev.target.closest('[data-imgs]');if(!b)return;ev.preventDefault();
    $('imgs-stage').hidden=true;$('imgs-q').value='';open(I);ready().catch(function(){});});
})();

/* ---------- promo engine ---------- */
(function(){
  var box=document.getElementById('promo'); if(!box)return;
  var LG=document.documentElement.lang||'ar';
  var tz=''; try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
  var GCC=/Riyadh|Dubai|Kuwait|Qatar|Bahrain|Muscat/, FR=/Europe\/Paris/,
      GLOBAL=/Algiers|Casablanca|El_Aaiun|Cairo|Baghdad|Beirut|Tripoli|Khartoum|Nouakchott|Damascus|Aden|Mogadishu|Djibouti/;
  var OUT=/^(Europe|America|Australia|Pacific|Asia\/(Tokyo|Seoul|Jerusalem|Tel_Aviv|Tunis|Amman|Karachi|Kolkata|Calcutta|Dhaka|Manila|Bangkok|Singapore|Kuala_Lumpur|Ho_Chi_Minh|Hong_Kong|Taipei|Kathmandu|Colombo)|Africa\/(Tunis|Dakar|Abidjan|Kampala|Kigali|Lusaka|Maputo|Luanda|Dar_es_Salaam))/;
  var reg=GCC.test(tz)?'gcc':FR.test(tz)?'fr':GLOBAL.test(tz)?'global':OUT.test(tz)?(LG==='fr'?'fr':null):'global';
  fetch('/promos.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(P){
    var now=Date.now(), SOON=4*864e5;
    var c=(P.campaigns||[]).filter(function(c){return now<=Date.parse(c.end)&&Date.parse(c.start)-now<=SOON})
      .sort(function(a,b){return Date.parse(a.start)-Date.parse(b.start)})[0];
    if(!c)return;
    var R=reg&&c.regions&&c.regions[reg], start=Date.parse((R&&R.start)||c.start), end=Date.parse((R&&R.end)||c.end);
    if(R&&now>end)R=null;
    if(!R){start=Date.parse(c.start);end=Date.parse(c.end);}
    var soon=now<start; if(soon){end=start;box.classList.add('pm-soon');}
    var name=(R&&R.name&&R.name[LG])||(c.name&&c.name[LG])||'', ben=soon?document.getElementById('pm-soon').textContent:((c.benefit&&c.benefit[LG])||'');
    document.getElementById('pm-name').textContent=name;
    document.getElementById('pm-ben').textContent=ben;
    var dd=document.getElementById('pm-d').textContent, sv=document.getElementById('pm-save').textContent;
    function pad(x){return (x<10?'0':'')+x}
    function tick(){var t=Math.max(0,Math.floor((end-Date.now())/1000));if(!t){if(soon){location.reload();return;}box.hidden=true;return;}
      var D=Math.floor(t/86400),H=Math.floor(t%86400/3600),M=Math.floor(t%3600/60),S=t%60;
      document.getElementById('pm-clock').innerHTML=(D?'<span><b>'+D+'</b><i>'+dd+'</i></span>':'')+'<span><b>'+pad(H)+'</b><i>:</i></span><span><b>'+pad(M)+'</b><i>:</i></span><span><b>'+pad(S)+'</b></span>';}
    tick();setInterval(tick,1000);
    if(R&&R.codes&&R.codes.length){
      var list=document.getElementById('pm-list'),tpl=document.getElementById('pm-tpl'),cur=R.cur||'$';
      function money(v){return cur==='$'||cur==='€'?cur+v:v+' '+cur}
      R.codes.slice(0,6).forEach(function(k){
        var n=tpl.content.firstElementChild.cloneNode(true);
        n.querySelector('.pm-c').textContent=k[0];
        n.querySelector('.pm-off').textContent=sv+' '+money(k[2]);
        n.querySelector('.pm-min').textContent=money(k[1]);
        n.addEventListener('click',function(){
          var done=function(){n.classList.add('ok');setTimeout(function(){n.classList.remove('ok')},1600)};
          if(navigator.clipboard)navigator.clipboard.writeText(k[0]).then(done,done);else done();
        });
        list.appendChild(n);
      });
      document.getElementById('pm-codes').hidden=false;
    }
    box.hidden=false;
  }).catch(function(){});
})();

/* ---------- v11: smart devices band + device advisor ---------- */
(function(){
  var band=document.getElementById('devices'); if(!band)return;
  var LG=document.documentElement.lang||'en', LGA=LG==='ar'?'ar':LG==='fr'?'fr':'en';
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function tx(c){var n=document.querySelector('#dvTxt .t-'+c);return n?n.textContent:''}
  /* live "from $X" + thumbnails, loaded only when the band scrolls into view */
  var loaded=false;
  function loadTiles(){if(loaded)return;loaded=true;
    band.querySelectorAll('.dv-tile').forEach(function(t,i){
      setTimeout(function(){
        fetch('/api/products?niche='+t.dataset.n+'&lang='+LGA).then(function(r){return r.json()}).then(function(j){
          var it=(j&&j.items)||[]; if(!it.length)return;
          var min=Math.min.apply(null,it.map(function(p){return +p.price||1e9}));
          if(min<1e9){t.querySelector('.dv-from b').textContent='$'+(Math.round(min*100)/100);t.querySelector('.dv-from').hidden=false;}
          t.querySelector('.dv-th').innerHTML=it.slice(0,3).map(function(p){return '<img src="'+esc(p.img)+'_120x120.jpg" alt="" loading="lazy" width="44" height="44" onerror="this.onerror=null;this.src=\''+esc(p.img)+'\'">'}).join('');
          t.classList.add('live');
        }).catch(function(){});
      },i*120);
    });}
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){loadTiles();io.disconnect();}})},{rootMargin:'300px'});io.observe(band);}else loadTiles();

  /* advisor */
  var adv=document.getElementById('dvAdv'), res=document.getElementById('dvRes'), grid=document.getElementById('dvGrid'), st=document.getElementById('dvSt'), all=document.getElementById('dvAll');
  var S={d:null,kw:null,kind:null,min:0,max:0};
  function steps(n){adv.querySelectorAll('.dv-steps li').forEach(function(li,i){li.classList.toggle('on',i<n)});}
  function press(box,btn){box.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',String(b===btn))});}
  function show(step){adv.querySelectorAll('.dv-q').forEach(function(q){var s=+q.dataset.step;q.hidden=s>step;});
    adv.querySelectorAll('.dv-q[data-step="2"] .dv-opts,.dv-q[data-step="3"] .dv-opts').forEach(function(o){o.hidden=o.dataset.for!==S.d});
    steps(step);}
  function pickDevice(d,scroll){S.d=d;S.kw=null;res.hidden=true;
    var b=adv.querySelector('.dv-dev button[data-d="'+d+'"]');press(adv.querySelector('.dv-dev'),b);
    adv.querySelectorAll('.dv-q[data-step="2"] button,.dv-q[data-step="3"] button').forEach(function(x){x.setAttribute('aria-pressed','false')});
    show(2);
    if(scroll)adv.scrollIntoView({behavior:'smooth',block:'start'});}
  adv.querySelector('.dv-dev').addEventListener('click',function(ev){var b=ev.target.closest('button');if(b)pickDevice(b.dataset.d);});
  band.querySelectorAll('.dv-tile').forEach(function(t){t.addEventListener('click',function(){pickDevice(t.dataset.d,true)})});
  adv.querySelector('.dv-q[data-step="2"]').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;
    press(b.parentNode,b);S.kw=b.dataset.kw;S.kind=b.dataset.kind;show(3);res.hidden=true;
    var q3=adv.querySelector('.dv-q[data-step="3"]');q3.classList.remove('pop');void q3.offsetWidth;q3.classList.add('pop');});
  adv.querySelector('.dv-q[data-step="3"]').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b||!S.kw)return;
    press(b.parentNode,b);S.min=+b.dataset.min||0;S.max=+b.dataset.max||0;run();});
  document.getElementById('dvAgain').addEventListener('click',function(){S={d:null,kw:null,kind:null,min:0,max:0};res.hidden=true;
    adv.querySelectorAll('.dv-q button').forEach(function(x){x.setAttribute('aria-pressed','false')});show(1);adv.scrollIntoView({behavior:'smooth',block:'start'});});
  function card(p,i){
    var d=parseInt(String(p.discount||'0').replace(/[^0-9]/g,''))||0, sold=+p.sold||0;
    var orig=p.orig&&p.orig!==p.price?'<s>$'+esc(p.orig)+'</s>':'', off=d?'<span class="off">-'+d+'%</span>':'';
    var meta=[];if(sold)meta.push(esc(sold)+' '+esc(tx('sold')));if(p.rating)meta.push('★ '+esc(p.rating));
    return '<article class="card deal glowcard enter" style="animation-delay:'+(i*50)+'ms">'+(i===0?'<div class="bds"><span class="bd bd-best">🏆 #1</span></div>':'')
      +'<a href="'+esc(p.link)+'" target="_blank" rel="sponsored nofollow noopener"><img class="shot" src="'+esc(p.img)+'" alt="" loading="lazy" width="350" height="350"></a>'
      +'<h3>'+esc(p.title)+'</h3><div class="priceRow"><b>$'+esc(p.price)+'</b>'+orig+off+'</div><div class="meta">'+meta.join(' · ')+'</div>'
      +'<div style="margin-top:auto"><a class="go buy" href="'+esc(p.link)+'" target="_blank" rel="sponsored nofollow noopener">'+esc(tx('go'))+'</a></div></article>';}
  function run(){
    res.hidden=false; steps(3);
    res.querySelectorAll('.dv-tips').forEach(function(u){u.hidden=u.dataset.for!==S.d});
    all.href='/'+LG+'/deals/#'+S.kind;
    st.textContent=tx('load'); grid.innerHTML=new Array(5).join('<div class="skel"></div>');
    res.scrollIntoView({behavior:'smooth',block:'start'});
    var u='/api/products?q='+encodeURIComponent(S.kw)+'&kind='+S.kind+'&min='+S.min+'&max='+S.max+'&lang='+LGA;
    fetch(u).then(function(r){return r.json()}).then(function(j){
      var it=((j&&j.items)||[]).slice(0,8);
      if(!it.length){st.textContent=tx(j&&j.error?'fail':'none');grid.innerHTML='';return;}
      st.textContent=j.relaxed?tx('near'):tx('found');
      grid.innerHTML=it.map(card).join('');
    }).catch(function(){st.textContent=tx('fail');grid.innerHTML='';});
  }
  /* deep link: /#devices?d=tv */
  var m=location.hash.match(/^#devices-(tv|phone|tablet|laptop|printer)$/); if(m)pickDevice(m[1],true);
})();

/* rotating search hints in the hero search box */
(function(){
  var f=document.querySelector('.hsearch input'), src=document.getElementById('phRot'); if(!f||!src)return;
  var list=[].map.call(src.querySelectorAll('span'),function(s){return s.textContent}), base=f.placeholder, i=0;
  if(!list.length||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  setInterval(function(){if(document.activeElement===f||f.value)return;f.placeholder=list[i++%list.length];},2600);
  f.addEventListener('blur',function(){if(!f.value)f.placeholder=base;});
})();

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

/* ---------- v14: voice search + Nova speaks ---------- */
(function(){
  var LG=document.documentElement.lang||'ar';
  var T={ar:{mic:'ابحث بصوتك',listen:'🎙️ أستمع… تكلّم ثم اضغط للإيقاف',think:'⏳ أفهم كلامك…',fail:'لم أفهم، حاول مرة أخرى أو اكتب.',deny:'اسمح للموقع باستعمال الميكروفون لتبحث بصوتك.',rate:'محاولات كثيرة، انتظر قليلاً.',speak:'استمع للإجابة',stop:'إيقاف',novoice:'لا يوجد صوت لهذه اللغة في جهازك.'},
         fr:{mic:'Chercher à la voix',listen:'🎙️ Je vous écoute… parlez puis appuyez pour arrêter',think:'⏳ Je comprends…',fail:'Je n’ai pas compris, réessayez ou écrivez.',deny:'Autorisez le micro pour chercher à la voix.',rate:'Trop d’essais, patientez un peu.',speak:'Écouter la réponse',stop:'Arrêter',novoice:'Aucune voix pour cette langue sur votre appareil.'},
         en:{mic:'Search by voice',listen:'🎙️ Listening… speak, then tap to stop',think:'⏳ Understanding…',fail:'I did not catch that, try again or type.',deny:'Allow the microphone to search by voice.',rate:'Too many tries, wait a moment.',speak:'Listen to the answer',stop:'Stop',novoice:'No voice for this language on your device.'}}[LG]||{};
  var canRec=!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&window.MediaRecorder);
  var MIC='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
  var active=null;

  function pickType(){var c=['audio/webm;codecs=opus','audio/webm','audio/ogg;codecs=opus','audio/mp4','audio/aac'];
    for(var i=0;i<c.length;i++){try{if(MediaRecorder.isTypeSupported(c[i]))return c[i]}catch(e){}}return ''}

  function attach(form,input,onText){
    if(!canRec||!form||!input||form.querySelector('.mic-btn'))return;
    var b=document.createElement('button');b.type='button';b.className='mic-btn';b.innerHTML=MIC;b.setAttribute('aria-label',T.mic);b.title=T.mic;
    var sub=form.querySelector('button[type=submit],input[type=submit]');
    if(sub)sub.parentNode.insertBefore(b,sub);else form.appendChild(b);
    var ph=input.getAttribute('placeholder')||'';
    function say(msg,keep){input.value='';input.setAttribute('placeholder',msg);if(!keep)setTimeout(function(){input.setAttribute('placeholder',ph)},4000)}
    b.addEventListener('click',function(){
      if(active&&active.btn===b){active.stop();return}
      if(active)active.stop();
      navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
        var type=pickType(),rec,chunks=[],timer;
        try{rec=type?new MediaRecorder(stream,{mimeType:type}):new MediaRecorder(stream)}catch(e){rec=new MediaRecorder(stream)}
        function stop(){clearTimeout(timer);if(rec.state!=='inactive')rec.stop();stream.getTracks().forEach(function(t){t.stop()});b.classList.remove('rec');active=null}
        active={btn:b,stop:stop};
        rec.ondataavailable=function(ev){if(ev.data&&ev.data.size)chunks.push(ev.data)};
        rec.onstop=function(){
          var blob=new Blob(chunks,{type:(rec.mimeType||type||'audio/webm').split(';')[0]});
          if(blob.size<1500){say(T.fail);return}
          say(T.think,true);b.disabled=true;
          var fr=new FileReader();
          fr.onload=function(){
            fetch('/api/vision',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lang:LG,audio:fr.result})})
              .then(function(r){return r.json().then(function(j){return{s:r.status,j:j}})})
              .then(function(x){b.disabled=false;input.setAttribute('placeholder',ph);
                if(x.j&&x.j.ok&&x.j.text){input.value=x.j.text;onText(x.j.text)}else say(x.s===429?T.rate:T.fail)})
              .catch(function(){b.disabled=false;say(T.fail)});
          };
          fr.readAsDataURL(blob);
        };
        rec.start();b.classList.add('rec');say(T.listen,true);
        timer=setTimeout(stop,12000);
      }).catch(function(){say(T.deny)});
    });
  }

  /* search boxes: header, hero, deals, photo search */
  document.querySelectorAll('form.msearch,form.hsearch,form#sform,form.imgs-form').forEach(function(f){
    var i=f.querySelector('input[type=search],input[name=q]');
    attach(f,i,function(){if(f.requestSubmit)f.requestSubmit();else f.submit()});
  });

  /* Nova: mic in the chat box, 🔊 under each answer */
  var canSpeak='speechSynthesis' in window;
  var VL={ar:'ar',fr:'fr',en:'en'};
  function voiceFor(l){var v=speechSynthesis.getVoices()||[];for(var i=0;i<v.length;i++)if((v[i].lang||'').toLowerCase().indexOf(l)===0)return v[i];return null}
  function detect(t){return /[؀-ۿ]/.test(t)?'ar':/[àâçéèêëîïôûùüÿœ]|\b(le|la|les|des|est|pour|avec|vous)\b/i.test(t)?'fr':LG}
  function speakBtn(m){
    if(!canSpeak||m.querySelector('.say-btn')||m.classList.contains('typing'))return;
    var b=document.createElement('button');b.type='button';b.className='say-btn';b.textContent='🔊 '+T.speak;
    b.addEventListener('click',function(){
      if(speechSynthesis.speaking){speechSynthesis.cancel();if(b.classList.contains('on')){b.classList.remove('on');b.textContent='🔊 '+T.speak;return}}
      document.querySelectorAll('.say-btn.on').forEach(function(x){x.classList.remove('on');x.textContent='🔊 '+T.speak});
      var txt=(m.innerText||'').replace(b.innerText,'').replace(/https?:\/\/\S+/g,'').replace(/[*#|]/g,' ').slice(0,1500);
      var l=detect(txt),v=voiceFor(VL[l]);
      if(!v&&l==='ar'){b.textContent=T.novoice;setTimeout(function(){b.textContent='🔊 '+T.speak},3500);return}
      var u=new SpeechSynthesisUtterance(txt);u.lang=v?v.lang:l;if(v)u.voice=v;u.rate=1;
      u.onend=u.onerror=function(){b.classList.remove('on');b.textContent='🔊 '+T.speak};
      b.classList.add('on');b.textContent='⏹ '+T.stop;speechSynthesis.speak(u);
    });
    m.appendChild(b);
  }
  if(canSpeak){try{speechSynthesis.getVoices();speechSynthesis.onvoiceschanged=function(){}}catch(e){}}
  new MutationObserver(function(){
    var box=document.querySelector('section.nova');if(!box)return;
    var f=box.querySelector('form'),i=f&&f.querySelector('input');
    if(f&&i&&!f.querySelector('.mic-btn'))attach(f,i,function(){f.dispatchEvent(new Event('submit',{cancelable:true}))});
    box.querySelectorAll('.log .m.a').forEach(function(m,idx){if(idx>0)speakBtn(m)});
  }).observe(document.body,{childList:true,subtree:true});
  window.addEventListener('pagehide',function(){if(canSpeak)speechSynthesis.cancel()});
})();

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
