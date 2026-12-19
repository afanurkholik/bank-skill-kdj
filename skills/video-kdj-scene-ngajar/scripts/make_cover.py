"""Cover testimoni KDJ 1080x1920. Pakai: python3 make_cover.py frame.png logo.png out.jpg "BARIS 1" "BARIS 2" "BARIS KOTAK"
frame.png = frame bersih yang sudah di-grade (ambil dari _base.mp4, tanpa overlay)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
fr, logo, out, l1, l2, l3 = sys.argv[1:7]
W, H = 1080, 1920
a = np.asarray(Image.open(fr).convert("RGB").resize((W, H))).astype(np.float32)
y = np.linspace(0, 1, H)[:, None, None]
r = np.clip((y - 0.24) / 0.20, 0, 1); top = 0.22 + 0.78 * (r * r * (3 - 2 * r))   # atas gelap ~78% s/d y~460, pudar s/d ~845
bot = 1 - 0.80 * np.clip((y - 0.56) / 0.30, 0, 1) ** 1.3
c = Image.fromarray(np.clip(a * top * bot, 0, 255).astype(np.uint8)).convert("RGBA")
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def f(s):
    x = ImageFont.truetype(B, s)
    try: x.set_variation_by_axes([700])
    except Exception: pass
    return x
LW = 420; lg = Image.open(logo).convert("RGBA"); lg = lg.resize((LW, int(lg.height * LW / lg.width)), Image.LANCZOS)
c.alpha_composite(lg, ((W - LW) // 2, 300))          # di dalam zona aman 3:4 (y 240-1680)
txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt); yy = 1250
for t in (l1, l2):
    s = 76; ft = f(s); w = d.textlength(t, font=ft)
    while w > 960: s -= 2; ft = f(s); w = d.textlength(t, font=ft)
    d.text(((W - w) / 2, yy), t, font=ft, fill=(255, 255, 255, 255)); yy += int(s * 1.28)
s = 84; ft = f(s); bb = d.textbbox((0, 0), l3, font=ft)
while bb[2] - bb[0] > 900: s -= 2; ft = f(s); bb = d.textbbox((0, 0), l3, font=ft)
bw, bh = bb[2] - bb[0] + 60, bb[3] - bb[1] + 34
d.rectangle([(W - bw) // 2, yy + 10, (W + bw) // 2, yy + 10 + bh], fill=(233, 84, 17, 255))
d.text(((W - bw) // 2 + 30 - bb[0], yy + 10 + 17 - bb[1]), l3, font=ft, fill=(255, 255, 255, 255))
assert yy + 10 + bh < 1680, "teks keluar zona aman 3:4"
sh = txt.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.6)); shl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shl.putalpha(sh)
c.alpha_composite(shl); c.alpha_composite(txt); c.convert("RGB").save(out, quality=93)
print("ok", out)
