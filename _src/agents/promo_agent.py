#!/usr/bin/env python3
"""Campaign agent (GitHub Actions). Input: an AliExpress Affiliate Program newsletter (text) sent by the
Gmail Apps Script through repository_dispatch, or a file path for manual runs.
DeepSeek extracts the campaign, Claude is only the backup. Every code is verified against the email text
before promos.json is updated. Exit 0 = updated, 3 = nothing new, 1 = failed."""
import datetime, json, os, re, sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm import ask_json, USED  # noqa: E402
from notify import report, queue_channel  # noqa: E402
SITE = "https://nova.donialabstech.online"

PROMOS = os.path.join(ROOT, "promos.json")
NOW = datetime.datetime.now(datetime.timezone.utc)


def P(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def load_email():
    ev = os.environ.get("GITHUB_EVENT_PATH")
    if len(sys.argv) > 1:
        return open(sys.argv[1], encoding="utf-8").read(), "manual"
    if ev and os.path.exists(ev):
        e = json.load(open(ev, encoding="utf-8"))
        cp = e.get("client_payload") or {}
        if cp.get("text"):
            return cp["text"], f"{cp.get('date','')} {cp.get('subject','')}".strip()
    raise RuntimeError("no newsletter text in the event payload")


SCHEMA = """Return JSON: {"campaigns":[{"id":"<short-id>","start":"<UTC ISO, e.g. 2026-12-07T08:00:00Z>","end":"<UTC ISO>",
"name":{"ar":"","en":"","fr":""},"benefit":{"ar":"","en":"","fr":""},
"regions":{
 "global":{"start":"","end":"","cur":"$","codes":[["CODE",min_spend,discount],...]},
 "gcc":{"start":"","end":"","name":{"ar":"","en":"","fr":""},"cur":"SAR","codes":[...]},
 "fr":{"start":"","end":"","name":{"ar":"","en":"","fr":""},"cur":"€","codes":[...]}}}]}"""

RULES = """You extract AliExpress affiliate promotion data. Rules:
- Only campaigns whose end is in the future and whose start is within the next 45 days.
- "global" = the generic code block (e.g. OTSBF03 : $15-$3) valid for countries NOT in its "Not available" list. Include it ONLY if Algeria (DZ) is NOT in that list.
- "gcc" = the block for "SA, AE, KW, OM, BH, QA" (amounts in SAR, e.g. "GCC8 71 SAR-8 SAR" -> ["GCC8",71,8]).
- "fr" = the FR block (amounts in €, e.g. "12CSFR02 : €19-€2" -> ["12CSFR02",19,2]).
- codes = [code, minimum_spend, discount] ordered by minimum spend; copy codes EXACTLY, never invent one. Omit a region you are not sure about.
- Convert times to UTC: PT/PST in Nov-Mar = UTC-8 (PDT summer UTC-7); CET UTC+1 (CEST UTC+2); KSA UTC+3; BRT UTC-3. "00:00-23:59:59" end means the last second of that day.
- campaign start = earliest region start, campaign end = latest region end.
- Names: natural Arabic and French (e.g. "تخفيضات الكريسماس وموسم الهدايا", "Promo de Noël"). benefit: one short honest line per language, no invented percentages.
""" + SCHEMA


def validate(new, text):
    errs = []
    flat = re.sub(r"\s+", " ", text)
    for c in new.get("campaigns", []):
        try:
            if not P(c["start"]) < P(c["end"]): errs.append(f"{c.get('id')}: start >= end")
            if P(c["end"]) < NOW: errs.append(f"{c.get('id')}: already ended")
        except Exception:
            errs.append(f"{c.get('id')}: bad dates"); continue
        for k in ("ar", "en", "fr"):
            if not (c.get("name") or {}).get(k): errs.append(f"{c.get('id')}: missing name.{k}")
        for rk, r in (c.get("regions") or {}).items():
            if rk not in ("global", "gcc", "fr"): errs.append(f"unknown region {rk}"); continue
            try:
                if not P(r["start"]) < P(r["end"]): errs.append(f"{rk}: start >= end")
            except Exception:
                errs.append(f"{rk}: bad dates")
            if r.get("cur") != {"global": "$", "gcc": "SAR", "fr": "€"}[rk]: errs.append(f"{rk}: wrong currency")
            codes = r.get("codes") or []
            if not codes: errs.append(f"{rk}: no codes")
            for k in codes:
                if not (isinstance(k, list) and len(k) == 3 and isinstance(k[0], str) and all(isinstance(x, (int, float)) for x in k[1:])):
                    errs.append(f"{rk}: malformed code {k}"); continue
                if not re.search(r"(?<![A-Z0-9])" + re.escape(k[0]) + r"(?![A-Z0-9])", flat):
                    errs.append(f"{rk}: code {k[0]} not found in the email")
                elif not (k[2] < k[1]): errs.append(f"{rk}: {k[0]} discount must be below min spend")
    return errs


def main():
    text, src = load_email()
    text = re.sub(r"https?://\S+", "", text)[:60000]
    current = json.load(open(PROMOS, encoding="utf-8")) if os.path.exists(PROMOS) else {"campaigns": []}
    msg = f"Today (UTC): {NOW.isoformat()}\n\nNewsletter:\n{text}"
    new = None
    for attempt in range(3):
        out, who = ask_json(RULES, msg, max_tokens=6000, prefer="claude" if attempt == 2 else "deepseek")
        errs = validate(out, text)
        print(f"attempt {attempt+1} ({who}):", "OK" if not errs else errs)
        if not errs:
            new = out; break
        msg = f"Today (UTC): {NOW.isoformat()}\n\nNewsletter:\n{text}\n\nYour previous JSON had these errors, fix them:\n" + "\n".join(errs)
    if new is None:
        raise RuntimeError("extraction never passed validation")
    if not new.get("campaigns"):
        report(f"🛍️ وكيل الحملات: لا حملة قادمة في الرسالة ({src}).")
        sys.exit(3)
    # merge: keep still-running campaigns from the current file that the email does not replace
    ids = {c["id"] for c in new["campaigns"]}
    def codes(c):
        return {k[0] for r in c.get("regions", {}).values() for k in r.get("codes", [])}
    new_codes = set().union(*(codes(c) for c in new["campaigns"]))
    # drop expired ones, same id, or any campaign sharing a code with the email (same campaign under another id)
    keep = [c for c in current.get("campaigns", [])
            if c.get("id") not in ids and P(c["end"]) > NOW and not (codes(c) & new_codes)]
    camps = sorted(keep + new["campaigns"], key=lambda c: c["start"])
    if json.dumps(camps, sort_keys=True) == json.dumps(current.get("campaigns", []), sort_keys=True):
        report("🛍️ وكيل الحملات: لا جديد، الحملات على الموقع مطابقة للرسالة.")
        sys.exit(3)
    data = {"updated": NOW.date().isoformat(), "source": f"AliExpress Affiliate Program newsletter ({src})", "campaigns": camps}
    with open(PROMOS, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    alg = lambda s: (P(s) + datetime.timedelta(hours=1)).strftime("%d/%m %H:%M")
    lines = ["🛍️ حملة جديدة على DoniaNova:"]
    for c in new["campaigns"]:
        lines.append(f"• {c['name']['ar']}: من {alg(c['start'])} إلى {alg(c['end'])} (توقيت الجزائر)")
        for rk, r in c.get("regions", {}).items():
            lines.append(f"   {({'global':'🇩🇿 عالمي','gcc':'🇸🇦 الخليج','fr':'🇫🇷 فرنسا'})[rk]}: {len(r['codes'])} أكواد ({r['codes'][0][0]} …)")
    lines.append(f"النموذج المستعمل: {', '.join(dict.fromkeys(USED))}")
    with open("/tmp/agent_commit_msg", "w") as f:
        f.write("promos: " + ", ".join(c["name"]["en"] for c in new["campaigns"]) + " (auto)")
    pub = []
    for c in new["campaigns"]:
        g = c.get("regions", {}).get("global")
        pub.append(f"🔥 {c['name']['ar']} على علي إكسبريس")
        pub.append(f"📅 من {alg(c['start'])} إلى {alg(c['end'])} (توقيت الجزائر)")
        if c.get("benefit", {}).get("ar"):
            pub.append(f"🎁 {c['benefit']['ar']}")
        if g:
            pub.append("🎟️ أكواد الخصم:")
            pub += [f"• {k} : خصم {d}{g['cur']} عند شراء {m}{g['cur']}" for k, m, d in g["codes"]]
        pub.append("")
    pub.append(f"🇸🇦 أكواد الخليج و🇫🇷 أكواد فرنسا على الموقع: {SITE}/ar/")
    pub.append("DoniaNova — نختار لك الأفضل بأمانة ✨")
    queue_channel("\n".join(pub))
    report("\n".join(lines))


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        report(f"❌ وكيل الحملات فشل ولم يغيّر الموقع: {str(e)[:1500]}")
        sys.exit(1)
