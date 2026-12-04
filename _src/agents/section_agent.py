#!/usr/bin/env python3
"""Sections agent (GitHub Actions). DeepSeek writes, Claude only as backup.
Enriches section pages (/c/<niche>/) that still have short content: adds 3 original explanatory
blocks and 3 extra FAQs (ar + en; French via fr_dict), so Google sees each page as useful and unique.
Usage: section_agent.py [count]   Exit 0 = pages enriched, 3 = nothing left, 1 = failed (nothing published)."""
import json, os, re, subprocess, sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm import ask_json, USED  # noqa: E402
from notify import report  # noqa: E402
from guide_agent import french, TREND_FIRST  # noqa: E402

CATP_PATH = os.path.join(SRC, "catpages.json")
# pages Google crawled but did not index (Search Console, Dec 2026) first
PRIORITY = ["kidstab", "transbuds", "cable", "massager", "headphone", "wcharge", "ringscan", "toothbrush"]

SYSTEM = """You write helpful, honest buying advice for DoniaNova, an AliExpress affiliate site in Arabic and English.
STRICT RULES:
- Original, practical, specific to THIS product type. No filler, no marketing hype, no superlatives like "best ever".
- Never invent statistics, prices, test results, brand claims or certifications. Use ranges only if widely known (e.g. typical battery hours) and say "usually"/"often".
- No health or medical claims; for body-related gadgets say they are not medical devices.
- No URLs, no emojis, no prices, no store names other than AliExpress.
- Do not repeat the existing intro, tips or FAQ you are given; add NEW information.
- Arabic: clear Modern Standard Arabic, natural, not a literal translation. English: plain and friendly.
Return ONLY JSON."""

SCHEMA = """Return JSON:
{"en":{"more":[["<heading>",["<paragraph>","<paragraph>"]], ... exactly 3 blocks],
       "faq2":[["<question>","<answer>"], ... exactly 3]},
 "ar":{"more":[...same structure, 3 blocks...],"faq2":[...3...]}}
Blocks to write, in this order:
1) Who it is for (and who should skip it) - 2 paragraphs.
2) The specs that really matter and how to read them on a product page - 2 or 3 paragraphs.
3) Common mistakes buyers make and how to avoid them (shipping, returns, fake specs, compatibility) - 2 paragraphs.
Each paragraph 35-90 words. Each FAQ answer 25-70 words. Questions must be ones real buyers search for."""


def words(s):
    return len(re.findall(r"\w+", s)) if isinstance(s, str) else -1


def validate(out):
    errs = []
    for L in ("en", "ar"):
        x = out.get(L) or {}
        more, faq2 = x.get("more"), x.get("faq2")
        if not (isinstance(more, list) and len(more) == 3):
            errs.append(f"{L}.more must have 3 blocks"); continue
        for i, b in enumerate(more):
            if not (isinstance(b, list) and len(b) == 2 and isinstance(b[0], str) and isinstance(b[1], list) and 2 <= len(b[1]) <= 3):
                errs.append(f"{L}.more[{i}] bad shape"); continue
            for p in b[1]:
                if not isinstance(p, str) or not 25 <= words(p) <= 120:
                    errs.append(f"{L}.more[{i}] paragraph length {words(str(p))} words")
        if not (isinstance(faq2, list) and len(faq2) == 3 and all(isinstance(q, list) and len(q) == 2 for q in faq2)):
            errs.append(f"{L}.faq2 must have 3 [q,a]")
        else:
            for q, a in faq2:
                if not isinstance(q, str) or not 15 <= words(a) <= 100: errs.append(f"{L}.faq2 answer length {words(a)}")
        blob = json.dumps(x, ensure_ascii=False)
        if re.search(r"https?://|www\.|[$€£]\s?\d|\d\s?(USD|DZD|SAR|EUR)", blob): errs.append(f"{L}: URLs or prices are not allowed")
    return errs


def enrich(k, C):
    base = {L: {f: C[L][f] for f in ("title", "intro", "tips", "avoid", "faq")} for L in ("en", "ar")}
    user = f"Product type key: {k}\nExisting page content (do not repeat):\n{json.dumps(base, ensure_ascii=False)}\n\n{SCHEMA}"
    last = ""
    for attempt in range(3):
        prefer = "claude" if attempt == 2 else "deepseek"
        out, who = ask_json(SYSTEM, user + last, max_tokens=6000, prefer=prefer)
        errs = validate(out)
        print(f"{k} attempt {attempt+1} ({who}): {'OK' if not errs else 'invalid: ' + '; '.join(errs[:4])}")
        if not errs:
            return out
        last = "\n\nYour previous answer was rejected: " + "; ".join(errs[:8]) + ". Fix all of it."
    return None


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8
    cat = json.load(open(CATP_PATH, encoding="utf-8"))
    order = [k for k in PRIORITY + TREND_FIRST if k in cat] + list(cat)
    todo = [k for k in dict.fromkeys(order) if "more" not in cat[k]["en"]][:n]
    if not todo:
        report("🧭 وكيل الأقسام: كل صفحات الأقسام محسّنة، لا شيء جديد."); sys.exit(3)
    done = []
    for k in todo:
        try:
            out = enrich(k, cat[k])
        except Exception as e:   # one bad section must not stop the others
            print(f"{k}: skipped ({e})"); out = None
        if not out:
            continue
        for L in ("en", "ar"):
            cat[k][L]["more"] = out[L]["more"]; cat[k][L]["faq2"] = out[L]["faq2"]
        done.append(k)
        with open(CATP_PATH, "w", encoding="utf-8") as f:
            json.dump(cat, f, ensure_ascii=False, indent=1)
    if not done:
        raise RuntimeError("no section passed validation")
    french()
    r = subprocess.run([sys.executable, os.path.join(SRC, "publish.py")])
    if r.returncode:
        raise RuntimeError("publish.py failed")
    left = sum("more" not in v["en"] for v in cat.values())
    with open("/tmp/agent_commit_msg", "w") as f:
        f.write(f"sections: enrich {', '.join(done)} (auto)")
    report("\n".join([f"🧭 وكيل الأقسام: حسّنت {len(done)} أقسام ({len(done)*3} صفحات بثلاث لغات)",
                      "، ".join(cat[k]["ar"]["title"] for k in done),
                      f"المتبقي: {left} قسماً", f"النموذج المستعمل: {', '.join(dict.fromkeys(USED))}"]))


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        report(f"❌ وكيل الأقسام فشل ولم ينشر شيئاً: {str(e)[:1500]}")
        sys.exit(1)
