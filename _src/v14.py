# DoniaNova v14: voice search (mic in every search box and in Nova) + Nova reads its answers aloud.
# Listening: the browser records a short clip, /api/vision (voice mode, Gemini) transcribes it; nothing is stored.
# Speaking: the phone's own voice (speechSynthesis), only when the visitor taps 🔊.

VOICE_JS = r"""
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
"""

CSS_VOICE = r"""
.mic-btn{flex:none;display:inline-grid;place-items:center;width:40px;height:40px;margin-inline:4px;border-radius:50%;border:1px solid var(--line,#2a3050);background:transparent;color:inherit;cursor:pointer;transition:background .2s,color .2s}
.mic-btn:hover{background:rgba(255,207,92,.12);color:var(--gold,#ffcf5c)}
.mic-btn.rec{background:#e5484d;border-color:#e5484d;color:#fff;animation:micp 1.2s ease-in-out infinite}
.mic-btn:disabled{opacity:.5;cursor:wait}
@keyframes micp{0%,100%{box-shadow:0 0 0 0 rgba(229,72,77,.55)}50%{box-shadow:0 0 0 9px rgba(229,72,77,0)}}
.msearch .mic-btn{width:34px;height:34px}
.hsearch .mic-btn,.dsearch .mic-btn{background:rgba(124,92,255,.12)!important;color:#6B4BEF!important;padding:0!important;width:40px!important;height:40px!important;min-width:40px;border:0;border-radius:999px!important;box-shadow:none!important;transform:none!important}
.hsearch .mic-btn svg,.dsearch .mic-btn svg{color:#6B4BEF}
.hsearch .mic-btn.rec,.dsearch .mic-btn.rec{background:#e5484d!important;color:#fff!important}
.hsearch .mic-btn.rec svg,.dsearch .mic-btn.rec svg{color:#fff}
.say-btn{display:inline-flex;align-items:center;gap:4px;margin-top:6px;padding:4px 10px;border-radius:999px;border:1px solid var(--line,#2a3050);background:transparent;color:inherit;font-size:12px;cursor:pointer}
.say-btn.on{background:rgba(255,207,92,.15);border-color:var(--gold,#ffcf5c)}
@media (prefers-reduced-motion:reduce){.mic-btn.rec{animation:none}}
@media (max-width:760px){.msearch .mic-btn{display:none}}

/* ---------- v14: welcome sheet, four-colour aurora ---------- */
.ovl .wc{--g:#F2C266;--r:#FF6FA8;--v:#8B6CFF;--c:#3DD6F5;isolation:isolate;overflow:hidden auto;color:#F4F1FF;border:0;border-radius:28px;padding:30px 22px 22px;
  background:radial-gradient(120% 70% at 100% 0%,rgba(255,111,168,.28),transparent 60%),radial-gradient(110% 70% at 0% 0%,rgba(61,214,245,.24),transparent 60%),radial-gradient(120% 80% at 50% 110%,rgba(139,108,255,.42),transparent 65%),radial-gradient(80% 50% at 50% 55%,rgba(242,194,102,.10),transparent 70%),#140C3D;
  box-shadow:0 40px 90px -30px rgba(139,108,255,.75),0 0 0 1px rgba(255,255,255,.06) inset}
.ovl .wc::before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;padding:2px;pointer-events:none;
  background:conic-gradient(from var(--wa,0deg),var(--g),var(--r),var(--v),var(--c),var(--g));
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:wcspin 6s linear infinite}
.ovl .wc::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;opacity:.9;
  background-image:radial-gradient(1.6px 1.6px at 12% 18%,#fff,transparent),radial-gradient(1.2px 1.2px at 82% 12%,var(--g),transparent),radial-gradient(1.4px 1.4px at 70% 38%,#fff,transparent),radial-gradient(1.2px 1.2px at 22% 62%,var(--c),transparent),radial-gradient(1.6px 1.6px at 90% 72%,var(--r),transparent),radial-gradient(1.2px 1.2px at 40% 88%,#fff,transparent),radial-gradient(1.3px 1.3px at 8% 92%,var(--g),transparent);
  animation:wctw 3.2s ease-in-out infinite alternate}
@property --wa{syntax:"<angle>";inherits:false;initial-value:0deg}
@keyframes wcspin{to{--wa:360deg}}
@keyframes wctw{from{opacity:.35}to{opacity:1}}
.ovl .wc .wc-star{position:relative;width:70px;height:70px;border-radius:50%;font-size:34px;color:#fff;margin-bottom:12px;
  background:radial-gradient(circle at 35% 30%,#3B22B8,#1B1155 70%);box-shadow:0 0 0 3px rgba(255,255,255,.08),0 0 40px -4px var(--v),0 0 70px -10px var(--r);text-shadow:0 0 18px var(--g)}
.ovl .wc .wc-star::before{content:"";position:absolute;inset:-6px;border-radius:50%;z-index:-1;background:conic-gradient(var(--g),var(--r),var(--v),var(--c),var(--g));filter:blur(6px);opacity:.9;animation:wcspin 4s linear infinite}
.ovl .wc h2{font-size:26px;line-height:1.35;margin:4px 0 8px;background:linear-gradient(90deg,var(--g),var(--r),var(--v),var(--c),var(--g));background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:wcsh 6s linear infinite}
@keyframes wcsh{to{background-position:220% 0}}
.ovl .wc>p{color:rgba(244,241,255,.78);margin-bottom:16px}
.ovl .wc .wc-l li{position:relative;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.09);backdrop-filter:blur(4px);opacity:0;transform:translateY(10px);animation:wcin .5s cubic-bezier(.2,.8,.2,1) forwards}
.ovl .wc .wc-l li:nth-child(1){--k:var(--g);animation-delay:.15s}.ovl .wc .wc-l li:nth-child(2){--k:var(--r);animation-delay:.27s}
.ovl .wc .wc-l li:nth-child(3){--k:var(--v);animation-delay:.39s}.ovl .wc .wc-l li:nth-child(4){--k:var(--c);animation-delay:.51s}
.ovl .wc .wc-l li::before{content:"";position:absolute;inset-block:12px;inset-inline-start:0;width:3px;border-radius:3px;background:var(--k)}
.ovl .wc .wc-l i{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:color-mix(in srgb,var(--k) 22%,transparent);box-shadow:0 0 22px -6px var(--k)}
.ovl .wc .wc-l b{color:#fff}.ovl .wc .wc-l span{color:rgba(244,241,255,.7)}
@keyframes wcin{to{opacity:1;transform:none}}
.ovl .wc .btn-gold{background:linear-gradient(135deg,#FFE3A0,var(--g) 45%,#FF9F7A);color:#1A1250;box-shadow:0 12px 30px -10px var(--g),0 0 24px -8px var(--r)}
.ovl .wc .btn-ghost{color:#fff;background:rgba(255,255,255,.06);box-shadow:none;border:1px solid transparent;
  background:linear-gradient(#1B1250,#1B1250) padding-box,linear-gradient(90deg,var(--c),var(--v),var(--r)) border-box}
.ovl .wc .ovl-x{color:#fff;background:rgba(255,255,255,.1)}
.ovl .wc .wc-new{color:rgba(244,241,255,.72)}
.ovl .wc .wc-lang{background:rgba(61,214,245,.08);border-color:rgba(61,214,245,.35)}
.ovl .wc .wc-lang a{color:var(--c)}
@media (prefers-reduced-motion:reduce){.ovl .wc::before,.ovl .wc::after,.ovl .wc .wc-star::before,.ovl .wc h2{animation:none}.ovl .wc .wc-l li{animation:none;opacity:1;transform:none}}
"""
