/* DoniaNova service worker: network first, cached copy when offline. Never caches /api/. */
const C='dn-v1', OFF='/offline.html';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll([OFF,'/style.css','/site.js','/img/app/icon-192.png'])).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==C&&n!=='dn-wisal').map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/api/')||u.pathname.startsWith('/pv/')||u.pathname.startsWith('/_vercel/'))return;
 e.respondWith(fetch(r).then(res=>{if(res.ok&&res.type==='basic'){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res})
  .catch(()=>caches.match(r).then(m=>m||(r.mode==='navigate'?caches.match(OFF):Response.error()))))});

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
