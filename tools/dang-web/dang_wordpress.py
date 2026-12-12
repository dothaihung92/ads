#!/usr/bin/env python3
"""Tạo/đăng bài lên dailythuehungphuc.com qua WordPress REST, gắn Rank Math, rồi kiểm tra sau đăng.
Mặc định tạo bản NHÁP. Chỉ công khai khi có --xuat-ban và đã được chủ duyệt.
Xác thực (đặt biến môi trường, không ghi vào file):
  - Application Password: WP_APP_USER, WP_APP_PASS   (khuyến nghị)
  - hoặc đăng nhập thường: WP_USER, WP_PASS
Lệnh:
  tao   --spec mau/x.json --blocks .../x.wp-blocks.txt [--anh-dai-dien ID] [--chuyen-muc 3] [--xuat-ban]
  duyet --id 2185           chuyển bản nháp sang đăng
  kiem-tra --id 2185        kiểm tra bài (title, meta, canonical, schema, mã 200 khi đã đăng)
Sau khi đăng: Rank Math Instant Indexing tự gửi IndexNow. Với Google: xem nhắc in ra cuối lệnh."""
import argparse, base64, datetime, http.cookiejar, json, os, re, sys, urllib.error, urllib.parse, urllib.request, html

B = "https://dailythuehungphuc.com"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content/chien-dich-seo/NHAT-KY-DANG.jsonl")
cj = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
op.addheaders = list(UA.items())
HDR = {}

def auth():
    if os.environ.get("WP_APP_USER") and os.environ.get("WP_APP_PASS"):
        tok = base64.b64encode(f'{os.environ["WP_APP_USER"]}:{os.environ["WP_APP_PASS"]}'.encode()).decode()
        HDR["Authorization"] = "Basic " + tok; return
    if not os.environ.get("WP_USER"): sys.exit("Thiếu thông tin đăng nhập WordPress (WP_APP_USER/WP_APP_PASS hoặc WP_USER/WP_PASS).")
    op.open(B + "/wp-login.php", timeout=60).read()
    cj.set_cookie(http.cookiejar.Cookie(0, "wordpress_test_cookie", "WP%20Cookie%20check", None, False, "dailythuehungphuc.com", True, False, "/", True, False, None, False, None, None, {}))
    d = urllib.parse.urlencode({"log": os.environ["WP_USER"], "pwd": os.environ["WP_PASS"], "wp-submit": "Log In", "redirect_to": B + "/wp-admin/", "testcookie": "1"}).encode()
    op.open(urllib.request.Request(B + "/wp-login.php", data=d), timeout=60).read()
    n = op.open(B + "/wp-admin/admin-ajax.php?action=rest-nonce", timeout=60).read().decode().strip()
    if not n or n == "0": sys.exit("Đăng nhập WordPress thất bại.")
    HDR["X-WP-Nonce"] = n

def api(method, path, body=None):
    h = dict(HDR); d = None
    if body is not None: d = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    try: return json.load(op.open(urllib.request.Request(B + "/wp-json/" + path, data=d, headers=h, method=method), timeout=180))
    except urllib.error.HTTPError as e: sys.exit(f"LỖI {e.code}: {e.read().decode()[:400]}")

def ghi(sk):
    sk["luc"] = datetime.datetime.now().isoformat(timespec="seconds")
    open(LOG, "a", encoding="utf-8").write(json.dumps(sk, ensure_ascii=False) + "\n")

def kiem_tra(pid):
    p = api("GET", f"wp/v2/posts/{pid}?context=edit&_fields=id,status,slug,link,title")
    pub = p["status"] == "publish"
    url = p["link"] if pub else f"{B}/?p={pid}&preview=true"
    t = op.open(urllib.request.Request(url, headers=HDR), timeout=120).read().decode("utf8", "ignore") if pub or "X-WP-Nonce" in HDR else ""
    g = lambda r: html.unescape((re.findall(r, t, re.S) or [""])[0])
    kq = {"id": pid, "trang_thai": p["status"], "url": p["link"],
          "title": g(r"<title>(.*?)</title>"), "mo_ta": g(r'<meta name="description" content="([^"]*)"'),
          "robots": g(r'<meta name="robots" content="([^"]*)"'), "faq_schema": "FAQPage" in t,
          "h1_trong_trang": len(re.findall(r"<h1[ >]", t))}
    kq["canh_bao"] = [w for ok, w in [(len(kq["title"]) <= 70, "title dài"), ("noindex" not in kq["robots"] or not pub, "đang noindex"), (kq["faq_schema"], "thiếu schema FAQ")] if not ok]
    return kq

def nhac_index(url):
    print("\nLẬP CHỈ MỤC SAU KHI ĐĂNG:\n - Bing/Yandex...: Rank Math Instant Indexing (IndexNow) tự gửi khi đăng bài (đã bật cho Bài viết và Trang).\n - Google: sitemap_index.xml tự cập nhật; link bài từ trang trụ cột và trang chủ; rồi vào Search Console, công cụ Kiểm tra URL, dán:\n   " + url + "\n   và bấm 'Yêu cầu lập chỉ mục' (mỗi ngày khoảng 10 URL). Có thể giao việc này cho agent trình duyệt.")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("lenh", choices=["tao", "duyet", "kiem-tra", "tai-tep", "cap-nhat"]); ap.add_argument("--tep"); ap.add_argument("--spec"); ap.add_argument("--blocks")
    ap.add_argument("--anh-dai-dien", type=int); ap.add_argument("--chuyen-muc", type=int, default=3); ap.add_argument("--id", type=int)
    ap.add_argument("--xuat-ban", action="store_true", help="đăng công khai ngay (chỉ khi chủ đã duyệt)")
    a = ap.parse_args(); auth()
    if a.lenh == "tai-tep":
        ext = os.path.splitext(a.tep)[1].lower()
        if ext not in (".docx", ".doc", ".pdf", ".xlsx", ".xls", ".rtf", ".jpg", ".jpeg", ".png", ".webp"): sys.exit("Chỉ tải lên .docx .doc .pdf .xlsx .xls .rtf .jpg .jpeg .png .webp (không tệp có macro, không .svg).")
        data = open(a.tep, "rb").read()
        if len(data) > 15 * 1024 * 1024: sys.exit("Tệp quá 15MB.")
        h = dict(HDR); h["Content-Disposition"] = 'attachment; filename="%s"' % os.path.basename(a.tep); h["Content-Type"] = "application/octet-stream"
        try: r = json.load(op.open(urllib.request.Request(B + "/wp-json/wp/v2/media", data=data, headers=h, method="POST"), timeout=180))
        except urllib.error.HTTPError as e: sys.exit(f"LỖI {e.code}: {e.read().decode()[:400]}")
        ghi({"lenh": "tai-tep", "id": r["id"], "url": r["source_url"]}); print(json.dumps({"id": r["id"], "url": r["source_url"]}, ensure_ascii=False)); return
    if a.lenh == "cap-nhat":
        sp = json.load(open(a.spec, encoding="utf-8")); seo = sp["seo"]
        cur = api("GET", f"wp/v2/posts/{a.id}?context=edit")
        if cur["status"] != "draft" and not a.xuat_ban: sys.exit("Chỉ cập nhật bài đang ở trạng thái nháp (bài đã công khai cần --xuat-ban).")
        r = api("POST", f"wp/v2/posts/{a.id}", {"title": sp["title"], "slug": seo["slug"], "content": open(a.blocks, encoding="utf-8").read(), "excerpt": seo["description"]})
        api("POST", "rankmath/v1/updateMeta", {"objectID": a.id, "objectType": "post", "meta": {"rank_math_title": seo["title"], "rank_math_description": seo["description"], "rank_math_focus_keyword": ",".join([seo["focus_keyword"]] + seo.get("secondary_keywords", []))}})
        ghi({"lenh": "cap-nhat", "id": a.id, "trang_thai": r["status"]}); print(json.dumps(kiem_tra(a.id), ensure_ascii=False, indent=1)); return
    if a.lenh == "tao":
        sp = json.load(open(a.spec, encoding="utf-8")); seo = sp["seo"]
        r = api("POST", "wp/v2/posts", {"title": sp["title"], "slug": seo["slug"], "status": "publish" if a.xuat_ban else "draft",
              "content": open(a.blocks, encoding="utf-8").read(), "excerpt": seo["description"], "categories": [a.chuyen_muc],
              **({"featured_media": a.anh_dai_dien} if a.anh_dai_dien else {})})
        api("POST", "rankmath/v1/updateMeta", {"objectID": r["id"], "objectType": "post", "meta": {"rank_math_title": seo["title"], "rank_math_description": seo["description"], "rank_math_focus_keyword": ",".join([seo["focus_keyword"]] + seo.get("secondary_keywords", []))}})
        ghi({"lenh": "tao", "id": r["id"], "slug": seo["slug"], "trang_thai": r["status"]})
        print(json.dumps(kiem_tra(r["id"]), ensure_ascii=False, indent=1))
        print("Mở trình soạn thảo để xem điểm Rank Math:", f"{B}/wp-admin/post.php?post={r['id']}&action=edit")
        if r["status"] == "publish": nhac_index(r["link"])
    elif a.lenh == "duyet":
        r = api("POST", f"wp/v2/posts/{a.id}", {"status": "publish"}); ghi({"lenh": "duyet", "id": a.id, "trang_thai": r["status"]})
        print(json.dumps(kiem_tra(a.id), ensure_ascii=False, indent=1)); nhac_index(r["link"])
    else:
        print(json.dumps(kiem_tra(a.id), ensure_ascii=False, indent=1))

if __name__ == "__main__": main()
