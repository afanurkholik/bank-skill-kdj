---
name: "reels-dj-edukasi"
description: "Buat konsep dan video Reels edukasi @dosenjualan (DJ) gaya kartu infografis \"Kamus CEO\" (cheat sheet 15 poin di atas latar langit bergerak) dari content planner."
---

# Reels Edukasi DJ (gaya "Kamus CEO")

Dipakai untuk Reels @dosenjualan dengan Jenis "Edukasi" / Topik "Tutorial Tips" / Format "Reels" di content planner, yang isinya daftar istilah, kata, atau tips (cheat sheet). Hasil akhirnya satu video 1080×1920, 30 detik: kartu infografis diam di tengah, di atas latar video langit/awan sunset yang bergerak pelan.

## Alur kerja
1. **Ambil baris planner.** Spreadsheet: "DOSEN JUALAN - CONTENT CALENDAR & PLANNER" (https://docs.google.com/spreadsheets/d/1XuuXCC56rN73GcCoqNTEVyWaVR9fpEtjmGM1dHtiS38/edit?gid=142527961). Buka di built-in browser, lalu baca CSV lewat javascript di tab itu: `fetch('/spreadsheets/d/1XuuXCC56rN73GcCoqNTEVyWaVR9fpEtjmGM1dHtiS38/gviz/tq?tqx=out:csv&gid=142527961')`, cari baris dengan tanggal yang diminta (format dd/mm/yy). Kolom: Jenis, Topik, Format, Konsep, Judul/Headline, Deskripsi/Pengemasan, Referensi.
2. **Cek video referensi** yang dilampirkan user (biasanya video "Kamus CEO" 06/12/26). Ekstrak frame (`ffmpeg -ss 5 -frames:v 1`) untuk dipakai sebagai latar dan cek posisi kartu.
3. **Buat konsep dulu, kirim ke user, tunggu "oke"** sebelum render. Konsep berisi: judul (kata kunci di-highlight), sub 1 kalimat, 15 poin dalam 3 kolom kategori (5 per kolom) masing-masing dengan 1 contoh kalimat pendek, teks Aturan Main, caption + 5 hashtag. Simpan konsep ke project doc `claude/konsep-dj-<yyyy-mm-dd>-<slug>.md`.
4. **Render kartu dan video** (lihat Spesifikasi), lihat 1 frame hasil, lalu kirim mp4 ke user.

## Aturan konten
- Selalu ada 1 kolom yang nyambung ke jualan (mis. "JUALAN & NEGO") supaya tetap khas akun DJ.
- Kalau poinnya tidak 100% sinonim/tepat, Aturan Main dan contoh kalimat harus menjelaskan konteks pemakaiannya (jujur, tidak menyesatkan).
- Bahasa santai khas DJ ("kamu", "ngobrol", "kedengeran"), kalimat pendek.
- Caption: pembuka relatable, 1 contoh konkret, ajakan save/latihan, pertanyaan ke komentar, lalu hashtag (#dosenjualan + 4 relevan).

## Spesifikasi visual
- Latar, frame navy, logo Dosen Jualan, dan tagline #Begini Caranya diambil langsung dari video referensi Kamus CEO; yang diganti hanya kartu putih dalam.
- Kartu putih: **812×956 px, ditempel di x=134, y=533**, radius 24px. (Frame navy luar: x94–986, y390–1529.)
- Font Poppins (ada di /usr/share/fonts/truetype/google-fonts/). Ikon: lucide-static (npm), stroke 2.2, 17px, di kotak 28px berwarna tint.
- Judul 35px Bold huruf kapital, 2 baris, highlight kuning #FFD21F di kata kunci. Sub 17.5px abu #3A4256.
- 3 kolom, label kategori 12.5px Bold spasi huruf lebar dengan garis kecil; warna aksen: navy #1B2A4A, teal #1F8A7A, kuning #E0A800 (teks kuning gelap #B98900).
- Tiap kartu poin: latar #F1F3F7, border kiri 3.5px warna aksen, radius 9px. Isi: ikon + kata utama 19px Bold; kata lama (bila format "biasa → keren") 14.5px merah #C0392B dicoret; contoh kalimat 12.8px abu dalam tanda kutip. Untuk format istilah+definisi, ganti baris coret dengan definisi singkat.
- Bar bawah navy #16213A radius 12px: pil kuning "→ ATURAN MAIN" + 1 kalimat putih dengan bagian kunci kuning bold.

## Cara render
1. Tulis HTML kartu, screenshot dengan Playwright (viewport 812×956, `omit_background=True`) jadi `card.png`. Cek tidak ada elemen yang overflow.
2. Komposit ke video referensi:
```
ffmpeg -i referensi.mp4 -i card.png -filter_complex "[0:v]fps=30[b];[b][1:v]overlay=134:533,format=yuv420p" -an -c:v libx264 -crf 18 -preset veryfast -movflags +faststart tmp.mp4 && mv tmp.mp4 "DJ Reels dd-mm-yy <Judul>.mp4"
```
3. Ambil 1 frame hasil (`-ss 20`), lihat, baru kirim file ke user. Tanpa audio; musik ditambah di IG.

## Setelah jadi
Perbarui project doc konsep dengan nama file final dan revisi yang diminta.