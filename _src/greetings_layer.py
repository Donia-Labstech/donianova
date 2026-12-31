"""DONIA Greetings layer: automatic occasion greetings (Islamic + Algerian national days + neutral new year).
apply(out) copies _src/greetings/ to <out>/greetings/ and adds the script tag to every page, so agent rebuilds keep it.
Calendar: _src/greetings/greetings.json (set "shift" / "confirmed" when the Ministry announces an Eid)."""
import os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
TAG = '<script src="/greetings/donia-greetings.js" data-site="nova" data-donia-greet defer></script>'

def apply(out):
    dst = os.path.join(out, "greetings"); os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "greetings")):
        shutil.copy2(os.path.join(HERE, "greetings", f), os.path.join(dst, f))
    n = 0
    for d, _, files in os.walk(out):
        for f in files:
            if not f.endswith(".html") or f == "offline.html": continue
            p = os.path.join(d, f); s = open(p, encoding="utf-8").read()
            if "donia-greetings.js" in s or "</body>" not in s: continue
            i = s.rfind("</body>"); open(p, "w", encoding="utf-8").write(s[:i] + TAG + "\n" + s[i:]); n += 1
    print(f"greetings: script on {n} pages")
