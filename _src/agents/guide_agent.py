#!/usr/bin/env python3
"""Weekly guides agent (GitHub Actions). DeepSeek writes, Claude only as backup.
Picks an uncovered trending section, writes ONE guide (ar+en), validates it with check_guides.py,
adds French translations, rebuilds the site with publish.py. The workflow commits and pushes.
Exit code 0 = guide added, 3 = nothing to do, 1 = failed (nothing published)."""
import datetime, json, os, re, subprocess, sys, urllib.request

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm import ask_json, USED  # noqa: E402
from notify import report, queue_channel  # noqa: E402

SITE = "https://nova.donialabstech.online"
TODAY = datetime.date.today().isoformat()
EXTRA = os.path.join(SRC, "guides_extra.json")
TREND_FIRST = ["smartring", "seccam", "ledstrip", "carvac", "gamepad", "massager", "trimmer", "toothbrush", "neckfan",
               "headphone", "watch", "powerbank", "btspeaker", "projector", "wmouse", "actioncam", "ssd", "webcam", "mic"]


def node_json(js):
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, cwd=ROOT).stdout)


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "DoniaNova-agent"}), timeout=60) as r:
        return json.loads(r.read().decode())


def covered():
    txt = open(os.path.join(SRC, "guides.py"), encoding="utf-8").read()
    keys = set(re.findall(r'"deals":\s*"([a-z0-9]+)"', txt))
    keys |= {g["deals"] for g in json.load(open(EXTRA, encoding="utf-8"))}
    return keys


def pick_niche():
    niches = node_json("console.log(JSON.stringify(Object.keys(require('./api/products.js').NICHES)))")
    names = node_json("console.log(JSON.stringify(require('./api/_names.js')))")
    done = covered()
    order = [n for n in TREND_FIRST if n in niches] + [n for n in niches if n not in TREND_FIRST]
    for n in order:
        if n in done:
            continue
        try:
            items = get(f"{SITE}/api/products/?niche={n}&lang=en").get("items", [])
        except Exception as e:
            print("live check failed", n, e); continue
        if len(items) >= 8:
            return n, names["ar"].get(n, n), names["en"].get(n, n), items[:8]
    return None


def check(candidate):
    """Validate the guide with the strict checker on a temporary copy of guides_extra.json."""
    orig = open(EXTRA, encoding="utf-8").read()
    data = json.loads(orig) + [candidate]
    with open(EXTRA, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, os.path.join(SRC, "check_guides.py")], capture_output=True, text=True)
    if r.returncode:
        with open(EXTRA, "w", encoding="utf-8") as f:
            f.write(orig)
    return r.returncode == 0, (r.stdout + r.stderr)[-3000:]


def write_guide(niche, name_ar, name_en, items):
    rules = open(os.path.join(SRC, "AGENT_GUIDES.md"), encoding="utf-8").read()
    example = json.load(open(EXTRA, encoding="utf-8"))[0]
    system = ("You are the buying-guide writer of DoniaNova, an honest AliExpress affiliate site. "
              "Follow the owner's rulebook below exactly. You cannot browse the web: write only well-established, "
              "generally true facts; when unsure, say 'check the listing/specs' instead of giving a number.\n\n" + rules +
              "\n\nExample of a valid guide object (match this structure and quality, NOT its topic):\n" +
              json.dumps(example, ensure_ascii=False))
    live = "\n".join(f"- {p.get('title','')[:90]} | ${p.get('price')} | rating {p.get('rating')} | sold {p.get('sold')}" for p in items)
    user = (f"Write ONE new guide object for the section '{niche}' (Arabic name: {name_ar}; English name: {name_en}).\n"
            f"date = {TODAY}, deals = \"{niche}\", picks = [].\n"
            f"Live best sellers in this section right now (for context only, do not quote prices or claim specs from titles):\n{live}\n\n"
            "Rules recap: 4-8 sections (same count in ar and en), 3-6 FAQ pairs, bullets start with '• ', "
            "a section titled about what we avoid, who it is NOT for, no links, no health/cure claims, no '100%', no 'guaranteed', "
            "no spy/hidden cameras. Natural Modern Standard Arabic. Return the guide object as JSON.")
    msg, last_err = user, ""
    for attempt in range(4):
        g, who = ask_json(system, msg, max_tokens=8000, prefer="claude" if attempt == 3 else "deepseek")
        if isinstance(g, dict) and "guide" in g and isinstance(g["guide"], dict):
            g = g["guide"]
        g.update({"date": TODAY, "deals": niche, "picks": []})
        ok, out = check(g)
        print(f"attempt {attempt+1} ({who}): {'OK' if ok else 'invalid'}")
        if ok:
            return g, who
        last_err = out
        msg = user + "\n\nYour previous answer failed validation with these errors, fix ALL of them and return the full corrected guide:\n" + out
    raise RuntimeError("guide never passed validation:\n" + last_err)


def french():
    """Translate every English string the build reports as missing into French (fr_dict.json)."""
    for _ in range(4):
        r = subprocess.run([sys.executable, os.path.join(SRC, "build.py")], capture_output=True, text=True,
                           env=dict(os.environ, DN_OUT=os.path.join(ROOT, "_build")))
        if r.returncode:
            raise RuntimeError("build failed: " + r.stderr[-1500:])
        miss = json.load(open(os.path.join(SRC, "fr_missing.json"), encoding="utf-8"))
        if not miss:
            return
        fr_path = os.path.join(SRC, "fr_dict.json")
        d = json.load(open(fr_path, encoding="utf-8"))
        for i in range(0, len(miss), 40):
            chunk = miss[i:i + 40]
            out, _ = ask_json("You translate website copy from English to natural French (vouvoiement), keeping emojis, "
                              "numbers, units and brand names. Return JSON {\"t\": {\"<english>\": \"<french>\", ...}} with EXACTLY the given keys.",
                              json.dumps(chunk, ensure_ascii=False), max_tokens=8000)
            t = out.get("t", out)
            for k in chunk:
                if isinstance(t.get(k), str) and t[k].strip():
                    d[k] = t[k].strip()
        with open(fr_path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=0)
    raise RuntimeError("French translations still missing after 4 rounds")


def main():
    pick = pick_niche()
    if not pick:
        report("📚 وكيل الأدلة: كل الأقسام الرائجة لها أدلة، لا جديد هذا الأسبوع.")
        sys.exit(3)
    niche, name_ar, name_en, items = pick
    g, who = write_guide(niche, name_ar, name_en, items)
    french()
    r = subprocess.run([sys.executable, os.path.join(SRC, "publish.py")])
    if r.returncode:
        raise RuntimeError("publish.py failed")
    post, _ = ask_json("You write short Facebook posts for an Algerian audience: Arabic with light Algerian darja, emojis, one short French line.",
                       f"Announce this new buying guide in 6-9 lines and end with the link {SITE}/ar/guides/{g['slug']}/ . "
                       f"Title (ar): {g['ar']['title']}. Summary: {g['ar']['cardp']}. Return JSON {{\"post\": \"...\"}}.", max_tokens=1200)
    slug = g["slug"]
    with open("/tmp/agent_commit_msg", "w") as f:
        f.write(f"guide: {g['en']['title']} (auto, {who})")
    queue_channel(post.get("post", "") or f"📚 دليل جديد: {g['ar']['title']}\n{SITE}/ar/guides/{slug}/")
    report("\n".join([
        f"📚 دليل جديد على DoniaNova ({TODAY})",
        f"العنوان: {g['ar']['title']}",
        f"القسم: {name_ar} ({niche})",
        f"🇩🇿 {SITE}/ar/guides/{slug}/", f"🇬🇧 {SITE}/en/guides/{slug}/", f"🇫🇷 {SITE}/fr/guides/{slug}/",
        f"النموذج المستعمل: {', '.join(dict.fromkeys(USED))}",
        "", "منشور فيسبوك جاهز:", post.get("post", "")]))


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        report(f"❌ وكيل الأدلة فشل ولم ينشر شيئاً: {str(e)[:1500]}")
        sys.exit(1)
