#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#0e6b5c"; INK="#0c2a35"; GN="#1b9e77"; RD="#c0392b"; WH="#f6fcfa"; MU="#5b7a83"; YL="#ffd23f"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="card"><div class="top"><span>THẺ BẢO HIỂM Y TẾ</span><b>{lab}</b></div><div class="bd">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("ttl","Công ty còn chậm đóng: thẻ BHYT 2027 của nhân viên <span>có được cấp không?</span>",1)+ln("big","Đến <b>31/12/2026</b> vẫn còn chậm đóng: thẻ <b>chưa được cấp giá trị sử dụng</b> (BHXH TP.HCM, Công văn 9047)",1),"NĂM 2027"))
X.append(sc(2,ln("hd","CHUYỂN ĐỦ TIỀN BẢO HIỂM",2)+ln("row","<span>Đến hết tháng 12/2026, chậm nhất</span><b>25/12</b>",2)+ln("ln","Mốc này <b>đã qua</b>: chuyển ngay, đừng đợi đến 31/12",2),"HẠN CHUYỂN TIỀN"))
X.append(sc(3,ln("hd","BỐN VIỆC THEO THỨ TỰ",3)+ln("it",'<i>1</i><div>Xem <b>số còn nợ</b></div>',3)+ln("it",'<i>2</i><div>Chuyển <b>đủ tiền</b></div>',3)+ln("it",'<i>3</i><div>Gửi <b>hồ sơ 604</b> qua phần mềm BHXH</div>',3)+ln("it",'<i>4</i><div>Kiểm tra thẻ trên <b>VssID</b> hoặc <b>VNeID</b></div>',3),"VIỆC CẦN LÀM"))
X.append(sc(4,ln("hd","TIỀN CHẬM ĐÓNG: 0,03% MỖI NGÀY",4)+ln("row","<span>Ví dụ giả định: thiếu 20 triệu, quá hạn 30 ngày</span><b>180.000đ</b>",4)+ln("sm","Phải nộp thêm ngoài số tiền còn thiếu",4),"TIỀN PHẠT"))
X.append(sc(5,ln("hd","NHÂN VIÊN ĐI VIỆN KHI CHƯA CÓ THẺ",5)+ln("ln","Công ty chậm đóng làm chưa có thẻ: <b>hoàn trả</b> phần viện phí bảo hiểm lẽ ra chi",5)+ln("row","<span>Viện phí 10 triệu, mức hưởng 80%</span><b>Hoàn 8 triệu</b>",5)+ln("sm","Công ty ở tỉnh khác: xem thông báo của BHXH nơi đóng",5),"VIỆN PHÍ"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:radial-gradient(circle at 80% 0,#17a085,{BG} 65%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{YL};color:{INK};padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.card{{width:100%;background:{WH};border-radius:30px;overflow:hidden;box-shadow:0 14px 0 #00000030,0 26px 50px #00000045}}
.top{{display:flex;justify-content:space-between;align-items:center;background:linear-gradient(90deg,#16876d,{GN});padding:26px 34px;color:#fff}}.top span{{font-size:34px;font-weight:900;letter-spacing:.06em}}.top b{{font-size:30px;font-weight:900;background:{YL};color:{INK};padding:8px 20px;border-radius:20px}}
.bd{{padding:38px 36px 46px;display:flex;flex-direction:column;gap:26px}}
.hd{{font-size:36px;font-weight:900;color:#16876d;line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span{{color:{RD}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{RD}}}
.big{{font-size:44px;line-height:1.38;background:#fdecea;border-left:14px solid {RD};border-radius:16px;padding:24px 26px}}.big b{{color:{RD}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#e6f6f1;border-radius:16px;padding:22px 24px;font-size:36px;border-left:14px solid {GN}}}.row b{{font-size:50px;font-weight:900;color:#16876d;white-space:nowrap}}
.it{{display:flex;gap:20px;align-items:center;font-size:42px;line-height:1.3;background:#eef7f4;border-radius:16px;padding:18px 22px}}.it i{{flex:none;width:58px;height:58px;background:{GN};color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:36px}}.it b{{color:#16876d}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{YL};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Thẻ BHYT 2027 khi công ty chậm đóng</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
