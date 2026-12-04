"""LLM helper for the DoniaNova agents: DeepSeek first (main key), Claude (Anthropic) only as a backup."""
import json, os, re, time, urllib.request, urllib.error

DEEPSEEK_MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")
ANTHROPIC_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5")
USED = []  # which provider answered each call, for the run summary


def _post(url, headers, body, timeout=240):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")


def _deepseek(system, user, max_tokens):
    key = (os.environ.get("DEEPSEEK_API_KEY") or "").strip().strip('"').strip()
    if not key:
        raise RuntimeError("no DEEPSEEK_API_KEY")
    j = _post("https://api.deepseek.com/chat/completions",
              {"Content-Type": "application/json", "Authorization": "Bearer " + key},
              {"model": DEEPSEEK_MODEL, "temperature": 0.3, "max_tokens": max_tokens,
               "response_format": {"type": "json_object"},
               "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]})
    return j["choices"][0]["message"]["content"]


def _claude(system, user, max_tokens):
    key = (os.environ.get("ANTHROPIC_API_KEY") or "").strip().strip('"').strip()
    if not key:
        raise RuntimeError("no ANTHROPIC_API_KEY")
    last = None
    for model in dict.fromkeys([ANTHROPIC_MODEL, "claude-sonnet-5-5", "claude-sonnet-4-5"]):
        try:
            j = _post("https://api.anthropic.com/v1/messages",
                      {"Content-Type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01"},
                      {"model": model, "max_tokens": max_tokens, "system": system,
                       "messages": [{"role": "user", "content": user + "\n\nReturn ONLY the JSON object, no prose."}]})
            return "".join(b.get("text", "") for b in j.get("content", []))
        except RuntimeError as e:
            last = e
            if "model" not in str(e).lower():
                raise
            print(f"[llm] claude model {model} unavailable, trying next")
    raise last


def parse_json(txt):
    txt = txt.strip()
    m = re.search(r"\{[\s\S]*\}", txt)
    return json.loads(m.group(0) if m else txt)


def ask_json(system, user, max_tokens=8000, prefer="deepseek"):
    """Return (parsed_json, provider). Tries DeepSeek twice, then Claude once."""
    order = [("deepseek", _deepseek), ("deepseek", _deepseek), ("claude", _claude)]
    if prefer == "claude":
        order = [("claude", _claude), ("deepseek", _deepseek)]
    last = None
    for name, fn in order:
        try:
            out = parse_json(fn(system, user, max_tokens))
            USED.append(name)
            return out, name
        except Exception as e:  # network error, bad JSON, missing key...
            last = e
            print(f"[llm] {name} failed: {str(e)[:200]}")
            time.sleep(3)
    raise RuntimeError(f"all providers failed: {last}")
