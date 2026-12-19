# Panduan upload skill ke Bank Skill

Situs: https://bank-skill-kdj.netlify.app

Satu skill = satu folder di dalam `skills/`. Begitu perubahan masuk ke branch `main`, situs otomatis ter-update dalam 1–2 menit.

## Isi folder skill

```
skills/
└── nama-skill/            ← huruf kecil, pakai tanda hubung, tanpa spasi
    ├── SKILL.md           ← WAJIB: isi skill-nya (sama persis dengan yang kamu pakai di Claude)
    ├── scripts/ ...       ← opsional: file pendukung skill
    └── _bank/             ← khusus untuk tampilan di situs (tidak ikut ke ZIP)
        ├── info.txt       ← keterangan skill
        ├── contoh.txt     ← daftar contoh hasil
        └── contoh1.jpg    ← gambar contoh hasil (cover postingan, screenshot slide, dll)
```

### `_bank/info.txt`

```
nama: Carousel Don't vs Do
kategori: Carousel
akun: KDJ / DJ
masukan: Topik atau kesalahan umum
hasil: Carousel 6 slide
ringkas: Satu kalimat soal apa yang dikerjakan skill ini.
pembuat: Nama kamu
```

Kategori yang sudah ada: Naskah, Carousel, Video, Slide, Dokumen. Boleh bikin kategori baru kalau memang beda.

### `_bank/contoh.txt`

Satu baris per contoh, dipisah tanda `|`:

```
contoh1.jpg | https://www.instagram.com/p/xxxx/ | Judul singkat postingannya
contoh2.jpg | | Contoh tanpa link juga boleh
slide01.jpg | Materi-Workshop.pdf#page=1 | Link ke file di _bank (misal PDF) juga bisa
```

Gambar sebaiknya JPG/PNG: rasio 4:5 untuk cover postingan (misal 800×1000), atau 16:9 untuk slide (misal 800×450, otomatis tampil lebar), maksimal sekitar 300 KB biar situs tetap ringan.

## Cara upload lewat web GitHub (tanpa coding)

**Skill baru**

1. Siapkan file skill-mu (`.skill` atau ZIP), lalu ekstrak. Kalau belum punya filenya, minta Claude di chat: "kemas skill nama-skill jadi file .skill", lalu download hasilnya.
2. Siapkan folder `_bank/` berisi `info.txt`, `contoh.txt`, dan gambar contoh.
3. Di repo ini, buka folder `skills`, klik **Add file › Upload files**.
4. Seret **seluruh folder skill** (misal `nama-skill`) ke halaman upload. Struktur foldernya ikut terbawa.
5. Di bagian bawah, isi pesan singkat (misal "Tambah skill carousel promo").
6. Pilih **Create a new branch for this commit and start a pull request**, lalu **Propose changes** › **Create pull request**.
7. Afa akan cek, lalu klik **Merge**. Situs ter-update otomatis.

**Update skill yang sudah ada / tambah contoh**

- Buka folder skill-nya, klik file yang mau diubah › ikon pensil, atau **Add file › Upload files** untuk menambah gambar contoh.
- Simpan dengan pilihan **Create a new branch … pull request** juga.

## Aturan singkat

- Jangan taruh password, API key, token, atau data pribadi orang di dalam skill.
- Skill yang masuk ke sini adalah skill kerjaan kantor. Skill pribadi simpan di akun masing-masing.
- Kalau build gagal (misal SKILL.md hilang), situs tetap menampilkan versi terakhir yang berhasil.

## Cara pasang skill dari situs

1. Klik **Download skill** di situs, dapat file ZIP.
2. Di claude.ai buka **Plugins** › **Add** › **Upload plugin**, pilih ZIP-nya.
