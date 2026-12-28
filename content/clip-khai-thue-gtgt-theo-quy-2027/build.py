#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#0d5f4a"; INK="#0b2a22"; WH="#f5fbf8"; YL="#ffd23f"; RD="#c0392b"; GR="#1f7a5a"; MU="#5d7a70"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="post"></div><div class="sign"><div class="lab">{lab}</div><div class="bd">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def way(a,b,r): return f'<div class="way r{r}"><div class="w1">{a}</div><div class="w2">{b}</div></div>'
X=[]
X.append(sc(1,ln("ttl","Đang khai GTGT mỗi tháng: năm 2027 <span>đổi sang khai theo quý</span> được không?",1)+ln("big","Được, nếu doanh thu 2026 <b>từ 50 tỷ đồng trở xuống</b>. Hạn gửi đề nghị: <b>31/01/2027</b>",1),"NGÃ BA KỲ KHAI"))
X.append(sc(2,way("<small>THEO THÁNG</small><b>12 tờ khai</b>Hạn ngày 20 tháng sau","<small>THEO QUÝ</small><b>4 tờ khai</b>Hạn ngày cuối tháng đầu quý sau",2)+ln("sm","Tổng số thuế cả năm <b>không đổi</b>. Công ty mới thành lập cũng được chọn khai theo quý",2),"HAI CÁCH"))
X.append(sc(3,ln("hd","VÍ DỤ GIẢ ĐỊNH: THUẾ 40 TRIỆU MỖI THÁNG",3)+ln("row","<span>Theo tháng</span><b>3 lần x 40 triệu</b>",3)+ln("row y","<span>Theo quý (chậm nhất 02/08)</span><b>1 lần 120 triệu</b>",3)+ln("sm","Tiền thuế ở lại công ty lâu hơn, nhưng đến hạn phải có đủ khoản <b>gấp 3 lần</b>",3),"DÒNG TIỀN"))
X.append(sc(4,ln("hd","MUỐN ĐỔI SANG KHAI THEO QUÝ, THÁNG 1 LÀM GÌ?",4)+ln("it",'<i>1</i><div>Nộp tờ khai tháng 12 trước <b>20/01</b></div>',4)+ln("it",'<i>2</i><div>Cộng <b>doanh thu năm 2026</b></div>',4)+ln("it",'<i>3</i><div>Gửi mẫu đề nghị cho cơ quan thuế, nên xong trong <b>Thứ Sáu 29/01</b></div>',4),"THÁNG 1/2027"))
X.append(sc(5,ln("hd","LƯU Ý TRƯỚC KHI CHỌN",5)+ln("ln","Chọn quý mà <b>không đủ điều kiện</b>: chuyển về khai tháng, nộp lại tờ khai các quý trước, tính tiền chậm nộp",5)+ln("ln","Doanh thu <b>gần 50 tỷ</b>: tính kỹ, chưa chắc thì giữ khai tháng",5)+ln("sm","Gợi ý của Hưng Phúc, không phải quy định bắt buộc",5),"CHỌN CHO ĐÚNG"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:linear-gradient(180deg,#98d6ee 0,#cdeaf5 45%,#6aa84f 46%,#4c8a3a 100%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:50px;right:50px;top:120px;bottom:250px;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.post{{order:2;width:40px;height:150px;background:#7a7f86;border-radius:6px}}
.sign{{order:1;position:relative;width:100%;background:{BG};border:10px solid {WH};outline:8px solid {BG};border-radius:26px;box-shadow:0 14px 0 #00000030,0 26px 44px #00000040;padding:70px 38px 44px;color:{WH}}}
.lab{{position:absolute;left:30px;top:-26px;background:{YL};color:{INK};border-radius:12px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em}}
.bd{{display:flex;flex-direction:column;gap:26px}}
.hd{{font-size:36px;font-weight:900;color:{YL};line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span{{color:{YL}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{YL}}}
.big{{font-size:44px;line-height:1.38;background:#0a4a39;border-radius:16px;padding:24px 26px}}.big b{{color:{YL}}}
.sm{{font-size:33px;color:#bfe3d5;line-height:1.4;font-weight:600}}.sm b{{color:{YL}}}
.way{{display:flex;gap:22px}}.way>div{{flex:1;background:#0a4a39;border-radius:18px;padding:26px 24px;font-size:36px;line-height:1.35}}.way small{{display:block;font-size:28px;font-weight:900;color:{YL};letter-spacing:.08em;margin-bottom:6px}}.way b{{display:block;font-size:56px;font-weight:900;margin-bottom:8px}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#0a4a39;border-radius:16px;padding:22px 24px;font-size:36px;border-left:14px solid #8fd3b3}}.row b{{font-size:44px;font-weight:900;white-space:nowrap}}.row.y{{border-left-color:{YL}}}.row.y b{{color:{YL}}}
.it{{display:flex;gap:20px;align-items:center;font-size:42px;line-height:1.3;background:#0a4a39;border-radius:16px;padding:18px 22px}}.it i{{flex:none;width:58px;height:58px;background:{YL};color:{INK};border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:36px}}.it b{{color:{YL}}}
.call{{border:5px solid {YL};border-radius:18px;padding:20px 24px;text-align:center;background:#0a4a39}}.call span{{display:block;font-size:26px;font-weight:800;color:#bfe3d5}}.call b{{font-size:88px;font-weight:900;color:{YL};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{YL};color:{INK};border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{YL};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Khai thuế GTGT theo tháng hay quý 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
