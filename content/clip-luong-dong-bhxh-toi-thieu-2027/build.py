#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#f3ead8"; INK="#2b2418"; TL="#0f766e"; OR="#d9730d"; RD="#b3261e"; MU="#7a6b52"; WH="#fffaf0"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="lab">{lab}</div><div class="col">{body}</div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
def stp(h,v,name,r,cls=""): return f'<div class="stp {cls} r{r}" style="height:{h}px"><b>{v}</b><span>{name}</span></div>'
X=[]
X.append(sc(1,ln("ttl","Lương đóng BHXH tối thiểu 2027 <span>tăng từ tháng 1</span>",1)+ln("big","Vùng I: <b>5.310.000 → 5.700.000đ</b> mỗi tháng. Đang đóng dưới mức mới thì công ty phải nâng",1),"NGHỊ ĐỊNH 399/2026"))
X.append(sc(2,'<div class="stairs r2">'+stp(230,"5.700.000","VÙNG I",2,"a")+stp(200,"5.080.000","VÙNG II",2)+stp(170,"4.450.000","VÙNG III",2)+stp(140,"4.040.000","VÙNG IV",2)+'</div>'+ln("sm","Mức thấp nhất từ 01/01/2027 · theo vùng nơi công ty hoặc chi nhánh hoạt động",2),"BỐN VÙNG"))
X.append(sc(3,ln("hd","VÍ DỤ GIẢ ĐỊNH: VÙNG I",3)+ln("row","<span>Chị Mai: nâng từ 5,31 lên 5,7 triệu, tăng</span><b>390.000đ</b>",3)+ln("row g","<span>Công ty đóng thêm</span><b>83.850đ</b>",3)+ln("row g","<span>Chị đóng thêm</span><b>40.950đ</b>",3)+ln("sm","Anh Phúc đang đóng 7 triệu: <b>không phải nâng</b>",3),"TIỀN PHÁT SINH"))
X.append(sc(4,ln("hd","NGƯỜI LƯƠNG CAO",4)+ln("row","<span>Trần BHXH và BHYT</span><b>50,6 triệu (giữ nguyên)</b>",4)+ln("row g","<span>Trần BHTN vùng I</span><b>106,2 → 114 triệu</b>",4)+ln("sm","Trần bảo hiểm thất nghiệp = 20 lần lương tối thiểu vùng",4),"TRẦN ĐÓNG"))
X.append(sc(5,ln("hd","TP.HCM: NỘP HỒ SƠ TRƯỚC 25/01/2027",5)+ln("it",'<i>1</i><div>Lọc người đang đóng <b>dưới mức mới</b></div>',5)+ln("it",'<i>2</i><div>Sửa <b>hợp đồng, thang lương, bảng lương</b></div>',5)+ln("it",'<i>3</i><div>Gửi <b>danh sách điều chỉnh</b> qua phần mềm BHXH</div>',5)+ln("sm","Chưa nộp, cơ quan BHXH tạm nâng mức đóng thấp nhất, nhưng không thay cho hồ sơ",5),"VIỆC CẦN LÀM"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:linear-gradient(180deg,#fbf4e4,{BG})}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{TL};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:60px;right:60px;top:130px;bottom:250px;display:flex;flex-direction:column;justify-content:center;gap:26px}}
.lab{{align-self:flex-start;background:{TL};color:#fff;border-radius:12px;padding:12px 30px;font-size:34px;font-weight:900;letter-spacing:.08em}}
.col{{display:flex;flex-direction:column;gap:24px;background:{WH};border:5px solid {INK}22;border-radius:26px;padding:38px 36px 44px;box-shadow:0 12px 0 #00000020}}
.hd{{font-size:36px;font-weight:900;color:{TL};line-height:1.3}}
.ttl{{font-size:60px;font-weight:900;line-height:1.25}}.ttl span{{color:{TL}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{TL}}}
.big{{font-size:44px;line-height:1.38;background:#e3f3f1;border-radius:16px;padding:24px 26px}}.big b{{color:{TL}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}.sm b{{color:{INK}}}
.stairs{{display:flex;align-items:flex-end;gap:16px;height:250px}}.stp{{flex:1;background:#cfe8e4;border-radius:14px 14px 0 0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;padding-bottom:14px;text-align:center}}.stp.a{{background:{TL};color:#fff}}.stp b{{font-size:30px;font-weight:900}}.stp span{{font-size:26px;font-weight:800;letter-spacing:.05em}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fdecea;border-radius:16px;padding:22px 24px;font-size:34px;border-left:14px solid {RD}}}.row b{{font-size:42px;font-weight:900;color:{RD};white-space:nowrap}}.row.g{{background:#e6f4ef;border-left-color:{TL}}}.row.g b{{color:{TL}}}
.it{{display:flex;gap:20px;align-items:center;font-size:42px;line-height:1.3;background:#f6efe0;border-radius:16px;padding:18px 22px}}.it i{{flex:none;width:58px;height:58px;background:{TL};color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:36px}}.it b{{color:{TL}}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{TL};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{OR};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Lương đóng BHXH tối thiểu 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
