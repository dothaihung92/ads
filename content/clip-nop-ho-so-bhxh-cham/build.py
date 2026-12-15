#!/usr/bin/env python3
"""Dựng index.html (phong cách KHUNG CHAT HỎI ĐÁP: nền xanh nhạt, bong bóng người hỏi bên trái, Hưng Phúc trả lời bên phải) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#dfeaf5"; INK="#0b2a3f"; BL="#1f6fe5"; WH="#ffffff"; OR="#f59e0b"; GR="#16a34a"; RD="#dc2626"; MU="#58728a"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div>{body}</section>'
def q(t,cls): return f'<div class="row l {cls}"><div class="av">?</div><div class="bub q">{t}</div></div>'
def a(t,cls): return f'<div class="row r {cls}"><div class="bub a">{t}</div><div class="av hp">HP</div></div>'
X=[]
X.append(sc(1,'''<div class="pad c"><div class="hd r1">ĐẠI LÝ THUẾ HƯNG PHÚC · TIN BẢO HIỂM XÃ HỘI</div>
<div class="date r1">01/03/2027</div>
<div class="title r1">Nộp hồ sơ BHXH chậm<br>phải <span class="o">GIẢI TRÌNH</span></div>
<div class="sub r1">Gây thiệt hại thì <b>BỒI THƯỜNG</b></div>
<div class="chip r1">Luật số 53/2026/QH16 · trách nhiệm doanh nghiệp NẶNG HƠN</div></div>'''))
X.append(sc(2,'<div class="pad">'+q('Hồ sơ BHXH ở đây là hồ sơ gì?','r2')+a('Là hồ sơ để <b>người lao động được nhận chế độ</b> từ quỹ BHXH. Công ty <b>lập hồ sơ</b> rồi <b>nộp cho cơ quan BHXH</b>.','r2')+'''<div class="tags r2"><span>Ốm đau</span><span>Thai sản</span><span>Tai nạn lao động</span><span>Hưu trí</span><span>Tử tuất</span></div>
<div class="no r2">Không phải hồ sơ đăng ký tham gia hay đóng tiền hằng tháng</div></div>'''))
X.append(sc(3,'<div class="pad">'+q('Nộp muộn thì sao?','r3')+'''<div class="two r3"><div class="box"><div class="bh">NỘP MUỘN</div><div class="bt">Gửi kèm <b>văn bản giải trình</b> lý do nộp muộn cho cơ quan BHXH</div></div>
<div class="box red"><div class="bh">NGƯỜI LAO ĐỘNG BỊ THIỆT HẠI</div><div class="bt">Công ty <b>bồi thường</b>, trừ khi lỗi thuộc về người hưởng</div></div></div></div>'''))
X.append(sc(4,'''<div class="pad"><div class="tag r4">VÍ DỤ GIẢ ĐỊNH</div>
<div class="tl r4"><div class="d"><small>HẠN NỘP</small><b>10/03/2027</b></div><i>→</i><div class="d"><small>CÔNG TY NỘP</small><b>25/03/2027</b></div></div>
<div class="res r4"><span>Nộp muộn</span><b>15 ngày</b></div>
<div class="note r4">Phải kèm <b>văn bản giải trình</b></div>
<div class="small r4">Hạn thật tra theo từng chế độ. Ví dụ thai sản: <b>7 ngày làm việc</b> kể từ khi công ty nhận đủ giấy tờ</div></div>'''))
X.append(sc(5,'<div class="pad">'+q('Có bị phạt tiền không?','r5')+a('Luật nêu hai việc: <b>giải trình</b> và <b>bồi thường</b>. Khác với <b>đóng BHXH chậm</b>: phải nộp thêm <b>0,03% mỗi ngày</b>.','r5')+'''<div class="tag r5">NÊN CHUẨN BỊ</div>
<div class="st r5"><i>1</i><div>Sổ theo dõi <b>hạn nộp</b></div></div><div class="st r5"><i>2</i><div>1 người <b>nộp</b>, 1 người <b>kiểm tra</b></div></div>
<div class="st r5"><i>3</i><div>Soạn sẵn <b>mẫu giải trình</b></div></div><div class="st r5"><i>4</i><div>Lưu <b>bằng chứng ngày nhận</b> giấy tờ</div></div></div>'''))
X.append(sc(6,'''<div class="pad c"><div class="hd r8">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="h r8">Cần hỗ trợ kế toán, quyết toán thuế?</div>
<img class="r8 ph" src="assets/anh.jpg"/>
<div class="call r8"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div>
<div class="cta2 r8">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div></div>'''))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:{BG}}}
.clip{{position:absolute;inset:0}}
.pad{{position:absolute;left:56px;right:56px;top:170px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:28px;z-index:2}}
.pad.c{{align-items:center;text-align:center}}
.cnt{{position:absolute;right:56px;top:66px;font-size:28px;font-weight:800;background:{BL};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.hd{{font-size:28px;font-weight:800;letter-spacing:.05em;color:{BL}}}
.date{{font-size:150px;font-weight:900;color:{OR};line-height:1;letter-spacing:-.02em}}
.title{{font-size:78px;font-weight:900;line-height:1.15}}.title .o{{color:{RD}}}
.sub{{font-size:56px;font-weight:700}}.sub b{{color:{RD}}}
.chip{{background:{WH};border:4px solid {BL};border-radius:40px;padding:16px 28px;font-size:34px;font-weight:700;color:{BL};line-height:1.3}}
.row{{display:flex;gap:16px;align-items:flex-end}}.row.r{{justify-content:flex-end}}
.av{{flex:none;width:76px;height:76px;border-radius:50%;background:#9db4c8;color:#fff;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:900}}.av.hp{{background:{BL};font-size:30px}}
.bub{{max-width:800px;padding:26px 32px;font-size:44px;line-height:1.35;font-weight:600;border-radius:34px;box-shadow:0 4px 0 #00000014}}
.bub.q{{background:{WH};border-bottom-left-radius:8px}}.bub.a{{background:{BL};color:#fff;border-bottom-right-radius:8px;font-weight:500}}.bub.a b{{font-weight:900;color:#ffe08a}}
.tags{{display:flex;flex-wrap:wrap;gap:12px;justify-content:flex-end}}.tags span{{background:{WH};border:3px solid {BL};color:{BL};border-radius:30px;padding:10px 22px;font-size:34px;font-weight:800}}
.no{{font-size:36px;font-weight:700;color:{RD};text-align:center;background:{WH};border-radius:16px;padding:16px 22px}}
.two{{display:flex;flex-direction:column;gap:22px}}
.box{{background:{WH};border-left:14px solid {BL};border-radius:20px;padding:28px 30px}}.box.red{{border-left-color:{RD}}}
.bh{{font-size:32px;font-weight:900;letter-spacing:.05em;color:{MU};margin-bottom:8px}}.bt{{font-size:46px;line-height:1.3;font-weight:600}}.bt b{{color:{BL}}}.box.red .bt b{{color:{RD}}}
.tag{{align-self:flex-start;font-size:30px;font-weight:900;letter-spacing:.05em;background:{BL};color:#fff;padding:10px 22px;border-radius:30px}}
.tl{{display:flex;align-items:center;gap:16px}}.tl i{{font-style:normal;font-size:64px;font-weight:900;color:{BL}}}
.d{{flex:1;background:{WH};border-radius:20px;padding:22px 20px;text-align:center;box-shadow:0 4px 0 #00000014}}.d small{{display:block;font-size:28px;font-weight:800;color:{MU};letter-spacing:.05em}}.d b{{font-size:56px;font-weight:900;color:{INK}}}
.res{{background:{RD};color:#fff;border-radius:22px;padding:24px 30px;display:flex;justify-content:space-between;align-items:center;font-size:48px;font-weight:800}}.res b{{font-size:96px;font-weight:900}}
.note{{font-size:46px;font-weight:700;text-align:center;background:{WH};border:5px solid {RD};border-radius:18px;padding:18px}}.note b{{color:{RD}}}
.small{{font-size:34px;font-weight:600;color:{MU};line-height:1.35;text-align:center}}.small b{{color:{INK}}}
.st{{display:flex;gap:20px;align-items:center;background:{WH};border-radius:18px;padding:14px 22px;font-size:38px;font-weight:600;line-height:1.25;box-shadow:0 4px 0 #00000014}}
.st i{{flex:none;width:60px;height:60px;border-radius:50%;background:{GR};color:#fff;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:38px;font-weight:900}}
.h{{font-size:64px;font-weight:900;line-height:1.2}}
.call{{background:{WH};border:5px solid {BL};border-radius:20px;padding:20px 30px;width:100%;box-shadow:0 6px 0 #00000014}}.call span{{display:block;font-size:28px;font-weight:800;color:{MU}}}.call b{{font-size:100px;font-weight:900;color:{RD};line-height:1.1}}
.ph{{width:400px;border-radius:20px;border:5px solid {WH};display:block;box-shadow:0 6px 0 #00000014}}
.cta2{{font-size:40px;font-weight:800;background:{BL};color:#fff;border-radius:20px;padding:22px 26px;line-height:1.3}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{OR};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Nộp hồ sơ BHXH chậm</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
 els.forEach((e,k)=>tl.fromTo(e,{{y:34,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},S[i]+(i>0?.22:.12)+k*(i==4?1.4:i==3?1.6:.9)));
 if(i<N-1) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
