"""Run report + public channel post.
Optional run report: GitHub job summary + Telegram message to the owner (if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID are set)."""
import json, os, urllib.request

def report(text):
    print(text)
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a", encoding="utf-8") as f:
            f.write(text + "\n")
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if tok and chat:
        try:
            body = json.dumps({"chat_id": chat, "text": text[:4000], "disable_web_page_preview": True}).encode()
            urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage", data=body,
                                   headers={"Content-Type": "application/json"}), timeout=20)
        except Exception as e:
            print("[notify] telegram failed:", e)


CHANNEL_FILE = "/tmp/channel_post.txt"

def queue_channel(text):
    """Save a public post; the workflow sends it to the Telegram channel only after the site is pushed."""
    with open(CHANNEL_FILE, "w", encoding="utf-8") as f:
        f.write(text)

def send_channel():
    tok = (os.environ.get("TELEGRAM_BOT_TOKEN") or "").strip()
    chan = (os.environ.get("TELEGRAM_CHANNEL_ID") or "").strip() or "@donianova_deals"
    if not (tok and os.path.exists(CHANNEL_FILE)):
        print("[channel] nothing to send or no bot token"); return
    text = open(CHANNEL_FILE, encoding="utf-8").read().strip()
    if not text:
        return
    body = json.dumps({"chat_id": chan, "text": text[:4000]}).encode()
    try:
        r = urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage", data=body,
                                   headers={"Content-Type": "application/json"}), timeout=20)
        print("[channel] posted to", chan, r.status)
    except Exception as e:
        msg = getattr(e, "read", lambda: b"")().decode("utf-8", "replace")
        print("[channel] failed:", e, msg[:300])


if __name__ == "__main__":
    send_channel()
