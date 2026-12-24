#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#eef6f1"; INK="#10261a"; LN="#0e7a4b"; RD="#c0392b"; MU="#5d6f64"
def sc(n,body,tt): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="hdr"><span>{tt}</span></div><div class="line">{body}</div></div></section>'
def st(body,r,cls=""): return f'<div class="st {cls} r{r}"><i></i><div>{body}</div></div>'
X=[]
X.append(sc(1,st("<h2>Nộp hồ sơ hoàn thuế GTGT, bao lâu cơ quan thuế phải trả lời?</h2>",1)+st("Hai nhóm hồ sơ, <b>hai cách đếm ngày</b>",1)+st("Bộ Tài chính, đối thoại <b>23/12/2026</b>: mọi công ty xuất khẩu xét theo một trong hai cách",1),"TUYẾN HOÀN THUẾ"))
X.append(sc(2,st("<small>NHÓM 1</small><b>Hoàn trước, kiểm tra sau</b>Trả lời chậm nhất <b>6 ngày làm việc</b>, đếm từ ngày có <b>thông báo tiếp nhận</b>",2,"a")+st("<small>NHÓM 2</small><b>Kiểm tra trước, hoàn sau</b>Trả lời chậm nhất <b>10 ngày làm việc</b>, đếm từ ngày có <b>kết luận kiểm tra</b>",2,"b"),"HAI CÁCH ĐẾM"))
X.append(sc(3,st("<b>Ngày 0</b> Công ty nộp hồ sơ",3)+st("<b>Trong 3 ngày làm việc</b> Cơ quan thuế báo có tiếp nhận hay không",3)+st("<b>Trả lời</b> Quyết định hoàn hoặc không hoàn",3)+st("Chưa phải ngày <b>tiền về tài khoản</b>",3,"warn"),"BƯỚC CHUNG"))
X.append(sc(4,st("Xin hoàn <b>lần đầu</b>: luôn kiểm tra trước",4)+st("Từng bị xử lý <b>trốn thuế</b>: 2 năm sau đều kiểm tra trước",4)+st("Hồ sơ <b>rủi ro cao</b>: thường kiểm tra trước",4)+st("Cơ quan thuế <b>xếp nhóm</b>, công ty không tự chọn",4,"warn"),"AI KIỂM TRA TRƯỚC"))
X.append(sc(5,st("<small>VÍ DỤ GIẢ ĐỊNH · công ty đã từng được hoàn</small>Nộp <b>Thứ Hai 04/01/2027</b>",5)+st("Tiếp nhận chậm nhất <b>Thứ Năm 07/01</b>",5)+st("Trả lời chậm nhất <b>Thứ Sáu 15/01/2027</b>",5)+st("Xin hoàn lần đầu: thời gian kiểm tra <b>cộng thêm tối đa 10 ngày làm việc</b>",5,"warn"),"ĐẾM NGÀY"))
X.append(sc(6,'<div class="st r6"><i></i><div><h2>Cần hỗ trợ kế toán, quyết toán thuế?</h2></div></div><div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"ĐẠI LÝ THUẾ HƯNG PHÚC"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:{BG}}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{LN};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:70px;right:70px;top:130px;bottom:250px;display:flex;flex-direction:column;justify-content:center;gap:34px}}
.hdr{{align-self:flex-start;background:{LN};color:#fff;border-radius:50px;padding:16px 34px;font-size:34px;font-weight:900;letter-spacing:.05em}}
.line{{position:relative;display:flex;flex-direction:column;gap:30px;padding-left:80px}}.line:before{{content:"";position:absolute;left:25px;top:20px;bottom:20px;width:14px;background:{LN};border-radius:7px}}
.st{{position:relative;font-size:42px;line-height:1.38;background:#fff;border-radius:18px;padding:22px 28px;box-shadow:0 6px 0 #00000014}}
.st i{{position:absolute;left:-76px;top:50%;margin-top:-26px;width:52px;height:52px;border-radius:50%;background:#fff;border:12px solid {LN}}}
.st b{{color:{LN};font-weight:900}}.st h2{{font-size:56px;line-height:1.25}}.st small{{display:block;font-size:28px;font-weight:900;color:{MU};letter-spacing:.06em;margin-bottom:6px}}
.st.a{{border-left:14px solid {LN}}}.st.b{{border-left:14px solid #e08a00}}.st.a b:first-of-type,.st.b b:first-of-type{{display:block;font-size:46px;margin-bottom:6px;color:#10261a}}.st.warn{{background:#fdeceb;color:{RD}}}.st.warn b{{color:{RD}}}
.call{{border:5px solid {LN};border-radius:18px;padding:20px 24px;text-align:center;background:#fff}}.call span{{display:block;font-size:26px;font-weight:800;color:#6b7280}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{LN};color:#fff;border-radius:16px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{RD};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Thời hạn hoàn thuế GTGT</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
