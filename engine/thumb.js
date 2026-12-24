// Kapak üretici (v2, tıklanma odaklı): node engine/thumb.js <episode.json> <out.jpg>
// İlkeler (en çok izlenen çocuk kanallarının kapaklarından): büyük, yakın planda ve ifadeli karakterler;
// tek büyük ana nesne; en fazla 2 kısa satır yazı; dolu ve canlı sahne arka planı; tek süre etiketi.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const C = require('./characters.js'), P = require('./props.js');
const TS = require('./textstyle.js');
const FONTS = require('./fonts.js');

const ep = require('./sprites.js').boyla(JSON.parse(fs.readFileSync(process.argv[2], 'utf8')));
const th = ep.thumbnail || {};
const W = 1920, H = 1080;
const esc = TS.esc;
// {DK} -> gerçek video süresi (dakika)
const tlf = path.join(path.dirname(process.argv[2]), 'build', 'timeline_long.json');
let badge = th.badge || '';
if (badge.includes('{DK}') && fs.existsSync(tlf)) badge = badge.replace('{DK}', Math.round(JSON.parse(fs.readFileSync(tlf, 'utf8')).duration / 60));
// Etiket iki satırdır: süre + konu sayısı (kullanıcı, 2026-12-24: "boy iyi, süre ve x konu ekle"). Sayı videodan hesaplanır, elle yazılmaz:
// birden çok öykü varsa öykü sayısı (yeni öykü + arkadakiler; pazar: kaynak bölümler), tek öyküyse öğretilen bölüm sayısı (açılış, soru ve özet sayılmaz; yanlış çıkarsa thumbnail.konu=<sayı>). Masal videosunda "MASAL".
badge = badge.split('•')[0].trim();
const oyku = ep.type === 'compilation' ? (ep.sources || []).length : 1 + (ep.arka || []).length;
const ders = (ep.chapters || []).filter((c, i) => i > 0 && !c.arka && !/^(Bugün Neler Öğrendik|Hadi Bakalım|Hangisi|Eve Dönüş|Hep Birlikte|Şarkı)/.test(c.title || '')).length;
const konu = th.konu != null ? th.konu : oyku > 1 ? oyku : ep.masal ? 0 : ders;
const etiket = badge ? [badge, ...(konu > 1 ? [`${konu} ${ep.masal ? 'MASAL' : 'KONU'}`] : [])] : [];
const ET = { fs: 90 }; ET.w = Math.max(0, ...etiket.map(t => [...t].length)) * ET.fs * .66 + 84; ET.h = ET.fs * (etiket.length > 1 ? 2.5 : 1.5);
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

const SP = require('./sprites.js'), ARKA = require('./arka.js');
// KÖŞE MASKOTU alanı ve mevsimi (kışın bereli)
const AY = +(ep.date || '2026-01').slice(5, 7), MEV = th.mevsim || (AY === 12 || AY <= 2 ? 'kis' : AY >= 6 && AY <= 8 ? 'yaz' : 'bahar');
const KOSE = { x0: 1385, x1: 1896, y1: 400 };   // amblemin alanı: sahnedeki kahraman ve eşya buraya girmez
const DEFS3 = SP.defs(JSON.stringify([th, hero, props]), { kapak: true, W, H, arka: (w, h) => ARKA.defs([bg, 'park'], w, h) }); C.setBuyuk(true);
const VEH = require('./vehicles.js');
const HEROES0 = require('./heroes.js');
const emoji = (x, y, e, size, rot = 0) => VEH.draw(e, x, y, size) || (HEROES0.has(e) ? `<g transform="translate(${x},${y}) rotate(${rot})">${HEROES0.draw(e, size, { t: 1.2, act: 'excited' })}</g>` : '') || `<text transform="translate(${x},${y + size * 0.36}) rotate(${rot})" text-anchor="middle" font-family="Noto Color Emoji" font-size="${size}">${esc(e)}</text>`;
// Kapak karakterleri 2-3 px beyaz dış kontürlü (kullanıcı, 2026-12-22). Kare 1920'de çizilip 1280'e küçültülür: 4 px -> ~2,7 px.
const KONTUR = `<filter id="kontur" x="-15%" y="-15%" width="130%" height="130%"><feMorphology in="SourceAlpha" operator="dilate" radius="4" result="d"/><feFlood flood-color="#FFFFFF"/><feComposite in2="d" operator="in" result="w"/><feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
const kontur = g => `<g filter="url(#kontur)">${g}</g>`;
const fit = (txt, max, width) => Math.min(max, width / Math.max(1, [...txt].length * 0.8));

// FİLMDEN KARE (2026-12-24): th.kare = {replik: "c2s0l2", ek: 2.5, zoom: 1.4, x: .4, y: .5} -> arka plan, o repliğin başından `ek` sn sonraki gerçek film karesidir (olay anı).
let KARE = '';
if (th.kare && fs.existsSync(tlf)) {
  const Y = require('./yonetmen.js'), TL = JSON.parse(fs.readFileSync(tlf, 'utf8')), F = Y.hazirla(TL, W, H), ln = TL.segments.flatMap(g => g.lines || []).find(l => l.id === th.kare.replik);
  if (F && ln) { const f = Math.round((ln.start + (th.kare.ek || .5)) * (TL.fps || 25)), tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'kpk-')); Y.ciz(F, W, H, f, f + 1, tmp, 1);   // tek kare eşzamanlı çizilir
    const z = th.kare.zoom || 1, d = fs.readFileSync(path.join(tmp, String(f).padStart(6, '0') + '.jpg')).toString('base64'); fs.rmSync(tmp, { recursive: true });
    KARE = `<image href="data:image/jpeg;base64,${d}" width="${W * z}" height="${H * z}" x="${(W / 2 - (th.kare.x ?? .5) * W * z).toFixed(0)}" y="${(H / 2 - (th.kare.y ?? .5) * H * z).toFixed(0)}"/>`; }
  else console.log('UYARI kapak: film karesi bulunamadı', th.kare.replik);
}
let s = P.background(bg, W, H, 2.5, C.sunburst);
if (winter && bg !== 'winter') s += P.snowfall(W, H, 3.7, 45, 1);
// Işık: ana nesnenin arkasında parlak bir hale, kenarlarda hafif kararma (odak)
s += `<defs><radialGradient id="glow" cx="0.68" cy="0.55" r="0.5"><stop offset="0" stop-color="#FFF7C2" stop-opacity=".6"/><stop offset=".45" stop-color="#FFE27A" stop-opacity=".25"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient>
  <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1B0F3D" stop-opacity=".22"/></radialGradient></defs>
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
  s += kontur(`<g transform="translate(${x},${y}) scale(${sc * 1.17})">${DRAW[who]({ mood: moods[i] || 'wow', armL: 150, armR: i ? 40 : 130 })}${wear(who)}</g>`);
});
if (th.style === 'dev') {  // "dev kahraman" düzeni (MiniBebe kapak tekniği, kullanıcı 2026-12-06): yüzü olan TEK nesne/hayvan
  // kareyi doldurur (~%60), izleyiciye bakar; düz canlı arka plan; yazı en fazla 1 kısa satır; th.group: aynı nesneden 2-5 tane
  s = P.background(bg, W, H, 2.5, C.sunburst);
  s += `<defs><radialGradient id="g2" cx="0.6" cy="0.55" r="0.55"><stop offset="0" stop-color="#FFF7C2" stop-opacity=".9"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient></defs><rect width="${W}" height="${H}" fill="url(#g2)"/>`;
  const n = Math.max(1, Math.min(5, th.group || 1));
  if (n === 1) s += HEROES0.has(hero) ? emoji(1180, 560, hero, 780, -4) : hero[0] === '@' ? emoji(1180, 540, hero, 820, -4) : emoji(1180, 470, hero, 600, -4);  // emoji 600 üstünde bulanıklaşır
  else for (let i = 0; i < n; i++) { const x = 560 + (i + 0.5) * (1260 / n), y = 620 + (i % 2 ? 70 : -30); s += emoji(x, y, hero, Math.min(560, 1500 / n), (i % 2 ? 6 : -6)); }
  if (th.kid !== false) { const who = kids[0]; s += kontur(`<g transform="translate(300,${H + 330}) scale(1.93)">${DRAW[who]({ mood: moods[0] || 'wow', armL: 150, armR: 130 })}${wear(who)}</g>`); }
}
if (th.style === 'masal') {  // Masal kapağı (kullanıcı, 2026-12-06): masalın EN ÖNEMLİ ANI tek karede, kahramanlar büyük ve ifadeli,
  // masalın adı zeminsiz, kabartma renkli harflerle (baslik). Anlatıcı gösterilmez.
  // th.scene = [dict(e="🐢", x=.62, y=.62, size=520, act="happy", flip=False), dict(e="🐇", x=.2, y=.5, size=260, act="sleep"), dict(e="🏁", ...)]
  //   x,y: kare içinde 0-1 (yakındaki büyük, uzaktaki küçük), act: run|sleep|happy|cheer|sad|tired|think|surprise işareti.
  // th.scene yoksa th.heroes (1-3) + th.acts kullanılır.
  s = P.background(bg, W, H, 2.5, C.sunburst);
  s += `<defs><radialGradient id="g3" cx="${th.glow_x || 0.62}" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFF7C2" stop-opacity="${ARKA.has(ARKA.coz(bg)[0]) ? .28 : .6}"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient></defs><rect width="${W}" height="${H}" fill="url(#g3)"/>`;
  if (KARE) s = KARE;
  else if (!th.yagmur) for (let i = 0; i < 26; i++) { const x = 480 + ((i * 97) % 1400), y = 60 + ((i * 53) % 560); s += `<path transform="translate(${x},${y}) scale(${0.8 + (i % 3) * 0.5})" d="M 0 -10 L 3 -3 L 10 -3 L 4 2 L 6 10 L 0 5 L -6 10 L -4 2 L -10 -3 L -3 -3 Z" fill="#FFF3B0" opacity=".9"/>`; }
  if (th.yagmur) s += P.rainfall(W, H, 2.4, .8, 0, 'arka');
  const MARK = { run: '💨', sleep: '💤', happy: '✨', cheer: '🎉', sad: '💧', tired: '💦', think: '❓', surprise: '❗', love: '💖' };
  let items = th.scene || (KARE ? [] : null);
  if (!items) {
    const hs = (th.heroes || [hero]).slice(0, 3);
    const sp = hs.length === 1 ? [[.62, .5, 600]] : hs.length === 2 ? [[.72, .52, 560], [.45, .58, 420]] : [[.68, .5, 520], [.42, .6, 360], [.9, .62, 300]];
    items = hs.map((e, i) => ({ e, x: sp[i][0], y: sp[i][1], size: sp[i][2], act: (th.acts || [])[i] }));
  }
  // Ölçü ve çakışma: ayak=.93 verilirse ayak çizgisi oradadır (boylar farklıyken aynı zemine basarlar).
  const olcu = it => (HEROES0.has(it.e) || SP.BOY[it.e.slice(1)] ? (it.size || 400) : Math.min(600, it.size || 400)) * (it.e[0] === '@' && !HEROES0.has(it.e) ? 1.3 : 1);
  const kut = items.filter(it => SP.ucBe(it.e) && !it.ust && SP.get(it.e[0] === '@' ? it.e.slice(1) : SP.byEmoji(it.e)).tur === 'hayvan').map(it => { const m = SP.get(it.e[0] === '@' ? it.e.slice(1) : SP.byEmoji(it.e)), sz = olcu(it), sc = sz / Math.max(m.w, m.h), b = m.kapak[it.act === 'run' || it.act === 'walk' ? 'run' : it.act === 'sad' ? 'sad' : it.act === 'sleep' ? 'sleep' : 'kapak'] || Object.values(m.kapak)[0], q = sc / b.k, x = it.x * W;
    const taban = it.ayak !== undefined ? it.ayak * H : it.y * H + sz * .45, sol = it.flip ? x - (b.w - b.ox) * q : x - b.ox * q; return { it, x0: sol, x1: sol + b.w * q, y0: taban - b.oy * q, y1: taban + (b.h - b.oy) * q }; });
  kut.forEach((a, i) => { if (a.x0 < 0 || a.x1 > W || a.y0 < 0 || a.y1 > H) console.log(`UYARI kapak: ${a.it.e} kadrajdan taşıyor`);
    if (Math.min(a.x1, KOSE.x1) - Math.max(a.x0, KOSE.x0) > 6 && a.y0 < KOSE.y1 - 6) console.log(`UYARI kapak: ${a.it.e} sağ üst köşedeki Ada-Uras ambleminin alanına giriyor`);
    if (th.style === 'masal') { const cak = (x0, x1, y0, y1) => Math.min(a.x1, x1) - Math.max(a.x0, x0) > 6 && Math.min(a.y1, y1) - Math.max(a.y0, y0) > 6; if (cak(60, W * .582, 0, H * (titleLines.length > 1 ? .405 : .28))) console.log(`UYARI kapak: ${a.it.e} başlığın arkasında kalıyor`); if (badge && (th.badge_yer === 'sol' ? cak(24, 24 + ET.w, H - ET.h - 28, H) : cak(W - 24 - ET.w, W - 24, H - ET.h - 28, H))) console.log(`UYARI kapak: ${a.it.e} etiketin arkasında kalıyor`); }
    kut.slice(i + 1).forEach(b => { const ox = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), oy = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0); if (ox > 6 && oy > 6) console.log(`UYARI kapak: ${a.it.e} ile ${b.it.e} ${Math.round(ox)} px çakışıyor (aç ya da küçült; bilerek üst üsteyse ust=True)`); }); });
  if (process.env.KUTU) kut.forEach(k => console.log(k.it.e, Math.round(k.x0), Math.round(k.x1), Math.round(k.y0), Math.round(k.y1)));
  [...items].sort((p, q) => (p.z ?? p.y) - (q.z ?? q.y)).forEach(it => {
    const HZ = require('./heroes.js'), vec = HZ.has(it.e);
    const x = it.x * W, sz = vec || SP.BOY[it.e.slice(1)] ? (it.size || 400) : Math.min(600, it.size || 400), y = it.ayak !== undefined ? it.ayak * H - olcu(it) * .45 : it.y * H, a = it.act;
    if (!SP.ucBe(it.e)) s += `<ellipse cx="${x}" cy="${y + sz * 0.48}" rx="${sz * 0.36}" ry="${sz * 0.06}" fill="#000" opacity=".2"/>`;
    const body = vec ? `<g transform="rotate(${it.rot || 0})">${HZ.draw(it.e, sz, { t: 1.2, act: a === 'surprise' || a === 'think' ? 'idle' : a })}</g>`
      : emoji(0, 0, it.e, it.e[0] === '@' ? sz * 1.3 : sz, a === 'sleep' ? -14 : (it.rot || 0));
    s += kontur(`<g transform="translate(${x},${y}) scale(${it.flip ? -1 : 1},1)">${body}</g>`);
    if (MARK[a] && (!SP.ucBe(it.e) || it.isaret)) s += emoji(x + sz * 0.42 * (a === 'run' ? (it.flip ? 1.2 : -1.2) : 1), y - sz * 0.42, MARK[a], sz * 0.34);
  });
  if (th.yagmur) s += P.rainfall(W, H, 2.4, 1, 120, 'on', 1.7);   // başlık, maskot ve etiket yağmurun önünde kalır
  if (th.anne === true) s += kontur(`<g transform="translate(250,${H + 470}) scale(1.55)">${C.anne({ mood: 'happy', armL: 150, armR: 60 })}</g>`);
  // Masalın adı: ZEMİNSİZ kabartma başlık (kullanıcı, 2026-12-22: kahverengi tabela kalktı). Harfler tarayıcıda gerçek ölçüyle dizilir (baslikDiz)
  s += `<g id="baslik" transform="translate(54,40) rotate(-3)"></g>`;
}
s += `<rect width="${W}" height="${H}" fill="url(#vig)"/>`;
if (th.style === 'dogru_yanlis') {  // DOĞRU ✓ / YANLIŞ ✗ bölünmüş kapak (örnek: Lion Family "Yürüyen merdivende oynamayın", 14M)
  const L = th.left || {}, R = th.right || {};
  s = P.background(bg, W, H, 2.5, C.sunburst);
  s += `<rect x="${W / 2}" width="${W / 2}" height="${H}" fill="#E63946" opacity=".16"/><rect width="${W / 2}" height="${H}" fill="#2FB86B" opacity=".14"/>`;
  if (th.hero) s += `<g opacity=".95">${emoji(W / 2, H * 0.5, th.hero, 520)}</g>`;
  s += `<rect x="${W / 2 - 14}" width="28" height="${H}" fill="#fff"/><rect x="${W / 2 - 6}" width="12" height="${H}" fill="#F5A33A"/>`;
  const kid = (who, x, mood, flip) => kontur(`<g transform="translate(${x},${H + 360}) scale(${flip ? -2.16 : 2.16},2.16)">${DRAW[who]({ mood, armL: 150, armR: 150 })}</g>`);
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
  s = require('./cover.js').cover(W, H, { who: th.who || kids[0], word: th.word || titleLines[0], color: th.color, bg: th.color ? undefined : bg, hero: th.hero_side, mood: moods[0] });
}
// Başlık: en fazla 2 kısa satır, sol üstte büyük
(['tek', 'dogru_yanlis', 'masal'].includes(th.style) ? [] : titleLines).forEach((ln, i) => { const iki = th.style === 'dev' && titleLines.length > 1, sz = fit(ln, iki ? 160 : 215, 1150); s += TS.title(55, (iki ? 180 : 215) + i * (sz * 1.02), ln, sz, i * 3, 'start'); });
if (badge && !['tek', 'dogru_yanlis'].includes(th.style)) {
  const fs_ = ET.fs, bw = ET.w, bh = ET.h;
  s += `<g transform="translate(${th.badge_yer === 'sol' ? 30 + bw / 2 : W - 30 - bw / 2},${H - bh / 2 - 28}) rotate(-2)"><rect x="${-bw / 2}" y="${-bh / 2}" width="${bw}" height="${bh}" rx="${Math.min(bh / 2, 68)}" fill="#E8457B" stroke="#fff" stroke-width="9"/>${etiket.map((t, i) => `<text y="${fs_ * (0.36 + (i - (etiket.length - 1) / 2) * 1.04)}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fs_}" fill="#fff">${esc(t)}</text>`).join('')}</g>`;
}
// KÖŞE MASKOTU (kullanıcı, 2026-12-24): Uras ile Ada'nın yalnız kafaları, yüzleri izleyiciye dönük, çevrelerinde 5 px beyaz kontur (1280'lik kapakta).
{ const M = {}; for (const k of ['uras3', 'ada3']) { const f = path.join(__dirname, '../assets/maskot', k + (MEV === 'kis' ? '_kis' : '') + '.webp'), b = fs.readFileSync(f), [w, h] = execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f]).toString().trim().split(',').map(Number); M[k] = { u: 'data:image/webp;base64,' + b.toString('base64'), w, h }; }
  // TASARIM KALIBI (kullanıcı): kafalar bitişik, Uras önde (Ada'nın saçı onun arkasında kalır), altlarında yatay oval kanal logosu
  const ic = .245, tw = M.uras3.w + M.ada3.w * (1 - ic), o = 500 / tw, x0 = KOSE.x1 - 500, alt = 24 + Math.max(M.uras3.h + 59, M.ada3.h) * o, cene = alt - 59 * o, k = (n, x) => `<image href="${M[n].u}" x="${x.toFixed(1)}" y="${((n === 'uras3' ? cene : alt) - M[n].h * o).toFixed(1)}" width="${(M[n].w * o).toFixed(1)}" height="${(M[n].h * o).toFixed(1)}" filter="url(#mkon)"/>`;
  const lx = x0 + M.uras3.w * o * .95 - 183, ly = cene - 2;
  s += `<defs><filter id="mkon" x="-15%" y="-15%" width="130%" height="130%"><feMorphology in="SourceAlpha" operator="dilate" radius="7.5" result="b"/><feFlood flood-color="#fff"/><feComposite in2="b" operator="in" result="k"/><feDropShadow in="k" dx="0" dy="5" stdDeviation="6" flood-color="#000" flood-opacity=".28" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><clipPath id="mkes"><rect x="${(x0 + M.uras3.w * o - 14).toFixed(0)}" y="0" width="900" height="${H}"/></clipPath><g clip-path="url(#mkes)">${k('ada3', x0 + M.uras3.w * o - M.ada3.w * o * ic)}</g>${k('uras3', x0)}
  <g transform="translate(${lx.toFixed(1)},${ly.toFixed(1)}) scale(1.22)"><rect width="300" height="84" rx="42" fill="#5B3FD6" stroke="#fff" stroke-width="6.2"/><text x="150" y="60" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="54" stroke="#fff" stroke-width="10" paint-order="stroke">${TS.rainbow('Pitişler')}</text></g>`; }

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${FONTS.fontCSS()}
body{margin:0}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">${s}<defs>${KONTUR}</defs></svg>${FONTS.PRELOAD}${DEFS3}</body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  // Zeminsiz başlık: iki satır aynı genişlikte bir blok olur; her harf ayrı renk, üstten ışıklı degrade, beyaz iç + koyu dış çizgi, aşağı doğru
  // kalınlık (kabartma) ve hafif oynak duruş. Arkasında yalnız yumuşak bir açıklık vardır.
  await p.evaluate(({ satirlar, renkler }) => {
    const kok = document.getElementById('baslik'); if (!kok) return;
    const NS = 'http://www.w3.org/2000/svg', el = (ad, o, ust) => { const e = document.createElementNS(NS, ad); for (const k in o) e.setAttribute(k, o[k]); (ust || kok).appendChild(e); return e; };
    const ac = (h, q) => '#' + [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16); return Math.round(q > 0 ? v + (255 - v) * q : v * (1 + q)).toString(16).padStart(2, '0'); }).join('');
    const d = el('defs', {});
    renkler.forEach((c, i) => { const g = el('linearGradient', { id: 'bh' + i, x1: 0, y1: 0, x2: 0, y2: 1 }, d); [[.12, ac(c, .42)], [.52, c], [.95, ac(c, -.16)]].forEach(([o, r]) => el('stop', { offset: o, 'stop-color': r }, g)); });
    const rg = el('radialGradient', { id: 'bhale' }, d); [[0, .62], [.55, .34], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': '#fff', 'stop-opacity': a }, rg));
    const yazi = { 'font-family': 'Pitis', 'font-weight': 700, 'text-anchor': 'middle', 'stroke-linejoin': 'round' };
    const GEN = 1010, olc = satirlar.map(tx => { const t = el('text', { ...yazi, 'font-size': 100 }); const w = [...tx].map(ch => { t.textContent = ch === ' ' ? 'i' : ch; return t.getComputedTextLength() + 7; }); t.remove(); return w; });
    const boy = olc.map(w => Math.min(satirlar.length > 1 ? 236 : 300, GEN / w.reduce((a, b) => a + b, 0) * 100)), enG = Math.max(...olc.map((w, i) => w.reduce((a, b) => a + b, 0) * boy[i] / 100));
    let y = 24; const harf = [];
    satirlar.forEach((tx, i) => { const f = boy[i], w = olc[i].map(v => v * f / 100), top = w.reduce((a, b) => a + b, 0); y += f * (/[ÜÖİĞ]/.test(tx) ? .92 : .80); let x = 30 + (enG - top) / 2;
      [...tx].forEach((ch, k) => { if (ch !== ' ') harf.push({ ch, x: x + w[k] / 2, y: y + (k % 2 ? 1 : -1) * f * .016, f, a: (k % 2 ? 1 : -1) * 2.2, c: (k + i * 3) % renkler.length }); x += w[k]; }); y += f * (/[ÇŞ]/.test(tx) ? .34 : .27); });
    el('ellipse', { cx: 30 + enG / 2, cy: y / 2, rx: enG * .66, ry: y * .72, fill: 'url(#bhale)' });
    const kat = (dy, o) => harf.forEach(h => { const t = el('text', { ...yazi, 'font-size': h.f, transform: `translate(${h.x},${h.y + dy * h.f}) rotate(${h.a})`, ...o(h) }); t.textContent = h.ch; });
    const KOYU = '#2D1B69';
    kat(.115, h => ({ fill: '#000', stroke: '#000', 'stroke-width': h.f * .27, opacity: .16 }));
    for (const q of [.085, .057, .028]) kat(q, h => ({ fill: '#1E1150', stroke: '#1E1150', 'stroke-width': h.f * .27 }));
    kat(0, h => ({ fill: KOYU, stroke: KOYU, 'stroke-width': h.f * .27 }));
    kat(0, h => ({ fill: '#fff', stroke: '#fff', 'stroke-width': h.f * .13 }));
    kat(0, h => ({ fill: `url(#bh${h.c})` }));
  }, { satirlar: titleLines.slice(0, 2), renkler: TS.COLORS });
  await p.waitForTimeout(100);
  const png = process.argv[3] + '.png';
  await p.screenshot({ path: png }); await b.close();
  // Canlı renk (kullanıcı, 2026-12-24): büyük kanalların kapak doygunluğu ortalama 0,51, bizimki 0,38'di. Hedefe gelene kadar doygunluk artar (en çok 1,7 kat).
  const HEDEF = .54, doy = vf => { const q = execFileSync('ffmpeg', ['-v', 'error', '-i', png, '-vf', vf + ',scale=160:90', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']); let t = 0; for (let i = 0; i < q.length; i += 3) { const m = Math.max(q[i], q[i + 1], q[i + 2]); t += m ? (m - Math.min(q[i], q[i + 1], q[i + 2])) / m : 0; } return t / (q.length / 3); };
  let k = 1, vf = 'null', d = doy(vf); const d0 = d; while (d < HEDEF && k < 1.7) { k += .05; vf = `eq=saturation=${k.toFixed(2)}:contrast=1.05`; d = doy(vf); }
  console.log(`Kapak renk doygunluğu ${d0.toFixed(2)} → ${d.toFixed(2)}`);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', vf + ',scale=1280:720:flags=lanczos', '-q:v', '3', process.argv[3]]);
  fs.unlinkSync(png);
})();
