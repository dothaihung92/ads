#!/usr/bin/env python3
"""Dựng index.html (phong cách SỔ KẾ TOÁN GIẤY: nền giấy kẻ dòng, mực xanh, con dấu đỏ) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
PAPER="#f4efe2"; INK="#1f2a44"; RED="#c0392b"; GRN="#1f8a5b"; BLU="#2e5fb3"; MU="#6b6f80"; GOLD="#b8860b"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">TRANG {n:02d}/{N:02d}</div>{body}</section>'
X=[]
X.append(sc(1,'''<div class="pad c"><div class="tag r1">SỔ THEO DÕI CHÍNH SÁCH THUẾ · 2026</div>
<div class="title r1">MIỄN THUẾ<br>THU NHẬP DOANH NGHIỆP</div>
<div class="sheet r1"><div class="k">TỔNG DOANH THU NĂM</div><div class="num">≤ 1 TỶ ĐỒNG</div></div>
<div class="sub r1">Nghị định số 141/2026/NĐ-CP của Chính phủ</div>
<div class="stamp st1" id="st1">TỪ 01/01/2026</div></div>'''))
X.append(sc(2,'''<div class="pad"><div class="tag r2">CHIỀU THAY ĐỔI: GIẢM</div>
<div class="cols r2"><div class="col"><div class="k">TRƯỚC ĐÓ</div><div class="small">doanh thu đến 3 tỷ đồng</div><div class="pct red">15%</div><div class="small">trên lợi nhuận</div></div>
<div class="arrow">→</div>
<div class="col g"><div class="k">NAY</div><div class="small">doanh thu từ 1 tỷ trở xuống</div><div class="pct grn">0%</div><div class="small">không phải nộp</div></div></div>
<div class="stamp st2" id="st2">ĐƯỢC MIỄN</div></div>'''))
X.append(sc(3,'''<div class="pad"><div class="tag r3">DOANH THU GỒM NHỮNG GÌ?</div>
<div class="line r3"><i>✓</i><div>Tiền <b>bán hàng và dịch vụ</b></div></div>
<div class="line r3"><i>✓</i><div>Doanh thu <b>hoạt động tài chính</b></div></div>
<div class="line r3"><i>✓</i><div><b>Thu nhập khác</b></div></div>
<div class="note r3">Chỉ xét <b>doanh thu</b>, không xét lãi hay lỗ</div></div>'''))
X.append(sc(4,'''<div class="pad"><div class="tag r4">VÍ DỤ · TIỀN VIỆT NAM ĐỒNG</div>
<div class="two r4"><div class="card ok"><div class="ch">CÔNG TY A</div>
<div class="rw"><span>Doanh thu</span><b>900.000.000</b></div><div class="rw"><span>Lợi nhuận</span><b>150.000.000</b></div>
<div class="rw"><span>Trước: 15%</span><b class="red">22.500.000</b></div><div class="rw big"><span>Nay</span><b class="grn">0</b></div></div>
<div class="card no"><div class="ch">CÔNG TY B</div>
<div class="rw"><span>Doanh thu</span><b>1.200.000.000</b></div><div class="rw"><span>Lợi nhuận</span><b>180.000.000</b></div>
<div class="rw"><span>Vượt 1 tỷ, nộp 15%</span><b class="red">27.000.000</b></div><div class="rw big"><span>Không miễn</span><b class="red">27 triệu</b></div></div></div>
<div class="stamp st4" id="st4">A: ĐƯỢC MIỄN</div></div>'''))
X.append(sc(5,'''<div class="pad"><div class="tag r5">HAI LƯU Ý</div>
<div class="note2 r5"><i>1</i><div><b>Công ty con</b> và doanh nghiệp có <b>quan hệ liên kết</b> có quy định loại trừ riêng, cần kế toán rà soát</div></div>
<div class="note2 r5"><i>2</i><div>Được miễn thuế vẫn phải <b>lập sổ sách, hóa đơn</b> và <b>nộp báo cáo</b></div></div></div>'''))
X.append(sc(6,'''<div class="pad c"><div class="tag r8">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="h r8">Cần hỗ trợ kế toán, quyết toán thuế?</div>
<img class="r8 ph" src="assets/anh.jpg"/>
<div class="sheet r8"><div class="k">GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</div><div class="num phone">098.688.3137</div></div>
<div class="cta2 r8">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div></div>'''))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{PAPER}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Serif','Noto Serif',Georgia,serif;color:{INK};background:{PAPER};
background-image:repeating-linear-gradient(to bottom,transparent 0,transparent 63px,#c9d6e8 63px,#c9d6e8 65px)}}
#root:before{{content:"";position:absolute;left:96px;top:0;bottom:0;width:4px;background:#e07a7a;z-index:1}}
.clip{{position:absolute;inset:0}}
.pad{{position:absolute;left:150px;right:70px;top:170px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:36px;z-index:2}}
.pad.c{{align-items:center;text-align:center;left:110px}}
.cnt{{position:absolute;right:60px;top:70px;font-family:'DejaVu Sans Mono',monospace;font-size:28px;color:{MU};font-weight:700;z-index:3}}
.tag{{font-family:'DejaVu Sans Mono',monospace;font-size:34px;font-weight:700;letter-spacing:.08em;color:{BLU};border-bottom:4px solid {BLU};padding-bottom:8px;display:inline-block;align-self:flex-start}}
.pad.c .tag{{align-self:center}}
.title{{font-size:84px;font-weight:800;line-height:1.15;color:{INK}}}
.sub{{font-size:40px;font-weight:600;color:{MU}}}
.h{{font-size:68px;font-weight:800;line-height:1.2}}
.sheet{{background:#fffdf6;border:4px solid {INK};border-radius:6px;padding:30px 36px;box-shadow:10px 10px 0 {INK}22;width:100%}}
.k{{font-family:'DejaVu Sans Mono',monospace;font-size:28px;letter-spacing:.08em;color:{MU};font-weight:700}}
.num{{font-family:'DejaVu Sans Mono',monospace;font-size:100px;font-weight:800;color:{INK};line-height:1.1;margin-top:8px}}
.num.phone{{color:{RED};font-size:98px}}
.stamp{{position:absolute;font-family:'DejaVu Sans',sans-serif;font-weight:900;color:{RED};border:8px solid {RED};border-radius:14px;padding:12px 28px;font-size:56px;letter-spacing:.06em;opacity:0;transform:rotate(-9deg);background:#fff7f5cc}}
.st1{{right:40px;bottom:-40px}}
.st2{{right:20px;bottom:30px;color:{GRN};border-color:{GRN};font-size:76px;background:#f2fff8cc}}
.st4{{right:10px;bottom:-30px;color:{GRN};border-color:{GRN};background:#f2fff8cc}}
.cols{{display:flex;align-items:stretch;gap:14px}}
.col{{flex:1;background:#fffdf6;border:4px solid {INK};border-radius:6px;padding:26px 20px;text-align:center;box-shadow:10px 10px 0 {INK}22}}
.col.g{{border-color:{GRN}}}
.arrow{{align-self:center;font-size:80px;font-weight:800;color:{INK}}}
.small{{font-size:32px;font-weight:600;color:{MU};line-height:1.3}}
.pct{{font-family:'DejaVu Sans Mono',monospace;font-size:150px;font-weight:800;line-height:1.1}}
.red{{color:{RED}}}.grn{{color:{GRN}}}
.line,.note2{{display:flex;gap:26px;align-items:center;background:#fffdf6;border:4px solid {INK};border-radius:6px;padding:26px 28px;font-size:44px;line-height:1.3;font-weight:500;box-shadow:8px 8px 0 {INK}22}}
.line i{{flex:none;width:76px;height:76px;border-radius:50%;background:{GRN};color:#fff;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:50px;font-weight:800}}
.note2 i{{flex:none;width:76px;height:76px;border-radius:50%;border:5px solid {RED};color:{RED};display:flex;align-items:center;justify-content:center;font-style:normal;font-family:'DejaVu Sans Mono',monospace;font-size:48px;font-weight:800}}
.note{{font-size:42px;line-height:1.35;font-weight:600;border-left:10px solid {GOLD};padding-left:22px}}
.two{{display:flex;gap:16px}}
.card{{flex:1;background:#fffdf6;border:4px solid {INK};border-radius:6px;padding:20px 18px;box-shadow:8px 8px 0 {INK}22;display:flex;flex-direction:column;gap:10px}}
.card.ok{{border-color:{GRN}}}.card.no{{border-color:{RED}}}
.ch{{font-family:'DejaVu Sans Mono',monospace;font-size:38px;font-weight:800;border-bottom:3px solid {INK}33;padding-bottom:8px}}
.rw{{display:flex;flex-direction:column;font-size:28px;font-weight:600;color:{MU};line-height:1.25}}
.rw b{{font-family:'DejaVu Sans Mono',monospace;font-size:38px;color:{INK}}}
.rw.big{{border-top:3px solid {INK}33;padding-top:10px;font-size:30px}}.rw.big b{{font-size:54px}}
.cta2{{font-size:40px;font-weight:800;background:{GOLD};color:#fff;border-radius:6px;padding:24px 28px;line-height:1.3}}
.ph{{width:400px;border-radius:6px;border:4px solid {INK};display:block}}
#bar{{position:absolute;left:0;bottom:0;height:12px;width:0;background:{RED};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Miễn thuế TNDN doanh thu 1 tỷ</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
function stamp(id,t){{tl.fromTo(id,{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.28,ease:'power3.in'}},t);}}
stamp('#st1',S[0]+4.2);stamp('#st2',S[1]+6.0);stamp('#st4',S[3]+7.5);
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
