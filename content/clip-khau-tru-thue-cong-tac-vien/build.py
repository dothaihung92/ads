#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#fde8ef"; INK="#2b1a22"; AC="#c2185b"; AC2="#1565c0"

def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="bd"><div class="lab">{lab}</div>{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def cd(col,day,txt,r): return f'<div class="cd {col} r{r}"><span>{day}</span><div>{txt}</div></div>'
def it(n,txt,r): return ln("it",f'<i>{n}</i><div>{txt}</div>',r)
def row(l,v,r): return ln("row",f'<span>{l}</span><b>{v}</b>',r)
CTA=lambda r: ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",r)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",r)+'<div class="call r'+str(r)+'"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r'+str(r)+'">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>'
X=[]
X.append(sc(1,ln("ttl","Trả cộng tác viên: <span>từ 5 triệu</span> thì trừ 10% thuế",1)+ln("ln","Từ <b>5 triệu đồng một lần trả</b>: giữ lại 10%. Dưới 5 triệu: chỉ trừ khi người nhận yêu cầu. Trước đây mốc là 2 triệu",1),"PHIẾU CHI"))
X.append(sc(2,ln("hd","MỨC 10% DÀNH CHO",2)+ln("ok","Người <b>không ký hợp đồng lao động</b>, hoặc ký <b>dưới 3 tháng</b>",2)+ln("ln","Hợp đồng từ 3 tháng trở lên: tính theo <b>biểu thuế nhiều bậc</b>",2),"AI BỊ TRỪ"))
X.append(sc(3,ln("no","<b>Lỗi 1:</b> vẫn dùng mốc 2 triệu của quy định cũ. Mốc mới tính <b>từng lần trả</b>",3)+ln("no","<b>Lỗi 2:</b> bớt 15,5 triệu rồi mới tính 10%. Đúng: lấy <b>nguyên số tiền</b> × 10%",3),"LỖI 1 VÀ 2"))
X.append(sc(4,ln("hd","VÍ DỤ GIẢ ĐỊNH: THÙ LAO 8 TRIỆU",4)+row("Giữ lại 10%","800.000đ",4)+row("Người nhận","7.200.000đ",4)+ln("no","<b>Lỗi 3:</b> cứ có bản cam kết là thôi trừ. Chỉ được khi cả năm chỉ có thu nhập này và chưa đến mức nộp thuế",4),"LỖI 3"))
X.append(sc(5,ln("no","<b>Lỗi tiếp:</b> cất bản cam kết rồi coi như xong",5)+ln("ln","Hết năm vẫn phải lập <b>danh sách người chưa đến mức khấu trừ</b>, kèm thu nhập đã trả, nộp cơ quan thuế",5)+ln("sm","Đầu tháng 1: gom lại các khoản đã chi năm 2026",5),"HẾT NĂM"))
X.append(sc(6,CTA(6),"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#fde8ef}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:#2b1a22;background:#fde8efFILL}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:#c2185b;color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.bd{{position:relative;width:100%;background:#ffffff;border:4px dashed #c2185b;border-radius:10px;padding:70px 34px 44px;display:flex;flex-direction:column;gap:24px;box-shadow:0 12px 0 #00000018;}}
.lab{{position:absolute;left:30px;top:-26px;background:#c2185b;color:#fff;border-radius:12px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.hd{{font-size:36px;font-weight:900;color:#c2185b;line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span,.ttl b{{color:#c2185b2}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:#c2185b}}
.sm{{font-size:33px;color:#7a5f6b;line-height:1.4;font-weight:600}}.sm b{{color:#c2185b2}}
.no{{background:#fde4e2;border-left:14px solid #c2185b2;border-radius:10px;padding:20px 24px}}.ok{{background:#e4f3e6;border-left:14px solid #1f7a5a;border-radius:10px;padding:20px 24px}}.ok b{{color:#1f7a5a}}.no b{{color:#c2185b2}}
.cd{{display:flex;gap:20px;align-items:center;background:#fff0f5;border-radius:18px;padding:20px 22px;font-size:40px;line-height:1.3;border-left:16px solid #c2185b}}.cd span{{flex:none;background:#c2185b;color:#fff;border-radius:12px;padding:10px 16px;font-weight:900;font-size:34px;min-width:200px;text-align:center}}.cd b{{color:#c2185b}}
.cd.o{{border-left-color:#c2185b2}}.cd.o span{{background:#c2185b2;color:#fff}}
.it{{display:flex;gap:20px;align-items:center;font-size:40px;line-height:1.3;background:#fff0f5;border-radius:16px;padding:16px 22px}}.it i{{flex:none;width:56px;height:56px;background:#c2185b;color:#fff;border-radius:10px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:34px}}.it b{{color:#c2185b}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fff0f5;border-radius:12px;padding:20px 24px;font-size:36px;border-left:14px solid #c2185b}}.row b{{font-size:50px;font-weight:900;color:#c2185b2;white-space:nowrap}}
.call{{border:5px solid #c2185b;border-radius:18px;padding:20px 24px;text-align:center;background:#fff0f5}}.call span{{display:block;font-size:26px;font-weight:800;color:#7a5f6b}}.call b{{font-size:88px;font-weight:900;color:#c2185b2;line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:#c2185b;color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:#c2185b2;z-index:5}}
'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Khấu trừ thuế cộng tác viên</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
