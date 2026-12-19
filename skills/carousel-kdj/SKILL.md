---
name: "carousel-kdj"
description: "Buat konsep dan desain carousel Instagram @kampusdosenjualan (KDJ) dari content planner: riset, konsep di Project, kanvas Design template biru KDJ, foto Google Flow, dan caption."
---

# Carousel KDJ (@kampusdosenjualan)

Alur lengkap dari jadwal di planner sampai carousel siap posting. Contoh hasil: carousel 13/12/26 "Tanah Abang kian sepi" (kanvas "KDJ Carousel 13-12-26 Tanah Abang", dokumen `konsep/2026-12-13 Carousel KDJ - Tanah Abang kian sepi.md` di Project Konten KDJ).

## 1. Ambil jadwal dari planner
- Buka lewat built-in browser: **KAMPUS DOSEN JUALAN - CONTENT CALENDAR & PLANNER**
  https://docs.google.com/spreadsheets/d/1ct4Oh_sRmxiKxGDDCEuG4gELarlYgH59NaIMtFaZoBQ/edit?gid=488911542 (tab CONTENT LIST - IG)
- Baca dengan get_page_text, lalu cari baris tanggal yang diminta (format dd/mm/yy). Ambil kolom: No, Jenis Content, Format, Judul, Deskripsi/Skripting, Referensi.
- Buka link referensi (TikTok/IG) untuk menangkap sudut pandangnya. Kalau halaman TikTok kosong, ambil deskripsi lewat JavaScript (`[data-e2e="browse-video-desc"]` dan meta description).

## 2. Riset dan cek fakta
- Topik berita/kondisi terkini: selalu WebSearch dulu, cari data tahun berjalan. Utamakan Bisnis.com, CNBC Indonesia, Kompas, Tempo, Katadata.
- Bedakan pengakuan pedagang/narasumber dengan data resmi. Di slide tulis "sebagian pedagang mengaku" bila sumbernya pengakuan.
- Hal sensitif ditulis jujur, misalnya "parkir liar, bukan tarif resmi".
- Cari juga data penyeimbang supaya tidak berlebihan (contoh: "kian sepi", bukan "mati").

## 3. Konsep di Project
Tulis `konsep/YYYY-MM-DD Carousel KDJ - <topik>.md` di Project Konten KDJ, berisi:
- Planner, brief, referensi, format
- Tabel alur slide: headline (baris putih / baris highlight), isi, visual
- Caption
- Cek fakta beserta sumber dan tanggal

Kirim ringkasannya ke user, lalu tawarkan lanjut ke desain. Setelah desain final, perbarui dokumen ini supaya sama dengan kanvas.

## 4. Desain di kanvas Design (template biru KDJ)
Buat dari tipe Design, satu artboard 1080×1350 per slide (`Main.dc.html`, `Slide-02.dc.html`, …), berjajar dengan jarak 80px, plus catatan judul berisi tanggal dan topik.

**Elemen tetap**
- **Latar:** gradasi `#172748 → #1C3A5A → #22596B` (atas ke bawah) + grid putih 3.5% dengan sel 60px.
- **Margin samping 100px**, jadi lebar konten 880px.
- **Kiri atas:** logo putih KDJ, lebar 200px, top 92px.
  - Sumber: `logo putih kdj.png`, ID Drive `1PhvzTMliZU5CpP4IChEe_qJk-Dt2W8QD`, folder `1uYM2qaiwXtryL0DC8nVg1yCZjxinFkzY`.
  - Ambil via `fetch('https://drive.google.com/thumbnail?id=…&sz=w600',{credentials:'include'})`, gambar ke canvas berlatar hitam, zoom-screenshot, lalu buang latar hitam dengan PIL dan upload sebagai aset.
- **Kanan atas:** "#Digital Marketing / Talent Solution", putih, bold 22px, rata kanan.
- **Headline:** Plus Jakarta Sans 800, huruf kecil-besar biasa (bukan kapital semua), 60–84px, line-height 1.12, mulai top 222px.
  - Baris 1 putih, baris 2 kata kunci dalam blok kuning `#FDD203` dengan teks navy `#162542` (padding 4px 18px, radius 6px).
  - Tiap baris harus muat 880px. Kira-kira lebar per karakter 0,6 × ukuran font.
  - Contoh: "Tanah Abang / [Kian Sepi.]"
- **Sub-judul:** Plus Jakarta Sans 500, 32px, putih, satu kalimat pendek.
- **Isi:** mulai sekitar top 556px sampai sekitar 1190px.
- **Bawah:**
  - Garis kuning 3px di y 1222, dengan titik kuning 24px di `left = 100 + 856 × (i / (N−1))`.
  - Nomor halaman dalam kotak putih ("01/08").
  - Pil kuning "Geser untuk lanjut →". Di slide terakhir diganti "Info kelas di link bio →".

**Isi slide**
- Kartu putih (radius 24, padding sekitar 44px 48px) **tingginya mengikuti isi**, jangan dipaksa tinggi tetap. Isinya poin bernomor (lingkaran navy, angka putih), angka besar teal, atau perbandingan.
- Kalau setelah kartu masih ada ruang kosong lebih dari ~150px, isi dengan foto Flow berbingkai (border putih 5px, radius 24, object-fit cover, atur object-position supaya wajah tidak terpotong). Atau ubah kartunya jadi penuh, misalnya alur bertahap dengan panah.
- **Perbandingan dulu vs sekarang:** pakai 2 panel foto berdampingan, dengan label (DULU putih / SEKARANG kuning) dan teks penjelasan di dalam foto di atas gradasi gelap.
- **Cover:** foto berbingkai yang menggambarkan topik. Tag kecil navy di pojok kiri atas foto boleh dipakai.
- **Slide CTA:** headline yang langsung dimengerti (contoh: "Pasar boleh sepi, / [omzet jangan ikut sepi.]"), 3 poin skill, ajakan simpan/bagikan. Tanpa harga atau batch.
- Sumber data ditulis kecil (20px, abu) di dalam kartu.

**Aturan teknis kanvas**
- Satu file `.dc.html` per artboard, layout absolute, inline style, tanpa emoji di desain.
- Sebelum merevisi: list_files, lalu bandingkan sha256 dengan salinan terakhir. Kalau berbeda, read_file dan diff dulu. Editan tangan user (posisi top/height container, object-position, teks, `<br>`, tag yang dihapus) wajib dipertahankan, lalu sebutkan di balasan.
- Kirim hanya file yang diubah, mode patch, base_version terbaru.
- Setelah kirim, cek tinggi teks dengan hitungan, lalu sebutkan bagian yang perlu dicek user.

## 5. Foto
- **Prioritas:** foto asli dari user. Kalau tidak ada, buat di Google Flow (built-in browser, flow.google.com, Project baru).
- **Prompt Flow:** minta "GAMBAR foto (bukan video)" dengan rasio sesuai slot (16:9 banner, 4:3 cover, 3:4 panel). Tambahkan: gaya foto dokumenter realistis, orang Indonesia, **semua perempuan wajib berhijab**, tanpa logo merek dan teks terbaca. Beberapa gambar bisa diminta dalam satu prompt (A, B, C).
- **Mengambil hasil Flow:**
  - Ambil `img.src` yang naturalWidth > 300. Thumbnail berakhiran `=s512-rw`, ganti jadi `=s1600-rw` untuk versi besar.
  - Tampilkan di overlay `position: fixed` (pakai createElement, jangan innerHTML karena Flow memakai TrustedHTML).
  - Zoom-screenshot per ubin, lalu sambung dengan PIL.
  - Hapus overlay setelah selesai.
- **Foto internet:** jangan pakai foto berita yang berhak cipta. Kalau perlu foto asli, cari di Wikimedia Commons lewat API (cek lisensi dan tanggal), lalu cantumkan kredit dan lisensinya di foto.
- Jangan memakai screenshot konten TikTok orang lain sebagai foto slide.
- Tag "Foto dibuat dengan AI." dulu dihapus user di kanvas. Tanyakan atau ikuti pilihan terakhir user, dan jangan pakai foto AI untuk mengklaim kegiatan nyata KDJ.

## 6. Caption
- Bahasa sederhana dan santai. Kalimat pendek, hindari istilah seperti "kulakan" atau "mata rantai".
- Ditulis ulang, tidak menyalin teks slide.
- Struktur: hook masalah → 3 alasan bernomor (1⃣ 2⃣ 3⃣) → apa yang dilakukan yang bertahan → intinya → ajakan belajar di Inkubator Digital Marketing Kampus Dosen Jualan → pertanyaan untuk komentar → 📌 Info kelas: link di bio → 📰 Sumber data.
- Maksimal 5 hashtag termasuk #kampusdosenjualan. Tidak ada tanda "#" di luar baris hashtag.
- Simpan caption final ke dokumen konsep di Project.

## 7. Penyerahan
Link kanvas, ringkasan perubahan per slide, editan user yang dipertahankan, hal yang perlu dicek, dan caption siap salin.