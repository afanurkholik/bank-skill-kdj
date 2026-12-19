---
name: "strategi-dj"
description: "Buat carousel 9 slide @dosenjualan format \"Strategi Digital Marketing untuk bisnis …\" (ulas bisnis dari komentar follower) di kanvas Design 1080×1350, lengkap dengan foto Flow dan caption."
---

# Carousel "Strategi Digital Marketing untuk Bisnis …" (@dosenjualan)

Seri edukasi yang menjawab komentar follower yang minta bisnisnya diulas. Contoh yang sudah jadi: Percetakan Undangan, Kursus Bahasa Inggris, Bakpia.

## 1. Sebelum mulai
- Cek content planner Google Sheets **"DOSEN JUALAN - CONTENT CALENDAR & PLANNER"** (tab bulan berjalan) lewat browser. Cari baris tanggal hari itu dan ambil Jenis, Topik, Format, Konsep, serta kolom Deskripsi kalau terisi.
- Cari screenshot komentar follower yang akan diulas: cek dulu file/zip yang dikirim user (OCR nama bisnisnya, mis. `tesseract` lalu grep), baru minta kalau memang belum ada.
- Kalau komentar tidak menyebut kota, buat contoh yang umum (mis. "toko oleh-oleh di tempat wisata"). Jangan menebak kota.
- Jenis bisnis dari komentar jadi benang merah semua contoh. Jangan pakai contoh generik.

## 2. Struktur 9 slide (kata-kata boleh disesuaikan)
1. **Cover**: pil outline "• STRATEGI", blok kuning "Digital Marketing", lalu "untuk bisnis" (italic), lalu nama bisnis besar putih. Di kiri bawah ada satu kalimat hook dengan sebagian kata kuning. Foto di kanan, menempel ke tepi kanan.
   - Hook harus jelas siapa dan kapan. Hindari kata yang mengambang seperti "sebelum sampai kota" (kota apa?); lebih baik "Wisatawan sudah cari oleh-oleh dari sebelum berangkat liburan."
2. **Request**: pil "REQUEST · dari kolom komentar", judul "Ada yang / [Minta Diulas]", kartu komentar, lalu "Siap, kita bahas bareng." dan satu sub-kalimat. Kartu komentar hanya berisi komentar follower, **tanpa balasan @dosenjualan**.
3. **STEP 1 · Siapkan alatnya**: "Ini [Tools-nya]". Grid 2 kolom kartu kaca: Instagram, Facebook, TikTok, Google Maps (deskripsinya lengkap, mis. "Toko muncul di peta, lengkap dengan rute, jam buka & ulasan pembeli", bukan cuma "muncul saat dicari"). WhatsApp Business selebar penuh. Tutup dengan kotak tips "Baru mulai?".
4. **STEP 2 · Rapikan bahan konten**: "Siapkan / [Senjata Utama]", lalu kartu putih "Materi Konten …" berisi grid 2×3 folder yang disesuaikan dengan bisnisnya. Tutup dengan "Butuh konten? Tinggal ambil, nggak perlu bongkar galeri HP."
5. **STEP 3 · Cara pakainya**: "Ini [Tekniknya]", kartu putih berisi 4 poin bernomor (IG & FB, TikTok, Google Maps, WA Business), lalu chip "Isi katalog: …".
6. **BONUS · Kalau ada budget**: "Gak Maksa, Tapi Kalau Bisa / [Jemput Bola]" (Meta Ads), foto, lalu 3 kartu: Target lokasi, Target orang, Arahkan ke WA.
7. **STEP 4 · Jangan biarkan chat dingin**: "Ini Cara [Follow Up]", kartu putih berisi 4 poin, lalu baris tips label chat WA Business berbentuk chip.
8. **STEP 5 · Biar makin dipercaya**: "Punya / [Kartu Nama Bisnis]", foto tukar kartu nama, lalu 3 kartu kegunaan.
9. **CTA (rata tengah)**: "Bisnismu Mau / [Diulas Juga?]", ajakan komentar, rangkuman 4 STEP dalam bentuk kartu, lalu "Ada budget? Tambah Meta Ads & kartu nama bisnis." Pil bawah diganti "Komen di bawah ↓".

## 3. Visual (kanvas Design, satu artboard per slide, 1080×1350)
- **Margin samping 100px**: semua elemen kiri mulai di x=100, semua elemen kanan berakhir 100px dari tepi kanan (`right:100px`), dan lebar konten 880px. Pengecualian: foto cover yang menempel ke tepi kanan.
- **Background**: gradasi `linear-gradient(170deg,#172748,#1B3156 45%,#22596B)`, grid putih 4% dengan sel 54px, cahaya kuning radial samar di kanan atas, dan satu lingkaran garis kuning tipis (35%) yang sebagian keluar frame, posisinya berganti tiap slide.
- **Font**: Plus Jakarta Sans. Judul 800, ±86–92px, Title Case (bukan kapital semua), letter-spacing −1.5px. Sub-judul 28–30px.
- **Highlight judul**: blok gradasi kuning `#FDD203 → #FFE359`, teks navy `#162542`, radius 10px. Satu baris highlight per baris judul.
- **Pil step**: border kuning 45%, berisi pil kuning "STEP n" (800, tracking lebar) dan label putih.
- **Kartu putih**: border kuning 5px, radius 30px, bayangan lembut. Nomor dalam lingkaran gradasi teal–navy berangka putih.
- **Kartu kaca**: putih 6% dengan border putih 16%, radius 24px. Ikon garis navy di dalam kotak kuning radius 16px. Jangan pakai emoji.
- **Header**: logo di kiri atas (x=100, y=50, lebar ±182px) dan "#Begini Caranya" di kanan atas (bold 21px, `right:100px`).
- **Footer**:
  - Garis kuning 3px (55%) di y=1227.
  - Titik kuning 26px dengan halo 52px. Titik ini harus urut maju dari kiri ke kanan: slide 1 paling kiri, slide 9 paling kanan, jaraknya rata, dan halo tetap di dalam margin 100px (pusat titik x = 126 + (n−1)×103.5).
  - Nomor halaman "01 / 09" di kotak putih kiri bawah (x=100), dan pil kuning "Geser untuk lanjut →" di kanan bawah (`right:100px`).
- **Foto**: berbingkai kuning 5px, radius 30px. **Tanpa tag "Foto dibuat dengan AI."** (user menghapusnya).
- **Fit check**: jumlahkan tinggi konten sebelum kirim. Konten harus selesai di atas y≈1190 dan tidak boleh tumpang tindih.

## 4. Aset
- **Logo**: folder Drive "Aset Brand DJ" (`1t66LN0Xe0n9YNwnRF_6u1iZy-F4CK1Ey`). Nama filenya tertukar: logo DJ yang benar (ikon oranye, tulisan putih "DOSEN JUALAN") ada di `Logo_DJ_Orange.png`, sedangkan `Logo_DJ_Putih.png` berisi logo Kampus Dosen Jualan. Lewat browser, ambil via `https://drive.google.com/thumbnail?id=<ID>&sz=w2000`, simpan ke Downloads, stage, crop ke area transparan, lalu upload sebagai asset kanvas.
- **Foto (Google Flow, Nano Banana)**: generate lewat browser. Slide 1 pakai rasio 3:4 (cukup untuk bingkai cover), slide 6 dan 8 pakai 16:9. Gunakan orang Indonesia, gaya editorial realistis, tanpa teks atau logo.
  - **Semua perempuan wajib berhijab/kerudung yang menutup rambut**, termasuk anak atau remaja, dan **baju berlengan panjang yang menutup seluruh lengan sampai pergelangan**. Tulis keduanya eksplisit di prompt dan cek hasilnya sebelum dipakai, termasuk orang di latar belakang. Lebih aman minta "no other people in the background".
  - **Produknya harus akurat**: deskripsikan bentuk, ukuran, warna, dan tekstur produk secara detail di prompt (mis. bakpia pathok: bulat pipih ±5 cm, kulit putih krem halus, bintik cokelat tipis, isi kacang hijau). Tambahkan "not puffy, not bun, not cookie" kalau AI cenderung salah. Produk harus terlihat segar dan mulus, tidak kering atau retak.
  - Kemasan pakai yang lazim di lapangan (mis. box kardus putih polos diikat tali rafia), bukan bungkus kado. Layar HP jangan terlihat (minta "only the plain back of the phone is visible").
  - Foto cover "orang makan produk": wajah menghadap kamera dan tersenyum, produk benar-benar digigit (pinggirnya di antara gigi), tapi bagian yang terlihat tetap utuh. Jangan terlalu close up; bingkai dari kepala sampai dada, tangan satunya pegang kemasan produk.
  - Revisi kecil (hapus gigitan, ganti lengan baju, haluskan produk) pakai kolom edit "Apa yang ingin Anda ubah?" di Flow, dengan kalimat "keep everything else exactly the same".
  - **Unduh** lewat menu ⋮ → Download media → 1K di tampilan gambar Flow. Unduhan lewat JavaScript (anchor/blob) sering tertahan di panel browser. Kalau file belum masuk Downloads setelah ±20 detik, minta user mengunduh manual dengan langkah yang sama, lalu stage file terbaru dari Downloads.
- **Kartu komentar slide 2**: buat di HTML (mode terang Instagram) supaya teksnya persis. Isinya username dan teks komentar asli saja, **tanpa foto profil, tanpa keterangan waktu (mis. "210w"), dan tanpa balasan @dosenjualan**.
- Sebelum mengunduh file ke komputer user, minta izin dulu kalau belum diberikan di sesi itu.

## 5. Caption
- Ditulis ulang secara natural, jangan menyalin teks slide.
- **Tag akun yang berkomentar** (@username) di pembuka dan di ucapan terima kasih.
- Pembuka tanpa kata maaf, sekalipun komentarnya sudah lama. Contoh pola: "Request dari @username di kolom komentar: bisnis …. Yuk, kita bedah bareng."
- Maksimal 5 hashtag termasuk #dosenjualan, dan salah satunya spesifik untuk bisnis yang diulas. Jangan ada "#" di luar baris hashtag.
- Tutup dengan ajakan komentar jenis usaha + kota, plus ajakan simpan postingan.

## 6. Deliverable
1. Dokumen konsep (Docs) berisi ringkasan dari planner, arah visual, isi per slide, caption, dan checklist produksi.
2. Kanvas Design 9 artboard.
3. Kalau user sudah mengedit kanvas, revisi berikutnya hanya mengganti bagian yang diminta (edit per file), jangan menulis ulang seluruh slide.