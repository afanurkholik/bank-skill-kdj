// Build Bank Skill: baca folder skills/, bungkus tiap skill jadi ZIP,
// salin gambar contoh, lalu tulis dist/catalog.json untuk halaman web.
import fs from "node:fs";
import path from "node:path";
import JSZip from "jszip";

const ROOT = path.dirname(new URL(import.meta.url).pathname);
const SKILLS = path.join(ROOT, "skills");
const DIST = path.join(ROOT, "dist");
const REPO = process.env.REPOSITORY_URL || "";

fs.rmSync(DIST, { recursive: true, force: true });
fs.mkdirSync(path.join(DIST, "zip"), { recursive: true });
fs.mkdirSync(path.join(DIST, "contoh"), { recursive: true });

// "kunci: nilai" per baris, baris "#" diabaikan
const readKV = (file) => {
  const out = {};
  if (!fs.existsSync(file)) return out;
  for (const line of fs.readFileSync(file, "utf8").split(/\r?\n/)) {
    if (!line.trim() || line.trim().startsWith("#")) continue;
    const i = line.indexOf(":");
    if (i > 0) out[line.slice(0, i).trim().toLowerCase()] = line.slice(i + 1).trim();
  }
  return out;
};

// frontmatter SKILL.md (name, description)
const readFront = (file) => {
  const t = fs.readFileSync(file, "utf8");
  const m = t.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  const out = {};
  if (m) for (const line of m[1].split(/\r?\n/)) {
    const i = line.indexOf(":");
    if (i > 0) out[line.slice(0, i).trim()] = line.slice(i + 1).trim().replace(/^["']|["']$/g, "");
  }
  return out;
};

const walk = (dir, base = dir) => fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
  const p = path.join(dir, e.name);
  if (e.name.startsWith(".") || e.name === "_bank") return [];
  return e.isDirectory() ? walk(p, base) : [path.relative(base, p)];
});

const catalog = [];
const errors = [];
const IMG = /\.(jpe?g|png|webp|gif)$/i;

for (const slug of fs.readdirSync(SKILLS).sort()) {
  const dir = path.join(SKILLS, slug);
  if (!fs.statSync(dir).isDirectory()) continue;
  const skillMd = path.join(dir, "SKILL.md");
  if (!fs.existsSync(skillMd)) { errors.push(`${slug}: tidak ada SKILL.md, dilewati`); continue; }

  const fm = readFront(skillMd);
  const info = readKV(path.join(dir, "_bank", "info.txt"));

  // ZIP: <slug>/... (tanpa folder _bank)
  const zip = new JSZip();
  for (const rel of walk(dir)) zip.file(`${slug}/${rel.split(path.sep).join("/")}`, fs.readFileSync(path.join(dir, rel)));
  fs.writeFileSync(path.join(DIST, "zip", `${slug}.zip`), await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));

  // contoh: "file.jpg | link | judul"
  const contoh = [];
  const cFile = path.join(dir, "_bank", "contoh.txt");
  if (fs.existsSync(cFile)) {
    for (const line of fs.readFileSync(cFile, "utf8").split(/\r?\n/)) {
      if (!line.trim() || line.trim().startsWith("#")) continue;
      const [img = "", url = "", judul = ""] = line.split("|").map((s) => s.trim());
      const src = path.join(dir, "_bank", img);
      if (img && IMG.test(img) && fs.existsSync(src)) {
        const out = `${slug}--${img.replace(/[^\w.-]/g, "_")}`;
        fs.copyFileSync(src, path.join(DIST, "contoh", out));
        contoh.push({ img: `contoh/${out}`, url, judul });
      } else if (img) errors.push(`${slug}: gambar "${img}" tidak ditemukan di _bank/`);
    }
  }

  catalog.push({
    id: fm.name || slug,
    slug,
    nama: info.nama || fm.name || slug,
    kategori: info.kategori || "Lainnya",
    akun: info.akun || "",
    masukan: info.masukan || "",
    hasil: info.hasil || "",
    ringkas: info.ringkas || fm.description || "",
    pembuat: info.pembuat || "",
    zip: `zip/${slug}.zip`,
    contoh,
  });
}

fs.writeFileSync(path.join(DIST, "catalog.json"), JSON.stringify({ dibuat: new Date().toISOString(), repo: REPO, skills: catalog }, null, 1));
for (const f of fs.readdirSync(path.join(ROOT, "site"))) fs.copyFileSync(path.join(ROOT, "site", f), path.join(DIST, f));

console.log(`Bank Skill: ${catalog.length} skill, ${catalog.reduce((n, s) => n + s.contoh.length, 0)} contoh`);
for (const e of errors) console.warn("PERINGATAN:", e);
