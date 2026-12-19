import subprocess, json, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
D = "/mnt/user-data/uploads/KDJ/0912 jual kreatif/"
U = "/mnt/user-data/uploads/KDJ/"
SMO = D + "ssstik.io_1796704123448.mp4"
PUD = D + "snaptik_7687077745964158229_hd.mp4"
AYM = D + "snaptik_7688338619450281234_hd.mp4"
CIR = D + "snaptik_7692662743979019521_hd.mp4"
CON = D + "snaptik_7569210012367604999_hd.mp4"
K1 = U + "IMG_1851.MOV"
K2 = U + "IMG_1865.MOV"
OUT = "/home/claude/build"
os.makedirs(OUT, exist_ok=True)

ORANGE = (238, 113, 35)
YEL = (255, 210, 63)
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FBI = "/usr/share/fonts/truetype/google-fonts/Poppins-BoldItalic.ttf"
FM = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
FR = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
FLI = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

# crop modes
CROP = {
    "full": "scale=1080:1920",
    "pud": "crop=562:1000:79:0,scale=1080:1920",
    "aym": "crop=556:990:82:0,scale=1080:1920",
    "con": "crop=776:1380:152:540,scale=1080:1920",
    "smo_low": "crop=1440:2560:360:1280,scale=1080:1920",
}

BOUNDS = [0, 5.1, 13.2, 18.5, 25.4, 29.72, 34.1, 44.1]
segd = [BOUNDS[i+1] - BOUNDS[i] for i in range(7)]
CTA_D = 4.5

C_SMO, C_PUD, C_CON, C_AYM, C_CIR = "@foodie.girl530", "@r11sk11", "@erinleedavies", "@kang_cepi", "@aditya2_36"

# (file, start, mode, credit, weight)
SEGS = [
    dict(clips=[
        (CON, 0.3, "con", C_CON, 2.5), (CON, 12.5, "full", C_CON, 2.6)]),
    dict(clips=[
        (SMO, 20.0, "smo_low", C_SMO, 1.4), (SMO, 1.0, "full", C_SMO, 3.7), (SMO, 13.6, "smo_low", C_SMO, 3.0)]),
    dict(clips=[
        (PUD, 0.0, "pud", C_PUD, 2.7), (PUD, 7.0, "pud", C_PUD, 2.6)]),
    dict(clips=[
        (CON, 5.0, "full", C_CON, 2.4), (CON, 15.4, "full", C_CON, 2.2), (CON, 20.5, "full", C_CON, 2.3)]),
    dict(clips=[
        (AYM, 46.5, "aym", C_AYM, 2.2), (AYM, 94.0, "aym", C_AYM, 2.12)]),
    dict(clips=[
        (CIR, 0.2, "cir", C_CIR, 1)]),
    dict(clips=[
        (K1, 10.8, "full", None, 2.4), (K2, 12.5, "full", None, 3.6), (K2, 28.0, "full", None, 4.0)]),
]

def render_clip(src, ss, d, mode, out):
    if mode == "cir":
        fc = ("[0:v]crop=576:540:0:205,split[a][b];"
              "[a]scale=1080:-2[fg];"
              "[b]scale=1080:1920,boxblur=30:3,eq=brightness=-0.08[bg];"
              "[bg][fg]overlay=0:(H-h)/2,setsar=1,fps=30[v]")
    elif mode == "fitblur_k2":
        fc = ("[0:v]split[a][b];"
              "[a]scale=1080:-2[fg];"
              "[b]crop=608:1080:656:0,scale=1080:1920,boxblur=30:3,eq=brightness=-0.1[bg];"
              "[bg][fg]overlay=0:(H-h)/2,setsar=1,fps=30[v]")
    else:
        fc = f"[0:v]{CROP[mode]},setsar=1,fps=30[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", f"{d:.3f}", "-i", src,
                    "-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "16", "-pix_fmt", "yuv420p", "-frames:v", str(round(d * FPS)), out], check=True)

def build_base():
    parts, timeline = [], []
    t = 0.0
    k = 0
    for si, s in enumerate(SEGS):
        total = segd[si]
        wsum = sum(c[4] for c in s["clips"])
        # frame-exact allocation
        nf_total = round((t + total) * FPS) - round(t * FPS)
        nfs = [round(nf_total * c[4] / wsum) for c in s["clips"]]
        nfs[-1] = nf_total - sum(nfs[:-1])
        tt = t
        for c, nf in zip(s["clips"], nfs):
            d = nf / FPS
            out = f"{OUT}/c{k:02d}.mp4"
            render_clip(c[0], c[1], d, c[2], out)
            parts.append(out)
            timeline.append(dict(t0=tt, t1=tt + d, credit=c[3], seg=si))
            tt += d
            k += 1
        t += total
    # CTA black
    out = f"{OUT}/c{k:02d}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={CTA_D}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    parts.append(out)
    with open(f"{OUT}/list.txt", "w") as fh:
        for p in parts:
            fh.write(f"file '{p}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt",
                    "-c", "copy", f"{OUT}/base.mp4"], check=True)
    json.dump(dict(timeline=timeline, segd=segd, cta_start=t, total=t + CTA_D), open(f"{OUT}/timeline.json", "w"), indent=1)

if __name__ == "__main__":
    build_base()
    print(json.load(open(f"{OUT}/timeline.json"))["total"])
