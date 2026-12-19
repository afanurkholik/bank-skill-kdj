"""Cocokkan token naskah dengan kata hasil Whisper (1:1) dan tampilkan yang beda.
Pakai: python3 check_naskah.py words.json naskah.txt "<kata pertama setelah hook>" <detik mulai segmen 1>"""
import sys, json
ws = json.load(open(sys.argv[1])); script = open(sys.argv[2]).read()
first, t0 = sys.argv[3], float(sys.argv[4])
ew = [w for w in ws if w[0] >= t0 - 0.05]
toks = (first + script.split(first, 1)[1]).replace("’", "'").split()
print("jumlah token naskah", len(toks), "whisper", len(ew))
for (a, b, w), t in zip(ew, toks):
    if w.lower().strip(".,?!") != t.lower().strip(".,?!"):
        print(f"{a:6.2f} whisper={w!r:14} naskah={t!r}")
