---
name: "design-berita-viral"
description: "Bikin carousel berita viral untuk IG @kampusdosenjualan (KDJ) dengan gaya majalah/koran: cover foto full + capture berita, slide putih bergaya editorial, fakta terverifikasi."
---

# Design Berita Viral (KDJ)

Dipakai saat Afa minta konten **berita viral / news** untuk @kampusdosenjualan (misalnya slot "News – Bahas berita viral" di content plan KDJ). Tujuannya: pembaca merasa sedang membaca **koran atau majalah**, kesannya lebih mendalam dan beda dari carousel KDJ biasa (yang navy + Oswald). Patokan desain: canvas "Carousel KDJ – Berita PHK" (4 Des 2026).

## 1. Riset dan cek fakta dulu (wajib)

1. Baca baris tanggal di content plan KDJ (Google Sheet) untuk topik dan referensi.
2. **Cek setiap referensi sebelum dipakai.** Contoh kasus nyata: referensi "Transhome" dan "pabrik permen" ternyata berita kebakaran dengan korban jiwa, bukan PHK. Kalau referensi tidak cocok dengan topik, beri tahu Afa dan cari berita lain yang benar-benar relevan.
3. Cari berita terbaru (minggu ini) + data resmi (misalnya Satu Data Kemnaker, BPS). Utamakan media kredibel (detik, Kompas, Bisnis.com, Katadata/Databoks, CNBC, Antara).
4. Kalau ada bantahan atau klarifikasi resmi (misalnya "bukan PHK massal, tapi kontrak vendor selesai"), tulis berimbang di slide.
5. Semua angka harus bisa dicek. Tulis sumber dan tanggal di slide (keterangan miring di bawah daftar poin).
6. Topik sensitif (bencana, korban jiwa) jangan dijadikan bahan motivasi jualan.

## 2. Struktur carousel (6 slide, 1080×1350)

| Slide | Rubrik (kicker) | Isi |
|---|---|---|
| 1 | LAPORAN KHUSUS · [BULAN TAHUN] | Cover: angka/fakta paling mengejutkan + pertanyaan ke pembaca |
| 2 | DATA | 3 angka utama + sumber |
| 3 | BERITA | Berita viral minggu ini + **capture berita sebagai bukti** |
| 4 | PELAJARAN | Pelajaran untuk pembaca + foto corporate |
| 5 | LANGKAH | 3 langkah konkret yang bisa dimulai |
| 6 | PENUTUP | CTA KDJ (info kelas di link bio / ketik KELAS) |

Arah pesan: dari berita ke motivasi belajar skill/penghasilan mandiri, tanpa menakut-nakuti berlebihan. Jangan bocorkan materi kurikulum kelas KDJ.

## 3. Cover (slide 1)

- **Foto full-bleed** 1080×1350 (`object-fit: cover`). Sumber: **Pinterest** (bukan Google Flow), sesuai tema, misalnya antrean pelamar kerja atau bursa kerja. Pilih resolusi asli terbesar (`i.pinimg.com/originals/...`), minimal ±1000 px sisi pendek, orientasi portrait lebih baik.
- Gradasi gelap di atas (`rgba(12,22,42,0.65)` → transparan, tinggi ±260px) supaya logo **putih** KDJ terbaca di kiri atas; "#Digital Marketing / Talent Solution" putih di kanan atas.
- **Capture berita** (headline + penulis + tanggal) dalam kartu putih, padding 14px, radius 14px, `transform: rotate(-3deg)`, shadow besar, di kanan tengah (±600px lebar, top ±300px).
- Gradasi putih dari bawah: tinggi ±820px, `transparent 0% → rgba(255,255,255,.88) 32% → #FFF 48%`.
- Blok teks bawah (left/right 75px, mulai ±812px): kicker → headline Montserrat 800 ±66px navy → subjudul Open Sans 26px.
- Kredit kecil: "Foto: Pinterest · Capture: [media]".
- Footer: kotak nomor 01/06 navy + pil kuning "Geser untuk lanjut →".

## 4. Slide isi (2–6): gaya editorial

- **Latar gradasi putih**: `linear-gradient(180deg, #FFFFFF 0%, #FFFFFF 55%, #EDF2F8 100%)`.
- **Kop majalah**: logo KDJ berwarna kiri atas (top 66, lebar 220), teks kanan atas navy. Di bawahnya garis ganda navy (3px di top 160 + 1px di top 167, left/right 75px), lalu baris kecil "KDJ INSIGHT" (kiri) dan "EDISI [BULAN] [TAHUN]" (kanan), Montserrat 18px, letter-spacing 3px.
- **Kicker rubrik**: balok kuning 44×8px + teks caps Montserrat 700 20px letter-spacing 3px.
- **Headline**: Montserrat 800, ±58–62px, sentence case, line-height 1.14, navy. Font headline semua slide sama dengan cover.
- **Body**: Open Sans 500, 26–27px, #3F4B5E, line-height 1.5.
- **Daftar poin**: nomor besar "01/02/03" Montserrat 800 ±46px, judul Montserrat 700 ±29px, deskripsi Open Sans 24px, dipisah garis tipis `1px #C9D3E0`. Tanpa kotak abu-abu tebal.
- **Sumber**: garis navy 2px di atasnya, Open Sans italic 20px.
- **Slide 3 (bukti)**: dua kolom. Kiri capture berita (lebar ±330px, border navy 4px, radius 18px, sedikit miring -1.5deg, label "Capture: [media]"), kanan daftar 3 poin fakta.
- **Slide 4**: foto corporate (Google Flow) radius 18px + keterangan miring "Ilustrasi foto AI" di bawahnya.
- Konten slide di container flex (top 244, bottom 160, gap 26) supaya jarak rapi dan tidak tumpang tindih.
- Footer: garis navy 2px di top 1222 + titik kuning progres, nomor halaman navy, pil kuning.

## 5. Highlight

Kata kunci di headline dan nomor poin diberi **kotak kuning penuh**, bukan stabilo setengah huruf (Afa tidak suka yang setengah):

```css
background: #FDD203; color: #162542; padding: 2px 14px 4px; border-radius: 8px;
-webkit-box-decoration-break: clone; box-decoration-break: clone;
```

## 6. Warna & font

- Navy #162542, teks body #3F4B5E, kuning #FDD203. Oranye hanya di logo.
- Font: Montserrat (headline, label) + Open Sans (body). Load: `Montserrat:wght@600;700;800` dan `Open+Sans:ital,wght@0,400;0,500;0,600;1,500`.

## 7. Cara ambil aset

- **Capture berita**: buka artikel di browser dengan viewport mobile (375×812), sembunyikan iklan, scroll ke `h1`, screenshot, lalu crop bagian kategori + headline + penulis + tanggal. Kembalikan viewport ke desktop setelahnya.
- **Foto Pinterest**: tanpa login hanya pencarian pertama yang tampil; ambil URL `pinimg`, cek ukuran `originals`, lalu `fetch` → base64 → simpan → upload sebagai aset.
- **Foto Google Flow** (slide isi): gaya corporate/realistis orang Indonesia, rasio 16:9 untuk foto dalam bingkai. Ambil versi resolusi penuh dari halaman detail gambar.
- Logo berwarna dari folder Drive logo KDJ (`logo1.png`), logo putih untuk cover.

## 8. Batasan

- Jangan pakai foto anak di bawah 18 tahun, walaupun figur publik.
- Foto orang asli dengan wajah jelas di konteks negatif (misalnya PHK) bisa disalahpahami. Ingatkan Afa, dan sebutkan bahwa hak cipta foto Pinterest belum jelas.
- Tandai foto AI dengan label "Ilustrasi foto AI".

## 9. Caption

- **Pendek**: 3 bagian saja: hook (1 kalimat), insight (1–2 kalimat), pertanyaan ke pembaca.
- Suara "kami", tidak menyalin teks slide, tidak membocorkan isi.
- Tepat 5 hashtag di baris terakhir, termasuk #KampusDosenJualan. Tanpa tanda # di badan caption.

## 10. Sebelum diserahkan

- Semua angka ada sumbernya; referensi sheet sudah dicek kecocokannya.
- Teks tidak tumpang tindih, tidak ada ruang kosong besar.
- Sebutkan hal yang perlu di-ACC Pak Suryadin (klaim kelas, CTA, foto orang asli/hak cipta).