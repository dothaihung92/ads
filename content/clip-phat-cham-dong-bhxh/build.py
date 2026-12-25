#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#d8b27a"; INK="#2a1a08"; RD="#b3261e"; GR="#1f7a5a"; MU="#7a5a3a"; MA="#f4dfae"
def sc(n,body,tab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="fd"><div class="tab">{tab}</div><div class="sheet">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("ttl","Công ty <span>chậm đóng BHXH</span> thì bị phạt bao nhiêu?",1)+ln("sm","Nghị định 283/2026/NĐ-CP · hiệu lực từ 10/9/2026",1)+ln("chip","Công ty bị phạt gấp 2 lần cá nhân",1),"HỒ SƠ XỬ PHẠT"))
X.append(sc(2,ln("hd","HAI MỨC PHẠT",2)+ln("row","<span>Chậm đóng tiền</span><b>24% đến 30%</b>",2)+ln("row r","<span>Trốn đóng tiền</span><b>36% đến 40%</b>",2)+ln("sm","Tính trên số tiền thiếu · tối đa <b>150 triệu đồng</b> mỗi lỗi",2),"MỨC PHẠT"))
X.append(sc(3,ln("hd","THẾ NÀO LÀ TRỐN ĐÓNG?",3)+ln("it",'<i>1</i><div>Quá <b>60 ngày</b> vẫn chưa đăng ký hoặc đăng ký thiếu người</div>',3)+ln("it",'<i>2</i><div>Khai <b>lương đóng thấp</b> hơn quy định</div>',3)+ln("it",'<i>3</i><div>Quá <b>60 ngày</b> kể từ hạn đóng vẫn không nộp đủ dù đã được nhắc</div>',3),"TRỐN ĐÓNG"))
X.append(sc(4,ln("hd","VÍ DỤ GIẢ ĐỊNH: NỢ 50 TRIỆU, TRỄ 30 NGÀY",4)+ln("row","<span>Tiền tính theo ngày (0,03%/ngày)</span><b>450.000đ</b>",4)+ln("row r","<span>Tiền phạt</span><b>12 đến 15 triệu</b>",4)+ln("sm","Vẫn phải nộp đủ <b>số nợ gốc</b> 50 triệu đồng",4),"VÍ DỤ"))
X.append(sc(5,ln("hd","QUÊN ĐĂNG KÝ NHÂN VIÊN MỚI",5)+ln("row","<span>Sót dưới 10 người</span><b>12 đến 24 triệu</b>",5)+ln("row r","<span>Từ 10 đến dưới 50 người</span><b>24 đến 40 triệu</b>",5)+ln("sm","Phải nộp bù các tháng thiếu và thêm <b>0,03% mỗi ngày</b>",5),"ĐĂNG KÝ THIẾU"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:repeating-linear-gradient(0deg,#d8b27a 0 6px,#d1aa70 6px 12px)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.fd{{width:100%;position:relative}}
.tab{{display:inline-block;background:{MA};border:5px solid {INK}33;border-bottom:none;border-radius:22px 22px 0 0;padding:16px 38px;font-size:34px;font-weight:900;letter-spacing:.08em;margin-left:20px;position:relative;top:5px;z-index:2}}
.sheet{{background:{MA};border:5px solid {INK}33;border-radius:0 26px 26px 26px;padding:40px 38px 50px;display:flex;flex-direction:column;gap:26px;box-shadow:0 14px 0 #00000030,0 24px 40px #00000040}}
.hd{{font-size:36px;font-weight:900;color:{RD};line-height:1.3}}
.ttl{{font-size:62px;font-weight:900;line-height:1.25}}.ttl span{{color:{RD}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{RD}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}.sm b{{color:{INK}}}
.chip{{align-self:flex-start;background:{RD};color:#fff;border-radius:40px;padding:14px 30px;font-size:36px;font-weight:800}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fff9e8;border-radius:16px;padding:24px 26px;font-size:38px;border-left:14px solid {GR}}}.row b{{font-size:54px;font-weight:900;color:{GR};white-space:nowrap}}.row.r{{border-left-color:{RD}}}.row.r b{{color:{RD}}}
.it{{display:flex;gap:20px;align-items:flex-start;font-size:42px;line-height:1.35;background:#fff9e8;border-radius:16px;padding:20px 24px}}.it i{{flex:none;width:60px;height:60px;background:{RD};color:#fff;border-radius:10px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:38px}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center;background:#fff9e8}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Phạt chậm đóng BHXH</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
