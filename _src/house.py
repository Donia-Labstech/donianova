"""House ads layer: «من مختبر DONIA» (DONIA LABS TECH products inside DoniaNova).
Hooked in build.py:
- CSS + JS are added to style.css / site.js,
- apply(out) runs at the end of main() and injects the block into the home pages and a small strip into guide pages.
Text is written per language here (AR/EN/FR), after the French translation pass, so it never needs fr_dict.json.
Only products with a public page are listed."""
import os, re, html

E = lambda s: html.escape(s, quote=True)
UTM = "utm_source=donianova&utm_medium=house"
WA = "213674661737"                      # shown on donialabstech.online (contact section)
MAIL = "contact@donialabstech.online"
ALL = "https://donialabstech.online/products/?" + UTM

PRODUCTS = [
    {"id": "teacher", "ic": "🎓", "name": "DONIA SMART TEACHER",
     "href": "https://teacher.donialabstech.online/?" + UTM,
     "ar": "منصة الأستاذ: النقاط والغياب، تحضير الدروس وتصحيح الاختبارات بمساعدة الذكاء الاصطناعي.",
     "en": "The teacher's platform: grades, attendance, AI help to prepare lessons and mark tests.",
     "fr": "La plateforme de l'enseignant : notes, absences, préparation des cours et correction avec l'IA."},
    {"id": "dss", "ic": "🏫", "name": "DONIA SMART SCHOOL",
     "href": "https://donialabstech.online/products/donia-smart-school.html?" + UTM,
     "ar": "تسيير المؤسسة التربوية: الغياب والنتائج، فضاء الأولياء ومساعد ذكي للمدير.",
     "en": "School management: attendance, results, a parents' space and an AI assistant for the principal.",
     "fr": "Gestion de l'établissement : absences, résultats, espace parents et assistant IA pour le directeur."},
    {"id": "calcter", "ic": "🧮", "name": "CALCTER PRO", "price": "29 US$",   # price shown on its public Payhip page (Dec 22 2026)
     "href": "https://donialabstech.online/products/calcter-pro.html?" + UTM,
     "href_ar": "https://payhip.com/b/051mK",   # Payhip, Arabic RTL version (his link); EN/FR go to the lab page (both versions)
     "ar": "حاسبة تكلفة تفاعلية جاهزة لموقعك: يختار زبونك الخدمة ويرسل طلبه عبر واتساب. نسخة عربية وأخرى أوروبية.",
     "en": "A ready interactive cost calculator for your website: customers pick a service and send their request on WhatsApp. Arabic and European versions.",
     "fr": "Un calculateur de coûts interactif prêt pour votre site : le client choisit un service et envoie sa demande sur WhatsApp. Versions arabe et européenne."},
]

T = {
 "ar": dict(pill="من مختبر DONIA", h="أدوات ذكية من الفريق الذي صنع DoniaNova",
            p="نصنع أيضاً منصات للتعليم وحلولاً رقمية. إن كنت أستاذاً أو مدير مؤسسة أو صاحب مشروع، فهذه لك.",
            go="اكتشف", sv_t="اطلب خدمتك", sv_p="موقع، وكيل ذكاء اصطناعي، نظام مدرسي أو تسويق: صف طلبك في دقيقة.",
            sv_go="ابدأ", all="كل منتجات المختبر", tag="إعلان من صانعي الموقع", listen="استمع",
            strip="من مختبر DONIA:", strip_sv="اطلب خدمة رقمية"),
 "en": dict(pill="From DONIA Lab", h="Smart tools from the team behind DoniaNova",
            p="We also build education platforms and digital solutions. Teachers, school heads and project owners: these are for you.",
            go="Discover", sv_t="Request a service", sv_p="Website, AI agent, school system or marketing: describe your need in a minute.",
            sv_go="Start", all="All lab products", tag="Ad from the makers of this site", listen="Listen",
            strip="From DONIA Lab:", strip_sv="Request a digital service"),
 "fr": dict(pill="Du labo DONIA", h="Des outils intelligents par l'équipe de DoniaNova",
            p="Nous créons aussi des plateformes éducatives et des solutions numériques. Enseignants, directeurs, porteurs de projet : c'est pour vous.",
            go="Découvrir", sv_t="Demander un service", sv_p="Site, agent IA, système scolaire ou marketing : décrivez votre besoin en une minute.",
            sv_go="Commencer", all="Tous les produits du labo", tag="Annonce des créateurs du site", listen="Écouter",
            strip="Du labo DONIA :", strip_sv="Demander un service numérique"),
}

def block(lang):
    t = T[lang]
    cards = "".join(
        f'<a class="hl-card" href="{E(p.get("href_" + lang, p["href"]))}" target="_blank" rel="noopener" data-hl="{p["id"]}">'
        f'<i aria-hidden="true">{p["ic"]}</i><span><b>{E(p["name"])}</b><small>{E(p[lang])}</small>'
        + (f'<strong class="hl-price" dir="ltr">{E(p["price"])}</strong>' if p.get("price") else '') + '</span>'
        f'<em>{E(t["go"])} ↗</em></a>' for p in PRODUCTS)
    return (f'<section class="hl" id="donia-lab" aria-labelledby="hl-h"><div class="wrap"><div class="hl-box">'
            f'<div class="hl-top"><span class="hl-pill">✦ {E(t["pill"])}</span>'
            f'<button type="button" class="hl-say" data-say="#donia-lab" aria-label="{E(t["listen"])}">🔊</button></div>'
            f'<h2 id="hl-h">{E(t["h"])}</h2><p class="hl-p">{E(t["p"])}</p>'
            f'<div class="hl-grid">{cards}</div>'
            f'<div class="hl-foot"><a href="{E(ALL)}" target="_blank" rel="noopener">{E(t["all"])} ↗</a><small>{E(t["tag"])}</small></div>'
            f'</div></div></section>\n')

def strip(lang):
    t = T[lang]
    links = "".join(f'<a href="{E(p.get("href_" + lang, p["href"]))}" target="_blank" rel="noopener">{p["ic"]} {E(p["name"])}</a>' for p in PRODUCTS)
    return (f'<section class="hl-strip-s"><div class="wrap"><div class="hl-strip"><b>✦ {E(t["strip"])}</b>{links}'
            f'<small>{E(t["tag"])}</small></div></div></section>\n')

CSS = r"""
/* ---- house ads: من مختبر DONIA ---- */
.hl{padding-block:26px 8px}
.hl-box{position:relative;overflow:hidden;border-radius:24px;padding:24px;color:#EEF2FF;background:radial-gradient(60% 80% at 100% 0%,rgba(59,190,230,.22),transparent 60%),radial-gradient(50% 70% at 0% 100%,rgba(242,194,102,.16),transparent 60%),linear-gradient(150deg,#14224A,#0B1430 70%);border:1px solid rgba(242,194,102,.28);box-shadow:0 24px 50px -30px rgba(7,14,40,.8)}
.hl-top{display:flex;align-items:center;justify-content:space-between;gap:10px}
.hl-pill{display:inline-flex;align-items:center;gap:6px;padding:5px 12px;border-radius:999px;font-size:12.5px;font-weight:700;letter-spacing:.2px;color:#101634;background:linear-gradient(135deg,#F7D98D,#E6B95B)}
.hl-say{width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.08);color:#fff;cursor:pointer;font-size:15px}
.hl-say:hover,.hl-say.on{background:rgba(242,194,102,.25)}
.hl-box h2{margin:12px 0 6px;font-size:clamp(19px,2.2vw,24px);color:#fff;line-height:1.4}
.hl-p{margin:0 0 16px;opacity:.82;font-size:14.5px;line-height:1.75;max-width:62ch}
.hl-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.hl-card{display:flex;gap:12px;align-items:flex-start;padding:14px;border-radius:16px;text-decoration:none;color:inherit;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);transition:transform .25s,border-color .25s,background .25s}
.hl-card:hover,.hl-card:focus-visible{transform:translateY(-2px);border-color:rgba(242,194,102,.6);background:rgba(255,255,255,.09)}
.hl-card i{font-style:normal;flex:none;width:42px;height:42px;border-radius:12px;display:grid;place-items:center;font-size:20px;background:rgba(59,190,230,.16)}
.hl-card span{display:flex;flex-direction:column;gap:4px;flex:1;min-width:0}
.hl-card b{font-size:14.5px;color:#fff;letter-spacing:.2px}
.hl-card small{font-size:12.8px;line-height:1.6;opacity:.78}
.hl-card em{font-style:normal;flex:none;align-self:center;font-size:12.5px;font-weight:700;color:#F2CF7E;white-space:nowrap}
.hl-price{align-self:flex-start;margin-top:4px;padding:3px 10px;border-radius:999px;font-size:12.5px;font-weight:800;color:#101634;background:linear-gradient(135deg,#F7D98D,#E6B95B)}
.hl-sv{border-style:dashed;border-color:rgba(242,194,102,.45)}
.hl-sv i{background:rgba(242,194,102,.18)}
.hl-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin-top:14px;font-size:13px}
.hl-foot a{color:#9FDDF2;text-decoration:none;font-weight:600}.hl-foot a:hover{text-decoration:underline}
.hl-foot small{opacity:.55;font-size:11.5px}
.hl-strip-s{padding-block:18px 6px}
.hl-strip{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding:12px 14px;border-radius:16px;background:var(--surface);border:1px solid var(--line);font-size:13.5px}
.hl-strip b{color:var(--gold)}
.hl-strip a{padding:6px 12px;border-radius:999px;text-decoration:none;color:var(--ink);background:var(--gold-soft);font-weight:600;font-size:12.8px}
.hl-strip a:hover{outline:1px solid var(--gold)}
.hl-strip small{margin-inline-start:auto;color:var(--muted);font-size:11.5px}
@media (prefers-reduced-motion:reduce){.hl-card{transition:none}}
"""

JS = r"""
/* house ads: read-aloud button */
(function(){
var L=(document.documentElement.lang||'ar'),SP={ar:'ar-DZ',en:'en-US',fr:'fr-FR'}[L]||'ar';
function say(t,btn){if(!('speechSynthesis' in window)||!t)return;var s=speechSynthesis;if(s.speaking){s.cancel();if(btn)btn.classList.remove('on');return}
 var u=new SpeechSynthesisUtterance(t);u.lang=SP;var v=s.getVoices().filter(function(x){return x.lang&&x.lang.slice(0,2)===L})[0];if(v)u.voice=v;
 u.onend=u.onerror=function(){if(btn)btn.classList.remove('on')};if(btn)btn.classList.add('on');s.speak(u)}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.hl-say');if(!b)return;var el=document.querySelector(b.getAttribute('data-say'));
 if(!el)return;var t=[].map.call(el.querySelectorAll('h2,.hl-p,.hl-card b,.hl-card small'),function(n){return n.textContent}).join('. ');say(t,b)});
})();
"""

def apply(out):
    """Inject the block into home pages (before the closing «note» section) and a strip into guide pages."""
    n = 0
    NOTE = '<section><div class="wrap"><div class="note">'
    for lang in T:
        p = os.path.join(out, lang, "index.html")
        if os.path.exists(p):
            s = open(p, encoding="utf-8").read()
            if 'id="donia-lab"' not in s:
                b = block(lang)
                i = s.rfind(NOTE)
                s = (s[:i] + b + s[i:]) if i != -1 else s.replace("</main>", b + "</main>", 1)
                open(p, "w", encoding="utf-8").write(s); n += 1
        gdir = os.path.join(out, lang, "guides")
        for d, _, files in os.walk(gdir):
            if "index.html" not in files: continue
            p = os.path.join(d, "index.html"); s = open(p, encoding="utf-8").read()
            if "hl-strip" in s or "</main>" not in s: continue
            open(p, "w", encoding="utf-8").write(s.replace("</main>", strip(lang) + "</main>", 1)); n += 1
    print(f"house: «من مختبر DONIA» on {n} pages (3 languages)")
