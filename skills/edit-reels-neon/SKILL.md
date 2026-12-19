---
name: edit-reels-neon
description: Edit video talking-head mentah Wafa (landscape) jadi Reels/TikTok gaya catatan belajar dengan ilustrasi ikon neon ala Agus Leo (latar hitam, garis glow, setan/aksen merah, draw-on + fade) sebagai b-roll, subtitle satu kata, tanpa jeda hening.
---

# Edit Reels talking-head + ilustrasi neon

Dipakai saat Wafa kirim video mentah (biasanya di folder Download laptop) dan minta diedit untuk akun pribadinya @wafanurkholik. Resep ini disetujui di video "Cara setan menghancurkan manusia" (16 Des 2026, v5). Ikuti default ini kecuali dia minta lain. Kalau dia bilang "kalau bingung tanya", tanya sebelum kerja mahal (mis. gaya ilustrasi), bukan hal kecil.

## Hasil akhir yang disetujui
- **Layout biasa (wajib):** kanvas 1080x1920, footage TETAP landscape di tengah (frame x=20, y=667, 1040x585, sudut r=30), bar hitam. Headline besar di atas (3 baris, baris kunci merah), overlay judul kiri atas ala rating Netflix (garis merah + JUDUL + keterangan kecil), footer "catatan belajar  ·  Wafa". **Jangan** potongan layar penuh portrait, **jangan** split atas-bawah.
- **Kamera jangan terlalu dekat:** zoom gantian per segmen `[1.0, 1.12, 1.06]` supaya gerakan tangan kelihatan (zoom lama 1.18/1.5/1.32 terlalu dekat).
- **Subtitle satu kata gaya biasa:** Poppins Bold putih + bayangan, ukuran 64 (bukan 84), kata kunci Lora Italic. **Tanpa kotak/latar gelap** di belakang (Wafa tidak suka). Matikan subtitle selama ilustrasi yang sudah menampilkan teks yang sama dengan ucapan (mis. balon pertanyaan, "pantas? layak? bisa?", "nanti aja deh").
- **Tidak ada suara kosong:** semua jeda ≥0,25 s di dalam kalimat dipotong, tepi kalimat dipangkas ke suara asli (ASR sering memasukkan 1–2 s noise hening di awal kalimat). QC: `silencedetect=noise=-25dB:d=0.3` pada `_base.mp4` harus 0.
- **Buang kata pengisi / pengulangan yang Wafa minta** (contoh: semua "kira-kira", kalimat "Dia bereksperimen." yang mengulang). Potong di audio, bukan cuma subtitle.
- **Ilustrasi = b-roll pendukung di dalam frame landscape** (bukan layar utama), ±12 adegan untuk ±2 menit, tiap 3–6 s, fade in/out 0,35 s ke footage.
- **Emphasis 2–4x** (blur + kotak merah + baris pendukung), mis. tiap poin bernomor "#1 RAGU". Flash putih + klik shutter di awal bagian baru. Kalimat penutup inti tidak ditutup apa pun.
- **Penutup:** fade ke hitam, layar hitam 5 s, 2 baris pesan + "catatan belajar  ·  Wafa".

## Gaya ilustrasi neon (dari referensi Agus Leo yang Wafa kirim)
- Latar hitam pekat (sedikit glow radial), **ikon garis bersih** (bukan coretan bergetar), stroke ±6 px di 1280x720, ujung bulat, **bloom putih** kuat. Aksen **merah** untuk hal negatif/setan/tanda silang.
- **Draw-on:** tiap elemen "tergambar" mengikuti panjang garis (0,3–1,0 s), teks serif (Lora) fade-in kecil. Elemen muncul tepat saat kata diucapkan (pakai cue dari timeline).
- Orang = ikon bust (kepala + bahu). Setan (kalau topiknya) = bust merah dengan bawah bergelombang seperti asap, tanpa wajah, sering dengan gelombang bisikan.
- Satu adegan satu ide, elemen sedikit. Isi digeser ke tengah-kanan (translate +40) supaya tidak nabrak subtitle di kiri; jaga semua elemen di dalam x ≤ ±1240.
- Ikon siap pakai di `scripts/neon.py`: bust, head_profile, laptop, bubble, heart, broken_heart, xmark, arrow, prayer_mat, book, checklist, clock, battery, phone, bottle, mountain+flag, bolt, tangle, waves. Contoh 12 adegan: `examples/neon_scenes_setan.py`.
- Cek dulu still beberapa adegan (`still`) sebelum render semua.

## Audio
- Rantai suara vedit (RNNoise sh.rnnn → EQ → deesser → compressor → loudnorm -14 LUFS).
- SFX Pixabay (bukan sintetis): riser_01_trim di t=0 (gain 0.35); **whoosh_simple pelan (0.3) tiap ilustrasi fade-in** (bukan shutter, karena fade); shutter_alt di flash; whoosh + pop di emphasis; pop pelan (0.3) saat label/tanda silang muncul; ding di akhir. Sejajarkan ke puncak suaranya.
- Backsound: Hindia – Secukupnya (Unofficial Instrumental), ada di laptop `Downloads\05_Audio\Hindia - Secukupnya (Unofficial Instrumental).mp3.mpeg`. Gain 0.38, ducking ringan, `start = 166 − waktu bicara selesai`, tail_boost 0.3, fade out 2 s.
- Ingatkan sekali: lagu berhak cipta bisa dimute TikTok/IG.

## Toolkit
Skrip di `scripts/` (salin ke `~/vedit/`):
- `vedit.py` — renderer plan.json (layout, grade, caption, emphasis, clip `illus` dengan `fade`, mix). `sfx.py` wajib ada di sebelahnya.
- `build_base.py` + `run.py` — render dengan potong per segmen (render satu filter graph untuk 40+ segmen kehabisan memori). Jalankan `python3 run.py plan.json`.
- `asr.py` — transkrip Whisper large-v3-turbo via sherpa-onnx (lihat langkah 2); `gaps.py` — deteksi jeda.
- `build_timeline.py` — sentences.json → timeline.json (pangkas tepi, potong jeda, drop/cut_start). Contoh input: `examples/sentences_setan.json`.
- `find_cut.py` — cari titik potong untuk membuang kata pengisi di awal kalimat.
- `neon.py` — mesin ilustrasi; adegan ditulis di file sendiri (lihat contoh).
- `examples/make_plan_setan.py` — contoh plan lengkap (kata, ilustrasi+cue, mute subtitle, emphasis, zoom, flash, sfx, musik).
Aset dari Google Drive folder `vedit-toolkit` (id 1S9IhVFelJZrys0Ty3ivFLOq-Zk2lABeZ) lewat connector `download_file_content`: sh.rnnn (1HfQYOvK_uuFbiZHOUqz4VkQLeS7-2_4z) → `~/vedit/models/`, BebasNeue (1dZTazos-B9DAnGVwsSesSI1e4ohftPXr) → `~/vedit/fonts/`, riser_01 (1Kziigb1r7whqM5dohI69GLvrFaNe_K4S, potong 0,75 s awal → riser_01_trim.mp3), shutter_alt (1ml_RbdWciVbu2htRy32TupvOR4B4Mw2x), whoosh_simple (1cvWyKotK6gwwEvc2gLDq_g2nYvsIdp0h), whoosh_cinematic (14jGEpm8dlJp3Vrf4BDxJHDiMdjJmPrOU), pop (1cNofMYDsYcWtnUF-GzkgvGBz-9D1MTWp), ding (1tn_z54HQ33G1-qPP-q0ibzc6w7EUdpnB), impact (1XorbkWCCbXzj9ujPA2Tma5KWVO2JVJ0E). Simpan di `work/audio_assets/` tanpa prefiks sfx_. Butuh `pip install --break-system-packages cairocffi sherpa-onnx`.

## Langkah
1. **Ambil video:** minta akses folder `C:\Users\ThinkPad T495\Downloads` (path Windows lengkap), cari file video terbaru hari ini (cek mtime), stage. Cek durasi, posisi wajah (focus default [0.66, 0.40]).
2. **Transkrip:** ekstrak audio mono 16 kHz, `gaps.py`, lalu `asr.py` (model `sherpa-onnx-whisper-turbo.tar.bz2` dari GitHub releases k2-fsa, 564 MB). Region >8 s dipecah di lembah energi. Buang halusinasi di jeda ("Terima kasih", "selamat menikmati", kata satu suku). Kalau ada take ulang, pakai take terakhir. Bagian yang tidak jelas: cek ulang sub-region, dan tanyakan ke Wafa kalau tetap meragukan.
3. **sentences.json:** satu baris per kalimat. Tandai `drop` untuk pengulangan, `cut_start` untuk kata pengisi (cari pakai `find_cut.py`). Lalu `build_timeline.py`.
4. **Rencanakan ilustrasi** per kalimat yang punya benda/gagasan konkret; cue tiap elemen = waktu kata di timeline baru. Tulis adegan (salin dari contoh), cek still, render `neon_<nama>.mp4` (durasi + 0,6 s).
5. **Plan** (salin `make_plan_setan.py`): words (Italic set), events clip `{"illus": true, "fade": 0.35}` + emph (tidak boleh tumpang tindih), mute subtitle untuk adegan berteks, zoom `[1.0,1.12,1.06]`, caption size 64, flash, sfx, musik, end_message, headline, chapter.
6. **Render:** `python3 run.py plan.json` (±8–10 menit untuk 2 menit video).
7. **QC:** silencedetect = 0; frame di tiap ilustrasi (elemen tidak terpotong tepi, subtitle tidak nabrak), emphasis, penutup; loudness ≈ -14 LUFS. Lalu minta Wafa cek dengan telinga (titik potong kata pengisi, level musik, SFX).
8. **Kirim:** `SendUserFile` + `device_commit_files` ke Downloads dengan nama `<Judul> - video final vN.mp4`. Jangan timpa versi lama.

## Referensi gaya kalau perlu dilihat lagi
Kalau browser bisa, tonton referensinya (YouTube Shorts) dan ambil contact sheet via canvas. Kalau semua browser gagal ("site policy check unavailable"), cek apakah laptop Wafa offline; jalan tercepat: minta dia download videonya ke chat.

## Caption postingan
Ikuti pola Wafa: buka dengan kalimat dia sendiri kalau dia kasih (mis. "Ini cara setan untuk menghancurkan manusia. Jawabannya sepele, tidak ada yang kelihatan jahat."), 1–3 kalimat santai, satu pertanyaan penutup, jangan ulang kalimat penutup video, kredit sumber kalau idenya dari orang lain. Hashtag: #catatanbelajar #belajarbareng (IG + #buildinpublic).
