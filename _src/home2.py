# DoniaNova home v2 (Jan 2027): a shorter home in six clear sections, one honest line on how we pick,
# and «Nova picks for you»: the visitor says a need and a budget (voice or typing) and gets 3 real
# AliExpress products, each with a reason and one drawback computed from the live data (never invented).
# A small compare tray (max 3 products) is shared by every card on the home page.
# All visible text is server-rendered (Arabic or English); French comes from the frtr layer,
# so strings used by the scripts live in hidden spans (#npTxt, #cmpTxt).
import json
from html import escape as e


def _L(lang):
    return (lambda a, b: a if lang == "ar" else b)


def honest_line(lang, nsec):
    """Replaces the old stat badges (85%+, sections, 24/7...) with real, checkable facts."""
    L = _L(lang)
    return (f'<ul class="hx-stats hx-honest">'
            f'<li><b>{nsec}</b><span>{e(L("قسماً بأسعار حيّة", "sections with live prices"))}</span></li>'
            f'<li><b>3</b><span>{e(L("لغات", "languages"))}</span></li>'
            f'<li class="hx-how"><span>{e(L("كيف نختار: نُخفي كل منتج تقييمه أقل من 85%، ونرتّب حسب المبيعات الحقيقية والسعر.", "How we pick: we hide anything rated under 85%, then rank by real sales and price."))}</span></li></ul>')


MIC = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
CMP = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M7 4v16M17 4v16M3 8h8M13 16h8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'


def cmp_button(lang):
    L = _L(lang)
    return f'<button type="button" class="cmp-b" aria-pressed="false" aria-label="{e(L("أضف إلى المقارنة", "Add to compare"))}" title="{e(L("قارن", "Compare"))}">{CMP}<span>{e(L("قارن", "Compare"))}</span></button>'


def pick_section(lang, secs):
    """secs: list of [key, en, ar, fr] short section names, used to match the visitor's need to a section."""
    L = _L(lang)
    ex = [("سماعات لاسلكية للرياضة", "Wireless earbuds for sport", 30), ("تي في بوكس 4K", "4K Android TV box", 40),
          ("ساعة ذكية بمكالمات", "Smartwatch with calls", 25), ("بطارية محمولة سريعة", "Fast power bank", 20)]
    chips = "".join(f'<button type="button" class="np-chip" data-q="{e(L(a, b))}" data-b="{n}">{e(L(a, b))} <em>{n}$</em></button>' for a, b, n in ex)
    T = {
        "go": L("شاهد العرض", "See the deal"), "listen": L("استمع", "Listen"), "stop": L("إيقاف", "Stop"),
        "again": L("طلب جديد", "New request"),
        "r0": L("الأفضل قيمة", "Best value"), "r1": L("الأكثر مبيعاً", "Best seller"), "r2": L("الأوفر سعراً", "Lowest price"), "r3": L("الأعلى تقييماً", "Top rated"),
        "why0": L("أفضل توازن بين السعر والتقييم والمبيعات: تقييم {r} و{s} مبيع بسعر {p}.", "The best balance of price, rating and sales: rated {r}, {s} sold, at {p}."),
        "why1": L("الأكثر مبيعاً بين النتائج: {s} مبيع بتقييم {r}.", "The best seller in the results: {s} sold, rated {r}."),
        "why2": L("الأرخص بين الخيارات الجيدة: {p} بتقييم {r}.", "The cheapest good option: {p}, rated {r}."),
        "why3": L("الأعلى تقييماً بين النتائج: {r} من المشترين.", "The top rated in the results: {r} from buyers."),
        "off": L("خصم حقيقي {o}.", "A real {o} discount."),
        "c_new": L("منتج جديد بلا تقييم بعد، فالمخاطرة أكبر.", "A new listing with no rating yet, so the risk is higher."),
        "c_over": L("يتجاوز ميزانيتك بـ {d}.", "It is {d} over your budget."),
        "c_dear": L("الأغلى بين الثلاثة بفارق {d}.", "The most expensive of the three, by {d}."),
        "c_few": L("مبيعاته أقل ({s} فقط)، فتجارب المشترين معه أقل.", "Fewer sales ({s} only), so fewer buyers have tried it."),
        "c_rate": L("تقييمه أقل من البقية ({r}).", "Rated lower than the others ({r})."),
        "c_orig": L("السعر قبل الخصم المعروض مبالغ فيه، فلا تعتمد على نسبة الخصم.", "The listed price before discount looks inflated, so do not trust the discount rate."),
        "c_gen": L("لم نجد ضعفاً في الأرقام، لكن تحقّق من الشحن والضمان في صفحة المنتج.", "No weak point in the numbers, but check shipping and warranty on the product page."),
        "lbl_why": L("لماذا اخترناه", "Why we picked it"), "lbl_con": L("العيب بصراحة", "Honest drawback"),
        "sold": L("مبيع", "sold"), "norate": L("بلا تقييم", "no rating"),
        "wait": L("نوفا تبحث وتقارن لك…", "Nova is searching and comparing…"),
        "done": L("اخترنا لك 3 منتجات في {t} ثانية، بأسعار علي إكسبريس الآن.", "We picked 3 products for you in {t} seconds, at AliExpress prices right now."),
        "done_n": L("وجدنا {n} منتجات فقط تناسب طلبك، في {t} ثانية.", "We found only {n} products that fit your request, in {t} seconds."),
        "near": L("لم نجد ما يكفي ضمن ميزانيتك، فهذه أقرب الخيارات.", "Not enough within your budget, so these are the closest options."),
        "none": L("لم نجد منتجات مناسبة. جرّب كلمات أخرى أو ميزانية أكبر.", "No good match. Try other words or a bigger budget."),
        "fail": L("تعذّر الاتصال الآن. حاول بعد لحظات.", "We could not connect right now. Please try again in a moment."),
        "need": L("اكتب أو قل ما تحتاجه أولاً.", "Type or say what you need first."),
        "dinar": L("نعرض الأسعار بالدولار، فاكتب ميزانيتك بالدولار.", "Prices are in US dollars, so please give your budget in dollars."),
        "listen_on": L("أستمع إليك… قل مثلاً: سماعات للرياضة بأقل من 30 دولاراً", "Listening… say for example: earbuds for sport under 30 dollars"),
        "nomic": L("الإدخال الصوتي غير متاح في هذا المتصفح، فاكتب طلبك.", "Voice input is not available in this browser, so please type your request."),
        "say_intro": L("اختيارات نوفا لك.", "Nova's picks for you."),
        "say_item": L("{n}: {t}، بسعر {p}.", "{n}: {t}, at {p}."),
        "cur": L("دولار", "dollars"),
    }
    txt = "".join(f'<span class="t-{k}">{e(v)}</span>' for k, v in T.items())
    data = json.dumps(secs, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="pick" class="np-s"><div class="wrap"><div class="np">
<span class="np-glow" aria-hidden="true"></span>
<div class="np-head"><span class="np-kick"><i class="np-dot" aria-hidden="true"></i>{e(L("جديد: نوفا تختار لك", "New: Nova picks for you"))}</span>
<h2>{e(L("قل ما تحتاجه وميزانيتك، وخذ 3 اختيارات في ثوانٍ", "Say what you need and your budget, get 3 picks in seconds"))}</h2>
<p>{e(L("لكل منتج سبب اختياره وعيب واحد بصراحة، محسوبان من أرقام علي إكسبريس الحقيقية: السعر والتقييم والمبيعات.", "Each product comes with why we picked it and one honest drawback, worked out from real AliExpress numbers: price, rating and sales."))}</p></div>
<form class="np-form" id="npForm" autocomplete="off">
 <button type="button" class="np-mic" id="npMic" aria-label="{e(L("تحدّث بصوتك", "Speak your request"))}">{MIC}<span class="np-ring" aria-hidden="true"></span></button>
 <input type="text" id="npNeed" maxlength="80" aria-label="{e(L("ماذا تحتاج؟", "What do you need?"))}" placeholder="{e(L("مثال: سماعات للرياضة بأقل من 30 دولاراً", "Example: earbuds for sport under 30 dollars"))}">
 <label class="np-bud"><span aria-hidden="true">$</span><input type="number" id="npBud" inputmode="decimal" min="1" max="5000" step="any" aria-label="{e(L("الميزانية القصوى بالدولار", "Maximum budget in dollars"))}" placeholder="{e(L("الميزانية", "Budget"))}"></label>
 <button type="submit" class="np-go" id="npGo">{e(L("اختر لي", "Pick for me"))}</button>
</form>
<div class="np-ex" aria-label="{e(L("أمثلة", "Examples"))}">{chips}</div>
<p class="np-st" id="npSt" aria-live="polite"></p>
<div class="np-res" id="npRes" hidden><div class="np-grid" id="npGrid"></div>
<div class="np-foot"><button type="button" class="np-say" id="npSay"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 10v4h4l5 4V6L8 10H4z" fill="currentColor"/><path d="M16 9a4 4 0 0 1 0 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span>{e(T["listen"])}</span></button>
<button type="button" class="np-again" id="npAgain">{e(T["again"])}</button></div></div>
<span hidden id="npTxt">{txt}</span>
<template id="npCmpTpl">{cmp_button(lang)}</template>
<script type="application/json" id="npSecs">{data}</script>
</div></div></section>"""


def cmp_tray(lang):
    L = _L(lang)
    T = {"h": L("مقارنة سريعة", "Quick compare"), "open": L("قارن الآن", "Compare now"), "clear": L("إفراغ", "Clear"),
         "close": L("إغلاق", "Close"), "full": L("يمكنك مقارنة 3 منتجات على الأكثر.", "You can compare up to 3 products."),
         "price": L("السعر", "Price"), "rating": L("التقييم", "Rating"), "sold": L("المبيعات", "Sold"),
         "go": L("شاهد العرض", "See the deal"), "cheap": L("الأرخص", "Cheapest"), "top": L("الأعلى تقييماً", "Top rated"),
         "most": L("الأكثر مبيعاً", "Best seller"), "one": L("أضف منتجاً آخر على الأقل للمقارنة.", "Add at least one more product to compare."),
         "note": L("الأرقام من علي إكسبريس لحظة فتح الصفحة، وقد تتغيّر.", "Numbers come from AliExpress when the page loaded, and can change."),
         "rm": L("إزالة", "Remove")}
    txt = "".join(f'<span class="t-{k}">{e(v)}</span>' for k, v in T.items())
    return (f'<div class="cmp-bar" id="cmpBar" hidden><div class="cmp-th" id="cmpTh"></div>'
            f'<button type="button" class="cmp-open" id="cmpOpen">{e(T["open"])} <b id="cmpN">0</b></button>'
            f'<button type="button" class="cmp-clear" id="cmpClear" aria-label="{e(T["clear"])}">×</button></div>'
            f'<div class="ovl cmp-ovl" id="cmpDlg" hidden role="dialog" aria-modal="true" aria-labelledby="cmp-h"><div class="ovl-card cmp-card">'
            f'<button type="button" class="ovl-x" data-cmpx aria-label="{e(T["close"])}">×</button><h2 id="cmp-h">{e(T["h"])}</h2>'
            f'<div class="cmp-tbl" id="cmpTbl"></div><p class="cmp-note">{e(T["note"])}</p></div></div>'
            f'<span hidden id="cmpTxt">{txt}</span>')


JS = r"""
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
"""

CSS = r"""
/* ---------- home v2 ---------- */
.hx-honest .hx-how{flex-basis:100%;max-width:520px}
.hx-honest .hx-how span{font-size:13px;line-height:1.55;opacity:.86}
.np-s{padding-block:30px 10px}
.np{position:relative;overflow:hidden;border-radius:28px;padding:34px clamp(18px,4vw,40px);color:#fff;isolation:isolate;
 background:radial-gradient(90% 120% at 100% 0%,rgba(92,242,255,.16),transparent 60%),radial-gradient(80% 120% at 0% 100%,rgba(242,194,102,.16),transparent 60%),linear-gradient(160deg,#121a45,#0a0f2b);
 border:1px solid rgba(242,194,102,.3);box-shadow:0 30px 80px -34px rgba(16,22,52,.9),inset 0 1px 0 rgba(255,255,255,.07)}
.np-glow{position:absolute;inset:-40% -10% auto auto;width:420px;height:420px;border-radius:50%;background:conic-gradient(from 0deg,rgba(92,242,255,.0),rgba(92,242,255,.22),rgba(242,194,102,.22),rgba(92,242,255,0));filter:blur(50px);animation:npspin 14s linear infinite;z-index:-1}
@keyframes npspin{to{transform:rotate(360deg)}}
.np-head{max-width:760px}
.np-kick{display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:700;letter-spacing:.02em;color:#FFE7A8;background:rgba(242,194,102,.12);border:1px solid rgba(242,194,102,.35);border-radius:999px;padding:5px 12px}
.np-dot{width:8px;height:8px;border-radius:50%;background:#5CF2FF;box-shadow:0 0 0 0 rgba(92,242,255,.6);animation:npdot 2s infinite}
@keyframes npdot{70%{box-shadow:0 0 0 9px rgba(92,242,255,0)}100%{box-shadow:0 0 0 0 rgba(92,242,255,0)}}
.np-head h2{margin:12px 0 8px;font-size:clamp(22px,3.2vw,32px);line-height:1.25;color:#fff}
.np-head p{margin:0;color:rgba(255,255,255,.78);max-width:640px}
.np-form{display:flex;gap:10px;align-items:stretch;margin-top:22px;background:rgba(255,255,255,.96);border-radius:20px;padding:8px;box-shadow:0 18px 40px -18px rgba(0,0,0,.6)}
.np-form input{border:0;background:transparent;font:inherit;color:#121a45;min-width:0;outline:none}
.np-form #npNeed{flex:1;padding:0 8px;font-size:16px}
.np-bud{display:flex;align-items:center;gap:4px;padding:0 12px;border-inline-start:1px solid #e3e6f2;color:#5b6285;font-weight:700}
.np-bud input{width:86px;font-size:16px}
.np-mic{position:relative;flex:none;width:48px;height:48px;border-radius:15px;border:0;cursor:pointer;color:#121a45;background:linear-gradient(135deg,#F2CF7E,#E6B95B);display:grid;place-items:center;transition:transform .15s}
.np-mic:hover{transform:scale(1.05)}.np-mic.off{opacity:.55}
.np-ring{position:absolute;inset:-4px;border-radius:19px;border:2px solid rgba(230,185,91,.8);opacity:0}
.np-mic.on .np-ring{animation:npring 1.2s ease-out infinite}.np-mic.on{background:linear-gradient(135deg,#FF8FB8,#E0457F);color:#fff}
@keyframes npring{0%{opacity:.9;transform:scale(1)}100%{opacity:0;transform:scale(1.35)}}
.np-go{flex:none;border:0;cursor:pointer;border-radius:15px;padding:0 22px;font:800 15px/1 inherit;color:#fff;background:linear-gradient(135deg,#3B6CF6,#2346C8);box-shadow:0 10px 22px -10px rgba(35,70,200,.8)}
.np-go:disabled{opacity:.6;cursor:wait}
.np-ex{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.np-chip{border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);color:#fff;border-radius:999px;padding:7px 13px;font:600 13px/1.2 inherit;cursor:pointer;transition:background .2s,border-color .2s}
.np-chip em{font-style:normal;color:#FFE7A8;margin-inline-start:4px}.np-chip:hover{background:rgba(255,255,255,.14);border-color:rgba(242,194,102,.6)}
.np-st{min-height:1.4em;margin:14px 0 0;color:#BFF8FF;font-weight:600}
.np-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:16px}
.np-card{position:relative;display:flex;flex-direction:column;gap:10px;background:#fff;color:#121a45;border-radius:22px;padding:16px;box-shadow:0 20px 40px -24px rgba(0,0,0,.7);animation:npin .5s calc(var(--i)*90ms) both}
@keyframes npin{from{opacity:0;transform:translateY(14px) scale(.98)}to{opacity:1;transform:none}}
.np-role{position:absolute;top:14px;inset-inline-start:14px;z-index:1;font:800 12px/1 inherit;padding:7px 10px;border-radius:10px;color:#121a45;background:linear-gradient(135deg,#F2CF7E,#E6B95B)}
.np-role.r1{background:linear-gradient(135deg,#9BF6FF,#5CD6E8)}.np-role.r2,.np-role.r3{background:linear-gradient(135deg,#C9F7D9,#7FDCA4)}
.np-img{display:block;border-radius:16px;overflow:hidden;background:#f3f5fb;aspect-ratio:1}
.np-img img{width:100%;height:100%;object-fit:cover;transition:transform .4s}.np-card:hover .np-img img{transform:scale(1.04)}
.np-card h3{margin:0;font-size:14.5px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.9em}
.np-meta{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 10px;font-size:13px;color:#5b6285}
.np-meta b{font-size:20px;color:#121a45}.np-meta s{color:#9aa0b8}
.np-why,.np-con{display:flex;gap:8px;margin:0;font-size:13px;line-height:1.5;padding:9px 10px;border-radius:12px}
.np-why{background:#EEF9F2;color:#14532D}.np-con{background:#FFF4E5;color:#7A3E00}
.np-why i,.np-con i{flex:none;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font:800 12px/1 inherit;font-style:normal;color:#fff;background:#16A34A}
.np-con i{background:#EA8A00}
.np-acts{display:flex;gap:8px;align-items:center;margin-top:auto}
.np-acts .go{flex:1;text-align:center}
.np-sk{height:420px;border-radius:22px;background:linear-gradient(100deg,rgba(255,255,255,.06) 40%,rgba(255,255,255,.14) 50%,rgba(255,255,255,.06) 60%) 0 0/200% 100%;animation:npsk 1.2s linear infinite}
@keyframes npsk{to{background-position:-200% 0}}
.np-foot{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:18px}
.np-say,.np-again{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:10px 18px;font:700 14px/1 inherit;cursor:pointer;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);color:#fff}
.np-say.on{background:#fff;color:#121a45}
.cmp-b{flex:none;display:inline-flex;align-items:center;gap:6px;border-radius:12px;padding:9px 11px;border:1px solid #d9ddeb;background:#fff;color:#2a3160;font:700 12.5px/1 inherit;cursor:pointer;transition:background .2s,border-color .2s,color .2s}
.cmp-b:hover{border-color:#3B6CF6;color:#2346C8}
.cmp-b[aria-pressed="true"]{background:#2346C8;border-color:#2346C8;color:#fff}
.cmp-b.shake{animation:cmpsh .35s}
@keyframes cmpsh{25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}
.hc-acts{display:flex;gap:8px;align-items:center;margin-top:auto}.hc-acts .go{flex:1;text-align:center}
.cmp-bar{position:fixed;z-index:60;inset-inline:0;bottom:calc(18px + env(safe-area-inset-bottom));margin:auto;width:max-content;max-width:calc(100% - 24px);display:flex;align-items:center;gap:10px;padding:8px 8px 8px 12px;border-radius:999px;background:#121a45;color:#fff;box-shadow:0 18px 40px -12px rgba(0,0,0,.6);border:1px solid rgba(242,194,102,.45);animation:npin .3s both}
.cmp-th{display:flex}.cmp-th img{width:34px;height:34px;border-radius:50%;object-fit:cover;border:2px solid #121a45;margin-inline-start:-8px;background:#fff}.cmp-th img:first-child{margin-inline-start:0}
.cmp-open{border:0;cursor:pointer;border-radius:999px;padding:10px 16px;font:800 14px/1 inherit;background:linear-gradient(135deg,#F2CF7E,#E6B95B);color:#121a45}
.cmp-open b{display:inline-grid;place-items:center;min-width:20px;height:20px;border-radius:50%;background:#121a45;color:#FFE7A8;font-size:12px;margin-inline-start:4px}
.cmp-clear{border:0;background:transparent;color:#fff;font-size:22px;cursor:pointer;width:32px;height:32px;border-radius:50%}
@media (max-width:760px){.cmp-bar{bottom:calc(76px + env(safe-area-inset-bottom))}}
.cmp-card{max-width:860px;width:calc(100% - 24px)}
.cmp-cols{display:grid;gap:12px;margin-top:10px}.cmp-cols.n2{grid-template-columns:1fr 1fr}.cmp-cols.n3{grid-template-columns:repeat(3,minmax(0,1fr))}
.cmp-col{position:relative;display:flex;flex-direction:column;gap:8px;border:1px solid #e3e6f2;border-radius:18px;padding:12px;text-align:center}
.cmp-col img{width:100%;max-width:140px;aspect-ratio:1;object-fit:cover;border-radius:12px;margin:0 auto}
.cmp-t{font-size:13px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.cmp-col dl{display:grid;grid-template-columns:auto 1fr;gap:6px 10px;margin:0;text-align:start;font-size:13px}
.cmp-col dt{color:#6b7194}.cmp-col dd{margin:0;font-weight:700}
.cmp-col dd.win{color:#15803D}.cmp-col dd em{font-style:normal;font-size:11px;font-weight:800;background:#DCFCE7;color:#15803D;border-radius:6px;padding:2px 6px}
.cmp-col .go{margin-top:auto}
.cmp-rm{position:absolute;top:6px;inset-inline-end:6px;border:0;background:#f1f3fa;border-radius:50%;width:26px;height:26px;cursor:pointer}
.cmp-note,.cmp-one{font-size:12.5px;color:#6b7194;margin:12px 0 0;text-align:center}
@media (max-width:900px){.np-grid{grid-template-columns:1fr 1fr}}
@media (max-width:640px){
 .np{padding:26px 16px;border-radius:22px}
 .np-form{flex-wrap:wrap;border-radius:18px}
 .np-form #npNeed{flex:1 1 calc(100% - 64px);height:48px}
 .np-bud{flex:1;border-inline-start:0;background:#f3f5fb;border-radius:12px;height:46px}
 .np-bud input{width:100%}
 .np-go{height:46px}
 .np-grid{grid-template-columns:1fr}
 .cmp-cols.n3{grid-template-columns:1fr 1fr 1fr;gap:6px}.cmp-col{padding:8px}.cmp-col dl{grid-template-columns:1fr;font-size:12px}
}
@media (prefers-reduced-motion: reduce){.np-glow,.np-dot,.np-card,.np-sk,.np-mic.on .np-ring,.cmp-bar{animation:none}}
"""
