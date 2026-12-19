---
name: sertifikat-kdj
description: Bikin e-sertifikat peserta pelatihan/workshop/inkubasi Kampus Dosen Jualan (KDJ) dalam layout resmi KDJ (gaya sertifikat Kemnaker), 2 halaman A4 landscape, massal dari daftar peserta, lengkap dengan logo mitra dan halaman materi.
---

# Sertifikat KDJ

Dipakai saat user minta sertifikat / e-sertifikat untuk peserta kelas, pelatihan, workshop, atau inkubasi yang diadakan KDJ (sendiri atau dengan mitra seperti kampus, dinas, BPVP/Kemnaker).

Hasil: satu PDF per orang (A4 landscape, 2 halaman) + satu PDF gabungan semua peserta. Pembuatannya pakai template HTML lalu di-render jadi PDF, jadi desainnya selalu konsisten.

## Desain (jangan diubah kecuali user minta)

**Halaman depan** meniru sertifikat KDJ x BPVP Surakarta (Kemnaker) yang sudah disetujui Pak Suryadin:
- Latar putih, bingkai navy membulat, garis oranye tipis di dalamnya, strip oranye di kiri.
- Logo KDJ kiri atas; logo mitra kanan atas (dipisah garis tipis).
- "SERTIFIKAT" Montserrat ExtraBold navy, subjudul oranye huruf renggang, nomor sertifikat.
- "Diberikan kepada" + nama besar oranye (ukurannya otomatis mengecil sesuai panjang nama, selalu satu baris) + garis navy gradasi.
- Paragraf keterangan (Inter), 3 pill: jam pelajaran (navy), peran Peserta/Pendamping (oranye), tanggal (navy).
- Satu tanda tangan: Pimpinan Kampus Dosen Jualan, Suryadin Laoddang, S.Kom.
- Ornamen kanan bawah: blok navy-teal + blok oranye.
- Tanpa keterangan prodi/kelas di bawah nama (sudah diminta dihapus).

**Halaman belakang (opsional, isi `materi`)**: header navy, kartu materi per hari/sesi dengan JPL, kartu "Capaian Kompetensi", daftar narasumber/mentor, badge total JPL.

**Warna KDJ untuk dokumen**: oranye #E95411 → #FB9643, navy #162542 → #22596B.

## Alur kerja

1. **Kumpulkan bahan**
   - Data peserta: biasanya Google Sheets hasil form pendaftaran (pakai konektor Google Sheets). Ambil nama + peran. Pendamping/dosen sering ditulis manual di baris bawah.
   - Info program: dari proposal/rundown (judul, tanggal, tempat, total JPL, materi per hari, narasumber).
   - Logo mitra: cari logo resmi resolusi tinggi lewat browser (situs resmi, Wikimedia Commons, Logopedia). Kalau situs mitra diblokir Cloudflare, tampilkan logonya di browser dalam ukuran besar di latar putih lalu ambil screenshot, kemudian buang latar putihnya (lihat bagian "Merapikan logo").
   - Tanda tangan + stempel Pak Suryadin: TIDAK disimpan di skill ini (repo publik). Minta file PNG transparan ke user, atau ambil dari dokumen KDJ yang sudah bertanda tangan (`pdfimages -png file.pdf ttd` lalu gabungkan gambar + smask-nya jadi PNG transparan).

2. **Cek data dulu, tanya kalau ragu.** Sebelum render massal, laporkan ke user: total orang, nama yang tampak panggilan / typo / huruf kecil semua, peserta yang tidak hadir penuh, dan format nomor. Rapikan kapitalisasi nama, tapi jangan mengubah ejaan tanpa konfirmasi.

3. **Buat `config.json` + `peserta.csv`** — salin dari `examples/polbangtan/` dan ganti isinya.
   - `format_nomor` pakai `{n:03d}` untuk nomor urut, contoh `"{n:03d}/KDJ-INK/XII/2026"`. Pola kelas Kemnaker sebelumnya: `003/KDJ-SMO/XII/2026`.
   - `deskripsi` dan `deskripsi_pendamping` boleh berisi `<b>…</b>`.
   - `logo_mitra` dan `file_ttd` relatif terhadap lokasi config. Kosongkan `materi` kalau cukup 1 halaman.
   - `peserta.csv` kolom `nama,peran,nomor` (nomor boleh kosong → otomatis). Nama yang mengandung koma harus diberi tanda kutip.

4. **Render contoh dulu** (2 orang: satu peserta, satu pendamping/nama terpanjang), kirim PNG-nya ke user untuk disetujui:
   ```bash
   pip install playwright jinja2 pypdf --break-system-packages -q  # kalau belum ada
   python3 scripts/buat_sertifikat.py --config config.json --peserta peserta.csv --out hasil --png --contoh 2
   ```
   Lihat PNG-nya sendiri dulu: nama tidak terpotong, logo tidak gepeng, TTD tidak menabrak teks.

5. **Render semua** setelah disetujui (tanpa `--contoh`). Kirim PDF gabungan + file per orang (zip kalau banyak). Nama file: `01_Sertifikat_Nama_Peserta.pdf`.

## Merapikan logo (latar putih → transparan)

Pakai flood fill dari keempat sudut dengan **fixed range** (supaya warna putih di dalam logo tidak ikut hilang):
```python
import cv2, numpy as np
from PIL import Image
im = cv2.imread("raw.png"); h, w = im.shape[:2]
mask = np.zeros((h+2, w+2), np.uint8)
for p in [(0,0),(w-1,0),(0,h-1),(w-1,h-1)]:
    cv2.floodFill(im.copy(), mask, p, 0, (28,)*3, (28,)*3,
                  cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255<<8) | 8)
alpha = np.where(mask[1:-1,1:-1] > 0, 0, 255).astype(np.uint8)
rgba = np.dstack([cv2.cvtColor(im, cv2.COLOR_BGR2RGB), alpha])
ys, xs = np.where(alpha > 0)
Image.fromarray(rgba[ys.min():ys.max()+1, xs.min():xs.max()+1]).save("logo.png")
```
Cek hasilnya di atas latar gelap sebelum dipakai.

## File di skill ini

- `assets/template.html.j2` — template 2 halaman (Jinja2).
- `assets/style.css` — semua gaya (ukuran A4 landscape, warna KDJ).
- `assets/logos/logo_kdj.png` — logo KDJ horizontal, transparan.
- `scripts/buat_sertifikat.py` — render massal ke PDF (+PNG opsional) dan gabungkan.
- `examples/polbangtan/` — contoh lengkap: Inkubasi Bisnis Digital Berbasis AI, Polbangtan Yogyakarta Magelang, Desember 2026 (logo Kementan + Polbangtan).

Font yang dipakai: Montserrat, Inter, Poppins. Kalau belum terpasang, desain tetap jalan dengan font pengganti, tapi cek tampilannya.
