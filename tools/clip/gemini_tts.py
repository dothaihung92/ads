#!/usr/bin/env python3
"""Tạo giọng đọc Gemini cho từng đoạn trong loi-doc.json -> assets/tN.wav. Dùng: gemini_tts.py <loi-doc.json> <thư mục ra> [voice]"""
import sys, os, json, base64, time, wave, urllib.request, urllib.error
src, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "Kore"
key = os.environ["GEMINI_API_KEY"]
MODELS = ["gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
STYLE = "Đọc bằng tiếng Việt như một kế toán trưởng đang nói chuyện thân mật, rõ ràng, tốc độ vừa phải, ngắt nghỉ tự nhiên, đọc chính xác từng con số: "
os.makedirs(out, exist_ok=True)
def tts(text):
    for attempt in range(8):
        model = MODELS[(attempt // 3) % 2]
        body = {"contents": [{"parts": [{"text": STYLE + text}]}],
                "generationConfig": {"responseModalities": ["AUDIO"],
                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=120))
            return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        except urllib.error.HTTPError as e:
            print(" lỗi", e.code, model, "thử lại", file=sys.stderr); time.sleep(8 * (attempt + 1))
        except Exception as e:
            print(" lỗi", type(e).__name__, file=sys.stderr); time.sleep(5)
    raise SystemExit("TTS thất bại")
for i, t in enumerate(json.load(open(src)), 1):
    p = f"{out}/t{i}.wav"
    if os.path.exists(p): continue
    pcm = tts(t)
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    print("ok", p, len(pcm) / 48000, "s")
