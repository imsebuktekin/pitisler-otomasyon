// Arka planlar: 3B sahne (motor3d/sahne.hpp → assets/arka/<ad>[_dik].webp, gökyüzü saydam) + desen/degrade gökyüzü + süzülen 3B bulutlar.
// Gökyüzü ve soyut desen reçeteleri pattern-craft'tan uyarlandı (MIT, © 2025 Megh Bari; bkz. .claude/skills/pitisler-gorsel/LISANSLAR.md).
// Kullanım: bg="park" | "farm" | "road" | "sehir" | "orman" | "winter" | "night" | "sea" | "space" | "home" | "mutfak" | "insaat" | "sunburst" (soyut)
//   Gökyüzü değiştirme: bg="farm@gunbatimi" (gunduz, sabah, gunbatimi, gece, masal, kis, deniz, uzay)
//   Soyut tema: bg="sunburst@seker" (gunes, seker, nane, gok, mor, seftali)
const fs = require('fs'), path = require('path');
const SP = require('./sprites.js');
const DIR = path.join(__dirname, '..', 'assets', 'arka');
const var_ = f => fs.existsSync(path.join(DIR, f));
const GOK_OF = { park: 'gunduz', farm: 'gunduz', road: 'gunduz', sehir: 'gunduz', orman: 'sabah', winter: 'kis', night: 'gece', sea: 'deniz', space: 'uzay', insaat: 'gunduz' };
const IC = new Set(['home', 'mutfak']);
const ALIAS = { ciftlik: 'farm', yol: 'road', kis: 'winter', gece: 'night', deniz: 'sea', uzay: 'space', ev: 'home', forest: 'orman', city: 'sehir', kitchen: 'mutfak' };
const coz = name => { const [a, b] = String(name || '').split('@'); const n = ALIAS[a] || a; return [n, b]; };
const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// Gökyüzü reçeteleri: [düşey degrade durakları], [ışık lekeleri: cx, cy, r, renk, opaklık]
const GOK = {
  gunduz: { g: ['#4FB4F7', '#8FD3FB', '#D9F1FF', '#FFF6DF'], l: [[.84, .13, .34, '#FFF3B0', .95], [.15, .45, .45, '#FFFFFF', .45]], bulut: 1, gunes: [.86, .13] },
  sabah: { g: ['#8CCBF5', '#C9E9F6', '#FFF1D2', '#FFE2B8'], l: [[.5, .30, .55, '#FFF7D0', .9], [.15, .15, .4, '#FFFFFF', .35]], bulut: .8 },                 // peachy-sunrise-glow
  gunbatimi: { g: ['#7C6BD0', '#E58BC0', '#FFB88C', '#FFE3A8'], l: [[.5, .50, .42, '#FFF0B0', .95], [.8, .2, .4, '#FF9FC4', .4]], bulut: .75, ton: ['#FF8A4A', .16] }, // dreamy-sunset-gradient
  gece: { g: ['#141a52', '#2b2f86', '#5650a8', '#8a6bbd'], l: [[.8, .18, .38, '#BFC8FF', .35], [.2, .4, .5, '#EC4899', .14]], yildiz: 1, ay: [.80, .19] },          // cosmic-aurora
  masal: { g: ['#C9B2FF', '#F3C9F2', '#FFE0E8', '#FFF3CF'], l: [[.6, .2, .5, '#AF6DFF', .38], [.2, .7, .45, '#FF64B4', .30], [.6, .6, .4, '#FFEBAA', .5]], bulut: .9, isilti: 1 }, // aurora-dream
  kis: { g: ['#8DB9F2', '#BBD6FA', '#E3EEFF', '#F8FBFF'], l: [[.2, .25, .45, '#FFFFFF', .6], [.8, .55, .4, '#C7D2FE', .5]], bulut: .6 },                              // soft-morning-mist
  deniz: { g: ['#46B3F2', '#9ADCF8', '#DDF3F8', '#FFF1D6'], l: [[.80, .16, .36, '#FFF6C0', .95]], bulut: 1, gunes: [.82, .15] },                                     // beach
  uzay: { g: ['#0d0b34', '#1f1a63', '#3a2a86', '#5a3f9e'], l: [[.2, .3, .5, '#38BDF8', .30], [.8, .55, .5, '#8B5CF6', .38], [.6, .15, .4, '#EC4899', .24]], yildiz: 2 },
};
let uid = 0;
function gokyuzu(ad, w, h, t) {
  const G = GOK[ad] || GOK.gunduz, id = 'gk_' + ad, uf = h > w ? .40 : .56;  // ufuk çizgisi: degrade burada biter
  let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${G.g.map((c, i) => `<stop offset="${(i / (G.g.length - 1) * uf).toFixed(3)}" stop-color="${c}"/>`).join('')}</linearGradient>` +
    G.l.map((l, i) => `<radialGradient id="${id}_${i}"><stop offset="0" stop-color="${l[3]}" stop-opacity="${l[4]}"/><stop offset="1" stop-color="${l[3]}" stop-opacity="0"/></radialGradient>`).join('') + '</defs>' +
    `<rect width="${w}" height="${h}" fill="url(#${id})"/>`;
  const m = Math.max(w, h);
  G.l.forEach((l, i) => { s += `<circle cx="${l[0] * w}" cy="${l[1] * h}" r="${l[2] * m * .8}" fill="url(#${id}_${i})"/>`; });
  if (G.yildiz) for (let i = 0; i < 70 * G.yildiz; i++) {  // yıldızlar: farklı hızda parlayan noktalar, birkaçı dört kollu
    const x = rnd(i) * w, y = rnd(i + 50) * h * (G.yildiz > 1 ? .62 : .46), r = 1.2 + rnd(i + 9) * 2.6, o = .45 + .55 * Math.abs(Math.sin(t * (.6 + rnd(i + 3)) + i));
    s += i % 9 ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="${i % 7 ? '#FFFBE0' : '#A8E4FF'}" opacity="${o.toFixed(2)}"/>`
      : `<path transform="translate(${x.toFixed(1)},${y.toFixed(1)}) scale(${(r * .55 * (.8 + .4 * o)).toFixed(2)})" d="M0 -9 Q1.2 -1.2 9 0 Q1.2 1.2 0 9 Q-1.2 1.2 -9 0 Q-1.2 -1.2 0 -9Z" fill="#FFF6C8" opacity="${o.toFixed(2)}"/>`;
  }
  if (G.gunes) { const [gx, gy] = [G.gunes[0] * w, G.gunes[1] * h], R = m * .040; s += `<circle cx="${gx}" cy="${gy}" r="${R * (1.7 + .08 * Math.sin(t * 1.3))}" fill="#FFF3A8" opacity=".45"/><circle cx="${gx}" cy="${gy}" r="${R}" fill="#FFE368"/><circle cx="${gx - R * .2}" cy="${gy - R * .22}" r="${R * .66}" fill="#FFF2A6" opacity=".7"/>`; }
  if (G.ay) { const [gx, gy] = [G.ay[0] * w, G.ay[1] * h]; s += SP.ucB('ay') ? `<g transform="translate(${gx},${gy + Math.sin(t * .5) * 4})">${SP.drawFit('ay', m * .105, { t, golge: false })}</g>` : `<circle cx="${gx}" cy="${gy}" r="${m * .045}" fill="#FFF3C4"/>`; }
  if (G.bulut && SP.ucB('bulut')) [[.16, .15, 230, 9, 1], [.56, .10, 165, 6, .92], [.93, .27, 200, 7.5, .95], [.36, .25, 120, 4, .8]].forEach(([x, y, z, v, o], i) => {
    const zz = z * (h > w ? .95 : 1.15), gen = w + 2 * zz, px = ((x * w + t * v + zz) % gen + gen) % gen - zz;
    s += `<g opacity="${(o * G.bulut).toFixed(2)}" transform="translate(${px.toFixed(1)},${(y * h * (h > w ? .8 : 1) + Math.sin(t * .4 + i * 2) * 5).toFixed(1)})">${SP.drawFit('bulut', zz, { t: 0, golge: false })}</g>`;
  });
  if (G.isilti) for (let i = 0; i < 26; i++) { const o = Math.max(0, Math.sin(t * .9 + i * 1.7)); s += `<path transform="translate(${(rnd(i + 5) * w).toFixed(1)},${(rnd(i + 77) * h * .6).toFixed(1)}) scale(${(.8 + rnd(i) * 1.3).toFixed(2)})" d="M0 -9 Q1.2 -1.2 9 0 Q1.2 1.2 0 9 Q-1.2 1.2 -9 0 Q-1.2 -1.2 0 -9Z" fill="#fff" opacity="${o.toFixed(2)}"/>`; }
  return s;
}
// Soyut arka plan (soru, sayma, başlık sahneleri): parlak merkez + yumuşak ışık yolları + ince nokta deseni (noise/dot pattern) + pastel lekeler
const TEMA = {
  gunes: ['#FFE98A', '#FFC24A', '#FF9A3D', '#FF7FA8', '#FFF6C8'], seker: ['#FFD9EC', '#FF9CCB', '#B78BFF', '#7CC8FF', '#FFF3FA'], nane: ['#D8FFE9', '#7FE3B8', '#35BFA6', '#7CC8FF', '#F3FFF6'],
  gok: ['#DDF5FF', '#86D2FF', '#4AA6F5', '#9C8CFF', '#F2FBFF'], mor: ['#EBDDFF', '#B79BFF', '#7E63E8', '#FF9CCB', '#FAF5FF'], seftali: ['#FFF0D9', '#FFC79A', '#FF9478', '#FFD54A', '#FFF9EE'],
};
function soyut(w, h, cx, cy, t = 0, tema = 'gunes') {
  const [a, b, c, d, e] = TEMA[tema] || TEMA.gunes, id = 'sy_' + tema, R = Math.hypot(w, h), n = 14, don = t * 1.6;
  let s = `<defs><radialGradient id="${id}" gradientUnits="userSpaceOnUse" cx="${cx}" cy="${cy}" r="${R * .62}"><stop offset="0" stop-color="${e}"/><stop offset=".22" stop-color="${a}"/><stop offset=".60" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></radialGradient>
    <radialGradient id="${id}L"><stop offset="0" stop-color="${d}" stop-opacity=".50"/><stop offset="1" stop-color="${d}" stop-opacity="0"/></radialGradient>
    <radialGradient id="${id}R" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="${R * .7}"><stop offset=".08" stop-color="#fff" stop-opacity=".50"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <pattern id="${id}P" width="54" height="54" patternUnits="userSpaceOnUse" patternTransform="rotate(18) translate(${(t * 6 % 54).toFixed(2)},0)"><circle cx="13" cy="13" r="5" fill="#fff" opacity=".28"/><circle cx="40" cy="40" r="3" fill="#fff" opacity=".22"/></pattern></defs>
    <rect width="${w}" height="${h}" fill="url(#${id})"/><circle cx="${w * .06}" cy="${h * .9}" r="${R * .33}" fill="url(#${id}L)"/><circle cx="${w * .97}" cy="${h * .08}" r="${R * .30}" fill="url(#${id}L)"/><g transform="translate(${cx},${cy}) rotate(${don.toFixed(2)})">`;
  for (let i = 0; i < n; i++) { const p = i / n * Math.PI * 2, q = p + Math.PI / n * .9; s += `<path d="M0 0L${(R * Math.cos(p)).toFixed(0)} ${(R * Math.sin(p)).toFixed(0)}L${(R * Math.cos(q)).toFixed(0)} ${(R * Math.sin(q)).toFixed(0)}Z" fill="url(#${id}R)"/>`; }
  return s + `</g><rect width="${w}" height="${h}" fill="url(#${id}P)"/>`;
}
let KAY = 0;   // yoldaki şeritlerin kayması (araç yerinde sürüyorsa render.js açar)
const setKay = v => { KAY = v; };
function sahne(name, w, h, t = 0) {
  const [n, g] = coz(name), dik = h > w;
  if (n === 'sunburst' || !n) return soyut(w, h, w / 2, h * .45, t, g);
  if (!has(n)) return null;
  const G = GOK[g || GOK_OF[n]];
  let s = IC.has(n) ? '' : gokyuzu(g || GOK_OF[n], w, h, t);
  s += `<use href="#arka_${n}${dik ? '_dik' : ''}"/>`;
  if (n === 'road' || n === 'sehir') {  // yolun orta çizgileri
    const y = h * (dik ? YOL.dik : YOL.yatay), a = w * (dik ? .24 : .125); for (let i = -1; i <= Math.ceil(w / a); i++) s += `<rect x="${(i * a - (KAY * 1) % a).toFixed(1)}" y="${y - 6}" width="${a * .52}" height="12" rx="6" fill="#fff" opacity=".92"/>`;
  }
  if (G && G.ton && g) s += `<rect width="${w}" height="${h}" fill="${G.ton[0]}" opacity="${G.ton[1]}"/>`;
  if (g === 'gece' && n !== 'night') s += `<rect width="${w}" height="${h}" fill="#1B2066" opacity=".42"/>`;
  return s;
}
const YOL = { yatay: .742, dik: .640 };
const has = n => var_(`${n}.webp`);
// Yalnız bölümde geçen arka planlar sayfaya gömülür. adlar: bg değerleri
function defs(adlar, w, h) {
  const dik = h > w ? '_dik' : '';
  return [...new Set(adlar.map(a => coz(a)[0]))].filter(has).map(n => `<image id="arka_${n}${dik}" width="${w}" height="${h}" href="data:image/webp;base64,${fs.readFileSync(path.join(DIR, `${n}${dik}.webp`)).toString('base64')}"/>`).join('');
}
const bgler = metin => [...String(metin).matchAll(/"bg"\s*:\s*"([^"]+)"/g)].map(m => m[1]).concat(['park']);
module.exports = { GOK_OF, sahne, soyut, gokyuzu, defs, bgler, has, coz, setKay, TEMA, GOK };
