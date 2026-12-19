---
name: "analisis-performa"
description: "Audit performa akun Instagram (KDJ/DJ atau klien): kumpulkan data postingan lewat browser, analisis, lalu buat deck Slides audit + rencana konten dan Excel data pendamping."
---

# Analisis performa akun Instagram

Tujuan: analisis performa akun & konten + rencana ke depan. Dokumen langkah kerja asesi/KP (kalau dilampirkan) hanya acuan struktur — JANGAN pakai framing asesi/KP di output.

Output default:
1. Deck dari artifact type **Slides** (±28 slide, bahasa Indonesia).
2. File Excel data pendamping (skill xlsx).

## 1. Kumpulkan data (built-in browser, sesi IG user sudah login)

**Jangan** panggil API Instagram langsung via fetch (ditolak). Ambil dari tampilan halaman.

### a. Profil
Username, nama, kategori, followers (angka persis ada di elemen "pengikut"), following, jumlah kiriman, bio lengkap (klik "selengkapnya"), link bio (klik tombol link → dialog), highlight (nama), postingan tersemat, foto profil. Screenshot profil; samarkan baris "Diikuti oleh <username>" sebelum dipakai di deck.

### b. Grid lengkap (sebanyak mungkin, idealnya seluruh riwayat)
- **Set viewport 1280×900** (`resize_window`) lalu reload. Di lebar <768 IG pakai layout mobile → tidak ada overlay hover.
- Angka likes/komentar muncul di overlay saat hover: dispatch `pointerover/mouseover/...` ke `img` di dalam `a[href^="/<akun>/p/"]` / `/reel/`, baca `li` di dalam link. Bedakan ikon lewat `getComputedStyle(li.lastElementChild).backgroundPosition`: **-340px = likes, -382px = komentar**.
- Grid tervirtualisasi (±40 link di DOM) → simpan ke `window.__kdj[code]` sambil scroll (`scrollBy(0, innerHeight*0.9)`).
- Jalankan sebagai **loop latar belakang** (fire-and-forget async IIFE) + polling dengan panggilan pendek; tiap panggilan javascript_tool harus < 45 detik. Simpan cadangan ke `localStorage` tiap ±10 iterasi.
- Tab harus **di depan** (tab belakang = timer ditahan). Kalau loading macet: scroll naik 2000px, turun lagi, tunggu 3 detik.
- Catat juga `alt` gambar (untuk Reels berisi caption penuh), label `Carousel`/`Klip`/`Ikon postingan yang disematkan`.

### c. Tanggal dari shortcode (tanpa buka postingan)
```python
ALPH='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
n=0
for c in code[:11]: n=n*64+ALPH.index(c)
ms=(n>>23)+1314220021721  # epoch ms UTC → konversi ke WIB
```

### d. Modal pass 12 bulan terakhir
Untuk tiap postingan di jendela 12 bulan: klik link → tunggu `div[role=dialog]` berisi `time` → klik "Lihat balasan" → simpan `innerText` (≤9000 char), semua `time[datetime]`, href author → `history.back()`. Kalau melambat (halaman berat), simpan ke localStorage, reload profil, lanjutkan.
Parse: baris likes (`N suka` / `Disukai oleh X dan N lainnya` / `...dan lainnya` = disembunyikan), caption (antara baris akun dan baris waktu relatif), komentar (username di daftar author), balasan admin (komentar oleh akun itu sendiri), jam = `times[-1]`.

### e. Tab Reels (`/<akun>/reels/`)
Menampilkan **tayangan** tiap Reels + hover likes/komentar. Banyak Reels bisa **tidak tampil di grid** (cek dan hitung). Buka Reels dengan tayangan tertinggi untuk cek pemilik & caption-nya.

### f. Spreadsheet Insights internal (kalau ada)
Buka versi teks: `https://docs.google.com/spreadsheets/d/<ID>/gviz/tq?tqx=out:html&gid=<GID>`, ambil `tr/td` via JS. Abaikan baris ringkasan mingguan (tanggal kosong). Judul di sheet = teks di gambar, bukan caption → jangan andalkan pencocokan per postingan; analisis per format & level akun.

### g. Memindahkan data ke workspace
Output tool > ±50 KB otomatis tersimpan ke file (`/tmp/claude-tool-results/...`). Kalau kecil, tambahkan padding (`pad:'x'.repeat(70000)`) supaya tersimpan. Baca dengan `json.JSONDecoder().raw_decode(d[0]['text'])`. **Jangan pernah menyalin data manual.**

## 2. Jebakan data
- Tidak ada overlay sama sekali = likes disembunyikan.
- Overlay hanya komentar: di video lama (2020–2023) = overlay menampilkan tayangan (likes tidak tercatat); di postingan baru = 0 likes.
- Komentar: ambil nilai tertinggi antara overlay grid dan modal.
- Postingan yang diunggah hari pengamatan jangan dimasukkan ke least performing.
- **Tanya user** bila ada lonjakan komentar/interaksi yang tidak wajar (mis. peserta kelas diminta komentar) — itu bukan bukti organik.
- Pengikut historis tidak tersedia → tren jangka panjang pakai median likes per tahun, bukan rasio.

## 3. Analisis (pandas)
- Tren tahunan seluruh riwayat: jumlah postingan, median likes (yang tercatat).
- 12 bulan: produksi per bulan per format (grid + tab Reels), engagement tampak = (likes+komentar)/followers×100.
- Jenis isi: klasifikasi **manual** dari caption (kata kunci hanya draf): Promosi, Edukasi, Testimoni, Kegiatan, Tren & hiburan, Interaksi, Lainnya. Hitung jumlah & median interaksi per jenis.
- Top 3 & least 3 (+ kesamaannya), grafik batang perbandingan.
- 5 cek: CTA caption, hashtag (rata-rata, tanpa hashtag, tag terbanyak), jam/hari posting, balasan admin, UGC.
- Insights: median tayangan/jangkauan/share/save per format, funnel tayangan→jangkauan→interaksi→kunjungan profil→pengikut, tren 7 hari (kunjungan profil, klik bio, pengikut bersih) tiap Senin.
- Rumuskan satu masalah utama + insight ("Penonton ternyata…, terbukti dari…, jadi yang mereka butuhkan…").

## 4. Deck (Slides type)
Buat dari type Slides setelah data siap. Font Space Grotesk + Inter, palet oranye KDJ (#E2621B / teks #A8470E) + navy #18202F + kertas #F5F2EC. Grafik dibuat dari div (bar horizontal/kolom), bukan gambar.
Urutan: sampul · ringkasan · data & metode · Bagian 1 (brand, persona 3 tipe, profil + screenshot, alasan + nama campaign) · Bagian 2 (5 tujuan SMART, tabel KPI angka awal→target→cara ukur, tools yang benar-benar dipakai) · Bagian 3 (tren tahunan, produksi bulanan, temuan tab Reels, jenis isi, Insights per format + funnel, tren akun mingguan, tabel 12 postingan terbaru, top, least, 5 cek, kesimpulan masalah) · Bagian 4 (insight, 5 pillar total 100% + porsi sekarang + alasan, kalender 7 hari dengan ★ 2 prioritas, rationale, perbaikan profil, perbaikan kebiasaan konten, rencana 30 hari) · penutup.
- Hitung ruang vertikal (824px) sebelum kirim; teks ≥24px; judul sebaiknya 1 baris.
- Placeholder `[...]` untuk nama/program yang tidak ada di data. Jangan mengarang angka.
- Cek tampilan semua slide dengan skill artifact-emulator (klik `role=option >> nth=N`).

## 5. Excel pendamping
Sheet: Ringkasan (formula), Audit 12 Bulan (ER pakai formula ke sel followers), Rekap Jenis Isi (COUNTIF/AVERAGEIFS), Reels, Grid Lengkap (kolom Status likes: Terlihat / Disembunyikan / Tidak tercatat), Tren Tahunan, Insights Internal. Font Arial, jalankan recalc, cocokkan angka dengan deck.

## 6. Penutup
Kirim Excel dengan SendUserFile. Ringkas temuan utama, sebut hal yang perlu dicek user (placeholder, highlight yang tidak dibuka, Reels di luar grid). Kembalikan viewport browser ke desktop.