#!/usr/bin/env python3
"""Dựng index.html (phong cách bảng điện tử LED nền tối) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.9
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
AM="#ffb020"; CY="#3de6ff"; GR="#4cf08a"; RD="#ff5d5d"; BG="#070b14"; PN="#0e1626"; TX="#e9f1ff"; MU="#8ea3c4"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">CẢNH {n:02d}/{N:02d}</div>{body}</section>'
X=[]
X.append(sc(1,f'''<div class="pad c"><div class="led r1">LUẬT SỐ</div><div class="huge r1">33/2026<span class="sm">/QH16</span></div>
<div class="sub r1">Quốc hội khóa 16 · Sửa Luật Thuế thu nhập doanh nghiệp</div>
<div class="panel r1"><div class="k">CÓ HIỆU LỰC TỪ</div><div class="v">01/01/2027</div></div></div>'''))
X.append(sc(2,f'''<div class="pad"><div class="led r2">THỨ NHẤT · MIỄN THUẾ</div>
<div class="h r2">Doanh nghiệp nhỏ và vừa</div>
<div class="panel r2"><div class="k">MIỄN THUẾ THU NHẬP DOANH NGHIỆP</div><div class="v big">3 NĂM</div></div>
<div class="tlw r2"><div class="tlb s0">Được cấp giấy chứng nhận đăng ký doanh nghiệp lần đầu</div>
<div class="yrs"><div class="yr">NĂM 1<br><b>MIỄN</b></div><div class="yr">NĂM 2<br><b>MIỄN</b></div><div class="yr">NĂM 3<br><b>MIỄN</b></div></div></div></div>'''))
X.append(sc(3,f'''<div class="pad"><div class="led r3">THỨ HAI · CHỌN CÁCH TÍNH THUẾ</div>
<div class="panel r3"><div class="k">DOANH THU NĂM KHÔNG QUÁ</div><div class="v big">10 TỶ ĐỒNG</div><div class="k2">Áp dụng từ kỳ tính thuế năm 2027</div></div>
<div class="two r3"><div class="opt"><div class="oh cy">CÁCH 1</div><div class="ob">Tính trên<br><b>thu nhập tính thuế</b></div></div>
<div class="opt dash"><div class="oh am">CÁCH 2</div><div class="ob">Tính theo <b>tỷ lệ phần trăm trên doanh thu</b></div><div class="ow">Chính phủ quy định, hiện chưa có</div></div></div></div>'''))
# 4 bars
svg=f'''<svg viewBox="0 0 920 620" class="svg">
<line x1="30" y1="520" x2="890" y2="520" stroke="{MU}" stroke-width="3"/>
<rect id="b1" x="110" y="520" width="260" height="0" fill="url(#hatch)" stroke="{AM}" stroke-width="4" stroke-dasharray="14 10"/>
<text id="l1" x="240" y="{520-3/10*430-60}" class="bl" text-anchor="middle" fill="{AM}">3 tỷ</text>
<text id="n1" x="240" y="{520-3/10*430-22}" class="bs" text-anchor="middle" fill="{AM}">chưa xác nhận</text>
<rect id="b2" x="550" y="520" width="260" height="0" fill="{CY}"/>
<text id="l2" x="680" y="{520-430-22}" class="bl" text-anchor="middle" fill="{CY}">10 tỷ</text>
<text x="240" y="565" class="bs" text-anchor="middle" fill="{TX}">Mức cũ</text><text x="240" y="600" class="bs" text-anchor="middle" fill="{MU}">theo một số nguồn</text>
<text x="680" y="565" class="bs" text-anchor="middle" fill="{TX}">Từ năm 2027</text>
<defs><pattern id="hatch" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="16" height="16" fill="{PN}"/><rect width="7" height="16" fill="{AM}" opacity=".35"/></pattern></defs></svg>'''
X.append(sc(4,f'''<div class="pad"><div class="led r4">NGƯỠNG DOANH THU NĂM</div><div class="h r4">Mức cũ so với mức mới</div>
<div class="card r4">{svg}</div><div class="note r4">Mức cũ 3 tỷ đồng chỉ có ở một số nguồn, chưa xác nhận.</div></div>'''))
X.append(sc(5,f'''<div class="pad"><div class="led r5">VÍ DỤ GIẢ ĐỊNH</div><div class="h r5">Tiết kiệm bao nhiêu?</div>
<div class="rows r5"><div class="row"><span>Thu nhập tính thuế mỗi năm</span><b class="cy">400 triệu đồng</b></div>
<div class="row"><span>Thuế suất (giả định)</span><b class="cy">20%</b></div>
<div class="row"><span>Thuế mỗi năm</span><b>80 triệu đồng</b></div></div>
<div class="panel r5"><div class="k">3 NĂM TIẾT KIỆM, NẾU ĐƯỢC MIỄN</div><div class="v big gr">240 triệu đồng</div></div>
<div class="note r5">Chỉ đúng nếu doanh nghiệp thật sự thuộc diện được miễn.</div></div>'''))
X.append(sc(6,f'''<div class="pad"><div class="led r6 red">CÒN 3 VIỆC CHƯA RÕ</div>
<div class="q r6"><i>1</i><div>Tiêu chí thế nào là <b>doanh nghiệp nhỏ và vừa</b></div></div>
<div class="q r6"><i>2</i><div>Doanh nghiệp <b>thành lập trước năm 2027</b> có được miễn không</div></div>
<div class="q r6"><i>3</i><div><b>Tỷ lệ phần trăm trên doanh thu</b> là bao nhiêu</div></div>
<div class="cta2 r6">Hỏi cơ quan thuế hoặc kế toán trước khi áp dụng</div></div>'''))
X.append(sc(7,f'''<div class="pad"><div class="led r7">VIỆC NÊN LÀM NGAY</div><div class="h r7">4 bước chuẩn bị</div>
<div class="st r7"><i>1</i><div>Xem ngày được cấp giấy chứng nhận đăng ký doanh nghiệp</div></div>
<div class="st r7"><i>2</i><div>Kiểm tra doanh thu năm có dưới 10 tỷ đồng</div></div>
<div class="st r7"><i>3</i><div>Chuẩn bị số liệu tính thử cách 1 (cách 2 chờ có tỷ lệ)</div></div>
<div class="st r7"><i>4</i><div>Theo dõi nghị định hướng dẫn</div></div></div>'''))
X.append(sc(8,f'''<div class="pad c"><div class="led r8">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="h r8">Cần hỗ trợ kế toán, quyết toán thuế?</div>
<img class="r8 ph" src="assets/anh.jpg"/>
<div class="panel r8"><div class="k">GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</div><div class="v phone">098.688.3137</div></div>
<div class="cta2 r8">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div></div>'''))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter','DejaVu Sans',sans-serif;color:{TX};background:{BG};
background-image:radial-gradient(circle,#1a2742 2.5px,transparent 3px);background-size:30px 30px}}
#root:after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,transparent 40%,{BG} 100%);pointer-events:none}}
.clip{{position:absolute;inset:0}}
.pad{{position:absolute;left:70px;right:70px;top:170px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:34px;z-index:2}}
.pad.c{{align-items:center;text-align:center}}
.cnt{{position:absolute;right:60px;top:70px;font-family:'DejaVu Sans Mono',monospace;font-size:28px;color:{MU};font-weight:700;z-index:3}}
.led{{font-family:'DejaVu Sans Mono',monospace;font-size:36px;font-weight:700;letter-spacing:.14em;color:{AM};text-shadow:0 0 14px {AM}88}}
.led.red{{color:{RD};text-shadow:0 0 14px {RD}88}}
.huge{{font-family:'DejaVu Sans Mono',monospace;font-size:150px;font-weight:800;color:{AM};text-shadow:0 0 30px {AM}77;line-height:1}}
.huge .sm{{font-size:80px;color:{CY};text-shadow:0 0 20px {CY}77}}
.sub{{font-size:44px;font-weight:600;color:{TX};line-height:1.3}}
.h{{font-size:76px;font-weight:800;line-height:1.15;letter-spacing:-.02em}}
.panel{{background:{PN};border:3px solid #26385c;border-radius:18px;padding:28px 34px;box-shadow:0 0 40px #3de6ff18 inset;width:100%}}
.k{{font-family:'DejaVu Sans Mono',monospace;font-size:28px;letter-spacing:.1em;color:{MU};font-weight:700}}
.k2{{font-size:34px;color:{TX};font-weight:600;margin-top:10px}}
.v{{font-family:'DejaVu Sans Mono',monospace;font-size:100px;font-weight:800;color:{CY};text-shadow:0 0 24px {CY}66;margin-top:8px;line-height:1.1}}
.v.big{{font-size:104px}}.v.gr{{color:{GR};text-shadow:0 0 24px {GR}66}}.v.phone{{font-size:104px;color:{AM};text-shadow:0 0 24px {AM}66}}
.tlw{{display:flex;flex-direction:column;gap:16px}}
.tlb{{font-size:34px;font-weight:700;color:{AM};border-left:8px solid {AM};padding-left:18px;line-height:1.3}}
.yrs{{display:flex;gap:14px}}.yr{{flex:1;background:#0b2a22;border:3px solid {GR};border-radius:12px;text-align:center;padding:20px 6px;font-family:'DejaVu Sans Mono',monospace;font-size:28px;color:{MU};font-weight:700}}.yr b{{font-size:46px;color:{GR};text-shadow:0 0 16px {GR}77}}
.two{{display:flex;gap:18px}}.opt{{flex:1;background:{PN};border:3px solid {CY};border-radius:16px;padding:26px 22px;display:flex;flex-direction:column;gap:12px}}
.opt.dash{{border:3px dashed {AM}}}
.oh{{font-family:'DejaVu Sans Mono',monospace;font-size:40px;font-weight:800}}.cy{{color:{CY}}}.am{{color:{AM}}}.gr{{color:{GR}}}
.ob{{font-size:38px;line-height:1.3;font-weight:500}}.ob b{{font-weight:800}}
.ow{{font-size:30px;font-weight:700;color:{AM};border-top:2px solid #3a4b6e;padding-top:10px}}
.card{{background:{PN};border:3px solid #26385c;border-radius:18px;padding:24px}}
.svg{{width:100%;display:block}}.bl{{font-family:'DejaVu Sans Mono',monospace;font-size:64px;font-weight:800}}.bs{{font-size:32px;font-weight:700}}
.note{{font-size:36px;line-height:1.35;font-weight:600;border-left:10px solid {AM};padding-left:22px;color:{TX}}}
.rows{{display:flex;flex-direction:column;gap:14px}}
.row{{display:flex;justify-content:space-between;align-items:center;background:{PN};border:3px solid #26385c;border-radius:12px;padding:22px 26px;font-size:36px;font-weight:600}}
.row b{{font-family:'DejaVu Sans Mono',monospace;font-size:44px;color:{TX}}}.row b.cy{{color:{CY}}}
.q,.st{{display:flex;gap:26px;align-items:center;background:{PN};border:3px solid #26385c;border-radius:16px;padding:26px 28px;font-size:42px;line-height:1.3;font-weight:500}}
.q b,.st b{{font-weight:800}}
.q i,.st i{{flex:none;width:82px;height:82px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-family:'DejaVu Sans Mono',monospace;font-size:52px;font-weight:800}}
.q i{{border:5px solid {RD};color:{RD}}}.st i{{border:5px solid {CY};color:{CY}}}
.cta2{{font-size:42px;font-weight:800;background:{AM};color:#1b1200;border-radius:14px;padding:24px 28px;line-height:1.3}}
.ph{{width:420px;border-radius:16px;border:3px solid #26385c;display:block}}
#bar{{position:absolute;left:0;bottom:0;height:12px;width:0;background:{AM};z-index:5;box-shadow:0 0 14px {AM}}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Luật 33/2026/QH16</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T:.2f}" data-width="1080" data-height="1920">
{body}
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{TJ["tong"]:.2f}" data-track-index="4" data-volume="1"></audio>
<div id="bar" class="clip" data-start="0" data-duration="{T:.2f}" data-track-index="9"></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
const S={[round(x,2) for x in S]},SP={[round(x,2) for x in SP]},N={N};
for(let i=0;i<N;i++){{const n=i+1,els=document.querySelectorAll('.r'+n),sec=document.getElementById('s'+n);
 els.forEach((e,k)=>tl.fromTo(e,{{y:34,opacity:0}},{{y:0,opacity:1,duration:.55,ease:'power2.out'}},S[i]+(i>0?.22:.12)+k*.4));
 if(i<N-1) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.fromTo('#b1',{{attr:{{height:0,y:520}}}},{{attr:{{height:129,y:391}},duration:.9,ease:'power2.out'}},S[3]+1.0);
tl.fromTo('#b2',{{attr:{{height:0,y:520}}}},{{attr:{{height:430,y:90}},duration:.9,ease:'power2.out'}},S[3]+2.6);
['#l1','#n1'].forEach(s=>tl.fromTo(s,{{opacity:0}},{{opacity:1,duration:.3}},S[3]+1.7));tl.fromTo('#l2',{{opacity:0}},{{opacity:1,duration:.3}},S[3]+3.3);
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
