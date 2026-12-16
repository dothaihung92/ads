#!/usr/bin/env python3
"""Dựng index.html (phong cách TUYẾN TÀU ĐIỆN: nền trắng, đường tuyến màu hồng đậm, ga đánh số) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#fbf8ff"; INK="#241b3b"; MG="#d6226a"; PU="#5b3fd1"; GR="#0f9d6a"; MU="#6b6485"; WH="#ffffff"; OR="#ff9f1c"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div>{body}</section>'
steps=["Xác định trường hợp được hoàn","Khai chỉ tiêu đề nghị hoàn trên tờ khai","Lập phụ lục 01-8/GTGT","Nộp cùng tờ khai","Bổ sung khi cơ quan thuế yêu cầu"]
X=[]
X.append(sc(1,'''<div class="pad c"><div class="tag r1">TUYẾN HOÀN THUẾ GTGT</div>
<div class="date r1">01/7/2026</div>
<div class="title r1">Hồ sơ hoàn thuế<br>theo quy định mới</div>
<div class="doc r1"><span>Thông tư</span><b>89/2026/TT-BTC</b><small>thay Thông tư 80/2021/TT-BTC</small></div></div>'''))
X.append(sc(2,'''<div class="pad"><div class="tag r2">HOÀN THUẾ GTGT LÀ GÌ?</div>
<div class="big r2">Công ty xin nhà nước <b>trả lại</b> số thuế đầu vào đã nộp mà <b>chưa trừ hết</b></div>
<div class="routes r2"><div class="rt"><i>1</i></div><div class="ln"></div><div class="rt"><i>2</i></div><div class="ln"></div><div class="rt"><i>3</i></div><div class="ln"></div><div class="rt"><i>4</i></div><div class="ln"></div><div class="rt"><i>5</i></div></div>
<div class="sub r2">Hồ sơ lập qua <b>5 bước</b></div></div>'''))
X.append(sc(3,'<div class="pad"><div class="tag r3">5 GA TRÊN TUYẾN</div><div class="metro">'+"".join(f'<div class="stn r3"><i>{i+1}</i><div>{t}</div></div>' for i,t in enumerate(steps))+'</div></div>'))
X.append(sc(4,'''<div class="pad"><div class="tag r4">CHỌN ĐÚNG MẪU TỜ KHAI</div>
<div class="card r4"><div class="ch">Xuất khẩu</div><div class="mau">Mẫu 01/GTGT</div></div>
<div class="card r4 b"><div class="ch">Dự án đầu tư</div><div class="mau">Mẫu 02/GTGT</div><div class="nt">khai riêng từng dự án</div></div>
<div class="card r4"><div class="ch">Sản xuất, dịch vụ thuế suất 5%</div><div class="mau">Mẫu 01/GTGT</div></div>
<div class="plus r4">Cả ba đều kèm <b>phụ lục 01-8/GTGT</b></div></div>'''))
X.append(sc(5,'''<div class="pad"><div class="tag r5">CẦN LƯU Ý</div>
<div class="warn r5"><small>TỪ KỲ TÍNH THUẾ</small><b>THÁNG 7/2026</b></div>
<div class="note r5">Tờ khai có đề nghị hoàn phải <b>kèm phụ lục 01-8/GTGT</b></div>
<div class="chk r5"><i>✓</i><div>Đối chiếu <b>mẫu tờ khai</b> trước khi nộp</div></div>
<div class="chk r5"><i>✓</i><div>Kiểm tra <b>phần mềm kê khai</b> đã có mẫu phụ lục</div></div></div>'''))
X.append(sc(6,'''<div class="pad c"><div class="tag r8">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="h r8">Cần hỗ trợ hoàn thuế, kế toán, quyết toán?</div>
<img class="r8 ph" src="assets/anh.jpg"/>
<div class="call r8"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div>
<div class="cta2 r8">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div></div>'''))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:{BG}}}
#root:before{{content:"";position:absolute;left:0;right:0;top:0;height:22px;background:repeating-linear-gradient(90deg,{MG} 0 60px,{PU} 60px 120px)}}
.clip{{position:absolute;inset:0}}
.pad{{position:absolute;left:64px;right:64px;top:170px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:30px;z-index:2}}
.pad.c{{align-items:center;text-align:center}}
.cnt{{position:absolute;right:56px;top:66px;font-size:28px;font-weight:800;background:{PU};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.tag{{align-self:flex-start;font-size:30px;font-weight:900;letter-spacing:.06em;background:{MG};color:#fff;padding:10px 22px;border-radius:8px}}
.pad.c .tag{{align-self:center}}
.date{{font-size:150px;font-weight:900;color:{MG};line-height:1;letter-spacing:-.02em}}
.title{{font-size:78px;font-weight:900;line-height:1.15}}
.doc{{background:{WH};border:5px solid {PU};border-radius:20px;padding:22px 32px;display:flex;flex-direction:column;gap:4px;box-shadow:0 8px 0 {PU}22}}
.doc span{{font-size:30px;font-weight:700;color:{MU}}}.doc b{{font-size:68px;font-weight:900;color:{PU}}}.doc small{{font-size:30px;color:{MU};font-weight:600}}
.big{{font-size:60px;font-weight:700;line-height:1.3}}.big b{{color:{MG}}}
.routes{{display:flex;align-items:center;justify-content:center;gap:0}}
.rt i{{display:flex;align-items:center;justify-content:center;width:88px;height:88px;border-radius:50%;background:{WH};border:10px solid {MG};font-style:normal;font-size:46px;font-weight:900}}
.ln{{width:60px;height:12px;background:{MG}}}
.sub{{font-size:52px;font-weight:700;text-align:center}}.sub b{{color:{PU}}}
.metro{{display:flex;flex-direction:column;gap:22px;position:relative}}
.metro:before{{content:"";position:absolute;left:46px;top:40px;bottom:40px;width:12px;background:{MG};z-index:0}}
.stn{{display:flex;gap:26px;align-items:center;position:relative;z-index:1;background:{WH};border:4px solid {INK}18;border-radius:18px;padding:16px 22px;font-size:42px;font-weight:700;line-height:1.25;box-shadow:0 6px 0 #00000012}}
.stn i{{flex:none;width:72px;height:72px;border-radius:50%;background:{WH};border:10px solid {MG};display:flex;align-items:center;justify-content:center;font-style:normal;font-size:38px;font-weight:900}}
.card{{background:{WH};border:5px solid {PU};border-radius:20px;padding:22px 30px;box-shadow:0 8px 0 {PU}22}}.card.b{{border-color:{MG}}}
.ch{{font-size:40px;font-weight:700;color:{MU}}}.mau{{font-size:86px;font-weight:900;color:{PU};line-height:1.1}}.card.b .mau{{color:{MG}}}.nt{{font-size:34px;font-weight:700;color:{MG}}}
.plus{{font-size:46px;font-weight:700;text-align:center;background:{INK};color:#fff;border-radius:16px;padding:18px}}.plus b{{color:{OR}}}
.warn{{background:{MG};color:#fff;border-radius:20px;padding:24px 30px;display:flex;flex-direction:column}}.warn small{{font-size:30px;font-weight:800;letter-spacing:.06em}}.warn b{{font-size:84px;font-weight:900}}
.note{{font-size:48px;font-weight:700;line-height:1.3}}.note b{{color:{MG}}}
.chk{{display:flex;gap:22px;align-items:center;background:{WH};border-radius:18px;padding:16px 24px;font-size:42px;font-weight:600;line-height:1.25;box-shadow:0 6px 0 #00000012}}
.chk i{{flex:none;width:64px;height:64px;border-radius:50%;background:{GR};color:#fff;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:40px;font-weight:900}}
.h{{font-size:64px;font-weight:900;line-height:1.2}}
.call{{background:{WH};border:5px solid {PU};border-radius:20px;padding:20px 30px;width:100%;box-shadow:0 6px 0 #00000012}}.call span{{display:block;font-size:28px;font-weight:800;color:{MU}}}.call b{{font-size:100px;font-weight:900;color:{MG};line-height:1.1}}
.ph{{width:400px;border-radius:20px;border:5px solid {WH};display:block;box-shadow:0 6px 0 #00000018}}
.cta2{{font-size:40px;font-weight:800;background:{PU};color:#fff;border-radius:20px;padding:22px 26px;line-height:1.3}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{MG};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Hồ sơ hoàn thuế GTGT</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T:.2f}" data-width="1080" data-height="1920">
{body}
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{TJ["tong"]:.2f}" data-track-index="4" data-volume="1"></audio>
<div id="bar" class="clip" data-start="0" data-duration="{T:.2f}" data-track-index="9"></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
const S={[round(x,2) for x in S]},SP={[round(x,2) for x in SP]},LN={[round(x,2) for x in LN]},N={N};
for(let i=0;i<N;i++){{const n=i+1,els=document.querySelectorAll('.r'+n),sec=document.getElementById('s'+n);
 els.forEach((e,k)=>{{let t=S[i]+(i>0?.22:.12)+k*.45; if(i==2&&k>0) t=SP[2]+.2+(k-1)*(LN[2]-1.5)/4.2; if(i==3&&k>0) t=SP[3]+.3+(k-1)*(LN[3]-1.5)/4.2; tl.fromTo(e,{{y:34,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},t);}});
 if(i<N-1) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
