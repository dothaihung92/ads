#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#e9eef7"; INK="#1b2a41"; BL="#2f6fed"; OR="#f08a24"; GR="#1f7a5a"; RD="#c0392b"; MU="#66758c"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="pl"><div class="sp"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="lab">{lab}</div><div class="bd">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def dy(d,body,r): return f'<div class="dy r{r}"><span>{d}</span><div>{body}</div></div>'
X=[]
X.append(sc(1,ln("ttl","Đăng ký người phụ thuộc 2026: <span>hạn trước 31/12</span>",1)+ln("big","Mỗi người phụ thuộc được trừ <b>6,2 triệu đồng/tháng</b> trước khi tính thuế TNCN",1),"PLANNER CUỐI NĂM"))
X.append(sc(2,ln("hd","AI ĐƯỢC TÍNH?",2)+ln("it","<b>Con dưới 18 tuổi</b>: đúng quan hệ là đủ",2)+ln("it","<b>Con đi học, vợ/chồng, cha mẹ ngoài tuổi lao động</b>: thu nhập không quá 3 triệu/tháng",2)+ln("it","<b>Cha mẹ còn tuổi lao động</b>: phải không có khả năng lao động",2),"ĐIỀU KIỆN"))
X.append(sc(3,ln("hd","VÍ DỤ GIẢ ĐỊNH: CHỊ THU, LƯƠNG 30 TRIỆU",3)+ln("row","<span>Chưa đăng ký, thuế mỗi tháng</span><b>635.000đ</b>",3)+ln("row g","<span>Có 1 con, thuế mỗi tháng</span><b>257.500đ</b>",3)+ln("sm","Bớt <b>4,53 triệu đồng</b> cả năm nếu tính đủ 12 tháng",3),"TIẾT KIỆM"))
X.append(sc(4,ln("hd","CON SINH TRONG NĂM",4)+ln("ln","Tính từ <b>tháng phát sinh nuôi dưỡng</b>",4)+ln("row g","<span>Con sinh tháng 3, đăng ký kịp tháng 12: tính 10 tháng</span><b>-3,91 triệu</b>",4)+ln("sm","Thuế cả năm ít đi khi quyết toán",4),"CON MỚI SINH"))
X.append(sc(5,ln("hd","KỊP HẠN: LỊCH GỢI Ý CỦA HƯNG PHÚC",5)+dy("26-27/12","Nhắc toàn công ty",5)+dy("28/12","Nhân viên nộp giấy tờ và giấy ủy quyền",5)+dy("29/12","Kế toán soát: đúng người, đủ giấy",5)+dy("30/12","Gửi cơ quan thuế, lưu thông báo",5)+ln("sm","Không phải mốc do luật đặt. Hạn theo văn bản: trước 31/12",5),"LỊCH TUẦN"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:linear-gradient(160deg,#f3f6fc,#d9e3f3)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{BL};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.pl{{position:relative;width:100%;background:#fff;border-radius:26px;box-shadow:0 14px 0 #00000022,0 26px 44px #00000030;padding:70px 40px 50px;background-image:repeating-linear-gradient(0deg,transparent 0 62px,#dfe7f5 62px 64px)}}
.sp{{position:absolute;top:-22px;left:50px;right:50px;display:flex;justify-content:space-between}}.sp i{{width:34px;height:60px;border-radius:17px;background:{INK}}}
.lab{{position:absolute;right:30px;top:-18px;background:{OR};color:#fff;border-radius:30px;padding:10px 28px;font-size:30px;font-weight:900;letter-spacing:.08em;z-index:2}}
.bd{{display:flex;flex-direction:column;gap:26px;background:#ffffffd9;border-radius:16px;padding:6px 4px}}
.hd{{font-size:36px;font-weight:900;color:{BL};line-height:1.3}}
.ttl{{font-size:60px;font-weight:900;line-height:1.25}}.ttl span{{color:{BL}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{BL}}}
.big{{font-size:46px;line-height:1.38;background:#e8f0ff;border-radius:16px;padding:24px 26px}}.big b{{color:{BL}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}.sm b{{color:{INK}}}
.it{{font-size:42px;line-height:1.35;background:#f3f6fc;border-left:12px solid {BL};border-radius:14px;padding:20px 24px}}.it b{{color:{BL}}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fdecea;border-radius:16px;padding:22px 24px;font-size:36px;border-left:14px solid {RD}}}.row b{{font-size:48px;font-weight:900;color:{RD};white-space:nowrap}}.row.g{{background:#e8f4ec;border-left-color:{GR}}}.row.g b{{color:{GR}}}
.dy{{display:flex;gap:18px;align-items:center;font-size:38px;line-height:1.3;background:#f3f6fc;border-radius:14px;padding:16px 20px}}.dy span{{flex:none;background:{BL};color:#fff;border-radius:12px;padding:10px 16px;font-weight:900;font-size:34px;min-width:190px;text-align:center}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center;background:#fff}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{OR};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Đăng ký người phụ thuộc 2026</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
