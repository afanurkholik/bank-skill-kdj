"""Cek setiap segmen audio di plan: transkrip ulang tiap potongan supaya tidak ada kata terpotong.
Pakai: python3 verify_cuts.py work/plan.json work/a16_combo.wav"""
import json, wave, sys, numpy as np
from faster_whisper import WhisperModel
p = json.load(open(sys.argv[1])); w = wave.open(sys.argv[2])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
pad = np.zeros(8000, np.float32)
for sg in p['segments']:
    a, b = sg[0], sg[1]
    s, _ = m.transcribe(np.concatenate([pad, x[int(a * 16000):int(b * 16000)], pad]), language='id', beam_size=5, condition_on_previous_text=False)
    print(f'{a:.2f}-{b:.2f} |', ' '.join(t.text.strip() for t in s))
