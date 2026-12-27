/* DONIA LABS TECH · 3D hero (trial). Three.js r160, low poly, paused off-screen, static fallback. */
(async function(){
const CFG = window.HERO3D || {};
const mount = document.querySelector(CFG.mount);
if (!mount) return;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
function webglOK(){try{const c=document.createElement('canvas');return !!(window.WebGLRenderingContext&&(c.getContext('webgl2')||c.getContext('webgl')))}catch(e){return false}}
if (!webglOK()) return;
let THREE;
try { THREE = await import('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js'); } catch (e) { return; }

const small = () => innerWidth < 700;
const canvas = document.createElement('canvas');
canvas.className = 'h3d';
canvas.setAttribute('aria-hidden', 'true');
mount.prepend(canvas);
let renderer;
try { renderer = new THREE.WebGLRenderer({canvas, alpha:true, antialias:!small(), powerPreference:'low-power'}); }
catch (e) { canvas.remove(); return; }
renderer.setClearColor(0x000000, 0);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
camera.position.set(0, 0, 10);
scene.add(new THREE.AmbientLight(0xffffff, 0.55));
const key = new THREE.DirectionalLight(0xfff1c9, 1.6); key.position.set(3, 4, 6); scene.add(key);
const rim = new THREE.DirectionalLight(0x6aa8ff, 0.9); rim.position.set(-5, -2, 3); scene.add(rim);

const C = Object.assign({gold:0xe9b949, gold2:0xf7dc8a, blue:0x2e8bff, ice:0xe9eefb}, CFG.colors || {});
const hero = new THREE.Group(); scene.add(hero);       // main object
const drift = new THREE.Group(); scene.add(drift);     // background particles
const extras = [];                                     // things that bob
let tick = () => {};

/* ---------- shared: star field ---------- */
const starSets=[];
function stars(n, spread, sizePx, color){
  const g = new THREE.BufferGeometry(), p = new Float32Array(n*3);
  for (let i=0;i<n;i++){ p[i*3]=(Math.random()-.5)*spread[0]; p[i*3+1]=(Math.random()-.5)*spread[1]; p[i*3+2]=(Math.random()-.5)*spread[2]-1; }
  g.setAttribute('position', new THREE.BufferAttribute(p,3));
  const m = new THREE.PointsMaterial({color, size:.05, transparent:true, opacity:.85, depthWrite:false, sizeAttenuation:false});
  const pts = new THREE.Points(g, m); pts.userData={px:sizePx, sp:spread}; drift.add(pts); starSets.push(pts); return pts;
}

/* ---------- scene: Ramadan crescent ---------- */
if (CFG.scene === 'crescent'){
  const R=1, r=.82, d=.42, x=(d*d+R*R-r*r)/(2*d), y=Math.sqrt(R*R-x*x);
  const th=Math.atan2(y,x), ph=Math.atan2(y,x-d);
  const s = new THREE.Shape();
  s.moveTo(x,y); s.absarc(0,0,R,th,2*Math.PI-th,false); s.absarc(d,0,r,2*Math.PI-ph,ph,true);
  const geo = new THREE.ExtrudeGeometry(s,{depth:.22,bevelEnabled:true,bevelThickness:.05,bevelSize:.04,bevelSegments:2,curveSegments:small()?20:32});
  geo.center();
  const mat = new THREE.MeshStandardMaterial({color:C.gold, metalness:.75, roughness:.28, emissive:C.gold, emissiveIntensity:.18});
  const moon = new THREE.Mesh(geo, mat); moon.rotation.z = .5; hero.add(moon);
  const halo = new THREE.Mesh(new THREE.CircleGeometry(1.5, 32), new THREE.MeshBasicMaterial({color:C.gold2, transparent:true, opacity:.03, depthWrite:false}));
  halo.position.z = -.4; hero.add(halo);
  stars(small()?110:220, [16,9,4], 2.6, C.gold2);
  stars(small()?50:90, [16,9,4], 1.8, C.ice);
  // low-poly lanterns hanging from the top edge
  const lmat = new THREE.MeshStandardMaterial({color:C.gold, metalness:.6, roughness:.35});
  const glow = new THREE.MeshStandardMaterial({color:0xfff2c2, emissive:0xffd56b, emissiveIntensity:1.1, roughness:.6});
  function lantern(){
    const g = new THREE.Group();
    const body = new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.32,6), glow); g.add(body);
    const top = new THREE.Mesh(new THREE.ConeGeometry(.16,.14,6), lmat); top.position.y=.23; g.add(top);
    const bot = new THREE.Mesh(new THREE.ConeGeometry(.16,.1,6), lmat); bot.position.y=-.21; bot.rotation.x=Math.PI; g.add(bot);
    const line = new THREE.Mesh(new THREE.CylinderGeometry(.006,.006,1.4,4), lmat); line.position.y=1; g.add(line);
    return g;
  }
  CFG.lanterns = CFG.lanterns || [];
  CFG.lanterns.forEach((l,i)=>{ const g=lantern(); g.userData={px:l[0], py:l[1], ph:i*1.7, s:l[2]||1}; scene.add(g); extras.push(g); });
  tick = (t)=>{ moon.rotation.y = Math.sin(t*.4)*.5; halo.material.opacity = .03 + Math.sin(t*1.3)*.012; };
}

/* ---------- scene: company (AI network around a gold core) ---------- */
if (CFG.scene === 'network'){
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(1.05,1), new THREE.MeshStandardMaterial({color:C.lapis||0x12306e, metalness:.5, roughness:.35, emissive:C.blue, emissiveIntensity:.25, flatShading:true}));
  hero.add(core);
  const wire = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.IcosahedronGeometry(1.32,1)), new THREE.LineBasicMaterial({color:C.gold, transparent:true, opacity:.75}));
  hero.add(wire);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(1.75,.015,6,96), new THREE.MeshBasicMaterial({color:C.gold2, transparent:true, opacity:.55}));
  ring.rotation.x = 1.2; hero.add(ring);
  const N = small()?34:60, pos = [], vel = [];
  for (let i=0;i<N;i++){ const v=new THREE.Vector3().randomDirection().multiplyScalar(1.9+Math.random()*1.3); pos.push(v); vel.push(new THREE.Vector3().randomDirection().multiplyScalar(.0025)); }
  const ng = new THREE.BufferGeometry(); const na = new Float32Array(N*3); ng.setAttribute('position', new THREE.BufferAttribute(na,3));
  const nodes = new THREE.Points(ng, new THREE.PointsMaterial({color:C.gold2, size:.09, transparent:true, opacity:.95, depthWrite:false}));
  hero.add(nodes);
  const MAXL = N*6, lg = new THREE.BufferGeometry(), la = new Float32Array(MAXL*6);
  lg.setAttribute('position', new THREE.BufferAttribute(la,3));
  const links = new THREE.LineSegments(lg, new THREE.LineBasicMaterial({color:C.blue, transparent:true, opacity:.38, depthWrite:false}));
  hero.add(links);
  stars(small()?60:120, [18,10,4], 2, C.ice);
  tick = (t, dt)=>{
    core.rotation.y += .25*dt; core.rotation.x += .1*dt; wire.rotation.y -= .12*dt; ring.rotation.z += .2*dt;
    let k=0;
    for (let i=0;i<N;i++){ const p=pos[i]; p.add(vel[i]); const L=p.length(); if (L>3.3||L<1.8) vel[i].multiplyScalar(-1); na[i*3]=p.x; na[i*3+1]=p.y; na[i*3+2]=p.z; }
    for (let i=0;i<N && k<MAXL;i++) for (let j=i+1;j<N && k<MAXL;j++){ if (pos[i].distanceToSquared(pos[j])<1.05){ la.set([pos[i].x,pos[i].y,pos[i].z,pos[j].x,pos[j].y,pos[j].z], k*6); k++; } }
    ng.attributes.position.needsUpdate = true; lg.setDrawRange(0, k*2); lg.attributes.position.needsUpdate = true;
  };
}

/* ---------- scene: DoniaNova (smart picks orbiting a glass gem) ---------- */
if (CFG.scene === 'orbit'){
  const gem = new THREE.Mesh(new THREE.OctahedronGeometry(1,0), new THREE.MeshStandardMaterial({color:C.violet||0x7c3aed, metalness:.35, roughness:.2, emissive:C.violet||0x7c3aed, emissiveIntensity:.35, flatShading:true, transparent:true, opacity:.92}));
  hero.add(gem);
  const edge = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.OctahedronGeometry(1.02,0)), new THREE.LineBasicMaterial({color:C.gold, transparent:true, opacity:.9}));
  hero.add(edge);
  const sat = [
    new THREE.Mesh(new THREE.BoxGeometry(.32,.5,.06), new THREE.MeshStandardMaterial({color:C.cyan||0x22d3ee, metalness:.5, roughness:.3, emissive:C.cyan||0x22d3ee, emissiveIntensity:.2})),
    new THREE.Mesh(new THREE.TorusGeometry(.18,.06,8,20), new THREE.MeshStandardMaterial({color:C.gold, metalness:.7, roughness:.25})),
    new THREE.Mesh(new THREE.IcosahedronGeometry(.2,0), new THREE.MeshStandardMaterial({color:C.rose||0xf472b6, metalness:.4, roughness:.3, flatShading:true})),
    new THREE.Mesh(new THREE.BoxGeometry(.42,.28,.04), new THREE.MeshStandardMaterial({color:C.ice, metalness:.3, roughness:.4}))
  ];
  sat.forEach((m,i)=>{ m.userData={a:i*Math.PI/2, r:1.75+(i%2)*.25, tilt:.35+i*.12, sp:.35+i*.06}; hero.add(m); });
  const orbit = new THREE.Mesh(new THREE.TorusGeometry(1.85,.01,6,96), new THREE.MeshBasicMaterial({color:C.gold2, transparent:true, opacity:.35}));
  orbit.rotation.x = 1.25; hero.add(orbit);
  stars(small()?70:140, [18,10,4], 2.2, C.gold2);
  tick = (t, dt)=>{
    gem.rotation.y += .4*dt; edge.rotation.y = gem.rotation.y; gem.rotation.x = Math.sin(t*.5)*.25; edge.rotation.x = gem.rotation.x;
    sat.forEach(m=>{ const u=m.userData; u.a += u.sp*dt; m.position.set(Math.cos(u.a)*u.r, Math.sin(u.a)*u.r*Math.sin(u.tilt), Math.sin(u.a)*u.r*Math.cos(u.tilt)); m.rotation.y += dt; m.rotation.x += dt*.6; });
  };
}

/* ---------- layout: map a pixel anchor in the mount to world space ---------- */
let W=1, H=1, visH=1, visW=1;
function toWorld(px, py){ return [(px/W-.5)*visW, -(py/H-.5)*visH]; }
function layout(){
  const r = mount.getBoundingClientRect(); W = Math.max(1, r.width); H = Math.max(1, r.height);
  const dpr = Math.min(devicePixelRatio || 1, small()?1.25:1.5);
  renderer.setPixelRatio(dpr); renderer.setSize(W, H, false);
  camera.aspect = W/H; camera.updateProjectionMatrix();
  visH = 2*camera.position.z*Math.tan(THREE.MathUtils.degToRad(camera.fov/2)); visW = visH*camera.aspect;
  const a = (CFG.anchor ? CFG.anchor(W, H, r) : [W*.8, H*.3, 120]);
  const [wx, wy] = toWorld(a[0], a[1]);
  hero.position.set(wx, wy, 0);
  const s = (a[2] / H) * visH / 2; hero.scale.setScalar(s); hero.userData.base = [wx, wy];
  const ppu = H/visH;
  extras.forEach(g=>{ const u=g.userData; const [lx,ly]=toWorld(u.px(W,H), u.py(W,H)); g.position.set(lx, ly, 0); g.scale.setScalar((u.s/.55)/ppu); u.y0=ly; });
  starSets.forEach(p=>{ const sp=p.userData.sp; p.scale.set(visW/sp[0]*1.15, visH/sp[1]*1.1, 1); p.material.size = p.userData.px*Math.min(devicePixelRatio||1, small()?1.25:1.5); });
}
document.documentElement.classList.add('has-3d');   // before layout: the stage space must exist first
layout();
new ResizeObserver(layout).observe(mount);
const artEl = document.querySelector('.hx-art'); if (artEl) new ResizeObserver(layout).observe(artEl);
addEventListener('load', layout);
new MutationObserver(()=>{ layout(); if(!running) renderer.render(scene,camera); }).observe(document.documentElement,{attributes:true,attributeFilter:['dir','lang']});

/* ---------- input: pointer and tilt ---------- */
const target = {x:0, y:0}, cur = {x:0, y:0};
addEventListener('pointermove', e=>{ target.x = e.clientX/innerWidth-.5; target.y = e.clientY/innerHeight-.5; }, {passive:true});
addEventListener('deviceorientation', e=>{ if (e.gamma==null) return; target.x = Math.max(-.5, Math.min(.5, e.gamma/60)); target.y = Math.max(-.5, Math.min(.5, (e.beta-45)/60)); }, {passive:true});

/* ---------- loop: only while visible ---------- */
let visible = true, running = false, last = performance.now(), t0 = last;
function frame(now){
  if (!running) return;
  const dt = Math.min(.05, (now-last)/1000); last = now; const t = (now-t0)/1000;
  cur.x += (target.x-cur.x)*.05; cur.y += (target.y-cur.y)*.05;
  hero.rotation.y = cur.x*.6; hero.rotation.x = cur.y*.35;
  const b = hero.userData.base || [0,0]; hero.position.y = b[1] + Math.sin(t*.8)*.06;
  drift.rotation.y = t*.015 + cur.x*.08; drift.rotation.x = cur.y*.05;
  extras.forEach(g=>{ const u=g.userData; g.rotation.z = Math.sin(t*1.1+u.ph)*.08; g.position.y = u.y0 + Math.sin(t*.9+u.ph)*.05; });
  tick(t, dt);
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
function start(){ if (running || reduce || !visible || document.hidden) return; running = true; last = performance.now(); requestAnimationFrame(frame); }
function stop(){ running = false; }
new IntersectionObserver(es=>{ visible = es[0].isIntersecting; visible ? start() : stop(); }, {threshold:0}).observe(mount);
document.addEventListener('visibilitychange', ()=>{ document.hidden ? stop() : start(); });
tick(0, 0); renderer.render(scene, camera);   // first (and, with reduced motion, only) frame
start();
})();
