"""Ilustrasi ikon neon ala referensi Agus Leo: latar hitam, ikon garis bersih, glow putih, aksen merah.
Tiap elemen 'tergambar' (draw-on) mengikuti panjang garis. Render 1280x720 MP4."""
import math, subprocess, sys
import numpy as np, cv2, cairocffi as cairo

W, H, FPS = 1280, 720, 30
WHITE = (1.0, 0.98, 0.96); RED = (1.0, 0.22, 0.22); DIM = (0.62, 0.62, 0.64)
SERIF = "Lora"

def ease(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def ease_io(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

# ---------- geometri: tiap bentuk = daftar polyline ----------
def arc(cx, cy, r, a0, a1, n=None, ry=None):
    ry = r if ry is None else ry
    n = n or max(8, int(abs(a1 - a0) * r / 6))
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]

def circle(cx, cy, r, start=-math.pi / 2): return [arc(cx, cy, r, start, start + 2 * math.pi)]
def line(*pts): return [list(pts)]
def rrect(x, y, w, h, r=14):
    p = []
    p += arc(x + w - r, y + r, r, -math.pi / 2, 0, 6); p += arc(x + w - r, y + h - r, r, 0, math.pi / 2, 6)
    p += arc(x + r, y + h - r, r, math.pi / 2, math.pi, 6); p += arc(x + r, y + r, r, math.pi, 1.5 * math.pi, 6)
    return [p + [p[0]]]

def bust(cx, cy, s=1.0, tail=False):
    """kepala + bahu (gaya ikon orang). cy = tengah figur."""
    hr = 34 * s
    head = arc(cx, cy - 52 * s, hr, -math.pi / 2, 1.5 * math.pi)
    if tail:  # setan: bahu lalu bawah bergelombang seperti asap
        body = arc(cx, cy + 62 * s, 66 * s, math.pi, 2 * math.pi, 24, 58 * s)
        wav = [(cx + 66 * s - 132 * s * i / 40, cy + 62 * s + 9 * s * math.sin(i / 40 * math.pi * 2 * 2.5)) for i in range(41)]
        return [head, body + wav]
    body = arc(cx, cy + 62 * s, 66 * s, math.pi, 2 * math.pi, 24, 58 * s)
    return [head, body + [body[0]]]

def head_profile(cx, cy, s=1.0):
    p = arc(cx, cy, 120 * s, math.pi * 0.62, math.pi * 1.95, 40)
    x0, y0 = p[-1]
    p += [(x0 + 14 * s, y0 + 40 * s), (x0 + 34 * s, y0 + 70 * s), (x0 + 8 * s, y0 + 80 * s), (x0 + 6 * s, y0 + 112 * s),
          (x0 - 30 * s, y0 + 120 * s), (x0 - 34 * s, y0 + 165 * s)]
    p2 = [(cx - 52 * s, cy + 104 * s), (cx - 52 * s, cy + 170 * s)]
    return [p, p2]

def laptop(cx, cy, w=300, h=190):
    return rrect(cx - w / 2, cy - h, w, h, 12) + line((cx - w / 2 - 40, cy + 18), (cx + w / 2 + 40, cy + 18)) + \
        line((cx - w / 2 - 40, cy + 18), (cx - w / 2, cy), ) + line((cx + w / 2, cy), (cx + w / 2 + 40, cy + 18))

def bubble(cx, cy, w, h, tail=(-1, 1)):
    x, y = cx - w / 2, cy - h / 2; r = 22
    tx = cx + tail[0] * w * 0.25
    p = []
    p += arc(x + r, y + r, r, math.pi, 1.5 * math.pi, 6); p += arc(x + w - r, y + r, r, -math.pi / 2, 0, 6)
    p += arc(x + w - r, y + h - r, r, 0, math.pi / 2, 6)
    p += [(tx + 20, y + h), (tx + tail[0] * 10, y + h + 42), (tx - 20, y + h)]
    p += arc(x + r, y + h - r, r, math.pi / 2, math.pi, 6)
    return [p + [p[0]]]

def heart(cx, cy, s=1.0):
    p = []
    for i in range(41):
        t = math.pi * 2 * i / 40
        x = 16 * math.sin(t) ** 3; y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        p.append((cx + x * 3.2 * s, cy + y * 3.2 * s))
    return [p]

def broken_heart(cx, cy, s=1.0):
    return heart(cx, cy, s) + line((cx, cy - 30 * s), (cx - 14 * s, cy - 2 * s), (cx + 12 * s, cy + 14 * s), (cx - 4 * s, cy + 40 * s))

def xmark(cx, cy, r): return line((cx - r, cy - r), (cx + r, cy + r)) + line((cx + r, cy - r), (cx - r, cy + r))
def arrow_up(cx, y0, y1):
    return line((cx, y0), (cx, y1)) + line((cx - 22, y1 + 22), (cx, y1), (cx + 22, y1 + 22))
def arrow_right(x0, x1, y):
    return line((x0, y), (x1, y)) + line((x1 - 22, y - 22), (x1, y), (x1 - 22, y + 22))

def prayer_mat(cx, cy):
    out = rrect(cx - 70, cy - 110, 140, 220, 8)
    a = [(cx - 42, cy + 80), (cx - 42, cy - 30)] + arc(cx, cy - 30, 42, math.pi, 2 * math.pi, 14) + [(cx + 42, cy + 80)]
    return out + [a]

def book(cx, cy):
    L = [(cx, cy - 60), (cx - 120, cy - 80), (cx - 120, cy + 70), (cx, cy + 90), (cx + 120, cy + 70), (cx + 120, cy - 80), (cx, cy - 60), (cx, cy + 90)]
    lines = []
    for i in range(3):
        lines += line((cx - 95, cy - 45 + i * 34), (cx - 25, cy - 32 + i * 34)); lines += line((cx + 25, cy - 32 + i * 34), (cx + 95, cy - 45 + i * 34))
    return [L] + lines

def checklist(cx, cy):
    out = rrect(cx - 80, cy - 110, 160, 220, 12)
    for i in range(4):
        y = cy - 70 + i * 48
        out += rrect(cx - 56, y - 12, 24, 24, 4) + line((cx - 18, y), (cx + 56, y))
    return out

def clock(cx, cy, r, t):
    a1 = -math.pi / 2 + t * 4.0; a2 = -math.pi / 2 + t * 0.35
    return circle(cx, cy, r) + line((cx, cy), (cx + r * 0.72 * math.cos(a1), cy + r * 0.72 * math.sin(a1))) + \
        line((cx, cy), (cx + r * 0.45 * math.cos(a2), cy + r * 0.45 * math.sin(a2)))

def battery(cx, cy):
    return rrect(cx - 150, cy - 70, 280, 140, 16) + rrect(cx + 132, cy - 28, 26, 56, 6)

def phone(cx, cy):
    return rrect(cx - 85, cy - 160, 170, 320, 26) + line((cx - 22, cy - 136), (cx + 22, cy - 136)) + circle(cx, cy + 132, 9)

def bottle(cx, cy):
    return [[(cx - 22, cy - 120), (cx - 22, cy - 70), (cx - 55, cy - 30), (cx - 55, cy + 110), (cx + 55, cy + 110), (cx + 55, cy - 30),
             (cx + 22, cy - 70), (cx + 22, cy - 120), (cx - 22, cy - 120)]] + line((cx - 55, cy + 10), (cx + 55, cy + 10))

def mountain(cx, cy):
    m = [[(cx - 200, cy + 120), (cx - 40, cy - 110), (cx + 40, cy - 10), (cx + 90, cy - 70), (cx + 200, cy + 120), (cx - 200, cy + 120)]]
    f = line((cx - 40, cy - 110), (cx - 40, cy - 200)) + [[(cx - 40, cy - 200), (cx + 20, cy - 180), (cx - 40, cy - 160)]]
    return m, f

def bolt(cx, cy, s=1.0):
    return [[(cx + 10 * s, cy - 70 * s), (cx - 22 * s, cy + 4 * s), (cx + 6 * s, cy + 4 * s), (cx - 12 * s, cy + 70 * s)]]

def tangle(cx, cy, r, n=7):
    p = []
    for i in range(n * 24 + 1):
        t = i / 24 * math.pi * 2 / n * 2.3
        rr = r * (0.55 + 0.45 * math.sin(t * 1.7))
        p.append((cx + rr * math.cos(t * 2.1) * 1.25, cy + rr * math.sin(t * 2.9) * 0.8))
    return [p]

def waves(cx, cy, ang, n=3):
    out = []
    for i in range(n):
        r = 26 + 22 * i
        out.append(arc(cx, cy, r, ang - 0.6, ang + 0.6, 10))
    return out

# ---------- penggambar ----------
class Scene:
    def __init__(self):
        self.items = []  # (polys, color, width, t0, dur, alpha_fn)
    def add(self, polys, t0, dur=0.6, col=WHITE, w=6.0, until=None):
        self.items.append((polys, col, w, t0, dur, until)); return self
    def text(self, s, x, y, t0, size=40, col=WHITE, until=None, font=SERIF):
        self.items.append(("TEXT", s, x, y, t0, size, col, until, font)); return self

def plen(p): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p[:-1], p[1:]))

def draw_partial(c, polys, frac):
    total = sum(plen(p) for p in polys); want = total * frac
    for p in polys:
        L = plen(p)
        if want <= 0: break
        c.move_to(*p[0]); acc = 0
        for a, b in zip(p[:-1], p[1:]):
            seg = math.hypot(b[0] - a[0], b[1] - a[1])
            if acc + seg <= want: c.line_to(*b); acc += seg
            else:
                f = (want - acc) / seg if seg else 0
                c.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); acc = want; break
        want -= L
    c.stroke()

def render_frame(fn, t, surf):
    c = cairo.Context(surf); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    sc = fn(t)
    c.translate(820 + 40, 380); c.scale(1.08, 1.08); c.translate(-820, -380)
    for it in sc.items:
        if it[0] == "TEXT":
            _, s, x, y, t0, size, col, until, font = it
            a = ease((t - t0) / 0.45)
            if until is not None: a *= 1 - ease((t - until) / 0.35)
            if a <= 0: continue
            c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
            xb, yb, tw, th, *_ = c.text_extents(s)
            c.move_to(x - tw / 2 - xb, y + th / 2 + 4 * (1 - a)); c.set_source_rgba(*col, a); c.show_text(s)
            continue
        polys, col, w, t0, dur, until = it
        f = ease_io((t - t0) / dur) if dur > 0 else (1.0 if t >= t0 else 0.0)
        if f <= 0: continue
        a = 1.0 if until is None else 1 - ease((t - until) / 0.35)
        if a <= 0: continue
        c.set_source_rgba(*col, a); c.set_line_width(w)
        draw_partial(c, polys, f)
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    return arr[..., :3].copy()  # premultiplied BGR di atas hitam

def bloom(img):
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    g1 = cv2.resize(cv2.GaussianBlur(small, (0, 0), 2.2), (W, H)); g2 = cv2.resize(cv2.GaussianBlur(small, (0, 0), 9), (W, H))
    out = cv2.add(img, cv2.convertScaleAbs(g1, alpha=1.1)); out = cv2.add(out, cv2.convertScaleAbs(g2, alpha=0.9))
    return out

def make_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W * 0.62) / W) ** 2 + ((y - H * 0.5) / H) ** 2)
    v = 14 * np.clip(1 - d / 0.55, 0, 1) ** 2
    return np.repeat(v[..., None], 3, 2).astype(np.uint8)

def render(fn, dur, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); bg = make_bg()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        fr = cv2.add(bloom(render_frame(fn, i / FPS, surf)), bg)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

def still(fn, t, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cv2.imwrite(out, cv2.add(bloom(render_frame(fn, t, surf)), make_bg()))
