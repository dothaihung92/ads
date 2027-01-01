#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#161616"; INK="#f4f4f4"; AC="#ffb020"; AC2="#ff5a3d"

def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="bd"><div class="lab">{lab}</div>{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def cd(col,day,txt,r): return f'<div class="cd {col} r{r}"><span>{day}</span><div>{txt}</div></div>'
def it(n,txt,r): return ln("it",f'<i>{n}</i><div>{txt}</div>',r)
def row(l,v,r): return ln("row",f'<span>{l}</span><b>{v}</b>',r)
CTA=lambda r: ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",r)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",r)+'<div class="call r'+str(r)+'"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r'+str(r)+'">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'
X=[]
X.append(sc(1,ln("ttl","Qua 0 giờ ngày 01/01: <span>giá xăng dầu tăng</span>",1)+row("Chiều 31/12, 1 lít diesel","21.512đ",1)+row("Từ 0 giờ 01/01","23.664đ",1)+ln("sm","Tăng 2.152đ: thuế GTGT 10% trở lại. Đây là giá bán lẻ cao nhất được phép",1),"GIÁ DIESEL"))
X.append(sc(2,ln("hd","THUẾ GTGT XĂNG DẦU",2)+cd("b","Đến 31/12/2026","Chưa tính thuế GTGT",2)+cd("o","Từ 01/01/2027","Chịu thuế <b>10%</b>, không có ngày hết hạn",2),"NGHỊ QUYẾT 54"))
X.append(sc(3,ln("hd","ĐẾN HẾT 31/3/2027 VẪN Ở MỨC 0",3)+it(1,"Thuế <b>nhập khẩu</b> ưu đãi",3)+it(2,"Thuế <b>bảo vệ môi trường</b> với xăng dầu",3)+it(3,"Thuế <b>tiêu thụ đặc biệt</b> với xăng",3),"VẪN Ở MỨC 0"))
X.append(sc(4,ln("hd","AI ĐƯỢC KHẤU TRỪ LẠI",4)+ln("ok","Khai thuế theo cách <b>khấu trừ</b>, dùng cho hoạt động chịu thuế",4)+ln("ln","Cần <b>hóa đơn đúng tên, mã số thuế</b>; từ 5 triệu đồng phải <b>không dùng tiền mặt</b>",4)+ln("no","Tính thuế <b>trực tiếp</b> trên doanh thu: không được trừ lại",4),"LẤY LẠI 10%?"))
X.append(sc(5,ln("hd","ĐỔ 1.000 LÍT DIESEL MỖI THÁNG",5)+row("Trả","23.664.000đ",5)+row("Được khấu trừ","≈ 2.151.000đ",5)+ln("sm","Chi phí thật gần như không đổi, nhưng phải <b>ứng trước</b> số thuế. Đổi thuế suất 10% trong phần mềm kế toán",5),"VÍ DỤ GIẢ ĐỊNH"))
X.append(sc(6,CTA(6),"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#161616}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:#f4f4f4;background:#161616FILL}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:#ffb020;color:#1a1000;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.bd{{position:relative;width:100%;background:#0d0d0d;border:6px solid #ffb020;border-radius:14px;padding:70px 34px 44px;display:flex;flex-direction:column;gap:24px;box-shadow:0 0 40px #ffb02055;}}
.lab{{position:absolute;left:30px;top:-26px;background:#ffb020;color:#1a1000;border-radius:12px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.hd{{font-size:36px;font-weight:900;color:#ffb020;line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span,.ttl b{{color:#ffb0202}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:#ffb020}}
.sm{{font-size:33px;color:#b5b5b5;line-height:1.4;font-weight:600}}.sm b{{color:#ffb0202}}
.no{{background:#3a1d18;border-left:14px solid #ffb0202;border-radius:10px;padding:20px 24px}}.ok{{background:#173322;border-left:14px solid #5fd68c;border-radius:10px;padding:20px 24px}}.ok b{{color:#5fd68c}}.no b{{color:#ffb0202}}
.cd{{display:flex;gap:20px;align-items:center;background:#222;border-radius:18px;padding:20px 22px;font-size:40px;line-height:1.3;border-left:16px solid #ffb020}}.cd span{{flex:none;background:#ffb020;color:#1a1000;border-radius:12px;padding:10px 16px;font-weight:900;font-size:34px;min-width:200px;text-align:center}}.cd b{{color:#ffb020}}
.cd.o{{border-left-color:#ffb0202}}.cd.o span{{background:#ffb0202;color:#fff}}
.it{{display:flex;gap:20px;align-items:center;font-size:40px;line-height:1.3;background:#222;border-radius:16px;padding:16px 22px}}.it i{{flex:none;width:56px;height:56px;background:#ffb020;color:#1a1000;border-radius:6px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:34px}}.it b{{color:#ffb020}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#222;border-radius:12px;padding:20px 24px;font-size:36px;border-left:14px solid #ffb020}}.row b{{font-size:50px;font-weight:900;color:#ffb0202;white-space:nowrap}}
.call{{border:5px solid #ffb020;border-radius:18px;padding:20px 24px;text-align:center;background:#222}}.call span{{display:block;font-size:26px;font-weight:800;color:#b5b5b5}}.call b{{font-size:88px;font-weight:900;color:#ffb0202;line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:#ffb020;color:#1a1000;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:#ffb0202;z-index:5}}
'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Thuế GTGT xăng dầu 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
