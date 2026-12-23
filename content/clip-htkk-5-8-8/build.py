#!/usr/bin/env python3
"""Dựng index.html (phong cách TỜ LỊCH XÉ: nền kem, mỗi cảnh là một tờ lịch có dải đỏ và hai lỗ gáy) từ assets/timings.json. Chạy: python3 build.py"""
import json
TJ=json.load(open("assets/timings.json")); TM=TJ["doan"]; N=len(TM)
LEAD=.30; OVER=.45; TAIL=.6
SP=[x["start"] for x in TM]; LN=[x["len"] for x in TM]
S=[0.0]+[SP[i]-LEAD for i in range(1,N)]
T=SP[-1]+LN[-1]+TAIL
dur=[(S[i+1]+OVER if i<N-1 else T)-S[i] for i in range(N)]
BG="#cfd8e3"; INK="#1b2430"; BL="#1f5fd1"; GR="#1f7a5a"; RD="#c0392b"; MU="#5b6878"; OR="#e08a00"
def sc(n,body,tt="HTKK 5.8.8"): return f'<section id="s{n}" class="clip" data-start="{S[n-1]:.2f}" data-duration="{dur[n-1]:.2f}" data-track-index="{n%2}"><div class="cnt">{n}/{N}</div><div class="pad"><div class="win"><div class="tb"><i></i><i></i><i></i><span>{tt}</span></div><div class="wb">{body}</div></div></div></section>'
def ln(cls,body,r): return f'<div class="ln {cls} r{r}">{body}</div>'
X=[]
X.append(sc(1,ln("hd","HTKK 5.8.8 · Thông báo 22/12/2026",1)+ln("ttl",'Công ty lập tờ khai GTGT <span>có phải cài bản mới?</span>',1)+ln("sm","Phần mềm hỗ trợ kê khai của Cục Thuế",1)))
X.append(sc(2,ln("hd","BẢN NÀY SỬA GÌ?",2)+ln("ok","Sửa trên <b>phần mềm</b>",2)+ln("no","Không đổi <b>mức thuế</b>",2)+ln("no","Không đổi <b>hạn nộp</b>",2)+ln("sm","Dùng bản mới khi lập hồ sơ có phần được sửa, từ <b>21/12/2026</b>",2),"Thông báo"))
X.append(sc(3,ln("hd","BA NHÓM ĐƯỢC SỬA",3)+ln("box","<b>Tờ khai 01/GTGT</b><small>Phụ lục 01-8 (đề nghị hoàn thuế), khai bổ sung, bảng chia thuế cho tỉnh có nhà máy</small>",3)+ln("box","<b>Tờ khai 04/GTGT</b><small>Xuất tệp XML khi ô [21a] hoặc [21b] là số âm</small>",3)+ln("box","<b>Bảng kê thuế nộp thay</b><small>Ô số chứng từ gõ được cả chữ</small>",3),"Nội dung nâng cấp"))
X.append(sc(4,ln("hd","HẠN NỘP KHÔNG ĐỔI",4)+ln("row","<span>Khai theo tháng: tờ khai tháng 12/2026</span><b>Thứ Tư 20/01/2027</b>",4)+ln("row","<span>Khai theo quý: quý IV/2026</span><b>Thứ Hai 01/02/2027</b>",4)+ln("sm","Cài sớm, đừng đợi sát hạn",4),"Hạn nộp"))
X.append(sc(5,ln("hd","CÀI VÀ KIỂM TRA GỌN",5)+ln("it",'<i>1</i><div>Sao lưu dữ liệu trước khi cài</div>',5)+ln("it",'<i>2</i><div>Tải bộ cài ở trang Hỗ trợ kê khai của <b>Cục Thuế</b></div>',5)+ln("it",'<i>3</i><div>Kiểm tra số phiên bản <b>5.8.8</b>, mở tờ khai đang làm để rà</div>',5)+ln("it",'<i>4</i><div>Xuất <b>XML</b> rồi nộp</div>',5),"Cài đặt"))
X.append(sc(6,ln("hd","ĐẠI LÝ THUẾ HƯNG PHÚC",6)+ln("ttl","Cần hỗ trợ kế toán, quyết toán thuế?",6)+'<div class="call r6"><span>GỌI HOẶC NHẮN ZALO · TƯ VẤN MIỄN PHÍ</span><b>098.688.3137</b></div><div class="cta2 r6">Like và Follow kênh để nhận thêm thông tin về chính sách thuế</div>',"Liên hệ"))
body="\n".join(X)
css=f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{BG}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans','Noto Sans',Arial,sans-serif;color:{INK};background:linear-gradient(160deg,#dfe7f1,#b9c6d6)}}
.clip{{position:absolute;inset:0}}
.cnt{{position:absolute;right:56px;top:50px;font-size:28px;font-weight:800;background:{INK};color:#fff;padding:6px 16px;border-radius:20px;z-index:3}}
.pad{{position:absolute;left:60px;right:60px;top:130px;bottom:250px;display:flex;align-items:center}}
.win{{width:100%;background:#fff;border-radius:18px;box-shadow:0 14px 0 #0000002a,0 24px 44px #0000003a;overflow:hidden}}
.tb{{display:flex;align-items:center;gap:12px;background:{BL};padding:20px 26px}}.tb i{{width:22px;height:22px;border-radius:50%;background:#ffffff88}}.tb span{{margin-left:12px;color:#fff;font-size:32px;font-weight:800}}
.wb{{padding:44px 40px 54px;display:flex;flex-direction:column;gap:28px}}
.hd{{font-size:36px;font-weight:900;color:{BL};letter-spacing:.04em;border-bottom:4px solid {BL}33;padding-bottom:12px}}
.ttl{{font-size:64px;font-weight:900;line-height:1.25}}.ttl span{{color:{BL}}}
.ln{{font-size:44px;line-height:1.35;font-weight:600}}.ln b{{font-weight:900;color:{BL}}}
.sm{{font-size:34px;color:{MU};line-height:1.4;font-weight:600}}.sm b{{color:{INK}}}
.ok,.no{{border-radius:14px;padding:22px 26px;font-size:46px;font-weight:700}}.ok{{background:#e5f5ec;border-left:12px solid {GR}}}.no{{background:#eef1f5;border-left:12px solid #9aa6b5}}.ok b{{color:{GR}}}
.box{{border:4px solid #c6d2e3;border-radius:14px;padding:24px 28px;font-size:46px;background:#f6f9fd}}.box small{{display:block;font-size:33px;color:{MU};margin-top:8px;font-weight:500;line-height:1.35}}
.row{{display:flex;flex-direction:column;gap:6px;background:#f6f9fd;border-radius:14px;padding:22px 26px;font-size:36px}}.row b{{font-size:58px;color:{BL};font-weight:900}}
.it{{display:flex;gap:20px;align-items:flex-start;font-size:42px;line-height:1.35;background:#f6f9fd;border-radius:14px;padding:18px 22px}}.it i{{flex:none;width:58px;height:58px;background:{BL};color:#fff;border-radius:10px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:36px}}.it b{{color:{BL}}}
.call{{border:5px solid {BL};border-radius:16px;padding:20px 24px;text-align:center}}.call span{{display:block;font-size:26px;font-weight:800;color:{MU}}}.call b{{font-size:88px;font-weight:900;color:{RD};line-height:1.15}}
.cta2{{font-size:36px;font-weight:800;background:{BL};color:#fff;border-radius:14px;padding:22px 24px;line-height:1.35;text-align:center}}
#bar{{position:absolute;left:0;bottom:0;height:14px;width:0;background:{BL};z-index:5}}'''
html=f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>HTKK 5.8.8</title><script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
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
