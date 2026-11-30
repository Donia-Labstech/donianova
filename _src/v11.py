# DoniaNova v11: smart devices world (Android TV, printers, tablets, phones, laptops)
# + a 3-step "device advisor" that turns use + budget into a live, filtered AliExpress search.
# All visible strings are server-rendered HTML (Arabic or English), so the FR layer translates them.
from html import escape as e

# device key -> (emoji, tone, main niche for the live "from $X" price, ar name, en name, ar hook, en hook)
DEVICES = [
 ("tv",      "📺", "violet", "tvbox",      "أجهزة Android TV", "Android TV boxes", "حوّل تلفازك العادي إلى شاشة ذكية", "Turn any TV into a smart TV"),
 ("phone",   "📱", "rose",   "smartphone", "هواتف ذكية",       "Smartphones",      "نسخ عالمية من علامات معروفة",       "Global versions from known brands"),
 ("tablet",  "📲", "teal",   "tablet",     "أجهزة لوحية",      "Tablets",          "للدراسة والأطفال والقراءة",         "For study, kids and reading"),
 ("laptop",  "💻", "blue",   "laptop",     "حواسيب محمولة",    "Laptops",          "للدراسة والعمل والألعاب",           "For study, work and gaming"),
 ("printer", "🖨️", "gold",   "inkjet",     "طابعات",           "Printers",         "وثائق وصور وملصقات من هاتفك",       "Documents, photos and labels from your phone"),
]

# device -> list of (ar label, en label, english keywords, niche rules key, deals niche)
USES = {
 "tv": [("نتفليكس والتطبيقات الرسمية","Netflix and official apps","android tv box netflix 4K","tvbox"),
        ("مشاهدة يومية وتطبيقات","Everyday TV and apps","android tv box 4K wifi 6","tvbox"),
        ("صغير يدخل في منفذ HDMI","Small HDMI stick","android tv stick 4K","tvstick"),
        ("جهاز تحكم صوتي / ماوس هوائي","Voice remote / air mouse","air mouse voice remote control","airmouse")],
 "phone": [("استعمال يومي بأفضل قيمة","Everyday use, best value","smartphone global version","smartphone"),
           ("بطارية كبيرة","Big battery","smartphone global version 6000mAh","smartphone"),
           ("الألعاب","Gaming","gaming smartphone global version","smartphone"),
           ("متين لمواقع العمل","Rugged, for work sites","rugged smartphone","rugged")],
 "tablet": [("للأطفال","For kids","kids tablet 8 inch","kidstab"),
            ("الدراسة والحصص عن بعد","Study and online classes","android tablet 11 inch wifi","tablet"),
            ("الكتابة والرسم بالقلم","Notes and drawing with a pen","android tablet with stylus pen","tablet"),
            ("قراءة الكتب (حبر إلكتروني)","Reading books (e-ink)","ebook reader e-ink","ereader")],
 "laptop": [("الدراسة والمكتب","Study and office","laptop 15.6 inch 16GB SSD","laptop"),
            ("خفيف للتنقل","Light, for travel","14 inch thin laptop","laptop"),
            ("الألعاب والتصميم","Gaming and design","gaming laptop RTX","laptop"),
            ("كمبيوتر مكتبي صغير","Mini desktop PC","mini PC N100","minipc")],
 "printer": [("طباعة ملونة للبيت والمدرسة","Colour printing for home and school","wifi color inkjet printer","inkjet"),
             ("وثائق بلا حبر (محمولة)","Documents with no ink (portable)","portable A4 thermal printer","a4print"),
             ("صور وملصقات","Photos and stickers","mini photo printer bluetooth","photoprn"),
             ("ملصقات وباركود للمحل","Shop labels and barcodes","thermal label printer","labelprn")],
}

# device -> [(min, max, ar, en)]  (USD, max 0 = no limit)
BUDGETS = {
 "tv":      [(0,30,"أقل من 30$","Under $30"),(30,60,"من 30$ إلى 60$","$30 to $60"),(60,0,"أكثر من 60$","Over $60")],
 "phone":   [(0,120,"أقل من 120$","Under $120"),(120,250,"من 120$ إلى 250$","$120 to $250"),(250,0,"أكثر من 250$","Over $250")],
 "tablet":  [(0,100,"أقل من 100$","Under $100"),(100,200,"من 100$ إلى 200$","$100 to $200"),(200,0,"أكثر من 200$","Over $200")],
 "laptop":  [(0,300,"أقل من 300$","Under $300"),(300,600,"من 300$ إلى 600$","$300 to $600"),(600,0,"أكثر من 600$","Over $600")],
 "printer": [(0,50,"أقل من 50$","Under $50"),(50,120,"من 50$ إلى 120$","$50 to $120"),(120,0,"أكثر من 120$","Over $120")],
}

# Honest "check before you buy" tips per device
TIPS = {
 "tv": [("لمشاهدة نتفليكس بجودة HD ابحث عن عبارة «Google certified» أو «Netflix certified». كثير من الأجهزة الرخيصة تعرضه بجودة منخفضة فقط.",
         "For Netflix in HD, look for “Google certified” or “Netflix certified”. Many cheap boxes only play it in low quality."),
        ("ذاكرة 2 جيغابايت هي الحد الأدنى، و4 جيغابايت أكثر سلاسة. لا تهتم بكلمة «8K» في العنوان، فالصورة محدودة بقدرة تلفازك.",
         "2 GB of RAM is the minimum, 4 GB is smoother. Ignore “8K” in titles: the picture is limited by your TV."),
        ("اختر واي فاي بنطاقين (2.4 و5 غيغاهرتز) أو منفذ إيثرنت لبث مستقر.",
         "Pick dual-band Wi-Fi (2.4 and 5 GHz) or an Ethernet port for stable streaming."),
        ("الجهاز لا يأتي باشتراكات قنوات. استعمل الخدمات القانونية فقط.",
         "No channel subscriptions are included. Use legal services only.")],
 "phone": [("اختر «Global Version» لتحصل على متجر Google Play واللغات العربية والفرنسية.",
            "Choose the “Global Version” to get Google Play and Arabic and French."),
           ("تأكّد أن الهاتف يدعم نطاقات 4G الخاصة بمشغّلك قبل الطلب.",
            "Check that the phone supports your operator's 4G bands before ordering."),
           ("فضّل العلامات المعروفة (Xiaomi، Redmi، POCO، Realme، Honor، Samsung)، وتجنّب نسخ الهواتف الشهيرة بأسعار مستحيلة.",
            "Prefer known brands (Xiaomi, Redmi, POCO, Realme, Honor, Samsung) and avoid copies of famous phones at impossible prices."),
           ("قد تخضع الهواتف لقواعد جمركية في بلدك، فتحقّق منها قبل الطلب.",
            "Phones may be subject to customs rules in your country, so check them before ordering.")],
 "tablet": [("احذر المواصفات غير الواقعية من علامات مجهولة، مثل «16GB + 1TB» بسعر 60$. فضّل Lenovo وXiaomi وTeclast وBlackview وDoogee وSamsung.",
             "Beware of unrealistic specs from unknown brands, like “16GB + 1TB” for $60. Prefer Lenovo, Xiaomi, Teclast, Blackview, Doogee or Samsung."),
            ("«الذاكرة الموسّعة» ذاكرة افتراضية تُقتطع من التخزين، فانظر إلى الذاكرة الحقيقية.",
             "“Extended RAM” is virtual memory taken from storage, so look at the real RAM."),
            ("للحصص عن بعد: 4 جيغابايت ذاكرة وكاميرا أمامية وواي فاي بنطاقين. للأطفال: رقابة أبوية وغلاف واقٍ.",
             "For online classes: 4 GB RAM, a front camera and dual-band Wi-Fi. For kids: parental controls and a protective case."),
            ("تأكّد من وجود متجر Google Play في وصف المنتج.",
             "Make sure Google Play is mentioned in the listing.")],
 "laptop": [("قرص SSD (وليس eMMC) بسعة 256 جيغابايت أو أكثر، وذاكرة 8 جيغابايت على الأقل (16 لتعدّد المهام).",
             "An SSD (not eMMC) of 256 GB or more, and at least 8 GB of RAM (16 GB for multitasking)."),
            ("تحقّق من تخطيط لوحة المفاتيح (AZERTY أو QWERTY أو عربي) ونوع القابس (EU).",
             "Check the keyboard layout (AZERTY, QWERTY or Arabic) and the plug type (EU)."),
            ("تأكّد أن الوصف يذكر هل نظام Windows مفعّل أم لا.",
             "Make sure the listing says whether Windows is activated."),
            ("للألعاب، بطاقة الرسوميات المنفصلة (مثل RTX) أهم من اسم المعالج.",
             "For gaming, a dedicated graphics card (such as RTX) matters more than the processor name.")],
 "printer": [("طابعات الحبر: تأكّد أن خراطيش الحبر متوفرة بسهولة في بلدك قبل الشراء.",
              "Inkjet: make sure the ink cartridges are easy to find in your country before buying."),
             ("الطابعات الحرارية A4 لا تحتاج حبراً، لكنها تطبع بالأسود فقط على ورق حراري قد يبهت مع الوقت، فلا تصلح للأرشيف.",
              "Thermal A4 printers need no ink, but print black only on thermal paper that can fade over time, so they are not for archives."),
             ("طابعات الصور الصغيرة للملصقات والصور الصغيرة، وجودتها أقل من مختبر التصوير.",
              "Mini photo printers are for stickers and small prints; quality is below a photo lab."),
             ("تأكّد أن تطبيق الطابعة يعمل على هاتفك (أندرويد أو آيفون).",
              "Check that the printer's app works on your phone (Android or iPhone).")],
}


def devices_band(lang):
    ar = lang == "ar"
    L = (lambda a, b: a if ar else b)
    arrow = "←" if ar else "→"
    tiles = "".join(
        f'<button type="button" class="dv-tile tone-{tone}" data-d="{k}" data-n="{niche}">'
        f'<span class="dv-ic" aria-hidden="true">{ic}</span><b>{e(L(na, ne))}</b><small>{e(L(ha, he))}</small>'
        f'<span class="dv-th" aria-hidden="true"></span>'
        f'<span class="dv-from" hidden><span>{e(L("ابتداءً من","From"))}</span> <b></b></span>'
        f'<em>{e(L("ساعدني أختار","Help me choose"))} {arrow}</em></button>'
        for k, ic, tone, niche, na, ne, ha, he in DEVICES)
    dchips = "".join(f'<button type="button" data-d="{k}" aria-pressed="false"><i aria-hidden="true">{ic}</i>{e(L(na, ne))}</button>'
                     for k, ic, tone, niche, na, ne, ha, he in DEVICES)
    uses = "".join(
        f'<div class="dv-opts" data-for="{k}" hidden>' + "".join(
            f'<button type="button" data-kw="{e(kw)}" data-kind="{kind}" aria-pressed="false">{e(L(a, b))}</button>' for a, b, kw, kind in USES[k]) + '</div>'
        for k in USES)
    buds = "".join(
        f'<div class="dv-opts" data-for="{k}" hidden>' + "".join(
            f'<button type="button" data-min="{mn}" data-max="{mx}" aria-pressed="false">{e(L(a, b))}</button>' for mn, mx, a, b in BUDGETS[k])
        + f'<button type="button" data-min="0" data-max="0" aria-pressed="false">{e(L("أي ميزانية","Any budget"))}</button></div>'
        for k in BUDGETS)
    tips = "".join(
        f'<ul class="dv-tips" data-for="{k}" hidden>' + "".join(f'<li>{e(L(a, b))}</li>' for a, b in TIPS[k]) + '</ul>'
        for k in TIPS)
    return f"""<section id="devices" class="dv-s reveal"><div class="wrap"><div class="dv">
<div class="dv-float" aria-hidden="true"><i>📺</i><i>💻</i><i>📱</i><i>🖨️</i><i>📲</i></div>
<div class="dv-head"><span class="wl-pill">{e(L('جديد','New'))}</span>
<h2><span class="dv-gt">{e(L('عالم الأجهزة الذكية','The smart devices world'))}</span></h2>
<p>{e(L('تلفاز ذكي، طابعات، أجهزة لوحية، هواتف وحواسيب محمولة. أسعار حيّة من علي إكسبريس، ومستشار ذكي يختار لك حسب استعمالك وميزانيتك.','Smart TV boxes, printers, tablets, phones and laptops. Live AliExpress prices, and a smart advisor that picks by your use and budget.'))}</p></div>
<div class="dv-grid">{tiles}</div>

<div class="dv-adv" id="dvAdv">
<div class="dv-adv-h"><span class="dv-bot" aria-hidden="true">🧠</span><div><b>{e(L('المستشار الذكي للأجهزة','Smart device advisor'))}</b><small>{e(L('3 أسئلة فقط، ونعرض لك الأنسب بأسعار اليوم.','Just 3 questions, then the best matches at today\'s prices.'))}</small></div>
<ol class="dv-steps" aria-hidden="true"><li class="on">1</li><li>2</li><li>3</li></ol></div>
<div class="dv-q" data-step="1"><p class="dv-qt">{e(L('1. ماذا تبحث عنه؟','1. What are you looking for?'))}</p><div class="dv-opts dv-dev">{dchips}</div></div>
<div class="dv-q" data-step="2" hidden><p class="dv-qt">{e(L('2. فيمَ ستستعمله؟','2. What will you use it for?'))}</p>{uses}</div>
<div class="dv-q" data-step="3" hidden><p class="dv-qt">{e(L('3. ما ميزانيتك؟','3. What is your budget?'))}</p>{buds}</div>
<div class="dv-res" id="dvRes" hidden>
<div class="dv-tipbox"><b>{e(L('✅ تحقّق من هذا قبل الشراء','✅ Check this before you buy'))}</b>{tips}</div>
<p class="status" id="dvSt" aria-live="polite"></p>
<div class="grid dv-cards" id="dvGrid"></div>
<div class="dv-acts"><button type="button" class="btn btn-ghost" id="dvAgain">{e(L('↺ ابدأ من جديد','↺ Start again'))}</button><a class="btn btn-gold" id="dvAll" href="/{lang}/deals/">{e(L('كل عروض هذا القسم','All deals in this section'))} {arrow}</a></div>
</div>
<span hidden id="dvTxt" data-x="1"><span class="t-load">{e(L('نبحث لك في علي إكسبريس…','Searching AliExpress for you…'))}</span><span class="t-found">{e(L('أفضل النتائج لك، مرتّبة حسب الأكثر مبيعاً:','Your best matches, best sellers first:'))}</span><span class="t-near">{e(L('لم نجد ما يكفي ضمن ميزانيتك، فهذه أقرب الخيارات لها:','Not enough within your budget, so here are the closest options:'))}</span><span class="t-none">{e(L('لا توجد نتائج مناسبة الآن لهذا الاختيار. جرّب ميزانية أخرى أو استعمالاً آخر.','No good matches right now for this choice. Try another budget or use.'))}</span><span class="t-fail">{e(L('تعذّر التحميل الآن. جرّب بعد قليل.','Could not load right now. Try again shortly.'))}</span><span class="t-go">{e(L('🛒 اشترِ الآن','🛒 Buy now'))}</span><span class="t-sold">{e(L('مبيع','sold'))}</span></span>
</div></div></div></section>"""


V11_JS = r"""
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
"""

def ph_rotator(lang):
    ar = lang == "ar"
    items = (["🔍 تي في بوكس أندرويد 4K…", "🔍 حاسوب محمول للدراسة…", "🔍 تابلت للأطفال…", "🔍 هاتف Global Version…", "🔍 طابعة بلا حبر…", "🔍 قارئ باركود لاسلكي…"] if ar else
             ["🔍 Android TV box 4K…", "🔍 Laptop for study…", "🔍 Kids tablet…", "🔍 Global version phone…", "🔍 Printer with no ink…", "🔍 Wireless barcode scanner…"])
    return '<span hidden id="phRot">' + "".join(f"<span>{e(x)}</span>" for x in items) + '</span>'


CSS_V11 = r"""
/* ---------- v11 smart devices ---------- */
.dv-s{padding-block:26px}
.dv{position:relative;overflow:hidden;border-radius:28px;padding:34px 30px;color:#fff;
 background:radial-gradient(110% 120% at 0% 0%,rgba(255,92,170,.20),transparent 55%),radial-gradient(100% 120% at 100% 100%,rgba(92,242,255,.18),transparent 55%),linear-gradient(160deg,#1a1150,#0b0828);
 border:1px solid rgba(242,194,102,.28);box-shadow:0 30px 80px -30px rgba(91,59,224,.6),inset 0 1px 0 rgba(255,255,255,.08)}
.dv-float{position:absolute;inset:0;pointer-events:none}
.dv-float i{position:absolute;font-style:normal;font-size:34px;opacity:.13;animation:dvfl 9s ease-in-out infinite}
.dv-float i:nth-child(1){top:8%;inset-inline-start:62%}.dv-float i:nth-child(2){top:58%;inset-inline-start:90%;animation-delay:-2s}
.dv-float i:nth-child(3){top:76%;inset-inline-start:6%;animation-delay:-4s}.dv-float i:nth-child(4){top:14%;inset-inline-start:92%;animation-delay:-6s}.dv-float i:nth-child(5){top:40%;inset-inline-start:48%;animation-delay:-3s}
@keyframes dvfl{0%,100%{transform:translateY(0) rotate(-6deg)}50%{transform:translateY(-16px) rotate(6deg)}}
.dv-head{position:relative;max-width:720px}
.dv-head h2{margin:10px 0 8px;font-size:clamp(24px,3.4vw,34px);color:#fff}
.dv-gt{background:linear-gradient(90deg,#FFD38A,#FF8FCB,#7FE9FF,#FFD38A);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:dvgt 8s linear infinite}
@keyframes dvgt{to{background-position:300% 0}}
.dv-head p{color:rgba(255,255,255,.78);margin:0}
.dv-grid{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-top:22px}
.dv-tile{all:unset;box-sizing:border-box;cursor:pointer;position:relative;display:flex;flex-direction:column;gap:6px;padding:18px 14px 14px;border-radius:20px;color:#fff;
 background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13);backdrop-filter:blur(8px);
 transition:transform .35s cubic-bezier(.2,.8,.2,1),border-color .35s,box-shadow .35s}
.dv-tile:hover,.dv-tile:focus-visible{transform:translateY(-6px);border-color:rgba(242,194,102,.7);box-shadow:0 18px 40px -18px rgba(242,194,102,.55)}
.dv-tile:focus-visible{outline:2px solid #F2C266;outline-offset:3px}
.dv-ic{font-size:38px;line-height:1;filter:drop-shadow(0 6px 14px rgba(0,0,0,.35));transition:transform .4s}
.dv-tile:hover .dv-ic{transform:scale(1.15) rotate(-6deg)}
.dv-tile b{font-size:16px}.dv-tile small{color:rgba(255,255,255,.7);font-size:12.5px;line-height:1.45;min-height:36px}
.dv-th{display:flex;gap:4px;min-height:44px}
.dv-th img{width:44px;height:44px;border-radius:10px;object-fit:cover;background:#fff;border:1px solid rgba(255,255,255,.25);animation:dvin .5s both}
.dv-th img:nth-child(2){animation-delay:.08s}.dv-th img:nth-child(3){animation-delay:.16s}
@keyframes dvin{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
.dv-tile:not(.live) .dv-th::before{content:"";flex:1;max-width:140px;height:44px;border-radius:10px;background:linear-gradient(90deg,rgba(255,255,255,.06),rgba(255,255,255,.14),rgba(255,255,255,.06));background-size:200% 100%;animation:dvsh 1.4s linear infinite}
@keyframes dvsh{to{background-position:-200% 0}}
.dv-from{font-size:12.5px;color:rgba(255,255,255,.75)}.dv-from b{color:#F2C266;font-size:17px}
.dv-tile em{font-style:normal;font-size:12.5px;font-weight:700;color:#F2C266;margin-top:auto}
.dv-adv{position:relative;margin-top:22px;border-radius:22px;padding:20px;background:rgba(7,4,26,.55);border:1px solid rgba(255,255,255,.12);scroll-margin-top:90px}
.dv-adv-h{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.dv-bot{font-size:30px;width:52px;height:52px;display:grid;place-items:center;border-radius:16px;background:linear-gradient(135deg,#5B3BE0,#FF5CAA);box-shadow:0 0 0 0 rgba(255,92,170,.5);animation:dvpulse 2.4s infinite}
@keyframes dvpulse{70%{box-shadow:0 0 0 14px rgba(255,92,170,0)}100%{box-shadow:0 0 0 0 rgba(255,92,170,0)}}
.dv-adv-h b{display:block;font-size:17px}.dv-adv-h small{color:rgba(255,255,255,.7)}
.dv-steps{display:flex;gap:6px;margin:0;margin-inline-start:auto;padding:0;list-style:none}
.dv-steps li{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:13px;background:rgba(255,255,255,.08);color:rgba(255,255,255,.55);transition:.3s}
.dv-steps li.on{background:#F2C266;color:#1B1155}
.dv-q{margin-top:16px;animation:dvin .35s both}.dv-q.pop{animation:dvin .35s both}
.dv-qt{margin:0 0 8px;font-weight:700}
.dv-opts{display:flex;flex-wrap:wrap;gap:8px}
.dv-opts button{all:unset;box-sizing:border-box;cursor:pointer;padding:10px 14px;border-radius:999px;font-size:14px;font-weight:600;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);transition:.25s;display:inline-flex;gap:6px;align-items:center}
.dv-opts button i{font-style:normal}
.dv-opts button:hover{border-color:#F2C266}
.dv-opts button:focus-visible{outline:2px solid #F2C266;outline-offset:2px}
.dv-opts button[aria-pressed="true"]{background:#F2C266;color:#1B1155;border-color:#F2C266}
.dv-res{margin-top:18px;scroll-margin-top:90px}
.dv-tipbox{border-radius:16px;padding:14px 16px;background:rgba(242,194,102,.10);border:1px solid rgba(242,194,102,.35)}
.dv-tipbox b{color:#F2C266}
.dv-tips{margin:8px 0 0;padding-inline-start:20px;display:grid;gap:6px;color:rgba(255,255,255,.88);font-size:14px;line-height:1.6}
.dv-res .status{color:rgba(255,255,255,.8);margin:14px 0 10px}
.dv-cards{grid-template-columns:repeat(4,minmax(0,1fr))}
.dv-cards .card{color:var(--ink,#101634)}
.dv-acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.dv .btn-ghost{color:#fff!important;background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.35)!important}
@media (max-width:1000px){.dv-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.dv-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.dv{padding:24px 16px;border-radius:22px}.dv-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.dv-grid .dv-tile:last-child{grid-column:1/-1}
 .dv-tile{padding:14px 12px}.dv-ic{font-size:32px}.dv-adv{padding:16px 12px}.dv-steps{margin-inline-start:0}.dv-opts button{padding:9px 12px;font-size:13.5px}}
@media (prefers-reduced-motion: reduce){.dv-float i,.dv-gt,.dv-bot,.dv-th img,.dv-q{animation:none}}
"""
