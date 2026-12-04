"""Optional run report: GitHub job summary + Telegram message to the owner (if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID are set)."""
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
