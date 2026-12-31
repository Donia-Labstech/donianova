# -*- coding: utf-8 -*-
"""Wisal layer: the DONIA TAP «star card» running on DoniaNova itself.
Hooked at the end of build.py main() (one line: wisal.apply(OUT)), after pwa + house.
- A visitor may take a «star card». Nothing is stored before they tap «Get my card».
  The card lives only in their browser (localStorage); no account, no email, first name optional.
- The 8-point star lights one point per visit day, per new section explored (max 3 a day),
  per guide read, per share (once a day). 8 points = 1 full star; tiers Bronze (1), Silver (3), Gold (6).
- Perks that really exist: Bronze = shortcuts to your favourite sections; Silver = «Wisal's pick»,
  the best current deal from your sections on each return; Gold = the hunter's badge (shareable, with QR).
- Wisal, the return engine: a small bubble on the star when something new appeared since your last visit,
  and (only if the visitor agrees) a phone notification when a new daily comparison is out:
  local mode = Periodic Background Sync in the installed app / PWA (Chrome, Android app); quiet hours 23:00-07:00;
  sent near the visitor's usual visit hour when possible. Real web push switches on later when
  WISAL_VAPID_PUBLIC is set at build time and /api/wisal/ exists (see the report; not built yet).
- Writes /wisal.css + /wisal.js, adds push/periodic-sync handlers to sw.js, a band on the home pages,
  a section on the privacy page, and a «Powered by DONIA TAP» link.
Texts are written here in AR/EN/FR (after the French translation pass), so fr_dict.json is not needed."""
import os, re, json, html

E = lambda s: html.escape(s, quote=True)
TAP = "https://tap.donialabstech.online/?utm_source=donianova&utm_medium=wisal"
PUSH = {"key": os.environ.get("WISAL_VAPID_PUBLIC", ""), "api": "/api/wisal/"}
VER = "2"

T = {
 "ar": dict(
  chip="بطاقة النجمة", band_pill="جديد في DoniaNova", band_h="بطاقة النجمة: كل زيارة تضيء رأساً",
  band_p="ثماني رؤوس على نجمة مغاربية. تضيء رأساً كلما عدت، أو اكتشفت قسماً، أو قرأت دليلاً. ومعها «وِصال» يخبرك بالجديد إن أردت.",
  band_go="احصل على بطاقتك", band_note="مجانية · بلا حساب · تبقى في هاتفك",
  intro_h="خذ بطاقة النجمة", intro_p="بطاقة صغيرة تتذكر زياراتك وتكافئك عليها، من غير حساب ولا بريد.",
  b1="كل زيارة، وكل قسم جديد، وكل دليل تقرؤه يضيء رأساً من النجمة.",
  b2="ثمانية رؤوس تصنع نجمة. نجمة واحدة برونزية، ثلاث فضية، ست ذهبية.",
  b3="«وِصال» يخبرك بالعروض الجديدة، فقط إن وافقت على التنبيهات.",
  name_l="اسمك الأول (اختياري)", name_ph="مثلاً: أمين", mic="قل اسمك",
  take="احصل على بطاقتي", fine="تُحفظ في هاتفك فقط. لا نرسل شيئاً ولا نعرف من أنت. تحذفها متى شئت.",
  privacy="الخصوصية", powered="بتقنية DONIA TAP", close="إغلاق", listen="استمع",
  guest="زائر نوفا", lv0="نجمة ناشئة", lv1="برونزية", lv2="فضية", lv3="ذهبية",
  pts="نقطة", of="من", next="رؤوس حتى النجمة القادمة", full="نجمة كاملة", stars="نجوم",
  s_days="أيام زيارة", s_cats="أقسام", s_guides="أدلة",
  perks="ما تفتحه النجمة", p1="أقسامك المفضلة", p1d="اختصارات لأكثر الأقسام التي تزورها.",
  p2="اختيار وِصال", p2d="أفضل عرض حالي من أقسامك عند كل عودة.",
  p3="وسام الصيّاد", p3d="بطاقة ذهبية تشاركها مع رمز QR.",
  need="تُفتح عند المستوى", mycats="أقسامك", pick="اختيار وِصال لك", pick_none="لا عرض جديد من أقسامك الآن.",
  w_h="وِصال", w_p="تنبيه لطيف عند صدور مقارنة جديدة أو عرض جديد. مرة في اليوم على الأكثر، ولا شيء بين 11 ليلاً و7 صباحاً.",
  w_on="نبّهني بالجديد", w_test="جرّب تنبيهاً", w_best="أنسب وقت لك تقريباً",
  w_ok_bg="مفعّل. يصلك التنبيه حتى والموقع مغلق، في أنسب وقت لك قدر الإمكان.",
  w_ok_fg="مفعّل. سنخبرك بالجديد عند فتح الموقع. لتصلك التنبيهات والموقع مغلق، ثبّت تطبيق DoniaNova.",
  w_denied="التنبيهات محظورة في متصفحك. يمكنك السماح بها من إعدادات الموقع.",
  w_no="متصفحك لا يدعم التنبيهات. سنخبرك بالجديد هنا عند عودتك.",
  w_off="متوقف. لن يصلك أي تنبيه.",
  n_title="وِصال من DoniaNova", n_body="مقارنة جديدة صدرت اليوم:", n_test="هكذا يصلك تنبيه وِصال. لا أكثر من مرة في اليوم.",
  bub_d="وِصال: مقارنة اليوم جاهزة", bub_g="وِصال: دليل شراء جديد منذ زيارتك", bub_back="مرحباً بعودتك",
  plus="رأس جديد", share="شارك بطاقتي", flip="اقلب البطاقة", back_t="امسح لتأخذ بطاقتك في نوفا",
  sh_text="أجمع النجوم في DoniaNova، موقع أفضل عروض التقنية. خذ بطاقتك أنت أيضاً:", copied="نُسخ الرابط",
  dl="احذف بطاقتي", dl2="اضغط مرة ثانية للحذف النهائي", deleted="حُذفت بطاقتك وكل ما يتعلق بها من هاتفك.",
  badge="وسام الصيّاد", since="منذ", hello="أهلاً",
 ),
 "en": dict(
  chip="Star card", band_pill="New on DoniaNova", band_h="The star card: every visit lights a point",
  band_p="Eight points on a Maghrebi star. One lights up each time you come back, explore a section or read a guide. And «Wisal» tells you what's new, if you want.",
  band_go="Get your card", band_note="Free · no account · stays on your phone",
  intro_h="Take the star card", intro_p="A small card that remembers your visits and rewards them, with no account and no email.",
  b1="Every visit, every new section and every guide you read lights a point of the star.",
  b2="Eight points make a star. One star is Bronze, three Silver, six Gold.",
  b3="«Wisal» tells you about new deals, only if you allow notifications.",
  name_l="Your first name (optional)", name_ph="e.g. Amine", mic="Say your name",
  take="Get my card", fine="Kept on your phone only. We send nothing and don't know who you are. Delete it any time.",
  privacy="Privacy", powered="Powered by DONIA TAP", close="Close", listen="Listen",
  guest="Nova visitor", lv0="Rising star", lv1="Bronze", lv2="Silver", lv3="Gold",
  pts="points", of="of", next="points to the next star", full="full star", stars="stars",
  s_days="visit days", s_cats="sections", s_guides="guides",
  perks="What the star unlocks", p1="Your sections", p1d="Shortcuts to the sections you visit most.",
  p2="Wisal's pick", p2d="The best current deal from your sections each time you return.",
  p3="Hunter's badge", p3d="A gold card to share, with a QR code.",
  need="Unlocks at", mycats="Your sections", pick="Wisal's pick for you", pick_none="No new deal from your sections right now.",
  w_h="Wisal", w_p="A gentle heads-up when a new comparison or deal is out. Once a day at most, and nothing between 11 pm and 7 am.",
  w_on="Tell me what's new", w_test="Try a notification", w_best="Your usual time, roughly",
  w_ok_bg="On. Notifications reach you even when the site is closed, near your usual time when possible.",
  w_ok_fg="On. We'll show what's new when you open the site. To get notifications while it's closed, install the DoniaNova app.",
  w_denied="Notifications are blocked in your browser. You can allow them in the site settings.",
  w_no="Your browser doesn't support notifications. We'll show what's new here when you return.",
  w_off="Off. You won't get any notification.",
  n_title="Wisal from DoniaNova", n_body="A new comparison is out today:", n_test="This is how a Wisal notification looks. Never more than once a day.",
  bub_d="Wisal: today's comparison is ready", bub_g="Wisal: a new buying guide since your visit", bub_back="Welcome back",
  plus="New point", share="Share my card", flip="Flip the card", back_t="Scan to get your own Nova card",
  sh_text="I'm collecting stars on DoniaNova, the best tech deals site. Get your card too:", copied="Link copied",
  dl="Delete my card", dl2="Tap again to delete for good", deleted="Your card and everything about it is deleted from your phone.",
  badge="Hunter's badge", since="since", hello="Hi",
 ),
 "fr": dict(
  chip="Carte étoile", band_pill="Nouveau sur DoniaNova", band_h="La carte étoile : chaque visite allume une branche",
  band_p="Huit branches sur une étoile maghrébine. Une s'allume à chaque retour, chaque rubrique découverte, chaque guide lu. Et «Wisal» vous signale les nouveautés, si vous le voulez.",
  band_go="Obtenir ma carte", band_note="Gratuite · sans compte · reste sur votre téléphone",
  intro_h="Prenez la carte étoile", intro_p="Une petite carte qui se souvient de vos visites et les récompense, sans compte ni e-mail.",
  b1="Chaque visite, chaque nouvelle rubrique et chaque guide lu allume une branche de l'étoile.",
  b2="Huit branches font une étoile. Une étoile : Bronze, trois : Argent, six : Or.",
  b3="«Wisal» vous signale les nouvelles offres, seulement si vous acceptez les notifications.",
  name_l="Votre prénom (facultatif)", name_ph="ex. Amine", mic="Dites votre prénom",
  take="Obtenir ma carte", fine="Gardée sur votre téléphone uniquement. Nous n'envoyons rien et ne savons pas qui vous êtes. Supprimez-la quand vous voulez.",
  privacy="Confidentialité", powered="Propulsé par DONIA TAP", close="Fermer", listen="Écouter",
  guest="Visiteur Nova", lv0="Étoile naissante", lv1="Bronze", lv2="Argent", lv3="Or",
  pts="points", of="sur", next="branches avant la prochaine étoile", full="étoile complète", stars="étoiles",
  s_days="jours de visite", s_cats="rubriques", s_guides="guides",
  perks="Ce que l'étoile débloque", p1="Vos rubriques", p1d="Des raccourcis vers les rubriques que vous visitez le plus.",
  p2="Le choix de Wisal", p2d="La meilleure offre du moment dans vos rubriques, à chaque retour.",
  p3="Insigne du chasseur", p3d="Une carte dorée à partager, avec un QR code.",
  need="Débloqué au niveau", mycats="Vos rubriques", pick="Le choix de Wisal pour vous", pick_none="Pas de nouvelle offre dans vos rubriques pour l'instant.",
  w_h="Wisal", w_p="Un rappel discret quand une nouvelle comparaison ou offre sort. Une fois par jour au plus, et rien entre 23 h et 7 h.",
  w_on="Prévenez-moi des nouveautés", w_test="Essayer une notification", w_best="Votre heure habituelle, environ",
  w_ok_bg="Activé. Les notifications arrivent même site fermé, près de votre heure habituelle si possible.",
  w_ok_fg="Activé. Nous affichons les nouveautés à l'ouverture du site. Pour les recevoir site fermé, installez l'application DoniaNova.",
  w_denied="Les notifications sont bloquées dans votre navigateur. Autorisez-les dans les réglages du site.",
  w_no="Votre navigateur ne gère pas les notifications. Les nouveautés s'afficheront ici à votre retour.",
  w_off="Désactivé. Aucune notification.",
  n_title="Wisal de DoniaNova", n_body="Nouvelle comparaison aujourd'hui :", n_test="Voici une notification Wisal. Jamais plus d'une fois par jour.",
  bub_d="Wisal : la comparaison du jour est prête", bub_g="Wisal : un nouveau guide d'achat depuis votre visite", bub_back="Bon retour",
  plus="Nouvelle branche", share="Partager ma carte", flip="Retourner la carte", back_t="Scannez pour avoir votre carte Nova",
  sh_text="Je collectionne les étoiles sur DoniaNova, le site des meilleures offres tech. Prenez votre carte :", copied="Lien copié",
  dl="Supprimer ma carte", dl2="Touchez encore pour supprimer définitivement", deleted="Votre carte et tout ce qui la concerne sont supprimés de votre téléphone.",
  badge="Insigne du chasseur", since="depuis", hello="Bonjour",
 ),
}

def star_svg(lit=0, uid="b", label=""):
    """Static 8-point star for the home band (same geometry as the JS one)."""
    import math
    R, r, cx, cy, k = 48, 48 * .58, 50, 50, ""
    P = lambda a, rad: f"{cx + rad * math.cos(a):.2f},{cy + rad * math.sin(a):.2f}"
    for i in range(8):
        a = -math.pi / 2 + i * 2 * math.pi / 8
        on = i < lit
        k += (f'<polygon style="--i:{i}" points="{cx},{cy} {P(a - math.pi / 8, r)} {P(a, R)} {P(a + math.pi / 8, r)}" '
              f'fill="{"url(#wg" + uid + ")" if on else "rgba(246,217,138,.07)"}" stroke="{"#F6D98A" if on else "rgba(246,217,138,.5)"}" stroke-width=".7" stroke-linejoin="round"/>')
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="wg{uid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#F9E3A3"/><stop offset=".55" stop-color="#E6B035"/><stop offset="1" stop-color="#B9861C"/></linearGradient></defs>'
            f'{k}<circle cx="50" cy="50" r="{r * .62:.2f}" fill="#0A1A3F" stroke="rgba(246,217,138,.55)" stroke-width=".8"/>'
            + (f'<text x="50" y="50" text-anchor="middle" dominant-baseline="central" fill="#F6D98A" font-size="12" font-weight="700">{E(label)}</text>' if label else "")
            + '</svg>')

def band(lang):
    t = T[lang]
    return (f'<section class="ws-band" id="star-card" aria-labelledby="ws-band-h"><div class="wrap"><div class="ws-bbox">'
            f'<div class="ws-bstar ws-demo">{star_svg(0, "band" + lang)}</div>'
            f'<div class="ws-btx"><span class="ws-pill">✦ {E(t["band_pill"])}</span><h2 id="ws-band-h">{E(t["band_h"])}</h2>'
            f'<p>{E(t["band_p"])}</p><div class="ws-bact"><button type="button" class="ws-go" data-ws-open>{E(t["band_go"])}</button>'
            f'<small>{E(t["band_note"])}</small></div>'
            f'<a class="ws-pow" href="{E(TAP)}" target="_blank" rel="noopener">{E(t["powered"])} ↗</a></div>'
            f'</div></div></section>\n')

PRIVACY = {
 "ar": ("بطاقة النجمة ووِصال", [
   "بطاقة النجمة اختيارية. لا يُحفظ أي شيء قبل أن تضغط «احصل على بطاقتي».",
   "تُحفظ البطاقة في متصفحك فقط: اسمك الأول إن كتبته، أيام زيارتك، الأقسام والأدلة التي فتحتها، والساعة التي تزور فيها عادة. لا تُرسل إلينا ولا إلى أي طرف آخر.",
   "تنبيهات وِصال لا تعمل إلا إذا فعّلتها ووافقت عليها في متصفحك. يتحقق هاتفك بنفسه من وجود مقارنة جديدة، مرة في اليوم على الأكثر، ولا تنبيه بين 11 ليلاً و7 صباحاً.",
   "تحذف البطاقة وكل ما يتعلق بها من زر «احذف بطاقتي»، أو بمسح بيانات الموقع من متصفحك."]),
 "en": ("Star card and Wisal", [
   "The star card is optional. Nothing is stored before you tap «Get my card».",
   "The card is kept in your browser only: your first name if you type it, your visit days, the sections and guides you opened, and the hour you usually visit. It is not sent to us or anyone else.",
   "Wisal notifications work only if you switch them on and allow them in your browser. Your phone itself checks for a new comparison, at most once a day, and never between 11 pm and 7 am.",
   "Delete the card and everything about it with «Delete my card», or by clearing the site's data in your browser."]),
 "fr": ("Carte étoile et Wisal", [
   "La carte étoile est facultative. Rien n'est enregistré avant que vous touchiez «Obtenir ma carte».",
   "La carte reste dans votre navigateur uniquement : votre prénom si vous l'écrivez, vos jours de visite, les rubriques et guides ouverts et votre heure de visite habituelle. Rien ne nous est envoyé, ni à personne.",
   "Les notifications Wisal ne fonctionnent que si vous les activez et les autorisez dans votre navigateur. Votre téléphone vérifie lui-même s'il y a une nouvelle comparaison, une fois par jour au plus, jamais entre 23 h et 7 h.",
   "Supprimez la carte et tout ce qui la concerne avec «Supprimer ma carte», ou en effaçant les données du site dans votre navigateur."]),
}

def privacy_html():
    out = '<section id="wisal" style="margin-top:32px">'
    for lang in ("ar", "en", "fr"):
        h, items = PRIVACY[lang]
        d = ' dir="ltr"' if lang != "ar" else ""
        out += f'<div lang="{lang}"{d}><h2>{E(h)}</h2><ul>' + "".join(f"<li>{E(x)}</li>" for x in items) + "</ul></div>"
    return out + "</section>"

SW_ADD = r"""
/* ---- Wisal (DONIA TAP star card): reminders. Only runs if the visitor switched them on. ---- */
const WSC='dn-wisal',WSK='/__wisal/state';
async function wsGet(){try{const c=await caches.open(WSC);const r=await c.match(WSK);return r?await r.json():null}catch(e){return null}}
async function wsPut(s){try{const c=await caches.open(WSC);await c.put(WSK,new Response(JSON.stringify(s),{headers:{'content-type':'application/json'}}))}catch(e){}}
async function wsCheck(){const s=await wsGet();if(!s||!s.notify)return;const n=new Date(),h=n.getHours(),today=n.toISOString().slice(0,10);
 if(s.sent===today||h>=23||h<7)return;
 if(s.hour!=null){const d=Math.min(Math.abs(h-s.hour),24-Math.abs(h-s.hour));if(d>3&&(s.skips||0)<2){s.skips=(s.skips||0)+1;await wsPut(s);return}}
 let t=null;try{const r=await fetch('/api/today/');if(r.ok)t=await r.json()}catch(e){}
 if(!t||!t.day||!t.niche||t.day===s.day)return;
 const nm=((t.names&&t.names[s.lang])||[])[+t.wi||0]||'';
 await self.registration.showNotification(s.T.title,{body:(s.T.body+' '+nm).trim(),icon:'/img/app/icon-192.png',badge:'/img/app/icon-96.png',tag:'wisal',lang:s.lang,dir:s.lang==='ar'?'rtl':'ltr',data:{url:'/'+s.lang+'/c/'+t.niche+'/?from=wisal'}});
 s.day=t.day;s.sent=today;s.skips=0;await wsPut(s)}
self.addEventListener('periodicsync',e=>{if(e.tag==='wisal')e.waitUntil(wsCheck())});
self.addEventListener('push',e=>{let d=null;try{d=e.data?e.data.json():null}catch(x){}
 e.waitUntil(d&&d.title?self.registration.showNotification(d.title,{body:d.body||'',icon:'/img/app/icon-192.png',badge:'/img/app/icon-96.png',tag:'wisal',data:{url:d.url||'/'}}):wsCheck())});
self.addEventListener('notificationclick',e=>{e.notification.close();const u=(e.notification.data&&e.notification.data.url)||'/';
 e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(w=>{for(const c of w){if('focus' in c){c.navigate(u);return c.focus()}}return clients.openWindow(u)}))});
"""

CSS = r"""
/* ---- Wisal / star card (DONIA TAP on DoniaNova) ---- */
.ws-chip{position:fixed;inset-inline-start:max(16px,env(safe-area-inset-left,0px));bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:56;width:54px;height:54px;border-radius:50%;border:1px solid rgba(246,217,138,.55);padding:6px;cursor:pointer;
 background:radial-gradient(circle at 30% 25%,#1E3470,#0A1A3F 70%);box-shadow:0 14px 30px -12px rgba(5,12,40,.8),0 0 0 4px rgba(246,217,138,.08);transform:scale(.4) rotate(-40deg);opacity:0;pointer-events:none;transition:transform .55s cubic-bezier(.2,1.4,.4,1),opacity .35s}
.ws-chip.in{transform:none;opacity:1;pointer-events:auto}
.ws-chip svg{width:100%;height:100%;display:block}
.ws-chip:hover{box-shadow:0 14px 30px -12px rgba(5,12,40,.8),0 0 0 6px rgba(246,217,138,.18)}
.ws-chip:focus-visible{outline:3px solid #F6D98A;outline-offset:3px}
.ws-chip .ws-dot{position:absolute;top:2px;inset-inline-end:2px;width:12px;height:12px;border-radius:50%;background:#3DD6F5;border:2px solid #0A1A3F;display:none}
.ws-chip.news .ws-dot{display:block;animation:wsPing 1.8s infinite}
.ws-chip .ws-plus{position:absolute;inset-inline-start:50%;top:-8px;transform:translate(-50%,0);font:700 12px/1 var(--f-body,system-ui);color:#101634;background:linear-gradient(135deg,#F9E3A3,#E6B035);padding:4px 8px;border-radius:999px;white-space:nowrap;opacity:0;pointer-events:none}
[dir=rtl] .ws-chip .ws-plus{transform:translate(50%,0)}
.ws-chip .ws-plus.go{animation:wsPlus 2.2s ease forwards}
.ws-bub{position:fixed;inset-inline-start:max(16px,env(safe-area-inset-left,0px));bottom:calc(148px + env(safe-area-inset-bottom,0px));z-index:56;max-width:min(300px,calc(100vw - 32px));padding:11px 14px;border-radius:16px;
 background:#0E1D45;color:#EEF2FF;border:1px solid rgba(246,217,138,.35);box-shadow:0 18px 40px -18px rgba(3,8,30,.9);font:500 13.5px/1.6 var(--f-body,system-ui);text-decoration:none;display:flex;gap:10px;align-items:center;
 transform:translateY(10px);opacity:0;pointer-events:none;transition:.35s}
.ws-bub.in{transform:none;opacity:1;pointer-events:auto}
.ws-bub b{color:#F6D98A;font-weight:700;display:block}
.ws-bub img{width:42px;height:42px;border-radius:10px;object-fit:cover;flex:none;background:#fff}
@media (max-width:760px){.ws-chip{bottom:calc(154px + env(safe-area-inset-bottom,0px));inset-inline-start:12px;width:48px;height:48px}.ws-bub{bottom:calc(212px + env(safe-area-inset-bottom,0px))}.ws-toast{bottom:calc(160px + env(safe-area-inset-bottom,0px))}}
@keyframes wsPing{0%{box-shadow:0 0 0 0 rgba(61,214,245,.7)}80%,100%{box-shadow:0 0 0 10px rgba(61,214,245,0)}}
@keyframes wsPlus{0%{opacity:0;top:0}15%{opacity:1;top:-14px}75%{opacity:1;top:-20px}100%{opacity:0;top:-26px}}
@keyframes wsPop{0%{transform:scale(.6);opacity:.3}60%{transform:scale(1.18)}100%{transform:scale(1);opacity:1}}
@keyframes wsGlow{0%,100%{filter:drop-shadow(0 0 0 rgba(246,217,138,0))}50%{filter:drop-shadow(0 0 6px rgba(246,217,138,.75))}}
@keyframes wsDemo{0%,8%{fill:rgba(246,217,138,.07)}14%,86%{fill:#E6B035}100%{fill:rgba(246,217,138,.07)}}
@keyframes wsSpin{to{transform:rotate(360deg)}}
@keyframes wsShine{0%{transform:translateX(-120%) skewX(-18deg)}60%,100%{transform:translateX(220%) skewX(-18deg)}}
polygon.ws-new{transform-origin:50% 50%;transform-box:view-box;animation:wsPop .8s cubic-bezier(.2,1.4,.4,1) both,wsGlow 1.6s .8s 2}

/* home band */
.ws-band{padding-block:26px 6px}
.ws-bbox{position:relative;overflow:hidden;display:grid;grid-template-columns:minmax(120px,190px) 1fr;gap:26px;align-items:center;padding:26px;border-radius:26px;color:#EEF2FF;
 background:radial-gradient(70% 90% at 0% 0%,rgba(61,214,245,.16),transparent 60%),radial-gradient(60% 80% at 100% 100%,rgba(242,194,102,.18),transparent 60%),linear-gradient(160deg,#0F2152,#081332 75%);border:1px solid rgba(246,217,138,.26)}
.ws-bbox::before{content:"";position:absolute;inset:0;background:repeating-conic-gradient(from 22.5deg at 18% 50%,rgba(246,217,138,.05) 0 11.25deg,transparent 11.25deg 22.5deg);pointer-events:none;mask:radial-gradient(circle at 18% 50%,#000 0,transparent 60%)}
.ws-bstar{position:relative;aspect-ratio:1;max-width:190px;width:100%;justify-self:center;animation:wsSpin 60s linear infinite}
.ws-bstar svg{width:100%;height:100%;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45))}
.ws-demo polygon{animation:wsDemo 8s infinite;animation-delay:calc(var(--i) * .7s)}
.ws-btx{position:relative}
.ws-pill{display:inline-flex;padding:5px 12px;border-radius:999px;font-size:12.5px;font-weight:700;color:#101634;background:linear-gradient(135deg,#F7D98D,#E6B95B)}
.ws-btx h2{margin:12px 0 8px;font-size:clamp(20px,2.5vw,28px);line-height:1.35;color:#fff}
.ws-btx p{margin:0 0 16px;opacity:.84;line-height:1.8;font-size:15px;max-width:60ch}
.ws-bact{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px}
.ws-bact small{opacity:.65;font-size:12.5px}
.ws-go{border:0;cursor:pointer;padding:12px 22px;border-radius:999px;font:700 15px var(--f-body,system-ui);color:#101634;background:linear-gradient(135deg,#F9E3A3,#E6B035);box-shadow:0 12px 26px -12px rgba(230,176,53,.8);position:relative;overflow:hidden}
.ws-go::after{content:"";position:absolute;inset:0;width:40%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);animation:wsShine 3.6s 1.2s infinite}
.ws-go:hover{filter:brightness(1.05)}.ws-go:focus-visible{outline:3px solid #fff;outline-offset:3px}
.ws-pow{display:inline-block;margin-top:14px;font-size:12px;color:#9FDDF2;text-decoration:none;opacity:.8}.ws-pow:hover{text-decoration:underline;opacity:1}
@media (max-width:640px){.ws-bbox{grid-template-columns:1fr;text-align:center;padding:22px 18px}.ws-bstar{max-width:130px}.ws-bact{justify-content:center}.ws-btx p{margin-inline:auto}}

/* sheet */
.ws-veil{position:fixed;inset:0;z-index:118;background:rgba(3,8,26,.62);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);opacity:0;transition:opacity .3s}
.ws-veil.in{opacity:1}
.ws-sheet{scrollbar-width:thin;scrollbar-color:rgba(246,217,138,.35) transparent;position:fixed;z-index:119;inset-inline:0;bottom:0;max-height:92vh;overflow:auto;overscroll-behavior:contain;border-radius:28px 28px 0 0;padding:20px 18px calc(22px + env(safe-area-inset-bottom,0px));color:#EEF2FF;
 background:radial-gradient(80% 50% at 50% 0%,rgba(61,214,245,.12),transparent 70%),linear-gradient(180deg,#0E1F4C,#070F2A);border:1px solid rgba(246,217,138,.22);border-bottom:0;font-family:var(--f-body,system-ui);
 transform:translateY(105%);transition:transform .45s cubic-bezier(.2,.9,.25,1)}
.ws-sheet.in{transform:none}
@media (min-width:760px){.ws-sheet{inset-inline:auto;left:50%;bottom:auto;top:50%;width:min(560px,calc(100vw - 40px));border-radius:28px;border-bottom:1px solid rgba(246,217,138,.22);transform:translate(-50%,-46%) scale(.96);opacity:0;transition:transform .4s cubic-bezier(.2,.9,.25,1),opacity .3s}
 .ws-sheet.in{transform:translate(-50%,-50%);opacity:1}}
.ws-grab{width:44px;height:5px;border-radius:9px;background:rgba(255,255,255,.22);margin:-6px auto 12px}
@media (min-width:760px){.ws-grab{display:none}}
.ws-top{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}
.ws-top b{font-size:13px;letter-spacing:.3px;color:#F6D98A}
.ws-ib{width:38px;height:38px;border-radius:50%;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);color:#fff;cursor:pointer;font-size:16px;display:inline-grid;place-items:center}
.ws-ib:hover,.ws-ib.on{background:rgba(246,217,138,.22)}.ws-ib:focus-visible{outline:2px solid #F6D98A;outline-offset:2px}
.ws-sheet h3{margin:4px 0 6px;font-size:22px;color:#fff;line-height:1.35}
.ws-lead{margin:0 0 14px;opacity:.82;line-height:1.75;font-size:14.5px}
.ws-hero{width:150px;margin:6px auto 14px}
.ws-list{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:10px}
.ws-list li{display:flex;gap:10px;align-items:flex-start;font-size:14px;line-height:1.7;padding:10px 12px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08)}
.ws-list li i{font-style:normal;flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;font-size:13px;color:#101634;background:linear-gradient(135deg,#F9E3A3,#E6B035);font-weight:800}
.ws-field{display:grid;gap:6px;margin-bottom:14px}
.ws-field label{font-size:13px;opacity:.85}
.ws-in{display:flex;gap:8px}
.ws-in input{flex:1;min-width:0;padding:12px 14px;border-radius:14px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);color:#fff;font:500 15px var(--f-body,system-ui)}
.ws-in input:focus{outline:2px solid #F6D98A;outline-offset:1px}
.ws-in .ws-ib{width:46px;height:46px;border-radius:14px}
.ws-ib.rec{background:#C2413A;animation:wsPing 1.4s infinite}
.ws-go.wide{width:100%;padding:14px}
.ws-fine{margin:10px 0 0;font-size:12px;opacity:.62;line-height:1.7;text-align:center}
.ws-foot{display:flex;justify-content:center;gap:14px;flex-wrap:wrap;margin-top:12px;font-size:12px}
.ws-foot a{color:#9FDDF2;text-decoration:none;opacity:.85}.ws-foot a:hover{text-decoration:underline}

/* the card */
.ws-stage{perspective:1100px;margin:6px 0 16px}
.ws-card{position:relative;aspect-ratio:1.586;border-radius:22px;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.2,.9,.25,1);will-change:transform}
.ws-card.flip{transform:rotateY(180deg)!important}
.ws-face{position:absolute;inset:0;border-radius:22px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden;padding:18px;display:flex;gap:16px;align-items:center;
 background:radial-gradient(90% 120% at 100% 0%,rgba(61,214,245,.22),transparent 55%),radial-gradient(80% 100% at 0% 100%,rgba(242,194,102,.22),transparent 55%),linear-gradient(135deg,#132A66,#0A1A3F 60%,#070F2A);
 border:1px solid rgba(246,217,138,.45);box-shadow:0 30px 50px -28px rgba(0,0,0,.9),inset 0 1px 0 rgba(255,255,255,.12)}
.ws-face::before{content:"";position:absolute;inset:0;background:repeating-conic-gradient(from 22.5deg at 85% 15%,rgba(246,217,138,.06) 0 11.25deg,transparent 11.25deg 22.5deg);mask:radial-gradient(circle at 85% 15%,#000,transparent 70%);pointer-events:none}
.ws-face::after{content:"";position:absolute;inset:-40%;background:linear-gradient(115deg,transparent 40%,rgba(255,255,255,.16) 50%,transparent 60%);transform:translateX(var(--sx,0%));pointer-events:none;transition:transform .2s}
.ws-face.back{transform:rotateY(180deg);justify-content:center;flex-direction:column;text-align:center;gap:8px}
.ws-cstar{flex:0 0 42%;aspect-ratio:1;position:relative;z-index:1}
.ws-cstar svg{width:100%;height:100%;filter:drop-shadow(0 10px 18px rgba(0,0,0,.5))}
.ws-cinfo{position:relative;z-index:1;display:flex;flex-direction:column;gap:4px;min-width:0}
.ws-cinfo small{font-size:11px;letter-spacing:.6px;text-transform:uppercase;color:#9FB0D6}
.ws-cname{font-size:clamp(17px,4.6vw,22px);font-weight:700;color:#fff;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ws-tier{align-self:flex-start;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:800;color:#101634;background:linear-gradient(135deg,#F9E3A3,#E6B035)}
.ws-tier.t0{background:rgba(255,255,255,.14);color:#EEF2FF}.ws-tier.t1{background:linear-gradient(135deg,#E9B48A,#A8653A);color:#fff}.ws-tier.t2{background:linear-gradient(135deg,#F2F5FA,#A9B4C6)}
.ws-prog{font-size:12.5px;opacity:.85;line-height:1.5}
.ws-brand{position:absolute;inset-inline-end:16px;bottom:12px;font-size:10.5px;letter-spacing:1.2px;color:rgba(246,217,138,.75);font-weight:700;z-index:1}
.ws-qr{width:42%;max-width:130px;background:#fff;border-radius:12px;padding:6px;z-index:1;aspect-ratio:1;display:grid;place-items:center;color:#0A1A3F;font-size:11px}
.ws-qr svg{width:100%;height:100%}
.ws-face.back p{margin:0;font-size:12.5px;opacity:.85;z-index:1}
.ws-row{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:-4px 0 16px}
.ws-sm{border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);color:#fff;cursor:pointer;padding:9px 14px;border-radius:999px;font:600 13px var(--f-body,system-ui)}
.ws-sm:hover{background:rgba(255,255,255,.12)}.ws-sm:focus-visible{outline:2px solid #F6D98A;outline-offset:2px}
.ws-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:16px}
.ws-stats div{padding:10px;border-radius:14px;text-align:center;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08)}
.ws-stats b{display:block;font-size:20px;color:#F6D98A}.ws-stats span{font-size:12px;opacity:.75}
.ws-h4{margin:18px 0 10px;font-size:14px;color:#F6D98A;letter-spacing:.2px}
.ws-perks{display:grid;gap:8px}
.ws-perk{display:flex;gap:12px;align-items:center;padding:11px 12px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08)}
.ws-perk i{font-style:normal;flex:none;width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:rgba(246,217,138,.14);font-size:16px}
.ws-perk div{flex:1;min-width:0}.ws-perk b{display:block;font-size:14px}.ws-perk small{font-size:12.5px;opacity:.72;line-height:1.6}
.ws-perk em{font-style:normal;font-size:11.5px;opacity:.7;white-space:nowrap}
.ws-perk.lock{opacity:.55}.ws-perk.lock i{filter:grayscale(1)}
.ws-perk.open{border-color:rgba(246,217,138,.45)}
.ws-cats{display:flex;flex-wrap:wrap;gap:8px}
.ws-cats a{padding:8px 13px;border-radius:999px;text-decoration:none;color:#101634;background:linear-gradient(135deg,#F9E3A3,#E6B035);font-size:13px;font-weight:700}
.ws-pick{display:flex;gap:12px;align-items:center;padding:10px;border-radius:16px;text-decoration:none;color:inherit;background:rgba(61,214,245,.08);border:1px solid rgba(61,214,245,.3)}
.ws-pick img{width:62px;height:62px;border-radius:12px;object-fit:cover;background:#fff;flex:none}
.ws-pick b{display:block;font-size:13.5px;line-height:1.5;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ws-pick span{font-size:13px;color:#F6D98A;font-weight:700}
.ws-wis{padding:14px;border-radius:18px;background:linear-gradient(135deg,rgba(61,214,245,.1),rgba(246,217,138,.06));border:1px solid rgba(61,214,245,.25)}
.ws-wis p{margin:0 0 10px;font-size:13.5px;opacity:.85;line-height:1.7}
.ws-tg{display:flex;align-items:center;justify-content:space-between;gap:12px;font-weight:700;font-size:14.5px;cursor:pointer}
.ws-tg input{appearance:none;-webkit-appearance:none;width:50px;height:30px;border-radius:999px;background:rgba(255,255,255,.18);position:relative;cursor:pointer;flex:none;transition:background .25s}
.ws-tg input::after{content:"";position:absolute;top:3px;inset-inline-start:3px;width:24px;height:24px;border-radius:50%;background:#fff;transition:inset-inline-start .25s}
.ws-tg input:checked{background:linear-gradient(135deg,#3DD6F5,#1E9BD0)}.ws-tg input:checked::after{inset-inline-start:23px}
.ws-tg input:focus-visible{outline:2px solid #F6D98A;outline-offset:2px}
.ws-st{margin:10px 0 0;font-size:12.5px;opacity:.8;line-height:1.7}
.ws-wrow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:10px}
.ws-wrow small{opacity:.75;font-size:12.5px}
.ws-del{margin-top:18px;text-align:center}
.ws-del button{background:none;border:0;color:#FF9C94;cursor:pointer;font:600 13px var(--f-body,system-ui);text-decoration:underline;padding:6px}
.ws-del button.sure{color:#fff;background:#C2413A;border-radius:999px;text-decoration:none;padding:8px 16px}
.ws-toast{position:fixed;left:50%;bottom:calc(96px + env(safe-area-inset-bottom,0px));transform:translate(-50%,10px);z-index:130;padding:10px 16px;border-radius:999px;background:#0E1D45;color:#fff;border:1px solid rgba(246,217,138,.4);font:600 13px var(--f-body,system-ui);opacity:0;transition:.3s;pointer-events:none;max-width:calc(100vw - 32px);text-align:center}
.ws-toast.in{opacity:1;transform:translate(-50%,0)}
@media (prefers-reduced-motion:reduce){.ws-chip,.ws-bub,.ws-sheet,.ws-veil,.ws-card,.ws-toast{transition:none!important}.ws-bstar,.ws-demo polygon,.ws-go::after,.ws-chip .ws-dot,polygon.ws-new,.ws-ib.rec{animation:none!important}.ws-demo polygon:nth-child(-n+3){fill:#E6B035}}
@media print{.ws-chip,.ws-bub,.ws-band,.ws-sheet,.ws-veil{display:none!important}}
"""

JS = r"""
/* Wisal / star card (DONIA TAP on DoniaNova). Nothing is stored before the visitor takes a card. */
(function(){try{
var LG=(document.documentElement.lang||'ar').slice(0,2);if(!WS_T[LG])LG='ar';var T=WS_T[LG],K='dn-wisal',DAY=864e5;
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
var $=function(s,r){return(r||document).querySelector(s)},esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
function ld(){try{return JSON.parse(localStorage.getItem(K)||'null')}catch(e){return null}}
function sv(s){try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}}
function dkey(d){d=d||new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
var today=dkey(),S=ld(),earned=0;
/* ---- the star ---- */
var SID=0;
function star(lit,o){o=o||{};var R=48,r=R*.58,cx=50,cy=50,k='',id='wsg'+(++SID);
 function P(a,rad){return(cx+rad*Math.cos(a)).toFixed(2)+','+(cy+rad*Math.sin(a)).toFixed(2)}
 for(var i=0;i<8;i++){var a=-Math.PI/2+i*Math.PI/4,on=i<lit,nw=o.pop&&on&&i>=lit-o.pop;
  k+='<polygon'+(nw?' class="ws-new"':'')+' points="'+cx+','+cy+' '+P(a-Math.PI/8,r)+' '+P(a,R)+' '+P(a+Math.PI/8,r)+'" fill="'+(on?'url(#'+id+')':'rgba(246,217,138,.07)')+'" stroke="'+(on?'#F6D98A':'rgba(246,217,138,.5)')+'" stroke-width=".7" stroke-linejoin="round"/>'}
 return '<svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F9E3A3"/><stop offset=".55" stop-color="#E6B035"/><stop offset="1" stop-color="#B9861C"/></linearGradient></defs>'+k
  +'<circle cx="50" cy="50" r="'+(r*.62).toFixed(2)+'" fill="#0A1A3F" stroke="rgba(246,217,138,.55)" stroke-width=".8"/>'
  +(o.label!=null&&o.label!==''?'<text x="50" y="50" text-anchor="middle" dominant-baseline="central" fill="#F6D98A" font-family="Readex Pro,sans-serif" font-size="'+(o.fs||13)+'" font-weight="700">'+esc(o.label)+'</text>':'')+'</svg>'}
function tier(s){var st=Math.floor(s.pts/8);return st>=6?3:st>=3?2:st>=1?1:0}
var TN=[T.lv0,T.lv1,T.lv2,T.lv3],TNEED=[0,1,3,6];
/* ---- earning points (only with a card) ---- */
function earn(n){S.pts+=n;earned+=n}
function track(){
 var p=location.pathname,m,ch=false;
 if(S.days.indexOf(today)<0){S.days.push(today);if(S.days.length>90)S.days.shift();earn(1);S.prev=S.last||'';S.last=today;S.dc=0;ch=true}
 var h=new Date().getHours();S.hours[h]=(S.hours[h]||0)+1;
 if((m=p.match(/^\/(ar|en|fr)\/c\/([a-z0-9-]+)\/?$/))){var n=m[2],h1=$('h1');
  var c=S.cats[n]||(S.cats[n]={n:0,d:''});c.n++;if(h1)c.t=(h1.textContent||'').replace(/[^\p{L}\p{N}\s'&.-]/gu,'').trim().slice(0,40);
  if(c.d!==today&&(S.dc||0)<3){c.d=today;S.dc=(S.dc||0)+1;earn(1)}ch=true}
 if((m=p.match(/^\/(ar|en|fr)\/guides\/([a-z0-9-]+)\/?$/))&&S.guides.indexOf(m[2])<0){S.guides.push(m[2]);earn(1);ch=true}
 sv(S);return ch}
function topCats(n){return Object.keys(S.cats).map(function(k){return[k,S.cats[k]]}).sort(function(a,b){return b[1].n-a[1].n}).slice(0,n||3)}
function bestHour(){var b=null,v=0;for(var h in S.hours)if(S.hours[h]>v){v=S.hours[h];b=+h}return b}
/* ---- the service worker side (reminders) ---- */
function swState(){if(!('caches' in window)||!S)return Promise.resolve();
 return caches.open('dn-wisal').then(function(c){return c.match('/__wisal/state').then(function(r){return r?r.json():{}}).then(function(o){
  o.notify=!!S.notify;o.lang=LG;o.hour=bestHour();o.T={title:T.n_title,body:T.n_body};
  return c.put('/__wisal/state',new Response(JSON.stringify(o),{headers:{'content-type':'application/json'}}))})}).catch(function(){})}
function reg(){return('serviceWorker' in navigator)?navigator.serviceWorker.ready:Promise.reject()}
function bgSync(on){return reg().then(function(r){if(!r.periodicSync)return false;
 if(!on)return r.periodicSync.unregister('wisal').then(function(){return false});
 return(navigator.permissions?navigator.permissions.query({name:'periodic-background-sync'}).then(function(p){return p.state==='granted'}).catch(function(){return false}):Promise.resolve(false))
  .then(function(ok){if(!ok)return false;return r.periodicSync.register('wisal',{minInterval:12*36e5}).then(function(){return true})})}).catch(function(){return false})}
function pushSub(on){if(!WS_PUSH.key)return Promise.resolve(false);return reg().then(function(r){if(!r.pushManager)return false;
 return r.pushManager.getSubscription().then(function(s){
  if(!on){if(s){var ep=s.endpoint;return s.unsubscribe().then(function(){fetch(WS_PUSH.api,{method:'DELETE',headers:{'content-type':'application/json'},body:JSON.stringify({endpoint:ep})}).catch(function(){});return false})}return false}
  function b64(k){var p='='.repeat((4-k.length%4)%4),s=atob((k+p).replace(/-/g,'+').replace(/_/g,'/')),a=new Uint8Array(s.length);for(var i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return a}
  return(s?Promise.resolve(s):r.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:b64(WS_PUSH.key)})).then(function(sub){
   return fetch(WS_PUSH.api,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({sub:sub,lang:LG,hour:bestHour()})}).then(function(x){return x.ok})})})}).catch(function(){return false})}
/* ---- UI: chip ---- */
var chip=document.createElement('button');chip.type='button';chip.className='ws-chip';chip.setAttribute('aria-haspopup','dialog');
function paintChip(pop){var lit=S?S.pts%8:0;if(S&&lit===0&&S.pts>0&&pop)lit=8;
 chip.setAttribute('aria-label',T.chip+(S?' · '+TN[tier(S)]+' · '+(S.pts%8)+'/8':''));
 chip.innerHTML=star(S?lit:0,{pop:pop})+'<span class="ws-dot" aria-hidden="true"></span><span class="ws-plus" aria-hidden="true">+'+earned+' '+esc(T.plus)+'</span>'}
document.body.appendChild(chip);
function showChip(){chip.classList.add('in')}
/* ---- toast ---- */
var toastEl;function toast(t){if(!toastEl){toastEl=document.createElement('div');toastEl.className='ws-toast';toastEl.setAttribute('role','status');document.body.appendChild(toastEl)}
 toastEl.textContent=t;toastEl.classList.add('in');clearTimeout(toastEl._t);toastEl._t=setTimeout(function(){toastEl.classList.remove('in')},2600)}
/* ---- read aloud: words only ---- */
function clean(t){return String(t).replace(/https?:\/\/\S+/g,' ').replace(/[\u{1F000}-\u{1FAFF}\u{2190}-\u{2BFF}\u{FE0F}\u{200D}✦↗•·×]/gu,' ').replace(/\s+/g,' ').trim()}
function say(t,btn){if(!('speechSynthesis' in window))return;var s=speechSynthesis;if(s.speaking){s.cancel();if(btn)btn.classList.remove('on');return}
 var u=new SpeechSynthesisUtterance(clean(t));u.lang={ar:'ar-DZ',en:'en-US',fr:'fr-FR'}[LG];var v=s.getVoices().filter(function(x){return x.lang&&x.lang.slice(0,2)===LG})[0];if(v)u.voice=v;
 u.onend=u.onerror=function(){if(btn)btn.classList.remove('on')};if(btn)btn.classList.add('on');s.speak(u)}
/* ---- sheet ---- */
var veil,sheet,lastFocus,delArm=false;
function open(){lastFocus=document.activeElement;if(!sheet){veil=document.createElement('div');veil.className='ws-veil';veil.addEventListener('click',close);
  sheet=document.createElement('div');sheet.className='ws-sheet';sheet.setAttribute('role','dialog');sheet.setAttribute('aria-modal','true');sheet.setAttribute('aria-labelledby','ws-h');
  document.body.appendChild(veil);document.body.appendChild(sheet);sheet.addEventListener('click',onClick);sheet.addEventListener('change',onChange);sheet.addEventListener('keydown',onKey)}
 delArm=false;render();veil.hidden=sheet.hidden=false;requestAnimationFrame(function(){veil.classList.add('in');sheet.classList.add('in')});
 document.documentElement.style.overflow='hidden';setTimeout(function(){var f=sheet.querySelector('#ws-name')||sheet.querySelector('.ws-go')||sheet.querySelector('.ws-ib');if(f)f.focus({preventScroll:true})},60)}
function close(){if(!sheet)return;veil.classList.remove('in');sheet.classList.remove('in');document.documentElement.style.overflow='';
 if('speechSynthesis' in window)speechSynthesis.cancel();setTimeout(function(){veil.hidden=sheet.hidden=true},RM?0:420);if(lastFocus&&lastFocus.focus)lastFocus.focus()}
function onKey(e){if(e.key==='Escape'){close();return}if(e.key!=='Tab')return;var f=[].filter.call(sheet.querySelectorAll('a[href],button,input'),function(x){return x.offsetParent!==null});
 if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}
var PRIV='/privacy/#wisal';
function head(){return '<div class="ws-grab"></div><div class="ws-top"><b>✦ DONIA TAP · '+esc(T.chip)+'</b><span><button type="button" class="ws-ib" data-a="say" aria-label="'+esc(T.listen)+'">🔊</button> <button type="button" class="ws-ib" data-a="close" aria-label="'+esc(T.close)+'">✕</button></span></div>'}
function foot(){return '<div class="ws-foot"><a href="'+PRIV+'">'+esc(T.privacy)+'</a><a href="'+WS_TAP+'" target="_blank" rel="noopener">'+esc(T.powered)+' ↗</a></div>'}
function render(){sheet.innerHTML=head()+(S?vCard():vIntro())+foot();if(S){tilt();if(tier(S)>=2)loadPick();loadQR()}}
function vIntro(){var mic=('webkitSpeechRecognition' in window||'SpeechRecognition' in window)?'<button type="button" class="ws-ib" data-a="mic" aria-label="'+esc(T.mic)+'">🎙️</button>':'';
 return '<div class="ws-hero ws-demo">'+star(0)+'</div><h3 id="ws-h">'+esc(T.intro_h)+'</h3><p class="ws-lead" data-say>'+esc(T.intro_p)+'</p>'
 +'<ul class="ws-list" data-say><li><i>1</i>'+esc(T.b1)+'</li><li><i>2</i>'+esc(T.b2)+'</li><li><i>3</i>'+esc(T.b3)+'</li></ul>'
 +'<div class="ws-field"><label for="ws-name">'+esc(T.name_l)+'</label><div class="ws-in"><input id="ws-name" maxlength="24" autocomplete="given-name" placeholder="'+esc(T.name_ph)+'">'+mic+'</div></div>'
 +'<button type="button" class="ws-go wide" data-a="take">'+esc(T.take)+'</button><p class="ws-fine">'+esc(T.fine)+'</p>'}
function vCard(){var t=tier(S),lit=S.pts%8,st=Math.floor(S.pts/8),nm=S.name||T.guest,nextT=TNEED[t+1];
 var prog=(8-lit)+' '+T.next+(st?' · '+st+' '+(st>1?T.stars:T.full):'');
 var perks=[['🧭',T.p1,T.p1d,1],['🎯',T.p2,T.p2d,2],['🏅',T.p3,T.p3d,3]].map(function(p){var o=t>=p[3];
  return '<div class="ws-perk '+(o?'open':'lock')+'"><i aria-hidden="true">'+(o?p[0]:'🔒')+'</i><div><b>'+esc(p[1])+'</b><small>'+esc(p[2])+'</small></div>'+(o?'':'<em>'+esc(T.need)+' '+esc(TN[p[3]])+'</em>')+'</div>'}).join('');
 var cats='';if(t>=1){var tc=topCats(3);if(tc.length)cats='<h4 class="ws-h4">'+esc(T.mycats)+'</h4><div class="ws-cats">'+tc.map(function(c){return '<a href="/'+LG+'/c/'+c[0]+'/">'+esc(c[1].t||c[0])+'</a>'}).join('')+'</div>'}
 var pick=t>=2?'<h4 class="ws-h4">'+esc(T.pick)+'</h4><div id="ws-pick"><p class="ws-st">…</p></div>':'';
 var ok=('Notification' in window)&&('serviceWorker' in navigator),bh=bestHour();
 return '<h3 id="ws-h" class="ws-sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">'+esc(T.chip)+'</h3>'
 +'<div class="ws-stage"><div class="ws-card" id="ws-card"><div class="ws-face front"><div class="ws-cstar">'+star(lit===0&&S.pts>0&&earned?8:lit,{pop:earned,label:(lit===0&&S.pts>0&&earned?8:lit)+'/8',fs:11})+'</div>'
 +'<div class="ws-cinfo" data-say><small>'+esc(T.hello)+'</small><span class="ws-cname">'+esc(nm)+'</span><span class="ws-tier t'+t+'">'+(t===3?'🏅 ':'')+esc(TN[t])+'</span><span class="ws-prog">'+esc(S.pts+' '+T.pts+' · '+prog)+'</span></div>'
 +'<span class="ws-brand">DONIANOVA ✦ TAP</span></div>'
 +'<div class="ws-face back"><div class="ws-qr" id="ws-qr">QR</div><p>'+esc(T.back_t)+'</p>'+(t===3?'<span class="ws-tier">🏅 '+esc(T.badge)+'</span>':'')+'</div></div></div>'
 +'<div class="ws-row"><button type="button" class="ws-sm" data-a="flip">↻ '+esc(T.flip)+'</button><button type="button" class="ws-sm" data-a="share">↗ '+esc(T.share)+'</button></div>'
 +'<div class="ws-stats"><div><b>'+S.days.length+'</b><span>'+esc(T.s_days)+'</span></div><div><b>'+Object.keys(S.cats).length+'</b><span>'+esc(T.s_cats)+'</span></div><div><b>'+S.guides.length+'</b><span>'+esc(T.s_guides)+'</span></div></div>'
 +cats+pick+'<h4 class="ws-h4">'+esc(T.perks)+'</h4><div class="ws-perks">'+perks+'</div>'
 +'<h4 class="ws-h4">✦ '+esc(T.w_h)+'</h4><div class="ws-wis"><p data-say>'+esc(T.w_p)+'</p><label class="ws-tg"><span>'+esc(T.w_on)+'</span><input type="checkbox" id="ws-ntf"'+(S.notify?' checked':'')+(ok?'':' disabled')+'></label>'
 +'<p class="ws-st" id="ws-st" aria-live="polite">'+esc(stTxt())+'</p>'
 +(S.notify&&ok?'<div class="ws-wrow"><button type="button" class="ws-sm" data-a="test">'+esc(T.w_test)+'</button>'+(bh!=null?'<small>'+esc(T.w_best)+': '+('0'+bh).slice(-2)+':00</small>':'')+'</div>':'')+'</div>'
 +'<div class="ws-del"><button type="button" data-a="del"'+(delArm?' class="sure"':'')+'>'+esc(delArm?T.dl2:T.dl)+'</button></div>'}
function stTxt(){if(!('Notification' in window)||!('serviceWorker' in navigator))return T.w_no;if(Notification.permission==='denied')return T.w_denied;
 if(!S.notify)return T.w_off;return S.bg?T.w_ok_bg:T.w_ok_fg}
function tilt(){var c=$('#ws-card',sheet);if(!c||RM)return;var f=c.querySelectorAll('.ws-face');
 function set(x,y){if(c.classList.contains('flip'))return;c.style.transform='rotateY('+(x*14)+'deg) rotateX('+(-y*12)+'deg)';for(var i=0;i<f.length;i++)f[i].style.setProperty('--sx',(x*40)+'%')}
 c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect();set((e.clientX-r.left)/r.width-.5,(e.clientY-r.top)/r.height-.5)});
 c.addEventListener('pointerleave',function(){set(0,0)});
 if(window.DeviceOrientationEvent&&matchMedia('(pointer:coarse)').matches){var on=function(e){if(!sheet||sheet.hidden){removeEventListener('deviceorientation',on);return}
  set(Math.max(-1,Math.min(1,(e.gamma||0)/30))*.5,Math.max(-1,Math.min(1,((e.beta||45)-45)/30))*.5)};addEventListener('deviceorientation',on)}}
function shareUrl(){return 'https://nova.donialabstech.online/'+LG+'/?utm_source=star-card&utm_medium=share#star-card'}
function loadQR(){var q=$('#ws-qr',sheet);if(!q)return;function draw(){try{var x=qrcode(0,'M');x.addData(shareUrl());x.make();q.innerHTML=x.createSvgTag({cellSize:4,margin:0,scalable:true})}catch(e){}}
 if(window.qrcode)return draw();var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js';s.async=true;s.onload=draw;document.head.appendChild(s)}
function loadPick(){var box=$('#ws-pick',sheet);if(!box)return;var tc=topCats(5).map(function(c){return c[0]});
 fetch('/api/trending/?lang='+LG).then(function(r){return r.ok?r.json():null}).then(function(h){
  var it=((h&&h.items)||[]).filter(function(p){return p&&p.img&&p.niche});var mine=it.filter(function(p){return tc.indexOf(p.niche)>=0});
  var L=(mine.length?mine:it).sort(function(a,b){return(parseFloat(b.discount)||0)-(parseFloat(a.discount)||0)}),p=L[0];
  if(!p){box.innerHTML='<p class="ws-st">'+esc(T.pick_none)+'</p>';return}
  box.innerHTML='<a class="ws-pick" href="/'+LG+'/c/'+esc(p.niche)+'/?from=wisal"><img src="'+esc(p.img)+'" alt="" loading="lazy"><div><b>'+esc(p.title)+'</b><span dir="ltr">$'+esc(p.price)+(parseFloat(p.discount)>0?' · -'+parseFloat(p.discount)+'%':'')+'</span></div></a>'})
 .catch(function(){box.innerHTML='<p class="ws-st">'+esc(T.pick_none)+'</p>'})}
function sayAll(btn){var parts=[].map.call(sheet.querySelectorAll('h3:not(.ws-sr),[data-say],.ws-perk b,.ws-perk small,.ws-st'),function(n){return n.textContent});say(parts.join('. '),btn)}
function take(){var n=($('#ws-name',sheet)||{}).value||'';n=n.replace(/[<>]/g,'').trim().slice(0,24);
 S={v:1,name:n,created:today,pts:0,days:[],cats:{},guides:[],hours:{},notify:false,shared:''};track();paintChip(earned);render();showChip();burst()}
function burst(){var p=chip.querySelector('.ws-plus');if(p&&earned){p.classList.remove('go');void p.offsetWidth;p.classList.add('go')}}
function onClick(e){var b=e.target.closest('[data-a]');if(!b)return;var a=b.getAttribute('data-a');
 if(a==='close')close();else if(a==='say')sayAll(b);else if(a==='take')take();
 else if(a==='flip'){var c=$('#ws-card',sheet);c.style.transform='';c.classList.toggle('flip')}
 else if(a==='share'){var u=shareUrl(),tx=T.sh_text;var done=function(){if(S.shared!==today){S.shared=today;earned=0;earn(1);sv(S);paintChip(1);burst();render()}};
  if(navigator.share)navigator.share({title:'DoniaNova',text:tx,url:u}).then(done).catch(function(){});
  else if(navigator.clipboard)navigator.clipboard.writeText(tx+' '+u).then(function(){toast(T.copied);done()}).catch(function(){})}
 else if(a==='test'){reg().then(function(r){return r.showNotification(T.n_title,{body:T.n_test,icon:'/img/app/icon-192.png',badge:'/img/app/icon-96.png',tag:'wisal-test',lang:LG,data:{url:location.pathname}})}).catch(function(){toast(T.w_no)})}
 else if(a==='mic'){var R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R)return;var rc=new R();rc.lang={ar:'ar-DZ',en:'en-US',fr:'fr-FR'}[LG];rc.interimResults=false;rc.maxAlternatives=1;
  b.classList.add('rec');rc.onresult=function(ev){var v=(ev.results[0][0].transcript||'').replace(/[.,!?،]/g,'').trim().split(/\s+/)[0]||'';var i=$('#ws-name',sheet);if(i)i.value=v.slice(0,24)};
  rc.onend=rc.onerror=function(){b.classList.remove('rec')};try{rc.start()}catch(x){b.classList.remove('rec')}}
 else if(a==='del'){if(!delArm){delArm=true;render();var d=sheet.querySelector('[data-a=del]');if(d)d.focus();return}
  bgSync(false);pushSub(false);try{localStorage.removeItem(K)}catch(x){}if('caches' in window)caches.delete('dn-wisal').catch(function(){});
  S=null;earned=0;paintChip();render();toast(T.deleted)}}
function onChange(e){if(e.target.id!=='ws-ntf')return;var on=e.target.checked,st=$('#ws-st',sheet);
 if(!on){S.notify=false;S.bg=false;sv(S);swState();bgSync(false);pushSub(false);render();return}
 Notification.requestPermission().then(function(p){if(p!=='granted'){S.notify=false;sv(S);render();return}
  S.notify=true;sv(S);return swState().then(function(){return Promise.all([bgSync(true),pushSub(true)])}).then(function(r){S.bg=!!(r[0]||r[1]);sv(S);render()})})}
document.addEventListener('click',function(e){var o=e.target.closest&&e.target.closest('[data-ws-open]');if(o){e.preventDefault();open()}});
chip.addEventListener('click',function(){bub&&bub.classList.remove('in');chip.classList.remove('news');open()});
/* ---- Wisal bubble: what's new since the last visit (card holders, once a day) ---- */
var bub;
function bubble(txt,sub,href,img){bub=document.createElement('a');bub.className='ws-bub';bub.href=href;
 bub.innerHTML=(img?'<img src="'+esc(img)+'" alt="" loading="lazy">':'')+'<span><b>'+esc(txt)+'</b>'+esc(sub||'')+'</span>';document.body.appendChild(bub);
 chip.classList.add('news');setTimeout(function(){bub.classList.add('in')},RM?0:2600);setTimeout(function(){bub.classList.remove('in')},RM?9000:11000)}
function wisal(){if(!S||S.bub===today)return;var gk=(window.DN_FRESH&&DN_FRESH.key)||'';
 fetch('/api/today/').then(function(r){return r.ok?r.json():null}).catch(function(){return null}).then(function(t){
  var hello=T.bub_back+(S.name?' '+S.name:'')+' ✦ ';
  if(t&&t.day&&t.niche&&t.day!==S.dday){var nm=((t.names&&t.names[LG])||[])[+t.wi||0]||'';S.dday=t.day;S.bub=today;sv(S);swState();
   bubble(T.bub_d,hello+nm,'/'+LG+'/c/'+t.niche+'/?from=wisal',t.winner&&t.winner.img);return}
  if(gk&&gk!==S.gk&&S.gk!==undefined){S.gk=gk;S.bub=today;sv(S);bubble(T.bub_g,hello.replace(' ✦ ',''),'/'+LG+'/guides/');return}
  if(S.gk===undefined){S.gk=gk;sv(S)}})}
/* ---- start ---- */
if(S){if(!S.cats)S.cats={};if(!S.hours)S.hours={};if(!S.guides)S.guides=[];if(!S.days)S.days=[];track();paintChip(earned);showChip();if(earned)setTimeout(burst,900);
 var isNew=S.days.length>1&&S.last===today&&S.prev&&S.prev!==today;if(isNew||S.bub!==today)setTimeout(wisal,1500);if(S.notify)swState()}
else{paintChip();var shown=false,arm=function(){if(shown)return;shown=true;showChip()};setTimeout(arm,12000);
 addEventListener('scroll',function sc(){if(scrollY>innerHeight*.5){removeEventListener('scroll',sc);arm()}},{passive:true});
 if(location.hash==='#star-card'||/[?&]star=1/.test(location.search))setTimeout(open,700)}
}catch(e){}})();
"""

def js():
    return ("/* wisal v" + VER + " */\nvar WS_T=" + json.dumps(T, ensure_ascii=False) + ";\nvar WS_TAP=" + json.dumps(TAP)
            + ";\nvar WS_PUSH=" + json.dumps(PUSH) + ";\n" + JS)

TAGS = '<link rel="stylesheet" href="/wisal.css?v=' + VER + '">'
SCRIPT = '<script src="/wisal.js?v=' + VER + '" defer></script>'

def apply(out):
    def w(rel, txt):
        p = os.path.join(out, rel); os.makedirs(os.path.dirname(p) or out, exist_ok=True)
        open(p, "w", encoding="utf-8").write(txt)
    w("wisal.css", CSS); w("wisal.js", js())
    sw = os.path.join(out, "sw.js")
    if os.path.exists(sw):
        s = open(sw, encoding="utf-8").read()
        if "periodicsync" not in s:
            s = s.replace("k.filter(n=>n!==C)", "k.filter(n=>n!==C&&n!=='dn-wisal')") + SW_ADD
            open(sw, "w", encoding="utf-8").write(s)
    pv = os.path.join(out, "privacy", "index.html")
    if os.path.exists(pv):
        t = open(pv, encoding="utf-8").read()
        if 'id="wisal"' not in t and "</main>" in t:
            open(pv, "w", encoding="utf-8").write(t.replace("</main>", privacy_html() + "</main>", 1))
    n = homes = 0
    for d, _, files in os.walk(out):
        for f in files:
            if not f.endswith(".html") or f == "offline.html" or f.startswith("google"): continue
            p = os.path.join(d, f); s = open(p, encoding="utf-8").read()
            if "wisal.js" in s or "</body>" not in s or "</head>" not in s: continue
            if 'http-equiv="refresh"' in s: continue
            s = s.replace("</head>", TAGS + "</head>", 1)
            j = s.rfind("</body>"); s = s[:j] + SCRIPT + s[j:]
            rel = os.path.relpath(p, out).replace(os.sep, "/")
            m = re.match(r"^(ar|en|fr)/index\.html$", rel)
            if m and 'id="star-card"' not in s:
                b = band(m.group(1)); i = s.find('<section class="hl" id="donia-lab"')
                if i == -1: i = s.rfind('<section><div class="wrap"><div class="note">')
                s = (s[:i] + b + s[i:]) if i != -1 else s.replace("</main>", b + "</main>", 1); homes += 1
            open(p, "w", encoding="utf-8").write(s); n += 1
    print(f"wisal: star card on {n} pages, band on {homes} home pages" + (" (web push key set)" if PUSH["key"] else " (local reminders mode)"))
