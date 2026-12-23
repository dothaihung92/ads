#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#0f2a4a"; INK="#12233a"; OR="#f59e0b"; RD="#c0392b"; GR="#1f7a5a"; MU="#6b7a90"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="tk"><div class="th"><span>BOARDING PASS</span><b>{lab}</b></div><div class="tbd">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("ttl","Công ty nợ thuế đến mốc nào thì giám đốc <span>bị tạm hoãn xuất cảnh?</span>",1)+ln("sm","Nghị định 252/2026/NĐ-CP · chỉ nợ thuế thôi thì chưa đủ",1),"TIN THUẾ"))
X.append(sc(2,ln("hd","CÔNG TY ĐANG HOẠT ĐỘNG: ĐỦ CẢ 3 ĐIỀU KIỆN",2)+ln("it",'<i>1</i><div>Nợ từ <b>500 triệu đồng</b></div>',2)+ln("it",'<i>2</i><div>Khoản nợ <b>quá hạn từ 120 ngày</b></div>',2)+ln("it",'<i>3</i><div>Công ty thuộc diện <b>bị cưỡng chế</b></div>',2)+ln("sm","Thiếu một điều kiện thì chưa thuộc trường hợp này",2),"ĐIỀU KIỆN"))
X.append(sc(3,ln("hd","TRƯỚC KHI CHẶN",3)+ln("step","<b>Cảnh báo trước</b> qua tài khoản thuế điện tử",3)+ln("step","<b>30 ngày</b> để xử lý: nợ xuống dưới ngưỡng thì thôi",3)+ln("step","Nợ vẫn từ ngưỡng: <b>thông báo tạm hoãn</b>, xuất nhập cảnh thực hiện ngay trong ngày",3),"CÁC BƯỚC"))
X.append(sc(4,ln("hd","CÔNG TY BỎ ĐỊA CHỈ ĐĂNG KÝ",4)+ln("big","<b>120 ngày</b> kể từ ngày có thông báo công ty không hoạt động tại địa chỉ",4)+ln("ln","Chưa khôi phục hoặc chấm dứt mã số thuế: người đại diện thuộc diện bị tạm hoãn",4)+ln("sm","Trường hợp này không xét ngưỡng 500 triệu",4),"TRƯỜNG HỢP KHÁC"))
X.append(sc(5,ln("hd","KHÔNG CẦN TRẢ HẾT NỢ MỚI ĐƯỢC GỠ",5)+ln("row","<span>Ví dụ giả định: nợ</span><b>520 triệu</b>",5)+ln("row","<span>Nộp thêm</span><b>30 triệu</b>",5)+ln("row tot","<span>Còn nợ, dưới ngưỡng 500 triệu</span><b>490 triệu</b>",5)+ln("sm","Nợ còn lại dưới ngưỡng thì cơ quan thuế hủy tạm hoãn",5),"GỠ TẠM HOÃN"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:radial-gradient(circle at 70% 10%,#1d4a7a,{BG} 65%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{OR};color:{INK};padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:60px;right:60px;top:130px;bottom:250px;display:flex;align-items:center}}
.tk{{width:100%;background:#fffdf6;border-radius:30px;overflow:hidden;box-shadow:0 14px 0 #00000040,0 26px 50px #00000055}}
.th{{background:{OR};display:flex;justify-content:space-between;align-items:center;padding:24px 36px;color:{INK}}}.th span{{font-size:30px;font-weight:900;letter-spacing:.14em}}.th b{{font-size:34px;font-weight:900}}
.tbd{{padding:40px 40px 52px;display:flex;flex-direction:column;gap:26px;border-top:6px dashed #0f2a4a33}}
.hd{{font-size:34px;font-weight:900;color:{RD};letter-spacing:.03em;line-height:1.3}}
.ttl{{font-size:62px;font-weight:900;line-height:1.25}}.ttl span{{color:{RD}}}
.ln{{font-size:44px;line-height:1.35;font-weight:600}}.ln b{{font-weight:900;color:{RD}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}
.it{{display:flex;gap:20px;align-items:center;font-size:46px;line-height:1.3;background:#f3ecdb;border-radius:16px;padding:22px 24px}}.it i{{flex:none;width:64px;height:64px;background:{INK};color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:40px}}
.step{{background:#f3ecdb;border-left:12px solid {OR};border-radius:12px;padding:22px 26px;font-size:42px;line-height:1.35}}
.big{{font-size:50px;line-height:1.35;background:#fde8e6;border-radius:16px;padding:26px 28px}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:16px;font-size:38px;border-bottom:3px dashed #0f2a4a33;padding:14px 4px}}.row b{{font-size:52px;font-weight:900;white-space:nowrap}}
.row.tot{{border:5px solid {GR};border-radius:14px;padding:18px 22px;color:{GR}}}.row.tot b{{font-size:64px;color:{GR}}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{OR};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Tạm hoãn xuất cảnh do nợ thuế</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
