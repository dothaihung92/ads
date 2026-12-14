#!/usr/bin/env python3
"""Dựng index.html (phong cách POSTER ĐẾM NGƯỢC: nền vàng, viền đen dày, thẻ dán có bóng lệch) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
Y="#ffd60a"; K="#111111"; W="#ffffff"; RD="#ff3b30"; GR="#12a150"; BL="#2457ff"; GY="#b9b49a"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div>{body}</section>'
rows=[("VÙNG I",5.31,5.70,"5.700.000","+390.000"),("VÙNG II",4.73,5.08,"5.080.000","+350.000"),("VÙNG III",4.14,4.45,"4.450.000","+310.000"),("VÙNG IV",3.70,4.04,"4.040.000","+340.000")]
def rowhtml(i,r):
    n,o,nw,txt,inc=r; wo=o/6.0*100; wn=nw/6.0*100
    return f'''<div class="vz r2"><div class="vh"><b>{n}</b><span class="inc">{inc}</span></div>
<div class="bar"><div class="b0" style="width:{wo:.1f}%"></div></div>
<div class="bar"><div class="b1 nb{i}" style="width:{wn:.1f}%"><span>{txt}</span></div></div></div>'''
X=[]
X.append(sc(1,'''<div class="pad c"><div class="tag r1">TIN TIỀN LƯƠNG</div>
<div class="bignum r1" id="bn">18</div><div class="unit r1">NGÀY NỮA</div>
<div class="title r1">Lương tối thiểu vùng TĂNG từ 01/01/2027</div>
<div class="sticker r1">Nghị định 399/2026/NĐ-CP</div></div>'''))
X.append(sc(2,'<div class="pad"><div class="tag r2">MỨC MỖI THÁNG (ĐỒNG) · XÁM: 2026 · ĐEN: TỪ 01/01/2027</div>'+"".join(rowhtml(i,r) for i,r in enumerate(rows))+'</div>'))
X.append(sc(3,'''<div class="pad"><div class="tag r3">VÙNG NÀO ÁP DỤNG?</div>
<div class="flow r3"><div class="fs">Địa chỉ nơi công ty hoạt động</div><i>↓</i><div class="fs">Tìm <b>phường, xã</b> trong <b>Phụ lục</b> của nghị định</div><i>↓</i><div class="fs hl">Vùng I, II, III hoặc IV</div></div>
<div class="warn r3"><b>Có chi nhánh ở nơi khác?</b><br>Chi nhánh áp dụng mức của <b>địa bàn đó</b></div></div>'''))
X.append(sc(4,'''<div class="pad"><div class="tag r4">VÍ DỤ · CÔNG TY VÙNG I · 10 NGƯỜI</div>
<div class="math r4"><div class="m1">390.000 <small>đ/người</small></div><div class="op">× 10 người</div><div class="m2">3.900.000 <small>đ/tháng</small></div></div>
<div class="math r4"><div class="op">× 12 tháng</div><div class="m3" id="m3">46.800.000 <small>đồng/năm</small></div></div>
<div class="note r4">Số người và mức lương là giả định để minh họa</div></div>'''))
X.append(sc(5,'''<div class="pad"><div class="tag r5">VIỆC CẦN LÀM TRƯỚC 01/01</div>
<div class="st r5"><i>1</i><div>Tra <b>vùng</b> của công ty và chi nhánh</div></div>
<div class="st r5"><i>2</i><div>Lập danh sách người <b>lương thấp nhất</b></div></div>
<div class="st r5"><i>3</i><div>Tính <b>tiền lương trả thêm</b></div></div>
<div class="st r5"><i>4</i><div>Sửa <b>hợp đồng</b> và quy chế lương</div></div>
<div class="st r5"><i>5</i><div>Kiểm tra <b>bảng lương</b> kỳ đầu năm</div></div></div>'''))
X.append(sc(6,'''<div class="pad c"><div class="tag r8">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="h r8">Cần hỗ trợ kế toán, quyết toán thuế?</div>
<img class="r8 ph" src="assets/anh.jpg"/>
<div class="sticker r8 big"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div>
<div class="cta2 r8">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div></div>'''))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{Y}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{K};background:{Y};
background-image:repeating-linear-gradient(135deg,transparent 0,transparent 38px,#00000010 38px,#00000010 76px)}}
.clip{{position:absolute;inset:0}}
.pad{{position:absolute;left:64px;right:64px;top:170px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:30px;z-index:2}}
.pad.c{{align-items:center;text-align:center}}
.cnt{{position:absolute;right:56px;top:66px;font-size:30px;font-weight:900;background:{K};color:{Y};padding:6px 16px;border-radius:8px;z-index:3}}
.tag{{align-self:flex-start;font-size:30px;font-weight:900;letter-spacing:.04em;background:{K};color:{Y};padding:10px 20px;border-radius:8px;line-height:1.25}}
.pad.c .tag{{align-self:center}}
.bignum{{font-size:420px;font-weight:900;line-height:.9;letter-spacing:-.04em;-webkit-text-stroke:0;text-shadow:12px 12px 0 {W}}}
.unit{{font-size:84px;font-weight:900;letter-spacing:.06em;margin-top:-10px}}
.title{{font-size:68px;font-weight:900;line-height:1.15}}
.h{{font-size:66px;font-weight:900;line-height:1.2}}
.sticker{{background:{W};border:6px solid {K};border-radius:14px;padding:18px 30px;font-size:44px;font-weight:900;box-shadow:12px 12px 0 {K}}}
.sticker.big{{display:flex;flex-direction:column;gap:6px;width:100%}}.sticker.big span{{font-size:28px;letter-spacing:.04em}}.sticker.big b{{font-size:104px;line-height:1.05;color:{RD}}}
.vz{{background:{W};border:6px solid {K};border-radius:14px;padding:16px 22px;box-shadow:10px 10px 0 {K};display:flex;flex-direction:column;gap:8px}}
.vh{{display:flex;justify-content:space-between;align-items:center}}.vh b{{font-size:44px;font-weight:900}}.inc{{font-size:40px;font-weight:900;color:{W};background:{GR};padding:2px 16px;border-radius:8px}}
.bar{{height:44px;background:#eee;border-radius:6px;overflow:hidden}}
.b0{{height:100%;background:{GY}}}
.b1{{height:100%;background:{K};color:{Y};display:flex;align-items:center;justify-content:flex-end;padding-right:14px;font-size:34px;font-weight:900;white-space:nowrap;overflow:hidden}}
.flow{{display:flex;flex-direction:column;gap:6px;align-items:stretch}}.flow i{{font-style:normal;font-size:50px;font-weight:900;text-align:center;line-height:1}}
.fs{{background:{W};border:6px solid {K};border-radius:14px;padding:22px 26px;font-size:42px;font-weight:700;box-shadow:8px 8px 0 {K};line-height:1.25}}
.fs.hl{{background:{K};color:{Y};font-weight:900}}
.warn{{background:{RD};color:{W};border:6px solid {K};border-radius:14px;padding:22px 26px;font-size:42px;font-weight:700;line-height:1.3;box-shadow:8px 8px 0 {K}}}
.math{{display:flex;align-items:center;gap:18px;flex-wrap:wrap}}
.m1,.m2,.m3{{background:{W};border:6px solid {K};border-radius:14px;padding:18px 24px;font-size:70px;font-weight:900;box-shadow:8px 8px 0 {K};line-height:1.05}}
.m3{{background:{K};color:{Y};font-size:92px}}.m1 small,.m2 small,.m3 small{{font-size:30px;font-weight:700}}
.op{{font-size:46px;font-weight:900;background:{Y};border:5px dashed {K};border-radius:12px;padding:8px 16px}}
.note{{font-size:34px;font-weight:700}}
.st{{display:flex;gap:22px;align-items:center;background:{W};border:6px solid {K};border-radius:14px;padding:16px 24px;font-size:44px;font-weight:600;line-height:1.25;box-shadow:8px 8px 0 {K}}}
.st i{{flex:none;width:72px;height:72px;border-radius:50%;background:{K};color:{Y};display:flex;align-items:center;justify-content:center;font-style:normal;font-size:46px;font-weight:900}}
.cta2{{font-size:40px;font-weight:900;background:{K};color:{Y};border-radius:12px;padding:22px 26px;line-height:1.3}}
.ph{{width:400px;border-radius:12px;border:6px solid {K};display:block;box-shadow:10px 10px 0 {K}}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{K};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Lương tối thiểu vùng 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
 els.forEach((e,k)=>tl.fromTo(e,{{y:34,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},(i==1&&k>0)?SP[1]+.3+(k-1)*(LN[1]-1.0)/4:S[i]+(i>0?.22:.12)+k*.4));
 if(i<N-1) tl.to(sec,{{opacity:0,y:-18,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
document.querySelectorAll('.b1').forEach((e,k)=>{{const w=e.style.width;tl.fromTo(e,{{width:'0%'}},{{width:w,duration:.8,ease:'power2.out'}},SP[1]+.55+k*(LN[1]-1.0)/4);}});
tl.fromTo('#bn',{{scale:1.25}},{{scale:1,duration:.6,ease:'power3.out'}},S[0]+.2);
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
