"""Bangun timeline rapat dari kalimat hasil ASR.
python3 build_timeline.py sentences.json audio16k.wav timeline.json
sentences.json: [[start, end, "teks", {"drop": true} | {"cut_start": 34.27, "text": "teks baru"} | {}], ...]
- tepi kalimat dipangkas ke suara asli (buang noise hening di awal/akhir)
- jeda >= 0.25 s di dalam kalimat dipotong (pad 0.08 s)
- {"drop": true}: kalimat dibuang (mis. pengulangan); entri tetap ada dengan teks kosong supaya indeks tidak bergeser
- {"cut_start": t, "text": "..."}: buang kata di awal kalimat (mis. "kira-kira"); cari t dengan find_cut.py
Output: {"segs": [[a,b],...], "E": [[t0,t1,teks],...]} (waktu E sudah di timeline baru)
"""
import json, sys, wave, numpy as np
S = json.load(open(sys.argv[1]))
w = wave.open(sys.argv[2]); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = int(w.getframerate() * 0.05)
db = 20 * np.log10(np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x), hop)]) + 1e-9)
def floor(t):
    i0, i1 = max(0, int((t - 4) / 0.05)), int((t + 4) / 0.05); return np.percentile(db[i0:i1], 15)
segs = []; pad = 0.08; E0 = []
for row in S:
    a, b, txt = row[:3]; opt = row[3] if len(row) > 3 else {}
    if opt.get("drop"): E0.append([a, a, ""]); continue
    if "cut_start" in opt: a = opt["cut_start"]; txt = opt.get("text", txt)
    thr = max(floor((a + b) / 2) + 8, -23.0)
    i0, i1 = int(a / 0.05), int(b / 0.05); act = db[i0:i1] > thr; idx = np.where(act)[0]
    if len(idx) == 0: E0.append([a, a, ""]); continue
    a2 = a + idx[0] * 0.05; b2 = a + (idx[-1] + 1) * 0.05; E0.append([a2, b2, txt])
    j0, j1 = int(a2 / 0.05), int(b2 / 0.05); act = db[j0:j1] > thr; cur = a2; j = 0; n = len(act)
    while j < n:
        if not act[j]:
            k = j
            while k < n and not act[k]: k += 1
            ga, gb = a2 + j * 0.05, a2 + k * 0.05
            if gb - ga >= 0.25: segs.append((cur - pad, ga + pad)); cur = gb
            j = k
        else: j += 1
    segs.append((cur - pad, b2 + 0.1))
segs = sorted(segs); m = []
for s in segs:
    if m and s[0] <= m[-1][1]: m[-1] = (m[-1][0], max(m[-1][1], s[1]))
    else: m.append(s)
def remap(t):
    out = 0
    for a, b in m:
        if t < a: return out
        if t <= b: return out + (t - a)
        out += b - a
    return out
E = [[round(remap(a), 3), round(remap(b), 3), t] for a, b, t in E0]
json.dump({"segs": [[float(a), float(b)] for a, b in m], "E": E}, open(sys.argv[3], "w"), ensure_ascii=False, indent=0)
for i, e in enumerate(E): print(i, e)
print("total", round(sum(b - a for a, b in m), 2), "s,", len(m), "segmen")
