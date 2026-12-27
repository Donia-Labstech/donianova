# DoniaNova nav2: a visual sections navigator (header mega menu), a compact footer and
# real keyword work (category titles, "people also search" chips, home title).
# Server-rendered for ar/en; FR goes through frtr, so every new English string is
# registered into frtr.FR below (no French string is ever left missing).
from html import escape as e
import frtr

# one icon per section, so each choice is recognisable at a glance
ICON = {
 "tasbih":"📿","azanclock":"🕌","quranspk":"📗","ramlight":"🏮","kidsquran":"🧸","smartplug":"🔌","smartbulb":"💡","irremote":"📡","doorbell":"🔔","smartlock":"🗝️","tireinflator":"🛞","jumpstarter":"🔋","carhud":"📟","carcharger":"🚘",
 "smartring":"💍","dashcam":"🚗","seccam":"📹","ledstrip":"💡","carvac":"🧹","gamepad":"🎮","massager":"💆","trimmer":"✂️",
 "toothbrush":"🪥","neckfan":"🌀","smartphone":"📱","rugged":"🛡️","tablet":"📲","kidstab":"🧒","ereader":"📖","laptop":"💻",
 "minipc":"🖥️","tvbox":"📺","tvstick":"📡","airmouse":"🎙️","inkjet":"🖨️","a4print":"📄","photoprn":"🖼️","labelprn":"🏷️",
 "qrscan":"🔳","ringscan":"💠","wmouse":"🖱️","wcombo":"⌨️","wcharge":"🔋","headphone":"🎧","btspeaker":"🔊","btreceiver":"📶",
 "carplay":"🚘","wifi":"📶","extender":"📡","audio":"🎵","phone":"📌","charger":"⚡","powerbank":"🔋","cable":"🔌","watch":"⌚",
 "ssd":"💾","hdd":"🗄️","microsd":"🗂️","cardreader":"💳","flash":"🔑","class":"🔗","keyboard":"⌨️","barcode":"🔎",
 "receiptprn":"🧾","rfid":"🔐","tracker":"📍","car":"🔧","board":"✏️","presenter":"🎯","webcam":"📷","mic":"🎤",
 "projector":"📽️","projscreen":"🎞️","hdmiwifi":"📡","monitor":"🖥️","doccam":"📸","recorder":"🎙️","ringlight":"💡",
 "gimbal":"🤳","actioncam":"🏄","translator":"🌐","transbuds":"🗣️","scanpen":"🖊️","neckmassager":"💆","scale":"⚖️",
 "oximeter":"🩺","sleepmask":"😴","posture":"🧍","flosser":"💧","eyemassager":"👁️","suitcase":"🧳","travelbp":"🎒",
 "packcubes":"📦","tsalock":"🔒","neckpillow":"🛌","travel":"🔌","luggage":"⚖️","organizer":"👝",
}

# short hooks for sections that catcards.CARD does not cover: key -> (ar, en, fr)
HOOK = {
 "cable":("كوابل متينة تشحن بسرعة","Tough cables that charge fast","Des câbles solides qui chargent vite"),
 "flash":("ملفاتك في جيبك دائماً","Your files always in your pocket","Vos fichiers toujours en poche"),
 "class":("منافذ أكثر لحاسوبك","More ports for your laptop","Plus de ports pour votre ordinateur"),
 "tracker":("اعرف مكان أغراضك دائماً","Always know where your things are","Sachez toujours où sont vos affaires"),
 "car":("اعرف عطل سيارتك بنفسك","Read your car's faults yourself","Lisez vous-même les pannes de votre voiture"),
 "presenter":("تحكّم بالشرائح من أي مكان","Control your slides from anywhere","Pilotez vos diapos de n'importe où"),
 "mic":("صوت واضح للدروس والتسجيل","Clear sound for lessons and recording","Un son clair pour cours et enregistrements"),
 "projscreen":("صورة أوضح من الحائط","A sharper picture than a wall","Une image plus nette qu'un mur"),
 "hdmiwifi":("اعرض شاشتك بلا أسلاك","Share your screen with no cables","Partagez votre écran sans câble"),
 "transbuds":("ترجمة فورية في أذنك","Live translation in your ear","Traduction en direct dans l'oreille"),
 "organizer":("كل شواحنك وأسلاكك في مكان واحد","All your chargers and cables in one place","Chargeurs et câbles au même endroit"),
}

# one line per world, in the order of DEALS tabs: (ar, en, fr)
WORLD_HOOK = [
 ("ما يطلبه الناس الآن","What people are buying right now","Ce que les gens achètent en ce moment"),
 ("أجهزة تعينك على العبادة وتزيّن رمضان","Gadgets for worship and a brighter Ramadan","Des appareils pour la prière et un Ramadan plus lumineux"),
 ("بيت يطيعك من هاتفك","A home you control from your phone","Une maison que vous pilotez depuis votre téléphone"),
 ("طريق أكثر أماناً وراحة","Safer, easier time on the road","Plus de sécurité et de confort sur la route"),
 ("هواتف وحواسيب وأجهزة لوحية","Phones, laptops and tablets","Téléphones, ordinateurs et tablettes"),
 ("تلفاز ذكي وطباعة من الهاتف","Smart TV and printing from your phone","TV connectée et impression depuis le téléphone"),
 ("كل ما يعمل بلا أسلاك","Everything that works without wires","Tout ce qui marche sans fil"),
 ("شحن وصوت وساعات","Charging, sound and watches","Charge, son et montres"),
 ("حفظ ملفاتك وتوسيع حاسوبك","Keep your files and extend your computer","Stockez vos fichiers, étendez votre ordinateur"),
 ("أدوات المحل والحماية","Tools for your shop and your safety","Outils pour la boutique et la sécurité"),
 ("أدوات القسم والدرس","Tools for the classroom","Outils pour la classe"),
 ("اعرض على الشاشة الكبيرة","Show it on the big screen","Projetez sur grand écran"),
 ("صوّت وصوّر باحتراف","Record and film like a pro","Enregistrez et filmez comme un pro"),
 ("تكلّم أي لغة","Speak any language","Parlez toutes les langues"),
 ("راحة جسمك كل يوم","Comfort for your body every day","Le confort de votre corps au quotidien"),
 ("سافر أخف وأرتب","Travel lighter and tidier","Voyagez plus léger et mieux rangé"),
]

T = {  # interface words: ar, en, fr
 "secs": ("أقسام", "sections", "rubriques"),
 "deals": ("عروض اليوم هنا", "Today's deals here", "Les offres du jour ici"),
 "all": ("كل الأقسام", "All sections", "Toutes les rubriques"),
 "worlds": ("تصفّح حسب العالم", "Browse by world", "Parcourir par univers"),
 "top": ("الأقسام الأكثر طلباً", "Most wanted sections", None),
 "guides": ("أحدث أدلة الشراء", "Latest buying guides", None),
 "site": ("الموقع", "Site", None),
 "kw": ("يبحث الزوار أيضاً عن", "People also search for", "Les visiteurs recherchent aussi"),
}

def _fr_name(en):
    return frtr.FR.get(en, en)

def _low(s):  # lower the first letter of a name used inside a phrase, keep acronyms
    return s[:1].lower() + s[1:] if len(s) > 1 and s[1:2].islower() else s

def keywords(name, lang, en=None):
    """Real search phrases people type for a section, built from its name."""
    if lang == "ar":
        return [f"أفضل {name}", f"سعر {name}", f"{name} من علي إكسبريس", f"شراء {name} أونلاين", f"{name} بسعر رخيص", f"مراجعة {name}"]
    n = _low(name)
    return [f"best {n}", f"{n} price", f"{n} on AliExpress", f"buy {n} online", f"cheap {n}", f"{n} review"]

def _keywords_fr(en_name):
    n = _low(_fr_name(en_name))
    return [f"comparatif {n}", f"prix {n}", f"{n} sur AliExpress", f"acheter {n} en ligne", f"{n} pas cher", f"avis {n}"]

_REG = {}
def _reg(en, fr):
    if en and fr and en not in frtr.FR:
        frtr.FR[en] = fr; _REG[en] = fr

def register_fr(worlds_en, catp, card):
    """Add the French for every new English string the pages will show."""
    for i, w in enumerate(worlds_en):
        if i < len(WORLD_HOOK): _reg(WORLD_HOOK[i][1], WORLD_HOOK[i][2])
        for k, n in w["items"]:
            for a, b in zip(keywords(n, "en"), _keywords_fr(n)): _reg(a, b)
            if k in HOOK: _reg(HOOK[k][1], HOOK[k][2])
    for k, v in catp.items():
        if "en" in v and "fr" in v: _reg(v["en"]["title"] + " on AliExpress", v["fr"]["title"] + " sur AliExpress")
    for key, (a, b, c) in T.items(): _reg(b, c)
    _reg("AliExpress deals today at live prices: top-rated phones and smart gadgets", "Offres AliExpress du jour à prix en direct : téléphones et gadgets connectés les mieux notés")

def _hook(k, lang, card):
    if k in card: return card[k][3] if lang == "ar" else card[k][4]
    if k in HOOK: return HOOK[k][0] if lang == "ar" else HOOK[k][1]
    return ""

def mega(lang, W, url, card):
    ar = lang == "ar"; ix = 0 if ar else 1
    tabs, panes = [], []
    for i, w in enumerate(W):
        hook = WORLD_HOOK[i][ix] if i < len(WORLD_HOOK) else ""
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button type="button" class="nv-tab tone-{w["tone"]}" role="tab" id="nvt{i}" aria-controls="nvp{i}" aria-selected="{sel}" data-i="{i}">'
                    f'<i aria-hidden="true">{w["ic"]}</i><span><b>{e(w["name"])}</b><small><span>{len(w["items"])}</span> {e(T["secs"][ix])}</small></span></button>')
        cards = "".join(f'<a class="nv-c" href="/{lang}/c/{k}/"><i aria-hidden="true">{ICON.get(k, w["ic"])}</i><span><b>{e(n)}</b>'
                        + (f'<small>{e(_hook(k, lang, card))}</small>' if _hook(k, lang, card) else '') + '</span></a>'
                        for k, n in w["items"])
        panes.append(f'<section class="nv-pane tone-{w["tone"]}" role="tabpanel" id="nvp{i}" aria-labelledby="nvt{i}" data-i="{i}"{"" if i == 0 else " hidden"}>'
                     f'<div class="nv-ph"><i aria-hidden="true">{w["ic"]}</i><div><b>{e(w["name"])}</b><span>{e(hook)}</span></div>'
                     f'<a class="nv-deals" href="/{lang}/deals/#{w["items"][0][0]}">🔥 <span>{e(T["deals"][ix])}</span></a></div>'
                     f'<div class="nv-cards">{cards}</div></section>')
    return (f'<div class="mg-grid nv"><div class="nv-tabs" role="tablist" aria-label="{e(T["all"][ix])}">{"".join(tabs)}'
            f'<a class="nv-hub" href="{url(lang, "c/")}">🧭 <span>{e(T["all"][ix])}</span></a></div>'
            f'<div class="nv-panes">{"".join(panes)}</div></div>')

def kw_block(name, lang):
    ix = 0 if lang == "ar" else 1
    chips = "".join(f'<span class="kw-c">{e(k)}</span>' for k in keywords(name, lang))
    return f'<div class="cp-kw"><h2>{e(T["kw"][ix])}</h2><div class="kw-row">{chips}</div></div>'

def footer_nav(lang, W, url, secs, guides, site_links):
    """Replaces the three long text columns of the footer with chips that scan fast."""
    ar = lang == "ar"; ix = 0 if ar else 1
    world = "".join(f'<a class="ft-chip tone-{w["tone"]}" href="{url(lang, "c/")}#w{i}"><i aria-hidden="true">{w["ic"]}</i>{e(w["name"])}</a>' for i, w in enumerate(W))
    top = "".join(f'<a class="ft-chip" href="{url(lang, "c/"+k+"/")}"><i aria-hidden="true">{ICON.get(k, "•")}</i>{e(a if ar else b)}</a>' for k, a, b in secs)
    gs = sorted(guides, key=lambda g: g.get("date", ""), reverse=True)[:4]
    gl = "".join(f'<a class="ft-g" href="{url(lang, "guides/"+g["slug"]+"/")}"><i aria-hidden="true">📘</i><span>{e(g["ar" if ar else "en"]["card"])}</span></a>' for g in gs)
    site = "".join(f'<a href="{h}">{e(n)}</a>' for h, n in site_links)
    return (f'<div class="ft-nav">'
            f'<div class="ft-row"><h4>{e(T["worlds"][ix])}</h4><div class="ft-chips">{world}</div></div>'
            f'<div class="ft-row"><h4>{e(T["top"][ix])}</h4><div class="ft-chips">{top}<a class="ft-chip ft-more" href="{url(lang, "c/")}">🧭 <span>{e(T["all"][ix])}</span></a></div></div>'
            f'<div class="ft-row"><h4>{e(T["guides"][ix])}</h4><div class="ft-gs">{gl}</div></div>'
            f'<nav class="ft-site" aria-label="{e(T["site"][ix])}">{site}</nav></div>')

CSS_NAV2 = r"""
/* ---------- nav2: visual sections navigator ---------- */
.mg-grid.nv{display:grid;grid-template-columns:280px 1fr;gap:0;padding:18px 0 22px;align-items:start}
.nv-tabs{display:grid;gap:2px;align-content:start;padding-inline-end:16px;border-inline-end:1px solid rgba(255,255,255,.08)}
.nv-tab{display:flex;align-items:center;gap:12px;width:100%;text-align:start;font:inherit;color:rgba(255,255,255,.78);background:none;border:0;border-radius:14px;padding:5px 10px;cursor:pointer;transition:background .2s,color .2s,transform .2s}
.nv-tab i{font-style:normal;font-size:17px;width:34px;height:34px;flex:none;display:grid;place-items:center;border-radius:12px;background:rgba(255,255,255,.07);transition:transform .25s,background .25s}
.nv-tab b{display:block;font-size:14.5px;font-weight:600;color:inherit}
.nv-tab small{display:block;font-size:11.5px;color:rgba(255,255,255,.5)}
.nv-tab:hover{background:rgba(255,255,255,.06);color:#fff}
.nv-tab[aria-selected="true"]{background:linear-gradient(90deg,rgba(230,185,91,.16),rgba(230,185,91,.04));color:#fff;box-shadow:inset 0 0 0 1px rgba(230,185,91,.35)}
.nv-tab[aria-selected="true"] i{background:#E6B95B;transform:scale(1.06)}
.nv-tab:focus-visible,.nv-c:focus-visible,.nv-deals:focus-visible,.ft-chip:focus-visible,.ft-g:focus-visible{outline:2px solid #F2C266;outline-offset:2px}
.nv-hub{display:flex;align-items:center;gap:8px;margin-top:8px;padding:10px 12px;border-radius:12px;color:#F2C266!important;text-decoration:none;font-weight:600;font-size:14px;border:1px dashed rgba(230,185,91,.4)}
.nv-hub:hover{background:rgba(230,185,91,.1)}
.nv-panes{padding-inline-start:22px;min-height:340px}
.nv-pane{padding:0;animation:nvIn .22s ease both}
.nv-panes{background:radial-gradient(60% 50% at 50% 0%,rgba(42,171,238,.10),transparent 70%)}
@keyframes nvIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.nv-ph{display:flex;align-items:center;gap:14px;margin-bottom:14px}
.nv-ph>i{font-style:normal;font-size:26px;width:52px;height:52px;display:grid;place-items:center;border-radius:16px;background:linear-gradient(140deg,rgba(230,185,91,.3),rgba(230,185,91,.08));box-shadow:inset 0 0 0 1px rgba(230,185,91,.35)}
.nv-ph b{display:block;color:#fff;font-size:19px}
.nv-ph span{color:rgba(255,255,255,.6);font-size:13.5px}
.nv-deals{margin-inline-start:auto;display:inline-flex;align-items:center;gap:6px;padding:9px 16px;border-radius:999px;background:#E6B95B;color:#1a1300!important;font-weight:700;font-size:13.5px;text-decoration:none;transition:transform .2s,box-shadow .2s}
.nv-deals:hover{transform:translateY(-2px);box-shadow:0 10px 24px -10px rgba(230,185,91,.8)}
.nv-cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}
.nv-c{display:flex;align-items:center;gap:12px;padding:12px;border-radius:16px;text-decoration:none;background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.07);transition:transform .22s,background .22s,border-color .22s}
.nv-c i{font-style:normal;font-size:22px;width:44px;height:44px;flex:none;display:grid;place-items:center;border-radius:13px;background:rgba(255,255,255,.08);transition:transform .3s}
.nv-c b{display:block;color:#fff;font-size:14px;font-weight:600;line-height:1.35}
.nv-c small{display:block;color:rgba(255,255,255,.55);font-size:12px;line-height:1.45;margin-top:2px}
.nv-c:hover{transform:translateY(-3px);background:rgba(230,185,91,.09);border-color:rgba(230,185,91,.45);box-shadow:0 14px 30px -16px rgba(42,171,238,.75),0 0 0 1px rgba(127,233,255,.12)}
.nv-c:hover i{transform:scale(1.12) rotate(-6deg)}
.nv-c:hover b{color:#F2C266}
@media (max-width:980px){.mg-grid.nv{grid-template-columns:1fr;padding-top:10px}
 .nv-tabs{display:flex;overflow-x:auto;gap:8px;padding:4px 2px 12px;border:0;scrollbar-width:none;scroll-snap-type:x proximity}
 .nv-tabs::-webkit-scrollbar{display:none}
 .nv-tab{width:auto;flex:none;padding:6px 12px 6px 8px;border-radius:999px;background:rgba(255,255,255,.06);scroll-snap-align:start}
 .nv-tab i{width:30px;height:30px;font-size:16px;border-radius:999px}
 .nv-tab small{display:none}.nv-tab b{font-size:13.5px;white-space:nowrap}
 .nv-hub{flex:none;margin:0;white-space:nowrap;border-radius:999px}
 .nv-panes{padding:0;min-height:0}
 .nv-ph>i{width:42px;height:42px;font-size:21px}.nv-ph b{font-size:16px}
 .nv-cards{grid-template-columns:1fr 1fr;gap:8px}
 .nv-c{flex-direction:column;align-items:flex-start;gap:8px;padding:11px}
 .nv-c small{display:none}}
@media (max-width:420px){.nv-deals span{display:none}.nv-deals{padding:9px 12px}}

/* ---------- nav2: compact footer ---------- */
.ft-nav{display:grid;gap:18px;margin-block:8px 18px}
.ft-row h4{margin:0 0 10px;color:#fff;font-size:15px}
.ft-chips{display:flex;flex-wrap:wrap;gap:8px}
.ft-chip{display:inline-flex;align-items:center;gap:7px;padding:7px 13px 7px 11px;border-radius:999px;text-decoration:none;color:rgba(255,255,255,.85)!important;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);font-size:13.5px;transition:background .2s,border-color .2s,transform .2s}
.ft-chip i{font-style:normal}
.ft-chip:hover{background:rgba(230,185,91,.12);border-color:rgba(230,185,91,.5);color:#fff!important;transform:translateY(-2px)}
.ft-more{color:#F2C266!important;border-style:dashed;border-color:rgba(230,185,91,.45)}
.ft-gs{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:8px}
.ft-g{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:14px;text-decoration:none;color:rgba(255,255,255,.82)!important;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);font-size:13.5px;line-height:1.5;transition:border-color .2s,background .2s}
.ft-g i{font-style:normal;font-size:18px}
.ft-g:hover{border-color:rgba(230,185,91,.5);background:rgba(230,185,91,.08)}
.ft-site{display:flex;flex-wrap:wrap;gap:6px 18px;padding-top:14px;border-top:1px solid rgba(255,255,255,.08)}
.ft-site a{color:rgba(255,255,255,.6)!important;text-decoration:none;font-size:13px}
.ft-site a:hover{color:#F2C266!important}
@media (max-width:700px){.ft-chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:4px;margin-inline:-4px;padding-inline:4px}
 .ft-chips::-webkit-scrollbar{display:none}.ft-chip{flex:none;white-space:nowrap}
 .ft-gs{grid-template-columns:1fr}}
.fx2-grid.fx3{grid-template-columns:1fr!important}
.fx3 .fx2-brand{display:grid;grid-template-columns:auto 1fr auto;gap:10px 22px;align-items:center}
.fx3 .fx2-brand p{margin:0}
@media (max-width:900px){.fx3 .fx2-brand{grid-template-columns:1fr}}

/* ---------- nav2: keywords on section pages ---------- */
.cp-kw{margin-top:22px;background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:18px 22px}
.cp-kw h2{font-size:18px;margin:0 0 12px}
.kw-row{display:flex;flex-wrap:wrap;gap:8px}
.kw-c{padding:6px 12px;border-radius:999px;font-size:13.5px;background:rgba(230,185,91,.12);border:1px solid rgba(230,185,91,.3)}
@media (prefers-reduced-motion:reduce){.nv-pane{animation:none}.nv-c,.nv-c i,.ft-chip{transition:none}}
"""

NAV2_JS = r"""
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
"""
