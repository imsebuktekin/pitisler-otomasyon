// Kapak üretici (v2, tıklanma odaklı): node engine/thumb.js <episode.json> <out.jpg>
// İlkeler (en çok izlenen çocuk kanallarının kapaklarından): büyük, yakın planda ve ifadeli karakterler;
// tek büyük ana nesne; en fazla 2 kısa satır yazı; dolu ve canlı sahne arka planı; tek küçük süre/içerik etiketi.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const C = require('./characters.js'), P = require('./props.js');
const TS = require('./textstyle.js');
const FONTS = require('./fonts.js');

const ep = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const th = ep.thumbnail || {};
const W = 1920, H = 1080;
const esc = TS.esc;
// {DK} -> gerçek video süresi (dakika)
const tlf = path.join(path.dirname(process.argv[2]), 'build', 'timeline_long.json');
let badge = th.badge || '';
if (badge.includes('{DK}') && fs.existsSync(tlf)) badge = badge.replace('{DK}', Math.round(JSON.parse(fs.readFileSync(tlf, 'utf8')).duration / 60));
// Geriye dönük uyum: eski alanlar (line1/line2/emoji)
const titleLines = (th.title ? th.title.split('|') : [th.line1, th.line2]).filter(Boolean).slice(0, 2);
const hero = th.hero || (th.emoji || [])[0] || '⭐';
const props = th.props || (th.emoji || []).slice(1, 3);
const firstBg = (() => { for (const c of ep.chapters || []) for (const s of c.scenes || []) if (s.bg) return s.bg; return 'sunburst'; })();
const bg = th.bg || firstBg;
// Kıyafet: videonun konseptine göre (th.outfit verilmezse başlık ve bölümlerden tahmin). Varsayılan: başlıksız, normal kıyafet.
const OUTFIT_WORDS = [['winter', ['kış', 'kar ', 'kar yağ', 'kardan', 'buz']], ['farmer', ['çiftlik', 'bahçe', 'tarla', 'hasat']],
  ['firefighter', ['itfaiye', 'yangın']], ['chef', ['mutfak', 'yemek yap', 'pasta', 'kek', 'aşçı']], ['sleep', ['uyku', 'gece', 'ninni', 'pijama']],
  ['builder', ['inşaat', 'kepçe', 'iş makine', 'vinç']], ['party', ['doğum günü', 'parti', 'yılbaşı', 'kutlama']]];
// Önce başlıktan, bulunamazsa şarkı dışındaki bölüm adlarından tahmin et (kütüphane şarkısı konuyu belirlemesin)
const low = t => (t || '').toLocaleLowerCase('tr') + ' ';
const findOutfit = text => (OUTFIT_WORDS.find(([, ws]) => ws.some(w => text.includes(w))) || [null])[0];
const outfit = th.outfit || findOutfit(low(ep.title) + low(th.title).replace('|', ' '))
  || findOutfit((ep.chapters || []).filter(c => !/şarkı/i.test(c.title)).map(c => low(c.title)).join(' ')) || 'none';
const winter = outfit === 'winter';
const kids = th.kids || ['uras', 'ada'];
// İfade: yalnızca şaşkın ('wow') ya da çok mutlu ('happy'); kişi başına liste de olabilir
const moods = (Array.isArray(th.mood) ? th.mood : [th.mood || 'wow', th.mood || 'happy']).map(m => (m === 'happy' ? 'happy' : 'wow'));

const VEH = require('./vehicles.js');
const HEROES0 = require('./heroes.js');
const emoji = (x, y, e, size, rot = 0) => VEH.draw(e, x, y, size) || (HEROES0.has(e) ? `<g transform="translate(${x},${y}) rotate(${rot})">${HEROES0.draw(e, size, { t: 1.2, act: 'excited' })}</g>` : '') || `<text transform="translate(${x},${y + size * 0.36}) rotate(${rot})" text-anchor="middle" font-family="Noto Color Emoji" font-size="${size}">${esc(e)}</text>`;
// Kapak karakterleri 2-3 px beyaz dış kontürlü (kullanıcı, 2026-12-22). Kare 1920'de çizilip 1280'e küçültülür: 4 px -> ~2,7 px.
const KONTUR = `<filter id="kontur" x="-15%" y="-15%" width="130%" height="130%"><feMorphology in="SourceAlpha" operator="dilate" radius="4" result="d"/><feFlood flood-color="#FFFFFF"/><feComposite in2="d" operator="in" result="w"/><feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
const kontur = g => `<g filter="url(#kontur)">${g}</g>`;
const fit = (txt, max, width) => Math.min(max, width / Math.max(1, [...txt].length * 0.8));

let s = P.background(bg, W, H, 2.5, C.sunburst);
if (winter && bg !== 'winter') s += P.snowfall(W, H, 3.7, 45, 1);
// Işık: ana nesnenin arkasında parlak bir hale, kenarlarda hafif kararma (odak)
s += `<defs><radialGradient id="glow" cx="0.68" cy="0.55" r="0.5"><stop offset="0" stop-color="#FFF7C2" stop-opacity=".95"/><stop offset=".45" stop-color="#FFE27A" stop-opacity=".45"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient>
  <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1B0F3D" stop-opacity=".45"/></radialGradient></defs>
  <rect width="${W}" height="${H}" fill="url(#glow)"/>`;
// Işınlar (ana nesnenin arkasından)
for (let i = 0; i < 16; i++) {
  const a1 = i / 16 * Math.PI * 2, a2 = a1 + Math.PI / 32, cx = 1340, cy = 600, R = 900;
  s += `<path d="M ${cx} ${cy} L ${cx + R * Math.cos(a1)} ${cy + R * Math.sin(a1)} L ${cx + R * Math.cos(a2)} ${cy + R * Math.sin(a2)} Z" fill="#FFFFFF" opacity=".16"/>`;
}
// Ana nesne: kocaman, beyaz parlak daire içinde, hafif eğik
s += `<g transform="translate(1340,640)"><circle r="300" fill="#fff" opacity=".9"/><circle r="300" fill="none" stroke="#FFD54A" stroke-width="22"/>${emoji(0, 0, hero, 380, -6)}</g>`;
// Konuşma balonu (ör. hayvan sesi "HAV HAV!"): öğrenilen kelimeyi kapakta gösterir
if (th.hero_label) {
  const t = th.hero_label, fz = Math.min(80, 520 / ([...t].length * 0.62)), bw = [...t].length * fz * 0.66 + 80;
  s += `<g transform="translate(1340,270) rotate(-4)"><path d="M ${-bw / 2} -70 H ${bw / 2} Q ${bw / 2 + 30} -70 ${bw / 2 + 30} -40 V 40 Q ${bw / 2 + 30} 70 ${bw / 2} 70 H 40 L 0 120 L -20 70 H ${-bw / 2} Q ${-bw / 2 - 30} 70 ${-bw / 2 - 30} 40 V -40 Q ${-bw / 2 - 30} -70 ${-bw / 2} -70 Z" fill="#fff" stroke="#2D1B69" stroke-width="10"/>
    <text y="${fz * 0.36}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fz}" fill="#E8457B">${esc(t)}</text></g>`;
}
// Yardımcı nesneler (en fazla 2), ana nesnenin çevresinde
[[1730, 330, 170, 12], [1760, 640, 150, -10]].forEach(([x, y, sz, r], i) => { if (props[i]) s += `<g><circle cx="${x}" cy="${y}" r="${sz * 0.66}" fill="#fff" opacity=".92"/>${emoji(x, y, props[i], sz, r)}</g>`; });
// Soru ise kocaman bir soru balonu
if (titleLines.join(' ').includes('?')) s += `<g transform="translate(${th.hero_label ? 1010 : 1035},${th.hero_label ? 470 : 330}) rotate(-12)"><circle r="95" fill="#E8457B" stroke="#fff" stroke-width="12"/>${TS.title(0, 62, '?', 170, 2)}</g>`;
// Karakterler: büyük, yakın plan (göğüsten kesik), şaşkın/heyecanlı
const HEAD = { uras: [-470, 92], ada: [-420, 84], anne: [-640, 86], baba: [-665, 88] };
const NECK = { uras: [-372, 140], ada: [-342, 120], anne: [-537, 130], baba: [-547, 150] };
const wear = who => {
  if (outfit === 'none' || C.hasSprite(who)) return '';
  const [hy, r] = HEAD[who];
  let w = '';
  if (outfit === 'winter') w += P.scarfNeck(0, NECK[who][0], NECK[who][1], who === 'ada' ? '#2FB86B' : '#E8457B');
  if (outfit === 'winter' && who === 'ada') return w + P.beanie(0, hy, r * 1.07, '#9B5DE5', '#FFFFFF');
  return w + P.headwear(outfit, 0, hy, r);
};
const DRAW = { uras: C.uras, ada: C.ada, anne: C.anne, baba: C.baba };
const spots = kids.length === 1 ? [[470, 1640, 2.2]] : [[330, 1690, 2.0], [790, 1500, 1.75]];
kids.slice(0, 2).forEach((who, i) => {
  const [x, y, sc] = spots[i];
  s += kontur(`<g transform="translate(${x},${y}) scale(${sc})">${DRAW[who]({ mood: moods[i] || 'wow', armL: 150, armR: i ? 40 : 130 })}${wear(who)}</g>`);
});
if (th.style === 'dev') {  // "dev kahraman" düzeni (MiniBebe kapak tekniği, kullanıcı 2026-12-06): yüzü olan TEK nesne/hayvan
  // kareyi doldurur (~%60), izleyiciye bakar; düz canlı arka plan; yazı en fazla 1 kısa satır; th.group: aynı nesneden 2-5 tane
  s = P.background(bg, W, H, 2.5, C.sunburst);
  s += `<defs><radialGradient id="g2" cx="0.6" cy="0.55" r="0.55"><stop offset="0" stop-color="#FFF7C2" stop-opacity=".9"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient></defs><rect width="${W}" height="${H}" fill="url(#g2)"/>`;
  const n = Math.max(1, Math.min(5, th.group || 1));
  if (n === 1) s += HEROES0.has(hero) ? emoji(1180, 560, hero, 780, -4) : hero[0] === '@' ? emoji(1180, 540, hero, 820, -4) : emoji(1180, 470, hero, 600, -4);  // emoji 600 üstünde bulanıklaşır
  else for (let i = 0; i < n; i++) { const x = 560 + (i + 0.5) * (1260 / n), y = 620 + (i % 2 ? 70 : -30); s += emoji(x, y, hero, Math.min(560, 1500 / n), (i % 2 ? 6 : -6)); }
  if (th.kid !== false) { const who = kids[0]; s += kontur(`<g transform="translate(300,${H + 330}) scale(1.65)">${DRAW[who]({ mood: moods[0] || 'wow', armL: 150, armR: 130 })}${wear(who)}</g>`); }
}
if (th.style === 'masal') {  // Masal kapağı (kullanıcı, 2026-12-06): masalın EN ÖNEMLİ ANI tek karede, kahramanlar büyük ve ifadeli,
  // masalın adı ahşap tabelada (örnek: büyük masal kanallarının kapakları). Anlatıcı gösterilmez.
  // th.scene = [dict(e="🐢", x=.62, y=.62, size=520, act="happy", flip=False), dict(e="🐇", x=.2, y=.5, size=260, act="sleep"), dict(e="🏁", ...)]
  //   x,y: kare içinde 0-1 (yakındaki büyük, uzaktaki küçük), act: run|sleep|happy|cheer|sad|tired|think|surprise işareti.
  // th.scene yoksa th.heroes (1-3) + th.acts kullanılır.
  s = P.background(bg, W, H, 2.5, C.sunburst);
  s += `<defs><radialGradient id="g3" cx="${th.glow_x || 0.62}" cy="0.55" r="0.6"><stop offset="0" stop-color="#FFF7C2" stop-opacity=".9"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient>
    <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9773A"/><stop offset="1" stop-color="#7A4518"/></linearGradient></defs><rect width="${W}" height="${H}" fill="url(#g3)"/>`;
  for (let i = 0; i < 26; i++) { const x = 480 + ((i * 97) % 1400), y = 60 + ((i * 53) % 560); s += `<path transform="translate(${x},${y}) scale(${0.8 + (i % 3) * 0.5})" d="M 0 -10 L 3 -3 L 10 -3 L 4 2 L 6 10 L 0 5 L -6 10 L -4 2 L -10 -3 L -3 -3 Z" fill="#FFF3B0" opacity=".9"/>`; }
  const MARK = { run: '💨', sleep: '💤', happy: '✨', cheer: '🎉', sad: '💧', tired: '💦', think: '❓', surprise: '❗', love: '💖' };
  let items = th.scene;
  if (!items) {
    const hs = (th.heroes || [hero]).slice(0, 3);
    const sp = hs.length === 1 ? [[.62, .5, 600]] : hs.length === 2 ? [[.72, .52, 560], [.45, .58, 420]] : [[.68, .5, 520], [.42, .6, 360], [.9, .62, 300]];
    items = hs.map((e, i) => ({ e, x: sp[i][0], y: sp[i][1], size: sp[i][2], act: (th.acts || [])[i] }));
  }
  [...items].sort((p, q) => p.y - q.y).forEach(it => {
    const HZ = require('./heroes.js'), vec = HZ.has(it.e);
    const x = it.x * W, y = it.y * H, sz = vec ? (it.size || 400) : Math.min(600, it.size || 400), a = it.act;
    s += `<ellipse cx="${x}" cy="${y + sz * 0.48}" rx="${sz * 0.36}" ry="${sz * 0.06}" fill="#000" opacity=".2"/>`;
    const body = vec ? `<g transform="rotate(${it.rot || 0})">${HZ.draw(it.e, sz, { t: 1.2, act: a === 'surprise' || a === 'think' ? 'idle' : a })}</g>`
      : emoji(0, 0, it.e, it.e[0] === '@' ? sz * 1.3 : sz, a === 'sleep' ? -14 : (it.rot || 0));
    s += `<g transform="translate(${x},${y}) scale(${it.flip ? -1 : 1},1)">${body}</g>`;
    if (MARK[a]) s += emoji(x + sz * 0.42 * (a === 'run' ? (it.flip ? 1.2 : -1.2) : 1), y - sz * 0.42, MARK[a], sz * 0.34);
  });
  if (th.anne === true) s += kontur(`<g transform="translate(250,${H + 470}) scale(1.55)">${C.anne({ mood: 'happy', armL: 150, armR: 60 })}</g>`);
  // Masalın adı: sol üstte ahşap tabela üstünde renkli büyük harfler
  const tl = titleLines.slice(0, 2), szs = tl.map(ln => fit(ln, 170, 900));
  const sw = Math.max(...tl.map((ln, i) => [...ln].length * szs[i] * 0.66)) + 110, sh = szs.reduce((a, b) => a + b * 1.02, 0) + 90;
  s += `<g id="tabela" transform="translate(40,34) rotate(-2)"><rect id="tabelaRect" width="${sw}" height="${sh}" rx="34" fill="url(#wood)" stroke="#4A2A0E" stroke-width="10"/>
    ${[1, 2, 3].map(k => `<line x1="24" x2="${sw - 24}" y1="${(sh * k) / 4}" y2="${(sh * k) / 4}" stroke="#5E3510" stroke-width="5" opacity=".35" class="tabelaCizgi"/>`).join('')}
    ${emoji(8, 6, '🍃', 90, -30)}<g id="tabelaCicek">${emoji(0, 0, '🌼', 80)}</g><g id="tabelaYazi">`;
  // Yazı tabelanın ORTASINDA ve tabela ile aynı açıda (aynı <g> içinde) durur (kullanıcı, 2026-12-22)
  const blk = szs.reduce((a, b) => a + b * 1.02, 0);
  let yy = (sh - blk) / 2;
  tl.forEach((ln, i) => { const slot = szs[i] * 1.02; s += TS.title(sw / 2, yy + slot / 2 + szs[i] * 0.36, ln, szs[i], i * 3, 'middle'); yy += slot; });
  s += `</g></g>`;
}
s += `<rect width="${W}" height="${H}" fill="url(#vig)"/>`;
if (th.style === 'dogru_yanlis') {  // DOĞRU ✓ / YANLIŞ ✗ bölünmüş kapak (örnek: Lion Family "Yürüyen merdivende oynamayın", 14M)
  const L = th.left || {}, R = th.right || {};
  s = P.background(bg, W, H, 2.5, C.sunburst);
  s += `<rect x="${W / 2}" width="${W / 2}" height="${H}" fill="#E63946" opacity=".16"/><rect width="${W / 2}" height="${H}" fill="#2FB86B" opacity=".14"/>`;
  if (th.hero) s += `<g opacity=".95">${emoji(W / 2, H * 0.5, th.hero, 520)}</g>`;
  s += `<rect x="${W / 2 - 14}" width="28" height="${H}" fill="#fff"/><rect x="${W / 2 - 6}" width="12" height="${H}" fill="#F5A33A"/>`;
  const kid = (who, x, mood, flip) => kontur(`<g transform="translate(${x},${H + 360}) scale(${flip ? -1.85 : 1.85},1.85)">${DRAW[who]({ mood, armL: 150, armR: 150 })}</g>`);
  s += kid(L.who || 'uras', W * 0.25, 'happy', false) + kid(R.who || 'ada', W * 0.75, 'wow', true);
  if (L.prop) s += emoji(W * 0.25 + 260, H * 0.55, L.prop, 170);
  if (R.prop) s += emoji(W * 0.75 - 260, H * 0.55, R.prop, 170);
  const mark = (x, ok) => `<g transform="translate(${x},170)"><circle r="130" fill="${ok ? '#1FA34A' : '#E02424'}" stroke="#fff" stroke-width="16"/>${ok
    ? '<path d="M -60 0 L -15 48 L 66 -52" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
    : '<path d="M -50 -50 L 50 50 M 50 -50 L -50 50" stroke="#fff" stroke-width="34" stroke-linecap="round"/>'}</g>`;
  s += mark(175, true) + mark(W - 175, false);
  // altta yeşil/kırmızı oklar (dikkat çeker, yazı gerektirmez)
  for (let i = 0; i < 2; i++) { s += `<path transform="translate(${W * 0.25 + (i ? 120 : -120)},${H - 40})" d="M -70 -20 L 0 25 L 70 -20" fill="none" stroke="#1FA34A" stroke-width="30" stroke-linejoin="round"/>`;
    s += `<path transform="translate(${W * 0.75 + (i ? 120 : -120)},${H - 40})" d="M -70 -20 L 0 25 L 70 -20" fill="none" stroke="#E02424" stroke-width="30" stroke-linejoin="round"/>`; }
}
if (th.style === 'tek') {  // "tek karakter + tek kelime" düzeni (engine/cover.js): öncekileri bırakıp yalnız bunu çiz
  s = require('./cover.js').cover(W, H, { who: th.who || kids[0], word: th.word || titleLines[0], color: th.color, pattern: th.pattern, hero: th.hero_side, mood: moods[0] });
}
// Başlık: en fazla 2 kısa satır, sol üstte büyük
(th.style === 'dev' ? titleLines.slice(0, 1) : ['tek', 'dogru_yanlis', 'masal'].includes(th.style) ? [] : titleLines).forEach((ln, i) => { const sz = fit(ln, 215, 1150); s += TS.title(55, 215 + i * (sz * 1.02), ln, sz, i * 3, 'start'); });
// Tek küçük etiket: süre ve içerik (sağ üst)
if (badge && !['tek', 'dogru_yanlis'].includes(th.style)) {
  const fs_ = Math.min(109, 1300 / ([...badge].length * 0.64)), bw = [...badge].length * fs_ * 0.64 + 120, bh = fs_ * 1.7; // %30 büyütüldü (2026-12-03)
  s += `<g transform="translate(${W - 30 - bw / 2},${H - bh / 2 - 28}) rotate(-2)"><rect x="${-bw / 2}" y="${-bh / 2}" width="${bw}" height="${bh}" rx="${bh / 2}" fill="#E8457B" stroke="#fff" stroke-width="10"/><text y="${fs_ * 0.36}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fs_}" fill="#fff">${esc(badge)}</text></g>`;
}
// Küçük logo (sağ alt)
if (th.style !== 'tek') s += `<g transform="translate(${th.style === 'dogru_yanlis' ? W / 2 - 128 : th.style === 'dev' ? 30 : W - 290},${th.style === 'dev' ? H - 110 : 28}) scale(.85)"><rect width="300" height="92" rx="46" fill="#5B3FD6" stroke="#fff" stroke-width="7"/><text x="150" y="64" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="54" stroke="#fff" stroke-width="10" paint-order="stroke">${TS.rainbow('Pitişler')}</text></g>`;

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${FONTS.fontCSS()}
body{margin:0}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">${s}<defs>${KONTUR}</defs></svg>${FONTS.PRELOAD}${C.SPRITE_DEFS}</body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  // Masal tabelası: gerçek yazı ölçüsüne göre boyutlanır, yazı tam ortada ve tabelayla aynı açıda durur
  await p.evaluate(() => {
    const rect = document.getElementById('tabelaRect'), txt = document.getElementById('tabelaYazi');
    if (!rect || !txt) return;
    const PX = 70, PY = 45, MAXW = 1180;
    let b = txt.getBBox(), k = Math.min(1, (MAXW - 2 * PX) / b.width);
    const sw = Math.max(+rect.getAttribute('width') * 0 + b.width * k + 2 * PX, 420), sh = b.height * k + 2 * PY;
    txt.setAttribute('transform', `translate(${sw / 2},${sh / 2}) scale(${k}) translate(${-(b.x + b.width / 2)},${-(b.y + b.height / 2)})`);
    rect.setAttribute('width', sw); rect.setAttribute('height', sh);
    document.querySelectorAll('.tabelaCizgi').forEach((l, i) => { l.setAttribute('x2', sw - 24); l.setAttribute('y1', sh * (i + 1) / 4); l.setAttribute('y2', sh * (i + 1) / 4); });
    document.getElementById('tabelaCicek').setAttribute('transform', `translate(${sw - 10},${sh - 10})`);
  });
  await p.waitForTimeout(100);
  const png = process.argv[3] + '.png';
  await p.screenshot({ path: png }); await b.close();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '3', process.argv[3]]);
  fs.unlinkSync(png);
})();
