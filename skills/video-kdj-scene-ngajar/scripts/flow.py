"""Panel ilustrasi alur (flow) untuk vedit_kdj_v2. Digambar 2x (1960x800) lalu diperkecil 0.5 saat ditempel."""
import math
from PIL import Image, ImageDraw, ImageFont

PW, PH = 1960, 800
B = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
M = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
IT = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
ACC = (233, 84, 17); ACC_T = (251, 150, 67); YEL = (255, 214, 92); WHITE = (255, 255, 255); DIM = (150, 160, 175)
_F = {}
def F(p, s):
    k = (p, s)
    if k not in _F:
        f = ImageFont.truetype(p, s)
        try: f.set_variation_by_axes([700])
        except Exception: pass
        _F[k] = f
    return _F[k]

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def qpoint(p0, p1, c, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * c[0] + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * c[1] + u * u * p1[1])

def ctext(d, xy, txt, font, fill, anchor="mm"):
    d.text(xy, txt, font=font, fill=fill, anchor=anchor, stroke_width=4, stroke_fill=(14, 18, 26))

def draw(ev, t):
    img = Image.new("RGBA", (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, PW - 1, PH - 1], 48, fill=(14, 18, 26, 225), outline=(255, 255, 255, 40), width=3)
    # judul
    tf = F(B, 46); tw = d.textlength(ev["title"], font=tf)
    d.rounded_rectangle([40, 34, 40 + tw + 56, 34 + 84], 14, fill=ACC)
    d.text((40 + 28, 34 + 42), ev["title"], font=tf, fill=WHITE, anchor="lm")
    nodes = {n["id"]: n for n in ev["nodes"]}
    # kotak wilayah (opsional)
    for r in ev.get("regions", []):
        if t >= r["t"]:
            a = int(255 * ease((t - r["t"]) / 0.4))
            x0, y0, x1, y1 = r["box"]
            for i in range(x0, x1, 28): d.line([i, y0, min(i + 14, x1), y0], fill=DIM + (a,), width=3); d.line([i, y1, min(i + 14, x1), y1], fill=DIM + (a,), width=3)
            for j in range(y0, y1, 28): d.line([x0, j, x0, min(j + 14, y1)], fill=DIM + (a,), width=3); d.line([x1, j, x1, min(j + 14, y1)], fill=DIM + (a,), width=3)
            d.text((x0 + 18, y0 + 14), r["label"], font=F(M, 30), fill=DIM + (a,), anchor="la")
    # garis
    for L in ev.get("links", []):
        if t < L["t"]: continue
        p0 = (nodes[L["a"]]["x"], nodes[L["a"]]["y"]); p1 = (nodes[L["b"]]["x"], nodes[L["b"]]["y"])
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; ln = math.hypot(dx, dy) + 1e-6
        bend = L.get("bend", 0.18)
        c = (mx - dy / ln * ln * bend, my + dx / ln * ln * bend)
        u = ease((t - L["t"]) / L.get("dur", 0.7))
        col = ACC_T if (L.get("hi_t") is not None and t >= L["hi_t"]) or L.get("acc") else WHITE
        wdt = 12 if col == ACC_T else 8
        pts = [qpoint(p0, p1, c, k / 60 * u) for k in range(61)]
        # garis putus-putus berjalan
        off = (t * 3) % 1
        for k in range(60):
            if int(k + off * 2) % 3 == 2: continue
            d.line([pts[k], pts[k + 1]], fill=col, width=wdt)
        if u > 0.02:
            hx, hy = pts[-1]; px, py = pts[-3]
            ang = math.atan2(hy - py, hx - px)
            s = 30
            d.polygon([(hx, hy), (hx - s * math.cos(ang - 0.45), hy - s * math.sin(ang - 0.45)), (hx - s * math.cos(ang + 0.45), hy - s * math.sin(ang + 0.45))], fill=col)
        if L.get("label") and t >= L.get("lt", L["t"]):
            a = int(255 * ease((t - L.get("lt", L["t"])) / 0.3))
            lx, ly = qpoint(p0, p1, c, 0.5)
            lx += L.get("lox", 0); ly += L.get("loy", -50)
            col2 = YEL if L.get("label_hi") else WHITE
            ctext(d, (lx, ly), L["label"], F(B, L.get("ls", 40)), col2 + (a,))
    # titik
    for n in ev["nodes"]:
        if t < n["t"]: continue
        p = ease((t - n["t"]) / 0.35)
        r = (26 if n.get("big") else 18) * (0.6 + 0.4 * p)
        if n.get("big"):
            rr = r + 14 + 8 * math.sin(t * 5)
            d.ellipse([n["x"] - rr, n["y"] - rr, n["x"] + rr, n["y"] + rr], outline=ACC + (int(160 * p),), width=5)
        d.ellipse([n["x"] - r, n["y"] - r, n["x"] + r, n["y"] + r], fill=(ACC if n.get("big") else WHITE) + (int(255 * p),), outline=(14, 18, 26), width=4)
        ly = n["y"] + n.get("ly", -62)
        ctext(d, (n["x"] + n.get("lx", 0), ly), n["label"], F(B, n.get("s", 40)), (YEL if n.get("big") else WHITE) + (int(255 * p),))
        if n.get("sub"):
            ctext(d, (n["x"] + n.get("lx", 0), n["y"] + 58), n["sub"], F(M, 30), DIM + (int(255 * p),))
    # batang perbandingan
    for bar in ev.get("bars", []):
        if t < bar["t"]: continue
        u = ease((t - bar["t"]) / 0.8)
        x0, y0 = bar["x"], bar["y"]; w = bar["w"] * u
        col = ACC if bar.get("acc") else (110, 120, 135)
        d.rounded_rectangle([x0, y0, x0 + max(w, 20), y0 + 40], 20, fill=col)
        d.text((x0, y0 - 14), bar["label"], font=F(M, 32), fill=WHITE, anchor="lb")
        if bar.get("tag") and t >= bar.get("tag_t", 1e9):
            a = int(255 * ease((t - bar["tag_t"]) / 0.3))
            ctext(d, (x0 + bar["w"] + 24, y0 + 20), bar["tag"], F(B, 40), YEL + (a,), anchor="lm")
    for tx in ev.get("texts", []):
        if t < tx["t"]: continue
        a = int(255 * ease((t - tx["t"]) / 0.3))
        ctext(d, (tx["x"], tx["y"]), tx["text"], F(IT if tx.get("it") else B, tx.get("s", 44)), (YEL if tx.get("hi") else WHITE) + (a,), anchor=tx.get("anchor", "mm"))
    return img
