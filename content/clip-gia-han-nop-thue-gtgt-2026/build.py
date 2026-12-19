#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#b98a5a"; INK="#2b2118"; RED="#c0392b"; GR="#1f7a5a"; YL="#ffe66d"; PK="#ffb3c1"; BLU="#a8d8ff"; WH="#fffef8"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad">{body}</div></section>'
def note(cls,col,rot,body,r): return f'<div class="note {cls} r{r}" style="background:{col};transform:rotate({rot}deg)"><i class="pin"></i>{body}</div>'
X=[]
X.append(sc(1,'<div class="hd r1">ĐẠI LÝ THUẾ HƯNG PHÚC · NHẮC HẠN NỘP THUẾ</div><div class="ttl r1">Gia hạn nộp thuế GTGT 2026: <span>2 mốc cần nhớ</span></div>'+
 note("big",YL,-2,'<small>CÁC KỲ THÁNG 6, 7, 8, 9/2026</small><b>Thứ Hai 21/12/2026</b>',1)+note("big",PK,2,'<small>QUÝ III/2026</small><b>Thứ Tư 30/12/2026</b>',1)+'<div class="foot r1">Nghị định 245/2026/NĐ-CP</div>'))
X.append(sc(2,note("mid",WH,-1.5,'<b>Gia hạn = nộp TIỀN thuế muộn hơn</b>Không phải được miễn thuế',2)+note("mid",BLU,1.5,'<b>Tờ khai vẫn nộp đúng kỳ</b>Chỉ lùi hạn nộp tiền',2)+note("mid",PK,-1,'<b>Quá hạn mới chưa nộp</b>Bị tính <u>tiền chậm nộp</u>',2)))
X.append(sc(3,'<div class="hd r3">CÔNG TY CÓ ĐƯỢC GIA HẠN KHÔNG?</div>'+note("mid",YL,-1.5,'<i class="n">1</i>Thuộc <b>43 nhóm ngành</b> (Phụ lục I) <u>hoặc</u> là <b>doanh nghiệp nhỏ, siêu nhỏ</b>',3)+note("mid",BLU,1.5,'<i class="n">2</i>Đã gửi <b>giấy đề nghị gia hạn</b> cho cơ quan thuế <b>trước 02/11/2026</b>',3)+'<div class="warn r3">Gửi sau 02/11/2026 → KHÔNG được gia hạn</div>'))
X.append(sc(4,'<div class="hd r4">QUÁ HẠN MỚI THÌ MẤT BAO NHIÊU?</div>'+note("mid",WH,-1,'<small>VÍ DỤ GIẢ ĐỊNH</small>Thuế GTGT còn nợ <b>110.000.000 đ</b><br>Chậm nộp <b>0,03%</b> mỗi ngày = <b>33.000 đ/ngày</b>',4)+note("res",PK,1.5,'Trễ <b>5 ngày</b><b class="big">165.000 đ</b>',4)+'<div class="warn r4">GTGT khâu nhập khẩu: KHÔNG được gia hạn</div>'))
X.append(sc(5,'<div class="hd r5">BA VIỆC KẾ TOÁN LÀM TRƯỚC THỨ HAI 21/12</div>'+note("mid",YL,-1.5,'<i class="n">1</i><b>Lập bảng tiền thuế</b> từng kỳ, trừ số đã nộp',5)+note("mid",BLU,1.5,'<i class="n">2</i>Báo chủ <b>số tiền cần có</b>, chuyển <b>đầu giờ sáng thứ Hai</b>',5)+note("mid",PK,-1,'<i class="n">3</i>Giữ <b>chứng từ nộp tiền + giấy đề nghị</b> trong một hồ sơ',5)))
X.append(sc(6,'<div class="hd r6">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="ttl r6">Cần hỗ trợ kế toán, quyết toán thuế?</div><div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:radial-gradient(circle at 20% 15%,#c99a68 0,#b98a5a 45%,#a77b4d 100%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:60px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:70px;right:70px;top:170px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:34px}}
.hd{{align-self:center;background:{INK};color:#fff;font-size:34px;font-weight:900;letter-spacing:.05em;padding:14px 28px;border-radius:12px;text-align:center;line-height:1.3}}
.ttl{{font-size:72px;font-weight:900;line-height:1.2;text-align:center;color:#fff;text-shadow:0 4px 0 #00000040}}.ttl span{{color:{YL}}}
.note{{position:relative;border-radius:6px;padding:46px 38px 34px;font-size:48px;line-height:1.35;font-weight:600;box-shadow:0 12px 0 #0000002e,0 18px 30px #00000033}}
.note b{{font-weight:900}}.note small{{display:block;font-size:30px;font-weight:800;letter-spacing:.05em;color:#6b5a48;margin-bottom:8px}}.note u{{text-decoration-color:{RED};font-weight:800}}
.pin{{position:absolute;top:-14px;left:50%;width:34px;height:34px;margin-left:-17px;border-radius:50%;background:{RED};box-shadow:0 5px 0 #00000040}}
.note.big{{text-align:center;padding:50px 30px 40px}}.note.big b{{display:block;font-size:76px;font-weight:900;color:{RED};line-height:1.15}}
.note.mid b{{color:{INK}}}.note .n{{display:inline-flex;width:64px;height:64px;border-radius:50%;background:{RED};color:#fff;align-items:center;justify-content:center;font-style:normal;font-size:40px;font-weight:900;margin-right:16px;vertical-align:middle}}
.note.res{{text-align:center}}.note.res .big{{display:block;font-size:110px;color:{RED};line-height:1.1}}
.warn{{background:{RED};color:#fff;font-size:44px;font-weight:900;text-align:center;border-radius:14px;padding:22px 26px;line-height:1.3;box-shadow:0 8px 0 #00000030}}
.foot{{align-self:center;color:#fff;font-size:34px;font-weight:800;text-shadow:0 3px 0 #00000040}}
.call{{background:{WH};border:5px solid {RED};border-radius:22px;padding:22px 30px;text-align:center;box-shadow:0 8px 0 #00000030}}.call span{{display:block;font-size:28px;font-weight:800;color:#6b5a48}}.call b{{font-size:104px;font-weight:900;color:{RED};line-height:1.1}}
.cta2{{font-size:40px;font-weight:800;background:{INK};color:#fff;border-radius:20px;padding:24px 26px;line-height:1.3;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{YL};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Gia hạn nộp thuế GTGT 2026</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
