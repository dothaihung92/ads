#!/usr/bin/env python3
"""Gửi tin nhắn/tệp tới Telegram của chủ. Token và chat ID lấy từ biến môi trường
TELEGRAM_BOT_TOKEN và TELEGRAM_CHAT_ID (không ghi vào mã, không in ra).

  python3 gui_telegram.py --kiem-tra                     # chỉ kiểm tra bot, không gửi
  python3 gui_telegram.py --tin "nội dung"               # gửi văn bản (tự chia khúc 3800 ký tự)
  python3 gui_telegram.py --tin-tu-tep bai.txt           # gửi nội dung tệp
  python3 gui_telegram.py --tep bai.html --chu-thich "Bản nháp"   # gửi tệp đính kèm
"""
import argparse, json, os, sys, urllib.request, urllib.parse, uuid

def _env():
    t, c = os.environ.get("TELEGRAM_BOT_TOKEN", ""), os.environ.get("TELEGRAM_CHAT_ID", "")
    if not t or not c:
        sys.exit("Thiếu TELEGRAM_BOT_TOKEN hoặc TELEGRAM_CHAT_ID trong biến môi trường.")
    return t, c

def _goi(token, method, data=None, files=None):
    url = "https://api.telegram.org/bot%s/%s" % (token, method)
    if files:
        b = uuid.uuid4().hex
        body = b""
        for k, v in (data or {}).items():
            body += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (b, k, v)).encode()
        for k, (name, content) in files.items():
            body += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"; filename=\"%s\"\r\nContent-Type: application/octet-stream\r\n\r\n" % (b, k, name)).encode() + content + b"\r\n"
        body += ("--%s--\r\n" % b).encode()
        req = urllib.request.Request(url, body, {"Content-Type": "multipart/form-data; boundary=" + b})
    else:
        req = urllib.request.Request(url, urllib.parse.urlencode(data or {}).encode())
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        # không in URL (có token); chỉ in mã lỗi và mô tả của Telegram
        try: mo_ta = json.load(e).get("description", "")
        except Exception: mo_ta = ""
        sys.exit("Telegram trả lỗi %s: %s" % (e.code, mo_ta))

def chia(txt, n=3800):
    out, cur = [], ""
    for para in txt.split("\n"):
        while len(para) > n:
            if cur: out.append(cur); cur = ""
            out.append(para[:n]); para = para[n:]
        if len(cur) + len(para) + 1 > n:
            out.append(cur); cur = para
        else:
            cur = cur + "\n" + para if cur else para
    if cur: out.append(cur)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kiem-tra", action="store_true")
    ap.add_argument("--tin"); ap.add_argument("--tin-tu-tep")
    ap.add_argument("--tep"); ap.add_argument("--chu-thich", default="")
    a = ap.parse_args()
    token, chat = _env()
    if a.kiem_tra:
        r = _goi(token, "getMe")
        print("Bot OK: @%s" % r["result"]["username"]); return
    if a.tin or a.tin_tu_tep:
        txt = a.tin if a.tin else open(a.tin_tu_tep, encoding="utf-8").read()
        for k in chia(txt):
            _goi(token, "sendMessage", {"chat_id": chat, "text": k, "disable_web_page_preview": "true"})
        print("Đã gửi văn bản."); return
    if a.tep:
        _goi(token, "sendDocument", {"chat_id": chat, "caption": a.chu_thich[:1000]},
             {"document": (os.path.basename(a.tep), open(a.tep, "rb").read())})
        print("Đã gửi tệp."); return
    ap.print_help()

if __name__ == "__main__":
    main()
