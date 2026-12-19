#!/usr/bin/env python3
"""Buat sertifikat KDJ (PDF A4 landscape, 2 halaman) untuk banyak peserta sekaligus.

Pakai:
  python3 buat_sertifikat.py --config config.json --peserta peserta.csv --out hasil/ [--png] [--contoh 2]

peserta.csv kolom: nama,peran[,nomor]
  - peran: Peserta / Pendamping (atau peran lain, tampil di pill oranye)
  - nomor kosong -> diisi otomatis dari config "format_nomor", contoh "{n:03d}/KDJ-INK/XII/2026"
"""
import argparse, asyncio, csv, json, re, sys
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright

SKILL = Path(__file__).resolve().parent.parent
ASSET = SKILL / "assets"


def chrome_path():
    for p in ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]:
        if Path(p).exists():
            return p
    return None  # pakai chromium bawaan playwright


def nama_file(n, nama):
    bersih = re.sub(r"[^A-Za-z0-9 ]+", "", nama.split(",")[0]).strip().replace(" ", "_")
    return f"{n:02d}_Sertifikat_{bersih}"


def resolve(path, base):
    if not path:
        return path
    p = Path(path)
    if not p.is_absolute():
        p = (base / p).resolve()
    return p.as_uri()


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--peserta", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--png", action="store_true", help="simpan juga PNG halaman depan/belakang")
    ap.add_argument("--contoh", type=int, default=0, help="hanya render N orang pertama (untuk cek)")
    a = ap.parse_args()

    cfg_path = Path(a.config).resolve()
    c = json.loads(cfg_path.read_text())
    base = cfg_path.parent
    c["logo_mitra"] = [resolve(x, base) for x in c.get("logo_mitra", [])]
    c["file_ttd"] = resolve(c.get("file_ttd"), base)

    rows = list(csv.DictReader(open(a.peserta, encoding="utf-8-sig")))
    people = []
    for i, r in enumerate(rows, 1):
        nama = (r.get("nama") or "").strip()
        if not nama:
            continue
        nomor = (r.get("nomor") or "").strip() or c["format_nomor"].format(n=len(people) + 1)
        people.append({"nama": nama, "peran": (r.get("peran") or "Peserta").strip(), "nomor": nomor})
    if a.contoh:
        people = people[: a.contoh]

    env = Environment(loader=FileSystemLoader(str(ASSET)), autoescape=True)
    tpl = env.get_template("template.html.j2")
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_render.html"

    pdfs = []
    async with async_playwright() as pw:
        kw = {"executable_path": chrome_path()} if chrome_path() else {}
        b = await pw.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1123, "height": 794}, device_scale_factor=2)
        for n, p in enumerate(people, 1):
            tmp.write_text(tpl.render(c=c, p=p, asset=ASSET.as_uri()), encoding="utf-8")
            await pg.goto(tmp.as_uri()); await pg.wait_for_timeout(250)
            stem = nama_file(n, p["nama"])
            f = out / f"{stem}.pdf"
            await pg.pdf(path=str(f), width="297mm", height="210mm", print_background=True)
            pdfs.append(f)
            if a.png:
                await pg.screenshot(path=str(out / f"{stem}_depan.png"), clip={"x": 0, "y": 0, "width": 1123, "height": 794})
                if c.get("materi"):
                    await pg.screenshot(path=str(out / f"{stem}_belakang.png"), full_page=True,
                                        clip={"x": 0, "y": 794, "width": 1123, "height": 794})
            print("OK", f.name)
        await b.close()
    tmp.unlink(missing_ok=True)

    if len(pdfs) > 1:
        from pypdf import PdfWriter
        w = PdfWriter()
        for f in pdfs:
            w.append(str(f))
        gab = out / f"Sertifikat_{c.get('nama_file_program', 'Program')}_Semua_Peserta.pdf"
        w.write(str(gab)); print("OK", gab.name)


if __name__ == "__main__":
    asyncio.run(main())
