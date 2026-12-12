#!/usr/bin/env python3
"""Kiểm tra chuẩn SEO của một bài mới TRƯỚC khi đăng.
Dùng: python3 kiem_tra_seo.py mau/ten-bai.json ../../content/.../ten-bai.html [tin|huong-dan]
Loại 'tin' (bài tin chính sách): từ ≥ 800, FAQ ≥ 3. Mặc định 'huong-dan': từ ≥ 1.200, FAQ ≥ 4.
Trả về mã thoát 1 nếu có mục KHÔNG ĐẠT. Chuẩn lấy từ Lệnh 110 (bản 3)."""
import json, re, sys, html, unicodedata

def khong_dau(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()

def main(spec_path, html_path, loai="huong-dan"):
    tin = loai == "tin"; min_words = 800 if tin else 1200; min_faq = 3 if tin else 4
    sp = json.load(open(spec_path, encoding="utf-8")); seo = sp["seo"]
    page = open(html_path, encoding="utf-8").read()
    body = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", "", page)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body)); text = re.sub(r"\s+", " ", text)
    words = re.findall(r"\w+", text, re.U); n = len(words)
    kw = seo["focus_keyword"].lower(); title = seo["title"]; desc = seo["description"]; slug = seo["slug"]
    cnt = text.lower().count(kw)
    first100 = " ".join(words[:100]).lower()
    h2s = [re.sub(r"<[^>]+>", "", html.unescape(h)).lower() for h in re.findall(r"<h2[^>]*>(.*?)</h2>", page, re.S)]
    imgs = re.findall(r"<img [^>]*>", page); noalt = [i for i in imgs if not re.search(r'alt="[^"]+"', i)]
    alt_kw = any(kw in (re.search(r'alt="([^"]*)"', i) or [None, ""])[1].lower() for i in imgs)
    links = re.findall(r'<a [^>]*href="([^"]+)"', page)
    internal = {l for l in links if "dailythuehungphuc.com" in l and not l.startswith(("tel:", "mailto:"))}
    external = {l for l in links if l.startswith("http") and "dailythuehungphuc.com" not in l and "zalo.me" not in l}
    faq = len(sp.get("faq", []))
    dens = cnt / max(n, 1) * 100  # số lần xuất hiện cụm từ khóa trên 100 từ
    kt = lambda ok, ten, ct: (ok, ten, ct)
    R = [
     kt(len(title) <= 60 and kw.split()[0] in title.lower(), "Title SEO ≤ 60 ký tự, có từ khóa", f"{len(title)} ký tự"),
     kt(140 <= len(desc) <= 160 and kw in desc.lower(), "Mô tả meta 140-160 ký tự, có từ khóa", f"{len(desc)} ký tự"),
     kt(re.fullmatch(r"[a-z0-9\-]{10,75}", slug) is not None and all(w in slug for w in khong_dau(" ".join(re.findall(r"\w+", kw))).split()[:3]), "Slug không dấu, có từ khóa", slug),
     kt(n >= min_words, f"Từ ≥ {min_words:,}".replace(",", "."), f"{n} từ"),
     kt(" ".join(re.findall(r"\w+", kw)) in first100, "Từ khóa trong 100 từ đầu", ""),
     kt(any(kw.split()[0] in h and kw.split()[-1] in h for h in h2s) or any(kw in h for h in h2s), "Có H2 chứa từ khóa", f"{len(h2s)} H2"),
     kt("<h1" not in page.lower() or bool(sp.get("hero_h1")), "Không có H1 trong nội dung (tiêu đề WP là H1)", ""),
     kt(cnt >= 3 and dens <= 1.5, "Từ khóa xuất hiện ≥ 3 lần, mật độ ≤ 1,5% (không nhồi)", f"{cnt} lần, {dens:.1f}%"),
     kt(not noalt and bool(imgs), "Mọi ảnh có alt", f"{len(imgs)} ảnh, thiếu alt {len(noalt)}"),
     kt(alt_kw or not imgs, "Có alt chứa từ khóa", ""),
     kt(len(internal) >= 3, "≥ 3 liên kết nội bộ", f"{len(internal)}"),
     kt(len(external) >= 1, "≥ 1 liên kết ngoài nguồn chính thống", f"{len(external)}"),
     kt(faq >= min_faq and "FAQPage" in page, f"FAQ ≥ {min_faq} câu có schema", f"{faq} câu"),
     kt("cập nhật ngày" in text.lower(), "Có ngày cập nhật", ""),
     kt("098.688.3137" in text or "0986883137" in page, "Có lời kêu gọi và hotline", ""),
     kt(len(seo.get("secondary_keywords", [])) >= 3, "≥ 3 từ khóa phụ", f"{len(seo.get('secondary_keywords', []))}"),
    ]
    bad = 0
    for ok, ten, ct in R:
        print(("ĐẠT   " if ok else "KHÔNG  "), ten, ("(" + ct + ")") if ct else ""); bad += (not ok)
    print(f"\nKết quả: {len(R) - bad}/{len(R)} đạt" + ("" if not bad else ", cần sửa trước khi đăng"))
    print("Nhắc: nguồn pháp lý của mọi con số, ngày, điều khoản phải ghi vào NHAT-KY.md; điểm Rank Math chỉ xem được trong trình soạn thảo.")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "huong-dan"))
