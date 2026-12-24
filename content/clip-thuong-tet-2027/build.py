#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#9b1c1c"; INK="#3b0d0d"; LN="#7f1414"; RD="#c0392b"; GD="#f6c453"
def sc(n,body,tt): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="env"><div class="flap"><span>{tt}</span></div><div class="card">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("ttl","Thưởng Tết 2027: công ty <span>hay sai ở đâu</span> khi tính thuế và chi tiền?",1)+ln("sm","Năm lỗi thường gặp",1),"LÌ XÌ TẾT 2027"))
X.append(sc(2,ln("hd","LỖI 1: TRẢ THƯỞNG MÀ KHÔNG TRỪ THUẾ",2)+ln("ln","Thưởng bằng tiền là <b>thu nhập chịu thuế TNCN</b>: cộng vào lương tháng trả, tính thuế một lần",2)+ln("row","<span>Lương 20 triệu + thưởng 20 triệu</span><b>Thuế 1,12 triệu</b>",2)+ln("sm","Ví dụ giả định: có 1 con phụ thuộc, bảo hiểm 10,5%",2),"LỖI 1"))
X.append(sc(3,ln("hd","LỖI 2: TÍNH CHUNG CHO NGƯỜI LÀM NGẮN HẠN",3)+ln("ln","Không hợp đồng, hợp đồng <b>dưới 3 tháng</b> hoặc <b>đã nghỉ việc</b>",3)+ln("row","<span>Mỗi lần chi từ 5 triệu</span><b>Trừ 10%</b>",3)+ln("sm","Hợp đồng từ 3 tháng trở lên: tính theo bậc cùng lương",3),"LỖI 2"))
X.append(sc(4,ln("hd","LỖI 3: ĐÓNG BẢO HIỂM TRÊN TIỀN THƯỞNG",4)+ln("ok","Thưởng theo <b>kết quả kinh doanh, mức hoàn thành</b>: không đóng BHXH",4)+ln("no","Khoản <b>cố định, trả đều</b> mỗi kỳ lương dù tên là thưởng: vẫn có thể bị tính đóng",4),"LỖI 3"))
X.append(sc(5,ln("hd","LỖI 4: QUY CHẾ KHÔNG GHI ĐIỀU KIỆN VÀ MỨC",5)+ln("ln","Không ghi rõ thì <b>không được trừ</b> khi tính thuế TNDN",5)+ln("row","<span>500 triệu bị loại x 20%</span><b>Nộp thêm 100 triệu</b>",5)+ln("ln","<b>LỖI 5:</b> phát tiền mặt cho khoản thưởng lớn",5),"LỖI 4, 5"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"LIÊN HỆ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:radial-gradient(circle at 50% 0,#c0392b,{BG} 70%)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{GD};color:{INK};padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:56px;right:56px;top:130px;bottom:250px;display:flex;align-items:center}}
.env{{width:100%;background:#fff6e3;border:8px solid {GD};border-radius:30px;overflow:hidden;box-shadow:0 14px 0 #00000040,0 26px 50px #00000055}}
.flap{{background:linear-gradient(180deg,#d62d2d,#a31616);padding:30px 36px;text-align:center;border-bottom:8px solid {GD}}}.flap span{{font-size:42px;font-weight:900;color:{GD};letter-spacing:.1em}}
.card{{padding:40px 38px 52px;display:flex;flex-direction:column;gap:26px}}
.hd{{font-size:36px;font-weight:900;color:{RD};line-height:1.3}}
.ttl{{font-size:62px;font-weight:900;line-height:1.25;color:{INK}}}.ttl span{{color:{RD}}}
.ln{{font-size:44px;line-height:1.38;font-weight:600}}.ln b{{font-weight:900;color:{RD}}}
.sm{{font-size:33px;color:#7a5a3a;line-height:1.4;font-weight:600}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fde9c2;border-radius:16px;padding:22px 24px;font-size:36px}}.row b{{font-size:48px;font-weight:900;color:{RD};white-space:nowrap}}
.ok,.no{{border-radius:16px;padding:22px 26px;font-size:42px;line-height:1.35}}.ok{{background:#e4f3e6;border-left:12px solid #1f7a5a}}.no{{background:#fde4e2;border-left:12px solid {RD}}}.ok b{{color:#1f7a5a}}.no b{{color:{RD}}}
.call{{border:5px solid {LN};border-radius:18px;padding:20px 24px;text-align:center;background:#fff}}.call span{{display:block;font-size:26px;font-weight:800;color:#6b7280}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{LN};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Thưởng Tết 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
