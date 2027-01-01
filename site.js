
(function(){var h=location.hostname;
  if(/\.vercel\.app$/.test(h)&&h!=='donianova.vercel.app'&&window.fetch){var f=window.fetch;
    window.fetch=function(u,o){if(typeof u==='string'&&u.indexOf('/api/')===0){var q=u.slice(5).split('?');u='/api/pvproxy/?__p='+encodeURIComponent(q[0])+(q[1]?'&'+q[1]:'')}return f.call(this,u,o)}}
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
      var im=n.querySelector('img'); im.src=p.img; im.alt=p.title;
      n.querySelector('h3').textContent=p.title;
      n.querySelector('.priceRow b').textContent='$'+p.price;
      var s=n.querySelector('.priceRow s'); if(p.orig&&+p.orig>+p.price*1.05&&+p.orig<+p.price*2.5)s.textContent='$'+p.orig; else s.remove();
      n.querySelector('.m-sold').textContent=fmt(p.sold);
      n.querySelector('.m-rate').textContent=r?r.toFixed(1).replace('.0','')+'%':'—';
      var keep=(+p.sold===maxSold||+p.sold>=5000)?'best':(r>=maxRate-0.2&&r>=97?'top':'hot');
      n.querySelectorAll('[data-b]').forEach(function(b){if(b.getAttribute('data-b')!==keep)b.remove()});
      var cb=n.querySelector('.cmp-b'); if(cb&&window.dnCmpBind)window.dnCmpBind(cb,{t:p.title,i:p.img,p:p.price,r:p.rating,s:p.sold,l:p.link});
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

;(function(){var m=document.querySelector('.mg-grid.nv');if(!m)return;
var tabs=[].slice.call(m.querySelectorAll('.nv-tab')),panes=[].slice.call(m.querySelectorAll('.nv-pane'));
function show(i){tabs.forEach(function(t,j){t.setAttribute('aria-selected',j==i?'true':'false');t.tabIndex=j==i?0:-1});
panes.forEach(function(p,j){p.hidden=j!=i})}
var fine=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches,tm;
tabs.forEach(function(t,j){t.addEventListener('click',function(ev){ev.stopPropagation();show(j)});
 if(fine)t.addEventListener('mouseenter',function(){clearTimeout(tm);tm=setTimeout(function(){show(j)},90)});
 t.addEventListener('mouseleave',function(){clearTimeout(tm)});
 t.addEventListener('keydown',function(ev){var k=ev.key,n=tabs.length,d=document.dir==='rtl'?-1:1,x=null;
  if(k==='ArrowDown'||k==='ArrowRight')x=(j+(k==='ArrowRight'?d:1)+n)%n;if(k==='ArrowUp'||k==='ArrowLeft')x=(j-(k==='ArrowLeft'?d:1)+n)%n;
  if(x!==null){ev.preventDefault();show(x);tabs[x].focus()}})});
show(0);
if(location.hash&&/^#w\d+$/.test(location.hash)){var el=document.getElementById(location.hash.slice(1));if(el)el.scrollIntoView({block:'start'})}
})();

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

var DN_FRESH={"key": "2026-12-30:gamepad-buying-guide", "g": [{"slug": "gamepad-buying-guide", "ar": "كيف تختار يد تحكم للألعاب؟", "en": "How to choose a game controller", "fr": "Comment choisir une manette de jeu"}]};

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

/* house ads: read-aloud button */
(function(){
var L=(document.documentElement.lang||'ar'),SP={ar:'ar-DZ',en:'en-US',fr:'fr-FR'}[L]||'ar';
function say(t,btn){if(!('speechSynthesis' in window)||!t)return;var s=speechSynthesis;if(s.speaking){s.cancel();if(btn)btn.classList.remove('on');return}
 var u=new SpeechSynthesisUtterance(t);u.lang=SP;var v=s.getVoices().filter(function(x){return x.lang&&x.lang.slice(0,2)===L})[0];if(v)u.voice=v;
 u.onend=u.onerror=function(){if(btn)btn.classList.remove('on')};if(btn)btn.classList.add('on');s.speak(u)}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.hl-say');if(!b)return;var el=document.querySelector(b.getAttribute('data-say'));
 if(!el)return;var t=[].map.call(el.querySelectorAll('h2,.hl-p,.hl-card b,.hl-card small'),function(n){return n.textContent}).join('. ');say(t,b)});
})();

/* ---------- home v2: compare tray (max 3) ---------- */
(function(){
  var bar=document.getElementById('cmpBar'); if(!bar)return;
  var dlg=document.getElementById('cmpDlg'), tbl=document.getElementById('cmpTbl'), KEY='dn-cmp';
  function t(k){var n=document.querySelector('#cmpTxt .t-'+k);return n?n.textContent:''}
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function load(){try{return JSON.parse(sessionStorage.getItem(KEY)||'[]')}catch(e){return []}}
  function save(a){try{sessionStorage.setItem(KEY,JSON.stringify(a))}catch(e){}}
  var list=load();
  function sync(){
    document.querySelectorAll('.cmp-b').forEach(function(b){var p=b._p;b.setAttribute('aria-pressed',String(!!p&&list.some(function(x){return x.l===p.l})));});
    document.getElementById('cmpN').textContent=list.length;
    document.getElementById('cmpTh').innerHTML=list.map(function(p){return '<img src="'+esc(p.i)+'" alt="" width="36" height="36">'}).join('');
    bar.hidden=!list.length; document.body.classList.toggle('has-cmp',!!list.length);
  }
  window.dnCmpBind=function(btn,p){btn._p=p;sync();};
  document.addEventListener('click',function(ev){
    var b=ev.target.closest('.cmp-b'); if(!b||!b._p)return;
    var p=b._p, i=-1; list.forEach(function(x,j){if(x.l===p.l)i=j});
    if(i>=0)list.splice(i,1);
    else{ if(list.length>=3){b.classList.remove('shake');void b.offsetWidth;b.classList.add('shake');b.title=t('full');return;} list.push(p); }
    save(list); sync();
  });
  function num(v){return parseFloat(String(v||'').replace(/[^0-9.]/g,''))||0}
  function draw(){
    if(list.length<2){tbl.innerHTML='<p class="cmp-one">'+esc(t('one'))+'</p>';return;}
    var pr=list.map(function(p){return num(p.p)}), ra=list.map(function(p){return num(p.r)}), so=list.map(function(p){return +p.s||0});
    function one(a,v){return a.filter(function(x){return x===v}).length===1?a.indexOf(v):-1}
    var iP=one(pr,Math.min.apply(null,pr)), iR=one(ra,Math.max.apply(null,ra)), iS=one(so,Math.max.apply(null,so));
    var cols=list.map(function(p,i){
      return '<div class="cmp-col"><button type="button" class="cmp-rm" data-i="'+i+'" aria-label="'+esc(t('rm'))+'">×</button><img src="'+esc(p.i)+'" alt="'+esc(p.t)+'" width="120" height="120"><b class="cmp-t">'+esc(p.t)+'</b>'
        +'<dl><dt>'+esc(t('price'))+'</dt><dd'+(i===iP?' class="win"':'')+'>$'+esc(p.p)+(i===iP?' <em>'+esc(t('cheap'))+'</em>':'')+'</dd>'
        +'<dt>'+esc(t('rating'))+'</dt><dd'+(i===iR&&ra[i]?' class="win"':'')+'>'+(ra[i]?esc(ra[i]+'%'):'—')+(i===iR&&ra[i]?' <em>'+esc(t('top'))+'</em>':'')+'</dd>'
        +'<dt>'+esc(t('sold'))+'</dt><dd'+(i===iS&&so[i]?' class="win"':'')+'>'+so[i].toLocaleString('en-US')+(i===iS&&so[i]?' <em>'+esc(t('most'))+'</em>':'')+'</dd></dl>'
        +'<a class="go buy" href="'+esc(p.l)+'" target="_blank" rel="sponsored nofollow noopener">'+esc(t('go'))+'</a></div>';
    });
    tbl.innerHTML='<div class="cmp-cols n'+list.length+'">'+cols.join('')+'</div>';
  }
  document.getElementById('cmpOpen').addEventListener('click',function(){draw();dlg.hidden=false;document.body.classList.add('ovl-on');requestAnimationFrame(function(){dlg.classList.add('in')});var x=dlg.querySelector('[data-cmpx]');if(x)x.focus();});
  document.getElementById('cmpClear').addEventListener('click',function(){list=[];save(list);sync();});
  function close(){dlg.classList.remove('in');document.body.classList.remove('ovl-on');setTimeout(function(){dlg.hidden=true},220);}
  dlg.addEventListener('click',function(ev){
    if(ev.target===dlg||ev.target.closest('[data-cmpx]'))return close();
    var r=ev.target.closest('.cmp-rm'); if(r){list.splice(+r.dataset.i,1);save(list);sync();if(!list.length)close();else draw();}
  });
  
  sync();
})();

/* ---------- home v2: «Nova picks for you» ---------- */
(function(){
  var form=document.getElementById('npForm'); if(!form)return;
  var LG=document.documentElement.lang||'en', LGA=LG==='ar'?'ar':LG==='fr'?'fr':'en';
  var need=document.getElementById('npNeed'), bud=document.getElementById('npBud'), st=document.getElementById('npSt'),
      res=document.getElementById('npRes'), grid=document.getElementById('npGrid'), go=document.getElementById('npGo'),
      mic=document.getElementById('npMic'), sayB=document.getElementById('npSay');
  var SECS=[]; try{SECS=JSON.parse(document.getElementById('npSecs').textContent)}catch(e){}
  function t(k){var n=document.querySelector('#npTxt .t-'+k);return n?n.textContent:''}
  function fill(s,o){return s.replace(/\{(\w)\}/g,function(_,k){return o[k]!=null?o[k]:''})}
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function digits(s){return String(s).replace(/[\u0660-\u0669]/g,function(d){return d.charCodeAt(0)-1632}).replace(/[\u06F0-\u06F9]/g,function(d){return d.charCodeAt(0)-1776})}
  function norm(s){return digits(s).toLowerCase().replace(/[\u064B-\u065F\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/[éèêë]/g,'e').replace(/[àâ]/g,'a').replace(/[ùû]/g,'u').replace(/[ôö]/g,'o').replace(/[îï]/g,'i').replace(/ç/g,'c')}
  var FX=LG==='fr'?'fr-FR':'en-US';
  function money(v){return '\u2066$'+(Math.round((+v||0)*100)/100).toFixed(2).replace(/\.00$/,'')+'\u2069'}
  function n0(v){return (+v||0).toLocaleString(FX)}
  /* the budget may be spoken inside the sentence: "... under 30 dollars" / "بأقل من 30 دولار" / "moins de 30 dollars" */
  var DINAR=/(دينار|dinars?|\bda\b|dzd)/i;
  var LEAD=/(?:^|\s)(?:بأقل\s+من|أقل\s+من|اقل\s+من|تحت|حوالي|في\s+حدود|بحدود|ميزانيت[يه]|ميزانية|بـ?|under|below|less\s+than|up\s+to|max(?:imum)?|around|about|budget(?:\s+of)?|moins\s+de|jusqu'?(?:à|a)|environ|budget\s+de)\s*$/i;
  function parse(raw){
    var s=digits(raw).replace(/\s+/g,' ').trim(), b=0, dinar=false, m, pick=null;
    var re=/(\$\s*)?(\d+(?:[.,]\d+)?)\s*(\$|us\s?d|dollars?|دولار\S*|euros?|€|يورو|دينار\S*|dinars?|da\b|dzd)?/gi;
    while((m=re.exec(s))){ if(m[1]||m[3]||LEAD.test(s.slice(0,m.index)))pick={i:m.index,len:m[0].length,v:m[2],c:m[3]||''}; if(!m[0].length)re.lastIndex++; }
    if(pick){
      if(DINAR.test(pick.c))dinar=true; else b=parseFloat(pick.v.replace(',','.'));
      s=(s.slice(0,pick.i).replace(LEAD,' ')+' '+s.slice(pick.i+pick.len)).replace(/\s+/g,' ').trim();
    }
    s=s.replace(/[،,.!?؟]+$/,'').trim();
    return {q:s,b:b,dinar:dinar};
  }
  function stem(w){return w.replace(/(ات|ة|ه|ون|ين)$/,'').replace(/(es|s)$/,'')}
  function match(q){
    var words=norm(q).split(/[^a-z0-9\u0621-\u064A]+/).filter(function(w){return w.length>2}), best=null, bs=0;
    SECS.forEach(function(r){
      for(var j=1;j<r.length;j++){var nm=norm(r[j]||''), toks=nm.split(/[^a-z0-9\u0621-\u064A]+/).filter(function(w){return w.length>2}); if(!toks.length)continue;
        var hit=toks.filter(function(x){var sx=stem(x);return words.some(function(w){var sw=stem(w);return w===x||sw===sx||(sx.length>3&&sw.length>3&&(sw.indexOf(sx)===0||sx.indexOf(sw)===0))})}).length, sc=hit/toks.length;
        if(sc>bs||(sc===bs&&best&&toks.length>best.n)){bs=sc;best={k:r[0],n:toks.length};}}
    });
    return bs>=0.67?best.k:'';
  }
  function num(v){return parseFloat(String(v||'').replace(/[^0-9.]/g,''))||0}
  function facts(p){var price=+p.price||0, orig=+p.orig||price, off=orig>price?Math.round((1-price/orig)*100):0;
    return {p:price, o:orig, off:off>0&&off<60?off:0, inflated:off>=60, r:num(p.rating), s:+p.sold||0};}
  function key(p){return norm(p.title||'').replace(/[^a-z0-9\u0621-\u064A]/g,'').slice(0,34)}
  var WL=/(لاسلكي|wireless|sans\s*fil|bluetooth|بلوتوث)/i, WIRED=/(\bwired\b|سلكي|filaire)/i;
  var ACC=/(كابل شحن|كيبل شحن|مهايئ شاحن|حوض شحن|قاعدة شحن|واقي للشاشة|واقي شاشة|لاصق شاشة|زجاج مقوى|حزام بديل|سوار بديل|أحزمة بديلة|charging cable|charger cable|charging dock|charger adapter|charging cradle|screen protector|protective film|tempered glass|replacement strap|replacement band|watch strap for|watch band for|câble de charge|station de charge|protecteur d.écran|film de protection|verre trempé|bracelet de remplacement|accessoires pour|accessories for|إكسسوارات ل|اكسسوارات ل|bracelet en silicone|bracelet silicone|silicone strap|silicone band|سوار سيليكون|حزام سيليكون|(bracelet|strap|band) (pour|for) (garmin|apple watch|samsung|huawei|xiaomi|amazfit|fitbit))/i;
  function choose(items,budget,q){
    var seen={}, list=[], wl=WL.test(q||''), acc=ACC.test(q||'');
    items.forEach(function(p){var k=key(p); if(!p.link||!p.img||seen[k])return; if(wl&&WIRED.test((p.title||'').replace(/لاسلكي\S*|wireless/gi,''))&&!WL.test(p.title))return; if(!acc&&ACC.test(p.title||''))return; seen[k]=1; var f=facts(p); if(!f.p)return; list.push({p:p,f:f});});
    if(!list.length)return [];
    var minP=Math.min.apply(null,list.map(function(x){return x.f.p}));
    list.forEach(function(x){var f=x.f; x.v=(f.r||88)*0.5+Math.log10(f.s+10)*12+(minP/f.p)*25+f.off*0.1-(budget&&f.p>budget?40:0);});
    var out=[], rest=list.slice();
    function take(fn,role){if(!rest.length)return;var b=rest.reduce(function(a,c){return fn(c)>fn(a)?c:a});rest.splice(rest.indexOf(b),1);b.role=role;out.push(b);}
    take(function(x){return x.v},0);
    take(function(x){return x.f.s-(budget&&x.f.p>budget?1e9:0)},1);
    if(rest.length){var cheaper=rest.filter(function(x){return x.f.p<out[0].f.p&&x.f.r>=out[0].f.r-3});
      if(cheaper.length)take(function(x){return -x.f.p+(cheaper.indexOf(x)>=0?1e6:0)},2); else take(function(x){return x.f.r},3);}
    return out;
  }
  function drawback(x,all,budget){
    var f=x.f, P=all.map(function(y){return y.f.p}), S=all.map(function(y){return y.f.s}), R=all.map(function(y){return y.f.r});
    if(budget&&f.p>budget)return fill(t('c_over'),{d:money(f.p-budget)});
    if(!f.r)return t('c_new');
    if(all.length>1&&f.p===Math.max.apply(null,P)&&f.p>Math.min.apply(null,P)*1.15)return fill(t('c_dear'),{d:money(f.p-Math.min.apply(null,P))});
    if(all.length>1&&f.s===Math.min.apply(null,S)&&f.s<Math.max.apply(null,S)/3)return fill(t('c_few'),{s:n0(f.s)});
    if(all.length>1&&f.r===Math.min.apply(null,R)&&f.r<Math.max.apply(null,R)-1)return fill(t('c_rate'),{r:f.r+'%'});
    if(f.inflated)return t('c_orig');
    return t('c_gen');
  }
  function reason(x){var f=x.f, o={p:money(f.p),r:f.r?f.r+'%':t('norate'),s:n0(f.s)};
    return fill(t('why'+x.role),o)+(f.off?' '+fill(t('off'),{o:f.off+'%'}):'');}
  var last=[];
  function render(picks,budget,secs,relaxed){
    last=picks;
    grid.innerHTML=picks.map(function(x,i){var p=x.p,f=x.f;
      return '<article class="np-card" style="--i:'+i+'"><span class="np-role r'+x.role+'">'+esc(t('r'+x.role))+'</span>'
        +'<a class="np-img" href="'+esc(p.link)+'" target="_blank" rel="sponsored nofollow noopener" tabindex="-1"><img src="'+esc(p.img)+'" alt="'+esc(p.title)+'" width="300" height="300" loading="lazy"></a>'
        +'<h3>'+esc(p.title)+'</h3><div class="np-meta"><b>'+money(f.p)+'</b>'+(f.off?'<s>'+money(f.o)+'</s>':'')+'<span>'+(f.r?'★ '+esc(f.r+'%'):esc(t('norate')))+'</span><span>'+n0(f.s)+' '+esc(t('sold'))+'</span></div>'
        +'<p class="np-why"><i aria-hidden="true">✓</i><span><b>'+esc(t('lbl_why'))+':</b> '+esc(reason(x))+'</span></p>'
        +'<p class="np-con"><i aria-hidden="true">!</i><span><b>'+esc(t('lbl_con'))+':</b> '+esc(drawback(x,picks,budget))+'</span></p>'
        +'<div class="np-acts"><a class="go buy" href="'+esc(p.link)+'" target="_blank" rel="sponsored nofollow noopener">'+esc(t('go'))+'</a>'+document.getElementById('npCmpTpl').innerHTML+'</div></article>';
    }).join('');
    grid.querySelectorAll('.np-card').forEach(function(c,i){var p=picks[i].p,b=c.querySelector('.cmp-b');if(b&&window.dnCmpBind)window.dnCmpBind(b,{t:p.title,i:p.img,p:p.price,r:p.rating,s:p.sold,l:p.link});});
    res.hidden=false;
    st.textContent=(relaxed?t('near')+' ':'')+fill(t(picks.length>=3?'done':'done_n'),{t:secs.toFixed(1),n:picks.length});
  }
  var busy=false;
  function run(){
    if(busy)return; stopSay();
    var p=parse(need.value), budget=+bud.value||p.b||0;
    if(p.dinar&&!bud.value){st.textContent=t('dinar');bud.focus();return;}
    if(p.q.length<2){st.textContent=t('need');need.focus();return;}
    if(p.b&&!bud.value)bud.value=p.b;
    var kind=match(p.q), t0=performance.now(); busy=true; go.disabled=true; form.classList.add('busy');
    st.textContent=t('wait'); res.hidden=false; grid.innerHTML='<div class="np-sk"></div><div class="np-sk"></div><div class="np-sk"></div>';
    var u='/api/products?q='+encodeURIComponent(p.q)+(kind?'&kind='+kind:'')+(budget?'&max='+budget:'')+'&lang='+LGA;
    fetch(u).then(function(r){return r.json()}).then(function(j){
      var picks=choose((j&&j.items)||[],budget,p.q);
      if(!picks.length){grid.innerHTML='';res.hidden=true;st.textContent=t(j&&j.error?'fail':'none');return;}
      render(picks,budget,(performance.now()-t0)/1000,!!(j&&j.relaxed));
      if(matchMedia('(max-width:760px)').matches)res.scrollIntoView({behavior:'smooth',block:'start'});
    }).catch(function(){grid.innerHTML='';res.hidden=true;st.textContent=t('fail');})
      .then(function(){busy=false;go.disabled=false;form.classList.remove('busy');});
  }
  form.addEventListener('submit',function(ev){ev.preventDefault();run();});
  document.querySelectorAll('.np-chip').forEach(function(c){c.addEventListener('click',function(){need.value=c.dataset.q;bud.value=c.dataset.b;run();});});
  document.getElementById('npAgain').addEventListener('click',function(){stopSay();res.hidden=true;st.textContent='';need.value='';bud.value='';need.focus();});

  /* microphone: Web Speech API, typing stays as the fallback */
  var SR=window.SpeechRecognition||window.webkitSpeechRecognition, rec=null, on=false;
  if(!SR){mic.classList.add('off');}
  mic.addEventListener('click',function(){
    if(!SR){st.textContent=t('nomic');need.focus();return;}
    if(on&&rec){rec.stop();return;}
    stopSay(); rec=new SR(); rec.lang=LG==='ar'?'ar-DZ':LG==='fr'?'fr-FR':'en-US'; rec.interimResults=true; rec.maxAlternatives=1;
    rec.onstart=function(){on=true;mic.classList.add('on');st.textContent=t('listen_on');};
    rec.onresult=function(ev){var s='';for(var i=0;i<ev.results.length;i++)s+=ev.results[i][0].transcript;need.value=s;
      if(ev.results[ev.results.length-1].isFinal){try{rec.stop()}catch(e){}}};
    rec.onerror=function(){st.textContent=t('nomic');};
    rec.onend=function(){on=false;mic.classList.remove('on');if(need.value.trim().length>1)run();};
    try{rec.start()}catch(e){st.textContent=t('nomic');}
  });

  /* read aloud: words only, never emoji, symbols or links */
  function clean(s){return String(s).replace(/https?:\/\/\S+/g,'').replace(/\$\s*([0-9.]+)/g,'$1 '+t('cur')).replace(/[^\p{L}\p{N}\s.,:;%'\-،؛]/gu,' ').replace(/\s+/g,' ').trim()}
  function short(s){return clean(s).split(' ').slice(0,8).join(' ')}
  var speaking=false;
  function stopSay(){if(window.speechSynthesis)speechSynthesis.cancel();speaking=false;sayB.classList.remove('on');sayB.querySelector('span').textContent=t('listen');}
  sayB.addEventListener('click',function(){
    if(!window.speechSynthesis||!last.length)return;
    if(speaking)return stopSay();
    var parts=[t('say_intro')];
    last.forEach(function(x){parts.push(fill(t('say_item'),{n:t('r'+x.role),t:short(x.p.title),p:money(x.f.p)}));parts.push(reason(x));parts.push(t('lbl_con')+': '+drawback(x,last,+bud.value||0));});
    var u=new SpeechSynthesisUtterance(clean(parts.join(' ')));
    u.lang=LG==='ar'?'ar':LG==='fr'?'fr-FR':'en-US'; u.rate=1;
    var v=speechSynthesis.getVoices().filter(function(x){return x.lang&&x.lang.toLowerCase().indexOf(u.lang.slice(0,2))===0})[0]; if(v)u.voice=v;
    u.onend=stopSay; speaking=true; sayB.classList.add('on'); sayB.querySelector('span').textContent=t('stop'); speechSynthesis.speak(u);
  });
})();
