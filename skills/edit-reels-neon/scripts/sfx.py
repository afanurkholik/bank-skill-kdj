"""Sintesis sound effect sederhana (tanpa download aset) -> WAV 48k mono."""
import numpy as np, wave, os
SR = 48000

def _save(path, x):
    x = np.clip(x / (np.max(np.abs(x)) + 1e-9) * 0.9, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

def _bandsweep(noise, f0, f1, q=6):
    # filter band-pass bergerak (resonator 2-pole sederhana)
    n = len(noise); out = np.zeros(n); y1 = y2 = 0.0
    fs = np.geomspace(f0, f1, n)
    for i in range(n):
        w = 2 * np.pi * fs[i] / SR; r = 1 - w / (2 * q)
        y = noise[i] + 2 * r * np.cos(w) * y1 - r * r * y2
        out[i] = y; y2, y1 = y1, y
    return out

def whoosh(dur=0.45, up=True):
    n = int(SR * dur); t = np.linspace(0, 1, n)
    x = _bandsweep(np.random.default_rng(1).standard_normal(n), 300 if up else 4000, 4000 if up else 300)
    env = np.sin(np.pi * t) ** 1.5
    return x * env

def pop(dur=0.09):
    n = int(SR * dur); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45)

def hit(dur=0.7):
    n = int(SR * dur); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 25)) * t) * np.exp(-t * 5)
    click = np.random.default_rng(2).standard_normal(n) * np.exp(-t * 60) * 0.4
    return sub + click

def ding(dur=0.6):
    n = int(SR * dur); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 2636 * t)) * np.exp(-t * 7)

def make_all(folder):
    os.makedirs(folder, exist_ok=True)
    for name, x in {"whoosh": whoosh(), "whoosh_down": whoosh(0.35, False), "pop": pop(), "hit": hit(), "ding": ding()}.items():
        _save(os.path.join(folder, name + ".wav"), x)

if __name__ == "__main__":
    import sys; make_all(sys.argv[1])
