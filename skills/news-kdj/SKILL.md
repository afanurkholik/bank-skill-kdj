---
name: "news-kdj"
description: "Buat konsep dan desain carousel News (berita viral) 6 slide untuk @kampusdosenjualan (KDJ) dari content planner: riset browser, angka video, foto cover, kanvas Design, caption."
---

# Carousel News KDJ (berita viral)

Dipakai saat Wafa minta "konsep konten KDJ untuk <tanggal>" yang jenisnya **News** di planner, atau minta "konten berita seperti desain sebelumnya". Hasil akhir: (1) dokumen konsep di Project, (2) kanvas Design 6 slide 1080×1350, (3) caption siap paste.

Acuan desain: kanvas "Carousel KDJ 10-12-2026 – Berita Viral Fahry Jago Bahasa Inggris" (slug `988fefff-594d-41d9-bb4e-97f137c264bd`) dan post PHK 04/12 (https://www.instagram.com/p/DghQe7LocdW/).

## 1. Ambil jadwal dari content planner

- Spreadsheet "KAMPUS DOSEN JUALAN - CONTENT CALENDAR & PLANNER", id `1ct4Oh_sRmxiKxGDDCEuG4gELarlYgH59NaIMtFaZoBQ`, tab CONTENT LIST - IG (gid `488911542`).
- Pakai konektor Google Sheets kalau ada. Kalau tidak, buka di built-in browser lalu ambil CSV lewat JavaScript di tab itu:
  `await (await fetch('https://docs.google.com/spreadsheets/d/1ct4Oh_sRmxiKxGDDCEuG4gELarlYgH59NaIMtFaZoBQ/gviz/tq?tqx=out:csv&gid=488911542&range=A1:Z40')).text()`
- Kolom: BULAN, Tanggal, Status, NO, JENIS CONTENT, FORMAT, JUDUL / HEADLINE, DESKRIPSI / SKRIPTING, Referensi, Link Post.
- Ambil baris tanggal yang diminta: judul, deskripsi (biasanya berisi "Translasi Strategi Bisnis & Karier"), dan semua link referensi.

## 2. Riset pakai browser secara maksimal

- Buka setiap link referensi. Untuk artikel berita pakai WebFetch, lalu WebSearch untuk 2–4 media lain supaya fakta tercek silang (nama, umur, tanggal, kutipan, apa yang sudah pasti dan yang belum).
- Ambil angka video langsung dari halamannya (catat tanggal cek):
  - TikTok (link vt.tiktok.com dibuka di browser), lalu JavaScript:
    `const it=JSON.parse(document.getElementById('__UNIVERSAL_DATA_FOR_REHYDRATION__').textContent).__DEFAULT_SCOPE__['webapp.video-detail'].itemInfo.itemStruct; JSON.stringify({author:it.author.uniqueId, desc:it.desc, stats:it.stats, create:new Date(it.createTime*1000).toISOString()})`
  - YouTube: `const d=ytInitialPlayerResponse.videoDetails, m=ytInitialPlayerResponse.microformat.playerMicroformatRenderer; JSON.stringify({title:d.title, author:d.author, views:d.viewCount, publish:m.publishDate})`
- Ejaan nama kreator ikuti nama kanalnya (contoh: "Brent Timm", bukan "Brent Tim").
- Screenshot judul berita untuk slide 03: di built-in browser, scroll ke `<h1>`, pakai action `zoom` pada area logo media + judul + penulis + tanggal (jangan ikut foto artikel), gabungkan dengan Pillow, simpan PNG.
- Jangan pakai angka atau klaim yang tidak ada di sumber. Hal yang baru "peluang" (misalnya beasiswa) jangan ditulis seolah pasti.

## 3. Dokumen konsep di Project

Tulis ke Project dengan `project_write` di `konsep/YYYY-MM-DD Carousel KDJ - <judul pendek>.md`. Isinya:
1. Tabel jadwal dari planner (Akun, Tanggal + status, Jenis konten, Format, Judul di planner, Tujuan) + **Ide utama** satu kalimat.
2. Berita dan data: ringkasan fakta dengan link sumber, tabel angka video (video, tanggal unggah, tayangan, like) + tanggal cek.
3. Teks per slide 01–06 (label, judul dengan [highlight], sub-judul/deskripsi, poin, sumber, visual).
4. Caption.
5. Catatan: foto, fakta yang belum pasti, cek ulang angka sebelum posting, aturan story.

## 4. Struktur 6 slide

| Slide | Label | Isi |
| --- | --- | --- |
| 01 Cover | BERITA VIRAL · <BULAN TAHUN> | Foto atas, judul 3 baris dengan baris terakhir highlight, deskripsi 2 baris, kredit foto |
| 02 Data | DATA | Judul + deskripsi, kartu navy angka total (contoh "±1,18 jt"), 3 poin angka bernomor, baris sumber + tanggal cek |
| 03 Berita | BERITA | Judul "Viral: …", deskripsi 1 baris, kartu screenshot judul berita (miring −1,2°), 3 poin fakta, sumber |
| 04 Pelajaran | PELAJARAN | Judul pelajaran, deskripsi, kartu kutipan navy (kutipan tokoh, kuning di baris kedua), paragraf penutup |
| 05 Langkah | LANGKAH | Judul "Mulai dari …", deskripsi, 3 langkah bernomor, catatan miring |
| 06 Penutup | PENUTUP | Judul CTA, "Di Kampus Dosen Jualan…", 3 poin 20% teori / 40% praktik / 40% implementasi, kotak navy ajakan, pil "Info kelas di link bio →" |

Opsi headline cover: tawarkan 4–6 opsi dengan pola kontras ("Tinggal di Tepi Rel, Fasih [Bahasa Inggris.]"), momentum ("Satu Obrolan, Sampai ke [Gubernur.]"), atau kutipan. Rekomendasikan yang faktual dan memancing penasaran.

## 5. Kanvas Design: aturan visual

- Buat kanvas dari tipe Design (`create_from_type`), judul `Carousel KDJ DD-MM-YYYY – <judul>`. 6 artboard 1080×1350: `Main.dc.html`, `Slide2-Data.dc.html`, `Slide3-Berita.dc.html`, `Slide4-Pelajaran.dc.html`, `Slide5-Langkah.dc.html`, `Slide6-Penutup.dc.html`, berjajar x = 0, 1160, 2320, 3480, 4640, 5800.
- Logo: salin dengan `copy_asset` dari kanvas acuan (`from` = `988fefff-594d-41d9-bb4e-97f137c264bd`): `4d1044a2e2761f2cccd425acbb633e25` (logo putih untuk cover, dengan drop-shadow) dan `1919e46457dd387eed7b0d0b03549efd` (logo navy untuk slide 2–6).
- Font: Montserrat 600/700/800 (judul, label, angka) + Open Sans 400/500/600 italic 500 (teks), lewat Google Fonts `css2` di `<helmet>`.
- Warna: navy `#162542`, kuning `#FDD203`, garis `#C9D3E0`, teks terang di atas navy `#DCE3EE`. Highlight: class `.hl{background:#FDD203;color:#162542;padding:2px 14px 4px;border-radius:8px;box-decoration-break:clone}` (cover: padding 2px 18px 6px, radius 10px).
- **Margin samping 100px** di semua slide: semua elemen `left: 100px` / `right: 100px`, lebar konten 880px (logo, tagline "#Digital Marketing / Talent Solution", garis header ganda di top 160/167, blok isi, garis progres, footer).
- Header slide 2–6: logo navy 220px di (100, 66), tagline kanan 22px Montserrat 800, garis 3px di top 160 + 1px di top 167. Blok isi: top 236–244, bottom 150–160, flex column gap 18–28px.
- Footer: garis 2px di top 1222, titik kuning 18px di atas garis sesuai nomor slide (left = 91 + (n−1) × 176: slide 2 = 267, 3 = 443, 4 = 619, 5 = 795, 6 = 971), kotak nomor navy "0n/06" kiri dan pil kuning "Geser untuk lanjut →" kanan di top 1250 (cover: top 1244, tanpa garis).
- Cover: foto `position:absolute; top:0; width:1080px; height:1000px; object-fit:cover`, gradasi navy atas (0→320px, alpha .88→0) dan gradasi putih bawah (tinggi 820px, 0→.88 di 32%→putih di 48%). Blok teks mulai top ±680. Judul h1 Montserrat 800 ±80px (cek tiap baris muat di 880px; pecah dengan `<br>`), letter-spacing −1px.
- Judul slide 2–6: h2 Montserrat 800 54–60px, line-height 1.14–1.16, highlight di frasa kunci.
- Teks pendukung (aturan Wafa, semua hitam pekat `#000000`):
  - Deskripsi di bawah judul (`<p>`): 28px, weight 500, line-height 1.45–1.5.
  - Keterangan poin bernomor: 24–25px, weight 500.
  - Baris sumber: 21px italic weight 600, garis atas 2px navy.
  - Kredit foto cover: 20px italic weight 500.
  - Teks di atas latar navy tetap terang (`#DCE3EE` / putih).
- Poin bernomor: nomor highlight Montserrat 800 44–46px, judul poin Montserrat 700 29px, garis `#C9D3E0` di antara poin.
- Setelah semua slide terkirim, lakukan cek muat: hitung tinggi tiap blok (baris × line-height + gap) terhadap ruang 236→1200; slide Berita paling mepet, jadi pendekkan deskripsinya ke 1 baris bila perlu. Jangan kecilkan teks pendukung di bawah ukuran di atas.

## 6. Foto cover

- Jangan unduh foto tokoh publik atau anak dari internet sendiri. Minta Wafa menyimpan screenshot ke `C:\Users\windows\Downloads`, lalu minta akses folder itu, filter file yang diubah hari ini, stage, dan buat contact sheet untuk memilih frame paling relevan (subjek + konteks berita, misalnya kereta di belakang untuk cerita "tepi rel").
- Crop ke rasio 1080:1000 (±1,08:1), buang bar hitam dan watermark aplikasi ("SUB" dll.).
- Naikkan resolusi 4× dengan AI: `pip install --break-system-packages "opencv-contrib-python-headless<5"`, model `https://raw.githubusercontent.com/Saafke/EDSR_Tensorflow/master/models/EDSR_x4.pb`, denoise ringan (`fastNlMeansDenoisingColored` 2–3) → `dnn_superres` EDSR ×4 → unsharp ringan (addWeighted 1.3/−0.3). Proses ±5 menit di CPU: jalankan di background dan tunggu selesai. Bandingkan potongan wajah sebelum/sesudah sebelum dipasang.
- Upload dengan `upload_asset`, ganti `src` foto cover, dan isi kredit "Foto: <platform> <kreator>".
- Subjek di bawah umur: sebut "remaja", jangan tonjolkan kemiskinan, dan sarankan minta izin keluarga.
- Perempuan di foto harus berhijab.

## 7. Caption

Pola (kalimat pembuka sama dengan headline cover):
```
<Headline cover dalam 1 kalimat>. <fakta utama singkat>.

<2–3 kalimat kronologi singkat + kutipan kunci>.

Yang bisa kita ambil: <pelajaran untuk skill/karier/usaha, 2 kalimat>.

<Pertanyaan ke audiens>? Tulis di komentar 👇

📸 <sumber foto>

#KampusDosenJualan #beritaviral #<2–3 tagar topik> #digitalmarketing
```
- Konten yang terinspirasi kreator lain diberi kredit "ib: @akun", dan caption tidak boleh terlalu mirip caption referensinya.
- Simpan caption juga di dokumen konsep.

## 8. Catatan akhir untuk tim

- Cek ulang angka tayangan sebelum posting.
- Jangan langsung share post ke story setelah diunggah.
- Laporkan ke Wafa: link kanvas, ringkasan per slide dalam satu baris, dan hal yang perlu dicek (foto, fakta belum pasti, angka).