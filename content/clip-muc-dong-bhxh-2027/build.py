#!/usr/bin/env python3
"""Dựng index.html (nền sổ kế toán/bảng tính sáng) từ độ dài các t*.wav. Chạy: python3 build.py"""
import json
TM=json.load(open("assets/timings.json"))["doan"]
LEAD=.28; OVER=.45; TAIL=.9          # hình xuất hiện sớm hơn tiếng LEAD giây; hai cảnh chồng nhau OVER giây
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
VS=[0.0]+[SP[i]-LEAD for i in range(1,7)]                      # thời điểm bắt đầu hình của từng cảnh
T=SP[-1]+LN[-1]+TAIL
dur=[(VS[i+1]+OVER if i<6 else T)-VS[i] for i in range(7)]; S=VS
G="#1f6b45"; INK="#17301f"; RED="#c0392b"; GOLD="#e3a008"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n:02d} / 07</div>{body}</section>'
def tag(t): return f'<div class="tag a{{n}}">{t}</div>'
sections=[]
# 1
sections.append(sc(1,f'''<div class="pad"><div class="tag r1">BẢNG MỨC ĐÓNG BHXH 2027</div>
<div class="h r1">Tổng mức đóng BHXH bắt buộc</div>
<table class="sheet r1"><tr><th>Thời điểm</th><th>Tổng tỷ lệ đóng</th></tr>
<tr><td>Tháng 01/2027</td><td class="num">32%</td></tr>
<tr class="hi"><td>Từ 01/02/2027</td><td class="num g">31,8%</td></tr></table>
<div class="note r1">Gồm phần người lao động và phần doanh nghiệp. Giảm 0,2 điểm phần trăm.</div></div>'''))
# 2 stacked
def bar(y,lab,q,qw,tot):
    k=920/32
    nl,dn=10.5*k,21*k
    return f'''<text x="0" y="{y-14}" class="sl">{lab}</text>
<rect x="0" y="{y}" width="{nl:.1f}" height="130" fill="#2f7d57"/><text x="{nl/2:.1f}" y="{y+52}" class="sw" text-anchor="middle">Người lao động</text><text x="{nl/2:.1f}" y="{y+104}" class="sw b" text-anchor="middle">10,5%</text>
<rect x="{nl:.1f}" y="{y}" width="{dn:.1f}" height="130" fill="#8fc4a5"/><text x="{nl+dn/2:.1f}" y="{y+52}" class="sd" text-anchor="middle">Doanh nghiệp (không kể quỹ TNLĐ)</text><text x="{nl+dn/2:.1f}" y="{y+104}" class="sd b" text-anchor="middle">21%</text>
<rect x="{nl+dn:.1f}" y="{y}" width="{qw:.1f}" height="130" fill="{GOLD}"/>
<line x1="{nl+dn+qw/2:.1f}" y1="{y+130}" x2="{nl+dn+qw/2:.1f}" y2="{y+168}" stroke="{INK}" stroke-width="3"/>
<text x="{nl+dn+qw/2:.1f}" y="{y+200}" class="sd b" text-anchor="end">Quỹ tai nạn lao động (DN đóng): {q}</text>
<text x="920" y="{y-14}" class="sl b" text-anchor="end">Tổng {tot}</text>'''
svg=f'<svg viewBox="0 0 920 640" class="svg">{bar(70,"Tháng 01/2027","0,5%",.5*920/32,"32%")}{bar(420,"Từ 01/02/2027","0,3%",.3*920/32,"31,8%")}</svg>'
sections.append(sc(2,f'''<div class="pad"><div class="tag r2">LÝ DO GIẢM</div><div class="h r2">Quỹ tai nạn lao động giảm</div>
<div class="card r2">{svg}</div>
<div class="note r2">Nghị định 424/2026/NĐ-CP: doanh nghiệp đóng vào quỹ tai nạn lao động giảm từ 0,5% còn 0,3%.</div></div>'''))
# 3 before after
bh=lambda v:v*1000/2
sections.append(sc(3,f'''<div class="pad"><div class="tag r3">THỜI HẠN ÁP DỤNG</div><div class="h r3">Chỉ giảm trong năm 2027</div>
<div class="card r3"><svg viewBox="0 0 920 560" class="svg">
<line x1="40" y1="470" x2="880" y2="470" stroke="{INK}" stroke-width="3"/>
<rect id="b1" x="90" y="{470-250}" width="260" height="250" fill="{GOLD}"/><text id="l1" x="220" y="{470-266}" class="sd b" text-anchor="middle" font-size="64">0,5%</text>
<text x="220" y="510" class="sd" text-anchor="middle">Tháng 01/2027</text><text x="220" y="545" class="sd" text-anchor="middle">và từ 01/01/2028</text>
<rect id="b2" x="570" y="{470-150}" width="260" height="150" fill="{G}"/><text id="l2" x="700" y="{470-166}" class="sd b" text-anchor="middle" font-size="64" fill="{G}">0,3%</text>
<text x="700" y="510" class="sd" text-anchor="middle">Từ 01/02/2027</text><text x="700" y="545" class="sd" text-anchor="middle">đến hết 31/12/2027</text>
<text x="460" y="150" class="sd b" text-anchor="middle" fill="{RED}" font-size="40">Giảm 0,2 điểm</text></svg></div>
<div class="note r3">Mức doanh nghiệp đóng vào quỹ tai nạn lao động.</div></div>'''))
# 4
sections.append(sc(4,f'''<div class="pad"><div class="tag r4">AI ĐƯỢC GIẢM?</div><div class="h r4">Chỉ doanh nghiệp được giảm</div>
<table class="sheet r4"><tr><th>Bên đóng</th><th>Thay đổi</th></tr>
<tr><td>Người lao động<br><b class="num">10,5%</b></td><td class="mid">GIỮ NGUYÊN</td></tr>
<tr class="hi"><td>Doanh nghiệp<br><b class="num g">quỹ TNLĐ 0,3%</b></td><td class="mid g">ĐƯỢC GIẢM</td></tr></table></div>'''))
# 5
sections.append(sc(5,f'''<div class="pad"><div class="tag r5">VÍ DỤ BẰNG TIỀN</div><div class="h r5">1 nhân viên, lương đóng BHXH 10 triệu</div>
<table class="sheet r5"><tr><th>Khoản</th><th>Số tiền</th></tr>
<tr><td>Doanh nghiệp đóng trước 01/02/2027</td><td class="num">2.150.000đ</td></tr>
<tr><td>Doanh nghiệp đóng từ 01/02/2027</td><td class="num">2.130.000đ</td></tr>
<tr class="hi"><td>Tiết kiệm mỗi tháng</td><td class="num g">20.000đ</td></tr>
<tr class="hi"><td>Công ty 30 nhân viên tiết kiệm mỗi tháng</td><td class="num g">600.000đ</td></tr></table>
<div class="note r5">Giả sử cả 30 người đều có lương đóng BHXH 10 triệu đồng.</div></div>'''))
# 6
sections.append(sc(6,f'''<div class="pad"><div class="tag r6">VIỆC CẦN LÀM</div><div class="h r6">Danh sách việc kế toán</div>
<div class="chk r6"><div class="bx">✓</div><div><b>Từ 01/02/2027</b><br>Cập nhật bảng lương: quỹ TNLĐ doanh nghiệp đóng 0,3%</div></div>
<div class="chk r6"><div class="bx">✓</div><div><b>Từ 01/01/2028</b><br>Nhớ đổi lại quỹ TNLĐ về 0,5%</div></div></div>'''))
# 7
sections.append(sc(7,f'''<div class="pad"><div class="tag r7">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="h r7">Cần hỗ trợ kế toán, kê khai BHXH?</div>
<div class="phone r7">098.688.3137</div>
<div class="note r7">Gọi hoặc nhắn Zalo. Tư vấn miễn phí.</div>
<div class="cta r7">👍 Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div></div>'''))
body="\n".join(sections)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#f6f2e4}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter','DejaVu Sans',sans-serif;color:{INK};
background-color:#f6f2e4;background-image:linear-gradient(#d3dccb 2px,transparent 2px),linear-gradient(90deg,#d3dccb 2px,transparent 2px);background-size:60px 60px}}
#root:before{{content:"";position:absolute;left:0;top:0;bottom:0;width:90px;background:#f6f2e4;border-right:4px solid {RED};opacity:.96}}
.clip{{position:absolute;inset:0}}
.pad{{position:absolute;left:150px;right:70px;top:190px;bottom:360px;display:flex;flex-direction:column;justify-content:center;gap:34px}}
.cnt{{position:absolute;right:50px;top:70px;font-family:'DejaVu Sans Mono',monospace;font-size:28px;color:{G};font-weight:700}}
.tag{{font-family:'DejaVu Sans Mono',monospace;font-size:30px;font-weight:700;letter-spacing:.12em;color:#fff;background:{G};align-self:flex-start;padding:10px 22px}}
.h{{font-size:76px;font-weight:800;line-height:1.15;letter-spacing:-.02em}}
.sheet{{border-collapse:collapse;width:100%;background:#fffdf5;border:4px solid {INK};font-size:44px}}
.sheet th{{background:{INK};color:#f6f2e4;font-size:30px;letter-spacing:.08em;text-align:left;padding:16px 24px;text-transform:uppercase}}
.sheet td{{border-top:3px solid {INK};padding:26px 24px;vertical-align:middle;font-weight:600}}
.sheet td:last-child,.sheet th:last-child{{text-align:right}}
.sheet tr.hi td{{background:#e3f2e6}}
.num{{font-family:'DejaVu Sans Mono',monospace;font-weight:800;font-size:64px}}
.sheet td .num{{font-size:56px}}
.g{{color:{G}}}
.mid{{font-size:44px;font-weight:800}}
.note{{font-size:38px;line-height:1.35;font-weight:600;border-left:10px solid {GOLD};padding-left:22px}}
.card{{background:#fffdf5;border:4px solid {INK};padding:30px}}
.svg{{width:100%;display:block}}
.sl{{font-size:34px;font-weight:800;fill:{INK}}}.sl.b{{font-size:40px;fill:{G}}}
.sw{{font-size:25px;font-weight:700;fill:#fff}}.sw.b{{font-size:40px}}
.sd{{font-size:30px;font-weight:700;fill:{INK}}}.sd.b{{font-size:34px}}
.chk{{display:flex;gap:28px;align-items:center;background:#fffdf5;border:4px solid {INK};padding:32px;font-size:44px;line-height:1.35}}
.chk b{{font-size:52px;color:{G}}}
.bx{{flex:none;width:90px;height:90px;border:6px solid {G};color:{G};font-size:70px;font-weight:800;display:flex;align-items:center;justify-content:center;background:#e3f2e6}}
.phone{{font-family:'DejaVu Sans Mono',monospace;font-size:112px;font-weight:800;color:{G};background:#fffdf5;border:4px solid {INK};padding:30px 20px;text-align:center}}
.cta{{font-size:44px;font-weight:800;background:{GOLD};padding:24px 28px;line-height:1.3}}
#bar{{position:absolute;left:0;bottom:0;height:12px;width:0;background:{RED};z-index:5}}
.wipe{{position:absolute;inset:0;background:{G};z-index:6}}'''
wipes=""
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Mức đóng BHXH 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T:.2f}" data-width="1080" data-height="1920">
{body}
{wipes}
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{json.load(open("assets/timings.json"))["tong"]:.2f}" data-track-index="4" data-volume="1"></audio>
<div id="bar" class="clip" data-start="0" data-duration="{T:.2f}" data-track-index="9"></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
const S={[round(x,2) for x in S]},SP={[round(x,2) for x in SP]},OVER={OVER};
for(let i=0;i<7;i++){{const n=i+1,els=document.querySelectorAll('.r'+n),sec=document.getElementById('s'+n);
 // vào: từng phần tử trượt lên nhẹ và hiện dần, nhịp theo lời đọc
 els.forEach((e,k)=>tl.fromTo(e,{{y:36,opacity:0}},{{y:0,opacity:1,duration:.55,ease:'power2.out'}},S[i]+(i>0?.22:.12)+k*.38));
 // ra: cả cảnh mờ dần và trôi lên nhẹ, chồng lên lúc cảnh sau hiện
 if(i<6) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.fromTo('#b1',{{attr:{{height:0,y:470}}}},{{attr:{{height:250,y:220}},duration:.9,ease:'power2.out'}},SP[2]+.9);
tl.fromTo('#b2',{{attr:{{height:0,y:470}}}},{{attr:{{height:150,y:320}},duration:.9,ease:'power2.out'}},SP[2]+3.1);
tl.fromTo('#l1',{{opacity:0}},{{opacity:1,duration:.3}},SP[2]+1.7);tl.fromTo('#l2',{{opacity:0}},{{opacity:1,duration:.3}},SP[2]+3.9);
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
