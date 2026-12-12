#!/usr/bin/env python3
"""Làm mượt giọng đọc từ các đoạn t1..tN.wav (mỗi cảnh một đoạn):
 - rút ngắn các quãng lặng dài bên trong (giữ ~0,26 giây, nối mờ 25ms), cắt lặng đầu/cuối
 - lọc tiếng ù thấp, nén nhẹ, chuẩn hóa âm lượng đều nhau (-16 LUFS)
 - làm mờ đuôi 150ms và đầu 40ms (không bị tiếng tách khi cắt) + tiếng nền phòng cực nhỏ (không có im lặng tuyệt đối)
 - ghép với khoảng nghỉ tự nhiên giữa các cảnh (mặc định 0,30 giây)
Dùng: chuan_hoa_giong.py <thư mục assets> <số đoạn> [khoang_nghi=0.30]
Ghi: assets/pN.wav, assets/voice.wav, assets/timings.json (thời điểm bắt đầu và độ dài từng đoạn trong voice.wav)."""
import sys, subprocess, json, os
d, n = sys.argv[1], int(sys.argv[2]); gap = float(sys.argv[3]) if len(sys.argv) > 3 else 0.30
def run(*a): subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
import re, struct, wave
def cat_rac(src, dst):
    """Gemini TTS thường kết thúc bằng ~0,15 giây nhiễu cường độ tối đa (xung rè) và có xung ở mẫu đầu: đây là nguồn tiếng tạch/rẹt.
    Cắt 8ms đầu, và lùi từ cuối qua các ô 4ms cho tới khi gặp đuôi tiếng nói thật (đỉnh dưới -6 dB và khác im lặng số)."""
    w = wave.open(src); sr = w.getframerate(); n = w.getnframes(); x = struct.unpack("<%dh" % n, w.readframes(n)); w.close()
    win = int(sr * 0.004); lim = 32768 * 0.5
    end = n
    k = n
    while k - win > win * 4:
        seg = x[k - win:k]; pk = max(abs(q) for q in seg)
        if pk >= lim or pk <= 2: k -= win; end = k      # nhiễu to hoặc im lặng số ở cuối: bỏ
        else: break
    # đuôi thật còn lại: bỏ thêm 8ms để chắc không dính mép nhiễu
    end = max(win * 4, end - int(sr * 0.008)); start = int(sr * 0.008)
    out = wave.open(dst, "wb"); out.setnchannels(1); out.setsampwidth(2); out.setframerate(sr); out.writeframes(struct.pack("<%dh" % (end - start), *x[start:end])); out.close()
    print(f"  cắt rác {src}: bỏ {(n-end)/sr*1000:.0f}ms cuối, 8ms đầu")
KEEP = 0.26  # giây: độ dài tối đa của mỗi quãng nghỉ bên trong một đoạn
def compact(src, dst):
    """Cắt bỏ phần giữa của các quãng lặng dài hơn KEEP, giữ KEEP giây, nối lại có làm mờ 25ms."""
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=noise=-42dB:d=0.30", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
    cuts = [(a + KEEP / 2, b - KEEP / 2) for a, b in zip(st, en) if b - a > KEEP + 0.04 and a > 0.2 and b < total - 0.2]
    if not cuts: subprocess.run(["ffmpeg", "-y", "-i", src, "-c", "copy", dst], check=True, stderr=subprocess.DEVNULL); return
    keep, pos = [], 0.0
    for a, b in cuts: keep.append((pos, a)); pos = b
    keep.append((pos, total))
    fc = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.025,afade=t=out:st={max(0,b-a-0.025):.3f}:d=0.025[k{i}];" for i, (a, b) in enumerate(keep))
    fc += "".join(f"[k{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]"
    subprocess.run(["ffmpeg", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]", dst], check=True, stderr=subprocess.DEVNULL)
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())
F = ("silenceremove=start_periods=1:start_silence=0.03:start_threshold=-45dB:detection=peak,"
     "areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB:detection=peak,areverse,"
     "highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,"
     "loudnorm=I=-16:TP=-1.5:LRA=6,aresample=48000")
parts, timings, t = [], [], 0.0
for i in range(1, n + 1):
    out = f"{d}/p{i}.wav"; cat_rac(f"{d}/t{i}.wav", f"{d}/_r{i}.wav"); compact(f"{d}/_r{i}.wav", f"{d}/_c{i}.wav"); run("ffmpeg", "-y", "-i", f"{d}/_c{i}.wav", "-af", F, "-ac", "1", out)
    L = dur(out)
    fo = f"{d}/_f{i}.wav"   # làm mờ đuôi 150ms (cong sin) và đầu 40ms để không bị tiếng tách khi cắt
    run("ffmpeg", "-y", "-i", out, "-af", f"afade=t=in:d=0.04:curve=qsin,afade=t=out:st={L-0.15:.3f}:d=0.15:curve=qsin", fo); os.replace(fo, out)
    L = dur(out); timings.append({"i": i, "start": round(t, 3), "len": round(L, 3)}); t += L + (gap if i < n else 0)
    parts.append(out)
sil = f"{d}/_gap.wav"; run("ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", str(gap), sil)
lst = f"{d}/_list.txt"
with open(lst, "w") as f:
    for i, p in enumerate(parts):
        f.write(f"file '{os.path.abspath(p)}'\n")
        if i < n - 1: f.write(f"file '{os.path.abspath(sil)}'\n")
raw = f"{d}/_raw.wav"
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "48000", "-ac", "1", raw)
# tiếng nền phòng cực nhỏ (~-62 dB) phủ suốt đoạn, để không bao giờ có im lặng số tuyệt đối (tránh tiếng rẹt khi bật/tắt tiếng)
run("ffmpeg", "-y", "-i", raw, "-f", "lavfi", "-i", "anoisesrc=color=brown:amplitude=0.0012:sample_rate=48000", "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89", "-ar", "48000", "-ac", "1", f"{d}/voice.wav")
os.remove(raw)
json.dump({"gap": gap, "tong": round(dur(f"{d}/voice.wav"), 3), "doan": timings}, open(f"{d}/timings.json", "w"), indent=1)
print(json.dumps({"tong": round(dur(f"{d}/voice.wav"), 2), "doan": timings}))
