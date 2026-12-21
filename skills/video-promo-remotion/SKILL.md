---
name: video-promo-remotion
description: Bikin video promo produk vertikal (Reels/TikTok 9:16, 10-30 detik) pakai Remotion dari foto produk + naskah Hook-Isi-Ajakan. Pakai saat user minta video promo produk, motion graphic jualan, atau menyebut Remotion.
---

# Video promo produk dengan Remotion

Remotion = framework React untuk membuat video lewat kode. Claude menulis kodenya, lalu me-render jadi MP4. Hasilnya rapi, konsisten, dan bisa diulang untuk banyak produk.

## 1. Tanya dulu (maksimal 1 pesan)

Kalau belum ada, minta:
- Foto produk (minimal 1, idealnya 2: foto asli + versi suasana/lifestyle)
- Nama produk, harga, 3 keunggulan singkat, ajakan (contoh: "Chat WA di bio")
- Hook 1 kalimat. Kalau user tidak punya, tawarkan 3 pilihan hook dengan 4 jenis: Curiosity, Contrarian, Authority, Urgency.

Jangan mengarang klaim (hasil panen, manfaat kesehatan, testimoni). Pakai yang user berikan saja.

## 2. Struktur video default (15 detik, 30 fps, 1080x1920)

| Bagian | Durasi | Isi |
|---|---|---|
| Hook | 0-4 detik | Foto produk + teks hook besar, muncul dengan animasi pop |
| Isi | 4-11 detik | Foto lifestyle + 3 kartu keunggulan bergantian |
| Ajakan | 11-15 detik | Latar gradasi navy, harga, tombol ajakan berdenyut |

Template siap pakai ada di folder `template/` (Root.tsx, Promo.tsx, index.ts, package.json). Salin, ganti teks dan foto, lalu render.

## 3. Langkah kerja

1. Salin `template/` ke folder kerja. Taruh foto di `public/` dengan nama `before.jpg` (foto asli) dan `after.jpg` (lifestyle).
2. Ganti teks di `src/Promo.tsx`: kalimat hook, 3 keunggulan, harga, ajakan.
3. Install: `npm i` (atau `npm i remotion @remotion/cli @remotion/renderer react react-dom`).
4. Cek 3 frame dulu sebelum render penuh:
   `npx remotion still src/index.ts Promo out/f1.png --frame=60` (ulang untuk frame 200 dan 400), lalu lihat gambarnya. Perbaiki teks yang kepanjangan atau tertutup.
5. Render: `npx remotion render src/index.ts Promo out/promo.mp4`.
   - Kalau ada Chrome di sistem, tambahkan `--browser-executable=/usr/bin/google-chrome` supaya tidak perlu unduh browser.
6. Kirim MP4 ke user, plus 1 kalimat: bagian mana yang bisa diganti.

## 4. Aturan visual

- Warna default KDJ: navy #14213D / gradasi #162542 ke #22596B, oranye #FF6B2C. Ganti kalau user punya warna brand.
- Teks maksimal 6 kata per layar, ukuran minimal 54 px, jangan taruh di 250 px paling bawah (tertutup tombol TikTok/IG).
- Musik tidak dimasukkan. Sarankan user menambah sound langsung di TikTok/Instagram saat posting (lagu berlisensi).
- Foto produk tidak boleh diubah bentuk/warnanya. Foto suasana boleh hasil AI, tapi produknya harus sama dengan aslinya.

## 5. Kalau dipakai di Claude Code

Pasang skill resmi Remotion untuk aturan yang lebih lengkap:
`npx remotion skills add` (di dalam proyek Remotion) atau `npx skills add remotion-dev/skills`.

## 6. Lisensi Remotion

Remotion gratis untuk perorangan dan organisasi dengan maksimal 3 orang. Perusahaan yang lebih besar perlu lisensi berbayar (lihat remotion.dev/license). Ingatkan user soal ini kalau dipakai untuk bisnis tim.
