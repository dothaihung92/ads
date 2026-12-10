#!/usr/bin/env python3
"""Đăng bài lên fanpage Đại Lý Thuế Hưng Phúc qua Facebook Graph API.

Mặc định CHỈ CHẠY THỬ (in ra việc sẽ làm). Thêm --that để đăng thật.
Token KHÔNG nằm trong file này. Lấy từ biến môi trường FB_PAGE_TOKEN
(trong cloud, token được proxy gắn vào header; tại máy bạn, đặt biến môi trường).

Chọn trang: --trang hungphuc (mặc định, Đại Lý Thuế Hưng Phúc) hoặc --trang groupkt (Group Kế Toán HCM).
Lệnh:
  kiem-tra                               xác nhận token và trang
  van-ban  --noi-dung "..." [--link URL] đăng bài chữ (có thể kèm link)
  anh      --file a.jpg --noi-dung "..." đăng bài có ảnh
  video    --file a.mp4 --noi-dung "..." --tieu-de "..." đăng video
  lich     --noi-dung "..." --luc "2026-12-12 08:30"  hẹn giờ (chữ hoặc kèm --link)
Nhật ký đăng: nhat-ky-dang.jsonl (để không đăng trùng cùng nội dung).
"""
import argparse, hashlib, json, mimetypes, os, sys, time, uuid, urllib.request, urllib.error, urllib.parse, datetime

# Hai trang của bạn (ID lấy từ /me/accounts). Chọn bằng --trang hungphuc | groupkt
TRANG = {"hungphuc": "106287300871462", "groupkt": "378290912976923"}
PAGE_ID = TRANG["hungphuc"]
API = "https://graph.facebook.com/v21.0"
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nhat-ky-dang.jsonl")
TOKEN = "dummy-token-duoc-proxy-thay"  # token thật do proxy gắn vào header, hoặc biến FB_PAGE_TOKEN_<TÊN> khi chạy trên máy bạn

def req(method, path, fields=None, files=None):
    url = f"{API}/{path}"
    headers = {"Authorization": f"Bearer {TOKEN}"}
    data = None
    if files:
        b = uuid.uuid4().hex
        parts = []
        for k, v in (fields or {}).items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        for k, p in files.items():
            ct = mimetypes.guess_type(p)[0] or "application/octet-stream"
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{os.path.basename(p)}"\r\nContent-Type: {ct}\r\n\r\n'.encode() + open(p, "rb").read() + b"\r\n")
        parts.append(f"--{b}--\r\n".encode())
        data = b"".join(parts)
        headers["Content-Type"] = f"multipart/form-data; boundary={b}"
    elif method == "POST":
        data = urllib.parse.urlencode(fields or {}).encode()
    elif fields:
        url += "?" + urllib.parse.urlencode(fields)
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=600) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf8", "ignore")
        sys.exit(f"LỖI {e.code}: {body[:600]}")

def da_dang(h):
    if not os.path.exists(LOG): return False
    return any(json.loads(l).get("hash") == h for l in open(LOG, encoding="utf8"))

def ghi(loai, noidung, kq, h):
    with open(LOG, "a", encoding="utf8") as f:
        f.write(json.dumps({"luc": datetime.datetime.now().isoformat(timespec="seconds"), "loai": loai, "hash": h, "noi_dung": noidung[:80], "ket_qua": kq}, ensure_ascii=False) + "\n")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("lenh", choices=["kiem-tra", "van-ban", "anh", "video", "lich"])
    ap.add_argument("--trang", choices=list(TRANG), default="hungphuc", help="trang cần đăng")
    ap.add_argument("--noi-dung", default=""); ap.add_argument("--link"); ap.add_argument("--file")
    ap.add_argument("--tieu-de", default=""); ap.add_argument("--luc")
    ap.add_argument("--that", action="store_true", help="đăng thật (mặc định chỉ chạy thử)")
    ap.add_argument("--dang-lai", action="store_true", help="cho phép đăng lại nội dung đã đăng")
    a = ap.parse_args()
    global PAGE_ID, TOKEN
    PAGE_ID = TRANG[a.trang]
    TOKEN = os.environ.get("FB_PAGE_TOKEN_" + a.trang.upper(), TOKEN)
    if a.lenh == "kiem-tra":
        print(json.dumps(req("GET", PAGE_ID, {"fields": "id,name,link,fan_count"}), ensure_ascii=False, indent=2)); return
    h = hashlib.sha1((a.trang + a.lenh + a.noi_dung + (a.link or "") + (os.path.basename(a.file) if a.file else "")).encode()).hexdigest()[:12]
    if da_dang(h) and not a.dang_lai:
        sys.exit("Nội dung này đã đăng trước đó (xem nhat-ky-dang.jsonl). Thêm --dang-lai nếu muốn đăng lại.")
    mo_ta = {"lệnh": a.lenh, "trang": f"{a.trang} ({PAGE_ID})", "nội dung": a.noi_dung, "link": a.link, "file": a.file, "hẹn giờ": a.luc}
    if not a.that:
        print("CHẠY THỬ, chưa đăng gì. Thêm --that để đăng thật.\n" + json.dumps(mo_ta, ensure_ascii=False, indent=2)); return
    f = {"message": a.noi_dung}
    if a.link: f["link"] = a.link
    if a.lenh == "lich":
        t = int(time.mktime(time.strptime(a.luc, "%Y-%m-%d %H:%M")))
        f.update(published="false", scheduled_publish_time=str(t)); kq = req("POST", f"{PAGE_ID}/feed", f)
    elif a.lenh == "van-ban": kq = req("POST", f"{PAGE_ID}/feed", f)
    elif a.lenh == "anh": kq = req("POST", f"{PAGE_ID}/photos", {"caption": a.noi_dung}, {"source": a.file})
    else: kq = req("POST", f"{PAGE_ID}/videos", {"description": a.noi_dung, "title": a.tieu_de}, {"source": a.file})
    ghi(a.lenh, a.noi_dung, kq, h); print("ĐÃ ĐĂNG:", json.dumps(kq, ensure_ascii=False))

if __name__ == "__main__": main()
