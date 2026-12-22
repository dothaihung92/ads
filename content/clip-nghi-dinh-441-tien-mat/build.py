#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#d9d4c7"; INK="#1d1d1d"; RD="#c0392b"; GR="#1f7a5a"; MU="#6b665a"
def sc(n,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="rc">{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,'<div class="hd r1">ĐẠI LÝ THUẾ HƯNG PHÚC<br>BIÊN NHẬN TIN THUẾ</div><div class="dash r1"></div><div class="ttl r1">Trả tiền mặt từ 5 triệu: khi nào <span>VẪN ĐƯỢC TRỪ</span> chi phí thuế TNDN?</div><div class="dash r1"></div>'+ln("sm","Nghị định 441/2026/NĐ-CP · ngoại lệ mới, có lợi cho doanh nghiệp",1)))
X.append(sc(2,'<div class="hd r2">ĐIỀU KIỆN CHUNG</div><div class="dash r2"></div>'+ln("big","Người nhận tiền <b>đang ở</b> địa bàn kinh tế - xã hội <b>khó khăn</b> hoặc <b>đặc biệt khó khăn</b>",2)+ln("sm","Tính tại lúc công ty trả tiền · danh sách theo Nghị định 96/2026/NĐ-CP",2)))
X.append(sc(3,'<div class="hd r3">3 KHOẢN CHI ĐƯỢC NGOẠI LỆ</div><div class="dash r3"></div>'+ln("it",'<i>1</i><div>Mua hàng của hộ, cá nhân <b>theo bảng kê</b></div>',3)+ln("it",'<i>2</i><div><b>Lương, tiền công, thưởng</b> cho người lao động<small>Phải <b>vừa làm việc vừa ở</b> địa bàn khó khăn</small></div>',3)+ln("it",'<i>3</i><div><b>Tiền lãi</b> quỹ tín dụng nhân dân, tổ chức tài chính vi mô trả cho cá nhân</div>',3)))
X.append(sc(4,'<div class="hd r4">VÍ DỤ GIẢ ĐỊNH</div><div class="dash r4"></div>'+ln("row","<span>10 công nhân x 8 triệu x 12 tháng</span><b>960 triệu</b>",4)+ln("row","<span>Thuế suất TNDN</span><b>20%</b>",4)+'<div class="dash r4"></div>'+ln("row tot","<span>THUẾ GIẢM</span><b>192 triệu</b>",4)+ln("sm","So với khi khoản lương tiền mặt này bị loại khỏi chi phí",4)))
X.append(sc(5,'<div class="hd r5">LƯU Ý</div><div class="dash r5"></div>'+ln("it",'<i>!</i><div>Ngoại lệ chỉ bỏ điều kiện <b>không dùng tiền mặt</b></div>',5)+ln("it",'<i>!</i><div><b>Hồ sơ lương, bảng kê, chứng từ</b> vẫn phải đủ</div>',5)+ln("it",'<i>!</i><div>Trước khi khóa sổ: soát các khoản <b>tiền mặt từ 5 triệu</b> đã trả trong <b>năm 2026</b></div>',5)))
X.append(sc(6,'<div class="hd r6">ĐẠI LÝ THUẾ HƯNG PHÚC</div><div class="dash r6"></div><div class="ttl r6">Cần hỗ trợ kế toán, quyết toán thuế?</div><div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans Mono','Noto Sans Mono','DejaVu Sans',monospace;color:{INK};background:{BG}}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:90px;right:90px;top:120px;bottom:240px;display:flex;align-items:center}}
.rc{{width:100%;background:#fffef9;padding:56px 46px;display:flex;flex-direction:column;gap:26px;box-shadow:0 14px 0 #00000026,0 22px 40px #0000002e;-webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) bottom/36px 100% repeat-x;position:relative;padding-bottom:70px}}
.hd{{text-align:center;font-size:34px;font-weight:800;letter-spacing:.06em;line-height:1.35}}
.dash{{border-top:5px dashed {INK}88}}
.ttl{{font-size:60px;font-weight:800;line-height:1.28;text-align:center}}.ttl span{{color:{RD}}}
.ln{{font-size:42px;line-height:1.4;font-weight:600}}.ln b{{font-weight:900;color:{RD}}}
.big{{font-size:52px;line-height:1.35;text-align:center}}
.sm{{font-size:32px;color:{MU};text-align:center;line-height:1.4;font-weight:600}}
.it{{display:flex;gap:20px;align-items:flex-start;font-size:42px;line-height:1.35}}.it i{{flex:none;width:62px;height:62px;background:{INK};color:#fff;border-radius:6px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:40px}}.it small{{display:block;font-size:34px;color:{MU};margin-top:6px;font-weight:600}}
.row{{display:flex;justify-content:space-between;gap:16px;font-size:38px;line-height:1.3}}.row b{{font-size:48px;white-space:nowrap}}.row.tot{{font-size:46px;font-weight:900;color:{GR}}}.row.tot b{{font-size:68px;color:{GR}}}
.call{{border:5px solid {INK};padding:20px 24px;text-align:center}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:84px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Nghị định 441/2026 tiền mặt địa bàn khó khăn</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
