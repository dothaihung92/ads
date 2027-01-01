#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#0f4c5c"; INK="#1d2b2e"; AC="#0f4c5c"; AC2="#c0392b"

def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="bd"><div class="lab">{lab}</div>{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def cd(col,day,txt,r): return f'<div class="cd {col} r{r}"><span>{day}</span><div>{txt}</div></div>'
def it(n,txt,r): return ln("it",f'<i>{n}</i><div>{txt}</div>',r)
def row(l,v,r): return ln("row",f'<span>{l}</span><b>{v}</b>',r)
CTA=lambda r: ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",r)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",r)+'<div class="call r'+str(r)+'"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r'+str(r)+'">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'
X=[]
X.append(sc(1,ln("ttl","Công ty FDI có được <span>miễn hồ sơ giao dịch liên kết</span>?",1)+ln("ln","Được, nếu đạt điều kiện. Nghị định 255/2026: doanh thu <b>dưới 500 tỷ</b> (trước là dưới 200 tỷ)",1),"FDI"))
X.append(sc(2,ln("hd","DẤU HIỆU HAY GẶP",2)+it(1,"Bên nắm từ <b>25% vốn</b> của bạn",2)+it(2,"Cùng bị một bên thứ ba nắm từ <b>25% vốn</b>",2)+it(3,"Vay mượn từ <b>10% vốn góp</b> với người điều hành, người thân",2),"BÊN LIÊN KẾT"))
X.append(sc(3,ln("hd","ĐƯỢC MIỄN KHI",3)+it(1,"Doanh thu <b>dưới 50 tỷ</b>, giao dịch liên kết dưới 30 tỷ",3)+it(2,"Doanh thu <b>dưới 500 tỷ</b> và lợi nhuận đạt mức",3)+it(3,"Chỉ giao dịch <b>trong nước</b>, cùng thuế suất, không ưu đãi",3)+it(4,"<b>Đã thỏa thuận trước</b> với cơ quan thuế",3),"4 CÁCH MIỄN"))
X.append(sc(4,ln("hd","TỶ LỆ LỢI NHUẬN TỐI THIỂU",4)+row("Phân phối","5%",4)+row("Sản xuất","10%",4)+row("Gia công","15%",4)+ln("sm","Ví dụ giả định: phân phối, doanh thu 100 tỷ, lãi 6 tỷ (6%): được miễn. Lãi 4 tỷ: phải lập hồ sơ",4),"LỢI NHUẬN"))
X.append(sc(5,ln("hd","MIỄN HỒ SƠ ≠ KHÔNG PHẢI LÀM GÌ",5)+ln("no","Hai trường hợp đầu vẫn phải <b>kê khai Phụ lục I</b> cùng tờ quyết toán thuế",5)+ln("ln","Giao dịch với <b>công ty mẹ ở nước ngoài</b>: không dùng được trường hợp chỉ giao dịch trong nước",5),"LƯU Ý"))
X.append(sc(6,CTA(6),"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0f4c5c}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:#1d2b2e;background:#0f4c5cFILL}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:#0f4c5c;color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.bd{{position:relative;width:100%;background:#fbf6e8;border:8px double #d4a72c;border-radius:16px;padding:70px 34px 44px;display:flex;flex-direction:column;gap:24px;box-shadow:0 14px 0 #00000033;}}
.lab{{position:absolute;left:30px;top:-26px;background:#0f4c5c;color:#fff;border-radius:12px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.hd{{font-size:36px;font-weight:900;color:#0f4c5c;line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span,.ttl b{{color:#0f4c5c2}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:#0f4c5c}}
.sm{{font-size:33px;color:#5c7278;line-height:1.4;font-weight:600}}.sm b{{color:#0f4c5c2}}
.no{{background:#fbe1de;border-left:14px solid #0f4c5c2;border-radius:10px;padding:20px 24px}}.ok{{background:#e2f0e3;border-left:14px solid #1f7a5a;border-radius:10px;padding:20px 24px}}.ok b{{color:#1f7a5a}}.no b{{color:#0f4c5c2}}
.cd{{display:flex;gap:20px;align-items:center;background:#eee7d2;border-radius:18px;padding:20px 22px;font-size:40px;line-height:1.3;border-left:16px solid #0f4c5c}}.cd span{{flex:none;background:#0f4c5c;color:#fff;border-radius:12px;padding:10px 16px;font-weight:900;font-size:34px;min-width:200px;text-align:center}}.cd b{{color:#0f4c5c}}
.cd.o{{border-left-color:#0f4c5c2}}.cd.o span{{background:#0f4c5c2;color:#fff}}
.it{{display:flex;gap:20px;align-items:center;font-size:40px;line-height:1.3;background:#eee7d2;border-radius:16px;padding:16px 22px}}.it i{{flex:none;width:56px;height:56px;background:#0f4c5c;color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:34px}}.it b{{color:#0f4c5c}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#eee7d2;border-radius:12px;padding:20px 24px;font-size:36px;border-left:14px solid #0f4c5c}}.row b{{font-size:50px;font-weight:900;color:#0f4c5c2;white-space:nowrap}}
.call{{border:5px solid #0f4c5c;border-radius:18px;padding:20px 24px;text-align:center;background:#eee7d2}}.call span{{display:block;font-size:26px;font-weight:800;color:#5c7278}}.call b{{font-size:88px;font-weight:900;color:#0f4c5c2;line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:#0f4c5c;color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:#0f4c5c2;z-index:5}}
'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Miễn lập hồ sơ giao dịch liên kết</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
