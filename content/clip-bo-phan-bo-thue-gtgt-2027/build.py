#!/usr/bin/env python3
"""Dựng index.html (phong cách BẢN VẼ KỸ THUẬT: nền xanh kẻ ô, hộp viền trắng nét đứt, mũi tên nộp thuế) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
def sc(n,lab,body): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="tag">{lab}</div><div class="pad">{body}</div></section>'
def r(n,cls,body): return f'<div class="{cls} r{n}">{body}</div>'
def box(n,t,s,cls=""): return r(n,"box "+cls,f'<small>{t}</small><b>{s}</b>')
X=[]
X.append(sc(1,"TỪ 01/01/2027",r(1,"ttl","Xưởng, công trình ở <em>tỉnh khác</em>")+box(1,"Thuế GTGT","KHÔNG CÒN CHIA cho tỉnh đó","hi")+r(1,"note","Áp dụng cho xưởng và công trình thông thường")))
X.append(sc(2,"TRƯỚC ĐÂY NỘP TẠI ĐỊA PHƯƠNG",box(2,"Xưởng · hàng thuế 10%","2% doanh thu chưa thuế")+box(2,"Xưởng · hàng thuế 5%","1% doanh thu chưa thuế")+box(2,"Công trình từ 1 tỷ (gồm thuế)","1% doanh thu chưa thuế")+r(2,"note","Xưởng: trừ doanh nghiệp siêu nhỏ")))
X.append(sc(3,"VÍ DỤ GIẢ ĐỊNH",r(3,"ttl2","Xưởng: 10 tỷ tiền hàng<br>Cả công ty phải nộp <em>500 triệu</em>")+r(3,"pair",'<div><small>CÁCH CŨ · tỉnh có xưởng</small><b>200 triệu</b></div><div><small>CÁCH CŨ · trụ sở</small><b>300 triệu</b></div>')+r(3,"arrow","▼")+box(3,"TỪ 2027 · nộp tại trụ sở","500 triệu","hi")+r(3,"note","Tổng thuế không đổi")))
X.append(sc(4,"VẪN KHAI TẠI TỈNH ĐÓ",box(4,"Chi nhánh","Tự bán hàng, đủ điều kiện")+box(4,"Nhà máy","Sản xuất điện")+box(4,"Dự án","Nhà, hạ tầng để bán")+r(4,"warn","Thuế thu nhập doanh nghiệp là loại khác: <b>không đổi</b> theo mốc này")))
X.append(sc(5,"VIỆC ĐẦU NĂM CỦA KẾ TOÁN",r(5,"step",'<i>1</i><span>Liệt kê đơn vị ở tỉnh khác</span>')+r(5,"step",'<i>2</i><span>Xếp loại: khai tại trụ sở hay tại tỉnh</span>')+r(5,"step",'<i>3</i><span>Chỉnh phần mềm, lệnh nộp thuế</span>')))
X.append(sc(6,"LIÊN HỆ",r(6,"ttl","ĐẠI LÝ THUẾ <em>HƯNG PHÚC</em>")+box(6,"Gọi hoặc nhắn Zalo · tư vấn miễn phí","098.688.3137","hi call")+r(6,"warn","Like và Follow kênh để nhận thêm thông tin về chính sách thuế")))
body="\n".join(X)
css='''*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0b3d6e}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:#fff;background-color:#0b3d6e;background-image:linear-gradient(#ffffff17 2px,transparent 2px),linear-gradient(90deg,#ffffff17 2px,transparent 2px);background-size:60px 60px}
.clip{position:absolute;inset:0}
.tag{position:absolute;left:60px;top:90px;font-size:34px;font-weight:900;letter-spacing:.06em;border-bottom:6px solid #ffd23f;padding-bottom:10px}
.pad{position:absolute;left:60px;right:60px;top:200px;bottom:220px;display:flex;flex-direction:column;justify-content:center;gap:34px}
.ttl{font-size:70px;font-weight:900;line-height:1.25}.ttl2{font-size:48px;font-weight:800;line-height:1.4}em{font-style:normal;color:#ffd23f}
.box{border:4px dashed #cfe6ff;border-radius:14px;padding:30px 34px;background:#0a3560}
.box small{display:block;font-size:32px;color:#bcd8f5;font-weight:700;margin-bottom:10px}.box b{display:block;font-size:46px;font-weight:900;line-height:1.25}
.box.hi{border:6px solid #ffd23f;background:#0a2f55}.box.hi b{color:#ffd23f;font-size:60px}
.call b{font-size:92px!important}
.pair{display:flex;gap:24px}.pair div{flex:1;border:4px dashed #cfe6ff;border-radius:14px;padding:24px;background:#0a3560;text-align:center}.pair small{display:block;font-size:28px;color:#bcd8f5;font-weight:700;min-height:74px}.pair b{font-size:58px;font-weight:900}
.arrow{text-align:center;font-size:56px;color:#ffd23f;line-height:1}
.note{font-size:36px;color:#bcd8f5;font-weight:700;line-height:1.4}
.warn{font-size:40px;line-height:1.4;font-weight:700;background:#ffd23f;color:#0b2b4d;border-radius:14px;padding:28px 32px}
.step{display:flex;gap:28px;align-items:center;border:4px solid #cfe6ff;border-radius:16px;padding:34px 30px;background:#0a3560;font-size:44px;font-weight:800;line-height:1.3}.step i{flex:none;width:80px;height:80px;border-radius:50%;background:#ffd23f;color:#0b2b4d;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:44px;font-weight:900}
#bar{position:absolute;left:0;bottom:0;height:14px;width:0;background:#ffd23f;z-index:5}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Bỏ phân bổ thuế GTGT từ 2027</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T:.2f}" data-width="1080" data-height="1920">
{body}
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{TJ["tong"]:.2f}" data-track-index="4" data-volume="1"></audio>
<div id="bar" class="clip" data-start="0" data-duration="{T:.2f}" data-track-index="9"></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
const S={[round(x,2) for x in S]},D={[round(x,2) for x in dur]},N={N};
for(let i=0;i<N;i++){{const n=i+1,els=document.querySelectorAll('.r'+n),sec=document.getElementById('s'+n);
 const step=Math.min(1.7,(D[i]-3)/Math.max(1,els.length));
 els.forEach((e,k)=>tl.fromTo(e,{{y:30,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},S[i]+(i>0?.22:.12)+k*step));
 if(i<N-1) tl.to(sec,{{opacity:0,duration:.3,ease:'power1.in'}},S[i+1]-.12);
 if(i>0) tl.fromTo(sec,{{opacity:0}},{{opacity:1,duration:.2,ease:'power1.out'}},S[i]);}}
tl.to('#bar',{{width:'100%',duration:{T:.2f},ease:'none'}},0);
window.__timelines['main']=tl;
</script></body></html>'''
open("index.html","w").write(html); print("tổng",round(T,1),"giây")
