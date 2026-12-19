#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#efe4cc"; PAPER="#fffdf7"; INK="#3a2a1f"; RED="#c0392b"; GR="#1f7a5a"; OR="#e08a00"; MU="#8a7660"
def sheet(head, sub, body): return f'<div class="sheet"><div class="ring a"></div><div class="ring b"></div><div class="band"><span>{head}</span><small>{sub}</small></div><div class="inner">{body}</div></div>'
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div>{body}</section>'
def grid(k):
    cells=""
    for d in range(1,17):
        cls="on" if d<=k else ""
        cells+=f'<i class="{cls}">{d}</i>'
    return f'<div class="grid">{cells}</div>'
X=[]
X.append(sc(1,sheet("THÁNG 3/2027","ĐẠI LÝ THUẾ HƯNG PHÚC · TIN BẢO HIỂM XÃ HỘI",'''<div class="q r1">Nghỉ ốm từ <span class="o">14 ngày làm việc</span> trong tháng, công ty có phải đóng BHXH tháng đó không?</div>
<div class="ans r1"><b>Không phải đóng</b><span>nhưng có <u>2 trường hợp ngoại lệ</u></span></div>
<div class="chip r1">Luật số 53/2026/QH16 · hiệu lực từ 01/03/2027</div>''')))
X.append(sc(2,sheet("CÁCH ĐẾM","Chỉ đếm ngày làm việc, trong cùng một tháng",'''<div class="lbl r2">Mỗi ô tô màu là 1 ngày làm việc nghỉ ốm</div><div class="r2">'''+grid(14)+'''</div>
<div class="two r2"><div class="box g"><b>Từ 14 ngày trở lên</b>Công ty và nhân viên <b>không đóng</b> BHXH tháng đó</div><div class="box"><b>Dưới 14 ngày</b>Đóng <b>bình thường</b></div></div>
<div class="small r2">Không cộng dồn hai tháng</div>''')))
X.append(sc(3,sheet("HAI NGOẠI LỆ","Nghỉ ốm từ 14 ngày nhưng VẪN PHẢI ĐÓNG",'''<div class="ex r3"><i>1</i><div>Tháng đó là <b>tháng đầu đi làm</b> hoặc <b>tháng đầu đi làm lại</b></div></div>
<div class="ex r3"><i>2</i><div>Công ty và nhân viên <b>thỏa thuận cùng đóng</b></div></div>
<div class="tag r3">VÍ DỤ GIẢ ĐỊNH</div>
<div class="nam r3"><b>Anh Nam</b> vào làm <b>02/03/2027</b>, nghỉ ốm <b>15 ngày</b> làm việc<div class="res">Tháng 3 là tháng đầu → công ty <b>vẫn đóng</b></div></div>''')))
X.append(sc(4,sheet("NẾU PHẢI ĐÓNG","Ví dụ giả định, tổng tỷ lệ 31,8%",'''<div class="row r4"><span>Lương đóng BHXH</span><b>15.000.000 đ</b></div>
<div class="row r4"><span>Nhân viên (10,5%)</span><b>1.575.000 đ</b></div>
<div class="row r4"><span>Công ty (21,3%)</span><b>3.195.000 đ</b></div>
<div class="row tot r4"><span>Tổng mỗi tháng</span><b>4.770.000 đ</b></div>
<div class="note r4">Tháng được miễn đóng thì <b>cả hai phần</b> đều không phải đóng</div>''')))
X.append(sc(5,sheet("KẾ TOÁN NÊN GIỮ","Để hồ sơ BHXH không bị hỏi lại",'''<div class="ck r5"><i>✓</i><div><b>Giấy nghỉ ốm</b> của nhân viên</div></div>
<div class="ck r5"><i>✓</i><div><b>Bảng chấm công</b> từng tháng</div></div>
<div class="ck r5"><i>✓</i><div><b>Ngày vào làm</b> của nhân viên</div></div>
<div class="ck r5"><i>✓</i><div>Thỏa thuận cùng đóng: <b>lập văn bản, có chữ ký</b></div></div>''')))
X.append(sc(6,sheet("LIÊN HỆ","ĐẠI LÝ THUẾ HƯNG PHÚC",'''<div class="h r6">Cần hỗ trợ kế toán, quyết toán thuế?</div>
<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div>
<div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>''')))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:{BG}}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:60px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.sheet{{position:absolute;left:60px;right:60px;top:150px;bottom:300px;background:{PAPER};border-radius:28px;box-shadow:0 14px 0 #00000022;overflow:hidden;display:flex;flex-direction:column}}
.ring{{position:absolute;top:-22px;width:44px;height:70px;border-radius:22px;background:{INK};z-index:4}}.ring.a{{left:230px}}.ring.b{{right:230px}}
.band{{background:{RED};color:#fff;padding:54px 40px 26px;text-align:center}}.band span{{display:block;font-size:68px;font-weight:900;letter-spacing:.04em}}.band small{{display:block;font-size:27px;font-weight:700;opacity:.92;margin-top:8px;letter-spacing:.03em}}
.inner{{flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px;padding:30px 44px}}
.q{{font-size:60px;font-weight:800;line-height:1.28}}.q .o{{color:{RED}}}
.ans{{background:{GR};color:#fff;border-radius:24px;padding:24px 30px;text-align:center}}.ans b{{display:block;font-size:76px;font-weight:900}}.ans span{{font-size:42px;font-weight:600}}.ans u{{text-decoration-color:#ffe08a;color:#ffe08a;font-weight:800}}
.chip{{border:4px solid {RED};color:{RED};border-radius:40px;padding:14px 26px;font-size:34px;font-weight:800;text-align:center;line-height:1.3}}
.lbl{{font-size:34px;font-weight:700;color:{MU};text-align:center}}
.grid{{display:grid;grid-template-columns:repeat(8,1fr);gap:10px}}.grid i{{font-style:normal;text-align:center;padding:16px 0;border-radius:12px;background:#f0e9d9;color:{MU};font-size:36px;font-weight:800}}.grid i.on{{background:{RED};color:#fff}}
.two{{display:flex;gap:18px}}.box{{flex:1;background:#f6f0e2;border-radius:20px;padding:22px 22px;font-size:38px;line-height:1.3;font-weight:600}}.box b{{display:block;font-size:42px;font-weight:900;margin-bottom:6px;color:{INK}}}.box.g{{background:{GR};color:#fff}}.box.g b{{color:#ffe08a;display:inline}}
.small{{font-size:34px;font-weight:700;color:{MU};text-align:center}}
.ex{{display:flex;gap:22px;align-items:center;background:#f6f0e2;border-radius:22px;padding:24px 26px;font-size:46px;line-height:1.3;font-weight:600}}.ex i{{flex:none;width:72px;height:72px;border-radius:50%;background:{RED};color:#fff;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:44px;font-weight:900}}.ex b{{color:{RED}}}
.tag{{align-self:flex-start;font-size:30px;font-weight:900;letter-spacing:.05em;background:{OR};color:#fff;padding:10px 22px;border-radius:30px}}
.nam{{font-size:44px;line-height:1.35;font-weight:600;border:5px dashed {OR};border-radius:22px;padding:22px 26px}}.nam b{{color:{INK};font-weight:900}}.res{{margin-top:14px;background:{GR};color:#fff;border-radius:16px;padding:16px 20px;font-size:44px;font-weight:700}}.res b{{color:#ffe08a}}
.row{{display:flex;justify-content:space-between;align-items:center;background:#f6f0e2;border-radius:18px;padding:22px 28px;font-size:42px;font-weight:600}}.row b{{font-size:48px;font-weight:900}}.row.tot{{background:{RED};color:#fff}}.row.tot b{{font-size:56px}}
.note{{font-size:42px;font-weight:700;text-align:center;border:5px solid {GR};border-radius:18px;padding:18px;line-height:1.3}}.note b{{color:{GR}}}
.ck{{display:flex;gap:22px;align-items:center;background:#f6f0e2;border-radius:20px;padding:26px 28px;font-size:46px;font-weight:600;line-height:1.3}}.ck i{{flex:none;width:68px;height:68px;border-radius:14px;background:{GR};color:#fff;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:46px;font-weight:900}}.ck b{{font-weight:900}}
.h{{font-size:66px;font-weight:900;line-height:1.2;text-align:center}}
.call{{background:#fff;border:5px solid {RED};border-radius:22px;padding:22px 30px;text-align:center}}.call span{{display:block;font-size:28px;font-weight:800;color:{MU}}}.call b{{font-size:104px;font-weight:900;color:{RED};line-height:1.1}}
.cta2{{font-size:40px;font-weight:800;background:{INK};color:#fff;border-radius:20px;padding:24px 26px;line-height:1.3;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RED};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Nghỉ ốm 14 ngày có đóng BHXH không</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
 els.forEach((e,k)=>tl.fromTo(e,{{y:34,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},S[i]+(i>0?.22:.12)+k*(i==3?1.6:i==2?1.9:.95)));
 if(i<N-1) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
