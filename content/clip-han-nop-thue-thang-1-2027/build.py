#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#e7eef9"; INK="#13233d"; BL="#2457c5"; RD="#c0392b"; GR="#1f7a5a"; OR="#e08a00"; MU="#5d6d86"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="bd"><div class="lab">{lab}</div>{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def cd(col,day,txt,r): return f'<div class="cd {col} r{r}"><span>{day}</span><div>{txt}</div></div>'
X=[]
X.append(sc(1,ln("ttl","Hạn nộp thuế <span>tháng 1/2027</span>: hai ngày chính",1)+cd("b","Thứ Tư 20/01","Khai theo <b>tháng</b>: tờ khai và tiền thuế <b>tháng 12/2026</b>",1)+cd("o","Thứ Hai 01/02","Khai theo <b>quý</b>: tờ khai và tiền thuế <b>quý 4/2026</b>",1),"LỊCH THUẾ"))
X.append(sc(2,ln("hd","VÌ SAO LÀ 01/02?",2)+ln("ln","Hạn theo quy định: <b>31/01/2027</b>, rơi vào <b>Chủ nhật</b>",2)+ln("ln","Chuyển sang ngày làm việc kế tiếp: <b>Thứ Hai 01/02</b>",2)+ln("sm","Tiền thuế nộp cùng ngày với tờ khai",2),"NGÀY NGHỈ"))
X.append(sc(3,ln("hd","TỜ KHAI THÁNG 12: 5 VIỆC",3)+ln("it",'<i>1</i><div>Gom đủ <b>hóa đơn</b> tháng 12</div>',3)+ln("it",'<i>2</i><div>Rà hóa đơn <b>thuế 8%</b>: tờ khai cuối còn hàng 8%</div>',3)+ln("it",'<i>3</i><div>Nộp tờ khai <b>GTGT</b></div>',3)+ln("it",'<i>4</i><div>Nộp tờ khai <b>TNCN</b> nếu có khấu trừ</div>',3)+ln("it",'<i>5</i><div>Nộp <b>tiền thuế</b></div>',3),"HẠN 20/01"))
X.append(sc(4,ln("hd","XONG TRONG THỨ SÁU 29/01",4)+cd("g","BHXH","Chuyển tiền bảo hiểm tháng 12",4)+cd("g","TNDN","Tạm nộp thuế TNDN quý 4",4)+cd("g","KỲ KHAI","Gửi đề nghị đổi sang khai quý nếu cần",4),"TRƯỚC CUỐI TUẦN"))
X.append(sc(5,ln("hd","GHI THÊM VÀO LỊCH",5)+ln("it",'<i>!</i><div>Lệ phí <b>môn bài đã bỏ</b> từ 01/01/2026: không phải đóng</div>',5)+ln("it",'<i>!</i><div>Tờ khai tháng 1: <b>Thứ Hai 22/02/2027</b></div>',5)+ln("it",'<i>!</i><div>Quyết toán thuế năm 2026: <b>31/3/2027</b></div>',5),"MỐC TIẾP THEO"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:linear-gradient(160deg,#eff4fc,#cfdcf1)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{BL};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.bd{{position:relative;width:100%;background:#f9fbff;border:5px solid #b8c8e6;border-radius:24px;padding:70px 34px 44px;display:flex;flex-direction:column;gap:24px;box-shadow:0 12px 0 #00000020}}
.lab{{position:absolute;left:30px;top:-26px;background:{BL};color:#fff;border-radius:12px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.hd{{font-size:36px;font-weight:900;color:{BL};line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span{{color:{BL}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{BL}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}
.cd{{display:flex;gap:20px;align-items:center;background:#fff;border-radius:18px;padding:20px 22px;font-size:40px;line-height:1.3;border-left:16px solid {BL};box-shadow:0 5px 0 #00000014}}.cd span{{flex:none;background:{BL};color:#fff;border-radius:12px;padding:10px 16px;font-weight:900;font-size:34px;min-width:230px;text-align:center}}.cd b{{color:{BL}}}
.cd.o{{border-left-color:{OR}}}.cd.o span{{background:{OR}}}.cd.o b{{color:{OR}}}.cd.g{{border-left-color:{GR}}}.cd.g span{{background:{GR}}}
.it{{display:flex;gap:20px;align-items:center;font-size:40px;line-height:1.3;background:#eef3fc;border-radius:16px;padding:16px 22px}}.it i{{flex:none;width:56px;height:56px;background:{BL};color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:34px}}.it b{{color:{BL}}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center;background:#fff}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Hạn nộp thuế tháng 1/2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
