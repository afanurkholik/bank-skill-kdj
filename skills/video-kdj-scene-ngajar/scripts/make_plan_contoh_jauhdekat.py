import json, re, os
W = os.path.expanduser("~/vedit/work/")
WORDS = json.load(open(W + "words.json"))
O4, O5 = 127.6 - 163.0, 135.8
for nm, off in (("IMG_1864", O4), ("IMG_1865", O5)):
    ws = [[w[0] + off, w[1] + off, w[2].strip()] for sg in json.load(open(W + "tr/" + nm + ".json")) for w in sg[3]]
    m = []
    for w in ws:
        if m and m[-1][2] == "tau" and w[2].startswith("hitmu"): m[-1] = [m[-1][0], w[1], "tauhidmu"]; continue
        m.append(w)
    WORDS += m
S = [
 (106.24, 108.98, "Kenapa ada orang Papua datang belajar ke sini?"),                       # 0 HOOK
 (109.16, 111.80, "Kenapa ada orang Aceh datang belajar ke sini, gitu?", {"hold": 0.35}),  # 1 HOOK
 (15.60, 19.50, "Teman-teman yang, siapa yang Jogja asli boleh angkat tangan, yang Jogja asli?"),  # 2
 (46.70, 50.50, "Dari Jalan Magelang, dari Jalan Kaliurang, ke Piyungan rasanya jauh nggak?"),  # 3
 (51.45, 52.98, "Jauh, pasti.", {"gain": 5}),                                               # 4
 (53.98, 58.10, "Apalagi orangnya Wates, suruh ke sini gitu, oh itu terasa jauh, gitu."), # 5
 (60.40, 63.12, "Tetapi ada hal yang unik, ada hal yang unik."),                          # 6
 (63.40, 68.70, "Dan ini kejadiannya nggak cuma di sini, di mana-mana juga kejadiannya sama seperti itu, gitu."),  # 7
 (70.90, 75.40, "Orang Gunung Kidul, yang rumahnya di Patuk, Patuk itu kan perbatasan sini gitu ya."),  # 8
 (75.40, 79.06, "Disuruh ke Semanu, itu akan merasa wuadoh men, gitu."),                  # 9
 (79.06, 83.00, "Tapi begitu disuruh ke Malioboro, itu terasa dekat."),                    # 10
 (83.00, 86.84, "Padahal jaraknya lebih jauh ke Malioboro daripada ke Semanu, gitu."),    # 11
 (93.84, 98.10, "Tapi pertanyaan saya, kenapa ada orang Bogor datang ke sini, pada belajar?"),  # 12
 (102.12, 104.34, "Kenapa ada orang Pati datang ke sini?"),                                # 13
 (106.30, 109.10, "Kenapa ada orang Papua datang belajar ke sini?"),                       # 15
 (109.10, 111.80, "Kenapa ada orang Aceh datang belajar ke sini, gitu?"),                  # 16
 (120.46, 122.20, "Ada yang datang ke sini dari Tegal, gitu."),                            # 17
 (113.12, 115.45, "Kalau mau dipikir, jauhnya mana lebih jauh?"),                          # 18
 (123.26, 124.62, "Ada apa kira-kira?", {"hold": 0.6}),                                    # 19
 (163.70 + O4, 166.30 + O4, "Kita tuh biasa, teman-teman, dalam diri kita…"),                   # JAWABAN (IMG_1864)
 (167.40 + O4, 171.18 + O4, "meracuni diri kita sendiri. Contoh racun apa yang sering terjadi?"),
 (0.12 + O5, 1.12 + O5, "Jauh banget…"),                                                       # IMG_1865
 (4.10 + O5, 7.95 + O5, "hujan deras gitu, itu biasa itu menjadi penghalang kita."),
 (14.85 + O5, 22.0 + O5, "Di dunia ini, ketika ada yang pengen kamu lakukan, selama taruhannya bukan nyawa dan bukan tauhidmu, maka gas!", {"hold": 0.5}),
]
# --- kunci titik potong ke jeda hening (anti kata terpotong) ---
import wave, numpy as np
_w = wave.open(W + "a16c2.wav"); _x = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(np.float32) / 32768
_e = np.array([20 * np.log10(np.sqrt(np.mean(_x[i:i + 160] ** 2)) + 1e-9) for i in range(0, len(_x) - 160, 160)])
_e = np.convolve(_e, np.ones(3) / 3, "same"); QT = -60
def q(t): i = int(round(t * 100)); return _e[max(0, min(i, len(_e) - 1))] < QT
def snap_a(a):
    for d in np.arange(0, 0.36, 0.01):
        if q(a - d) and q(a - d - 0.02): return round(a - d - 0.02, 3)
    print("  !! start tidak hening", a); return a
def snap_b(b):
    for d in np.arange(0, 0.41, 0.01):
        if q(b + d) and q(b + d + 0.03): return round(b + d + 0.05, 3)
    print("  !! end tidak hening", b); return b
S2 = []
for i, (a, b, txt, *o) in enumerate(S):
    contA = i > 0 and abs(S[i - 1][1] - a) < 1e-6
    contB = i + 1 < len(S) and abs(S[i + 1][0] - b) < 1e-6
    S2.append((a if contA else snap_a(a), b if contB else snap_b(b), txt, *o))
for (a, b, *_), (a2, b2, txt, *_) in zip(S, S2):
    if (a, b) != (a2, b2): print(f"  snap {a:.2f}-{b:.2f} -> {a2:.2f}-{b2:.2f}  {txt[:30]}")
S = S2
FIX_A = {106.24: 106.30, 106.28: 106.30, 46.7: 46.72, 120.46: 120.50, 139.9: 139.48}
S = [(round(FIX_A.get(round(float(a), 2), float(a)), 3), float(b), txt, *o) for a, b, txt, *o in S]
S = [(a, min(b, 135.79) if 131 < a < 135 else b, txt, *o) for a, b, txt, *o in S]
# timeline
E, t = [], 0.0
for a, b, txt, *o in S:
    o = o[0] if o else {}
    E.append([round(t, 3), round(t + b - a, 3), txt]); t += b - a + o.get("hold", 0)
def T(raw, k):  # waktu mentah -> waktu timeline, di segmen k
    return round(E[k][0] + raw - S[k][0], 3)
def WT(word, k, nth=0):
    a, b = S[k][0], S[k][1]
    hits = [w for w in WORDS if a - 0.05 <= w[0] < b and word.lower() in w[2].lower()]
    return T(hits[nth][0], k)
# segmen audio: gabung yang bersambung
segs = []
for i, (a, b, txt, *o) in enumerate(S):
    o = o[0] if o else {}
    if segs and abs(segs[-1][1] - a) < 1e-6 and not segs[-1][2] and not o.get("gain") and len(segs[-1]) <= 3:
        segs[-1][1] = b; segs[-1][2] = o.get("hold", 0); continue
    segs.append([a, b, o.get("hold", 0)] + ([o["gain"]] if o.get("gain") else []))
segs = [sg if (len(sg) > 3 or sg[2]) else sg[:2] for sg in segs]
for i, e_ in enumerate(E): print(i, e_[0], e_[1], e_[2])
print("audio segs", segs)
# subtitle: pakai waktu kata Whisper bila jumlah kata cocok
ITALIC = {"unik", "belajar", "mana-mana"}
HI = {"papua", "aceh", "jauh", "dekat", "bogor", "pati", "tegal", "malioboro", "semanu", "wates", "magelang"}
words = []
for k, (a, b, txt, *o) in enumerate(S):
    toks = [w_ for w_ in re.sub(r"[.,?]", "", txt).split() if w_]
    ww = []
    for w in WORDS:
        if a - 0.05 <= w[0] < b - 0.05:
            if w[2].startswith("-") and ww: ww[-1] = [ww[-1][0], w[1], ww[-1][2] + w[2]]
            else: ww.append(list(w))
    ea, eb = E[k][:2]
    if len(ww) == len(toks):
        times = [(max(ea, T(w[0], k)), T(w[1], k)) for w in ww]
    else:
        tot = sum(len(x) + 2 for x in toks); cur = ea; times = []
        for x in toks:
            dd = (eb - ea) * (len(x) + 2) / tot; times.append((cur, cur + dd)); cur += dd
    for i, (x, (t0, t1)) in enumerate(zip(toks, times)):
        nxt = times[i + 1][0] if i + 1 < len(times) else eb + 0.15
        lw = x.lower(); st = "hi" if lw in HI else ("it" if lw in ITALIC else "")
        words.append([round(t0, 3), round(max(t1, min(nxt, t0 + 0.6)), 3), lw, st])
# hapus subtitle "nggak" di "rasanya jauh nggak?"
k3 = [i for i, w in enumerate(words) if w[2] == "nggak" and E[3][0] <= w[0] < E[3][1]]
for i in reversed(k3): words[i - 1][1] = words[i][1]; del words[i]
# gabung "wuadoh men" + terjemahan
out = []
for w in words:
    if out and out[-1][2] == "wuadoh" and w[2] == "men":
        out[-1] = [out[-1][0], w[1], "wuadoh men", "hi", "(jauh banget)"]; continue
    out.append(w)
words = out
# --- ilustrasi alur ---
k3, k4, k5 = 3, 4, 5
flow1 = {"type": "flow", "t0": E[3][0] + 0.3, "t1": E[5][1] + 0.2, "cy": 1330, "title": "KE PIYUNGAN = JAUH?",
  "nodes": [
    {"id": "pi", "x": 1530, "y": 430, "label": "Piyungan", "sub": "kelas KDJ", "big": True, "t": E[3][0] + 0.3},
    {"id": "mg", "x": 430, "y": 300, "label": "Jl. Magelang", "t": WT("magelang", 3)},
    {"id": "kl", "x": 900, "y": 250, "label": "Jl. Kaliurang", "t": WT("kaliuran", 3)},
    {"id": "wt", "x": 230, "y": 620, "label": "Wates", "t": WT("wates", 5)}],
  "links": [
    {"a": "mg", "b": "pi", "t": WT("magelang", 3) + 0.2, "bend": -0.12},
    {"a": "kl", "b": "pi", "t": WT("kaliuran", 3) + 0.2, "bend": -0.12},
    {"a": "wt", "b": "pi", "t": WT("wates", 5) + 0.2, "bend": 0.12, "acc": True, "label": "apalagi dari Wates", "lt": WT("wates", 5) + 0.6, "loy": 60, "label_hi": True}],
  "texts": [{"t": E[4][0], "x": 1530, "y": 650, "text": "\"Jauh, pasti!\"", "s": 46, "hi": True}]}
flow2 = {"type": "flow", "t0": WT("patuk", 8), "t1": E[11][1] + 0.25, "cy": 1330, "title": "TERASA JAUH vs TERASA DEKAT",
  "regions": [{"t": WT("patuk", 8), "box": [1020, 170, 1910, 760], "label": "Gunung Kidul"}],
  "nodes": [
    {"id": "pt", "x": 1200, "y": 470, "label": "Patuk", "sub": "rumah", "big": True, "t": WT("patuk", 8)},
    {"id": "sm", "x": 1720, "y": 470, "label": "Semanu", "t": WT("semanu", 9)},
    {"id": "ml", "x": 240, "y": 470, "label": "Malioboro", "sub": "Kota Jogja", "t": WT("malioboro", 10)}],
  "links": [
    {"a": "pt", "b": "sm", "t": WT("semanu", 9) + 0.1, "bend": 0.15, "label": "terasa JAUH", "lt": WT("wato", 9), "loy": 110, "label_hi": True},
    {"a": "pt", "b": "ml", "t": WT("malioboro", 10) + 0.1, "bend": -0.08, "dur": 1.0, "label": "terasa DEKAT", "lt": WT("dekat", 10), "loy": 110, "hi_t": WT("padahal", 11)}],
  "texts": [{"t": WT("padahal", 11) + 0.3, "x": 720, "y": 690, "text": "padahal LEBIH JAUH!", "s": 48, "hi": True}]}
J = (930, 610)
flow3 = {"type": "flow", "t0": WT("bogor", 12) - 0.3, "t1": E[16][1] + 0.3, "cy": 1330, "title": "DATANG JAUH-JAUH UNTUK BELAJAR",
  "nodes": [
    {"id": "jg", "x": J[0], "y": J[1], "label": "Kelas KDJ, Jogja", "big": True, "ly": 70, "t": WT("bogor", 12) - 0.3},
    {"id": "bg", "x": 470, "y": 560, "label": "Bogor", "t": WT("bogor", 12)},
    {"id": "pa", "x": 1170, "y": 420, "label": "Pati", "t": WT("pati", 13)},
    {"id": "pp", "x": 1800, "y": 300, "label": "Papua", "t": WT("papua", 14)},
    {"id": "ac", "x": 150, "y": 250, "label": "Aceh", "t": WT("ace", 15)},
    {"id": "tg", "x": 680, "y": 400, "label": "Tegal", "t": WT("tegal", 16, 0)}],
  "links": [{"a": i, "b": "jg", "t": tt + 0.15, "bend": bd, "acc": i in ("pp", "ac")} for i, tt, bd in [
    ("bg", WT("bogor", 12), 0.1), ("pa", WT("pati", 13), -0.1),
    ("pp", WT("papua", 14), -0.18), ("ac", WT("ace", 15), 0.18), ("tg", WT("tegal", 16, 0), 0.1)]]}
racun = {"type": "flow", "t0": WT("meracuni", 20), "t1": E[22][1] + 0.3, "cy": 1330, "title": "RACUN DI PIKIRAN",
  "nodes": [], "texts": [
    {"t": WT("meracuni", 20) + 0.3, "x": 980, "y": 230, "text": "yang bikin kita malas berangkat:", "s": 50, "it": True},
    {"t": E[21][0], "x": 600, "y": 400, "text": "\"Jauh banget...\"", "s": 80},
    {"t": WT("hujan", 22), "x": 1360, "y": 400, "text": "\"Hujan deras...\"", "s": 80},
    {"t": WT("penghalan", 22), "x": 980, "y": 610, "text": "= jadi PENGHALANG", "s": 92, "hi": True}]}
gas = {"type": "flow", "t0": E[23][0] + 0.3, "t1": E[23][1] + 0.5, "cy": 1330, "title": "PRINSIPNYA",
  "nodes": [], "texts": [
    {"t": WT("pengen", 23), "x": 980, "y": 230, "text": "Ada yang ingin kamu lakukan?", "s": 62},
    {"t": WT("nyawa", 23), "x": 980, "y": 360, "text": "tidak membahayakan nyawa", "s": 52, "it": True},
    {"t": WT("tauhidmu", 23), "x": 980, "y": 450, "text": "& tidak melanggar iman", "s": 52, "it": True},
    {"t": WT("gas", 23), "x": 980, "y": 630, "text": "MAKA GAS!", "s": 140, "hi": True}]}
events = [
 {"type": "clip", "file": W + "broll/v2_kelas.mp4", "src_start": 1.0, "t0": E[7][0], "t1": E[8][0]},
 flow1, flow2, flow3, racun, gas,
]
ends = [E[i + 1][0] for i in range(len(E) - 1)] + [E[-1][1] + 1]
zooms = [[E[i][0], ends[i] + 0.001, [1.0, 1.08, 1.04][i % 3]] for i in range(len(E))]
zooms[0][2] = 1.12; zooms[1][2] = 1.24
TR = E[2][0]
ztrans = [{"t": round(TR, 3), "d": 0.8}]
flashes = [round(E[k][0] - 0.05, 3) for k in (3, 6, 8, 12, 17, 18, 19, 21, 23)]
A = W + "audio_assets/"
def Sx(t, f, peak, g): return [round(max(0, t - peak), 3), A + f + ".mp3", g]
sfx = [[0.0, A + "riser_01_trim.mp3", 0.3]]
sfx.append(Sx(E[7][0], "shutter_alt", 0.21, 0.5))
for f in flashes: sfx.append(Sx(f, "shutter_alt", 0.21, 0.45))
for fl in (flow1, flow2, flow3, racun, gas):
    sfx.append(Sx(fl["t0"], "whoosh_simple", 0.15, 0.45))
    for n in fl["nodes"][1:]: sfx.append(Sx(n["t"], "pop", 0.22, 0.35))
    for tx in fl.get("texts", []) if fl in (racun, gas) else []: sfx.append(Sx(tx["t"], "pop", 0.22, 0.35))
sfx.append(Sx(E[1][1] - 0.02, "impact", 0.35, 0.35))
sfx.append(Sx(TR, "whoosh_cinematic", 0.85, 0.5))
speech_end = E[-1][1]
sfx.append(Sx(speech_end + 0.9, "ding", 0.19, 0.3))
plan = {
    "source": W + "raw_combo2.mkv", "output": W + "kdj_ngajar_jauhdekat_v4.mp4", "grade": "joe",
    "frame": {"x": 0, "y": 0, "w": 1080, "h": 1920, "r": 0},
    "segments": segs, "focus": [0.5, 0.36],
    "accent": [233, 84, 17], "accent_text": [251, 150, 67],
    "chapter": "KELAS KDJ", "chapter_desc": "Inkubator Digital Marketing · Social Media Officer",
    "chapter_y": 410,
    "logo": {"file": W + "assets/logo_kdj.png", "width": 330, "y": 300, "overlay": True},
    "logo_end_y": 640, "top_shade": 560,
    "caption": {"x": 540, "y": 985, "size": 84, "center": True},
    "emph_y": 1300,
    "words": words, "sfx": sfx, "tail": 5.0,
    "end_message": [["Jangan biarkan \"jauh\" jadi penghalang.", "", 48], ["Kalau ada yang ingin kamu pelajari, gas!", "it", 50], ["GABUNG KAMPUS DOSEN JUALAN", "box", 52], ["info & daftar: link di bio @kampusdosenjualan", "dim", 32]],
    "music": {"file": A + "music_upbeat_motivation_atlas.mp3", "start": 4.0, "gain": 0.2, "fadeout": 2.0, "tail_boost": 1.6, "duck_threshold": 0.05, "duck_ratio": 3},
    "events": events, "zooms": zooms, "flashes": flashes, "ztrans": ztrans,
}
json.dump(plan, open(W + "plan_v4.json", "w"), indent=1, ensure_ascii=False)
print(len(words), "words; speech_end", round(speech_end, 2))
