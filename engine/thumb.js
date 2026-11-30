// Kapak üretici: node engine/thumb.js <episode.json> <out.jpg>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const C = require('./characters.js'), P = require('./props.js');
const ep = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const th = ep.thumbnail;
// {DK} -> gerçek video süresi (dakika)
const tlf = path.join(path.dirname(process.argv[2]), 'build', 'timeline_long.json');
if (th.badge && th.badge.includes('{DK}') && fs.existsSync(tlf)) th.badge = th.badge.replace('{DK}', Math.round(JSON.parse(fs.readFileSync(tlf, 'utf8')).duration / 60));
const W = 1920, H = 1080, ROOT = path.join(__dirname, '..');
const COLORS = ['#E8457B', '#2FB86B', '#3A8EEB', '#F28C28', '#9B5DE5', '#14B8A6', '#F2B321'];
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const rainbow = (txt, o = 0) => [...txt].map((ch, i) => `<tspan fill="${COLORS[(i + o) % 7]}">${esc(ch)}</tspan>`).join('');
const big = (x, y, txt, size, o = 0) => `<text x="${x}" y="${y}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="${size}" stroke="#3B1F7A" stroke-width="${size * 0.2}" paint-order="stroke" stroke-linejoin="round">${rainbow(txt, o)}</text>`;
const emoji = (x, y, e, size, rot = 0) => `<text transform="translate(${x},${y + size * 0.36}) rotate(${rot})" text-anchor="middle" font-family="Noto Color Emoji" font-size="${size}">${esc(e)}</text>`;
const fit = (txt, max, width) => Math.min(max, width / Math.max(1, [...txt].length * 0.62));
const winter = th.winter || ep.chapters.some(c => c.scenes.some(s => s.bg === 'winter'));

let s = C.sunburst(W, H, 620, 470);
if (winter) s += P.snowfall(W, H, 3.7, 50, 1) + `<path d="M 0 900 Q 500 830 1000 900 T 1920 880 L 1920 1080 L 0 1080 Z" fill="#fff"/>`;
// Kahraman öğeler (sol orta)
const items = th.emoji || [];
const spots = [[560, 380, 260, -6], [350, 200, 150, 10], [800, 190, 140, -12], [880, 560, 150, 8]];
items.slice(0, 4).forEach((e, i) => { const [x, y, sz, r] = spots[i]; s += `<circle cx="${x}" cy="${y}" r="${sz * 0.62}" fill="#fff" opacity=".9"/>` + emoji(x, y, e, sz, r); });
// Çocuklar
const wear = (who) => !winter ? '' : who === 'uras' ? P.scarfNeck(0, -372, 140, '#E8457B') + P.beanie(0, -470, 100, '#E8457B', '#FFD54A') : P.scarfNeck(0, -342, 120, '#2FB86B') + P.beanie(0, -420, 90, '#9B5DE5', '#FFFFFF');
s += `<g transform="translate(200,1060) scale(.92)">${C.uras({ armL: 150, armR: 25 })}${wear('uras')}</g>`;
s += `<g transform="translate(1000,1070) scale(.92)">${C.ada({ armL: 25, armR: 150 })}${wear('ada')}</g>`;
// Yazılar (sağ)
const cx = 1480;
s += big(cx, 250, th.line1, fit(th.line1, 200, 820));
if (th.line2) s += big(cx, 460, th.line2, fit(th.line2, 190, 820), 3);
if (th.pill) {
  const fs_ = Math.min(58, 760 / ([...th.pill].length * 0.56));
  s += `<g transform="translate(${cx},600)"><rect x="-380" y="-58" width="760" height="110" rx="55" fill="#5B3FD6" stroke="#fff" stroke-width="8"/><text y="${fs_ * 0.36}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="${fs_}" fill="#fff">${esc(th.pill)}</text></g>`;
}
if (th.badge) { // örn. "20 DAKİKA • 15 HAYVAN"
  const fs_ = Math.min(70, 770 / ([...th.badge].length * 0.52));
  s += `<g transform="translate(${cx},760) rotate(-2)"><rect x="-390" y="-62" width="780" height="124" rx="62" fill="#E8457B" stroke="#fff" stroke-width="9"/><text y="${fs_ * 0.36}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="${fs_}" fill="#fff">${esc(th.badge)}</text></g>`;
}
s += `<g transform="translate(40,34)"><rect width="300" height="92" rx="46" fill="#5B3FD6" stroke="#fff" stroke-width="7"/><text x="150" y="64" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="56" stroke="#fff" stroke-width="10" paint-order="stroke">${rainbow('Pitişler')}</text></g>`;

const font = f => 'data:font/woff2;base64,' + fs.readFileSync(path.join(ROOT, 'assets/fonts', f)).toString('base64');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fredoka;font-weight:700;src:url(${font('fredoka-latin-700-normal.woff2')}) format('woff2');unicode-range:U+0000-00FF,U+2000-27FF}
@font-face{font-family:Fredoka;font-weight:700;src:url(${font('fredoka-latin-ext-700-normal.woff2')}) format('woff2');unicode-range:U+0100-024F}
body{margin:0}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">${s}</svg>
<span style="font-family:Fredoka;font-weight:700;opacity:0;position:absolute">ĞİŞÜÖÇ</span></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const png = process.argv[3] + '.png';
  await p.screenshot({ path: png }); await b.close();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '3', process.argv[3]]);
  fs.unlinkSync(png);
})();
