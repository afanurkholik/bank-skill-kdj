import json, re
W = "/root/work/"
TL = json.load(open(W + "timeline.json")); E = TL["E"]; segs = TL["segs"]
S = lambda i: E[i][0]; N = lambda i: E[i][1]

ITALIC = {"setan", "ragu", "menunda-nunda", "konflik", "validasi", "sepele", "kepala", "rusak", "dalam", "jahat"}
words = []
for a, b, txt in E:
    ws = [w for w in re.sub(r"[.,?]", "", txt).split() if w]
    tot = sum(len(w) + 2 for w in ws); cur = a
    for w in ws:
        d = (b - a) * (len(w) + 2) / tot
        words.append([round(cur, 3), round(cur + d, 3), w.lower(), "it" if w.lower().strip("'") in ITALIC else ""]); cur += d

ill = []  # (scene, t0, t1, cue)
def I(name, t0, t1, **cue): ill.append((name, round(t0, 3), round(t1, 3), {k: round(v - t0, 3) for k, v in cue.items()}))
I("hook", S(0) + 0.9, N(0))
I("ai", S(3) + 0.6, N(3))
I("question", S(4) + 0.3, N(5), q2=S(5), q3=S(5) + 0.5 * (N(5) - S(5)))
I("doubt", S(11), N(13), c1=S(11), c2=S(12), c3=S(13))
I("giveup", S(14) + 1.2, N(15), x=S(15))
I("panels", S(19), N(20), p1=S(19), p2=S(19) + 0.5 * (N(19) - S(19)), p3=S(20))
I("later", S(21), N(22) + 0.15, n=S(22))
I("conflict", S(24), N(24), sw=S(24) + 0.5 * (N(24) - S(24)))
I("battery", S(25), N(26))
I("validation", S(28), N(29), w=S(29))
I("notevil", S(33), N(34), a=S(33), b=S(34))
I("head", S(35), N(35))

events = [{"type": "clip", "illus": True, "fade": 0.35, "file": W + f"broll/neon_{n}.mp4", "src_start": 0, "t0": a, "t1": b, "scene": n}
          for n, a, b, c in ill]
spec = {n: {"dur": round(b - a + 0.6, 2), "cue": c} for n, a, b, c in ill}
json.dump(spec, open(W + "neon_spec.json", "w"), indent=1)

def emph(t0, t1, box, sub): events.append({"type": "emph", "t0": round(t0, 3), "t1": round(t1, 3), "box": box, "sub": sub})
emph(S(8), N(9) + 0.15, "#1 RAGU", [["sama diri ", ""], ["sendiri", "it"]])
emph(S(18), N(18) + 0.15, "#2 MENUNDA", [["nanti ", ""], ["aja deh...", "it"]])
emph(N(23) - 2.4, N(23) + 0.15, "#3 KONFLIK", [["sama orang & ", ""], ["pikiran", "it"]])
emph(N(27) - 2.4, N(27) + 0.15, "#4 HAUS VALIDASI", [["biar orang ", ""], ["terkesan", "it"]])
events.sort(key=lambda e: e["t0"])
# tanpa subtitle saat teks ilustrasi sudah sama dengan ucapan
mute = [(S(4), N(5)), (S(11), N(13)), (S(22), N(22))]
words = [w for w in words if not any(a - 0.05 <= w[0] < b + 0.05 for a, b in mute)]
for x, y in zip(events[:-1], events[1:]):
    assert x["t1"] <= y["t0"] + 1e-6, (x, y)

zooms = []; acc = 0
for i, (a, b) in enumerate(segs):
    d = b - a; zooms.append([round(acc, 3), round(acc + d + 0.01, 3), [1.0, 1.12, 1.06][i % 3]]); acc += d
flashes = [round(S(i) - 0.05, 3) for i in (6, 16, 31, 36)]

A = W + "audio_assets/"
def X(t, f, peak, g): return [round(max(0, t - peak), 3), A + f + ".mp3", g]
sfx = [[0.0, A + "riser_01_trim.mp3", 0.35]]
for e in events:
    if e["type"] == "clip": sfx.append(X(e["t0"], "whoosh_simple", 0.15, 0.3))
    else: sfx += [X(e["t0"], "whoosh_simple", 0.15, 0.5), X(e["t0"] + 0.12, "pop", 0.22, 0.55)]
for f in flashes: sfx.append(X(f, "shutter_alt", 0.21, 0.5))
for n, a, b, c in ill:
    for k in ("c1", "c2", "c3"):
        if k in c: sfx.append(X(a + c[k], "pop", 0.22, 0.3))
    if n == "giveup": sfx.append(X(a + c["x"] + 0.1, "pop", 0.22, 0.35))
    if n == "notevil": sfx += [X(a + c["a"] + 0.75, "pop", 0.22, 0.35), X(a + c["b"] + 0.75, "pop", 0.22, 0.35)]
speech_end = N(len(E) - 1)
sfx.append(X(speech_end + 0.9, "ding", 0.19, 0.3))

plan = {
    "source": "/mnt/user-data/uploads/Downloads/document_6127439492547618410.mp4", "output": W + "out3/setan_v3.mp4", "grade": "joe",
    "segments": segs, "focus": [0.66, 0.40],
    "headline": {"y": 300, "size": 80, "lines": [[["CARA SETAN", ""]], [["MENGHANCURKAN", ""]], [["MANUSIA", "red"]]]},
    "chapter": "SETAN VERSI AI", "chapter_desc": "catatan belajar, refleksi diri", "footer": "catatan belajar  ·  Wafa",
    "caption": {"x": 250, "y": 1010, "size": 64},
    "words": words, "sfx": sfx, "tail": 5.0,
    "end_message": [["Setan gak perlu bikin kita jahat.", "", 52], ["Cukup bikin kita rusak dari dalam.", "it", 62], ["catatan belajar  ·  Wafa", "dim", 32]],
    "music": {"file": A + "secukupnya_inst.mp3", "start": round(166 - speech_end, 2), "gain": 0.38, "fadeout": 2.0, "tail_boost": 0.3,
              "duck_threshold": 0.06, "duck_ratio": 2.5},
    "events": events, "zooms": zooms, "flashes": flashes,
}
json.dump(plan, open(W + "plan2.json", "w"), indent=1, ensure_ascii=False)
print(len(words), "words;", len(ill), "illus; speech_end", speech_end)
