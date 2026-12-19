"""Cover 1080x1920: satu foto produk TANPA orang/tangan + teks hook gaya Anton/Lora/tag oranye.
Jalankan dari folder kerja yang berisi compose.py (memakai helper & font dari sana)."""
import sys
sys.argv = ['x']
exec(open('compose.py').read().split('if __name__')[0])
SRC = 'chk/conbg.png'          # frame bersih (cek tidak ada tangan/orang)
BOX = (0, 391, 860, 1920)      # crop 9:16 yang membuang tangan
OUT = 'KDJ_Reels_DD-MM-YY_Judul_cover.jpg'
im = Image.open(SRC).convert('RGB').crop(BOX).resize((1080, 1920), Image.LANCZOS)
bg = np.asarray(im).astype(np.float32)
yy = np.linspace(0, 1, H)[:, None, None]
bg = (bg * (0.66 - 0.27 * np.exp(-((yy - 0.52) / 0.2) ** 2))).astype(np.uint8).copy()
blend(bg, top, 0, 0)
put_center(bg, anton("JUALAN DAUN KERING", 104), 760)
put_center(bg, anton("MODEL HATI?", 184, YEL + (255,)), 905)
put_center(bg, text_img("Asli gak kepikiran,", F(FLI, 66), (255, 255, 255, 255)), 1050)
put_center(bg, tag("IDE KREATIF INI!", 104), 1170)
Image.fromarray(bg).save(OUT, quality=92)
