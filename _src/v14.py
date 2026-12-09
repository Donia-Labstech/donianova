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
"""
