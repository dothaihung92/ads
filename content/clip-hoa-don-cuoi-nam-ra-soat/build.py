#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#0f1b2e"; INK="#eef3fb"; AC="#e4b43a"; AC2="#ff6b5e"

def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="bd"><div class="lab">{lab}</div>{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def cd(col,day,txt,r): return f'<div class="cd {col} r{r}"><span>{day}</span><div>{txt}</div></div>'
def it(n,txt,r): return ln("it",f'<i>{n}</i><div>{txt}</div>',r)
def row(l,v,r): return ln("row",f'<span>{l}</span><b>{v}</b>',r)
CTA=lambda r: ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",r)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",r)+'<div class="call r'+str(r)+'"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r'+str(r)+'">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'
X=[]
X.append(sc(1,ln("ttl","Cục Thuế theo dõi chặt <span>hóa đơn cuối năm</span>",1)+ln("ln","Số hóa đơn <b>tăng đột biến</b> trước khi thuế GTGT <b>8%</b> kết thúc; từ 01/01 nhóm này trở lại <b>10%</b>",1),"KIỂM TRA"))
X.append(sc(2,ln("hd","CƠ QUAN THUẾ SẼ",2)+it(1,"<b>Đối chiếu dữ liệu</b>, tìm công ty có hóa đơn tăng vọt",2)+it(2,"<b>Xử lý nghiêm</b> ghi sai thuế suất, hóa đơn không có thật",2)+ln("sm","Nhiều hóa đơn chưa phải vi phạm, nhưng phải có giấy tờ chứng minh hàng đã giao",2),"SOI GÌ"))
X.append(sc(3,ln("hd","NGHỊ ĐỊNH 254: NGÀY LẬP HÓA ĐƠN",3)+cd("b","Hàng hóa","Ngày giao quyền sở hữu hoặc quyền sử dụng",3)+cd("b","Dịch vụ","Chưa thu tiền: ngày làm xong. Thu trước: ngày thu tiền",3)+cd("b","Xây lắp","Ngày nghiệm thu, bàn giao",3),"NGÀY LẬP"))
X.append(sc(4,ln("hd","BÌNH MINH: 31/12 LẬP 40 BỘ BÀN GHẾ, THUẾ 8%",4)+row("Kho mới giao","25 bộ",4)+ln("no","<b>15 bộ</b> giao ngày 05/01: phải lập hóa đơn ngày đó, thuế <b>10%</b>",4),"VÍ DỤ GIẢ ĐỊNH"))
X.append(sc(5,ln("hd","LẬP NGÀY 31/12 MÀ CHƯA KÝ SỐ",5)+it(1,"Ký và gửi chậm nhất <b>ngày làm việc tiếp theo</b>: thứ Hai 04/01 nếu nghỉ cuối tuần",5)+it(2,"Người bán vẫn khai theo <b>ngày lập</b>",5)+it(3,"Bên mua chỉ nhận hóa đơn cho hàng <b>đã nhận thật</b>",5),"KÝ SỐ"))
X.append(sc(6,CTA(6),"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0f1b2e}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:#eef3fb;background:#0f1b2eFILL}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:#e4b43a;color:#1a1400;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.bd{{position:relative;width:100%;background:#16263f;border:3px solid #e4b43a;border-radius:22px;padding:70px 34px 44px;display:flex;flex-direction:column;gap:24px;box-shadow:0 0 0 8px #e4b43a22,0 20px 40px #00000066;}}
.lab{{position:absolute;left:30px;top:-26px;background:#e4b43a;color:#1a1400;border-radius:12px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.hd{{font-size:36px;font-weight:900;color:#e4b43a;line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span,.ttl b{{color:#e4b43a2}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:#e4b43a}}
.sm{{font-size:33px;color:#9fb0c8;line-height:1.4;font-weight:600}}.sm b{{color:#e4b43a2}}
.no{{background:#4a2228;border-left:14px solid #e4b43a2;border-radius:10px;padding:20px 24px}}.ok{{background:#1c3f33;border-left:14px solid #5fd6a4;border-radius:10px;padding:20px 24px}}.ok b{{color:#5fd6a4}}.no b{{color:#e4b43a2}}
.cd{{display:flex;gap:20px;align-items:center;background:#1f3556;border-radius:18px;padding:20px 22px;font-size:40px;line-height:1.3;border-left:16px solid #e4b43a}}.cd span{{flex:none;background:#e4b43a;color:#1a1400;border-radius:12px;padding:10px 16px;font-weight:900;font-size:34px;min-width:200px;text-align:center}}.cd b{{color:#e4b43a}}
.cd.o{{border-left-color:#e4b43a2}}.cd.o span{{background:#e4b43a2;color:#fff}}
.it{{display:flex;gap:20px;align-items:center;font-size:40px;line-height:1.3;background:#1f3556;border-radius:16px;padding:16px 22px}}.it i{{flex:none;width:56px;height:56px;background:#e4b43a;color:#1a1400;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:34px}}.it b{{color:#e4b43a}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#1f3556;border-radius:12px;padding:20px 24px;font-size:36px;border-left:14px solid #e4b43a}}.row b{{font-size:50px;font-weight:900;color:#e4b43a2;white-space:nowrap}}
.call{{border:5px solid #e4b43a;border-radius:18px;padding:20px 24px;text-align:center;background:#1f3556}}.call span{{display:block;font-size:26px;font-weight:800;color:#9fb0c8}}.call b{{font-size:88px;font-weight:900;color:#e4b43a2;line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:#e4b43a;color:#1a1400;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:#e4b43a2;z-index:5}}
'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Hóa đơn cuối năm bị rà soát</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
