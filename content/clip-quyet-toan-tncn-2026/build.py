#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#efe7d6"; INK="#241a0f"; RD="#b3261e"; GR="#1f7a5a"; BL="#1e4fa3"; MU="#7a6a50"
def sc(n,body,lab): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="form"><div class="fh"><span>GIẤY ỦY QUYỀN QUYẾT TOÁN</span><b>{lab}</b></div><div class="bd">{body}</div><div class="stamp">ĐÃ KIỂM TRA</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("ttl","Quyết toán thuế TNCN 2026: <span>ai được ủy quyền</span> cho công ty?",1)+ln("big","Lương theo hợp đồng từ <b>3 tháng trở lên chỉ ở một công ty</b>, và <b>còn làm ở đó</b> khi quyết toán",1),"MẪU 2026"))
X.append(sc(2,ln("hd","KHÔNG ỦY QUYỀN ĐƯỢC",2)+ln("no","Muốn trừ <b>học phí, khám chữa bệnh, từ thiện</b>: tự quyết toán",2)+ln("no","Đã <b>nghỉ việc</b>, hoặc có <b>lương ở hai công ty</b>",2),"TỰ QUYẾT TOÁN"))
X.append(sc(3,ln("hd","CÓ THÊM KHOẢN NGOÀI LƯƠNG",3)+ln("ln","Phải đã bị trừ <b>10%</b> và bình quân <b>không quá 15 triệu/tháng</b>",3)+ln("ok","Ví dụ giả định: anh Tú dạy thêm <b>8 triệu/tháng</b>, đã trừ 10%: <b>vẫn ủy quyền được</b>",3),"NGOÀI LƯƠNG"))
X.append(sc(4,ln("hd","TỰ QUYẾT TOÁN: ĐƯỢC TRỪ THÊM",4)+ln("row","<span>Khám chữa bệnh, tối đa/năm</span><b>23 triệu</b>",4)+ln("row","<span>Học phí, đào tạo, tối đa/năm</span><b>24 triệu</b>",4)+ln("sm","Cần hóa đơn, chứng từ. Ví dụ giả định: trừ 24 triệu ở mức thuế 10%, thuế giảm <b>2,4 triệu</b>",4),"ĐƯỢC TRỪ"))
X.append(sc(5,ln("hd","KẾ TOÁN CHUẨN BỊ",5)+ln("it",'<i>1</i><div><b>Hỏi từng người</b>: lương nơi khác, thu nhập bị trừ 10%, khoản muốn trừ</div>',5)+ln("it",'<i>2</i><div><b>Chia hai danh sách</b>: ủy quyền, tự quyết toán</div>',5)+ln("it",'<i>3</i><div>Nhận giấy ủy quyền của người <b>đủ điều kiện</b></div>',5)+ln("it",'<i>4</i><div>Nộp hồ sơ chậm nhất <b>Thứ Tư 31/3/2027</b></div>',5),"VIỆC CẦN LÀM"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:repeating-linear-gradient(0deg,#efe7d6 0 8px,#eae1ce 8px 16px)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.form{{position:relative;width:100%;background:#fffef9;border:4px solid {INK}55;box-shadow:0 14px 0 #00000026,0 26px 44px #00000030}}
.fh{{display:flex;justify-content:space-between;align-items:center;border-bottom:6px double {INK}66;padding:26px 34px}}.fh span{{font-size:30px;font-weight:900;letter-spacing:.06em;color:{BL}}}.fh b{{font-size:28px;font-weight:900;color:{RD};border:4px solid {RD};padding:4px 16px;border-radius:8px}}
.bd{{padding:36px 36px 50px;display:flex;flex-direction:column;gap:24px}}
.stamp{{position:absolute;right:30px;bottom:18px;font-size:30px;font-weight:900;color:{RD};border:5px solid {RD};border-radius:12px;padding:6px 18px;transform:rotate(-8deg);opacity:.75}}
.hd{{font-size:36px;font-weight:900;color:{BL};line-height:1.3}}
.ttl{{font-size:58px;font-weight:900;line-height:1.25}}.ttl span{{color:{RD}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{BL}}}
.big{{font-size:44px;line-height:1.38;background:#e8f0fc;border-left:14px solid {BL};border-radius:10px;padding:22px 24px}}.big b{{color:{BL}}}
.sm{{font-size:33px;color:{MU};line-height:1.4;font-weight:600}}.sm b{{color:{RD}}}
.ok,.no{{border-radius:10px;padding:22px 24px;font-size:42px;line-height:1.35}}.ok{{background:#e4f3e6;border-left:14px solid {GR}}}.ok b{{color:{GR}}}.no{{background:#fde4e2;border-left:14px solid {RD}}}.no b{{color:{RD}}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#e8f0fc;border-radius:10px;padding:22px 24px;font-size:36px;border-left:14px solid {BL}}}.row b{{font-size:52px;font-weight:900;color:{BL};white-space:nowrap}}
.it{{display:flex;gap:20px;align-items:center;font-size:40px;line-height:1.3;background:#f6f1e4;border-radius:10px;padding:16px 22px}}.it i{{flex:none;width:56px;height:56px;background:{BL};color:#fff;border-radius:8px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:34px}}.it b{{color:{BL}}}
.call{{border:5px solid {INK};border-radius:18px;padding:20px 24px;text-align:center;background:#fff}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{INK};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Quyết toán TNCN 2026 ủy quyền</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
