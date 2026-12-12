#!/usr/bin/env python3
"""Đổi tiêu đề SEO (rank_math_title) theo bảng CSV, theo lô, có sao lưu và kiểm tra trang công khai.
  python3 sua_tieu_de_seo.py <csv> <lô_bắt_đầu> <lô_số_dòng> [--that]
Mặc định chạy thử (chỉ in). Chỉ đổi tiêu đề SEO; KHÔNG đổi mô tả, tiêu đề bài, đường dẫn, schema."""
import csv, sys, os, re, json, time, urllib.request, urllib.parse, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dang_wordpress as w
src, a, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); that = "--that" in sys.argv
w.auth()
rows = [r for r in csv.DictReader(open(src, encoding="utf-8-sig")) if int(r["dai_hien_tai"] or 0) > 60 and 0 < int(r["dai_title_moi"] or 0) <= 60 and r["url"].rstrip("/") != "https://dailythuehungphuc.com"]
lo = rows[a:a + n]
def trang(url):
    u = url + ("&" if "?" in url else "?") + "kt=%d" % time.time()
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    h = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    m = re.search(r"<title>(.*?)</title>", h, re.S); return html.unescape(m.group(1).strip()) if m else ""
def tim_id(url):
    slug = url.rstrip("/").split("/")[-1]
    for kind in ("posts", "pages"):
        r = w.api("GET", f"wp/v2/{kind}?slug={slug}&context=edit&status=publish,draft")
        if r: return r[0]["id"]
    return None
out = "content/chien-dich-seo/ky-thuat/truoc-khi-sua-title.csv"
new = not os.path.exists(out)
f = open(out, "a", encoding="utf-8", newline=""); wr = csv.writer(f)
if new: wr.writerow(["url", "id", "title_cu_tren_trang", "title_moi", "luc"])
for r in lo:
    url, tm = r["url"], r["title_moi"].strip()
    cu = trang(url); pid = tim_id(url)
    print(f"- {url}\n    id={pid} | cũ: {cu} ({len(cu)}) | mới: {tm} ({len(tm)})")
    if pid is None: print("    KHÔNG TÌM THẤY ID, bỏ qua"); continue
    wr.writerow([url, pid, cu, tm, time.strftime("%Y-%m-%d %H:%M:%S")]); f.flush()
    if that:
        w.api("POST", "rankmath/v1/updateMeta", {"objectID": pid, "objectType": "post", "meta": {"rank_math_title": tm}})
if that:
    time.sleep(4)
    for r in lo:
        sau = trang(r["url"]); ok = html.unescape(sau).strip().startswith(r["title_moi"].strip()[:40])
        print(("ĐẠT " if ok else "LỆCH"), r["url"], "->", sau, f"({len(sau)})")
