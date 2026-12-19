import json, re, wave, numpy as np
import os
W = os.path.expanduser("~/vedit/work/")
# (raw_start, raw_end, teks persis yang diucapkan)
S = [
 (67.55, 70.2, "alhamdulillah sampai saat ini saya memiliki"),      # 0 HOOK
 (70.55, 71.9, "karyawan yang"),                                     # 1
 (73.3, 74.3, "loyal.", {"hold": 0.35}),                              # 2
 (3.05, 5.4, "Perkenalkan nama saya Dicky Bisma Saputra.", {"notrim_end": True}),         # 3
 (7.45, 11.15, "Saya bertempat tinggal di Kasongan, Bantul, Yogyakarta."),  # 4
 (11.18, 13.55, "Saya adalah alumni"),                               # 5
 (14.92, 16.4, "inkubator"),                                         # 6
 (16.8, 20.2, "Kampus Dosen Jualan, angkatan ke-25."),               # 7
 (31.5, 34.95, "Saya selama 3 bulan waktu itu mengikuti dari A sampai Z."),  # 8
 (43.66, 44.42, "Saya menerapkan"),                                  # 9 (dengung motor sebelum & sesudahnya dibuang)
 (44.65, 48.05, "semua apa yang ilmu diajarkan waktu saya magang di"),  # 10
 (48.45, 51.25, "Kampus Dosen Jualan, yang sampai saat ini"),        # 10
 (51.7, 55.65, "saya mengamalkan, mengoptimalkan, mempraktekkan."),  # 11
 (56.05, 59.6, "Dari apa yang sudah saya dapatkan bisa untuk survive", {"notrim_end": True, "speech_end": 59.05}),  # 12
 (59.6, 64.25, "kegiatan ataupun bisnis yang berkelanjutan, mulai dari bisnis di bidang pendidikan,"),  # 13
 (64.75, 67.55, "kuliner, ataupun kerajinan, ataupun jasa, yang"),   # 14
 (67.55, 70.2, "alhamdulillah sampai saat ini saya memiliki"),       # 15
 (70.55, 71.9, "karyawan yang"),                                     # 16
 (73.3, 74.3, "loyal,"),                                             # 17
 (76.25, 79.0, "bersinergi langsung dengan apa yang saya inginkan."),  # 18
]
# rapatkan tepi pakai energi (10 ms)
w = wave.open(W + "a16.wav"); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100; e = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(x) - hop, hop)])
e = np.convolve(e, np.ones(5) / 5, "same"); TH = -24
def tight(a, b):
    i, j = int(a * 100), int(b * 100)
    while i < j - 10 and e[i] < TH: i += 1
    while j > i + 10 and e[j - 1] < TH: j -= 1
    return max(a, i / 100 - 0.06), min(b, j / 100 + 0.08)
segs, E, t = [], [], 0.0
for item in S:
    a, b, txt = item[:3]; o = item[3] if len(item) > 3 else {}
    a2, b2 = tight(a, b)
    if o.get("notrim_end"): b2 = b
    hold = o.get("hold", 0)
    segs.append([round(a2, 3), round(b2, 3)] + ([hold] if hold else []))
    se = o.get("speech_end", b2)
    E.append([round(t, 3), round(t + se - a2, 3), txt]); t += b2 - a2 + hold
for i, e_ in enumerate(E): print(i, e_[0], e_[1], round(e_[1] - e_[0], 2), e_[2])
ITALIC = {"magang", "alumni", "survive", "berkelanjutan", "bersinergi", "mempraktekkan", "inkubator"}
HI = {"karyawan", "loyal", "3", "bulan"}
words = []
for k, (a, b, txt) in enumerate(E):
    ws = [w_ for w_ in re.sub(r"[.,]", "", txt).split() if w_]
    tot = sum(len(w_) + 2 for w_ in ws); cur = a
    for w_ in ws:
        d = (b - a) * (len(w_) + 2) / tot; lw = w_.lower()
        st = "hi" if (lw in HI and k in (1, 2, 17, 18, 8)) else ("it" if lw in ITALIC else "")
        words.append([round(cur, 3), round(cur + d, 3), lw, st]); cur += d
U = W + "broll2/"; events = []
def clip(f, src, t0, t1, fit=False):
    ev = {"type": "clip", "file": U + f, "src_start": src, "t0": round(t0, 3), "t1": round(t1, 3)}
    if fit: ev["fit"] = True
    events.append(ev)
clip("k_1253.mov", 0.3, E[4][0] + 1.6, E[4][1])                  # Kasongan -> Nangsib Keramik
clip("u_angkatan25.mp4", 1.0, E[6][0], E[7][1])                  # alumni inkubator KDJ angkatan 25
clip("u_magang.mp4", 3.0, E[8][0] + 0.3, E[8][1], fit=True)      # 3 bulan magang
clip("u_diajarkan.mp4", 0.2, E[9][0] + 0.4, E[11][0] + 1.0)      # menerapkan yg diajarkan
clip("k_1273.mov", 0.2, E[13][0] + 0.4, E[13][1])                # survive -> toko gerabah penuh produk
clip("k_1260.mov", 0.2, E[14][0] + 2.45, E[14][1])               # bisnis berkelanjutan -> showroom
clip("k_1272.mov", 0.3, E[15][0] + 0.7, E[15][0] + 2.0)          # kerajinan
clip("k_1235.mov", 0.3, E[15][0] + 2.0, E[15][1])                # jasa / gerabah
clip("k_1226.mov", 0.3, E[17][0], E[18][1])                      # karyawan
events.append({"type": "emph", "t0": E[12][0], "t1": E[12][1] + 0.15, "box": "DIAMALKAN SAMPAI SEKARANG", "sub": [["bukan cuma ", ""], ["dicatat", "it"]]})
events.append({"type": "emph", "t0": E[14][0] + 0.15, "t1": E[14][0] + 2.45, "box": "BISNIS BERKELANJUTAN", "sub": [["pendidikan · kuliner · ", ""], ["kerajinan · jasa", "it"]]})
events.sort(key=lambda e_: e_["t0"])
ends = [E[i + 1][0] for i in range(len(E) - 1)] + [E[-1][1]]
zooms = [[E[i][0], ends[i] + 0.001, [1.0, 1.12, 1.06][i % 3]] for i in range(len(E))]
zooms[0][2] = 1.22; zooms[1][2] = 1.32; zooms[2][2] = 1.42   # hook: punch-in bertahap
TR = E[3][0]                                                  # transisi khusus hook -> isi
ztrans = [{"t": round(TR, 3), "d": 0.8}]
flashes = [round(E[8][0] - 0.05, 3), round(E[13][0] - 0.05, 3), round(E[16][0] - 0.05, 3)]
A = W + "audio_assets/"
def Sx(t, f, peak, g): return [round(max(0, t - peak), 3), A + f + ".mp3", g]
sfx = [[0.0, A + "riser_01_trim.mp3", 0.3]]
for e_ in events:
    if e_["type"] == "clip": sfx.append(Sx(e_["t0"], "shutter_alt", 0.21, 0.55))
    if e_["type"] == "emph": sfx += [Sx(e_["t0"], "whoosh_simple", 0.15, 0.5), Sx(e_["t0"] + 0.12, "pop", 0.22, 0.55)]
for f in flashes: sfx.append(Sx(f, "shutter_alt", 0.21, 0.5))
sfx.append(Sx(E[2][1] - 0.02, "impact", 0.35, 0.35))   # akhir hook
sfx.append(Sx(TR, "whoosh_cinematic", 0.85, 0.5))      # transisi hook
speech_end = E[-1][1]
sfx.append(Sx(speech_end + 0.9, "ding", 0.19, 0.3))
ORANGE = [233, 84, 17]
plan = {
    "source": W + "raw.mp4", "output": W + "kdj_alumni_bisma_v3.mp4", "grade": "joe",
    "frame": {"x": 0, "y": 0, "w": 1080, "h": 1920, "r": 0},
    "segments": segs, "focus": [0.5, 0.45],
    "accent": ORANGE, "accent_text": [251, 150, 67],
    "chapter": "CERITA ALUMNI", "chapter_desc": "Dicky Bisma Saputra · inkubator KDJ angkatan 25", "chapter_y": 250,
    "logo": {"file": W + "assets/logo_kdj.png", "width": 330, "y": 130, "overlay": True},
    "logo_end_y": 640, "top_shade": 420,
    "caption": {"x": 540, "y": 1330, "size": 88, "center": True},
    "emph_y": 1300,
    "words": words, "sfx": sfx, "tail": 5.0,
    "end_message": [["Mau belajar bisnis supaya sukses", "", 56], ["seperti Mas Bisma?", "it", 70], ["GABUNG KAMPUS DOSEN JUALAN", "box", 52], ["info & daftar: link di bio @kampusdosenjualan", "dim", 32]],
    "music": {"file": A + "music_upbeat_motivation_atlas.mp3", "start": 4.0, "gain": 0.2, "fadeout": 2.0, "tail_boost": 1.6, "duck_threshold": 0.05, "duck_ratio": 3},
    "events": events, "zooms": zooms, "flashes": flashes, "ztrans": ztrans,
}
json.dump(plan, open(W + "plan_v3.json", "w"), indent=1, ensure_ascii=False)
print(len(words), "words; speech_end", round(speech_end, 2))
