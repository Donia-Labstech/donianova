"""3D hero for the DoniaNova home pages (Three.js + GSAP from jsdelivr).
inject(html) adds the styles and scripts; used by build.py for /ar/, /en/, /fr/ home pages only.
The engine (hero3d_engine.js) pauses off-screen, caps pixel ratio, shows one static frame with
reduced motion, and adds nothing if WebGL is missing."""
import os
_SRC = os.path.dirname(os.path.abspath(__file__))
ENGINE = open(os.path.join(_SRC, "hero3d_engine.js"), encoding="utf-8").read()
CSS = """<style>
/* 3D hero */
.h3d{position:absolute;inset:0;width:100%;height:100%;z-index:0;pointer-events:none;display:block}
.mast>.wrap{position:relative;z-index:1}
html.has-3d .hx-ring{display:none}
/* phones and tablets: a clear stage above the pick-of-the-day card, so the shapes are never hidden behind it */
@media (max-width:900px){html.has-3d .hx-art{padding-top:clamp(190px,54vw,250px)}html.has-3d .hx-halo{top:0;width:min(300px,80vw);height:clamp(190px,54vw,250px);opacity:.75}}
</style>
"""
CFG = r"""<script>
window.HERO3D={mount:'.mast',scene:'orbit',colors:{gold:0xF2C266,gold2:0xFFE3A0,cyan:0x8FE9FF,violet:0x3B5BDB,rose:0xF472B6,ice:0xEAF2FF},
 /* where the shapes sit: [x, y, size] in px inside the mount. One world unit = size/2 px; the orbit reaches about 2.25 units. */
 anchor:function(W,H,r){
  var art=document.querySelector('.hx-art'), card=document.querySelector('.hx-main');
  if(!art||!card)return [W*.75,H*.4,200];
  var a=art.getBoundingClientRect(), c=card.getBoundingClientRect();
  if(innerWidth<=900){ /* stage above the card */
   var st=parseFloat(getComputedStyle(art).paddingTop)||200;
   var size=Math.min((a.width-12)/2.25, st/1.5, 190);
   return [a.left-r.left+a.width/2, a.top-r.top+st/2+4, size];
  }
  /* wide screens: beside the card's outer top corner, away from the text */
  var t=document.querySelector('.hx-txt'), tx=t?t.getBoundingClientRect():{left:0,width:0};
  var outerLeft=(c.left+c.width/2)<(tx.left+tx.width/2);
  var edge=outerLeft?c.left:c.right, room=outerLeft?(c.left-r.left):(r.right-c.right);
  var size=Math.max(110,Math.min(170,room*1.15));
  var x=edge+(outerLeft?-1:1)*size*.42;
  return [x-r.left, c.top-r.top+size*.42, size];
 }};
</script>
"""
GSAP = """<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js" defer></script>
<script>
addEventListener('load',function(){
 if(!window.gsap||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 try{ gsap.from('.hx-txt>*',{y:20,opacity:0,duration:.6,stagger:.07,ease:'power2.out',clearProps:'transform,opacity'});
  if(window.ScrollTrigger){gsap.registerPlugin(ScrollTrigger);
   ScrollTrigger.batch('main section, main .card, .ft-nav',{once:true,start:'top 88%',onEnter:function(b){gsap.fromTo(b,{y:28,opacity:0},{y:0,opacity:1,duration:.6,stagger:.07,ease:'power2.out',overwrite:true,clearProps:'transform,opacity'});}});}
 }catch(e){}
});
</script>
"""

def inject(html):
    if "window.HERO3D" in html:
        return html
    html = html.replace("</head>", CSS + "</head>", 1)
    return html.replace("</body>", CFG + "<script>\n" + ENGINE + "\n</script>\n" + GSAP + "</body>", 1)
