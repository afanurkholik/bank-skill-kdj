"""vedit — renderer gaya "framed landscape di kanvas portrait".

Masukan: plan.json (lihat make_plan_*.py). Keluaran: MP4 1080x1920.
Tahap:
  1. ffmpeg: potong segmen, rapikan audio, color grade  -> base.mp4 (landscape)
  2. Python: tiap frame ditempel ke kanvas portrait + zoom, blur, teks, highlight,
     flash, b-roll card -> dipipe ke ffmpeg bersama audio base.mp4
"""
import json, math, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FONT_BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FONT_NETFLIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "BebasNeue-Regular.ttf")
FONT_SERIF_IT = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"

GRADES = {
    # joe.karir-ish: bayangan hijau-teal, highlight hangat, kontras, grain halus
    # joe.karir-ish v2: kulit natural (dikalibrasi G/R~0.73, B/R~0.58), latar sedikit teal, grain halus
    "joe": ("colorbalance=rs=-0.05:gs=0.03:bs=0.05:rm=-0.06:gm=0.02:bm=0.10:rh=-0.03:gh=0:bh=0.05,"
            "eq=contrast=1.08:saturation=0.97:gamma=0.97,noise=alls=4:allf=t"),
    "agus": "eq=contrast=1.12:brightness=-0.04:saturation=0.85:gamma=0.95",
    "none": "null",
}

RNN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "sh.rnnn")
VOICE = (f"arnndn=m={RNN}:mix=0.9,highpass=f=90,lowpass=f=12000,"
         "equalizer=f=250:t=q:w=1.2:g=-3,equalizer=f=120:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.5:g=3,"
         "equalizer=f=7500:t=q:w=2:g=-2,deesser=i=0.4,"
         "acompressor=threshold=-22dB:ratio=3.5:attack=6:release=90:makeup=2,"
         "alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=7")

def font(path, size):
    f = ImageFont.truetype(path, size)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f

# ---------- tahap 1 ----------
def build_base(plan, base_path):
    src = plan["source"]; segs = plan["segments"]; grade = GRADES[plan.get("grade", "joe")]
    work = os.path.dirname(base_path); lst = os.path.join(work, "_segs.txt"); names = []
    for i, sg in enumerate(segs):
        a, b = sg[0], sg[1]; hold = sg[2] if len(sg) > 2 else 0; gain = sg[3] if len(sg) > 3 else 0
        fi, fo = (sg[4] if len(sg) > 4 else 0.05), (sg[5] if len(sg) > 5 else 0.07)
        sp = os.path.join(work, f"_seg{i:02d}.mp4"); names.append(sp)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", src, "-t", f"{b-a:.3f}",
                        "-af", f"afade=t=in:d={fi},afade=t=out:st={max(0,b-a-fo):.3f}:d={fo}" + (f",volume={gain}dB" if gain else "") + (f",apad=pad_dur={hold}" if hold else ""),
                        "-vf", "fps=30" + (f",tpad=stop_mode=clone:stop_duration={hold}" if hold else ""), "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
                        "-c:a", "pcm_s16le", "-ar", "48000", sp.replace(".mp4", ".mkv")], check=True)
    open(lst, "w").write("".join(f"file '{n.replace('.mp4', '.mkv')}'\n" for n in names))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-vf", f"{grade},fps=30", "-af", VOICE, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                    "-c:a", "aac", "-b:a", "192k", base_path], check=True)

def prep_clips(plan, work):
    fr = plan.get("frame", {"w": 1040, "h": 585}); FW, FH = fr["w"], fr["h"]
    grade = GRADES[plan.get("grade", "joe")]
    for i, ev in enumerate(plan.get("events", [])):
        if ev["type"] != "clip": continue
        outp = os.path.join(work, f"_clip{i}.mp4"); ev["_path"] = outp
        dur = ev["t1"] - ev["t0"] + 0.5
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ev.get("src_start", 0)), "-i", ev["file"], "-t", f"{dur:.2f}",
                        "-vf", (f"split[a][b];[a]scale={FW}:{FH}:force_original_aspect_ratio=increase,crop={FW}:{FH},boxblur=30:2,eq=brightness=-0.12[bg];[b]scale={FW}:-2[fg];[bg][fg]overlay=0:(H-h)/2,fps=30,{grade}" if ev.get("fit") else f"scale={FW}:{FH}:force_original_aspect_ratio=increase,crop={FW}:{FH},fps=30,{grade}"),
                        "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", outp], check=True)

def halftone_overlay(w, h):
    m = np.zeros((h, w), np.float32)
    for yy in range(0, h, 9):
        for xx in range(0, w, 9): cv2.circle(m, (xx, yy), 2, 1.0, -1)
    return m[..., None]

# ---------- helper gambar ----------
def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    return np.array(m, dtype=np.float32)[..., None] / 255.0

def vignette(w, h, strength=0.45):
    y, x = np.ogrid[-1:1:h * 1j, -1:1:w * 1j]
    d = np.sqrt(x * x * 0.9 + y * y * 1.1)
    return np.clip(1 - strength * np.clip(d - 0.45, 0, None) ** 1.6, 0, 1).astype(np.float32)[..., None]

def text_img(runs, pad=0, shadow=True, stroke=0):
    """runs: list of (text, fontpath, size, rgb). Digabung dalam satu baris."""
    fonts = [font(p, s) for _, p, s, _ in runs]
    widths = [ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), t, font=f, stroke_width=stroke)[2] for (t, *_), f in zip(runs, fonts)]
    hmax = max(f.size for f in fonts)
    img = Image.new("RGBA", (sum(widths) + 40 + pad * 2, int(hmax * 1.45) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img); x = pad + 20
    for (t, p, s, rgb), f, w in zip(runs, fonts, widths):
        y = pad + int(hmax * 1.1) - f.size  # baseline kira-kira sejajar
        d.text((x, y), t, font=f, fill=rgb + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        x += w
    if shadow:
        a = img.split()[3].filter(ImageFilter.GaussianBlur(8))
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * 0.6)))
        sh.alpha_composite(img); img = sh
    return img

def box_text(text, size, bg=(220, 32, 38), fg=(255, 255, 255), padx=26, pady=12):
    f = font(FONT_BOLD, size)
    bb = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), text, font=f)
    w, h = bb[2] - bb[0] + padx * 2, bb[3] - bb[1] + pady * 2
    img = Image.new("RGBA", (w, h), bg + (255,))
    ImageDraw.Draw(img).text((padx - bb[0], pady - bb[1]), text, font=f, fill=fg + (255,))
    return img

def paste(canvas, img, cx, cy, alpha=1.0, scale=1.0, xshift=0):
    if scale != 1.0:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS)
    arr = np.asarray(img, dtype=np.float32)
    h, w = arr.shape[:2]; x0, y0 = int(cx - w / 2 + xshift), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    sub = arr[ya - y0:yb - y0, xa - x0:xb - x0]
    a = sub[..., 3:4] / 255.0 * alpha
    canvas[ya:yb, xa:xb] = canvas[ya:yb, xa:xb] * (1 - a) + sub[..., :3] * a

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def halftone_card(w, h, title, sub, seed=0):
    rng = np.random.default_rng(seed)
    img = Image.new("RGB", (w, h), (18, 22, 30)); d = ImageDraw.Draw(img)
    for yy in range(0, h, 14):
        for xx in range(0, w, 14):
            r = 2.2 + 2.2 * math.sin(xx / w * 3 + yy / h * 2)
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(38, 46, 60))
    t = text_img([(title, FONT_BOLD, int(h * 0.26), (255, 255, 255))], shadow=False)
    s = text_img([(sub, FONT_SERIF_IT, int(h * 0.09), (235, 210, 170))], shadow=False)
    img = img.convert("RGBA"); img.alpha_composite(t, ((w - t.width) // 2, int(h * 0.22)))
    img.alpha_composite(s, ((w - s.width) // 2, int(h * 0.66)))
    bar = box_text(" ", 10, padx=60, pady=4); img.alpha_composite(bar, ((w - bar.width) // 2, int(h * 0.6)))
    return np.asarray(img.convert("RGB"), dtype=np.float32)

# ---------- tahap 2 ----------
def render(plan_path):
    plan = json.load(open(plan_path)); out = plan["output"]; work = os.path.dirname(out) or "."
    base = os.path.join(work, "_base.mp4")
    build_base(plan, base); prep_clips(plan, work)
    dots = None; readers = {}
    fps = 30
    fr = plan.get("frame", {"x": 20, "y": 667, "w": 1040, "h": 585, "r": 30})
    FX, FY, FW, FH, FR = fr["x"], fr["y"], fr["w"], fr["h"], fr["r"]
    mask = rounded_mask(FW, FH, FR); vig = vignette(FW, FH)
    focus = plan.get("focus", [0.69, 0.42])  # titik wajah (relatif) untuk zoom
    zooms = plan.get("zooms", [])            # [t0,t1,scale]
    events = plan.get("events", [])
    words = plan.get("words", [])            # [t0,t1,text,style]
    flashes = plan.get("flashes", [])
    cap = plan.get("caption", {"x": 300, "y": 960, "size": 92})
    cache = {}

    # lapisan statis: headline di area hitam atas
    static = np.zeros((H, W, 3), np.float32)
    hl = plan.get("headline")
    if hl:
        y = hl.get("y", 330)
        for line in hl["lines"]:
            runs = [(t, FONT_SERIF_IT if st == "it" else FONT_BOLD, hl.get("size", 84),
                     tuple(plan.get("accent_text", (232, 52, 52))) if st == "red" else (255, 255, 255)) for t, st in line]
            im = text_img(runs); paste(static, im, W / 2, y); y += int(hl.get("size", 84) * 1.25)
    ft = plan.get("footer")
    if ft:
        im = text_img([(ft, FONT_BOLD, 34, (150, 150, 150))], shadow=False); paste(static, im, W / 2, FY + FH + 90)
    lg = plan.get("logo"); logo_img = None
    if lg:
        li = Image.open(lg["file"]).convert("RGBA"); sc = lg.get("width", 380) / li.width
        logo_img = li.resize((int(li.width * sc), int(li.height * sc)), Image.LANCZOS)
        if not lg.get("overlay"): paste(static, logo_img, W / 2, lg.get("y", FY + FH + 150))
    # judul bab ala joe
    ch = plan.get("chapter")
    if ch:
        # overlay ala rating Netflix saat film mulai: | JUDUL  keterangan kecil
        IB, IM = "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
        big = text_img([(ch, IB, 30, (255, 255, 255))], shadow=False)
        small = text_img([(plan.get("chapter_desc", ""), IM, 19, (205, 205, 205))], shadow=False)
        bh = int(big.height * 0.78)
        blk = Image.new("RGBA", (6 + big.width + small.width, big.height), (0, 0, 0, 0))
        ImageDraw.Draw(blk).rectangle([0, (big.height - bh) // 2, 4, (big.height + bh) // 2], fill=tuple(plan.get("accent", (229, 9, 20))) + (255,))
        blk.alpha_composite(big, (-6, 0)); blk.alpha_composite(small, (big.width - 26, (big.height - small.height) // 2 + 2))
        al = blk.split()[3].filter(ImageFilter.GaussianBlur(5)); sh = Image.new("RGBA", blk.size, (0, 0, 0, 0)); sh.putalpha(al.point(lambda v: int(v * 0.5))); sh.alpha_composite(blk)
        cache["chapter"] = sh
        if plan.get("chapter_center"):
            IB, IM = "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
            l1 = text_img([(ch, IB, plan.get("chapter_size", 34), (255, 255, 255))])
            l2 = text_img([(plan.get("chapter_desc", ""), IM, plan.get("chapter_desc_size", 25), (225, 225, 225))])
            blk = Image.new("RGBA", (max(l1.width, l2.width), l1.height + l2.height - 18), (0, 0, 0, 0))
            blk.alpha_composite(l1, ((blk.width - l1.width) // 2, 0)); blk.alpha_composite(l2, ((blk.width - l2.width) // 2, l1.height - 18))
            pill = Image.new("RGBA", (blk.width + 20, blk.height + 16), (0, 0, 0, 0))
            ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], 26, fill=(10, 12, 18, 150))
            pill.alpha_composite(blk, (10, 8)); cache["chapter"] = pill

    cap_in = cv2.VideoCapture(base)
    n = int(cap_in.get(cv2.CAP_PROP_FRAME_COUNT))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(fps), "-i", "-", "-i", base, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n):
        ok, bgr = cap_in.read()
        if not ok: break
        t = i / fps
        frame = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32)
        sh, sw = frame.shape[:2]
        # zoom
        z = 1.0
        for z0, z1, s in zooms:
            if z0 <= t < z1: z = s + 0.03 * (t - z0) / max(z1 - z0, 0.1)
        cw, chh = sw / z, sh / z
        cx = min(max(focus[0] * sw, cw / 2), sw - cw / 2); cy = min(max(focus[1] * sh, chh / 2), sh - chh / 2)
        crop = frame[int(cy - chh / 2):int(cy + chh / 2), int(cx - cw / 2):int(cx + cw / 2)]
        fimg = cv2.resize(crop, (FW, FH), interpolation=cv2.INTER_LINEAR)
        # event aktif
        ev = next((e for e in events if e["type"] != "flow" and e["t0"] <= t < e["t1"]), None)
        if ev and ev["type"] == "broll":
            key = "broll" + str(events.index(ev))
            if key not in cache: cache[key] = halftone_card(FW, FH, ev["title"], ev.get("sub", ""), 1)
            p = ease((t - ev["t0"]) / 0.25)
            fimg = fimg * (1 - p) + cache[key] * p
        if ev and ev["type"] == "clip":
            k = events.index(ev)
            if k not in readers: readers[k] = cv2.VideoCapture(ev["_path"])
            okc, cb = readers[k].read()
            if okc:
                cf = cv2.resize(cv2.cvtColor(cb, cv2.COLOR_BGR2RGB).astype(np.float32), (FW, FH))
                zz = 1 + 0.06 * (t - ev["t0"]) / (ev["t1"] - ev["t0"])  # pelan push-in
                ch2, cw2 = int(FH / zz), int(FW / zz); y0, x0 = (FH - ch2) // 2, (FW - cw2) // 2
                cf = cv2.resize(cf[y0:y0 + ch2, x0:x0 + cw2], (FW, FH))
                if dots is None: dots = halftone_overlay(FW, FH)
                cf = cf * (1 - 0.10 * dots)
                fimg = cf
        if ev and ev["type"] == "emph":
            p = ease((t - ev["t0"]) / 0.3)
            k = int(1 + p * 28) | 1
            fimg = cv2.GaussianBlur(fimg, (k * 2 + 1, k * 2 + 1), 0) * (1 - 0.35 * p)
        for tr in plan.get("ztrans", []):
            h2 = tr["d"] / 2
            if abs(t - tr["t"]) < h2:
                pz = (1 - abs(t - tr["t"]) / h2) ** 1.4
                zz = 1 + 0.5 * pz; hh, ww = int(FH / zz), int(FW / zz); y0, x0 = (FH - hh) // 2, (FW - ww) // 2
                fimg = cv2.resize(fimg[y0:y0 + hh, x0:x0 + ww], (FW, FH))
                kk = int(1 + pz * 22) * 2 + 1
                fimg = cv2.GaussianBlur(fimg, (kk, kk), 0)
                fimg = fimg * (1 - 0.35 * pz) + 255 * 0.35 * pz * np.array([1, 0.85, 0.7], np.float32)
        fimg = fimg * vig
        canvas = static.copy()
        region = canvas[FY:FY + FH, FX:FX + FW]
        canvas[FY:FY + FH, FX:FX + FW] = region * (1 - mask) + fimg * mask
        if plan.get("top_shade"):
            if "shade" not in cache:
                hh = plan["top_shade"]; g = (1 - 0.62 * (1 - np.linspace(0, 1, hh)) ** 1.6).astype(np.float32)
                cache["shade"] = g[:, None, None]
            canvas[:cache["shade"].shape[0]] *= cache["shade"]
        if logo_img is not None and lg.get("overlay"):
            if "logo_sh" not in cache:
                al = logo_img.split()[3].filter(ImageFilter.GaussianBlur(10)); shd = Image.new("RGBA", logo_img.size, (0, 0, 0, 0)); shd.putalpha(al.point(lambda v: int(v * 0.55))); shd.alpha_composite(logo_img); cache["logo_sh"] = shd
            paste(canvas, cache["logo_sh"], W / 2, lg.get("y", 140))
        if "chapter" in cache:
            c = cache["chapter"]; paste(canvas, c, (W / 2) if plan.get("chapter_center") else (FX + 34 + c.width / 2), plan.get("chapter_y", FY + 62))
        for fe in events:
            if fe["type"] == "flow" and fe["t0"] <= t < fe["t1"]:
                import flow as FLOW
                al = min(ease((t - fe["t0"]) / 0.3), 1 - ease((t - (fe["t1"] - 0.3)) / 0.3))
                pim = FLOW.draw(fe, t)
                paste(canvas, pim, W / 2, fe.get("cy", 1320), alpha=al, scale=0.5)
        # teks emphasis
        if ev and ev["type"] == "emph":
            p = ease((t - ev["t0"]) / 0.35)
            k = "box" + str(events.index(ev))
            if k not in cache:
                cache[k] = box_text(ev["box"], 70, bg=tuple(plan.get("accent", (220, 32, 38))))
                cache[k + "s"] = text_img([(a, FONT_SERIF_IT if st == "it" else FONT_BOLD, 58, (255, 255, 255)) for a, st in ev.get("sub", [])])
            mid = plan.get("emph_y", FY + FH / 2)
            paste(canvas, cache[k], W / 2, mid - 40, alpha=p, xshift=(1 - p) * -120, scale=min(1.0, (FW - 60) / cache[k].width))
            if ev.get("sub"):
                sc = min(1.0, (FW - 60) / cache[k + "s"].width)
                paste(canvas, cache[k + "s"], W / 2, mid + 62, alpha=ease((t - ev["t0"] - 0.25) / 0.3), scale=sc)
        else:
            # caption satu kata
            w = next((w for w in words if w[0] <= t < w[1]), None)
            if w and not (ev and ev["type"] == "broll"):
                k = "w|" + w[2] + "|" + w[3]
                if k not in cache:
                    fp = FONT_SERIF_IT if w[3] == "it" else FONT_BOLD
                    col = (255, 214, 92) if w[3] == "hi" else (255, 255, 255)
                    cache[k] = text_img([(w[2], fp, cap["size"] + (8 if w[3] == "it" else 0), col)])
                pop = 0.86 + 0.14 * ease((t - w[0]) / 0.08)
                cxw = W / 2 if cap.get("center") else max(cap["x"], FX + 30 + cache[k].width * pop / 2)
                paste(canvas, cache[k], cxw, cap["y"], scale=pop)
                if len(w) > 4 and w[4]:
                    ks = "ws|" + w[4]
                    if ks not in cache: cache[ks] = text_img([(" " + w[4] + " ", FONT_SERIF_IT, 44, (235, 235, 235))])
                    paste(canvas, cache[ks], W / 2, cap["y"] + 95, alpha=ease((t - w[0]) / 0.15))
        # flash transisi
        for f0 in flashes:
            if f0 <= t < f0 + 0.22:
                a = 1 - (t - f0) / 0.22
                sl = canvas[FY:FY + FH, FX:FX + FW]
                canvas[FY:FY + FH, FX:FX + FW] = sl * (1 - a * mask) + 255 * a * mask * np.array([1, 0.97, 0.9], np.float32)
        enc.stdin.write(np.clip(canvas, 0, 255).astype(np.uint8).tobytes())
        if i % 300 == 0: print(f"frame {i}/{n}", flush=True)
    tail = plan.get("tail", 0)
    last = np.clip(canvas, 0, 255)
    msg = plan.get("end_message"); msg_imgs = []
    if msg:
        for line, st, size in msg:
            fp = FONT_SERIF_IT if st == "it" else (FONT_NETFLIX if st == "nf" else FONT_BOLD)
            col = (160, 160, 160) if st == "dim" else (255, 255, 255)
            if st == "box": msg_imgs.append((box_text(line, size, bg=tuple(plan.get("accent", (220, 32, 38))), padx=34, pady=18), size)); continue
            col = tuple(plan.get("accent_text", (232, 52, 52))) if st == "acc" else col
            fp = FONT_BOLD if st == "acc" else fp
            msg_imgs.append((text_img([(line, fp, size, col)], shadow=False), size))
    for j in range(int(tail * fps)):
        tt = j / fps; a = max(0.0, 1 - tt / 0.8)
        fr2 = last * a
        if msg_imgs and tt > 0.9:
            al = ease((tt - 0.9) / 0.6) * (1 - ease((tt - (tail - 0.6)) / 0.6))
            hsum = sum(int(sz * 1.5) for _, sz in msg_imgs); y = H / 2 - hsum / 2
            for im, sz in msg_imgs:
                y += int(sz * 0.75); paste(fr2, im, W / 2, y, alpha=al); y += int(sz * 0.75)
            if logo_img is not None:
                paste(fr2, logo_img, W / 2, plan.get("logo_end_y", 1480), alpha=al)
        enc.stdin.write(np.clip(fr2, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait()
    total = n / fps + tail
    sfx = plan.get("sfx", []); music = plan.get("music")
    if sfx or music:
        import sfx as S
        sd = os.path.join(work, "_sfx"); S.make_all(sd)
        tmp = out + ".nosfx.mp4"; os.replace(out, tmp)
        args = ["ffmpeg", "-v", "error", "-y", "-i", tmp]; fl = [f"[0:a]apad=whole_dur={total:.3f},aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[voice][key]"]
        mixins = ["[voice]"]; idx = 1
        for j, (st, name, g) in enumerate(sfx):
            path = name if os.path.sep in name else os.path.join(sd, name + ".wav")
            args += ["-i", path]
            fl.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g},adelay={int(max(0,st)*1000)}:all=1[s{j}]")
            mixins.append(f"[s{j}]"); idx += 1
        if music:
            args += ["-ss", str(music.get("start", 0)), "-i", music["file"]]
            fo = music.get("fadeout", 3.0)
            fl.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total:.3f},volume='{music.get('gain', 0.2)}*(1+{music.get('tail_boost', 1.2)}*clip((t-{n / fps:.3f})/0.8,0,1))':eval=frame,"
                      f"afade=t=in:d=0.25,afade=t=out:st={total - fo:.3f}:d={fo}[m0]")
            fl.append("[key]aformat=sample_rates=48000:channel_layouts=stereo[k2]")
            fl.append(f"[m0][k2]sidechaincompress=threshold={music.get('duck_threshold', 0.02)}:ratio={music.get('duck_ratio', 6)}:attack=30:release=450[mus]")
            mixins.append("[mus]")
        else:
            fl.append("[key]anullsink")
        fl.append(f"{''.join(mixins)}amix=inputs={len(mixins)}:normalize=0:duration=longest,atrim=0:{total:.3f},alimiter=limit=0.97[a]")
        args += ["-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
        subprocess.run(args, check=True); os.remove(tmp)
    print("done", out)

if __name__ == "__main__":
    render(sys.argv[1])
