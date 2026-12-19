---
name: edit-video-testimoni-kdj
description: Edit video mentah testimoni/alumni (talking-head portrait) untuk akun @kampusdosenjualan jadi Reels/TikTok full 9:16 dengan logo KDJ, hook, potongan padat, b-roll portrait dari Drive, CTA join KDJ, cover, dan caption.
---

# Edit video testimoni KDJ → Reels/TikTok

Turunan dari skill `edit-talking-head-reels`, disesuaikan untuk akun **@kampusdosenjualan (KDJ)** dan disetujui Wafa di video testimoni alumni "Dicky Bisma Saputra" (3 Des 2026, v3). Pakai default di bawah kecuali Wafa minta lain. Bedanya dengan gaya pribadi Wafa: **tidak ada bar hitam, tidak ada headline, tidak ada "catatan belajar · Wafa"**.

## Gaya yang disetujui (v3)
- **Kanvas full 9:16** (1080x1920), footage portrait mengisi penuh frame. Jangan dicrop ke landscape. `frame = {x:0, y:0, w:1080, h:1920, r:0}`.
- **Logo KDJ di atas tengah**, tampil terus (`logo.overlay: true`, lebar 330, y 130), dengan **gradasi gelap di atas** (`top_shade: 420`) supaya logo terbaca di latar ramai.
- **Tanpa headline** di atas.
- **Label kiri atas** ala Netflix: "CERITA ALUMNI" + keterangan kecil (nama lengkap · inkubator KDJ angkatan N), `chapter_y: 250` supaya tidak bertabrakan dengan logo.
- **Subtitle satu kata, di tengah sekitar bawah pundak** (`caption: {x:540, y:1330, size:88, center:true}`). Kata kunci hook (mis. "karyawan", "loyal") berwarna kuning (`hi`), istilah penting italic.
- **Warna aksen oranye KDJ**: `accent [233,84,17]`, `accent_text [251,150,67]` (dipakai di kotak emphasis, garis label, kotak CTA).
- **Emphasis** 2x per video, kotak di tengah dada (`emph_y: 1300`), lebar otomatis. Kalimat terakhir tidak ditutup emphasis.
- **Zoom** ringan gantian per kalimat (1.0 / 1.12 / 1.06); hook pakai punch-in bertahap (1.22 → 1.32 → 1.42).
- **Grade "joe"** (kulit natural), grain halus, vignette.

## Struktur cerita (wajib)
1. **Hook 3–5 detik** di awal: cuplikan subjek mengucapkan hasil paling kuat (contoh: "alhamdulillah sampai saat ini saya memiliki karyawan yang loyal"). Kalimat yang sama boleh muncul lagi di akhir sebagai payoff.
2. **Transisi khusus setelah hook**, beda dari transisi lain dan sedikit lebih lama: tahan kata terakhir hook 0,35 s (`hold` di segmen), lalu **zoom-blur hangat 0,8 s** (`ztrans`) + SFX `whoosh_cinematic` (peak 0.85) + `impact` di akhir hook. Transisi lain tetap flash putih + `shutter_alt`.
3. **Isi dipadatkan**: buang salam, pengulangan nama panggilan, kata pengisi ("daripada", "apa namanya", "seperti itu", "terima kasih"), kalimat yang tersendat, detail yang tidak menambah cerita (mis. tahun yang disebut "kurang lebih"), dan semua jeda. Target ±50 s bicara.
4. **Jangan terlalu rapat di pergantian topik**: kalau topik berganti (mis. "...bisa untuk survive" → "kegiatan ataupun bisnis..."), biarkan jeda napas aslinya (±0,5 s, opsi `notrim_end`) dan mulai emphasis sedikit setelahnya.
5. **Penutup = CTA join KDJ** (layar hitam 5 s, fade 0,8 s): logo + "Mau belajar bisnis supaya sukses" / *seperti Mas {Nama}?* (italic) + kotak oranye **GABUNG KAMPUS DOSEN JUALAN** + "info & daftar: link di bio @kampusdosenjualan" (abu-abu).

## Nama & fakta
- Tanya/konfirmasi ejaan nama subjek; Whisper sering salah (contoh: "Dikibisma" → yang benar **"Dicky Bisma Saputra"**). Pastikan potongan nama tidak terpotong: cek energi sampai suku kata terakhir (nama sering berlanjut setelah lembah energi pertama).
- Caption subtitle harus sama dengan yang diucapkan (jangan diperhalus). Tandai fakta yang belum pasti (angkatan, tahun) ke Wafa.

## Audio
- Suara: chain VOICE di renderer (RNNoise → EQ → compressor → loudnorm -14 LUFS).
- **Cek noise latar (motor, dll.)**: buat spektrogram (`showspectrumpic`) di sekitar detik yang dikeluhkan; dengung motor terlihat sebagai pita rendah (<600 Hz) yang rata tanpa harmoni bicara. Paling aman: buang jeda yang berisi dengung (pecah segmen) daripada memfilter suara.
- **Backsound semangat (default)**: "Upbeat Motivation" – AtlasAudio (Pixabay, bebas lisensi), Drive `music_upbeat_motivation_atlas.mp3` (1S1CKx_VxFLtinrJlebB960mfxgLO1qsG), start 4.0, gain 0.2, duck threshold 0.05 ratio 3, tail_boost 1.6. Cadangan di `vedit-toolkit`: music_upbeat_motivational_mountain (1_4r0vSh6ezfX9X2lF22sh62s-y_9P1m0), music_winning_spirit (1L1lHnLFd7ffcZS0It2htv-nxVyoT3Phn), music_upbeat_happy_corporate (1h49bFoaC5CwaznwURqSa9GngPG4Lh3-i).
- SFX: riser_01_trim di t=0 (0.3), shutter_alt di b-roll & flash, whoosh_simple + pop di emphasis, impact + whoosh_cinematic di transisi hook, ding di akhir. Aset & ID Drive: lihat skill `edit-talking-head-reels`.
- QC loudness: isi ≈ -14 LUFS, layar CTA ≈ -16 s/d -17.

## B-roll
- **Utamakan footage asli dari Drive Wafa** (kegiatan KDJ/Grebek UMKM), bukan stok. Contoh folder: `1rW3Kvd77jndGWKmvqZPEILQBNJBAT9J9` (klip yang sudah dinamai sesuai kalimat, mis. "angkatan 25", "berkegiatan mengikuti magang", "semua yg diajarkan dari kdj") dan `1vIrVIF5H4tt2YXJUIycR3hi4MtHsdOlr` (footage Grebek Nangsib Keramik, Kasongan: plang, showroom, toko, gerabah, tungku, rombongan).
- Klip yang dinamai Wafa = petunjuk kalimat tempat klip itu dipakai.
- Lihat isi folder cepat: di browser bawaan, ganti halaman Drive dengan grid `<img src="https://drive.google.com/thumbnail?id=ID&sz=w300">` + label nama, `resize_window` 1400x900, screenshot.
- **Wajib cek aurat setiap detik** (strip fps≈1). Tolak singlet/kaos tanpa lengan, celana di atas lutut, perempuan tanpa hijab (termasuk anak-anak di kelas). Lebih aman tanpa orang (benda, tangan, tempat).
- Portrait mengisi penuh frame (scale+crop). Klip landscape pakai `fit: true` (di tengah, latar blur).
- Pilih klip yang maknanya pas dengan kalimat (contoh: "bisa untuk survive" → toko yang penuh produk, bukan tungku).

## Batasan teknis (pelajaran)
- Connector Drive hanya bisa unduh file ≤10 MB. File lebih besar: pilih klip lain atau minta Wafa.
- Upload ke Drive dari sandbox tidak bisa; pakai browser: fetch file di tab Drive → DataTransfer → patch `HTMLInputElement.prototype.click` → New → File upload. Pixabay CDN bisa di-fetch dari tab drive.google.com.
- Sumber 1080x1920 60fps + banyak segmen tidak berurutan → OOM kalau pakai satu filter_complex. Renderer v5 (`vedit_kdj.py`) memotong tiap segmen terpisah lalu concat; segmen boleh tidak berurutan (hook dari belakang).
- Render ±5 menit untuk ±55 s.

## Langkah
1. Salin video, cek resolusi/fps, contact sheet. Unduh logo KDJ dari Drive: `Logo_KDJ.png` (1kKdDkVxA2FyTHiE85S04GV6XX9vrEjQi, teks putih).
2. Toolkit: unduh `vedit_v3.py`, `sfx.py`, `sh.rnnn`, BebasNeue, aset SFX dari folder `vedit-toolkit` (lihat skill `edit-talking-head-reels`), lalu taruh `scripts/vedit_kdj.py` dari skill ini sebagai renderer (`~/vedit/`, butuh `sfx.py` di folder yang sama, `models/sh.rnnn`, `fonts/`).
3. `a16.wav` (mono 16 kHz) → `scripts/gaps.py` (jeda) → `scripts/asr.py` (Whisper turbo via sherpa-onnx, lihat skill induk untuk instalasi).
4. Cari batas kata presisi: `scripts/probe.py v<a>:<b>` (lembah energi 10 ms) dan `<a>:<b>` (transkrip potongan). Uji beberapa titik potong sebelum memutuskan.
5. Tulis plan dari `scripts/make_plan_contoh_bisma.py`: daftar `S` (raw_start, raw_end, teks persis, opsi `hold`/`notrim_end`/`speech_end`), b-roll per kalimat, 2 emphasis, ztrans hook, flashes, sfx, musik, CTA.
6. Render: `python3 vedit_kdj.py work/plan_v3.json`.
7. QC: frame di hook, transisi hook, nama, b-roll, emphasis, CTA; spektrogram di titik noise; loudness. Kirim dan minta Wafa cek dengan telinga.
8. **Cover**: ambil frame bersih wajah dari `_base.mp4`, lalu `scripts/make_cover.py frame.png logo.png <judul>_cover.jpg "DULU MAGANG 3 BULAN," "SEKARANG PUNYA" "BISNIS & KARYAWAN"`. 1080x1920, gradasi gelap atas, logo dan teks di zona aman 3:4 (y 240–1680) untuk grid profil IG & TikTok. Cek dengan crop 3:4.
9. **Caption** (IG + versi TikTok pendek): ditulis ulang (bukan salin teks video), natural, sebut nama lengkap + alumni KDJ + hasil konkret, ajakan "link di bio". **Maks 5 hashtag termasuk #kampusdosenjualan**, tidak ada "#" lain di badan caption. Contoh hashtag: #kampusdosenjualan #ceritaalumni #belajarbisnis #umkmjogja #bisnispemula. Fakta yang tidak pasti (tahun "kurang lebih") jangan dimasukkan.
