import sys, json, math
sys.path.insert(0, "/root/vedit")  # folder tempat scripts/neon.py disalin
from neon import *

def s_hook(t, d, cue):
    s = Scene()
    s.add(bust(760, 380, 1.5), 0.0, 0.7)
    s.add(bust(1040, 360, 1.5, tail=True), 0.5, 0.8, RED)
    s.add(waves(965, 285, math.pi, 3), 1.2, 0.4, RED, 4)
    return s

def s_ai(t, d, cue):
    s = Scene()
    s.add(laptop(820, 470, 340, 210), 0.0, 0.8)
    s.text("AI", 820, 365, 0.6, 64, RED)
    s.add(bubble(1050, 170, 200, 110, (-1, 1)), 1.0, 0.5)
    s.text("?", 1050, 165, 1.4, 64)
    return s

def s_question(t, d, cue):
    s = Scene()
    s.add(bubble(790, 290, 760, 290, (-1, 1)), 0.0, 0.7)
    s.text("kalau kamu jadi setan,", 790, 215, 0.5, 40)
    s.text("apa yang akan kamu lakukan", 790, 290, cue.get("q2", 2.0), 40, DIM)
    s.text("untuk menghancurkan manusia?", 790, 365, cue.get("q3", 3.0), 40, RED)
    s.add(bust(1080, 560, 0.9, tail=True), cue.get("q2", 2.0) + 0.6, 0.8, RED)
    return s

def s_doubt(t, d, cue):
    s = Scene()
    s.add(bust(840, 480, 1.4), 0.0, 0.6)
    s.add(bust(1070, 470, 1.0, tail=True), 0.3, 0.7, RED)
    for (k, txt, x, y) in [("c1", "pantas?", 660, 170), ("c2", "layak?", 860, 110), ("c3", "bisa?", 1040, 170)]:
        s.text(txt, x, y, cue.get(k, 0), 54)
    return s

def s_giveup(t, d, cue):
    s = Scene()
    m, f = mountain(980, 400)
    s.add(m, 0.0, 0.8); s.add(f, 0.6, 0.4, RED)
    s.add(bust(620, 470, 1.1), 0.2, 0.6)
    s.add(arrow_right(700, 820, 440), 0.9, 0.4)
    s.add(xmark(760, 440, 50), cue.get("x", 2.3), 0.35, RED, 9)
    return s

def s_panels(t, d, cue):
    s = Scene()
    for k, fn_, x, lab in [("p1", prayer_mat, 560, "ibadah"), ("p2", book, 820, "belajar"), ("p3", checklist, 1090, "apa pun")]:
        t0 = cue.get(k, 0)
        s.add(fn_(x, 330), t0, 0.7); s.text(lab, x, 520, t0 + 0.3, 42, DIM)
        s.add(clock(x + 70, 200, 30, 0), t0 + 0.5, 0.4, RED, 5)
    return s

def s_later(t, d, cue):
    s = Scene()
    s.add(clock(780, 330, 130, t), 0.0, 0.8)
    s.add(bust(1060, 380, 1.2, tail=True), 0.4, 0.7, RED)
    s.add(waves(985, 320, math.pi, 3), 0.9, 0.4, RED, 4)
    s.text("nanti aja deh...", 780, 560, cue.get("n", 2.0), 50)
    return s

def s_conflict(t, d, cue):
    s = Scene(); sw = cue.get("sw", 2.8)
    s.add(bust(640, 420, 1.3), 0.0, 0.6, until=sw)
    s.add(bust(1080, 420, 1.3), 0.2, 0.6, until=sw)
    s.add(bolt(860, 380, 1.2), 0.6, 0.3, RED, 7, until=sw)
    s.add(head_profile(860, 330, 1.25), sw + 0.25, 0.8)
    s.add(tangle(830, 310, 70), sw + 0.7, 1.4, RED, 4)
    return s

def s_battery(t, d, cue):
    s = Scene()
    s.add(battery(820, 340), 0.0, 0.7)
    n = 5; left = n - int(min(n - 1, max(0, (t - 0.8) / ((d - 1.6) / (n - 1)))))
    for i in range(n):
        if i < left:
            col = RED if left <= 2 else WHITE
            s.add(rrect(820 - 130 + i * 50, 340 - 48, 38, 96, 6), 0.5 + i * 0.08, 0.2, col, 5)
    s.text("energi", 820, 480, 0.6, 44, DIM)
    return s

def s_validation(t, d, cue):
    s = Scene()
    s.add(phone(820, 360), 0.0, 0.8)
    s.add(heart(820, 330, 0.9), 0.6, 0.5, RED, 6)
    for i, x in enumerate([1010, 1100]):
        s.add(bust(x, 560, 0.6), 0.9 + 0.2 * i, 0.5)
    for i in range(7):
        t0 = 1.2 + i * 0.6
        if t < t0: continue
        ph = (t - t0) / 2.0
        if ph > 1: continue
        x = 980 + 150 * ((i * 37) % 5) / 4
        s.add(heart(x + 20 * math.sin(ph * 5 + i), 470 - 360 * ph, 0.45), t0, 0.01, RED, 4)
    s.text("biar terkesan", 820, 600, cue.get("w", 3.0), 40, DIM)
    return s

def s_notevil(t, d, cue):
    s = Scene()
    t1 = cue.get("a", 0.0); t2 = cue.get("b", 3.0)
    s.add(bottle(700, 340), t1, 0.7); s.add(xmark(700, 340, 120), t1 + 0.7, 0.35, RED, 9); s.text("maksiat", 700, 520, t1 + 0.3, 42, DIM)
    s.add(broken_heart(1020, 330, 1.6), t2, 0.7); s.add(xmark(1020, 340, 120), t2 + 0.7, 0.35, RED, 9); s.text("nyakitin", 1020, 520, t2 + 0.3, 42, DIM)
    return s

def s_head(t, d, cue):
    s = Scene()
    s.add(head_profile(820, 330, 1.45), 0.0, 1.0)
    s.add(bust(800, 300, 0.55, tail=True), 0.8, 0.8, RED, 5)
    s.add(waves(850, 255, 0, 3), 1.4, 0.4, RED, 3)
    s.text("pelan...", 820, 620, 1.6, 44, DIM)
    return s

SCENES = {"hook": s_hook, "ai": s_ai, "question": s_question, "doubt": s_doubt, "giveup": s_giveup, "panels": s_panels,
          "later": s_later, "conflict": s_conflict, "battery": s_battery, "validation": s_validation, "notevil": s_notevil, "head": s_head}

if __name__ == "__main__":
    if sys.argv[1] == "still":
        name, t, d = sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
        cue = json.loads(sys.argv[6]) if len(sys.argv) > 6 else {}
        still(lambda tt: SCENES[name](tt, d, cue), t, sys.argv[5])
    else:
        spec = json.load(open(sys.argv[2]))
        names = sys.argv[3].split(",") if len(sys.argv) > 3 else list(spec)
        for n in names:
            d, cue = spec[n]["dur"], spec[n]["cue"]
            render(lambda tt, n=n, d=d, cue=cue: SCENES[n](tt, d, cue), d, f"/root/work/broll/neon_{n}.mp4"); print("ok", n, flush=True)
