import subprocess, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
B = "/home/claude/build"
TL = json.load(open(f"{B}/timeline.json"))
segd, CTA0, TOTAL = TL["segd"], TL["cta_start"], TL["total"]
seg_start = [sum(segd[:i]) for i in range(len(segd))]

ORANGE = (238, 113, 35); YEL = (255, 210, 63)
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FM = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
FR = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
FLI = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
def F(p, s): return ImageFont.truetype(p, s)

def text_img(txt, font, fill, stroke=0, stroke_fill=(0, 0, 0), shadow=True):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    pad = 24
    im = Image.new("RGBA", (r - l + pad * 2, b - t + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((pad - l + 3, pad - t + 5), txt, font=font, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return im

def blend(fr, im, x, y, a=1.0):
    if a <= 0: return
    x, y = int(round(x)), int(round(y))
    w, h = im.size
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    arr = np.asarray(im, dtype=np.float32)[y0 - y:y1 - y, x0 - x:x1 - x]
    al = arr[..., 3:4] / 255.0 * a
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = (reg * (1 - al) + arr[..., :3] * al).astype(np.uint8)

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

# ---------- static layers
logo = Image.open("/home/claude/assets/Logo_KDJ.png").convert("RGBA")
logo330 = logo.resize((330, round(330 * logo.height / logo.width)), Image.LANCZOS)
logo420 = logo.resize((420, round(420 * logo.height / logo.width)), Image.LANCZOS)
shade = np.zeros((560, W, 4), np.uint8); shade[..., 3] = (np.linspace(150, 0, 560) ** 1.0).astype(np.uint8)[:, None]
shade = Image.fromarray(shade, "RGBA")
top = Image.new("RGBA", (W, 560), (0, 0, 0, 0)); top = Image.alpha_composite(top, shade)
top.alpha_composite(logo330, ((W - 330) // 2, 245))

LABELS = [("IDE JUALAN", "yang agak lain"), ("IDE #1", "Smoothie, buahnya dipajang dulu"), ("IDE #2", "Puding pelangi jumbo"),
          ("IDE #3", "Confetti dari daun kering"), ("IDE #4", "Paha ayam KW dari terigu"), ("IDE #5", "Cireng motif saringan"),
          ("KELAS KDJ", "Inkubator Digital Marketing · Social Media Officer")]
def label_img(a, b):
    im = Image.new("RGBA", (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((34, 18, 40, 58), fill=ORANGE + (255,))
    f1, f2 = F(FB, 30), F(FR, 22)
    d.text((52, 38), a, font=f1, fill=(255, 255, 255, 255), anchor="lm")
    w1 = d.textlength(a, font=f1)
    d.text((52 + w1 + 20, 40), b, font=f2, fill=(255, 255, 255, 225), anchor="lm")
    sh = im.copy().filter(ImageFilter.GaussianBlur(4)); sh = Image.fromarray(np.dstack([np.zeros((80, W, 3), np.uint8), (np.asarray(sh)[..., 3] * 0.6).astype(np.uint8)]), "RGBA")
    return Image.alpha_composite(sh, im)
label_imgs = [label_img(*l) for l in LABELS]

credit_cache = {}
def credit_img(c):
    if c not in credit_cache:
        credit_cache[c] = text_img(f"video: {c}", F(FM, 28), (255, 255, 255, 230), stroke=2, stroke_fill=(0, 0, 0, 160))
    return credit_cache[c]

# ---------- words
EW = json.load(open("/home/claude/vo/eleven_words.json"))
HI = {"dipajang","drama","berhenti","scroll","gugur","hati","nikahan","brilliant","terigu","friendly","saringan","dapur","simple","laku","ngontenin","jualinnya","kampus","dosen","jualan"}
MAPW = {"pudding": "puding"}
WORDS = []
fw = F(FB, 84)
ew = [w for w in EW if w[0] >= seg_start[1] - 0.05]
SCRIPT = open("/home/claude/vo/naskah.txt").read()
stoks = SCRIPT.split("Smoothie biasa", 1)[1]
stoks = ("Smoothie biasa" + stoks).replace("\u2019", "'").split()
assert len(stoks) == len(ew), (len(stoks), len(ew))
for k, ((a0, b0, _), tok) in enumerate(zip(ew, stoks)):
    t = tok.lower().strip(".,")
    hi = t.strip("?!") in HI
    nxt = ew[k + 1][0] if k + 1 < len(ew) else b0 + 0.4
    end = min(nxt, b0 + 0.45)
    img = text_img(t, fw, (YEL if hi else (255, 255, 255)) + (255,), stroke=6, stroke_fill=(20, 20, 20, 255))
    WORDS.append((a0, end, img))

# hook title (redesign)
FA = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
def anton(txt, size, fill=(255, 255, 255, 255)):
    return text_img(txt, F(FA, size), fill, stroke=0)
hk1 = text_img("Siapa sangka,", F(FLI, 64), (255, 255, 255, 255))
hk2 = anton("DAUN KERING DIJUAL", 100)
hk3 = anton("MODEL HATI", 180, YEL + (255,))
def tag(txt, size):
    f = F(FA, size); d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), txt, font=f)
    pw, ph = 40, 22
    im = Image.new("RGBA", (r - l + pw * 2, b - t + ph * 2), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im); dd.rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=18, fill=ORANGE + (255,))
    dd.text((pw - l, ph - t), txt, font=f, fill=(255, 255, 255, 255))
    pad = 30; out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((pad + 4, pad + 10, pad + im.width + 4, pad + im.height + 10), radius=18, fill=(0, 0, 0, 140))
    out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(10))); out.alpha_composite(im, (pad, pad))
    return out.rotate(3, resample=Image.BICUBIC, expand=True)
hk4 = tag("ASLI GAK KEPIKIRAN!", 100)
HOOK = [(0.0, hk1, 715, "fade"), (0.45, hk2, 840, "up"), (1.42, hk3, 985, "up"), (2.12, hk4, 1150, "pop")]

# CTA
c1 = text_img("Produknya biasa.", F(FB, 60), (255, 255, 255, 255), shadow=False)
c2 = text_img("Cara jualannya yang bikin luar biasa.", F(FLI, 46), (255, 255, 255, 255), shadow=False)
fbx = F(FB, 44); tw = ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength("GABUNG KAMPUS DOSEN JUALAN", font=fbx)
box = Image.new("RGBA", (int(tw) + 56, 84), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
bd.rounded_rectangle((0, 0, box.width - 1, 83), radius=12, fill=ORANGE + (255,))
bd.text((box.width / 2, 43), "GABUNG KAMPUS DOSEN JUALAN", font=fbx, fill=(255, 255, 255, 255), anchor="mm")
c4 = text_img("info & daftar: link di bio @kampusdosenjualan", F(FR, 30), (205, 205, 205, 255), shadow=False)

def scaled(im, s):
    if abs(s - 1) < 0.01: return im
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)

def put_center(fr, im, cy, a=1.0, s=1.0):
    im2 = scaled(im, s); blend(fr, im2, (W - im2.width) / 2, cy - im2.height / 2, a)

def compose(fr, t):
    if t >= CTA0:
        u = t - CTA0
        put_center(fr, logo420, 700, ease(u / 0.35))
        put_center(fr, c1, 880, ease((u - 0.25) / 0.3), 0.9 + 0.1 * ease((u - 0.25) / 0.3))
        put_center(fr, c2, 965, ease((u - 0.55) / 0.3))
        put_center(fr, box, 1090, ease((u - 0.9) / 0.25), 0.85 + 0.15 * ease((u - 0.9) / 0.25))
        put_center(fr, c4, 1190, ease((u - 1.2) / 0.3))
        a = min(1, (TOTAL - t) / 0.4);
        return
    si = max(i for i in range(len(seg_start)) if seg_start[i] <= t + 1e-6)
    blend(fr, top, 0, 0)
    blend(fr, label_imgs[si], 0, 375, ease((t - seg_start[si]) / 0.25))
    # credit
    for c in TL["timeline"]:
        if c["t0"] <= t < c["t1"] and c["credit"]:
            blend(fr, credit_img(c["credit"]), 20, 1545)
    if si == 0:
        # darken for readability
        fr[:] = (fr.astype(np.float32) * 0.6).astype(np.uint8)
        for (t0, im, cy, kind) in HOOK:
            if t >= t0:
                p = ease((t - t0) / 0.22)
                if kind == "up": put_center(fr, im, cy + 40 * (1 - p), p)
                elif kind == "pop": put_center(fr, im, cy, p, 1.3 - 0.3 * p)
                else: put_center(fr, im, cy, p)
    for (t0, t1, im) in WORDS:
        if t0 <= t < t1:
            p = ease((t - t0) / 0.1)
            put_center(fr, im, 985, 1.0, 1.12 - 0.12 * p)
    # flash at segment starts
    for s in seg_start[1:] + [CTA0]:
        if 0 <= t - s < 0.14:
            a = 0.55 * (1 - (t - s) / 0.14)
            fr[:] = (fr.astype(np.float32) * (1 - a) + 255 * a).astype(np.uint8)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:  # preview stills
        for ts in sys.argv[1:]:
            t = float(ts)
            raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", f"{B}/base.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
            compose(fr, t); Image.fromarray(fr).save(f"/home/claude/chk/f_{t:05.2f}.jpg", quality=85)
        sys.exit()
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", f"{B}/base.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", f"{B}/video_noaudio.mp4"], stdin=subprocess.PIPE)
    n = 0
    while True:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
        compose(fr, n / FPS); enc.stdin.write(fr.tobytes()); n += 1
    enc.stdin.close(); enc.wait(); print("frames", n)
