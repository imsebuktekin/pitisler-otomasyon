// Görsel kütüphanesi (yapay zekâ çizimi şeffaf PNG'ler): assets/sprites/katalog.json
// Kullanıcı kararı (2026-12-22): her görsel BİR KEZ üretilir, depoya kaydedilir ve hep buradan kullanılır.
// Katalog kaydı: { "<anahtar>": { "tur": "aile|hayvan|arac|esya", "dosya": "x.png", "yon": "sag|sol|on",
//   "emoji": ["🐷"], "boy": 750 (yalnız aile), "kullan": true, "kaynak": "...", "tarih": "YYYY-AA-GG", "not": "..." } }
// Yan görünümlü çizimler içeride SAĞA bakacak şekilde düzeltilir (motorun kahramanları ve araçları sağa bakar).
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, '..', 'assets', 'sprites');
let KAT = {};
try { KAT = JSON.parse(fs.readFileSync(path.join(DIR, 'katalog.json'), 'utf8')); } catch (e) { KAT = {}; }
const S = {};
for (const [k, v] of Object.entries(KAT)) {
  if (k.startsWith('_') || v.kullan === false) continue;
  const f = path.join(DIR, v.dosya || k + '.png');
  if (!fs.existsSync(f)) continue;
  const b = fs.readFileSync(f);
  S[k] = { ...v, w: b.readUInt32BE(16), h: b.readUInt32BE(20), data: b.toString('base64') };
}
const EMO = {};
for (const [k, v] of Object.entries(S)) for (const e of v.emoji || []) EMO[e] = k;
// Sayfaya bir kez gömülen tanımlar (render.js ve thumb.js HTML'ine eklenir)
const DEFS = Object.keys(S).length ? `<svg width="0" height="0" style="position:absolute"><defs>${Object.entries(S).map(([k, s]) =>
  `<image id="spr_${k}" width="${s.w}" height="${s.h}" href="data:image/png;base64,${s.data}"/>`).join('')}</defs></svg>` : '';

const has = (k, tur) => !!S[k] && (!tur || S[k].tur === tur);
const byEmoji = e => EMO[e] || null;
const get = k => S[k];
// Ham çizim: ayak tabanı ortası (0,0), yükseklik hpx, gerekiyorsa sağa çevrilmiş
function raw(k, hpx) {
  const s = S[k], sc = hpx / s.h, flip = s.yon === 'sol' ? -1 : 1;
  return `<use href="#spr_${k}" transform="scale(${flip},1) translate(${(-s.w * sc / 2).toFixed(1)},${(-hpx).toFixed(1)}) scale(${sc.toFixed(5)})"/>`;
}
const ph = k => [...k].reduce((a, c) => a + c.charCodeAt(0), 0) % 7;
// Hayvan / araç / eşya: (0,0) merkezli, en uzun kenar = size (heroes.js ve vehicles.js ölçüsü).
// Hareket kalitesi: nefes, yürüme sekmesi, koşuda öne eğilme, sevinçte zıplama (inişte basılma), konuşmada hece ritmi,
// uykuda yavaş nefes ve yatma, üzgünken çökme, araçta motor titreşimi.
function drawFit(k, size, o = {}) {
  const s = S[k]; if (!s) return '';
  const t = (o.t || 0) + ph(k), act = o.act || 'idle';
  const hpx = s.h >= s.w ? size : size * s.h / s.w;
  const base = size * 0.45;  // ayak çizgisi (heroes.js ile aynı: gölge y+0.48*size)
  let y = 0, rot = 0, sx = 1, sy = 1 + Math.sin(t * 2.2) * 0.012;
  if (act === 'walk') { y = -Math.abs(Math.sin(t * 7)) * size * 0.03; rot = Math.sin(t * 7) * 2.5; }
  else if (act === 'run') { y = -Math.abs(Math.sin(t * 12)) * size * 0.06; rot = 5 + Math.sin(t * 12) * 3; }
  else if (['happy', 'cheer', 'jump', 'excited'].includes(act)) {
    const p = Math.abs(Math.sin(t * 6)); y = -p * size * 0.12; if (p < 0.2) { sy *= 0.94; sx *= 1.04; } rot = Math.sin(t * 6) * 3;
  } else if (act === 'sleep') { sy = 0.97 + Math.sin(t * 1.2) * 0.02; rot = -6; }
  else if (act === 'sad' || act === 'tired') { sy = 0.96; rot = -3; }
  else if (act === 'fly' || act === 'wave') { y = Math.sin(t * 4) * size * 0.04; rot = Math.sin(t * 4) * 4; }
  else if (act === 'drive') { y = Math.sin(t * 22) * size * 0.006; rot = Math.sin(t * 3) * 0.6; }
  else if (act === 'dig' || act === 'lift' || act === 'dump') { rot = Math.sin(t * 2) * 2; }
  if (o.talk) { sy += (Math.floor(t * 9) % 2) * 0.035; sx -= (Math.floor(t * 9) % 2) * 0.015; }
  const shadow = (s.tur === 'esya' || o.golge === false) ? '' : `<ellipse cx="0" cy="${base}" rx="${(hpx * s.w / s.h) * 0.34}" ry="${size * 0.04}" fill="#000" opacity="${act === 'jump' || act === 'happy' || act === 'cheer' ? 0.1 : 0.16}"/>`;
  return `${shadow}<g transform="translate(0,${(base + y).toFixed(1)}) rotate(${rot.toFixed(2)}) scale(${sx.toFixed(4)},${sy.toFixed(4)})">${raw(k, hpx)}</g>`;
}
module.exports = { DEFS, has, byEmoji, get, raw, drawFit, katalog: KAT };
