# Bank Skill KDJ

Kumpulan skill Claude untuk tim Kampus Dosen Jualan, lengkap dengan contoh hasilnya.

- Situs: https://bank-skill-kdj.netlify.app
- Cara upload skill: lihat [PANDUAN.md](PANDUAN.md)

## Cara kerja

- `skills/<nama>/` berisi skill (SKILL.md + file pendukung) dan `_bank/` untuk tampilan situs.
- `build.mjs` jalan otomatis di Netlify tiap ada perubahan di `main`: membungkus tiap skill jadi ZIP, menyalin gambar contoh, dan menulis `catalog.json`.
- `site/index.html` adalah halaman situs, membaca `catalog.json`.

Coba di laptop: `npm install` lalu `npm run build`, hasilnya di folder `dist/`.
