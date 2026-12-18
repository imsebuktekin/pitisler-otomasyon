// Elle yüklenen "Süper Ayı Şarkısı" (7mzE2HRa5P4) için yeni kapak (kullanıcı, 2026-12-18: eski kapak çocuklar için çok kızgındı).
// Kullanım: node assets/manual/super_ayi_kapak.js assets/manual/super_ayi_kapak.jpg
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const E = p => require(path.join(__dirname, '..', '..', 'engine', p));
const TS = E('textstyle.js'), FONTS = E('fonts.js');
const W = 1920, H = 1080, OUT = 'stroke="#3B2A4A" stroke-width="7" stroke-linejoin="round"';

// Videodaki karakterlere sadık: köşeli (blok) gövde, kare kulaklar, taç, siyah bıyık, mikrofon; ama GÜLÜMSEYEN yüz.
// c = [açık, ana, koyu], gem = taç taşı, flip = aynalama (mikrofon tutan el her zaman içe bakar)
function box(x, y, w, h, d, c, extra = '') {
  // önden kutu + üst ve yan yüz (3D blok görünümü)
  const [L, M, D] = c;
  return `<path d="M ${x} ${y} l ${d} ${-d} h ${w} l ${-d} ${d} Z" fill="${L}" ${OUT}/>` +
    `<path d="M ${x + w} ${y} l ${d} ${-d} v ${h} l ${-d} ${d} Z" fill="${D}" ${OUT}/>` +
    `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${M}" ${OUT} ${extra}/>`;
}
function bear(x, y, s, c, gem, flip, glow) {
  const [L, M, D] = c;
  let g = '';
  // parıltı
  g += `<ellipse cx="0" cy="60" rx="330" ry="420" fill="${glow}" opacity=".35" filter="url(#blur)"/>`;
  // bacaklar ve gövde
  g += box(-120, 300, 100, 140, 30, c) + box(20, 300, 100, 140, 30, c);
  g += box(-160, 110, 320, 220, 40, c);
  g += `<rect x="-90" y="150" width="180" height="150" rx="10" fill="${L}" opacity=".55"/>`;
  // el sallayan kol (dışarı, yukarı)
  g += `<g transform="translate(-175,150) rotate(-38)">${box(-55, -200, 60, 210, 22, c)}${box(-70, -265, 90, 75, 22, c)}</g>`;
  // baş
  g += box(-175, -230, 350, 300, 50, c);
  g += `<rect x="-160" y="-215" width="120" height="40" fill="#fff" opacity=".22"/>`;
  // kare kulaklar
  g += box(-175, -300, 85, 70, 25, c) + box(90, -300, 85, 70, 25, c);
  g += `<rect x="-158" y="-285" width="50" height="45" fill="#FFB3C7" opacity=".8"/><rect x="108" y="-285" width="50" height="45" fill="#FFB3C7" opacity=".8"/>`;
  // taç
  g += `<g transform="translate(25,-305)"><path d="M -110 40 L -120 -60 L -55 -10 L 0 -85 L 55 -10 L 120 -60 L 110 40 Z" fill="#FFD23F" ${OUT}/><rect x="-115" y="28" width="230" height="32" fill="#F2A900" ${OUT}/>
    <path d="M 0 -30 l 26 15 v 30 l -26 15 l -26 -15 v -30 Z" fill="${gem}" ${OUT}/><path d="M -10 -18 l 10 -6 l 8 5" stroke="#fff" stroke-width="5" fill="none" opacity=".8"/></g>`;
  // neşeli kaşlar (yukarı kalkık)
  g += `<path d="M -130 -150 Q -90 -185 -45 -160" fill="none" stroke="#2B1D33" stroke-width="16" stroke-linecap="round"/><path d="M 45 -160 Q 90 -185 130 -150" fill="none" stroke="#2B1D33" stroke-width="16" stroke-linecap="round"/>`;
  // büyük, parlak, köşeli-yuvarlak gözler
  for (const sx of [-1, 1]) g += `<rect x="${sx * 88 - 40}" y="-140" width="80" height="92" rx="26" fill="#fff" ${OUT}/><rect x="${sx * 88 - 22}" y="-120" width="48" height="62" rx="18" fill="#2B1D33"/><circle cx="${sx * 88 - 6}" cy="-104" r="11" fill="#fff"/><circle cx="${sx * 88 + 14}" cy="-70" r="6" fill="#fff"/>`;
  // ağız bölgesi (blok burun), burun, bıyık
  g += `<rect x="-85" y="-35" width="170" height="95" rx="14" fill="${L}" ${OUT}/>`;
  g += `<rect x="-24" y="-30" width="48" height="28" rx="10" fill="#2B1D33"/>`;
  g += `<path d="M -8 4 C -30 -6 -60 0 -72 20 C -50 14 -30 20 -8 14 Z" fill="#2B1D33"/><path d="M 8 4 C 30 -6 60 0 72 20 C 50 14 30 20 8 14 Z" fill="#2B1D33"/>`;
  // kocaman gülümseme (şarkı söylüyor)
  g += `<path d="M -55 22 Q 0 100 55 22 Z" fill="#8A1F3D" stroke="#2B1D33" stroke-width="6" stroke-linejoin="round"/><path d="M -30 52 Q 0 80 30 52 Q 0 42 -30 52 Z" fill="#FF6F91"/>`;
  // yanaklar
  g += `<rect x="-160" y="-30" width="55" height="30" rx="15" fill="#FF7FA8" opacity=".7"/><rect x="105" y="-30" width="55" height="30" rx="15" fill="#FF7FA8" opacity=".7"/>`;
  // mikrofon tutan kol (öne, ağzın yanına)
  g += `<g transform="translate(150,90)">${box(-10, 30, 60, 130, 20, c)}</g>`;
  g += `<g transform="translate(135,40) rotate(30)"><rect x="-15" y="0" width="30" height="115" rx="8" fill="#3E4355" ${OUT}/><circle cx="0" cy="-12" r="42" fill="#AEB4C6" ${OUT}/><path d="M -30 -26 h 60 M -38 -10 h 76 M -30 6 h 60" stroke="#6E768C" stroke-width="5"/><circle cx="-13" cy="-26" r="10" fill="#fff" opacity=".7"/></g>`;
  g += box(115, 105, 80, 70, 20, c);
  return `<g transform="translate(${x},${y}) scale(${flip ? -s : s},${s})">${g}</g>`;
}
const note = (x, y, s, col, r) => `<g transform="translate(${x},${y}) rotate(${r}) scale(${s})"><path d="M 0 0 L 0 -90 L 55 -105 L 55 -20" fill="none" stroke="#3B2A4A" stroke-width="16" stroke-linejoin="round"/><path d="M 0 0 L 0 -90 L 55 -105 L 55 -20" fill="none" stroke="${col}" stroke-width="8" stroke-linejoin="round"/><ellipse cx="-14" cy="2" rx="22" ry="17" fill="${col}" ${OUT}/><ellipse cx="41" cy="-18" rx="22" ry="17" fill="${col}" ${OUT}/></g>`;
const star = (x, y, r, col) => `<path transform="translate(${x},${y})" d="M0 ${-r} L${r * .28} ${-r * .28} L${r} 0 L${r * .28} ${r * .28} L0 ${r} L${-r * .28} ${r * .28} L${-r} 0 L${-r * .28} ${-r * .28} Z" fill="${col}"/>`;

let s = `<defs><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter><radialGradient id="bgL" cx=".25" cy=".5" r=".9"><stop offset="0" stop-color="#FFE27A"/><stop offset="1" stop-color="#FF9A3C"/></radialGradient>
<radialGradient id="bgR" cx=".75" cy=".5" r=".9"><stop offset="0" stop-color="#E7CCFF"/><stop offset="1" stop-color="#9B6BF2"/></radialGradient>
<clipPath id="cl"><path d="M 0 0 L 1000 0 C 920 360 1060 700 920 1080 L 0 1080 Z"/></clipPath><clipPath id="cr"><path d="M 1000 0 C 920 360 1060 700 920 1080 L 1920 1080 L 1920 0 Z"/></clipPath></defs>`;
const rays = (cx, cy, col) => Array.from({ length: 18 }, (_, i) => { const a = i * 20 * Math.PI / 180, b = a + 0.17; return `<path d="M ${cx} ${cy} L ${cx + Math.cos(a) * 2000} ${cy + Math.sin(a) * 2000} L ${cx + Math.cos(b) * 2000} ${cy + Math.sin(b) * 2000} Z" fill="${col}" opacity=".18"/>`; }).join('');
s += `<g clip-path="url(#cl)"><rect width="${W}" height="${H}" fill="url(#bgL)"/>${rays(480, 640, '#fff')}</g>`;
s += `<g clip-path="url(#cr)"><rect width="${W}" height="${H}" fill="url(#bgR)"/>${rays(1440, 640, '#fff')}</g>`;
s += `<path d="M 1000 0 C 920 360 1060 700 920 1080" fill="none" stroke="#fff" stroke-width="16"/>`;
// konfeti ve yıldızlar
[[140, 300, 26, '#fff'], [880, 330, 20, '#fff'], [1060, 300, 22, '#fff'], [1800, 320, 26, '#fff'], [90, 900, 18, '#FFF6B0'], [1840, 880, 18, '#fff'], [960, 820, 24, '#FFF6B0']].forEach(a => { s += star(...a); });
s += note(150, 560, 1.15, '#FF5FA2', -12) + note(860, 520, .95, '#3FB8FF', 10) + note(1100, 560, 1, '#FFD23F', -8) + note(1790, 600, 1.15, '#4ED48A', 12);
// iki gülümseyen ayı (birbirine dönük)
s += bear(520, 600, .92, ['#FFE78A', '#F2B51C', '#B07A0C'], '#FF2D55', false, '#FFF3A0');
s += bear(1400, 600, .92, ['#D9C2FF', '#9A62F0', '#5A2DB0'], '#2FD8FF', true, '#E9D5FF');
// yazılar
s += TS.title(W / 2, 165, 'SÜPER AYI ŞARKISI', 145, 0);
s += TS.title(W / 2, 1020, 'RAP ZAMANI!', 190, 3);

const html = `<!doctype html><html><head><meta charset="utf-8"><style>${FONTS.fontCSS()} body{margin:0}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">${s}</svg>${FONTS.PRELOAD}</body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const png = process.argv[2] + '.png'; await p.screenshot({ path: png }); await b.close();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '3', process.argv[2]]);
  fs.unlinkSync(png);
})();
