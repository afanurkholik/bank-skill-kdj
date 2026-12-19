---
name: "carousel-teks-kdj"
description: "Buat carousel teks @kampusdosenjualan (KDJ) berlatar terang gaya DJ (sebab-akibat, daftar poin) dari content planner, di kanvas Design 1080×1350."
---

# Carousel Teks KDJ (latar terang, gaya DJ)

Dipakai untuk carousel @kampusdosenjualan yang isinya **teks saja** (sebab-akibat, mitos-fakta, daftar poin), bukan foto. Gayanya mengikuti carousel @dosenjualan 01/12/2026 (instagram.com/p/DgZvlHlo7un), dengan aturan KDJ di bawah.

## 1. Ambil isi dari content planner
- Spreadsheet: **KAMPUS DOSEN JUALAN - CONTENT CALENDAR & PLANNER**
  https://docs.google.com/spreadsheets/d/1ct4Oh_sRmxiKxGDDCEuG4gELarlYgH59NaIMtFaZoBQ/edit?gid=488911542 (tab CONTENT LIST - IG)
- Buka lewat browser, lalu ambil CSV dengan JavaScript di halaman:
  `fetch('https://docs.google.com/spreadsheets/d/1ct4Oh_sRmxiKxGDDCEuG4gELarlYgH59NaIMtFaZoBQ/export?format=csv&gid=488911542')` dan potong teks antara tanggal yang diminta (format `dd/mm/yy`) dan tanggal berikutnya.
- Kolom: Tanggal, Status, No, Jenis Content, Format, Judul, Deskripsi/Skripting, Referensi, Link Post.
- Pakai teks dari kolom Deskripsi **apa adanya**. Jangan ditulis ulang kecuali diminta.

## 2. Logo
- Latar terang → pakai `logo1.png` (logo KDJ berwarna, horizontal) dari folder Drive `1uYM2qaiwXtryL0DC8nVg1yCZjxinFkzY`, ID file `19h9GGR8w20fV2hCl0ErkaDMI21V9465O`. Jangan pakai `logo putih kdj.png`.
- Cara ambil tanpa konektor Drive: buka folder di browser, `fetch('https://drive.google.com/thumbnail?id=19h9GGR8w20fV2hCl0ErkaDMI21V9465O&sz=w600',{credentials:'include'})`, gambar ke canvas lebar ~660px di atas latar putih, lalu screenshot dengan aksi zoom (hasil PNG tersimpan di /tmp/claude-tool-results). Ubah putih jadi transparan dan crop dengan PIL, lalu upload sebagai aset kanvas.
- Kalau sudah ada di kanvas sebelumnya, pakai ulang aset yang sama.

## 3. Spesifikasi desain (tiap slide 1080×1350)
- **Latar:** gradasi krem seperti referensi DJ:
  `background-color:#F6F2EA; background-image: linear-gradient(rgba(26,26,26,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(26,26,26,0.05) 1px, transparent 1px), radial-gradient(ellipse 75% 45% at 100% 0%, rgba(221,230,221,0.65), rgba(221,230,221,0) 100%), linear-gradient(172deg, #FCFBF6 0%, #F7F4EC 40%, #F1ECE1 70%, #E9E2D3 100%); background-size:60px 60px,60px 60px,100% 100%,100% 100%`
- **Margin:** padding 90px di semua sisi.
- **Font:** Montserrat (Google Fonts, wght 500;700). Ketebalan diturunkan satu tingkat dari referensi DJ: ExtraBold → **Bold (700)**, Bold → **Medium (500)**, Medium tetap Medium.
- **Header:** logo KDJ kiri atas (tinggi 72px). Kanan atas: "#Digital Marketing / Talent Solution" (2 baris, rata kanan, Montserrat 500, 22px, navy #162542).
- **Isi:** di tengah vertikal.
  - Sebab: Montserrat 700, 64px, line-height 1.22, navy #162542
  - Akibat: Montserrat 700, **ukuran sama** 64px, teal #22596B
  - **Tanpa garis pemisah**. Diberi jarak 88px antara sebab dan akibat
  - **Tanpa nomor slide** (tidak ada "01/05" di atas maupun di bawah)
- **Bawah kanan:** ikon panah (bukan teks "Geser untuk lanjut"), berupa lingkaran kuning #FDD203 96px dengan panah SVG navy, aria-label "Geser untuk lanjut".
- **Slide terakhir (CTA):** pertanyaan pancingan (64px Bold), ajakan simpan (40px Medium, teal), dan pil kuning "Info kelas di link bio →" (Medium 28px) menggantikan ikon panah. Tanpa harga atau batch kecuali ada data resmi.
- Warna teks tetap navy/teal KDJ, kecuali user minta ikut warna DJ (hitam #1A1A1A dan biru #00578D).

## 4. Membangun di kanvas Design
- Satu artboard per slide (`project/Slide-01.dc.html` dst.), berjajar dengan jarak 80px, ditambah catatan judul kanvas berisi tanggal dan topik.
- Cara paling cepat: buat semua file dari satu script Python berisi template di atas dan daftar (sebab, akibat), lalu publish.
- Sebelum merevisi, baca dulu file di kanvas dan bandingkan dengan versi terakhir, supaya editan manual user tidak tertimpa.
- Cek kecukupan ruang: Montserrat Bold 64px muat sekitar 22 karakter per baris di lebar 900px.

## 5. Caption
Ikuti aturan caption di skill kdj-dj-carousel:
- Ditulis natural, tidak menyalin teks slide
- Maksimal 5 hashtag termasuk #kampusdosenjualan
- Tidak ada "#" di luar bagian hashtag

## 6. Hasil yang diserahkan
Link kanvas, ringkasan singkat desain, draft caption, dan tawaran revisi (misalnya label "Sebab"/"Akibat" atau warna ikut DJ).