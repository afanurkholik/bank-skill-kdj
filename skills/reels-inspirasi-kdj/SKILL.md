---
name: reels-inspirasi-kdj
description: Buat konsep dan video Reels kompilasi "ide jualan kreatif" untuk @kampusdosenjualan (KDJ) dari beberapa video TikTok referensi, dengan klip dibersihkan, VO, subtitle per kata, penutup kelas KDJ, CTA, cover, dan caption.
---

# Reels Inspirasi KDJ (kompilasi ide jualan dari TikTok)

Disetujui untuk konten no. 9, 09-12-26, "Ide Jualan Kreatif" (versi final v3; v4 = hook confetti). Pakai default di bawah kecuali user minta lain.

## Alur kerja
1. **Konsep dulu.** User memberi ide hook + daftar link TikTok. Tonton tiap link di **browser bawaan**: `get_page_text` untuk caption, lalu seek video lewat JS (`document.querySelector('video').currentTime = v.duration*0.5`) dan ambil screenshot di 2–3 titik. Tulis konsep di chat: alur per detik (hook, ide #1–#N, penutup, CTA), teks layar, VO, caption, dan catatan produksi.
2. **Unduhan dikerjakan user.** Claude **tidak** mengunduh video TikTok, baik dengan yt-dlp, situs pengunduh pihak ketiga (tiktokio/snaptik/ssstik), maupun alat dari GitHub (pernah ditolak sistem). Minta user menyimpan klip ke `F:\KDJ\<folder konten>` (mis. `0912 jual kreatif`), lalu minta akses folder dan `device_stage_files`. File besar sering timeout: panggil ulang path yang sama.
3. **Kenali klip.** Nama file snaptik memuat ID video. Klip ssstik tidak memuat ID, jadi cocokkan durasinya dengan referensi. Buat contact sheet (16 frame + timestamp) per klip. **Kreator asli** dicari lewat `https://www.tiktok.com/embed/v2/<ID>` di browser bawaan (baca `a[href*="/@"]`). Sering kali file yang disimpan user adalah video asli, bukan video reaction-nya (contoh: confetti = @erinleedavies, bukan @sekianide).
4. **Bersihkan klip** (target: tanpa teks tempelan, watermark, atau orang reaction):
   - Crop 9:16 di area yang bersih, lalu scale ke 1080x1920. Contoh: puding `crop=562:1000:79:0`, ayam `crop=556:990:82:0`, confetti saat teks POV masih ada `crop=776:1380:152:540`.
   - Kalau yang bersih hanya pita tengah (teks di atas dan bawah), pakai mode **fitblur**: pita penuh lebar di tengah di atas latar blur dari pita yang sama.
   - Pilih detik yang bersih. Klip dengan teks di tengah sepanjang durasi (mis. promo e-book) **dibuang**.
   - **Cek hijab per detik**, termasuk kerumunan di latar belakang. Crop bagian bawah (`crop=1440:2560:360:1280` untuk sumber 4K) untuk membuang kerumunan.
   - Jangan pakai video reaction/green-screen sebagai sumber.
5. **VO.** Default: user mengirim mp3 ElevenLabs beserta naskahnya. Jalankan `scripts/transcribe_vo.py` (faster-whisper small, int8). Batas segmen diambil dari jeda VO (sebelum kata pertama tiap ide). VO dipakai utuh, tidak dipotong. Kalau belum ada VO, buat sementara dengan gTTS `lang='id'` (frasa Inggris pakai `lang='en'`) dan beri tahu bahwa suaranya kaku.
6. **Subtitle harus sesuai naskah.** Teks diambil dari naskah user, waktunya dari Whisper. Cocokkan token 1:1 dengan `scripts/check_naskah.py`, lalu laporkan perbedaannya (contoh: Whisper menulis "learned"/"gak"/"pudding", padahal naskah "learn"/"nggak"/"puding"). Tanda ? dan ! dipertahankan, titik dan koma dibuang.
7. **Render.** Sesuaikan `scripts/build_base_contoh.py` (BOUNDS, SEGS: file/detik mulai/mode crop/kredit/bobot durasi), lalu `compose_contoh.py` (label, HOOK, HI, naskah), lalu `mix.py <output>`. Render ±1,5 menit untuk ±50 detik.
8. **QC.** Buat grid frame tiap 2,5 detik. Periksa: tidak ada teks sumber atau orang reaction, hijab, subtitle cocok dengan adegan (mis. "pembeli pilih sendiri" jatuh di adegan memilih cup), tidak ada klip yang diulang antara hook dan isi, dan CTA.
9. **Ekspor** ≤25 MB (`-b:v 4000k`, ±48 detik = 22 MB). Simpan ke `F:\KDJ` dengan `device_commit_files` memakai nama `KDJ_Reels_DD-MM-YY_<Judul>_vN.mp4`, lalu kirim ke chat.

## Gaya yang disetujui
- **Struktur**: hook (±5 s), lalu ide #1–#5 (masing-masing 4–8 s, 2–3 cuplikan mengikuti kalimat VO), lalu penutup kelas KDJ (±10 s), lalu CTA hitam 4,5 s.
- **Atas**: gradasi gelap 560 px, logo KDJ lebar 330 di y=245, label kiri bergaris oranye di y=375 ("IDE #1" + deskripsi singkat; hook "IDE JUALAN · yang agak lain"; penutup "KELAS KDJ · Inkubator Digital Marketing · Social Media Officer").
- **Subtitle**: satu kata, Poppins Bold 84, stroke gelap 6, di y=985 dengan efek pop. Kata kunci kuning (#FFD23F).
- **Kredit**: "video: @kreator" Poppins Medium 28, kiri bawah (x=20, y=1545), mengikuti klip yang sedang tampil.
- **Hook (desain yang disetujui)**: frame digelapkan 0,6. Baris kecil miring Lora Italic 64, lalu Anton putih ±96–100, lalu Anton kuning besar ±170–180, lalu **tag oranye miring 3°** berteks Anton putih. Tiap baris muncul tepat pada kata VO yang sesuai (slide-up/pop). Jangan campur Poppins berstroke tebal dengan warna oranye dan stroke putih (dinilai "aneh").
- Flash putih 0,14 s di setiap pergantian segmen. SFX: impact di detik 0, whoosh_simple di setiap pergantian, pop di tiap baris hook, ding di CTA.
- **Musik** atlas mulai detik 4.0, volume 0.13 di bawah VO, naik ke 0.45 di CTA, fade 1,3 s. Hasil akhir `loudnorm I=-14`.
- **CTA**: logo 420, "Produknya biasa." (Poppins Bold 60), baris italic Lora, kotak oranye "GABUNG KAMPUS DOSEN JUALAN", lalu "info & daftar: link di bio @kampusdosenjualan".

## Klip kelas KDJ untuk penutup
- Pakai IMG_1851 (pemateri di meja, laptop peserta, gestur sekitar detik 10,8) dan IMG_1865 (pemateri berdiri mengajar, detik ±12,5 dan ±28 tersenyum). Keduanya portrait (rotasi -90, otomatis).
- **Jangan** pakai IMG_1892 (foto bersama peserta, landscape). IMG_1870 juga diganti atas permintaan user.

## Cover/thumbnail
- **Satu foto saja**, tanpa orang dan tanpa tangan (contoh: mangkuk confetti hati yang belum dibungkus, crop untuk membuang tangan). Gelapkan bagian tengah, pasang logo di atas.
- Teks cover boleh berbeda dari hook video. Contoh yang disetujui: "JUALAN DAUN KERING" / "MODEL HATI?" / *Asli gak kepikiran,* / tag "IDE KREATIF INI!". Lihat `scripts/make_cover_contoh.py`.

## Caption
- Jumlah ide harus sesuai isi video.
- Ajakan komentar harus nyambung dengan pesan KDJ (cara memasarkan), **bukan** "mana yang pengen kamu coba". Contoh: "mana yang paling bikin kamu mikir 'kok kepikiran ya?'", "ide nomor berapa yang paling bikin kamu berhenti scroll?", "produk kamu apa? siapa tahu bisa dibikin 'agak lain' juga".
- Sertakan baris kredit "🎥 Video: @… @…" dan "link di bio". Hashtag KDJ biasanya maksimal 5 termasuk #kampusdosenjualan. Kalau user memberi lebih, ingatkan.
- Simpan sebagai `KDJ_Reels_DD-MM-YY_caption.txt` di `F:\KDJ`.

## Aset (Drive publik, unduh dari shell)
`curl -sL "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`
- Logo `Logo_KDJ.png` `1kKdDkVxA2FyTHiE85S04GV6XX9vrEjQi`, musik atlas `1S1CKx_VxFLtinrJlebB960mfxgLO1qsG`, whoosh_simple `1cvWyKotK6gwwEvc2gLDq_g2nYvsIdp0h`, pop `1cNofMYDsYcWtnUF-GzkgvGBz-9D1MTWp`, ding `1tn_z54HQ33G1-qPP-q0ibzc6w7EUdpnB`, impact `1XorbkWCCbXzj9ujPA2Tma5KWVO2JVJ0E`. Simpan di `assets/`.
- Font sistem: Poppins (Bold/Medium/Regular), Anton, Lora Italic.

## Catatan untuk user
- Selalu ingatkan bahwa klip milik kreator lain: minta izin dan cantumkan kredit.
- Tandai kata yang mungkin salah dengar (frasa Inggris di VO) supaya user mengecek dengan telinga.
