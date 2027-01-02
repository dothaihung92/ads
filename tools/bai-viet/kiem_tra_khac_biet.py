#!/usr/bin/env python3
"""Kiểm tra bài mới có KHÁC các bài gần nhất về cách dẫn bài, tên mục, thứ tự khối và nhãn lặp không (chủ yêu cầu 15/12/2026).
Dùng: python3 kiem_tra_khac_biet.py mau/ten-bai.json [--so-voi 6]
So với N spec gần nhất (theo thời gian sửa) trong mau/ (không tính chính nó). Mã thoát 1 nếu có mục KHÔNG ĐẠT; agent phải viết lại khung bài đến khi đạt."""
import json, sys, os, re, glob, difflib, argparse, subprocess
def ngay_tao(f):
    """Thời điểm spec được commit lần đầu (giờ sửa file không tin được sau khi clone). Chưa commit: coi là mới nhất."""
    r = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ct", "--", os.path.basename(f)], cwd=os.path.dirname(f), capture_output=True, text=True).stdout.split()
    return int(r[-1]) if r else 10**12
def kieu_khoi(d): return {b["type"] for s in d["sections"] for b in s["blocks"]} | ({"quick"} if d.get("quick") else set())
def words(t): return re.findall(r"\w+", t.lower())
def sig(d): return [[b["type"] for b in s["blocks"]] for s in d["sections"]]
def flat(d): return [t for s in sig(d) for t in s]
def titles(d): return [s["title"] for s in d["sections"]]
def labels(d):
    out = set()
    for s in d["sections"]:
        if s.get("eyebrow"): out.add(s["eyebrow"].strip().lower())
        for b in s["blocks"]:
            if b["type"] == "callout": out.add(b["title"].strip().lower().rstrip(":"))
    return out
def jac(a, b):
    A, B = set(words(a)), set(words(b)); return len(A & B) / max(1, len(A | B))
BAN_LEAD = ["bài này", "cập nhật ngày", "bài viết này giải thích", "từ đại lý thuế hưng phúc"]
BAN_NHAN = {"nói ngắn gọn", "hiểu nhanh", "hiểu nhanh trong 30 giây", "lưu ý quan trọng", "dễ sai ở đâu", "hiểu đúng", "lưu ý", "ba chỗ dễ sai"}
def main(path, n=6):
    d = json.load(open(path, encoding="utf-8")); me = os.path.abspath(path)
    others = sorted([f for f in glob.glob(os.path.join(os.path.dirname(me), "*.json")) if os.path.abspath(f) != me and "mau" in f], key=ngay_tao, reverse=True)
    prev = []
    for f in others:
        try:
            x = json.load(open(f, encoding="utf-8"))
            if "sections" in x and "lead" in x and "seo" in x: prev.append((os.path.basename(f), x))
        except Exception: pass
        if len(prev) >= n: break
    R = []; kt = lambda ok, ten, ct="": R.append((ok, ten, ct))
    lead = d["lead"]; low = lead.lower()
    kt(not any(b in low for b in BAN_LEAD), "Dẫn bài không có câu mẫu ('Bài này...', 'Cập nhật ngày...', 'từ Đại Lý Thuế Hưng Phúc'); ngày cập nhật để ở trường cap_nhat")
    kt(bool(d.get("cap_nhat")) and "cập nhật ngày" in d["cap_nhat"].lower(), "Có dòng ngày cập nhật ở trường cap_nhat")
    kieu = d.get("lead_kieu", "thuong"); kk = [x.get("lead_kieu", "thuong") for _, x in prev[:2]]
    kt(kieu not in kk, "Kiểu dẫn bài khác 2 bài gần nhất", f"{kieu} / gần nhất: {kk}")
    me4 = " ".join(words(lead)[:4]); dup = [nm for nm, x in prev if " ".join(words(x["lead"])[:4]) == me4]
    kt(not dup, "4 chữ đầu của dẫn bài không trùng bài nào", me4)
    worst = max([(difflib.SequenceMatcher(None, flat(d), flat(x)).ratio(), nm) for nm, x in prev] or [(0, "")])
    kt(worst[0] < 0.6, "Thứ tự các khối (bảng, sơ đồ, danh sách...) không giống bài nào quá 60%", f"giống nhất {worst[0]:.0%} với {worst[1]}")
    wj = max([(sum(max(jac(t, u) for u in titles(x)) for t in titles(d)) / max(1, len(titles(d))), nm) for nm, x in prev] or [(0, "")])
    kt(wj[0] < 0.40, "Tên các mục không giống bài nào quá 40% (độ trùng chữ)", f"giống nhất {wj[0]:.0%} với {wj[1]}")
    lab = labels(d); reuse = [l for l in lab if l in BAN_NHAN or any(l in labels(x) for _, x in prev)]
    kt(not reuse, "Không dùng lại nhãn khung (callout, eyebrow) đã có ở 6 bài gần nhất", ", ".join(reuse))
    last = sig(d)[-1] if d["sections"] else []; lastp = [sig(x)[-1] for _, x in prev[:3] if x["sections"]]
    kt(last not in lastp, "Mục cuối khác kiểu mục cuối 3 bài gần nhất", f"{'+'.join(last)}")
    cap = [b["caption"].lower()[:25] for s in d["sections"] for b in s["blocks"] if b["type"] == "photo"]
    capp = {b["caption"].lower()[:25] for _, x in prev for s in x["sections"] for b in s["blocks"] if b["type"] == "photo"}
    kt(not any(c in capp for c in cap), "Chú thích ảnh không lặp bài khác")
    c = (d.get("conclusion") or "").lower()
    kt(not c.startswith("nhớ ba ý") and not any(c[:20] == (x.get("conclusion") or "").lower()[:20] and c for _, x in prev), "Câu kết không mở đầu giống bài khác ('Nhớ ba ý...')")
    kt(len(titles(d)) >= 1, "Có ít nhất 1 mục")
    kb = d.get("kieu_bai", ""); kbp = [x.get("kieu_bai") for _, x in prev[:5]]
    kt(bool(kb) and kb not in kbp, "Có kieu_bai, khác 5 bài gần nhất", f"{kb or 'thiếu'} / gần nhất: {kbp}")
    kt(len(d.get("cau_hoi_nguoi_doc", "")) >= 20, "Có ghi câu hỏi của người đọc (cau_hoi_nguoi_doc) quyết định dàn ý")
    kt(bool(d.get("faq")), "Có phần Hỏi đáp (chủ yêu cầu giữ)")
    me = (len(titles(d)), frozenset(kieu_khoi(d)))
    trung = [nm for nm, x in prev if (len(titles(x)), frozenset(kieu_khoi(x))) == me]
    kt(not trung, "Số mục + bộ thành phần không trùng bài nào trong 6 bài", ", ".join(trung))
    bad = 0
    for ok, ten, ct in R:
        print(("ĐẠT   " if ok else "KHÔNG  "), ten, ("(" + ct + ")") if ct else ""); bad += (not ok)
    print(f"\nKết quả: {len(R) - bad}/{len(R)} đạt" + ("" if not bad else ", viết lại khung bài (mục 0K) trước khi dựng")); return 1 if bad else 0
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--so-voi", type=int, default=6); a = ap.parse_args(); sys.exit(main(a.spec, a.so_voi))
