// Görsel kütüphanesi. İki kaynak:
//  1) assets/sprites3d/  — kredisiz 3B motorla (motor3d/) çizilmiş hareketli hayvan, araç, eşya (kare şeritleri + büyük kapak kareleri)
//  2) assets/sprites/    — aile (Anne, Baba İbrahim, Ada, Uras): onaylı 2B çizimler + aile3 şeritleri (tools/aile_canlandir.py)
// Her görsel BİR KEZ üretilir ve hep buradan kullanılır (kullanıcı, 2026-12-22). Yan görünümlüler SAĞA bakar.
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, '..', 'assets', 'sprites'), D3 = path.join(__dirname, '..', 'assets', 'sprites3d');
const oku = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch (e) { return {}; } };
const KAT = oku(path.join(DIR, 'katalog.json')), K3 = oku(path.join(D3, 'katalog.json')), KA = oku(path.join(DIR, 'aile_hareket.json'));
const S = {};
for (const [k, v] of Object.entries(KAT)) {
  if (k.startsWith('_') || v.kullan === false) continue;
  const f = path.join(DIR, v.dosya || k + '.png');
  if (!fs.existsSync(f)) continue;
  const b = fs.readFileSync(f);
  S[k] = { ...v, w: b.readUInt32BE(16), h: b.readUInt32BE(20), data: b.toString('base64') };
}
for (const [k, v] of Object.entries(K3)) S[k] = { ...v, b3: true };
const sade = e => String(e).replace(/\uFE0F/g, '');
const EMO = {};
for (const [k, v] of Object.entries(S)) for (const e of v.emoji || []) EMO[sade(e)] = k;

const has = (k, tur) => !!S[k] && (!tur || S[k].tur === tur);
const byEmoji = e => EMO[sade(e)] || null;
const get = k => S[k];
const ucB = k => !!(S[k] && S[k].b3);
const ucBe = e => ucB(typeof e === 'string' && e[0] === '@' ? e.slice(1) : byEmoji(e));
const b64 = f => fs.readFileSync(f).toString('base64');

// Sayfaya bir kez gömülen tanımlar. Yalnız `metin` (timeline/episode JSON) içinde geçen modeller gömülür.
// Oyuncu (actor) olanların tüm hareketleri, yalnız simge olarak geçenlerin duruş kareleri; kapak=true ise büyük kareler.
const KULLAN = new Set();
function defs(metin = '', { kapak = false, W = 1920, H = 1080, arka = null } = {}) {
  let o = '';
  for (const [k, s] of Object.entries(S)) if (!s.b3) o += `<image id="spr_${k}" width="${s.w}" height="${s.h}" href="data:image/png;base64,${s.data}"/>`;
  for (const [k, a] of Object.entries(KA)) if (S[k]) for (const [h, v] of Object.entries(a.hareket))
    o += `<image id="ail_${k}_${h}" width="${v.cw * v.c}" height="${v.ch * Math.ceil(v.n / v.c)}" href="data:image/webp;base64,${b64(path.join(DIR, `${k}_${h}.webp`))}"/>`;
  const m = sade(metin), oyuncu = new Set([...m.matchAll(/"e"\s*:\s*"([^"]+)"/g)].map(x => x[1]));
  for (const [k, s] of Object.entries(S)) {
    if (!s.b3) continue;
    const ad = [k, ...(s.emoji || [])], act = ad.some((a, i) => oyuncu.has(i ? sade(a) : '@' + a));
    const gecer = act || m.includes(`"@${k}"`) || (s.emoji || []).some(e => m.includes(sade(e))) || k === 'bulut' || k === 'ay';
    if (!gecer) continue; KULLAN.add(k);
    for (const [h, v] of Object.entries(s.hareket)) {
      if (kapak && kapakli(s)) continue;
      if (!act && !['idle', 'drive', 'joy'].includes(h)) continue;
      o += `<image id="s3_${k}_${h}" width="${v.cw * v.c}" height="${v.ch * Math.ceil(v.n / v.c)}" href="data:image/webp;base64,${b64(path.join(D3, `${k}_${h}.webp`))}"/>`;
    }
    if (kapak) for (const [h, v] of Object.entries(s.kapak || {})) o += `<image id="s3b_${k}_${h}" width="${v.w}" height="${v.h}" href="data:image/webp;base64,${b64(path.join(D3, `${k}_buyuk_${h}.webp`))}"/>`;
  }
  KAPAK = kapak;
  return `<svg width="0" height="0" style="position:absolute"><defs>${o}<radialGradient id="s3g"><stop offset="0" stop-color="#1B1030" stop-opacity=".46"/><stop offset=".55" stop-color="#1B1030" stop-opacity=".26"/><stop offset="1" stop-color="#1B1030" stop-opacity="0"/></radialGradient>${arka ? arka(W, H) : ''}</defs></svg>`;
}
let KAPAK = false;
const kapakli = s => s.tur !== 'esya' || !!(s.kapak && s.kapak.kapak);   // yüzlü gök cisimleri de kapakta büyük ifadeli kareyle durur
// Şeritten tek kare: kesme kutusu iç içe <svg> ile
const kare = (id, v, i, sc, x, y) => `<svg x="${(x - v.ox * sc).toFixed(2)}" y="${(y - v.oy * sc).toFixed(2)}" width="${(v.cw * sc).toFixed(2)}" height="${(v.ch * sc).toFixed(2)}" viewBox="${(i % v.c) * v.cw} ${Math.floor(i / v.c) * v.ch} ${v.cw} ${v.ch}" preserveAspectRatio="none"><use href="#${id}"/></svg>`;

// Motorun hareket adları → modelde çizilmiş hareketler
const ESLE = { idle: 'idle', walk: 'walk', run: 'run', jump: 'joy', happy: 'joy', cheer: 'joy', excited: 'joy', dance: 'joy', sad: 'sad', tired: 'sad', sleep: 'sleep', wave: 'talk', talk: 'talk', shake: 'idle', hide: 'idle', spin: 'idle', fly: 'run',
  drive: 'drive', stuck: 'drive', pull: 'drive', dig: 'dig', lift: 'dig', dump: 'dig' };
const ph = k => [...k].reduce((a, c) => a + c.charCodeAt(0), 0) % 7;
function sec(s, act, talk) {
  const A = s.hareket; let h = ESLE[act] || act;
  if (talk && A.talk && !['walk', 'run', 'fly'].includes(act)) h = 'talk';
  if (s.tur === 'arac') { if (['walk', 'run', 'fly'].includes(act)) h = 'drive'; if (['sad', 'sleep', 'talk'].includes(h)) h = 'idle'; if (h === 'dig' && !A.dig) h = 'idle'; }
  if (act === 'collect' && !A.collect) h = 'collect_mavi';
  return A[h] ? h : A.idle ? 'idle' : Object.keys(A)[0];
}
const KAPAK_ESLE = { talk: 'kapak', idle: 'kapak', walk: 'run', dig: 'drive' };
function draw3(k, size, o) {
  const s = S[k], t = o.t || 0, act = o.act || 'idle', h = sec(s, act, o.talk), taban = size * 0.45;
  const sc = size / Math.max(s.w, s.h); let govde, hop = 0;
  if (KAPAK && kapakli(s)) {
    let b = ['happy', 'cheer', 'excited'].includes(act) ? (o.goz === 'kapali' ? 'joy' : 'kapak') : KAPAK_ESLE[h] || h; if (['korku', 'surprise'].includes(act)) b = 'korku'; if (!s.kapak[b]) b = Object.keys(s.kapak)[0];
    const v = s.kapak[b]; if (b === 'joy') hop = .8;
    govde = `<use href="#s3b_${k}_${b}" transform="translate(${(-v.ox * sc / v.k).toFixed(2)},${(taban - v.oy * sc / v.k).toFixed(2)}) scale(${(sc / v.k).toFixed(5)})"/>`;
  } else {
    const v = s.hareket[h], u = (((t + ph(k) * .31) / v.sn) % 1 + 1) % 1, i = Math.floor(u * v.n) % v.n;
    if (h === 'joy') { const q = (u - .20) / .44; hop = q > 0 && q < 1 ? 4 * q * (1 - q) : 0; }
    govde = kare(`s3_${k}_${h}`, v, i, sc, 0, taban);
  }
  // Temas gölgesi: havadayken küçülür ve açılır (taste-skill "contact shadow" kuralı)
  const uc = ['bulut', 'ay', 'gunes', 'dunya', 'mars', 'jupiter', 'saturn', 'merkur', 'venus', 'uranus', 'neptun', 'roket'].includes(k), gk = 1 - .32 * hop, gw = s.w * sc * (s.tur === 'arac' ? .56 : .50) * gk;
  const golge = o.golge === false || uc ? '' : `<ellipse cx="0" cy="${(taban - size * .012).toFixed(1)}" rx="${gw.toFixed(1)}" ry="${(gw * .19).toFixed(1)}" fill="url(#s3g)" opacity="${(1 - .45 * hop).toFixed(2)}"/>`;
  return golge + govde;
}
// Ham çizim (2B): ayak tabanı ortası (0,0), yükseklik hpx, gerekiyorsa sağa çevrilmiş
function raw(k, hpx) {
  const s = S[k], sc = hpx / s.h, flip = s.yon === 'sol' ? -1 : 1;
  return `<use href="#spr_${k}" transform="scale(${flip},1) translate(${(-s.w * sc / 2).toFixed(1)},${(-hpx).toFixed(1)}) scale(${sc.toFixed(5)})"/>`;
}
// Hayvan / araç / eşya: (0,0) merkezli, duruşun en uzun kenarı = size; ayak çizgisi 0.45*size.
function drawFit(k, size, o = {}) {
  const s = S[k]; if (!s) return '';
  if (s.b3) return draw3(k, size, o);
  const hpx = s.h >= s.w ? size : size * s.h / s.w, base = size * 0.45, t = (o.t || 0) + ph(k), sy = 1 + Math.sin(t * 2.2) * 0.012;
  return `<g transform="translate(0,${base}) scale(1,${sy.toFixed(4)})">${raw(k, hpx)}</g>`;
}
// Aile (2B çizim, önceden canlandırılmış kareler): ayak tabanı ortası (0,0), boy ht
function aile(k, ht, h, t) {
  const a = KA[k]; if (!a || !a.hareket[h]) return null;
  const v = a.hareket[h], u = ((t / v.sn) % 1 + 1) % 1, i = Math.floor(u * v.n) % v.n;
  return kare(`ail_${k}_${h}`, v, i, ht / a.h, 0, 0);
}
// AİLENİN GERÇEK BOYLARI (kullanıcı, 2026-12-23): Baba 180, Anne 165, Uras 120, Ada 100 cm. Video, araba, kapak, Shorts: her yerde bu oran.
// Aynı sahnedeki aile üyelerinin `size` değeri tek ölçeğe çekilir: en büyük yazılana göre herkes kendi santimetresini alır. `do` içindeki size aile için geçersizdir.
const BOY = { baba3: 180, anne3: 165, uras3: 120, ada3: 100 };
for (const k of Object.keys(BOY)) for (const m of ['_kis', '_bahar']) BOY[k + m] = BOY[k];   // mevsim kıyafetleri (tools/mevsim.py) aynı boydadır
function boyla(o) {
  if (!o || typeof o !== 'object') return o;
  if (Array.isArray(o)) {
    const k = e => typeof e === 'string' && e[0] === '@' && BOY[e.slice(1)] && S[e.slice(1)] ? e.slice(1) : null, A = o.map((a, i) => [a, a && k(a.e), i]).filter(x => x[1]);
    if (A.length) { const uz = m => Math.max(S[m].w, S[m].h) / S[m].h, px = Math.max(...A.map(([a, m]) => (a.size || 260) / uz(m) / BOY[m])); for (const [a, m] of A) a.size = +(px * BOY[m] * uz(m)).toFixed(2); }
    o.forEach(boyla); return o;
  }
  if (Array.isArray(o.show && o.show.actors)) for (const l of o.lines || []) for (const [i, d] of Object.entries(l.do || {})) { const a = o.show.actors[i]; if (a && typeof a.e === 'string' && BOY[a.e.slice(1)]) delete d.size; }
  Object.values(o).forEach(boyla); return o;
}
module.exports = { boyla, BOY, sec, KAT3: K3, defs, has, byEmoji, get, raw, drawFit, ucB, ucBe, aile, sade, katalog: KAT };
