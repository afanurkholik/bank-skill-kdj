---
name: "animasi-dj"
description: "Buat carousel @dosenjualan (DJ) format perbandingan Have vs Haven't full gambar (2 foto atas-bawah per slide) dari content planner, dengan foto Google Flow, kanvas Design 1080×1350, dan caption."
---

# Carousel DJ — Perbandingan Full Gambar (Have vs Haven't)

Dipakai untuk konten @dosenjualan yang membandingkan dua kebiasaan, misalnya Have vs Haven't atau sok kaya vs kaya beneran. Referensi gaya: post DJ instagram.com/p/DghQBspkTeI dan carousel "Carousel DJ 08-12-26 — Orang Have vs Haven't".

## 1. Ambil topik dari content planner
- Buka Google Sheets **"DOSEN JUALAN - CONTENT CALENDAR & PLANNER"** (tab bulan berjalan) di built-in browser.
- Ambil baris tanggal yang diminta lewat export TSV di konteks halaman Sheets: `fetch('/spreadsheets/d/<ID>/export?format=tsv&gid=<gid>')`, lalu filter baris tanggalnya.
- Kolom yang dipakai: Jenis Content, Topik, Format, Konsep, Judul/Headline, Deskripsi/Pengemasan, Referensi.
- Kalau ada link referensi Instagram, buka untuk melihat gayanya. Jangan login memakai akun lain yang tersimpan di browser, cukup lihat bagian yang terbuka.

## 2. Susun konsep (minta persetujuan dulu)
- Buat 5–6 slide tanpa cover. Slide 1–5 berisi perbandingan, slide 6 berisi CTA.
- Tiap slide punya satu situasi dengan dua sisi:
  - **✗ HAVEN'T**: kebiasaan nyata yang sering terjadi, bukan situasi yang dibuat-buat
  - **✓ HAVE**: versi yang benar dan mudah dipraktikkan
- Teks overlay per foto berupa satu kalimat pendek dan tajam, gaya praktisi lapangan. Contoh: "Makan buat story." / "Makan buat kenyang.", "Gayanya dicicil." / "Alat kerjanya dibeli lunas."
- Pakai istilah dari planner, misalnya Have/Haven't. Jangan diganti istilah lain kecuali diminta.
- Slide CTA: judul "Buat kamu yang [jualan]", kalimat pembuka, kartu putih 3 poin bernomor (lingkaran navy, angka putih) yang mengaitkan ke psikologi pembeli, kotak ajakan simpan, dan pil "Save & follow @dosenjualan" tanpa panah.
- Caption ditulis natural dan tidak menyalin teks slide. Maksimal 5 hashtag termasuk #dosenjualan. Tidak ada tanda "#" di luar bagian hashtag.
- Kirim konsep ke user, tunggu "oke", lalu simpan konsep ke project "Konten DJ" sebagai `claude/konsep-dj-<tanggal>-<slug>.md`.

## 3. Buat foto di Google Flow
- Buka flow.google.com di built-in browser, lalu buat project baru. Pakai viewport 1280×900 dan kembalikan ke desktop setelah selesai.
- Kirim permintaan lewat panel chat Flow. Tombol Enter tidak mengirim, jadi klik tombol panah kirim.
- Pakai satu pesan untuk beberapa foto: "Buatkan N foto realistis landscape 16:9 (bukan ilustrasi), orang Indonesia, gaya corporate/lifestyle, background simpel bersih, semua perempuan wajib berhijab. Setiap pasangan punya sudut kamera dan komposisi yang mirip. Foto 1: … Foto 2: …"
- Setelah jadi, cek semua foto: perempuan berhijab, tidak ada merek asli, tidak ada benda yang mengganggu.
- **Unduh** (minta izin user dulu, satu kali untuk semua foto):
  1. Klik kanan gambar memakai ref dari `find "Kartu yang menampilkan"`
  2. `find "menuitem"` lalu hover item ke-5 (Download)
  3. `find "menuitem"` lagi, lalu klik item pertama dari tiga item baru (1K). Item terakhir adalah 4K berbayar, jangan diklik.
- Minta akses folder `~/Downloads`, cari file terbaru, lalu `device_stage_files`. Resize ke maksimal 1400 px (JPEG q86) dan buat contact sheet untuk dicek.

## 4. Desain di kanvas Design (1080×1350)
- Buat dari tipe Design dengan judul "Carousel DJ <dd-mm-yy> — <topik>". Artboard: `Main.dc.html`, `Slide02` … `Slide06`, tersusun 3 per baris.
- Upload logo DJ putih (aset `Logo_DJ_Putih.png`, atau salin dari aset artefak DJ sebelumnya dengan read_asset/copy_asset) dan semua foto lewat upload_asset.

### Template slide perbandingan (full gambar)
- Font **Plus Jakarta Sans** (Google Fonts, 500–800).
- **Foto atas** (Haven't): left 0, top 0, 1080×673, object-fit cover, object-position center 32–40%, `filter: grayscale(1) contrast(1.05) brightness(0.9)`.
- **Foto bawah** (Have): top 677, 1080×673, berwarna, overlay `rgba(253,210,3,0.08)`.
- Tiap foto diberi gradasi gelap di bawah: `linear-gradient(180deg, rgba(10,18,36,0) 40%, rgba(10,18,36,0.88) 100%)`.
- **Label + teks**: rata tengah, left/right 90px, bottom 58px, gap 18px.
  - Label Haven't: pil `#D93636` teks putih "✗ HAVEN'T", 800, 22px, letter-spacing 1.5px
  - Label Have: pil gradasi `#FDD203 → #FFE359` teks navy `#162542` "✓ HAVE"
  - Teks overlay: putih, Bold 700, 48px, line-height 1.2, text-shadow `0 2px 12px rgba(0,0,0,0.5)`
- **Pemisah**: garis gradasi kuning 6px di top 671. Lingkaran panah 64px (navy, border kuning 3px, ikon panah kuning) di right 40, top 642.
- **Gradasi gelap atas**: 0–260px, `rgba(10,18,36,0.78) → 0`, supaya logo dan tagline terbaca.
- **Logo DJ putih**: left 72px, top 50px, **width 182px** (ukuran standar, jangan diperbesar), drop-shadow `0 2px 10px rgba(0,0,0,0.6)`.
- **Tagline**: "#Begini Caranya" di right 72px, top 62px, putih, 700, 21px, bayangan tebal `0 0 6px rgba(0,0,0,0.95), 0 2px 14px rgba(0,0,0,0.9), 0 0 28px rgba(0,0,0,0.75)`.
- **Tanpa** nomor slide, tanpa chip keterangan, tanpa tag "Foto dibuat dengan AI.", tanpa judul besar di slide perbandingan.

### Slide CTA (slide 6)
- Latar satu foto penuh (salah satu foto Have) dengan overlay navy `rgba(22,37,66,0.72 → 0.96)`.
- Logo, gradasi atas, dan tagline sama seperti slide lain.
- Blok konten mulai left 72, top ~250, lebar 936, gap 26:
  - h1 800 70px putih, kata kunci di highlight kuning (inline-block, radius 10)
  - Kalimat pembuka 30px putih 92%
  - Kartu putih radius 28 padding 40, poin bernomor: judul 800 31px navy, deskripsi 25px `#3A4A66`
  - Kotak ajakan: border kuning 55–60%, ikon bookmark kuning, teks 27–29px
- Pil CTA di tengah bawah, bottom ~110px, gradasi kuning, 800 28px.
- Ruang kosong di bawah konten maksimal ~100–150px. Hitung tinggi semua elemen sebelum kirim.

## 5. Revisi dan serah terima
- Sebelum setiap revisi, baca ulang file artboard dari kanvas karena user sering mengedit manual. Terapkan perubahan di atas versi terbaru, jangan menimpa dengan salinan lama.
- Kirim hanya file yang berubah, dengan publish_files mode patch.
- Setelah selesai, perbarui file konsep di project "Konten DJ" dengan copy dan caption final.
- Beri tahu user hal yang perlu dicek, misalnya merek palsu di baju atau adegan yang mungkin melanggar aturan DJ.