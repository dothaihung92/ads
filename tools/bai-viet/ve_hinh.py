#!/usr/bin/env python3
"""Vẽ hình minh họa riêng cho từng bài (thay ảnh văn phòng dùng chung). Chủ yêu cầu 19/12/2026.
Dùng:  python3 ve_hinh.py mau/x.json --out /tmp/hinh   (đọc spec["ve"])
spec["ve"] = {"kieu": "tai-lieu|truc|so-sanh", "mau": "xanh|cam|tim|do|luc|vang", "tieu_de": "...", "nhan": ["a","b","c"], "icon": ["calendar","coin","file"], "alt": "...", "caption": "..."}
Ra PNG 1200x630 (không dùng .svg vì WordPress chặn). Tải lên: dang_wordpress.py tai-tep --tep file.png rồi ghi src vào block photo."""
import sys, os, json, html, argparse, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_bai_v2 as g
MAU = {"xanh": ("#EAF3FF", "#1D4ED8", "#F59E0B"), "cam": ("#FFF1E6", "#C2410C", "#0F766E"), "tim": ("#F3EDFF", "#6D28D9", "#F59E0B"),
       "do": ("#FFECEC", "#B91C1C", "#1D4ED8"), "luc": ("#E8F7EE", "#15803D", "#B45309"), "vang": ("#FFF8DB", "#A16207", "#1D4ED8")}
def ico(name, x, y, s, col, w=2):
    return '<g transform="translate(%.1f %.1f) scale(%.2f)" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</g>' % (x, y, s / 24, col, w, g.ICONS.get(name, g.ICONS["check"]))
def wrap(t, n): return g._wrap(t, n)
def text(x, y, t, size, col, wt=700, anchor="start"): return '<text x="%s" y="%s" text-anchor="%s" style="font:%d %spx \'Be Vietnam Pro\',\'Segoe UI\',Arial,sans-serif;fill:%s">%s</text>' % (x, y, anchor, wt, size, col, html.escape(t))
def ve(v):
    bg, a, b = MAU.get(v.get("mau", "xanh"), MAU["xanh"]); kieu = v.get("kieu", "tai-lieu"); nhan = v.get("nhan", [])[:3]; ic = (v.get("icon", []) + ["check", "file", "coin"])[:3]
    W, H = 1200, 630; o = '<rect width="1200" height="630" fill="%s"/><circle cx="1080" cy="80" r="190" fill="%s" opacity=".08"/><circle cx="90" cy="570" r="150" fill="%s" opacity=".10"/>' % (bg, a, b)
    tt = wrap(v.get("tieu_de", ""), 26)[:3]
    if kieu == "tai-lieu":
        o += '<rect x="90" y="70" width="520" height="490" rx="26" fill="#fff" stroke="%s" stroke-width="4"/>' % a
        o += '<rect x="90" y="70" width="520" height="86" rx="26" fill="%s"/><rect x="90" y="120" width="520" height="36" fill="%s"/>' % (a, a)
        o += ico(ic[0], 124, 92, 44, "#fff", 2) + text(186, 128, "Cần nhớ", 30, "#fff", 800)
        for i, n in enumerate(nhan or ["Mục 1", "Mục 2", "Mục 3"]):
            y = 218 + i * 104; o += '<circle cx="140" cy="%d" r="24" fill="%s"/>' % (y, b) + text(140, y + 9, str(i + 1), 26, "#fff", 800, "middle")
            for k, ln in enumerate(wrap(n, 20)[:2]): o += text(185, y + 2 + k * 32, ln, 28, "#1f2937", 700)
        o += ico(ic[1], 720, 90, 150, a, 1.4).replace('stroke-width="1.4"', 'stroke-width="1.1"')
        o += ico(ic[2], 930, 300, 120, b, 1.4)
        for k, ln in enumerate(tt): o += text(660, 480 + k * 44, ln, 36, a, 800)
    elif kieu == "truc":
        o += '<line x1="190" y1="250" x2="1010" y2="250" stroke="%s" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/>' % a
        for i in range(3):
            cx = 190 + i * 410; o += '<circle cx="%d" cy="250" r="96" fill="#fff" stroke="%s" stroke-width="6"/>' % (cx, a if i != 1 else b) + ico(ic[i], cx - 48, 202, 96, a if i != 1 else b, 1.7)
            for k, ln in enumerate(wrap(nhan[i] if i < len(nhan) else "", 16)[:3]): o += text(cx, 400 + k * 38, ln, 30, "#1f2937", 700, "middle")
        for k, ln in enumerate(tt): o += text(600, 100 + k * 0, "", 1, a)
        o += text(600, 590, v.get("tieu_de", "")[:60], 26, a, 700, "middle")
    else:
        for i, (cx, col) in enumerate(((320, a), (880, b))):
            o += '<rect x="%d" y="90" width="440" height="400" rx="28" fill="#fff" stroke="%s" stroke-width="6"/>' % (cx - 220, col) + ico(ic[i], cx - 60, 130, 120, col, 1.6)
            for k, ln in enumerate(wrap(nhan[i] if i < len(nhan) else "", 16)[:3]): o += text(cx, 340 + k * 44, ln, 34, "#1f2937", 800, "middle")
        o += '<circle cx="600" cy="290" r="48" fill="%s"/>' % a + text(600, 304, "hay", 36, "#fff", 800, "middle")
        o += text(600, 570, v.get("tieu_de", "")[:60], 28, a, 700, "middle")
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (W, H, W, H, o)
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--out", default="/tmp/hinh"); a = ap.parse_args()
    s = json.load(open(a.spec, encoding="utf-8")); v = s.get("ve")
    if not v: sys.exit("Spec thiếu mục 've'")
    os.makedirs(a.out, exist_ok=True); base = os.path.splitext(os.path.basename(a.spec))[0]; sv = os.path.join(a.out, base + ".svg"); open(sv, "w", encoding="utf-8").write(ve(v))
    import subprocess
    png = os.path.join(a.out, base + ".png")
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});const svg=require('fs').readFileSync(process.argv[1],'utf8');await p.setContent('<style>@import url(\"https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@600;700;800&display=swap\");body{margin:0}</style>'+svg);await p.waitForTimeout(1500);await p.screenshot({path:process.argv[2]});await b.close()})()"
    subprocess.run(["node", "-e", js, sv, png], check=True)
    print(png)
if __name__ == "__main__": main()
