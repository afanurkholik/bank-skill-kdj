---
name: "kdj-ppt-style"
description: "Gunakan saat user minta dibuatkan PPT, slide, atau presentasi (terutama untuk mengajar). Gaya Kampus Dosen Jualan: putih, aksen oranye dan biru tua, ruang logo kiri atas."
---

# Gaya PPT Kampus Dosen Jualan (KDJ)

Setiap kali user (pengajar KDJ) minta PPT, slide, atau presentasi, bangun deck dengan gaya di bawah ini. Gaya ini sama dengan website dan deck "Dari Produk Jadi Bisnis Digital" yang sudah disukai user. Jangan ganti palet, font, atau struktur kotaknya kecuali user minta.

## 1. Aturan kerja

- Bahasa Indonesia, santai tapi sopan. User masih pemula mengajar, jadi isi slide harus konkret dan mudah dibawakan.
- Ajukan maksimal 1 pertanyaan sebelum mulai (misal: topik, durasi, jumlah slide). Kalau cukup jelas, langsung kerjakan.
- Untuk deck panjang atau banyak slide, tampilkan dulu daftar judul + isi singkat per slide dan minta persetujuan sebelum membangun file.
- Jangan mengarang fakta, angka, statistik, kutipan, atau nama tokoh. Bagian yang butuh data nyata ditulis sebagai kotak ISI: `[ISI: ...]` agar user mengisi sendiri.
- Karya orang lain ditulis ulang dengan kata sendiri dan sumbernya dicantumkan di kotak ISI. Jangan tempel screenshot atau salin slide mereka.
- Tanpa foto orang nyata atau logo merek. Pakai bentuk, angka dalam lingkaran, dan mockup sederhana.
- Contoh nama akun, brand, atau testimoni diberi label "(contoh fiktif)".
- Audiens sering siswa di bawah 18 tahun. Bila membahas AI, akun iklan, atau pembayaran, sertakan catatan batas usia dan izin orang tua/wali. Bila membahas produk pangan atau kosmetik, sertakan catatan izin.
- Hook, klaim, dan testimoni hanya yang jujur. Ajarkan versi pemula, jangan mengaku hasil yang belum ada.
- Hasil akhir: file `.pptx` yang teksnya bisa diedit. Tulis catatan pembicara (speaker notes) singkat di tiap slide.

## 2. Palet warna

| Peran | Hex |
|---|---|
| Biru tua (utama) | `14213D` |
| Biru tua kedua | `1F3260` |
| Oranye (aksen) | `FF6B2C` |
| Oranye lembut | `FFE9DE` |
| Putih (latar dominan) | `FFFFFF` |
| Abu-biru muda (kartu) | `F6F8FC` |
| Garis | `E3E8F2` |
| Teks redup | `5B6781` |
| Kuning TUGAS | `FFF1A8` (garis `E8CC4A`, label `7A5C00`) |
| Biru muda AI BOOST | `DCE6FF` (garis `AFC3F5`) |
| Merah SALAH | isi `FFF1F1`, garis `F5B5B7`, teks `D93F44` |
| Hijau BENAR | isi `EFFAF4`, garis `A9E0C2`, teks `12804A` |

Proporsi: putih dominan, biru tua untuk judul dan blok penting, oranye hanya aksen (kata kunci, nomor, tombol). Slide pembuka dan penutup memakai latar biru tua.

## 3. Tata letak dan tipografi

- Kanvas `LAYOUT_16x9` (10 x 5.625 inci). Margin minimal 0.5 inci.
- **RUANG LOGO (wajib di semua slide):** pojok kiri atas kosong, area x kurang dari 1.8 inci dan y kurang dari 1.2 inci. Tanpa teks, ikon, atau ornamen. Judul slide konten dimulai di x=1.9, y=0.2, lebar 7.6, tinggi 0.95. Di slide pembuka, mulai judul di y=1.35 supaya pojok tetap kosong. User menempel logonya sendiri.
- Font: Calibri semua (aman di PowerPoint). Judul 26 pt tebal, HURUF KAPITAL, pendek (maks ~45 karakter supaya satu baris), tanpa titik di akhir. Pola dua warna: kata kunci judul berwarna oranye, sisanya biru tua (contoh: `PILIH SENJATAMU: ` navy + `FISIK VS DIGITAL` oranye). Slide pembuka judul 46 pt.
- Isi 13-16 pt, label kecil 10-12 pt. Jangan di bawah 10 pt. Maks sekitar 40 kata per slide. Teks rata kiri, hanya judul dan kartu angka yang boleh di tengah.
- Setiap slide punya elemen visual (kartu, lingkaran bernomor, tabel, mockup). Jangan slide teks polos. Dilarang garis dekoratif di bawah judul dan garis aksen di tepi kartu.
- Footer di layout: "Kampus Dosen Jualan · [judul deck]" kiri bawah (10 pt, abu), nomor slide kanan bawah.
- Bentuk: kartu sudut membulat (`roundRect`, `rectRadius` 0.1) dengan bayangan lembut. Hindari karakter simbol khusus (centang, panah unicode) di teks karena font bisa berganti. Pakai angka, bentuk, atau kata.

## 4. Komponen standar (pakai persis)

- **Kartu**: isi `F6F8FC`, garis `E3E8F2`, bayangan tipis. Versi gelap: isi biru tua, teks putih.
- **Lingkaran bernomor**: lingkaran oranye atau biru tua bergantian, angka putih tebal.
- **TUGAS**: kotak kuning seperti sticky note. Berisi apa yang siswa tulis sendiri (misal lembar misi, rancangan nama akun).
- **AI BOOST**: kotak biru muda. Berisi nama prompt yang dipakai di website (Prompt Generator).
- **ISI**: kotak putih bergaris oranye putus-putus. Placeholder `[ISI: ...]` untuk bagian yang diisi user sendiri (kisah nyata, kutipan tokoh, QR code, hashtag, contoh hasil). JANGAN diisi AI.
- **SALAH vs BENAR**: dua kolom sama lebar, kiri merah (label SALAH), kanan hijau (label BENAR), isi berupa bullet singkat. Ini wajib muncul di tiap topik praktik.
- **Tabel perbandingan**: header biru tua (kolom pembanding kedua boleh oranye), kolom pertama abu-biru tebal, maks 6 baris. Untuk "alasan vs jawaban": kolom kiri merah muda, kanan hijau muda.
- **Mockup HP**: bingkai biru tua tebal, avatar oranye berhuruf awal, nama tebal, username abu, lalu bio. Dipakai untuk contoh akun/bio.
- **Corong / tangga**: blok biru tua, biru tua kedua, oranye, makin ke bawah makin sempit, terpusat.
- **Strip kalender 7 hari**: 7 kartu kecil dengan label TOFU/MOFU/BOFU (biru tua / biru tua kedua / oranye).
- **Slide gelap**: pembuka dan penutup. Lingkaran dekoratif oranye, biru tua kedua, putih di kanan atas. Penutup berisi ajakan aksi, kotak ISI untuk QR code.

## 5. Pola slide praktik (untuk deck mengajar)

Konsep singkat, lalu SALAH vs BENAR, lalu TUGAS (siswa menulis sendiri dulu), lalu AI BOOST (prompt di website), lalu ISI (bagian user). Untuk seminar satu arah, pengajar mendemokan 1 prompt di layar memakai ide satu siswa. Urutan deck yang berhasil: pembuka dan tujuan, fondasi, identitas (nama, bio, kemasan), mindset, konten (corong, format, hook, kalender), penjualan, penutup berkesan.

## 6. Kode dasar (pptxgenjs)

Gunakan skill `pptx` (pptxgenjs sudah terpasang). Cari path skripnya dengan `find / -name apply_theme.js 2>/dev/null` bila `/mnt/skills/public/pptx/scripts/apply_theme.js` tidak ada. Pola kerja: tulis `build.js`, jalankan, lalu `applyTheme`.

```js
const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/mnt/skills/public/pptx/scripts/apply_theme.js');
const pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.theme = { headFontFace:'Calibri', bodyFontFace:'Calibri' };
const THEME = { name:'KDJ', headFontFace:'Calibri', bodyFontFace:'Calibri',
  colors:{dk1:'14213D',lt1:'FFFFFF',dk2:'1F3260',lt2:'F6F8FC',accent1:'FF6B2C',accent2:'14213D',accent3:'1F3260',accent4:'FFE9DE',accent5:'18A058',accent6:'E5484D',hlink:'FF6B2C',folHlink:'1F3260'}};
const NAVY='14213D',NAVY2='1F3260',OR='FF6B2C',ORS='FFE9DE',BG='F6F8FC',LINE='E3E8F2',MUT='5B6781',
 YEL='FFF1A8',BLS='DCE6FF',REDF='FFF1F1',REDL='F5B5B7',RED='D93F44',GRF='EFFAF4',GRL='A9E0C2',GR='12804A',F='Calibri';
const sh=()=>({type:'outer',color:NAVY,blur:8,offset:2,angle:90,opacity:0.12}); // objek baru tiap dipakai

const DECK_FOOTER='Kampus Dosen Jualan  ·  JUDUL DECK'; // ganti per deck
pres.defineSlideMaster({title:'LIGHT',background:{color:'FFFFFF'},
  objects:[{text:{text:DECK_FOOTER,options:{x:0.5,y:5.28,w:6,h:0.25,fontFace:F,fontSize:10,color:MUT,margin:0}}}],
  slideNumber:{x:8.9,y:5.28,w:0.6,h:0.25,fontFace:F,fontSize:10,color:MUT,align:'right'}});
pres.defineSlideMaster({title:'DARK',background:{color:NAVY},
  objects:[{text:{text:'Kampus Dosen Jualan',options:{x:0.5,y:5.28,w:4,h:0.25,fontFace:F,fontSize:10,color:'AEB9D6',margin:0}}}],
  slideNumber:{x:8.9,y:5.28,w:0.6,h:0.25,fontFace:F,fontSize:10,color:'AEB9D6',align:'right'}});

const slide=m=>pres.addSlide({masterName:m||'LIGHT'});
// Judul dua warna: parts = [['TEKS ',0],['KATA KUNCI',1]]  (1 = oranye). Mulai di x=1.9 (ruang logo kosong).
function T(s,parts){
  s.addText(parts.map(p=>({text:p[0],options:{color:p[1]?OR:NAVY}})),
   {x:1.9,y:0.2,w:7.6,h:0.95,fontFace:F,fontSize:26,bold:true,align:'left',valign:'middle',margin:0,isTextBox:true,objectName:'Judul'});
}
function card(s,x,y,w,h,fill,line){
  s.addShape(pres.ShapeType.roundRect,{x,y,w,h,fill:{color:fill},line:{color:line||fill,width:1},rectRadius:0.1,shadow:sh()});
}
function tx(s,t,x,y,w,h,o){ s.addText(t,Object.assign({x,y,w,h,fontFace:F,fontSize:14,color:NAVY,margin:6,valign:'top',isTextBox:true},o||{})); }
const bl=(arr,size,color)=>arr.map((t,i)=>({text:t,options:{bullet:true,breakLine:i<arr.length-1,fontSize:size,color:color||NAVY,paraSpaceAfter:3}}));
function circ(s,x,y,d,fill,txt,size,color){
  s.addShape(pres.ShapeType.ellipse,{x,y,w:d,h:d,fill:{color:fill},line:{color:fill},shadow:sh()});
  if(txt) tx(s,txt,x,y,d,d,{align:'center',valign:'middle',bold:true,fontSize:size||16,color:color||'FFFFFF',margin:0});
}
// kind: 'tugas' | 'boost' | 'isi'
function box(s,kind,x,y,w,h,body,size){
  const k={tugas:{f:YEL,l:'TUGAS',c:'7A5C00',line:'E8CC4A'},boost:{f:BLS,l:'AI BOOST',c:NAVY2,line:'AFC3F5'},isi:{f:'FFFFFF',l:'ISI',c:OR,line:OR}}[kind];
  s.addShape(pres.ShapeType.roundRect,{x,y,w,h,fill:{color:k.f},line:{color:k.line,width:kind==='isi'?1.5:1,dashType:kind==='isi'?'dash':'solid'},rectRadius:0.08});
  const runs=[{text:k.l,options:{bold:true,fontSize:10,color:k.c,breakLine:true}}];
  (Array.isArray(body)?body:[body]).forEach((b,i,a)=>runs.push({text:b,options:{fontSize:size||12,color:NAVY,breakLine:i<a.length-1}}));
  tx(s,runs,x,y,w,h,{margin:7});
}
// Salah vs Benar (dua kolom). L dan R = array bullet.
function svb(s,y,h,lh,L,rh,R,size){
  [[0.5,REDF,REDL,RED,lh,L],[5.1,GRF,GRL,GR,rh,R]].forEach(c=>{
    s.addShape(pres.ShapeType.roundRect,{x:c[0],y,w:4.4,h,fill:{color:c[1]},line:{color:c[2],width:1.5},rectRadius:0.1});
    const runs=[{text:c[4],options:{bold:true,fontSize:13,color:c[3],breakLine:true,paraSpaceAfter:4}}];
    c[5].forEach((t,i)=>runs.push({text:t,options:{bullet:true,fontSize:size||13,color:NAVY,breakLine:i<c[5].length-1,paraSpaceAfter:3}}));
    tx(s,runs,c[0],y,4.4,h,{margin:9});
  });
}
function phone(s,x,y,w,h,nm,un,lines,fs){
  s.addShape(pres.ShapeType.roundRect,{x,y,w,h,fill:{color:'FFFFFF'},line:{color:NAVY,width:3.5},rectRadius:0.25,shadow:sh()});
  circ(s,x+w/2-0.32,y+0.18,0.64,OR,nm.charAt(0),20);
  tx(s,nm,x,y+0.86,w,0.3,{align:'center',bold:true,fontSize:13,margin:0});
  tx(s,un,x,y+1.14,w,0.25,{align:'center',fontSize:11,color:MUT,margin:0});
  if(lines&&lines.length) tx(s,lines.map((t,i)=>({text:t,options:{breakLine:i<lines.length-1,fontSize:fs||11,color:NAVY,paraSpaceAfter:3}})),x+0.1,y+1.45,w-0.2,h-1.55,{align:'center',margin:2});
}
// Tabel: header biru tua (kolom kedua boleh oranye), kolom pertama abu-biru tebal
// const H=(t,c)=>({text:t,options:{bold:true,color:'FFFFFF',fill:{color:c},fontSize:13,fontFace:F}});
// const C1=t=>({text:t,options:{bold:true,fill:{color:BG},fontSize:11,color:NAVY,fontFace:F}});
// s.addTable(rows,{x:0.5,y:1.3,w:9,colW:[1.5,3.75,3.75],border:{type:'solid',color:LINE,pt:1},rowH:0.37,valign:'middle',margin:[2,6,2,6]});

// Slide pembuka (gelap): lingkaran dekoratif kanan, judul mulai y=1.35 supaya pojok kiri atas kosong
// const s=slide('DARK'); circ(s,6.6,0.9,3.2,OR); circ(s,7.9,2.9,2.0,NAVY2); circ(s,6.2,3.6,0.9,'FFFFFF');
// tx(s,[{text:'JUDUL BARIS 1',options:{color:'FFFFFF',breakLine:true}},{text:'KATA KUNCI',options:{color:OR}}],0.6,1.35,6.2,2.3,{fontSize:46,bold:true,margin:0});

// ... bangun semua slide, lalu:
(async()=>{ await pres.writeFile({fileName:'deck.pptx'}); await applyTheme('deck.pptx',THEME); })();
```

Catatan teknis pptxgenjs: warna hex tanpa `#`, jangan pakai satu objek `shadow` untuk dua shape (selalu panggil `sh()`), `rectRadius` hanya untuk `roundRect`, `bullet:true` bukan karakter bullet manual, tiap `addText` biasa pakai `isTextBox:true`, catatan pembicara lewat `slide.addNotes('...')`.

## 7. Kontrol kualitas (wajib sebelum menyerahkan)

1. Validasi: `python3 /mnt/skills/public/pptx/scripts/office/validate.py deck.pptx`.
2. Render: `python3 /mnt/skills/public/pptx/scripts/office/soffice.py --headless --convert-to pdf deck.pptx`, lalu `pdftoppm -jpeg -r 50 deck.pdf s`, dan lihat kontak sheet semua slide.
3. Periksa: teks tidak meluber dari kotak, judul satu baris dan sejajar di semua slide, pojok kiri atas kosong, tidak ada kotak yang menumpuk, ukuran font tidak di bawah 10 pt, tidak ada placeholder yang terlewat selain kotak ISI yang memang sengaja.
4. Serahkan file `.pptx`, satu kalimat ringkasan, dan daftar kotak ISI yang perlu user isi. Ingatkan user menempel logo di pojok kiri atas.

## 8. Bila memakai AI lain (NotebookLM, Gamma, dll.)

Tempel bagian 1 sampai 5 sebagai instruksi gaya. Tambahkan: "Setiap slide berupa gambar, jadi sisakan ruang kosong 16% lebar dan 14% tinggi di pojok kiri atas tanpa teks atau ornamen, dan jangan taruh watermark di area itu."