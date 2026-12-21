#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#1f3a2e"; INK="#f4f1e6"; YL="#ffe066"; PK="#ff9bb0"; BLU="#9bd4ff"; GRN="#a8e6a1"; RED="#ff7b6b"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad">{body}</div></section>'
def ln(cls,body,r,col=""): return f'<div class="ln {cls} r{r}" style="{col}">{body}</div>'
X=[]
X.append(sc(1,'<div class="hd r1">ĐẠI LÝ THUẾ HƯNG PHÚC · TIN NỢ THUẾ</div><div class="ttl r1">Công ty ngừng hoạt động, <span>chưa đóng mã số thuế</span>: được xóa nợ nào?</div>'+ln("box",'<b style="display:block;margin-bottom:8px">Nghị quyết 63/2026/QH16</b>Xóa <u>2 nhóm nợ</u>: đây là tin <b>GIẢM NỢ</b>',1)))
X.append(sc(2,'<div class="hd r2">AI THUỘC DIỆN? (tính đến hết 23/10/2026)</div>'+ln("box",'<i class="n">1</i>Đã <b>ngừng hoạt động</b> nhưng <b>chưa chấm dứt</b> mã số thuế',2)+ln("box",'<i class="n">2</i><b>Không còn hoạt động</b> tại địa chỉ đã đăng ký',2)+ln("sm",'Công ty còn hoạt động bình thường: không thuộc diện',2)))
X.append(sc(3,'<div class="hd r3">HAI NHÓM NỢ ĐƯỢC XÓA</div>'+ln("box y",'<i class="n">1</i><b>Nợ lệ phí môn bài</b> và tiền chậm nộp môn bài<small>Xóa <b>tự động</b>, không phải làm hồ sơ xin xóa</small>',3)+ln("box b",'<i class="n">2</i><b>Tiền chậm nộp của thuế khác</b><small>Khi đã nộp đủ <b>thuế gốc + tiền phạt</b> và nộp hồ sơ hợp lệ <b>khôi phục hoặc chấm dứt</b> mã số thuế</small>',3)))
X.append(sc(4,'<div class="hd r4">VÍ DỤ GIẢ ĐỊNH</div>'+ln("row",'<span>Thuế nợ gốc</span><b>40 triệu</b>',4)+ln("row",'<span>Tiền chậm nộp</span><b>12 triệu</b>',4)+ln("row",'<span>Môn bài + chậm nộp môn bài</span><b>4 triệu</b>',4)+ln("row tot",'<span>Được xóa</span><b>16 triệu</b>',4)+ln("res",'Công ty chỉ phải nộp <b>40 triệu</b> thay vì 56 triệu',4)+ln("sm",'Thuế nợ gốc và tiền phạt: KHÔNG được xóa',4)))
X.append(sc(5,'<div class="hd r5">3 TRƯỜNG HỢP KHÔNG ĐƯỢC XÓA TIỀN CHẬM NỘP</div>'+ln("box r",'<i class="n">1</i><b>Trốn thuế, gian lận</b> hoặc dùng hóa đơn không hợp pháp',5)+ln("box r",'<i class="n">2</i><b>Chi nhánh bị bỏ</b> khi công ty mẹ vẫn hoạt động',5)+ln("box r",'<i class="n">3</i>Vẫn <b>phát sinh kinh doanh</b> lúc đã ngừng',5)+ln("sm",'Nghị quyết áp dụng đến hết <b>30/6/2028</b>',5)))
X.append(sc(6,'<div class="hd r6">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="ttl r6">Cần hỗ trợ kế toán, quyết toán thuế?</div><div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#6b4a2b}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:#6b4a2b}}
#root:before{{content:"";position:absolute;left:34px;right:34px;top:100px;bottom:250px;border-radius:18px;background:radial-gradient(circle at 30% 20%,#2a4a3b,{BG} 70%);box-shadow:inset 0 0 90px #00000066,0 10px 0 #00000040}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:36px;font-size:28px;font-weight:800;background:#f4f1e6;color:#1f3a2e;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:84px;right:84px;top:150px;bottom:300px;display:flex;flex-direction:column;justify-content:center;gap:30px}}
.hd{{align-self:center;color:{YL};font-size:36px;font-weight:900;letter-spacing:.05em;text-align:center;line-height:1.3;border-bottom:4px dashed {YL}77;padding-bottom:12px}}
.ttl{{font-size:70px;font-weight:900;line-height:1.22;text-align:center}}.ttl span{{color:{YL}}}
.ln{{font-size:46px;line-height:1.35;font-weight:600}}.ln b{{color:{YL};font-weight:900}}.ln u{{text-decoration-color:{PK};text-underline-offset:8px;font-weight:900}}
.box{{border:5px solid {INK}99;border-radius:20px;padding:26px 30px;position:relative}}.box small{{display:block;font-size:36px;margin-top:10px;font-weight:500;line-height:1.35}}
.box.y{{border-color:{YL}}}.box.b{{border-color:{BLU}}}.box.r{{border-color:{PK}}}
.n{{display:inline-flex;width:60px;height:60px;border-radius:50%;background:{YL};color:#1f3a2e;align-items:center;justify-content:center;font-style:normal;font-size:38px;font-weight:900;margin-right:16px;vertical-align:middle}}
.sm{{font-size:38px;font-weight:700;color:{BLU};text-align:center;line-height:1.35}}.sm b{{color:{YL}}}
.row{{display:flex;justify-content:space-between;align-items:center;border-bottom:3px dashed {INK}55;padding:14px 6px;font-size:44px;font-weight:600}}.row b{{font-size:52px;font-weight:900;color:{YL}}}
.row.tot{{border:5px solid {GRN};border-radius:16px;padding:18px 22px;color:{GRN}}}.row.tot b{{color:{GRN};font-size:64px}}
.res{{font-size:46px;font-weight:700;text-align:center;background:{YL};color:#1f3a2e;border-radius:16px;padding:20px 22px;line-height:1.3}}.res b{{font-weight:900;color:#b3261e}}
.call{{border:5px solid {YL};border-radius:22px;padding:22px 30px;text-align:center}}.call span{{display:block;font-size:28px;font-weight:800;color:{BLU}}}.call b{{font-size:104px;font-weight:900;color:{YL};line-height:1.1}}
.cta2{{font-size:40px;font-weight:800;background:{YL};color:#1f3a2e;border-radius:20px;padding:24px 26px;line-height:1.3;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{YL};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Nghị quyết 63/2026/QH16 xóa nợ môn bài</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
 els.forEach((e,k)=>tl.fromTo(e,{{y:34,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},S[i]+(i>0?.22:.12)+k*(i==2?1.9:.95)));
 if(i<N-1) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
