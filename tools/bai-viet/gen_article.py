#!/usr/bin/env python3
"""Sinh bài viết HTML (1 khối cho WordPress) từ tệp JSON, với nhiều khuôn mẫu giao diện khác nhau.
Dùng: python3 gen_article.py mau/hkd.json [--template cam-nang|hoi-dap|so-sanh|quy-trinh] [--out thư_mục]
"""
import re, json, os, sys, base64, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "base-style.html")  # CSS nền + khung (lấy từ trang bảng giá)
B = open(BASE, encoding="utf-8").read()
head = B[:B.index("<style>")]
css = B[B.index("<style>"):B.index("</style>") + 8]
wrapper = B[B.index('<div class="hp4"'):].strip()

ICONS = {
 "store": '<path d="M3 9l1.5-5h15L21 9"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8"/><path d="M10 20v-5h4v5"/>',
 "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
 "coin": '<line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
 "tag": '<path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/>',
 "percent": '<line x1="19" y1="5" x2="5" y2="19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
 "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "edit": '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 "send": '<line x1="22" y1="2" x2="11" y2="13"/><path d="M22 2l-7 20-4-9-9-4z"/>',
 "check": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="M22 4 12 14.01l-3-3"/>',
 "alert": '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><path d="M12 9v4M12 17h.01"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "bank": '<path d="M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M12 3 3 8h18z"/>',
}
def svg(n, s=26): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (s, s, ICONS.get(n, ICONS["check"]))

# ---- 4 khuôn mẫu: màu, bo góc, kiểu đầu trang, kiểu tiêu đề mục, kiểu thẻ
THEMES = {
 "cam-nang": dict(bg="#F4F1EA", ink="#0B1F44", mute="#55627A", body="#3B4760", dark="#0B1F44", accent="#F5A400", accent_txt="#1A1200", tint="#FFF3D1", tint_bd="#F0D58C", tint_ico="#B45F00", line="#E3DDCF", link="#1D4ED8", radius=26, hero="split", title="eyebrow", card="icon"),
 "hoi-dap": dict(bg="#EFF7F3", ink="#0F2E26", mute="#476A5E", body="#2E4A40", dark="#0F3D32", accent="#34D399", accent_txt="#06281F", tint="#DDF4E8", tint_bd="#A9DEC0", tint_ico="#0F7A5A", line="#CFE5DA", link="#0F7A5A", radius=14, hero="question", title="numeral", card="rail"),
 "so-sanh": dict(bg="#FFFFFF", ink="#111827", mute="#4B5563", body="#374151", dark="#111827", accent="#EA580C", accent_txt="#FFFFFF", tint="#FFF1E6", tint_bd="#FDC9A3", tint_ico="#C2410C", line="#111827", link="#C2410C", radius=6, hero="banner", title="bar", card="outline"),
 "quy-trinh": dict(bg="#F6F2FB", ink="#2A1250", mute="#5E4B80", body="#43336A", dark="#2E1065", accent="#F472B6", accent_txt="#3B0A24", tint="#EFE4FB", tint_bd="#D2B9F3", tint_ico="#7C3AED", line="#DCCDF2", link="#7C3AED", radius=20, hero="steps", title="step", card="top"),
}
def ill(kind, T):
    a, d, t = T["accent"], T["dark"], T["tint"]
    if kind == "store":
        body = '<rect x="40" y="96" width="230" height="140" rx="10" fill="#fff"/><path d="M30 96 L52 52 H258 L280 96 Z" fill="%s"/><rect x="164" y="122" width="82" height="114" rx="6" fill="%s"/><rect x="64" y="122" width="82" height="62" rx="6" fill="%s"/><rect x="300" y="70" width="190" height="150" rx="14" fill="#fff"/><rect x="318" y="88" width="90" height="10" rx="5" fill="%s"/><rect x="318" y="112" width="140" height="7" rx="3.5" fill="#C9D3E6"/><rect x="318" y="128" width="120" height="7" rx="3.5" fill="#C9D3E6"/><rect x="318" y="168" width="154" height="34" rx="10" fill="%s"/><circle cx="478" cy="76" r="22" fill="%s"/><path d="M468 76l7 7 13-15" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round"/>' % (a, d, t, d, t, a)
    elif kind == "calendar":
        body = '<rect x="90" y="50" width="340" height="200" rx="20" fill="#fff"/><rect x="90" y="50" width="340" height="52" rx="20" fill="%s"/>' % a + "".join('<rect x="%d" y="%d" width="38" height="30" rx="8" fill="%s"/>' % (116 + (i % 6) * 52, 124 + (i // 6) * 42, t if i != 8 else a) for i in range(18)) + '<circle cx="410" cy="60" r="20" fill="%s"/>' % d
    elif kind == "office":
        body = (f'<circle cx="400" cy="90" r="110" fill="{t}"/>'
                f'<rect x="40" y="226" width="440" height="16" rx="8" fill="{d}"/><rect x="70" y="242" width="12" height="40" rx="4" fill="{d}" opacity=".6"/><rect x="438" y="242" width="12" height="40" rx="4" fill="{d}" opacity=".6"/>'
                f'<rect x="148" y="52" width="210" height="140" rx="14" fill="#fff" stroke="{d}" stroke-width="4"/><rect x="164" y="68" width="178" height="108" rx="8" fill="{t}"/>'
                + "".join(f'<rect x="{182+i*36}" y="{160-h}" width="22" height="{h}" rx="5" fill="{a if i==4 else d}" opacity="{1 if i==4 else .7}"/>' for i, h in enumerate([28, 46, 38, 62, 84]))
                + f'<rect x="236" y="192" width="22" height="22" fill="{d}" opacity=".7"/><rect x="214" y="212" width="66" height="14" rx="7" fill="{d}"/>'
                f'<circle cx="352" cy="62" r="24" fill="{a}"/><path d="M341 62l8 8 14-16" fill="none" stroke="{d}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<rect x="372" y="138" width="78" height="88" rx="12" fill="{d}"/><rect x="384" y="150" width="54" height="20" rx="5" fill="{a}"/>'
                + "".join(f'<circle cx="{392+c*20}" cy="{188+r*16}" r="5" fill="#fff" opacity=".85"/>' for r in range(2) for c in range(3))
                + f'<rect x="56" y="156" width="74" height="70" rx="8" fill="#fff" stroke="{d}" stroke-width="3"/><rect x="68" y="172" width="44" height="8" rx="4" fill="{d}" opacity=".25"/><rect x="68" y="190" width="34" height="8" rx="4" fill="{a}"/><rect x="68" y="206" width="44" height="8" rx="4" fill="{d}" opacity=".25"/>'
                f'<path d="M462 226h30l-4 -26h-22z" fill="{a}"/><path d="M477 200c-14-8-18-26-10-38 8 14 12 20 10 38zM477 200c10-6 16-22 8-34-6 12-8 20-8 34z" fill="{d}" opacity=".75"/>')
    elif kind == "calc":
        body = (f'<circle cx="260" cy="150" r="120" fill="{t}"/>'
                f'<path d="M150 40h160v196l-16-12-16 12-16-12-16 12-16-12-16 12-16-12-16 12z" fill="#fff" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>'
                + "".join(f'<rect x="172" y="{66+i*30}" width="{96-(i%2)*30}" height="10" rx="5" fill="{d}" opacity=".22"/><rect x="278" y="{66+i*30}" width="16" height="10" rx="5" fill="{d}" opacity=".5"/>' for i in range(5))
                + f'<rect x="172" y="212" width="122" height="0" fill="{d}"/>'
                f'<ellipse cx="370" cy="214" rx="46" ry="14" fill="{a}"/><rect x="324" y="190" width="92" height="24" fill="{a}"/><ellipse cx="370" cy="190" rx="46" ry="14" fill="{a}" opacity=".85"/>'
                f'<ellipse cx="370" cy="166" rx="46" ry="14" fill="{a}"/><rect x="324" y="166" width="92" height="24" fill="{a}" opacity=".9"/><ellipse cx="370" cy="166" rx="46" ry="14" fill="#fff" opacity=".35"/>'
                f'<circle cx="370" cy="108" r="30" fill="{d}"/><text x="370" y="120" text-anchor="middle" font-size="34" font-weight="700" fill="#fff" font-family="Be Vietnam Pro,Arial,sans-serif">đ</text>')
    elif kind == "tax":
        body = (f'<circle cx="260" cy="150" r="124" fill="{t}"/>'
                f'<path d="M150 112l110-58 110 58z" fill="{d}"/><rect x="150" y="112" width="220" height="12" fill="{d}" opacity=".85"/>'
                + "".join(f'<rect x="{170+i*50}" y="128" width="26" height="76" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>' for i in range(4))
                + f'<rect x="136" y="206" width="248" height="18" rx="6" fill="{d}"/><rect x="122" y="224" width="276" height="14" rx="6" fill="{d}" opacity=".7"/>'
                f'<circle cx="260" cy="88" r="12" fill="{a}"/>'
                f'<rect x="380" y="150" width="86" height="104" rx="10" fill="#fff" stroke="{d}" stroke-width="3"/><rect x="394" y="166" width="58" height="8" rx="4" fill="{d}" opacity=".25"/><rect x="394" y="184" width="40" height="8" rx="4" fill="{d}" opacity=".25"/>'
                f'<circle cx="436" cy="226" r="22" fill="{a}"/><path d="M426 226l7 7 13-14" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "secure":
        body = (f'<circle cx="260" cy="150" r="124" fill="{t}"/>'
                f'<path d="M260 36l92 34v76c0 58-40 92-92 114-52-22-92-56-92-114V70z" fill="{d}"/>'
                f'<path d="M260 58l72 26v62c0 46-30 74-72 92-42-18-72-46-72-92V84z" fill="#fff" opacity=".12"/>'
                f'<rect x="224" y="124" width="72" height="62" rx="12" fill="{a}"/><path d="M238 124v-16a22 22 0 0 1 44 0v16" fill="none" stroke="{a}" stroke-width="10"/><circle cx="260" cy="152" r="8" fill="{d}"/><rect x="257" y="156" width="6" height="18" rx="3" fill="{d}"/>'
                f'<rect x="64" y="170" width="70" height="86" rx="8" fill="#fff" stroke="{d}" stroke-width="3"/><rect x="76" y="186" width="46" height="8" rx="4" fill="{d}" opacity=".25"/><rect x="76" y="204" width="34" height="8" rx="4" fill="{d}" opacity=".25"/>'
                f'<circle cx="440" cy="84" r="26" fill="{a}"/><path d="M429 84l8 8 15-17" fill="none" stroke="{d}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "global":
        body = (f'<circle cx="260" cy="150" r="124" fill="{t}"/>'
                f'<circle cx="260" cy="150" r="96" fill="#fff" stroke="{d}" stroke-width="4"/>'
                f'<ellipse cx="260" cy="150" rx="40" ry="96" fill="none" stroke="{d}" stroke-width="3" opacity=".55"/>'
                f'<path d="M164 150h192M178 106h164M178 194h164" stroke="{d}" stroke-width="3" opacity=".45" fill="none"/>'
                f'<path d="M260 54v192" stroke="{d}" stroke-width="3" opacity=".45"/>'
                f'<rect x="372" y="120" width="70" height="116" rx="8" fill="{d}"/>'
                + "".join(f'<rect x="{384+c*22}" y="{134+r*22}" width="12" height="12" rx="2" fill="{a if (r+c)%3==0 else "#fff"}" opacity=".9"/>' for r in range(4) for c in range(3))
                + f'<path d="M96 214c40-70 110-96 176-84" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/><path d="M262 108l22 22-30 8z" fill="{a}"/>'
                f'<circle cx="96" cy="214" r="14" fill="{a}"/><circle cx="96" cy="214" r="6" fill="#fff"/>')
    elif kind == "invoice":
        body = (f'<rect x="150" y="70" width="230" height="170" rx="14" fill="{t}"/>'
                f'<rect x="130" y="52" width="230" height="170" rx="14" fill="#fff" stroke="{d}" stroke-width="3"/>'
                + "".join(f'<rect x="156" y="{86+i*30}" width="{150-(i%2)*40}" height="12" rx="6" fill="{d}" opacity=".18"/>' for i in range(4))
                + f'<circle cx="352" cy="196" r="46" fill="{a}"/><path d="M332 196l14 14 28-30" fill="none" stroke="{d}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                + f'<rect x="70" y="150" width="78" height="14" rx="7" fill="{a}"/><rect x="70" y="176" width="52" height="14" rx="7" fill="{d}" opacity=".25"/>')
    elif kind == "team":
        body = (f'<rect x="60" y="190" width="400" height="22" rx="11" fill="{t}"/>'
                f'<circle cx="190" cy="104" r="36" fill="{d}"/><path d="M120 206c0-44 31-72 70-72s70 28 70 72z" fill="{d}"/>'
                f'<circle cx="330" cy="116" r="32" fill="{a}"/><path d="M268 206c0-40 28-64 62-64s62 24 62 64z" fill="{a}"/>'
                f'<rect x="212" y="40" width="100" height="62" rx="12" fill="#fff" stroke="{d}" stroke-width="3"/><path d="M236 72l16 16 28-32" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "report":
        body = (f'<rect x="80" y="44" width="360" height="212" rx="20" fill="#fff" stroke="{d}" stroke-width="3"/>'
                + "".join(f'<rect x="{118+i*62}" y="{208-h}" width="40" height="{h}" rx="8" fill="{a if i==3 else d}" opacity="{1 if i==3 else .75}"/>' for i, h in enumerate([50, 80, 112, 146]))
                + f'<rect x="118" y="70" width="120" height="12" rx="6" fill="{d}" opacity=".2"/><rect x="118" y="92" width="80" height="12" rx="6" fill="{d}" opacity=".2"/>'
                + f'<circle cx="396" cy="84" r="24" fill="{a}"/><path d="M386 84l8 8 14-16" fill="none" stroke="{d}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    else:  # question / steps
        body = '<circle cx="260" cy="140" r="96" fill="%s"/><circle cx="260" cy="140" r="64" fill="#fff"/><text x="260" y="168" text-anchor="middle" font-size="86" font-weight="700" fill="%s" font-family="Be Vietnam Pro,Arial,sans-serif">?</text><circle cx="120" cy="80" r="18" fill="%s"/><circle cx="410" cy="210" r="24" fill="%s"/><rect x="60" y="190" width="70" height="14" rx="7" fill="%s"/>' % (a, d, t, t, t)
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 300"><rect width="520" height="300" rx="24" fill="none"/>%s</svg>' % body
    return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
def photo(p, R, hero=False):
    return '<img src="%s" alt="%s" width="%d" height="%d" %sstyle="display:block;width:100%%;height:auto;border-radius:%dpx">' % (p["src"], p["alt"], p["w"], p["h"], 'fetchpriority="high" decoding="async" ' if hero else 'loading="lazy" decoding="async" ', max(R - 8, 8))
def img(kind, T, alt): return '<img src="%s" alt="%s" width="520" height="300" style="display:block;width:100%%;height:auto;border-radius:%dpx">' % (ill(kind, T), alt, T["radius"])

def build(spec, tname=None):
    T = THEMES[tname or spec.get("template", "cam-nang")]
    R = T["radius"]; kw = spec["keyword"]
    MT = "margin-top:clamp(44px,6.5vw,84px)"
    def h2(t, size="clamp(26px,3.2vw,40px)"): return '<h2 style="margin:0 0 10px;font-size:%s;line-height:1.15;letter-spacing:-.025em;font-weight:700;color:%s">%s</h2>' % (size, T["ink"], t)
    def title(i, eb, t):
        ts = T["title"]
        if ts == "eyebrow": return '<p style="margin:0 0 10px;font-size:17px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:%s">%s</p>%s' % (T["link"], eb, h2(t))
        if ts == "numeral": return '<div style="display:flex;gap:16px;align-items:flex-end;margin:0 0 10px"><span style="font-size:clamp(54px,7vw,84px);line-height:.85;font-weight:700;color:%s;letter-spacing:-.04em">%02d</span><div>%s%s</div></div>' % (T["accent"], i + 1, '<p style="margin:0 0 4px;font-size:15px;font-weight:700;color:%s;text-transform:uppercase;letter-spacing:.1em">%s</p>' % (T["tint_ico"], eb), h2(t, "clamp(24px,2.8vw,34px)"))
        if ts == "bar": return '<div style="border-top:6px solid %s;padding-top:16px;margin:0 0 10px"><p style="margin:0 0 6px;font-size:14px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:%s">%s</p>%s</div>' % (T["ink"], T["accent"], eb, h2(t, "clamp(26px,3.4vw,42px)"))
        return '<div style="display:inline-flex;align-items:center;gap:10px;background:%s;color:%s;border-radius:999px;padding:6px 16px 6px 8px;margin:0 0 12px"><span style="width:30px;height:30px;border-radius:50%%;background:%s;color:%s;font-weight:700;display:flex;align-items:center;justify-content:center">%d</span><b style="font-size:14.5px;letter-spacing:.06em;text-transform:uppercase">%s</b></div>%s' % (T["dark"], "#fff", T["accent"], T["accent_txt"], i + 1, eb, h2(t))
    def sec(i, s, inner):
        sub = ('<p style="margin:0 0 24px;max-width:44em;color:%s">%s</p>' % (T["mute"], s["intro"])) if s.get("intro") else ""
        return '<section id="%s" style="%s">%s%s%s</section>' % (s.get("id", "muc-%d" % (i + 1)), MT, title(i, s.get("eyebrow", ""), s["title"]), sub, inner)
    def card(it):
        ico = '<div style="width:52px;height:52px;border-radius:%dpx;background:%s;color:%s;display:flex;align-items:center;justify-content:center;margin:0 0 12px">%s</div>' % (max(R - 8, 6), T["tint"], T["tint_ico"], svg(it.get("icon", "check")))
        extra = ('<p style="margin:10px 0 0;padding:9px 13px;background:%s;border-radius:%dpx;font-size:14.5px;color:%s"><b>%s</b> %s</p>' % (T["tint"], max(R - 10, 4), T["body"], it["note"][0], it["note"][1])) if it.get("note") else ""
        ct = "<h3 style=\"margin:0 0 6px;font-size:20px;line-height:1.3;font-weight:700;color:%s\">%s</h3><p style=\"margin:0;color:%s\">%s</p>%s" % (T["ink"], it["title"], T["body"], it["text"], extra)
        st = T["card"]
        if st == "icon": return '<li class="h4-lift h4-rise" style="background:#fff;border:1px solid %s;border-radius:%dpx;padding:26px">%s%s</li>' % (T["line"], R, ico, ct)
        if st == "rail": return '<li class="h4-lift h4-rise" style="background:#fff;border:1px solid %s;border-left:6px solid %s;border-radius:%dpx;padding:22px 24px">%s</li>' % (T["line"], T["accent"], R, ct)
        if st == "outline": return '<li class="h4-lift h4-rise" style="background:#fff;border:2px solid %s;border-radius:%dpx;padding:22px 24px;box-shadow:6px 6px 0 %s">%s</li>' % (T["ink"], R, T["accent"], ct)
        return '<li class="h4-lift h4-rise" style="background:#fff;border:1px solid %s;border-top:6px solid %s;border-radius:%dpx;padding:24px">%s%s</li>' % (T["line"], T["accent"], R, ico, ct)
    def blk(b):
        ty = b["type"]
        if ty == "cards": return '<ul style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(%dpx,100%%),1fr));gap:16px">%s</ul>' % (b.get("min", 250), "".join(card(x) for x in b["items"]))
        if ty == "callout":
            c = {"warn": ("#FFF3D1", "#F0D58C", "#3B3000"), "ok": ("#E8F7EC", "#B8E0C3", "#0F3D1E"), "info": (T["tint"], T["tint_bd"], T["dark"])}[b.get("kind", "info")]
            return '<div style="margin-top:18px;background:%s;border:1px solid %s;border-radius:%dpx;padding:16px 22px;color:%s"><b>%s</b> %s</div>' % (c[0], c[1], max(R - 4, 6), c[2], b["title"], b["text"])
        if ty == "table":
            th = "".join("<th>%s</th>" % h for h in b["head"]); tr = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in b["rows"])
            return '<div style="overflow-x:auto;margin-top:6px"><table style="width:100%%;border-collapse:separate;border-spacing:0;background:#fff;border:%s solid %s;border-radius:%dpx;overflow:hidden;font-size:16px" class="h4-gt"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % ("2px" if T["card"] == "outline" else "1px", T["line"], R, th, tr)
        if ty == "steps":
            items = b["items"]
            lis = "".join('<li class="h4-rise" style="display:flex;gap:18px;align-items:flex-start;padding:0 0 22px"><div style="flex:0 0 auto;display:flex;flex-direction:column;align-items:center"><span style="width:54px;height:54px;border-radius:%s;background:%s;color:%s;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20px">%s</span>%s</div><div style="padding-top:4px"><b style="display:block;font-size:19px;color:%s;margin-bottom:3px">%s</b><span style="color:%s">%s</span></div></li>' % ("50%" if R > 10 else "10px", T["accent"] if i == len(items) - 1 else T["dark"], T["accent_txt"] if i == len(items) - 1 else "#fff", svg(x.get("icon", "check"), 26) if x.get("icon") else i + 1, ('<span style="flex:1;width:3px;min-height:26px;margin-top:6px;background:repeating-linear-gradient(180deg,%s 0 6px,transparent 6px 12px)"></span>' % T["tint_bd"]) if i < len(items) - 1 else "", T["ink"], x["title"], T["body"], x["text"]) for i, x in enumerate(items))
            return '<ol style="list-style:none;margin:0;padding:0">%s</ol>' % lis
        if ty == "checklist": return '<ul style="list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%%),1fr));gap:12px">%s</ul>' % "".join('<li style="display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid %s;border-radius:%dpx;padding:13px 16px"><span style="flex:0 0 auto;color:#16A34A;margin-top:2px">%s</span><span style="color:%s;font-weight:600">%s</span></li>' % (T["line"], max(R - 8, 6), svg("check", 22), T["ink"], t) for t in b["items"])
        if ty == "two":
            L, Rr = b["left"], b["right"]
            li = lambda xs, c: "".join("<li>%s</li>" % x for x in xs)
            return '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%%),1fr));gap:16px"><div style="background:#fff;border:1px solid %s;border-radius:%dpx;padding:24px"><h3 style="margin:0 0 10px;font-size:20px;color:%s">%s</h3><ul style="margin:0;padding-left:20px;color:%s;line-height:1.7">%s</ul></div><div style="background:%s;border-radius:%dpx;padding:24px"><h3 style="margin:0 0 10px;font-size:20px;color:%s">%s</h3><ul style="margin:0;padding-left:20px;color:#EDEAF7;line-height:1.7">%s</ul></div></div>' % (T["line"], R, T["ink"], L["title"], T["body"], li(L["items"], 0), T["dark"], R, T["accent"], Rr["title"], li(Rr["items"], 0))
        if ty == "stats": return '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-top:6px">%s</div>' % "".join('<div style="background:%s;color:#fff;border-radius:%dpx;padding:20px"><div style="font-size:clamp(28px,3.4vw,42px);font-weight:700;color:%s;line-height:1.1">%s</div><div style="margin-top:6px;font-size:15px;color:#E6E9F5">%s</div></div>' % (T["dark"], R, T["accent"], x["big"], x["small"]) for x in b["items"])
        if ty == "split":
            rev = "flex-direction:row-reverse;" if b.get("side") == "right" else ""
            lis = "".join('<li style="display:flex;gap:10px;align-items:flex-start;margin:0 0 10px"><span style="flex:0 0 auto;color:%s;margin-top:2px">%s</span><span>%s</span></li>' % (T["tint_ico"], svg("check", 22), x) for x in b.get("items", []))
            txt = ('<h3 style="margin:0 0 8px;font-size:clamp(22px,2.4vw,28px);line-height:1.25;font-weight:700;color:%s">%s</h3>' % (T["ink"], b["title"]) if b.get("title") else "") + ('<p style="margin:0 0 14px;color:%s">%s</p>' % (T["body"], b["text"]) if b.get("text") else "") + ('<ul style="list-style:none;margin:0;padding:0;color:%s">%s</ul>' % (T["body"], lis) if lis else "")
            return '<div style="display:flex;flex-wrap:wrap;%sgap:22px 40px;align-items:center;margin-top:22px"><div style="flex:1 1 300px;min-width:0;background:%s;border-radius:%dpx;padding:16px">%s</div><div style="flex:1 1 300px;min-width:0">%s</div></div>' % (rev, T["tint"], R, photo(b["photo"], R) if b.get("photo") else img(b["kind"], T, b["alt"]), txt)
        if ty == "figure": return '<figure style="margin:20px 0 0;max-width:560px">%s<figcaption style="margin-top:8px;font-size:14.5px;color:%s">%s</figcaption></figure>' % (img(b["kind"], T, b["alt"]), T["mute"], b.get("caption", ""))
        if ty == "text": return '<div style="color:%s;max-width:46em">%s</div>' % (T["body"], b["html"])
        return ""
    tel = '<a class="h4-btn h4-btn-amber" href="tel:0986883137" style="background:%s;color:%s">Gọi 098.688.3137</a>' % (T["accent"], T["accent_txt"])
    zalo = '<a class="h4-btn h4-btn-ghost" href="https://zalo.me/0986883137" target="_blank" rel="noopener">Nhắn Zalo</a>'
    chips = "".join('<span style="background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);color:#fff;border-radius:999px;padding:7px 16px;font-size:14.5px;font-weight:600">%s</span>' % c for c in spec.get("chips", []))
    alt = spec.get("image_alt", "%s: minh họa" % kw)
    hero_kind = spec.get("illustration", "store")
    heroimg = photo(spec["hero_image"], R, True) if spec.get("hero_image") else img(hero_kind, T, alt)
    hs = T["hero"]
    kick = '<p style="margin:0 0 12px;font-size:15px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:%s">%s</p>' % (T["accent"], spec.get("kicker", ""))
    if hs == "split":
        hero = '<section style="position:relative;overflow:hidden;border-radius:32px;background:%s;color:#fff;display:flex;flex-wrap:wrap;gap:28px 40px;align-items:center;padding:clamp(26px,4.5vw,54px)"><div class="h4-ring" style="right:-160px;top:-200px;width:560px;height:560px"></div><div style="position:relative;flex:1 1 400px;min-width:0">%s<h2 style="margin:0 0 14px;font-size:clamp(30px,4.4vw,52px);line-height:1.12;letter-spacing:-.03em;font-weight:700;color:#fff">%s</h2><p style="margin:0 0 20px;max-width:34em;font-size:18px;color:#D3DDEF">%s</p><div style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:22px">%s</div><div style="display:flex;flex-wrap:wrap;gap:12px">%s%s</div></div><div style="position:relative;flex:1 1 340px;min-width:0;background:rgba(255,255,255,.06);border-radius:26px;padding:14px;border:1px solid rgba(255,255,255,.12)">%s</div></section>' % (T["dark"], kick, spec["title"], spec["summary"], chips, tel, zalo, heroimg)
    elif hs == "question":
        hero = '<section style="position:relative;overflow:hidden;border-radius:%dpx;background:%s;color:#fff;text-align:center;padding:clamp(30px,5vw,64px) clamp(20px,4vw,56px)"><div style="max-width:760px;margin:0 auto">%s<h2 style="margin:0 0 16px;font-size:clamp(30px,4.6vw,56px);line-height:1.1;letter-spacing:-.03em;font-weight:700;color:#fff">%s</h2><p style="margin:0 auto 22px;max-width:36em;font-size:18px;color:#CDE9DD">%s</p><div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:26px">%s</div><div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center">%s%s</div></div></section>' % (R + 10, T["dark"], kick, spec["title"], spec["summary"], chips, tel, zalo)
    elif hs == "banner":
        st = "".join('<div style="flex:1 1 150px;border-left:4px solid %s;padding:4px 0 4px 14px"><div style="font-size:clamp(26px,3.4vw,40px);font-weight:700;color:%s;line-height:1">%s</div><div style="font-size:14.5px;color:#4B5563;margin-top:4px">%s</div></div>' % (T["accent"], T["ink"], x["big"], x["small"]) for x in spec.get("hero_stats", []))
        hero = '<section style="border:3px solid %s;border-radius:%dpx;padding:clamp(24px,4vw,48px);background:#fff;box-shadow:10px 10px 0 %s"><p style="margin:0 0 10px;font-size:15px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:%s">%s</p><h2 style="margin:0 0 14px;font-size:clamp(32px,5vw,60px);line-height:1.05;letter-spacing:-.035em;font-weight:700;color:%s;max-width:16em">%s</h2><p style="margin:0 0 22px;max-width:40em;font-size:18px;color:%s">%s</p><div style="display:flex;flex-wrap:wrap;gap:20px 28px;margin:0 0 24px">%s</div><div style="display:flex;flex-wrap:wrap;gap:12px">%s%s</div></section>'.replace('<a class="h4-btn h4-btn-ghost"', '<a class="h4-btn h4-btn-ghost"') % (T["ink"], R, T["accent"], T["accent"], spec.get("kicker", ""), T["ink"], spec["title"], T["mute"], spec["summary"], st, tel, '<a class="h4-btn" href="https://zalo.me/0986883137" target="_blank" rel="noopener" style="border:2px solid %s;color:%s;background:#fff">Nhắn Zalo</a>' % (T["ink"], T["ink"]))
    else:
        steps_top = "".join('<div style="display:flex;align-items:center;gap:8px"><span style="width:34px;height:34px;border-radius:50%%;background:%s;color:%s;font-weight:700;display:flex;align-items:center;justify-content:center">%d</span><span style="color:#fff;font-weight:600;font-size:15.5px">%s</span></div>' % (T["accent"], T["accent_txt"], i + 1, s) for i, s in enumerate(spec.get("hero_steps", [])))
        hero = '<section style="position:relative;overflow:hidden;border-radius:%dpx;background:linear-gradient(135deg,%s,#4C1D95);color:#fff;padding:clamp(28px,4.5vw,56px)">%s<h2 style="margin:0 0 14px;font-size:clamp(30px,4.4vw,52px);line-height:1.1;letter-spacing:-.03em;font-weight:700;color:#fff;max-width:18em">%s</h2><p style="margin:0 0 22px;max-width:38em;font-size:18px;color:#E5D9FA">%s</p><div style="display:flex;flex-wrap:wrap;gap:14px 26px;margin:0 0 26px;padding:16px 20px;background:rgba(255,255,255,.1);border-radius:%dpx">%s</div><div style="display:flex;flex-wrap:wrap;gap:12px">%s%s</div></section>' % (R + 8, T["dark"], kick, spec["title"], spec["summary"], R, steps_top, tel, zalo)
    lead = '<p style="max-width:1180px;margin:0 auto 14px;padding:0 24px;font-family:Be Vietnam Pro,Segoe UI,Roboto,Arial,sans-serif;font-size:18px;font-weight:600;line-height:1.5;color:%s">%s</p>\n' % (T["ink"], spec["lead"])
    qa = "".join('<div style="display:flex;gap:14px;align-items:flex-start;padding:15px 0;border-top:1px solid %s"><span style="flex:0 0 auto;width:32px;height:32px;border-radius:%s;background:%s;color:%s;font-weight:700;display:flex;align-items:center;justify-content:center">%d</span><div><b style="display:block;color:%s;font-size:18px;line-height:1.3;margin-bottom:3px">%s</b><span style="color:%s">%s</span></div></div>' % (T["line"], "50%" if R > 10 else "8px", T["dark"], "#fff", i + 1, T["ink"], q["q"], T["body"], q["a"]) for i, q in enumerate(spec.get("quick", [])))
    quick = ('<section id="tra-loi-nhanh" style="margin-top:22px;background:#fff;border:%s solid %s;border-radius:%dpx;padding:clamp(20px,3vw,34px)"><p style="margin:0 0 6px;font-size:16px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:%s">Trả lời nhanh</p><h2 style="margin:0 0 6px;font-size:clamp(24px,2.8vw,34px);line-height:1.2;font-weight:700;color:%s">%s</h2>%s<p style="margin:10px 0 0;font-size:14.5px;color:%s">%s</p></section>') % ("2px" if T["card"] == "outline" else "1px", T["line"], R + 2, T["link"], T["ink"], spec.get("quick_title", "Trả lời nhanh"), qa, T["mute"], spec.get("note", "")) if spec.get("quick") else ""
    body = ""
    for i, s in enumerate(spec["sections"]):
        body += sec(i, s, "".join(blk(b) for b in s["blocks"])) + "\n\n"
    cta = spec["cta"]
    zalo = '<a class="h4-btn" href="https://zalo.me/0986883137" target="_blank" rel="noopener" style="background:#0068FF;color:#fff;border:2px solid #0068FF">Nhắn Zalo</a>'
    ctasec = '<section style="%s;border-radius:%dpx;background:%s;border:1px solid %s;padding:clamp(22px,3vw,36px);display:flex;flex-wrap:wrap;gap:18px 32px;align-items:center"><div style="flex:1 1 320px;min-width:0"><h2 style="margin:0 0 6px;font-size:clamp(22px,2.6vw,30px);color:%s;font-weight:700">%s</h2><p style="margin:0;color:%s">%s</p></div><div style="flex:0 1 auto;display:flex;flex-wrap:wrap;gap:12px">%s%s</div></section>' % (MT, R + 2, T["tint"], T["tint_bd"], T["ink"], cta["title"], T["body"], cta["text"], tel, zalo)
    links = spec.get("links", [])
    linksec = ('<section id="lien-ket" style="%s">%s<ul style="list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px">%s</ul></section>' % (MT, title(len(spec["sections"]), "Tìm hiểu thêm", "Liên kết hữu ích"), "".join('<li><a href="%s"%s style="display:block;background:#fff;border:1px solid %s;border-radius:%dpx;padding:10px 16px;font-weight:600;color:%s;text-decoration:none">%s%s</a></li>' % (l["href"], ' target="_blank" rel="noopener"' if l.get("ext") else "", T["line"], max(R - 6, 6), T["link"], l["text"], " ↗" if l.get("ext") else "") for l in links))) if links else ""
    faq = spec.get("faq", [])
    det = "\n".join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open=""' if i == 0 else "", f["q"], f["a"]) for i, f in enumerate(faq))
    faqsec = ('<section id="hoi-dap" style="%s">%s<div class="h4-faq" style="width:100%%">%s</div></section>' % (MT, title(len(spec["sections"]), "Hỏi đáp", "Câu hỏi thường gặp"), det)) if faq else ""
    concl = '<section id="ket-luan" style="%s;background:%s;color:#fff;border-radius:%dpx;padding:clamp(24px,3.5vw,40px)"><h2 style="margin:0 0 10px;font-size:clamp(24px,3vw,34px);color:#fff">Tóm lại</h2><p style="margin:0;font-size:18px;color:#E8ECF6">%s</p></section>' % (MT, T["dark"], R + 2, spec["conclusion"]) if spec.get("conclusion") else ""
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq]}
    extra = css.replace("</style>", ".hp4 h1,.hp4 h2,.hp4 h3,.hp4 h4,.hp4 b,.hp4 .h4-btn{font-family:'Be Vietnam Pro','Segoe UI',Roboto,Arial,sans-serif!important}.hp4 h1,.hp4 h2,.hp4 h3,.hp4 h4{font-weight:700!important}.hp4 .h4-sticky{display:none}@media(max-width:640px){.hp4 .h4-sticky{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:2147483647;gap:8px;padding:8px 88px calc(10px + env(safe-area-inset-bottom)) 60px;background:none;pointer-events:none}.hp4 .h4-sticky .h4-btn{pointer-events:auto;flex:1 1 0;min-height:46px;padding:0 10px;font-size:15px;justify-content:center;text-align:center;box-shadow:0 6px 18px rgba(11,31,68,.32)}.hp4{padding-bottom:72px}}.hp4 .h4-gt th{padding:14px 16px;text-align:left;background:%s;color:#fff;font-weight:700}.hp4 .h4-gt td{padding:14px 16px;text-align:left;vertical-align:top;border-top:1px solid %s}.hp4 .h4-gt td:first-child{font-weight:700;color:%s}@media(max-width:640px){.hp4 .h4-gt th,.hp4 .h4-gt td{padding:11px;font-size:14.5px}}</style>" % (T["dark"], T["line"], T["ink"]))
    wrap = re.sub(r"background:#F4F1EA", "background:" + T["bg"], wrapper.split("<section", 1)[0] if "<section" in wrapper else wrapper, count=1)
    figure = '' if hs == "split" else '<figure style="max-width:520px;margin:22px auto 0"><div style="background:%s;border-radius:%dpx;padding:12px">%s</div></figure>' % (T["tint"], R + 4, heroimg)
    if spec.get("hero_h1"):
        hero = hero.replace("<h2", "<h1", 1).replace("</h2>", "</h1>", 1)
    sticky = '<div class="h4-sticky"><a class="h4-btn h4-btn-amber" href="tel:0986883137" style="background:%s;color:%s">Gọi ngay</a><a class="h4-btn" href="https://zalo.me/0986883137" target="_blank" rel="noopener" style="background:#0068FF;color:#fff;border:2px solid #0068FF">Nhắn Zalo</a></div>' % (T["accent"], T["accent_txt"])
    page = lead + head + extra + "\n" + wrap + "\n" + hero + "\n" + figure + "\n\n" + quick + "\n\n" + body + ctasec + "\n\n" + linksec + "\n\n" + faqsec + "\n\n" + concl + "\n\n" + (sticky if spec.get("sticky", True) else "") + "\n\n</div>\n</div>"
    if faq: page += '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
    assert page.count("<div") == page.count("</div>"), (page.count("<div"), page.count("</div>"))
    return page

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--template"); ap.add_argument("--out", default=".")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    page = build(spec, a.template)
    name = os.path.splitext(os.path.basename(a.spec))[0] + ("-" + a.template if a.template else "")
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, name + ".html"), "w", encoding="utf-8").write(page)
    open(os.path.join(a.out, name + ".wp-blocks.txt"), "w", encoding="utf-8").write("<!-- wp:html -->\n" + page.strip() + "\n<!-- /wp:html -->\n\n<!-- wp:shortcode -->\n[no_toc]\n<!-- /wp:shortcode -->\n")
    import html as _h
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>|<!--.*?-->", "", page, flags=re.S)
    heads = " ".join(re.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", txt, re.S)).lower()
    plain = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", txt))).strip().lower()
    kw = spec["keyword"].lower(); words = len(plain.split())
    cnt = plain.count(kw); dens = cnt * len(kw.split()) / max(words, 1) * 100
    first = plain[:200].count(kw) > 0
    print("%s: %d ký tự HTML | %d từ | từ khóa %d lần (%.1f%%) | ở đầu bài: %s | trong tiêu đề mục: %s | liên kết ngoài: %d, nội bộ: %d | ảnh có alt: %d" % (name, len(page), words, cnt, dens, first, kw in heads, len(re.findall(r'href="https?://(?!dailythuehungphuc)[^"]+', page)), len(re.findall(r'href="https://dailythuehungphuc', page)), len(re.findall(r'<img[^>]+alt="[^"]+"', page))))
