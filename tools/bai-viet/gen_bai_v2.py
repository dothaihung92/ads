#!/usr/bin/env python3
"""Bộ dựng bài v2: mỗi BỐ CỤC khác nhau về cấu trúc (đầu bài, kiểu mục, ô trả lời nhanh, hỏi đáp, kêu gọi), font và bảng màu.
Dùng: python3 gen_bai_v2.py mau/x.json --bo-cuc han-chot --out thư_mục
Bố cục: tap-chi, han-chot, tin-nong, so-sanh, lo-trinh, so-lieu, hoi-dap-chat, checklist
Cùng một tệp JSON (cấu trúc cũ) dựng được ở mọi bố cục. Trường mới tùy chọn: bo_cuc, countdown, hero_points, vs, hero_q, hero_a, quote;
khối mới: timeline, compare, chart, quote, flow, photo, bignum."""
import re, json, os, sys, argparse, html as _h
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_article import ICONS
ICONS.setdefault("download", '<path d="M12 3v12"/><path d="M7 11l5 5 5-5"/><path d="M5 21h14"/>')


def _wrap(t, n):
    out, cur = [], ""
    for w in str(t).split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out or [""]
def _esc(t): return _h.escape(str(t), quote=True)
_COL = {"a": "var(--a)", "a2": "var(--a2)", "dk": "var(--dk)", "mu": "var(--mu)"}

def svg_block(t, b):
    alt = _esc(b.get("alt", b.get("title", "Hình minh họa")))
    cap = '<figcaption class="mu" style="font-size:14px;margin-top:6px">%s</figcaption>' % _esc(b["caption"]) if b.get("caption") else ""
    if t == "svg_stack":
        rows = b["rows"]; mx = max(sum(sg["value"] for sg in r["segments"]) for r in rows); W = 720; L = 150; bw = W - L - 90; rh = 92; H = 24 + rh * len(rows) + 26 * (1 if b.get("legend") else 0)
        g = ""
        for i, r in enumerate(rows):
            y = 14 + i * rh; x = L; g += '<text x="%d" y="%d" text-anchor="end" style="fill:var(--ink);font-size:15px;font-weight:700">%s</text>' % (L - 12, y + 26, _esc(r["label"]))
            for sg in r["segments"]:
                w = max(6, bw * sg["value"] / mx); g += '<rect x="%.1f" y="%d" width="%.1f" height="38" rx="5" style="fill:%s"/>' % (x, y + 4, w, _COL.get(sg.get("c", "a"), "var(--a)"))
                if w > 56: g += '<text x="%.1f" y="%d" text-anchor="middle" style="fill:#fff;font-size:14px;font-weight:700">%s</text>' % (x + w / 2, y + 28, _esc(sg.get("show", sg["value"])))
                else:
                    cx = x + w / 2; lab = (sg.get("name", "") + " " + str(sg.get("show", sg["value"]))).strip()
                    g += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" style="stroke:%s;stroke-width:2"/><circle cx="%.1f" cy="%d" r="3" style="fill:%s"/>' % (cx, y + 42, cx, y + 58, _COL.get(sg.get("c", "a"), "var(--a)"), cx, y + 42, _COL.get(sg.get("c", "a"), "var(--a)"))
                    g += '<text x="%.1f" y="%d" text-anchor="end" style="fill:var(--ink);font-size:14px;font-weight:700">%s</text>' % (min(cx + 40, W - 10), y + 74, _esc(lab))
                x += w
            if r.get("total"): g += '<text x="%.1f" y="%d" style="fill:var(--ink);font-size:16px;font-weight:800">%s</text>' % (x + 8, y + 29, _esc(r["total"]))
        if b.get("legend"):
            lx = L
            for sg in b["legend"]:
                g += '<rect x="%d" y="%d" width="14" height="14" rx="3" style="fill:%s"/><text x="%d" y="%d" style="fill:var(--tx);font-size:13px">%s</text>' % (lx, H - 18, _COL.get(sg["c"], "var(--a)"), lx + 20, H - 6, _esc(sg["name"])); lx += 40 + 8 * len(sg["name"])
        return '<figure style="margin:16px 0 0"><svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" style="max-width:%dpx;display:block"><title>%s</title>%s</svg>%s</figure>' % (W, H, alt, W, alt, g, cap)
    if t == "svg_beforeafter":
        W, H = 560, 330; B, A = b["before"], b["after"]; mx = max(B["value"], A["value"]); base = 270; top = 98
        hb = (base - top) * B["value"] / mx; ha = (base - top) * A["value"] / mx
        g = '<line x1="30" y1="%d" x2="%d" y2="%d" style="stroke:var(--ln);stroke-width:2"/>' % (base, W - 30, base)
        g += '<rect x="90" y="%.1f" width="160" height="%.1f" rx="6" style="fill:var(--mu)"/><rect x="310" y="%.1f" width="160" height="%.1f" rx="6" style="fill:var(--a)"/>' % (base - hb, hb, base - ha, ha)
        g += '<text x="170" y="%.1f" text-anchor="middle" style="fill:var(--ink);font-size:24px;font-weight:800">%s</text><text x="390" y="%.1f" text-anchor="middle" style="fill:var(--ink);font-size:24px;font-weight:800">%s</text>' % (base - hb - 10, _esc(B.get("show", B["value"])), base - ha - 10, _esc(A.get("show", A["value"])))
        for cx, d in ((170, B), (390, A)):
            for k, ln in enumerate(_wrap(d["label"], 22)[:2]): g += '<text x="%d" y="%d" text-anchor="middle" style="fill:var(--tx);font-size:14px">%s</text>' % (cx, base + 22 + k * 18, _esc(ln))
        if b.get("delta"):
            pw = max(130, int(len(str(b["delta"])) * 9.6 + 34)); g += '<g><rect x="%d" y="14" width="%d" height="34" rx="17" style="fill:var(--a2)"/><text x="280" y="37" text-anchor="middle" style="fill:#fff;font-size:15px;font-weight:800">%s</text></g>' % (280 - pw // 2, pw, _esc(b["delta"]))
        return '<figure style="margin:16px 0 0"><svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" style="max-width:%dpx;display:block"><title>%s</title>%s</svg>%s</figure>' % (W, H, alt, W, alt, g, cap)
    CSS = '<style>.hpd{display:block}.hpm{display:none}@media(max-width:640px){.hpd{display:none}.hpm{display:block}}</style>'
    def two(gd, Wd, Hd, gm, Wm, Hm):
        return '<figure style="margin:16px 0 0">%s<svg class="hpd" viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" style="max-width:%dpx"><title>%s</title>%s</svg><svg class="hpm" viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" style="max-width:%dpx"><title>%s</title>%s</svg>%s</figure>' % (CSS, Wd, Hd, alt, Wd, alt, gd, Wm, Hm, alt, Wm, alt, gm, cap)
    if t == "svg_steps":
        it = b["items"]; n = len(it); W = 720; step = (W - 200) / max(1, n - 1) if n > 1 else 0; g = '<line x1="100" y1="46" x2="%d" y2="46" style="stroke:var(--ln);stroke-width:4;stroke-dasharray:8 6"/>' % (W - 100); H = 150
        for i, x in enumerate(it):
            cx = 100 + i * step if n > 1 else W / 2
            g += '<circle cx="%.1f" cy="46" r="26" style="fill:var(--a)"/><text x="%.1f" y="54" text-anchor="middle" style="fill:#fff;font-size:22px;font-weight:800">%d</text>' % (cx, cx, i + 1)
            lines = _wrap(x["title"], max(10, int(min(step, 200) / 8.5))) [:3]
            for k, ln in enumerate(lines): g += '<text x="%.1f" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:14px;font-weight:700">%s</text>' % (cx, 96 + k * 18, _esc(ln))
        gm = ""; y = 8; tops = []
        for i, x in enumerate(it):
            lines = _wrap(x["title"], 30)[:4]; h = max(52, 20 * len(lines) + 16); tops.append((y, h, lines)); y += h + 14
        if n > 1: gm += '<line x1="30" y1="%d" x2="30" y2="%d" style="stroke:var(--ln);stroke-width:4;stroke-dasharray:8 6"/>' % (tops[0][0] + 26, tops[-1][0] + 26)
        for i, (y0, h, lines) in enumerate(tops):
            gm += '<circle cx="30" cy="%d" r="22" style="fill:var(--a)"/><text x="30" y="%d" text-anchor="middle" style="fill:#fff;font-size:19px;font-weight:800">%d</text>' % (y0 + 26, y0 + 33, i + 1)
            for k, ln in enumerate(lines): gm += '<text x="66" y="%d" style="fill:var(--ink);font-size:16px;font-weight:700">%s</text>' % (y0 + 31 + k * 20 - (10 if len(lines) > 1 else 0), _esc(ln))
        return two(g, W, H, gm, 360, y)
    cols = ["var(--a)", "var(--a2)", "var(--dk)"]
    if t == "svg_tree":
        W = 720; n = len(b["items"]); gap = 14; cw = (W - gap * (n - 1)) / n; H = 330
        g = '<rect x="%d" y="8" width="320" height="54" rx="12" style="fill:var(--dk)"/>' % (W / 2 - 160)
        rl = _wrap(b["root"], 34)[:2]
        for k, ln in enumerate(rl): g += '<text x="%d" y="%d" text-anchor="middle" style="fill:#fff;font-size:16px;font-weight:800">%s</text>' % (W / 2, 41 - (len(rl) - 1) * 10 + k * 20, _esc(ln))
        for i, x in enumerate(b["items"]):
            cx0 = i * (cw + gap); cx = cx0 + cw / 2; c = cols[i % 3]
            g += '<path d="M%d 62 C%d 92 %.1f 92 %.1f 118" style="fill:none;stroke:%s;stroke-width:3"/>' % (W / 2, W / 2, cx, cx, c)
            g += '<rect x="%.1f" y="118" width="%.1f" height="104" rx="12" style="fill:var(--ti);stroke:%s;stroke-width:2.5"/>' % (cx0, cw, c)
            for k, ln in enumerate(_wrap(x["when"], max(12, int(cw / 9)))[:4]): g += '<text x="%.1f" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:14.5px;font-weight:700">%s</text>' % (cx, 146 + k * 19, _esc(ln))
            g += '<path d="M%.1f 222 L%.1f 246" style="stroke:%s;stroke-width:3"/><polygon points="%.1f,252 %.1f,242 %.1f,242" style="fill:%s"/>' % (cx, cx, c, cx, cx - 6, cx + 6, c)
            g += '<rect x="%.1f" y="254" width="%.1f" height="58" rx="12" style="fill:%s"/>' % (cx0, cw, c)
            ls = _wrap(x["then"], max(12, int(cw / 9.5)))[:3]
            for k, ln in enumerate(ls): g += '<text x="%.1f" y="%.1f" text-anchor="middle" style="fill:#fff;font-size:15px;font-weight:800">%s</text>' % (cx, 283 - (len(ls) - 1) * 9 + k * 18, _esc(ln))
        Wm = 360; gm = '<rect x="40" y="6" width="280" height="46" rx="12" style="fill:var(--dk)"/>'
        for k, ln in enumerate(rl): gm += '<text x="180" y="%d" text-anchor="middle" style="fill:#fff;font-size:16px;font-weight:800">%s</text>' % (34 - (len(rl) - 1) * 9 + k * 19, _esc(ln))
        y = 64
        for i, x in enumerate(b["items"]):
            c = cols[i % 3]; lw = _wrap(x["when"], 34)[:3]; lt = _wrap(x["then"], 34)[:2]; hw = 20 + 20 * len(lw); ht = 16 + 20 * len(lt)
            gm += '<path d="M180 %d L180 %d" style="stroke:%s;stroke-width:3"/>' % (y - 12, y + 6, c)
            gm += '<rect x="6" y="%d" width="348" height="%d" rx="12" style="fill:var(--ti);stroke:%s;stroke-width:2.5"/>' % (y + 6, hw, c)
            for k, ln in enumerate(lw): gm += '<text x="180" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:15.5px;font-weight:700">%s</text>' % (y + 6 + 24 + k * 20, _esc(ln))
            y2 = y + 6 + hw
            gm += '<path d="M180 %d L180 %d" style="stroke:%s;stroke-width:3"/><polygon points="180,%d 174,%d 186,%d" style="fill:%s"/>' % (y2, y2 + 12, c, y2 + 18, y2 + 8, y2 + 8, c)
            gm += '<rect x="6" y="%d" width="348" height="%d" rx="12" style="fill:%s"/>' % (y2 + 18, ht, c)
            for k, ln in enumerate(lt): gm += '<text x="180" y="%d" text-anchor="middle" style="fill:#fff;font-size:16px;font-weight:800">%s</text>' % (y2 + 18 + 26 + k * 20 - (0 if len(lt) > 1 else 4), _esc(ln))
            y = y2 + 18 + ht + 22
        return two(g, W, H, gm, Wm, y - 10)
    if t == "svg_equation":
        it = b["items"]; n = len(it)
        def rows_layout(x, cw, fs):
            """Mỗi dòng: nếu nhãn + giá trị không vừa một hàng thì xếp giá trị xuống dòng dưới (tự ngắt dòng), không bao giờ đè chữ."""
            out = []; cpl = lambda f: max(8, int((cw - 24) / (f * 0.56)))
            for k, (lb, vl) in enumerate(x["rows"]):
                one = (len(lb) * (fs - 1) * 0.56 + len(vl) * fs * 0.62 + 20) <= (cw - 24)
                if one: out.append(dict(lb=lb, vl=[vl], one=True, h=int(fs * 2.0)))
                else:
                    vls = _wrap(vl, int((cw - 24) / (fs * 0.62)))
                    out.append(dict(lb=lb, vl=vls, one=False, h=int(fs * 1.4 + fs * 1.45 * len(vls) + 10)))
            return out
        def card_h(x, cw, fs): return 56 + sum(r["h"] for r in rows_layout(x, cw, fs)) + 8
        def card(x, x0, y0, cw, fs, hh=None):
            acc = x.get("accent"); hc = "var(--a)" if acc else "var(--dk)"; R = rows_layout(x, cw, fs); ch = hh or card_h(x, cw, fs)
            o = '<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="12" style="fill:var(--ti);stroke:%s;stroke-width:%s"/>' % (x0, y0, cw, ch, "var(--a)" if acc else "var(--ln)", "3" if acc else "1.5")
            o += '<rect x="%.1f" y="%d" width="%.1f" height="46" rx="12" style="fill:%s"/><rect x="%.1f" y="%d" width="%.1f" height="20" style="fill:%s"/>' % (x0, y0, cw, hc, x0, y0 + 26, cw, hc)
            tl = _wrap(x["title"], max(10, int((cw - 16) / ((fs + 2) * 0.5))))[:2]
            for q, ln in enumerate(tl): o += '<text x="%.1f" y="%d" text-anchor="middle" style="fill:#fff;font-size:%s;font-weight:800">%s</text>' % (x0 + cw / 2, y0 + 30 + q * 0 if len(tl) == 1 else y0 + 21 + q * 19, fs + 2, _esc(ln))
            y = y0 + 56
            for k, r in enumerate(R):
                last = (k == len(R) - 1) and x.get("bold_last", True)
                if r["one"]:
                    yy = y + int(fs * 1.35)
                    o += '<text x="%.1f" y="%d" style="fill:var(--tx);font-size:%s;%s">%s</text><text x="%.1f" y="%d" text-anchor="end" style="fill:var(--ink);font-size:%s;font-weight:%s">%s</text>' % (x0 + 12, yy, fs - 1, "font-weight:700;" if last else "", _esc(r["lb"]), x0 + cw - 12, yy, fs, "800" if last else "700", _esc(r["vl"][0]))
                else:
                    yy = y + int(fs * 1.1)
                    o += '<text x="%.1f" y="%d" style="fill:var(--tx);font-size:%s;font-weight:700">%s</text>' % (x0 + 12, yy, fs - 1, _esc(r["lb"]))
                    for m, ln in enumerate(r["vl"]): o += '<text x="%.1f" y="%d" style="fill:var(--ink);font-size:%s;font-weight:800">%s</text>' % (x0 + 12, yy + int(fs * 1.5) * (m + 1), fs + 1, _esc(ln))
                y += r["h"]
                if k < len(R) - 1: o += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" style="stroke:var(--ln);stroke-width:1"/>' % (x0 + 10, y - 4, x0 + cw - 10, y - 4)
            return o, ch
        W = 720; gap = 44; cw = (W - gap * (n - 1)) / n; fsd = 19 if n >= 3 else 20; chd = max(card_h(x, cw, fsd) for x in it); g = ""
        for i, x in enumerate(it):
            o, _ = card(x, i * (cw + gap), 8, cw, fsd, chd); g += o
            if i < n - 1:
                ox = i * (cw + gap) + cw + gap / 2; g += '<circle cx="%.1f" cy="%d" r="18" style="fill:var(--a2)"/><text x="%.1f" y="%d" text-anchor="middle" style="fill:#fff;font-size:22px;font-weight:800">%s</text>' % (ox, 8 + chd // 2, ox, 8 + chd // 2 + 8, _esc(x.get("op", "+")))
        Wm = 360; gm = ""; y = 6
        for i, x in enumerate(it):
            o, ch = card(x, 6, y, Wm - 12, 17); gm += o; y += ch
            if i < n - 1:
                gm += '<circle cx="180" cy="%d" r="17" style="fill:var(--a2)"/><text x="180" y="%d" text-anchor="middle" style="fill:#fff;font-size:22px;font-weight:800">%s</text>' % (y + 20, y + 28, _esc(x.get("op", "+"))); y += 40
        return two(g, W, chd + 16, gm, Wm, y + 6)
    if t == "svg_docs":
        def doc(x, y, lab, cls="mu", strike=False, w=120, h=150):
            col = {"mu": "var(--mu)", "a": "var(--a)", "a2": "var(--a2)"}[cls]
            o = '<rect x="%d" y="%d" width="%d" height="%d" rx="8" style="fill:#fff;stroke:%s;stroke-width:3"/>' % (x, y, w, h, col)
            for k in range(4): o += '<line x1="%d" y1="%d" x2="%d" y2="%d" style="stroke:%s;stroke-width:3;opacity:.45"/>' % (x + 14, y + 40 + k * 22, x + w - 14 - (24 if k == 3 else 0), y + 40 + k * 22, col)
            o += '<rect x="%d" y="%d" width="%d" height="16" rx="4" style="fill:%s"/>' % (x + 14, y + 12, w * 0.5, col)
            if strike: o += '<line x1="%d" y1="%d" x2="%d" y2="%d" style="stroke:var(--a2);stroke-width:6;stroke-linecap:round"/><line x1="%d" y1="%d" x2="%d" y2="%d" style="stroke:var(--a2);stroke-width:6;stroke-linecap:round"/>' % (x + 12, y + 12, x + w - 12, y + h - 12, x + w - 12, y + 12, x + 12, y + h - 12)
            for k, ln in enumerate(_wrap(lab, 16)[:2]): o += '<text x="%d" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:15px;font-weight:700">%s</text>' % (x + w / 2, y + h + 22 + k * 18, _esc(ln))
            return o
        def panel(x0, S, strike, mid):
            o = '<rect x="%d" y="0" width="350" height="300" rx="14" style="fill:var(--ti)"/><text x="%d" y="30" text-anchor="middle" style="fill:var(--a);font-size:20px;font-weight:800">%s</text>' % (x0, x0 + 175, _esc(S["title"]))
            o += doc(x0 + 30, 52, S["doc1"], "mu", strike) + '<text x="%d" y="136" text-anchor="middle" style="fill:var(--a);font-size:36px;font-weight:800">%s</text>' % (x0 + 175, mid) + doc(x0 + 200, 52, S["doc2"], "a")
            return o + '<text x="%d" y="274" text-anchor="middle" style="fill:var(--tx);font-size:14px">%s</text>' % (x0 + 175, _esc(S["note"]))
        L, R = b["left"], b["right"]
        gd = panel(0, L, False, "+") + panel(370, R, True, "&#8594;")
        gm = panel(5, L, False, "+") + '<g transform="translate(0,310)">' + panel(5, R, True, "&#8594;") + '</g>'
        return two(gd, 720, 300, gm, 360, 610)
    return ""

def svg(n, s=24): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (s, s, ICONS.get(n, ICONS["check"]))
GF = "https://fonts.googleapis.com/css2?family=%s&display=swap"
PRESETS = {
 "doc-sach": dict(fonts=["Be+Vietnam+Pro:wght@400;500;700;800"], head="'Be Vietnam Pro','Segoe UI',sans-serif", body="'Be Vietnam Pro','Segoe UI',sans-serif", bg="#FFFFFF", ink="#14202b", text="#2a3745", mute="#5f6e7d", a="#0f766e", a2="#b45309", dark="#14202b", tint="#ecf7f5", line="#d9e4e2", r=12, hero="none", sec="rule", quick="none", faq="plain", cta="plain", order="hsfcl", fs="18px", lh="1.8", maxw="760px"),
 "sach-bao": dict(fonts=["Noto+Serif:wght@400;600;700"], head="'Noto Serif',Georgia,serif", body="'Noto Serif',Georgia,serif", bg="#FFFDF8", ink="#2b1d12", text="#3b2c20", mute="#7a6a5a", a="#9a3412", a2="#78350f", dark="#2b1d12", tint="#fbf0e4", line="#eadfce", r=4, hero="none", sec="rule", quick="none", faq="plain", cta="plain", order="hsfcl", fs="18px", lh="1.85", maxw="740px"),
 "cam-nang": dict(fonts=["Be+Vietnam+Pro:wght@400;500;700;800"], head="'Be Vietnam Pro','Segoe UI',sans-serif", body="'Be Vietnam Pro','Segoe UI',sans-serif", bg="#F7F9FC", ink="#0f172a", text="#26324a", mute="#5b6980", a="#2563eb", a2="#ea580c", dark="#0f172a", tint="#e8f0ff", line="#d6e0f2", r=14, hero="none", sec="num", quick="none", faq="plain", cta="plain", order="hsfcl", fs="18px", lh="1.75", maxw="800px"),
 "bai-bao": dict(maxw="760px", fonts=["Noto+Serif:wght@400;600;700"], head="'Noto Serif','Times New Roman',serif", body="'Noto Serif','Times New Roman',serif", bg="#FFFFFF", ink="#111111", text="#222222", mute="#666666", a="#1a56b0", a2="#444444", dark="#111111", tint="#F5F5F5", line="#DDDDDD", r=2, hero="none", sec="plain", quick="none", faq="plain", cta="plain", order="hsfcl"),
 "tap-chi": dict(fonts=["Playfair+Display:wght@500;700;800", "Noto+Serif:wght@400;600"], head="'Playfair Display',Georgia,serif", body="'Noto Serif',Georgia,serif", bg="#FBF7EF", ink="#1B1A17", text="#3A3834", mute="#6D675C", a="#9B2C2C", a2="#C9A227", dark="#1B1A17", tint="#F2EADB", line="#D9CFBB", r=2, hero="masthead", sec="roman", quick="tldr", faq="dl", cta="note", order="hqsflc"),
 "han-chot": dict(fonts=["Barlow+Condensed:wght@600;700;800", "Lexend:wght@400;500;600"], head="'Barlow Condensed','Arial Narrow',sans-serif", body="Lexend,'Segoe UI',sans-serif", bg="#0B1220", ink="#F5F7FF", text="#C9D2E8", mute="#8EA0C4", a="#C6FF3D", a2="#FFB020", dark="#05080F", tint="#121B30", line="#24314F", r=14, hero="countdown", sec="date", quick="strip", faq="tabs", cta="float", order="hqscfl", dark_mode=True),
 "tin-nong": dict(fonts=["Barlow+Condensed:wght@600;700;800", "IBM+Plex+Sans:wght@400;500;600"], head="'Barlow Condensed','Arial Narrow',sans-serif", body="'IBM Plex Sans','Segoe UI',sans-serif", bg="#FFFFFF", ink="#111111", text="#2B2B2B", mute="#666666", a="#D7141A", a2="#111111", dark="#111111", tint="#FFF1F1", line="#E4E4E4", r=0, hero="news", sec="tag", quick="bullets", faq="chat", cta="band", order="hqsfcl"),
 "so-sanh": dict(fonts=["Manrope:wght@500;700;800"], head="Manrope,'Segoe UI',sans-serif", body="Manrope,'Segoe UI',sans-serif", bg="#F3F6FF", ink="#0E1B3D", text="#34425F", mute="#5B6B8C", a="#2563EB", a2="#F97316", dark="#0E1B3D", tint="#E3EBFF", line="#C9D6F5", r=16, hero="vs", sec="side", quick="cards", faq="grid", cta="split", order="hqsfcl"),
 "lo-trinh": dict(fonts=["Nunito:wght@600;700;800"], head="Nunito,'Segoe UI',sans-serif", body="Nunito,'Segoe UI',sans-serif", bg="#F0FAF8", ink="#073B3A", text="#2C5A58", mute="#4F7B79", a="#0D9488", a2="#F59E0B", dark="#073B3A", tint="#D6F2EE", line="#B5E3DD", r=22, hero="route", sec="station", quick="numbered", faq="dl", cta="flag", order="hqsfcl"),
 "so-lieu": dict(fonts=["IBM+Plex+Mono:wght@500;600", "IBM+Plex+Sans:wght@400;500;600"], head="'IBM Plex Mono',ui-monospace,monospace", body="'IBM Plex Sans','Segoe UI',sans-serif", bg="#F4F5F8", ink="#101828", text="#344054", mute="#667085", a="#4F46E5", a2="#F59E0B", dark="#101828", tint="#E8E9FB", line="#D0D5DD", r=4, hero="stats", sec="panel", quick="strip", faq="grid", cta="band", order="hqsfcl", grid=True),
 "hoi-dap-chat": dict(fonts=["Be+Vietnam+Pro:wght@400;500;700"], head="'Be Vietnam Pro','Segoe UI',sans-serif", body="'Be Vietnam Pro','Segoe UI',sans-serif", bg="#E9F1F7", ink="#0B2A3F", text="#27465A", mute="#557589", a="#1D9BF0", a2="#25D366", dark="#0B2A3F", tint="#FFFFFF", line="#C8DAE6", r=20, hero="chat", sec="bubble", quick="none", faq="chat", cta="bubble", order="hsfqcl"),
 "checklist": dict(fonts=["Lexend:wght@400;500;600;700"], head="Lexend,'Segoe UI',sans-serif", body="Lexend,'Segoe UI',sans-serif", bg="#FFFDF7", ink="#14301F", text="#35523F", mute="#5F7A68", a="#16A34A", a2="#F59E0B", dark="#14301F", tint="#E6F6EA", line="#CFE6D6", r=12, hero="check", sec="task", quick="numbered", faq="tabs", cta="flag", order="hqscfl"),
}

def css_for(P, pid):
    d = P.get("dark_mode"); card = "#121B30" if d else "#FFFFFF"
    grid = "background-image:linear-gradient(rgba(16,24,40,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(16,24,40,.05) 1px,transparent 1px);background-size:28px 28px;" if P.get("grid") else ""
    fonts = "".join('@import url("%s");' % (GF % f) for f in P["fonts"])
    s = fonts + """
.%(id)s{--bg:%(bg)s;--ink:%(ink)s;--tx:%(text)s;--mu:%(mute)s;--a:%(a)s;--a2:%(a2)s;--dk:%(dark)s;--ti:%(tint)s;--ln:%(line)s;--r:%(r)spx;--card:%(card)s;
 background:var(--bg);%(grid)scolor:var(--tx);font-family:%(body)s;font-size:%(fs)s;line-height:%(lh)s;padding:clamp(16px,3vw,36px);border-radius:calc(var(--r) + 8px);max-width:%(maxw)s;margin:0 auto;box-sizing:border-box}
.%(id)s *{box-sizing:border-box}
.%(id)s h2,.%(id)s h3,.%(id)s h4{font-family:%(head)s!important;color:var(--ink);margin:0;line-height:1.15;letter-spacing:-.01em}
.%(id)s p{margin:0 0 12px;color:var(--tx)}
.%(id)s a{color:var(--a)}
.%(id)s section{margin-top:clamp(36px,5.5vw,72px)}
.%(id)s .mu{color:var(--mu)}.%(id)s .b{font-weight:700}
.%(id)s .btn{display:inline-flex;align-items:center;gap:8px;padding:14px 26px;border-radius:calc(var(--r) + 2px);font-weight:700;text-decoration:none;font-family:%(body)s}
.%(id)s .btn1{background:var(--a);color:%(btn)s!important}.%(id)s .btn2{background:transparent;border:2px solid currentColor;color:var(--ink)!important}
.%(id)s .card{background:var(--card);border:1px solid var(--ln);border-radius:var(--r);padding:22px}
.%(id)s .grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%%),1fr));list-style:none;margin:0;padding:0}
.%(id)s table{width:100%%;border-collapse:collapse;background:var(--card);border:1px solid var(--ln);font-size:16px}
.%(id)s th{background:var(--dk);color:%(thc)s;text-align:left;padding:12px 14px}.%(id)s td{padding:12px 14px;border-top:1px solid var(--ln);color:var(--tx)}
.%(id)s details{background:var(--card);border:1px solid var(--ln);border-radius:var(--r);padding:14px 18px;margin:0 0 10px}.%(id)s summary{cursor:pointer;font-weight:700;color:var(--ink)}
.%(id)s .kick{font-size:13.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--a);margin:0 0 10px}
.%(id)s .ico{width:46px;height:46px;border-radius:calc(var(--r) - 2px);background:var(--ti);color:var(--a);display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto}
.%(id)s .tl{position:relative;padding-left:26px;border-left:3px solid var(--a);margin:0 0 0 8px}
.%(id)s .tl>div{position:relative;padding:0 0 20px 14px}.%(id)s .tl>div:before{content:"";position:absolute;left:-36px;top:6px;width:16px;height:16px;border-radius:50%%;background:var(--bg);border:4px solid var(--a)}
.%(id)s .vs{display:grid;grid-template-columns:1fr 1fr;gap:0}@media(max-width:640px){.%(id)s .vs{grid-template-columns:1fr}.%(id)s .two2{grid-template-columns:1fr!important}}
.%(id)s img{max-width:100%%;height:auto;display:block;border-radius:var(--r)}
""" % dict(id=pid, card=card, grid=grid, btn=("#05080F" if d else "#FFFFFF"), thc=("#05080F" if d else "#FFFFFF"), fs=P.get("fs","17px"), lh=P.get("lh","1.7"), maxw=P.get("maxw","1180px"), **{k: P[k] for k in ("bg","ink","text","mute","a","a2","dark","tint","line","r","body","head")})
    if d: s = s.replace(".%s th{background:var(--dk)" % pid, ".%s th{background:var(--a)" % pid)
    return "<style>" + s + "</style>"

def lead_html(spec):
    """Phần dẫn bài. Nhiều KIỂU dẫn khác nhau (spec["lead_kieu"]) để các bài không mở đầu giống nhau:
    thuong (đoạn văn), tinh-huong (tình huống như lời kể), cau-hoi (câu hỏi lớn rồi trả lời). Đã bỏ kiểu con-so (số lớn bên cạnh) vì chủ thấy xấu (15/12/2026).
    (đã bỏ kiểu dap-an chữ to theo ý chủ 16/12/2026), spec["lead_q"] là câu hỏi (cau-hoi). spec["cap_nhat"] là dòng ngày cập nhật nhỏ bên dưới."""
    kieu = spec.get("lead_kieu", "thuong"); t = spec["lead"]; big = _h.escape(spec.get("lead_big", "")); W = "max-width:%s;margin:0 auto 14px;padding:0 24px" % spec.get("_maxw", "1180px")
    base = "font-size:18px;font-weight:600;line-height:1.5"
    if spec.get("_maxw", "1180px") != "1180px": base = "font-size:19px;font-weight:400;line-height:1.8;color:#334155;font-family:%s" % PRESETS[spec["_bc"]]["body"].replace(chr(34), "")
    if False:
        pass
    elif kieu == "tinh-huong":
        out = '<blockquote style="%s;border-left:6px solid #d1180b;padding-left:22px;font-style:italic;font-size:19px;font-weight:500;line-height:1.6;color:#222">%s</blockquote>' % (W, t)
    elif kieu == "cau-hoi":
        out = '<div style="%s"><div style="font-size:clamp(24px,3.6vw,36px);font-weight:900;line-height:1.25;margin-bottom:10px">%s</div><p style="margin:0;%s">%s</p></div>' % (W, _h.escape(spec.get("lead_q", "")), base, t)
    else:
        out = '<p style="%s;%s">%s</p>' % (W, base, t)
    if spec.get("cap_nhat"): out += '\n<p style="max-width:%s;margin:0 auto 14px;padding:0 24px;font-size:14px;color:#6b7280">%s</p>' % (spec.get("_maxw", "1180px"), _h.escape(spec["cap_nhat"]))
    return out + "\n"

def render(spec, bo_cuc=None):
    spec = dict(spec); spec["_bc"] = bo_cuc or spec.get("bo_cuc", "tap-chi"); spec["_maxw"] = PRESETS.get(bo_cuc or spec.get("bo_cuc", "tap-chi"), {}).get("maxw", "1180px")
    name = bo_cuc or spec.get("bo_cuc", "tap-chi"); P = PRESETS[name]; pid = "hp5 hp5-" + name
    sel = ".hp5-" + name; css = css_for(P, "hp5-" + name)
    kw = spec["keyword"]; secs = spec["sections"]
    def tel(cls="btn1"): return '<a class="btn %s" href="tel:0986883137">Gọi 098.688.3137</a>' % cls
    def zalo(cls="btn2"): return '<a class="btn %s" href="https://zalo.me/0986883137" target="_blank" rel="noopener">Nhắn Zalo</a>' % cls
    # ---------- khối nội dung ----------
    def blk(b):
        t = b["type"]
        if t == "text": return '<div style="max-width:46em">%s</div>' % b["html"]
        if t == "cards": return '<ul class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(%dpx,100%%),1fr))">%s</ul>' % (b.get("min", 250), "".join('<li class="card"><div class="ico" style="margin-bottom:10px">%s</div><h3 style="font-size:20px;margin-bottom:6px">%s</h3><p style="margin:0">%s</p></li>' % (svg(x.get("icon", "check")), x["title"], x["text"]) for x in b["items"]))
        if t == "table":
            return '<div style="overflow-x:auto"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join("<th>%s</th>" % h for h in b["head"]), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in b["rows"]))
        if t == "steps": return '<ol style="list-style:none;margin:0;padding:0">%s</ol>' % "".join('<li style="display:flex;gap:16px;margin:0 0 16px"><span class="ico b" style="width:44px;height:44px;border-radius:50%%;background:var(--a);color:%s">%d</span><div><b style="color:var(--ink);font-size:18px">%s</b><p style="margin:2px 0 0">%s</p></div></li>' % ("#05080F" if P.get("dark_mode") else "#fff", i + 1, x["title"], x["text"]) for i, x in enumerate(b["items"]))
        if t == "checklist": return '<ul class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(260px,100%%),1fr));gap:10px">%s</ul>' % "".join('<li class="card" style="display:flex;gap:12px;padding:14px 16px"><span style="color:var(--a)">%s</span><span>%s</span></li>' % (svg("check", 22), x) for x in b["items"])
        if t == "two":
            L, R = b["left"], b["right"]; li = lambda xs: "".join("<li>%s</li>" % x for x in xs)
            return '<div class="vs two2" style="gap:16px"><div class="card"><h3 style="font-size:20px;margin-bottom:8px">%s</h3><ul style="margin:0;padding-left:20px">%s</ul></div><div class="card"><h3 style="font-size:20px;margin-bottom:8px">%s</h3><ul style="margin:0;padding-left:20px">%s</ul></div></div>' % (L["title"], li(L["items"]), R["title"], li(R["items"]))
        if t == "stats": return '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(170px,1fr))">%s</div>' % "".join('<div class="card" style="text-align:left"><div style="font-family:%s;font-size:clamp(24px,3vw,38px);overflow-wrap:anywhere;font-weight:700;color:var(--a);line-height:1">%s</div><div class="mu" style="margin-top:6px;font-size:15px">%s</div></div>' % (P["head"], x["big"], x["small"]) for x in b["items"])
        if t == "xemthem": return '<p style="margin:14px 0 0;padding:10px 16px;border-left:3px solid var(--a);background:var(--ti);border-radius:0 var(--r) var(--r) 0;font-size:16px"><b style="color:var(--ink)">Xem thêm bài viết:</b> %s</p>' % " &middot; ".join('<a href="%s" style="color:var(--a);font-weight:700;text-decoration:underline">%s</a>' % (x["href"], x["text"]) for x in b["items"])
        if t == "callout": return '<div style="margin-top:16px;border-left:5px solid var(--a);background:var(--ti);border-radius:0 var(--r) var(--r) 0;padding:16px 20px;color:var(--ink)"><b>%s</b> %s</div>' % (b["title"], b["text"])
        if t in ("split", "photo"):
            ph = b.get("photo") or b
            im = '<img src="%s" alt="%s" width="%s" height="%s" loading="lazy">' % (ph["src"], ph["alt"], ph.get("w", 600), ph.get("h", 400)) if ph.get("src") else ""
            if t == "photo": return '<figure style="margin:16px 0 0">%s<figcaption class="mu" style="font-size:14px;margin-top:6px">%s</figcaption></figure>' % (im, b.get("caption", ""))
            return '<div style="display:flex;flex-wrap:wrap;gap:22px 36px;align-items:center;%s"><div style="flex:1 1 300px">%s</div><div style="flex:1 1 300px"><h3 style="font-size:24px;margin-bottom:8px">%s</h3><p>%s</p></div></div>' % ("flex-direction:row-reverse;" if b.get("side") == "right" else "", im, b.get("title", ""), b.get("text", ""))
        if t == "timeline": return '<div class="tl">%s</div>' % "".join('<div><b style="color:var(--a);font-size:15px;letter-spacing:.06em">%s</b><div style="font-weight:700;color:var(--ink);font-size:18px">%s</div><p style="margin:2px 0 0">%s</p></div>' % (x["when"], x["title"], x.get("text", "")) for x in b["items"])
        if t == "compare":
            def col(c, cls): return '<div class="card" style="border-top:6px solid %s"><div class="kick" style="color:%s">%s</div><div style="font-family:%s;font-size:clamp(30px,4vw,44px);font-weight:800;color:var(--ink);line-height:1.05">%s</div><p class="mu" style="margin:8px 0 0">%s</p></div>' % ("var(--a2)" if cls else "var(--a)", "var(--a2)" if cls else "var(--a)", c["label"], P["head"], c["big"], c.get("text", ""))
            return '<div class="vs two2" style="gap:14px;position:relative">%s%s</div>' % (col(b["left"], 0), col(b["right"], 1))
        if t == "chart":
            mx = max(x["value"] for x in b["items"]); bars = "".join('<div style="display:flex;align-items:center;gap:12px;margin:0 0 12px"><div style="flex:0 0 120px;font-size:15px;color:var(--ink);font-weight:600">%s</div><div style="flex:1;background:var(--ti);border-radius:99px;height:30px"><div style="width:%d%%;background:%s;height:30px;border-radius:99px;display:flex;align-items:center;justify-content:flex-end;padding-right:12px;color:#fff;font-size:14px;font-weight:700;min-width:60px">%s</div></div></div>' % (x["label"], max(8, round(x["value"] / mx * 100)), "var(--a2)" if i % 2 else "var(--a)", x.get("show", x["value"])) for i, x in enumerate(b["items"]))
            return '<div class="card">%s<p class="mu" style="margin:6px 0 0;font-size:14px">%s</p></div>' % (bars, b.get("note", ""))
        if t == "download":
            meta = " · ".join(x for x in [b.get("format", ""), b.get("size", ""), b.get("ban", "")] if x)
            return '<div class="card" style="display:flex;flex-wrap:wrap;align-items:center;gap:18px;border:2px solid var(--a)"><div style="flex:1 1 260px;min-width:0"><div style="font-family:%s;font-size:20px;font-weight:700;color:var(--ink);line-height:1.3">%s</div><p class="mu" style="margin:6px 0 0;font-size:14px">%s</p></div><a href="%s" download rel="noopener" style="flex:0 0 auto;display:inline-flex;align-items:center;gap:10px;background:var(--a);color:#fff;font-weight:700;font-size:17px;padding:14px 24px;border-radius:var(--r);text-decoration:none">%s Tải mẫu về</a></div>' % (P["head"], b["title"], meta, b["url"], svg("download", 22))
        if t in ("svg_stack", "svg_beforeafter", "svg_steps", "svg_tree", "svg_equation", "svg_docs"): return svg_block(t, b)
        if t == "quote": return '<blockquote style="margin:10px 0 0;padding:6px 0 6px 22px;border-left:6px solid var(--a);font-family:%s;font-size:clamp(22px,3vw,32px);line-height:1.3;color:var(--ink)">%s</blockquote>' % (P["head"], b["text"])
        if t == "flow": return '<div style="display:flex;flex-wrap:wrap;align-items:stretch;gap:10px">%s</div>' % '<span style="align-self:center;color:var(--a);font-size:24px">&#8594;</span>'.join('<div class="card" style="flex:1 1 150px;text-align:center;padding:16px"><b style="color:var(--ink)">%s</b><div class="mu" style="font-size:14.5px;margin-top:4px">%s</div></div>' % (x["title"], x.get("text", "")) for x in b["items"])
        if t == "bignum": return '<div class="card" style="text-align:center;padding:30px"><div style="font-family:%s;font-size:clamp(56px,9vw,110px);font-weight:800;color:var(--a);line-height:1">%s</div><div style="font-size:20px;color:var(--ink);font-weight:700">%s</div><p class="mu" style="margin:6px 0 0">%s</p></div>' % (P["head"], b["big"], b["label"], b.get("text", ""))
        return ""
    n = len(secs)
    def body_of(s): return "".join(blk(b) + '<div style="height:16px"></div>' for b in s["blocks"])
    def intro(s): return '<p class="mu" style="max-width:44em;margin:6px 0 20px">%s</p>' % s["intro"] if s.get("intro") else ""
    ROM = ["I","II","III","IV","V","VI","VII","VIII","IX","X"]
    def sec(i, s):
        sid = s.get("id", "muc-%d" % (i + 1)); k = P["sec"]; eb = s.get("eyebrow", "")
        h = '<h2 style="font-size:clamp(26px,3.4vw,40px)">%s</h2>' % s["title"]
        if k == "rule": return '<section id="%s" style="margin:44px 0 10px"><h2 style="font-size:clamp(24px,3vw,32px);line-height:1.3;margin:0 0 6px;font-family:%s;color:var(--ink)">%s</h2><div style="width:56px;height:4px;background:var(--a);border-radius:2px;margin:0 0 16px"></div>%s%s</section>' % (sid, P["head"], s["title"], intro(s), body_of(s))
        if k == "num": return '<section id="%s" style="margin:46px 0 10px;background:#fff;border:1px solid var(--ln);border-radius:var(--r);padding:clamp(18px,3vw,30px)"><div style="display:flex;gap:16px;align-items:center;margin-bottom:10px"><span style="flex:none;font-size:44px;font-weight:800;line-height:1;color:var(--a)">%02d</span><h2 style="font-size:clamp(22px,2.8vw,29px);line-height:1.3;margin:0;font-family:%s">%s</h2></div>%s%s</section>' % (sid, i + 1, P["head"], s["title"], intro(s), body_of(s))
        if k == "plain": return '<section id="%s" style="margin:28px 0 8px"><h2 style="font-size:clamp(22px,2.6vw,30px);margin:0 0 8px;font-family:%s">%s</h2>%s%s</section>' % (sid, P["head"], s["title"], intro(s), body_of(s))
        if k == "roman": return '<section id="%s"><div style="border-top:3px double var(--ink);padding-top:12px;margin-bottom:16px"><span style="font-family:%s;font-style:italic;color:var(--a);font-size:20px">&sect; %s &middot; %s</span>%s</div>%s%s</section>' % (sid, P["head"], ROM[i % 10], eb, h.replace('<h2 ', '<h2 style="margin-top:6px" ', 1) if False else h, intro(s), body_of(s))
        if k == "date": return '<section id="%s" style="display:grid;grid-template-columns:minmax(110px,150px) 1fr;gap:6px 26px"><div><div style="position:sticky;top:20px;background:var(--a);color:#05080F;border-radius:var(--r);padding:12px 14px;font-family:%s;font-weight:800;font-size:22px;line-height:1.1">M%02d<div style="font-size:13px;font-weight:600;letter-spacing:.05em;margin-top:4px">%s</div></div></div><div>%s%s%s</div></section>' % (sid, P["head"], i + 1, eb, h, intro(s), body_of(s))
        if k == "tag": return '<section id="%s" style="border-left:8px solid var(--a);padding-left:clamp(14px,2.4vw,28px)"><div class="kick" style="background:var(--a);color:#fff;display:inline-block;padding:3px 10px;margin-bottom:10px">%s</div>%s%s%s</section>' % (sid, eb or "Điểm cần biết", h, intro(s), body_of(s))
        if k == "side": return '<section id="%s" style="display:grid;grid-template-columns:minmax(220px,300px) 1fr;gap:20px 40px"><div><div style="position:sticky;top:20px"><div class="kick">%s</div>%s%s</div></div><div>%s</div></section>' % (sid, eb, h.replace("clamp(26px,3.4vw,40px)", "clamp(24px,2.6vw,32px)"), intro(s), body_of(s))
        if k == "station": return '<section id="%s" style="display:grid;grid-template-columns:54px 1fr;gap:0 18px"><div style="display:flex;flex-direction:column;align-items:center"><span class="ico b" style="width:54px;height:54px;border-radius:50%%;background:var(--a);color:#fff;font-size:20px">%d</span><span style="flex:1;width:4px;background:repeating-linear-gradient(var(--a) 0 8px,transparent 8px 16px);margin-top:6px;opacity:.5"></span></div><div>%s%s%s</div></section>' % (sid, i + 1, h, intro(s), body_of(s))
        if k == "panel": return '<section id="%s" class="card" style="padding:0;overflow:hidden"><div style="display:flex;justify-content:space-between;align-items:center;background:var(--dk);color:#fff;padding:12px 20px;font-family:%s;font-size:14px;letter-spacing:.08em"><span>MỤC %02d/%02d</span><span style="color:var(--a2)">%s</span></div><div style="padding:clamp(18px,3vw,32px)">%s%s%s</div></section>' % (sid, P["head"], i + 1, n, eb.upper(), h, intro(s), body_of(s))
        if k == "bubble": return '<section id="%s"><div style="display:flex;gap:12px;align-items:flex-end;margin-bottom:14px"><span class="ico" style="border-radius:50%%;width:44px;height:44px;background:var(--a);color:#fff">%s</span><div style="background:#fff;border:1px solid var(--ln);border-radius:20px 20px 20px 4px;padding:10px 18px;max-width:80%%">%s</div></div><div style="margin-left:56px">%s%s</div></section>' % (sid, svg("user", 22), h.replace("clamp(26px,3.4vw,40px)", "clamp(20px,2.4vw,26px)"), intro(s), body_of(s))
        if k == "task": return '<section id="%s" class="card" style="border-left:8px solid var(--a)"><div style="display:flex;align-items:center;gap:12px;margin-bottom:10px"><span style="width:30px;height:30px;border:3px solid var(--a);border-radius:8px;display:inline-flex;align-items:center;justify-content:center;color:var(--a)">%s</span><span class="kick" style="margin:0">Bước %d / %d &middot; %s</span></div>%s%s%s</section>' % (sid, svg("check", 18), i + 1, n, eb, h, intro(s), body_of(s))
    # ---------- đầu bài ----------
    def hero():
        k = P["hero"]; T = spec["title"]; sm = spec.get("summary", ""); kick = spec.get("kicker", "")
        if k == "none": return ""
        if k == "masthead": return '<header style="text-align:center;border-top:6px solid var(--ink);border-bottom:1px solid var(--ink);padding:14px 0 26px"><div style="display:flex;justify-content:space-between;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--mu);border-bottom:1px solid var(--ln);padding-bottom:8px"><span>%s</span><span>Đại Lý Thuế Hưng Phúc</span></div><h2 style="font-size:clamp(34px,6vw,74px);font-weight:800;margin:22px auto 14px;max-width:15em;line-height:1.05">%s</h2><p style="font-family:%s;font-style:italic;font-size:clamp(18px,2.2vw,24px);color:var(--mu);max-width:34em;margin:0 auto">%s</p></header>' % (kick, T, P["head"], sm)
        if k == "countdown":
            c = spec.get("countdown", {"number": "?", "unit": "", "label": "", "pct": 50}); pct = c.get("pct", 50); circ = 2 * 3.14159 * 70
            ring = '<svg width="220" height="220" viewBox="0 0 180 180" style="flex:0 0 auto"><circle cx="90" cy="90" r="70" fill="none" stroke="var(--ln)" stroke-width="14"/><circle cx="90" cy="90" r="70" fill="none" stroke="var(--a)" stroke-width="14" stroke-linecap="round" stroke-dasharray="%.0f %.0f" transform="rotate(-90 90 90)"/><text x="90" y="98" text-anchor="middle" font-size="64" font-weight="800" fill="var(--ink)" style="font-family:%s">%s</text><text x="90" y="124" text-anchor="middle" font-size="16" fill="var(--mu)">%s</text></svg>' % (circ * pct / 100, circ, P["head"].replace("'", ""), c["number"], c["unit"])
            return '<header style="display:flex;flex-wrap:wrap;gap:28px 40px;align-items:center;background:var(--ti);border:1px solid var(--ln);border-radius:var(--r);padding:clamp(22px,4vw,46px)">%s<div style="flex:1 1 380px"><div class="kick">%s</div><h2 style="font-size:clamp(34px,5.4vw,66px);text-transform:uppercase;line-height:1">%s</h2><p style="font-size:18px;margin:14px 0 18px">%s</p><div style="background:var(--dk);border-radius:99px;height:12px"><div style="width:%d%%;background:var(--a);height:12px;border-radius:99px"></div></div><div style="display:flex;justify-content:space-between;font-size:14px;color:var(--mu);margin-top:6px"><span>%s</span><span>%s</span></div></div></header>' % (ring, c["label"], T, sm, pct, c.get("from", "Hôm nay"), c.get("to", ""))
        if k == "news":
            pts = "".join('<li style="padding:10px 0;border-top:1px solid var(--ln);font-weight:600;color:var(--ink)"><span style="color:var(--a);font-weight:800">&#9632;</span> %s</li>' % p for p in spec.get("hero_points", []))
            return '<header><div style="background:var(--a);color:#fff;font-family:%s;font-weight:800;letter-spacing:.14em;padding:8px 16px;display:flex;justify-content:space-between"><span>BẢN TIN THUẾ</span><span>%s</span></div><h2 style="font-size:clamp(36px,6.4vw,80px);text-transform:uppercase;line-height:.98;margin:20px 0 12px;font-weight:800">%s</h2><p style="font-size:19px;max-width:40em">%s</p><ul style="list-style:none;margin:14px 0 0;padding:0">%s</ul></header>' % (P["head"], kick, T, sm, pts)
        if k == "vs":
            v = spec.get("vs", {"left": {"label": "Trước", "text": ""}, "right": {"label": "Sau", "text": ""}}); L, R = v["left"], v["right"]
            return '<header><div class="kick">%s</div><h2 style="font-size:clamp(30px,4.8vw,58px);max-width:16em;margin-bottom:14px">%s</h2><p style="max-width:42em">%s</p><div class="vs two2" style="margin-top:18px;border-radius:var(--r);overflow:hidden"><div style="background:var(--a);color:#fff;padding:26px"><div style="font-size:14px;letter-spacing:.12em;text-transform:uppercase;opacity:.85">%s</div><div style="font-family:%s;font-size:clamp(34px,5vw,60px);font-weight:800;line-height:1.05">%s</div></div><div style="background:var(--a2);color:#fff;padding:26px;position:relative"><span style="position:absolute;left:-22px;top:50%%;transform:translateY(-50%%);width:44px;height:44px;border-radius:50%%;background:#fff;color:var(--ink);display:flex;align-items:center;justify-content:center;font-weight:800;box-shadow:0 2px 8px rgba(0,0,0,.2)">VS</span><div style="font-size:14px;letter-spacing:.12em;text-transform:uppercase;opacity:.9">%s</div><div style="font-family:%s;font-size:clamp(34px,5vw,60px);font-weight:800;line-height:1.05">%s</div></div></div></header>' % (kick, T, sm, L["label"], P["head"], L.get("text", ""), R["label"], P["head"], R.get("text", ""))
        if k == "route":
            st = spec.get("hero_steps", [])
            row = "".join('<div style="flex:1 1 110px;text-align:center;position:relative"><span class="ico b" style="width:46px;height:46px;border-radius:50%%;background:var(--a);color:#fff;margin:0 auto 6px;position:relative;z-index:1">%s</span><div style="font-weight:700;color:var(--ink);font-size:15px">%s</div></div>' % ("&#9873;" if i == len(st) - 1 else i + 1, s) for i, s in enumerate(st))
            return '<header style="background:var(--ti);border-radius:var(--r);padding:clamp(22px,4vw,46px)"><div class="kick">%s</div><h2 style="font-size:clamp(30px,4.8vw,58px);max-width:16em;margin-bottom:12px">%s</h2><p style="max-width:40em">%s</p><div style="position:relative;display:flex;gap:8px;margin-top:22px"><span style="position:absolute;left:8%%;right:8%%;top:22px;border-top:4px dashed var(--a);opacity:.5"></span>%s</div></header>' % (kick, T, sm, row)
        if k == "stats":
            hs = "".join('<div class="card" style="border-top:4px solid var(--a)"><div style="font-family:%s;font-size:clamp(26px,3.4vw,42px);font-weight:600;color:var(--a);line-height:1.1;overflow-wrap:anywhere">%s</div><div class="mu" style="font-size:15px;margin-top:6px">%s</div></div>' % (P["head"], x["big"], x["small"]) for x in spec.get("hero_stats", []))
            return '<header><div class="kick">%s</div><h2 style="font-size:clamp(28px,4.2vw,50px);max-width:18em;margin-bottom:12px">%s</h2><p style="max-width:42em">%s</p><div class="grid" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))">%s</div></header>' % (kick, T, sm, hs)
        if k == "chat":
            q = spec.get("hero_q", T); a = spec.get("hero_a", sm)
            return '<header><div style="display:flex;justify-content:flex-end;margin-bottom:12px"><div style="background:var(--a);color:#fff;border-radius:22px 22px 4px 22px;padding:14px 22px;max-width:82%%;font-size:clamp(19px,2.4vw,26px);font-weight:700">%s</div></div><div style="display:flex;gap:12px;align-items:flex-end"><span class="ico" style="width:48px;height:48px;border-radius:50%%;background:var(--a2);color:#fff">%s</span><div style="background:#fff;border:1px solid var(--ln);border-radius:22px 22px 22px 4px;padding:16px 22px;max-width:82%%"><h2 style="font-size:clamp(22px,3.2vw,36px);margin-bottom:8px">%s</h2><p style="margin:0">%s</p></div></div></header>' % (q, svg("user", 24), T, a)
        if k == "check":
            st = spec.get("hero_steps", [])
            li = "".join('<li style="display:flex;gap:10px;align-items:center;padding:8px 0;border-top:1px solid var(--ln)"><span style="width:24px;height:24px;border:3px solid var(--a);border-radius:7px;display:inline-block"></span><span style="font-weight:600;color:var(--ink)">%s</span></li>' % s for s in st)
            return '<header style="display:grid;grid-template-columns:1.3fr 1fr;gap:22px 34px;align-items:center" class="two2"><div><div class="kick">%s</div><h2 style="font-size:clamp(30px,4.6vw,56px);margin-bottom:12px">%s</h2><p>%s</p></div><div class="card" style="box-shadow:0 12px 30px rgba(20,48,31,.12)"><div style="display:flex;justify-content:space-between;font-weight:700;color:var(--ink)"><span>Danh sách việc cần làm</span><span style="color:var(--a)">0/%d</span></div><div style="background:var(--ti);height:10px;border-radius:99px;margin:10px 0 6px"><div style="width:8%%;background:var(--a);height:10px;border-radius:99px"></div></div><ul style="list-style:none;margin:0;padding:0">%s</ul></div></header>' % (kick, T, sm, len(st), li)
    # ---------- ô trả lời nhanh ----------
    def quick():
        q = spec.get("quick"); k = P["quick"]
        if not q or k == "none": return ""
        title = spec.get("quick_title", "Trả lời nhanh"); note = '<p class="mu" style="font-size:14.5px;margin:10px 0 0">%s</p>' % spec["note"] if spec.get("note") else ""
        if k == "tldr": return '<section style="border-top:1px solid var(--ln);border-bottom:1px solid var(--ln);padding:18px 0"><div class="kick">%s</div><p style="font-family:%s;font-style:italic;font-size:clamp(18px,2vw,23px);line-height:1.55;color:var(--ink);margin:0">%s</p>%s</section>' % (title, P["head"], " ".join("<b>%s</b> %s" % (x["q"], x["a"]) for x in q), note)
        if k == "strip": return '<section><div class="kick">%s</div><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">%s</div>%s</section>' % (title, "".join('<div class="card" style="border-top:4px solid var(--a)"><div class="b" style="color:var(--ink);margin-bottom:4px">%s</div><div style="font-size:15.5px">%s</div></div>' % (x["q"], x["a"]) for x in q), note)
        if k == "bullets": return '<section style="background:var(--ti);border-left:8px solid var(--a);padding:20px 26px"><div class="kick">%s</div>%s%s</section>' % (title, "".join('<p style="margin:0 0 8px"><b style="color:var(--ink)">%s</b> %s</p>' % (x["q"], x["a"]) for x in q), note)
        if k == "cards": return '<section><h2 style="font-size:28px;margin-bottom:14px">%s</h2><div class="grid">%s</div>%s</section>' % (title, "".join('<div class="card"><div class="b" style="color:var(--a);margin-bottom:4px">%s</div><div>%s</div></div>' % (x["q"], x["a"]) for x in q), note)
        return '<section class="card"><div class="kick">%s</div>%s%s</section>' % (title, "".join('<div style="display:flex;gap:14px;padding:12px 0;border-top:1px solid var(--ln)"><span class="ico b" style="width:34px;height:34px;border-radius:50%%;background:var(--a);color:#fff;font-size:15px">%d</span><div><b style="color:var(--ink)">%s</b><br>%s</div></div>' % (i + 1, x["q"], x["a"]) for i, x in enumerate(q)), note)
    # ---------- hỏi đáp ----------
    faq = spec.get("faq", [])
    def faqsec():
        if not faq: return ""
        k = P["faq"]; head = '<h2 style="font-size:clamp(26px,3.2vw,38px);margin-bottom:16px">Câu hỏi thường gặp</h2>'
        if k == "plain": return '<section id="hoi-dap" style="margin:28px 0 8px"><h2 style="font-size:clamp(22px,2.6vw,30px);margin:0 0 10px">Hỏi nhanh</h2>%s</section>' % "".join('<p style="margin:0 0 12px"><b>%s</b><br>%s</p>' % (f["q"], f["a"]) for f in faq)
        if k == "dl": return '<section id="hoi-dap"><div style="border-top:3px double var(--ink);padding-top:10px">%s</div><dl style="margin:0">%s</dl></section>' % (head, "".join('<dt style="font-family:%s;font-weight:700;font-size:20px;color:var(--ink);margin-top:16px">%s</dt><dd style="margin:4px 0 0 0">%s</dd>' % (P["head"], f["q"], f["a"]) for f in faq))
        if k == "tabs": return '<section id="hoi-dap">%s%s</section>' % (head, "".join('<details%s><summary>%s</summary><p style="margin:10px 0 0">%s</p></details>' % (' open=""' if i == 0 else "", f["q"], f["a"]) for i, f in enumerate(faq)))
        if k == "grid": return '<section id="hoi-dap">%s<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(300px,100%%),1fr))">%s</div></section>' % (head, "".join('<div class="card"><div class="b" style="color:var(--ink);margin-bottom:6px">%s</div><div>%s</div></div>' % (f["q"], f["a"]) for f in faq))
        return '<section id="hoi-dap">%s%s</section>' % (head, "".join('<div style="display:flex;justify-content:flex-end;margin:12px 0 6px"><div style="background:var(--a);color:#fff;border-radius:20px 20px 4px 20px;padding:10px 18px;max-width:80%%;font-weight:600">%s</div></div><div style="display:flex;margin-bottom:8px"><div style="background:%s;border:1px solid var(--ln);border-radius:20px 20px 20px 4px;padding:12px 18px;max-width:86%%">%s</div></div>' % (f["q"], "#fff", f["a"]) for f in faq))
    # ---------- kêu gọi ----------
    cta = spec["cta"]
    def ctasec():
        k = P["cta"]; t, x = cta["title"], cta["text"]
        if k == "plain": return '<section style="margin:28px 0 8px;padding:14px 0;border-top:1px solid var(--ln)"><p style="margin:0 0 6px"><b>%s</b></p><p style="margin:0 0 8px">%s</p><p style="margin:0"><a href="tel:0986883137">Gọi 098.688.3137</a> &middot; <a href="https://zalo.me/0986883137" target="_blank" rel="noopener">Nhắn Zalo</a></p></section>' % (t, x)
        if k == "note": return '<section style="border:2px solid var(--ink);padding:clamp(20px,3vw,34px);text-align:center"><div class="kick">Cần hỗ trợ?</div><h2 style="font-size:clamp(24px,3vw,36px);margin-bottom:8px">%s</h2><p>%s</p><div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">%s%s</div></section>' % (t, x, tel(), zalo())
        if k == "float": return '<section style="background:linear-gradient(135deg,var(--a),var(--a2));border-radius:var(--r);padding:clamp(22px,3.4vw,40px);color:#05080F"><h2 style="font-size:clamp(28px,4vw,46px);color:#05080F;text-transform:uppercase;margin-bottom:8px">%s</h2><p style="color:#05080F;font-weight:500">%s</p><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" style="background:#05080F;color:#fff!important" href="tel:0986883137">Gọi 098.688.3137</a><a class="btn" style="border:2px solid #05080F;color:#05080F!important" href="https://zalo.me/0986883137" target="_blank" rel="noopener">Nhắn Zalo</a></div></section>' % (t, x)
        if k == "band": return '<section style="background:var(--a);padding:clamp(22px,3.4vw,40px);display:flex;flex-wrap:wrap;gap:16px 30px;align-items:center;justify-content:space-between"><div style="flex:1 1 320px"><h2 style="color:#fff;font-size:clamp(26px,3.4vw,40px);text-transform:uppercase;margin-bottom:6px">%s</h2><p style="color:#fff;margin:0">%s</p></div><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" style="background:#fff;color:var(--a)!important" href="tel:0986883137">Gọi 098.688.3137</a><a class="btn" style="border:2px solid #fff;color:#fff!important" href="https://zalo.me/0986883137" target="_blank" rel="noopener">Nhắn Zalo</a></div></section>' % (t, x)
        if k == "split": return '<section class="vs two2" style="border-radius:var(--r);overflow:hidden"><div style="background:var(--dk);padding:clamp(22px,3vw,38px)"><h2 style="color:#fff;font-size:clamp(24px,3vw,36px)">%s</h2></div><div style="background:var(--a);padding:clamp(22px,3vw,38px)"><p style="color:#fff">%s</p><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" style="background:#fff;color:var(--a)!important" href="tel:0986883137">Gọi 098.688.3137</a><a class="btn" style="border:2px solid #fff;color:#fff!important" href="https://zalo.me/0986883137" target="_blank" rel="noopener">Nhắn Zalo</a></div></div></section>' % (t, x)
        if k == "flag": return '<section class="card" style="display:flex;flex-wrap:wrap;gap:18px 28px;align-items:center;border:3px solid var(--a)"><span class="ico" style="width:70px;height:70px;border-radius:50%%;background:var(--a);color:#fff;font-size:34px">&#9873;</span><div style="flex:1 1 300px"><h2 style="font-size:clamp(24px,3vw,34px);margin-bottom:6px">%s</h2><p style="margin:0">%s</p></div><div style="display:flex;gap:12px;flex-wrap:wrap">%s%s</div></section>' % (t, x, tel(), zalo())
        return '<section><div style="display:flex;gap:12px;align-items:flex-end"><span class="ico" style="width:48px;height:48px;border-radius:50%%;background:var(--a2);color:#fff">%s</span><div style="background:#fff;border:1px solid var(--ln);border-radius:22px 22px 22px 4px;padding:18px 24px;max-width:90%%"><h2 style="font-size:clamp(22px,2.8vw,32px);margin-bottom:6px">%s</h2><p>%s</p><div style="display:flex;gap:10px;flex-wrap:wrap">%s%s</div></div></div></section>' % (svg("user", 24), t, x, tel(), zalo())
    def linksec():
        ls = spec.get("links", [])
        if not ls: return ""
        return '<section id="lien-ket"><div class="kick">Tìm hiểu thêm</div><div style="display:flex;flex-wrap:wrap;gap:10px">%s</div></section>' % "".join('<a href="%s"%s style="border:1px solid var(--ln);background:var(--card);border-radius:calc(var(--r) + 2px);padding:9px 16px;font-weight:600;text-decoration:none">%s%s</a>' % (l["href"], ' target="_blank" rel="noopener"' if l.get("ext") else "", l["text"], " &#8599;" if l.get("ext") else "") for l in ls)
    def concl():
        c = spec.get("conclusion")
        return '<section id="ket-luan" style="border-top:4px solid var(--a);padding-top:18px"><h2 style="font-size:clamp(24px,3vw,34px);margin-bottom:8px">Tóm lại</h2><p style="font-size:18px">%s</p></section>' % c if c else ""
    parts = {"h": hero(), "q": quick(), "s": "\n".join(sec(i, s) for i, s in enumerate(secs)), "f": faqsec(), "c": ctasec(), "l": linksec()}
    body = "\n\n".join(parts[ch] for ch in spec.get("thu_tu", P["order"]) if ch in parts) + "\n\n" + concl()
    lead = lead_html(spec)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq]}
    page = lead + css + '\n<div class="%s">\n%s\n</div>' % (pid, body)
    if faq: page += '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    if spec.get("hero_h1"): page = page.replace("<h2", "<h1", 1).replace("</h2>", "</h1>", 1) if False else page
    assert page.count("<div") == page.count("</div>"), (page.count("<div"), page.count("</div>"))
    return page

def vet_nghiem(spec, page, name):
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>|<!--.*?-->", "", page, flags=re.S); plain = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", txt))).strip().lower()
    kw = spec["keyword"].lower(); return "%s [%s]: %d ký tự HTML | %d từ | từ khóa %d lần | ảnh có alt %d" % (os.path.basename(name), name, len(page), len(plain.split()), plain.count(kw), len(re.findall(r'<img[^>]+alt="[^"]+"', page)))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--bo-cuc", choices=list(PRESETS)); ap.add_argument("--out", default="."); a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8")); bc = a.bo_cuc or spec.get("bo_cuc", "tap-chi")
    page = render(spec, bc); base = os.path.splitext(os.path.basename(a.spec))[0] + "-" + bc
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, base + ".html"), "w", encoding="utf-8").write(page)
    open(os.path.join(a.out, base + ".wp-blocks.txt"), "w", encoding="utf-8").write("<!-- wp:html -->\n" + page.strip() + "\n<!-- /wp:html -->\n\n<!-- wp:shortcode -->\n[no_toc]\n<!-- /wp:shortcode -->\n")
    print(vet_nghiem(spec, page, bc))
