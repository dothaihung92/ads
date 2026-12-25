#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#f6efe0"; INK="#1d1a14"; RD="#c62828"; GR="#1f7a5a"; MU="#7b6f58"; TG="#fffaf0"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="str"></div><div class="tg"><div class="hole"></div><div class="lab">{lab}</div><div class="bd">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("ttl","Thuế GTGT 2027: hàng đang được giảm <span>trở lại 10%</span> từ 01/01",1)+ln("pr","<s>8%</s><i>→</i><b>10%</b>",1)+ln("sm","Bộ Tài chính, 22/12/2026: không tiếp tục giảm trong năm 2027",1),"THẺ GIÁ 2027"))
X.append(sc(2,ln("hd","MỨC NÀO ĐỔI, MỨC NÀO GIỮ",2)+ln("row","<span>Hàng đang được giảm</span><b>8% → 10%</b>",2)+ln("row k","<span>Nhóm vẫn chịu 10% từ trước</span><b>10%</b>",2)+ln("row k","<span>Thuế 5%, 0%, không chịu thuế</span><b>Không đổi</b>",2),"MỨC THUẾ"))
X.append(sc(3,ln("hd","BƯỚC 1: TÁCH ĐƠN HÀNG THEO NGÀY GIAO",3)+ln("sm","Không theo ngày ký hợp đồng. Ví dụ giả định: 100 bộ bàn ghế",3)+ln("row k","<span>Giao 60 bộ ngày 30/12/2026</span><b>Ghi 8%</b>",3)+ln("row","<span>Giao 40 bộ ngày 05/01/2027</span><b>Ghi 10%</b>",3),"BƯỚC 1"))
X.append(sc(4,ln("hd","BƯỚC 2: HỢP ĐỒNG GHI GIÁ ĐÃ GỒM THUẾ",4)+ln("row k","<span>Giá trọn gói 108 triệu, thuế 8%: người bán được</span><b>100 triệu</b>",4)+ln("row","<span>Thuế 10%: người bán được</span><b>98,18 triệu</b>",4)+ln("sm","Hụt hơn <b>1,8 triệu</b> mỗi 108 triệu. Thống nhất bằng phụ lục hợp đồng trước khi giao hàng",4),"BƯỚC 2"))
X.append(sc(5,ln("hd","BƯỚC 3: ĐỔI THUẾ SUẤT TRÊN PHẦN MỀM",5)+ln("it",'<i>1</i><div>Lọc hàng đang để <b>8%</b></div>',5)+ln("it",'<i>2</i><div>Đặt lịch đổi sang <b>10%</b> từ 01/01/2027</div>',5)+ln("it",'<i>3</i><div>Sửa <b>bảng giá, máy tính tiền</b></div>',5)+ln("it",'<i>4</i><div>Soát hóa đơn <b>tuần đầu năm</b>. Không ghi lùi ngày</div>',5),"BƯỚC 3"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:radial-gradient(circle at 50% 0,#fff8e8,{BG} 70%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{RD};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:100px;bottom:250px;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.str{{width:6px;height:80px;background:{MU}}}
.tg{{position:relative;width:100%;background:{TG};border:6px solid {INK};border-radius:30px;box-shadow:0 14px 0 #00000026,0 24px 40px #00000030;padding:70px 40px 50px}}
.hole{{position:absolute;left:50%;top:18px;margin-left:-22px;width:44px;height:44px;border-radius:50%;background:{BG};border:6px solid {INK}}}
.lab{{position:absolute;right:30px;top:-24px;background:{RD};color:#fff;border-radius:30px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.bd{{display:flex;flex-direction:column;gap:26px}}
.hd{{font-size:36px;font-weight:900;color:{RD};line-height:1.3}}
.ttl{{font-size:60px;font-weight:900;line-height:1.25}}.ttl span{{color:{RD}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{RD}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}.sm b{{color:{INK}}}
.pr{{display:flex;align-items:center;justify-content:center;gap:30px;font-size:110px;font-weight:900}}.pr s{{color:{MU};text-decoration-thickness:10px}}.pr i{{font-style:normal;color:{INK}}}.pr b{{color:{RD}}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fdecea;border-radius:16px;padding:22px 24px;font-size:36px;border-left:14px solid {RD}}}.row b{{font-size:48px;font-weight:900;color:{RD};white-space:nowrap}}.row.k{{background:#e8f4ec;border-left-color:{GR}}}.row.k b{{color:{GR}}}
.it{{display:flex;gap:20px;align-items:center;font-size:42px;line-height:1.3;background:#f3ede0;border-radius:16px;padding:18px 22px}}.it i{{flex:none;width:58px;height:58px;background:{RD};color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:36px}}.it b{{color:{RD}}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Thuế GTGT 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
