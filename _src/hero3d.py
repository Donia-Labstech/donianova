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
</style>
"""
CFG = """<script>
window.HERO3D={mount:'.mast',scene:'orbit',colors:{gold:0xF2C266,gold2:0xFFE3A0,cyan:0x8FE9FF,violet:0x3B5BDB,rose:0xF472B6,ice:0xEAF2FF},
 anchor:function(W,H,r){var a=document.querySelector('.hx-art');if(!a)return [W*.75,H*.4,260];var b=a.getBoundingClientRect();return [b.left-r.left+b.width/2, b.top-r.top+b.height/2, Math.min(b.width,460)*0.62];}};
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
