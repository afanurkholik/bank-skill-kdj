"""Transkrip VO (mp3/wav) jadi waktu per kata. Pakai: python3 transcribe_vo.py vo.mp3 out.json"""
import sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
m = WhisperModel("small", device="cpu", compute_type="int8")
a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
segs, _ = m.transcribe(x, language="id", word_timestamps=True)
ws = [(round(w.start, 2), round(w.end, 2), w.word.strip()) for s in segs for w in s.words]
json.dump(ws, open(out, "w"))
for w in ws: print(w)
