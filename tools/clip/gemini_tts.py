#!/usr/bin/env python3
"""Tạo giọng đọc Gemini cho từng đoạn trong loi-doc.json -> assets/tN.wav. Dùng: gemini_tts.py <loi-doc.json> <thư mục ra> [voice]"""
import sys, os, json, base64, time, wave, urllib.request, urllib.error
src, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "Kore"
key = os.environ["GEMINI_API_KEY"]
MODELS = ["gemini-3.1-flash-tts-preview", "gemini-3.8-flash-tts"]
STYLE = ""
os.makedirs(out, exist_ok=True)
def tts(text):
    for attempt in range(14):
        model = MODELS[attempt % 2]
        body = {"contents": [{"parts": [{"text": STYLE + text}]}],
                "generationConfig": {"responseModalities": ["AUDIO"],
                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=120))
            return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        except urllib.error.HTTPError as e:
            print(" lỗi", e.code, model, "thử lại", file=sys.stderr); time.sleep(min(60, 6 * (attempt + 1)))
        except Exception as e:
            print(" lỗi", type(e).__name__, file=sys.stderr); time.sleep(5)
    raise SystemExit("TTS thất bại")
import re, struct, subprocess
MUC_TIEU_SDT = float(os.environ.get("MUC_TIEU_SDT", "3.2"))  # giây cho cả chuỗi số điện thoại
def ghi_wav(path, pcm):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
def cat_rac(path):
    """Gemini TTS đuôi có ~0,15 giây nhiễu to và xung ở mẫu đầu: cắt trước khi ghép (giống chuan_hoa_giong.py)."""
    w = wave.open(path); sr = w.getframerate(); n = w.getnframes(); x = struct.unpack("<%dh" % n, w.readframes(n)); w.close()
    win = int(sr * 0.004); lim = 32768 * 0.5; k = n; end = n
    while k - win > win * 4:
        pk = max(abs(q) for q in x[k - win:k])
        if pk >= lim or pk <= 2: k -= win; end = k
        else: break
    end = max(win * 4, end - int(sr * 0.008)); start = int(sr * 0.008)
    ghi_wav(path, struct.pack("<%dh" % (end - start), *x[start:end]))
def ghep_sdt(text, dst):
    """Đoạn có [[số điện thoại]]: đọc ba phần riêng, phần số đọc nhanh (TOC_DO_SDT), nén quãng nghỉ giữa các chữ số, rồi ghép liền mạch."""
    m = re.match(r"(.*?)\[\[(.*?)\]\](.*)", text, re.S); parts = [m.group(1).strip(), m.group(2).strip(), m.group(3).strip()]
    tmp = dst + ".parts"; os.makedirs(tmp, exist_ok=True); fs = []
    for k, t in enumerate(parts):
        if not t: continue
        f = f"{tmp}/p{k}.wav"; ghi_wav(f, tts(t)); cat_rac(f)
        g = f"{tmp}/p{k}f.wav"; cat = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        if k == 1: cat = "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.15:stop_threshold=-42dB:stop_silence=0.06," + cat
        subprocess.run(["ffmpeg", "-y", "-i", f, "-af", cat, g], check=True, stderr=subprocess.DEVNULL)
        if k == 1:  # số điện thoại: tăng tốc để chuỗi 10 chữ số dài khoảng MUC_TIEU_SDT giây (người nói thật khoảng 3 giây), không chậm hơn 1,1 lần, không quá 1,6 lần
            d0 = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", g]).decode())
            tempo = min(1.6, max(1.1, d0 / MUC_TIEU_SDT)); h = f"{tmp}/p{k}t.wav"
            subprocess.run(["ffmpeg", "-y", "-i", g, "-af", f"atempo={tempo:.3f}", h], check=True, stderr=subprocess.DEVNULL); g = h; print(f"  số điện thoại: {d0:.2f}s -> tăng tốc x{tempo:.2f}")
        f = g
        fs.append(f)
    gap = f"{tmp}/gap.wav"; subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.09", gap], check=True, stderr=subprocess.DEVNULL)
    lst = f"{tmp}/list.txt"
    with open(lst, "w") as fh:
        for i2, f in enumerate(fs):
            fh.write(f"file '{os.path.abspath(f)}'\n")
            if i2 < len(fs) - 1: fh.write(f"file '{os.path.abspath(gap)}'\n")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "24000", "-ac", "1", dst], check=True, stderr=subprocess.DEVNULL)
for i, t in enumerate(json.load(open(src)), 1):
    p = f"{out}/t{i}.wav"
    if os.path.exists(p): continue
    # LƯU Ý (15/12/2026): ghép nhiều lần gọi TTS làm giọng mỗi đoạn một khác (chủ nghe thấy "nhiều giọng"). Vì vậy KHÔNG dùng ghep_sdt nữa;
    # dấu [[ ]] chỉ để đánh dấu số điện thoại, đoạn vẫn được đọc MỘT lần duy nhất để giữ một giọng.
    t = t.replace("[[", "").replace("]]", "")
    pcm = tts(t)
    ghi_wav(p, pcm)
    print("ok", p, len(pcm) / 48000, "s")
