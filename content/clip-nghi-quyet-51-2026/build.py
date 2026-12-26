#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#1c2430"; INK="#101722"; GRN="#22a65a"; RED="#d33a2f"; YEL="#f2b705"; MU="#6b7a90"; WH="#f4f6fa"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="lab">{lab}</div><div class="col">{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def lt(col,body,r): return f'<div class="lt r{r}"><i class="{col}"></i><div>{body}</div></div>'
X=[]
X.append(sc(1,ln("ttl","Công ty <span>bỏ địa chỉ</span> còn nợ thuế: giám đốc có được xuất cảnh không?",1)+ln("sm","Nghị quyết 51/2026/NQ-CP · hiệu lực từ 25/12/2026 · tạm ngưng đến hết 30/6/2028",1),"TIN THUẾ MỚI"))
X.append(sc(2,lt("g","Công ty bị thông báo <b>không còn hoạt động tại địa chỉ</b>, nợ gốc <b>dưới 500 triệu</b>: được tạm ngưng",2)+lt("g","Hộ, cá nhân kinh doanh: nợ gốc <b>dưới 50 triệu</b>",2)+ln("sm","Nợ gốc = thuế còn thiếu, không tính tiền chậm nộp và tiền phạt",2),"ĐƯỢC TẠM NGƯNG"))
X.append(sc(3,lt("y","Tạm ngưng <b>không phải xóa nợ</b>: nợ thuế vẫn phải nộp",3)+lt("r","Công ty đang hoạt động, nợ lớn: <b>theo quy định cũ</b>",3)+lt("r","Nợ gốc <b>từ 500 triệu</b> trở lên: chưa được tạm ngưng",3),"LƯU Ý"))
X.append(sc(4,ln("hd","NGƯỜI VIỆT ĐỊNH CƯ Ở NƯỚC NGOÀI",4)+lt("g","Nợ gốc <b>dưới 50 triệu</b>: tạm ngưng đến hết 30/6/2028",4)+lt("y","Từ 50 triệu trở lên: tạm ngưng <b>180 ngày</b> từ 25/12/2026 để cơ quan thuế rà soát",4),"ĐỊNH CƯ"))
X.append(sc(5,ln("hd","CÓ LỊCH BAY, TUẦN NÀY LÀM GÌ?",5)+lt("g","Xem trạng thái <b>mã số thuế</b> các công ty đứng tên",5)+lt("g","Tách <b>nợ gốc</b> khỏi tiền phạt, chậm nộp",5)+lt("g","Kiểm tra thông báo tạm hoãn <b>đã hủy chưa</b> (eTax Mobile)",5)+ln("sm","Đừng ra sân bay chỉ vì đọc tin",5),"VIỆC CẦN LÀM"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{WH};background:linear-gradient(180deg,#26324a,{BG} 60%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{YEL};color:{INK};padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;flex-direction:column;justify-content:center;gap:28px}}
.lab{{align-self:flex-start;background:{YEL};color:{INK};border-radius:12px;padding:12px 30px;font-size:34px;font-weight:900;letter-spacing:.08em}}
.col{{display:flex;flex-direction:column;gap:26px}}
.hd{{font-size:36px;font-weight:900;color:{YEL};line-height:1.3}}
.ttl{{font-size:60px;font-weight:900;line-height:1.25}}.ttl span{{color:{YEL}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}
.sm{{font-size:33px;color:#aab6c8;line-height:1.4;font-weight:600}}
.lt{{display:flex;gap:26px;align-items:center;background:#27334a;border-radius:22px;padding:26px 28px;font-size:42px;line-height:1.35;border:3px solid #3a4a66}}.lt b{{color:{YEL};font-weight:900}}
.lt i{{flex:none;width:76px;height:76px;border-radius:50%;box-shadow:0 0 0 8px #0e141f,0 0 30px currentColor}}.lt i.g{{background:{GRN};color:{GRN}}}.lt i.y{{background:{YEL};color:{YEL}}}.lt i.r{{background:{RED};color:{RED}}}
.call{{border:5px solid {YEL};border-radius:18px;padding:20px 24px;text-align:center;background:#27334a}}.call span{{display:block;font-size:26px;font-weight:800;color:#aab6c8}}.call b{{font-size:88px;font-weight:900;color:{YEL};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{YEL};color:{INK};border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{YEL};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Nghị quyết 51/2026</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
