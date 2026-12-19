---
name: video-kdj-scene-ngajar
description: Edit rekaman kelas/scene mengajar KDJ (pemateri di depan kelas, banyak klip) jadi Reels/TikTok 9:16 untuk @kampusdosenjualan, dengan hook, alur cerita tanya-jawab, panel ilustrasi alur (flow), subtitle akurat, dan CTA.
---

# Video KDJ "Scene Ngajar" → Reels/TikTok

Turunan dari skill `edit-video-testimoni-kdj`, disetujui untuk konten planner "Scene saat ngajar di KDJ" (Reels softselling, 7 Des 2026, v4 "Jauh-Dekat"). Bedanya dengan testimoni: sumbernya **rekaman kelas** (bukan talking-head), sering **lebih dari satu klip**, dan pesannya disusun sebagai **pertanyaan lalu jawaban**. Pakai default di bawah kecuali diminta lain.

## Alur kerja
1. **Baca planning** di Google Sheets KDJ (Content Calendar) lewat browser bawaan: `fetch(.../export?format=csv&gid=...)` dari tab docs.google.com, lalu cari baris tanggal yang diminta.
2. **Akses folder laptop** (mis. `F:\KDJ`), lalu `device_list_dir`. Video yang dibahas user disebut "Video 1, Video 2" sesuai urutan nama/waktu.
3. **Stage video** dengan `device_stage_files`. File besar sering timeout, jadi panggil ulang path yang sama sampai `ok`. Batas **400 MB per file** dan 500 MB per panggilan. File di atas 400 MB tidak bisa diambil: beri tahu user dan minta dipotong.
4. **Transkrip semua video** dengan `scripts/transcribe_words.py IMG_xxxx ...` (faster-whisper `small`, int8, word timestamps). Jangan memakai `av`: decode audio lewat ffmpeg ke numpy. Kalau pip diblokir, minta user mengizinkan instalasi paket di Settings dan membuka chat baru.
5. **Ringkas dulu, jangan langsung render**: buat ringkasan cuplikan (timestamp + isi + nilai konten), lalu draft susunan ±1 menit dengan hook. Render setelah user setuju.
6. **Cari jawaban/payoff di SEMUA video di folder**, bukan hanya video yang disebut. Rekaman yang berurutan (IMG_1862 → 1863 → 1864 → 1865) sering saling menyambung; pertanyaan di akhir satu klip dijawab di klip berikutnya.
7. **Gabung sumber**: potong bagian klip lain ke format sama (1080x1920, 30 fps, PCM 48 kHz stereo), lalu `concat` (v+a) ke `raw_combo.mkv`. Hitung offset dari jumlah frame (frame/30) dan verifikasi dengan transkrip singkat di titik offset.
8. **Plan** dari `scripts/make_plan_contoh_jauhdekat.py`, **render** dengan `scripts/vedit_kdj_v2.py` (butuh `flow.py`, `sfx.py`, `models/sh.rnnn`, `fonts/` di folder yang sama), lalu **QC** dan **ekspor**.

## Gaya yang disetujui
- Kanvas full 9:16, `frame {x:0,y:0,w:1080,h:1920,r:0}`, grade "joe", `focus [0.5, 0.36]`.
- **Logo KDJ diturunkan** supaya tidak tertutup UI IG/TikTok: `logo {width:330, y:300, overlay:true}`, `top_shade: 560`.
- **Label gaya awal (rata kiri, garis oranye)** di bawah logo: `chapter: "KELAS KDJ"`, `chapter_desc: "Inkubator Digital Marketing · Social Media Officer"`, `chapter_y: 410`. **Jangan** pakai versi tengah (`chapter_center`) kecuali diminta.
- **Subtitle satu kata** di `caption {y:985, size:84, center:true}`. Kata kunci (nama tempat, "jauh", "dekat") kuning `hi`, istilah penting italic.
- **Bahasa daerah**: tulis sesuai ucapan (mis. "wuadoh men"), gabung jadi satu unit, dan beri terjemahan kecil di bawahnya lewat elemen ke-5 di `words`: `[t0, t1, "wuadoh men", "hi", "(jauh banget)"]`.
- Kata yang user minta dihapus dari subtitle (mis. "nggak") dibuang dari `words`, lalu kata sebelumnya diperpanjang.
- Zoom ringan bergantian (1.0/1.08/1.04), hook punch-in (1.12 → 1.24), transisi hook `ztrans` 0,8 s, flash putih di setiap lompatan adegan atau pergantian klip.
- B-roll dari klip lain yang relevan (cek aurat per detik: perempuan wajib berhijab).

## Panel ilustrasi alur (flow), mudah dipahami anak-anak
- Event `{"type":"flow", t0, t1, cy:1330, title, nodes, links, texts, regions}` digambar `flow.py` (panel gelap 980x400 di bawah, judul kotak oranye). Elemen muncul **tepat saat katanya diucapkan** (`WT(kata, segmen)`).
- Untuk jarak/wilayah: node (titik + label), panah putus-putus beranimasi, panah oranye untuk yang paling jauh, `regions` untuk kotak wilayah (mis. "Gunung Kidul"). **Peta skematis, jangan cantumkan km** kecuali sudah diverifikasi.
- Untuk pesan/jawaban: panel teks saja dengan kalimat sederhana (mis. RACUN DI PIKIRAN: "Jauh banget…", "Hujan deras…", lalu "= jadi PENGHALANG"; PRINSIPNYA: … "MAKA GAS!"). Hindari istilah sulit; jelaskan dengan kata sehari-hari ("tauhid" ditulis "iman").
- Hindari glyph yang tidak ada di Poppins (mis. "→", emoji).

## Potongan: jangan ada kata terpotong (keluhan utama user)
- Batas segmen diambil dari waktu kata Whisper **plus jeda**: ±0,2 s sebelum dan ±0,3 s sesudah, dibatasi oleh kata tetangga.
- Kunci setiap batas ke **jeda hening** (blok "snap" di plan: energi 10 ms < -60 dB). Segmen yang bersambung di sumber tidak di-snap dan audionya digabung jadi satu (tanpa fade di tengah kalimat).
- Fade per segmen 0,05 s masuk dan 0,07 s keluar. Suara peserta yang pelan diberi `gain` (+5 dB) di elemen ke-4 segmen.
- Hindari memotong ucapan yang meralat diri ("kadang spek… bukan kadang") dan kata pengisi, tapi jangan memotong di tengah kata. Kalau dua kata menempel tanpa jeda, ambil kalimat lengkap.
- **Wajib** jalankan `scripts/verify_cuts.py plan.json a16_combo.wav` sebelum render. Setelah render, transkrip ulang 10 detik terakhir video untuk memastikan kalimat penutup utuh.
- Waktu subtitle: pakai waktu kata Whisper bila jumlah token sama dengan teks; kalau tidak, bagi proporsional. Samakan jumlah token teks dengan ucapan (mis. "Gunung Kidul" dua kata).

## Struktur cerita (pola "Jauh-Dekat")
1. **Hook**: pertanyaan paling memancing (mis. "Kenapa ada orang Papua… Aceh datang belajar ke sini?"), hold 0,35 s, lalu ztrans.
2. **Setup**: interaksi kelas ("Siapa yang Jogja asli, angkat tangan?"), lalu contoh yang relate, dengan panel alur.
3. **Twist**: fakta unik + bukti peserta dari jauh (panel pin kota ke "Kelas KDJ, Jogja").
4. **Pertanyaan terbuka** ("Ada apa kira-kira?"), lalu **jawaban dari klip lain**, dan **punchline** yang sederhana.
5. **CTA** (layar hitam 5 s): pesan inti 2 baris (baris 2 italic), kotak **GABUNG KAMPUS DOSEN JUALAN**, dan "info & daftar: link di bio @kampusdosenjualan".
- Target ±60–85 s. Sebutkan ke user bagian yang aman dipangkas kalau durasi lebih.

## Aset (Drive publik, unduh langsung dari shell)
`curl -sL "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`
- Folder `vedit-toolkit`: `1S9IhVFelJZrys0Ty3ivFLOq-Zk2lABeZ`. sfx.py `1sUhhENP1kWVB50Aah140B5XOwndQNeJN`, sh.rnnn `1HfQYOvK_uuFbiZHOUqz4VkQLeS7-2_4z`, BebasNeue `1dZTazos-B9DAnGVwsSesSI1e4ohftPXr`.
- SFX: ding `1tn_z54HQ33G1-qPP-q0ibzc6w7EUdpnB`, impact `1XorbkWCCbXzj9ujPA2Tma5KWVO2JVJ0E`, pop `1cNofMYDsYcWtnUF-GzkgvGBz-9D1MTWp`, riser_01 `1Kziigb1r7whqM5dohI69GLvrFaNe_K4S` (potong 2,5 s menjadi `riser_01_trim.mp3`), shutter_alt `1ml_RbdWciVbu2htRy32TupvOR4B4Mw2x`, whoosh_cinematic `14jGEpm8dlJp3Vrf4BDxJHDiMdjJmPrOU`, whoosh_simple `1cvWyKotK6gwwEvc2gLDq_g2nYvsIdp0h`.
- Musik default `music_upbeat_motivation_atlas.mp3` `1S1CKx_VxFLtinrJlebB960mfxgLO1qsG` (start 4.0, gain 0.2, duck 0.05/3, tail_boost 1.6). Logo `Logo_KDJ.png` `1kKdDkVxA2FyTHiE85S04GV6XX9vrEjQi`.
- Kalau ID tidak ditemukan: cari di Drive lewat browser bawaan (`drive.google.com/drive/search?q=vedit-toolkit`, lalu baca `div[data-id]` sambil scroll).

## QC & ekspor
- Render ±7–9 menit untuk ±80 s (2 CPU). Jalankan di background (`nohup`) dan pantau file keluaran.
- Loudness: isi ≈ -14 s/d -15 LUFS. Renderer menghasilkan ±-18, jadi naikkan bagian isi: `volume='if(lt(t,<akhir bicara+0.5>),1.55,1.0)':eval=frame,alimiter=limit=0.97`. CTA ≈ -16 s/d -17.
- Cek frame: hook, setiap panel flow, subtitle terjemahan, label/logo (tidak bertabrakan), dan CTA.
- Ekspor ulang ke ≤25 MB (`-b:v 2000k–2600k`) supaya bisa dikirim, simpan ke folder laptop dengan `device_commit_files` (nama `KDJ_Reels_DD-MM-YY_<Judul>_vN.mp4`), lalu kirim ke chat.
- Cover: `scripts/make_cover.py` (frame bersih dari `_base.mp4`, 3 baris teks; contoh "ORANG JOGJA BILANG JAUH," / "ORANG PAPUA MALAH DATANG" / "BELAJAR KE SINI").
- Caption IG + TikTok: maksimal 5 hashtag termasuk #kampusdosenjualan, ajakan komentar ("Kamu dari kota mana?") dan "link di bio". Simpan sebagai `.txt` di folder yang sama.
- Selalu tandai ke user kata yang kurang jelas di rekaman (bahasa daerah, nama) supaya dicek dengan telinga.
