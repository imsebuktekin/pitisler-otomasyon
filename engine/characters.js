// Pitişler karakter kütüphanesi — düz vektör (flat) stil, SVG üretir.
// Her karakter ayak tabanı ortası (0,0) olacak şekilde çizilir; yukarı doğru negatif y.

const SKIN = '#F6CDA8', SKIN_SHADE = '#E9B48C', CHEEK = '#F4A3A3', LINE = '#5A3A2E';
const MOUTH = '#B3263E', TONGUE = '#F27C8C';

function face(cx, cy, r, mood = 'happy', extra = '') {
  const ex = r * 0.36, ey = cy - r * 0.05;
  let eyes, mouth;
  if (mood === 'happy') {
    eyes = [-1, 1].map(s => `<path d="M ${cx + s * ex - r * 0.16} ${ey} Q ${cx + s * ex} ${ey - r * 0.2} ${cx + s * ex + r * 0.16} ${ey}" stroke="${LINE}" stroke-width="${r * 0.07}" fill="none" stroke-linecap="round"/>`).join('');
    mouth = `<path d="M ${cx - r * 0.3} ${cy + r * 0.28} Q ${cx} ${cy + r * 0.78} ${cx + r * 0.3} ${cy + r * 0.28} Z" fill="${MOUTH}"/>
      <path d="M ${cx - r * 0.15} ${cy + r * 0.55} Q ${cx} ${cy + r * 0.42} ${cx + r * 0.15} ${cy + r * 0.55} Q ${cx} ${cy + r * 0.66} ${cx - r * 0.15} ${cy + r * 0.55} Z" fill="${TONGUE}"/>
      <path d="M ${cx - r * 0.26} ${cy + r * 0.3} L ${cx + r * 0.26} ${cy + r * 0.3} L ${cx + r * 0.22} ${cy + r * 0.38} L ${cx - r * 0.22} ${cy + r * 0.38} Z" fill="#fff"/>`;
  } else if (mood === 'talk') {
    eyes = [-1, 1].map(s => `<ellipse cx="${cx + s * ex}" cy="${ey}" rx="${r * 0.08}" ry="${r * 0.11}" fill="${LINE}"/><circle cx="${cx + s * ex + r * 0.03}" cy="${ey - r * 0.04}" r="${r * 0.03}" fill="#fff"/>`).join('');
    mouth = `<ellipse cx="${cx}" cy="${cy + r * 0.42}" rx="${r * 0.16}" ry="${r * 0.13}" fill="${MOUTH}"/><ellipse cx="${cx}" cy="${cy + r * 0.48}" rx="${r * 0.09}" ry="${r * 0.05}" fill="${TONGUE}"/>`;
  } else if (mood === 'wow') { // şaşkın / heyecanlı (kapak için): kocaman gözler, O ağız
    eyes = [-1, 1].map(s => `<ellipse cx="${cx + s * ex}" cy="${ey}" rx="${r * 0.15}" ry="${r * 0.19}" fill="#fff" stroke="${LINE}" stroke-width="${r * 0.035}"/><circle cx="${cx + s * ex + r * 0.02}" cy="${ey + r * 0.02}" r="${r * 0.095}" fill="${LINE}"/><circle cx="${cx + s * ex + r * 0.05}" cy="${ey - r * 0.03}" r="${r * 0.035}" fill="#fff"/>`).join('');
    mouth = `<ellipse cx="${cx}" cy="${cy + r * 0.45}" rx="${r * 0.17}" ry="${r * 0.22}" fill="${MOUTH}"/><ellipse cx="${cx}" cy="${cy + r * 0.56}" rx="${r * 0.1}" ry="${r * 0.07}" fill="${TONGUE}"/>`;
  } else { // smile (kapalı ağız, açık göz)
    eyes = [-1, 1].map(s => `<ellipse cx="${cx + s * ex}" cy="${ey}" rx="${r * 0.08}" ry="${r * 0.11}" fill="${LINE}"/><circle cx="${cx + s * ex + r * 0.03}" cy="${ey - r * 0.04}" r="${r * 0.03}" fill="#fff"/>`).join('');
    mouth = `<path d="M ${cx - r * 0.22} ${cy + r * 0.35} Q ${cx} ${cy + r * 0.58} ${cx + r * 0.22} ${cy + r * 0.35}" stroke="${MOUTH}" stroke-width="${r * 0.07}" fill="none" stroke-linecap="round"/>`;
  }
  const lift = mood === 'wow' ? r * 0.1 : 0;
  const brows = [-1, 1].map(s => `<path d="M ${cx + s * ex - r * 0.13} ${ey - r * 0.3 - lift} Q ${cx + s * ex} ${ey - r * 0.37 - lift} ${cx + s * ex + r * 0.13} ${ey - r * 0.3 - lift}" stroke="${LINE}" stroke-width="${r * 0.045}" fill="none" stroke-linecap="round" opacity=".8"/>`).join('');
  const cheeks = [-1, 1].map(s => `<ellipse cx="${cx + s * r * 0.58}" cy="${cy + r * 0.25}" rx="${r * 0.15}" ry="${r * 0.1}" fill="${CHEEK}" opacity=".85"/>`).join('');
  const nose = `<path d="M ${cx - r * 0.05} ${cy + r * 0.14} Q ${cx} ${cy + r * 0.2} ${cx + r * 0.05} ${cy + r * 0.14}" stroke="${SKIN_SHADE}" stroke-width="${r * 0.05}" fill="none" stroke-linecap="round"/>`;
  return brows + eyes + cheeks + nose + mouth + extra;
}

function arm(x, y, len, angle, sleeveColor, w) {
  // angle derece: 0 = aşağı, 90 = yana, 150 = yukarı
  const a = angle * Math.PI / 180;
  const ex = x + Math.sin(a) * len, ey = y + Math.cos(a) * len;
  const sx = x + Math.sin(a) * len * 0.35, sy = y + Math.cos(a) * len * 0.35;
  return `<line x1="${x}" y1="${y}" x2="${ex}" y2="${ey}" stroke="${SKIN}" stroke-width="${w}" stroke-linecap="round"/>
    <circle cx="${ex}" cy="${ey}" r="${w * 0.62}" fill="${SKIN}"/>
    <line x1="${x}" y1="${y}" x2="${sx}" y2="${sy}" stroke="${sleeveColor}" stroke-width="${w * 1.35}" stroke-linecap="round"/>`;
}

function legs(x, top, len, w, shoe, gap, shoeStroke) {
  return [-1, 1].map(s => `<line x1="${x + s * gap}" y1="${top}" x2="${x + s * gap}" y2="${top + len}" stroke="${SKIN}" stroke-width="${w}" stroke-linecap="round"/>
    <ellipse cx="${x + s * gap + s * w * 0.35}" cy="${top + len + w * 0.15}" rx="${w * 1.05}" ry="${w * 0.6}" fill="${shoe}"${shoeStroke ? ` stroke="${shoeStroke}" stroke-width="${w * 0.18}"` : ''}/>
`).join('');
}

function star(cx, cy, r, fill) {
  let p = '';
  for (let i = 0; i < 10; i++) {
    const rr = i % 2 ? r * 0.45 : r, a = Math.PI / 5 * i - Math.PI / 2;
    p += `${cx + rr * Math.cos(a)},${cy + rr * Math.sin(a)} `;
  }
  return `<polygon points="${p}" fill="${fill}" stroke="${fill}" stroke-width="${r * 0.15}" stroke-linejoin="round"/>`;
}
const heart = (cx, cy, s, fill) => `<path d="M ${cx} ${cy + s * 0.9} C ${cx - s * 1.4} ${cy} ${cx - s * 0.9} ${cy - s} ${cx} ${cy - s * 0.35} C ${cx + s * 0.9} ${cy - s} ${cx + s * 1.4} ${cy} ${cx} ${cy + s * 0.9} Z" fill="${fill}"/>`;

// ---------------- Karakterler ----------------

function uras({ mood = 'happy', armL = 20, armR = 20 } = {}) {
  // Uras: sarı dikenli saç, mavi yıldızlı tişört, lacivert şort
  const r = 92, hy = -470;
  const hair = `<path d="M ${-r * 1.03} ${hy + 8} Q ${-r * 1.08} ${hy - r * 0.9} ${-r * 0.6} ${hy - r * 1.0}
      L ${-r * 0.5} ${hy - r * 1.45} L ${-r * 0.2} ${hy - r * 1.05} L 0 ${hy - r * 1.6} L ${r * 0.2} ${hy - r * 1.05}
      L ${r * 0.5} ${hy - r * 1.45} L ${r * 0.6} ${hy - r * 0.98} Q ${r * 1.08} ${hy - r * 0.9} ${r * 1.03} ${hy + 8}
      Q ${r * 0.9} ${hy - r * 0.45} ${r * 0.45} ${hy - r * 0.5} L ${r * 0.25} ${hy - r * 0.3} L 0 ${hy - r * 0.52}
      L ${-r * 0.3} ${hy - r * 0.32} L ${-r * 0.5} ${hy - r * 0.5} Q ${-r * 0.92} ${hy - r * 0.45} ${-r * 1.03} ${hy + 8} Z" fill="#F7D55A"/>`;
  return `<g>
    ${legs(0, -175, 120, 30, '#E8524A', 26)}
    <path d="M -78 -215 L 78 -215 L 82 -150 Q 82 -140 72 -140 L 8 -140 L 0 -165 L -8 -140 L -72 -140 Q -82 -140 -82 -150 Z" fill="#2E4A8C"/>
    ${arm(-85, -330, 125, -armL, '#2F7BD6', 34)}
    ${arm(85, -330, 125, armR, '#2F7BD6', 34)}
    <rect x="-24" y="${hy + r * 0.8}" width="48" height="50" fill="${SKIN_SHADE}"/>
    <path d="M -88 -345 Q -88 -362 -70 -362 L 70 -362 Q 88 -362 88 -345 L 80 -210 L -80 -210 Z" fill="#2F7BD6"/>
    <path d="M -30 -362 Q 0 -335 30 -362" fill="${SKIN_SHADE}"/>
    ${star(0, -282, 40, '#F7C93A')}
    <circle cx="${-r * 0.98}" cy="${hy + 8}" r="20" fill="${SKIN}"/><circle cx="${r * 0.98}" cy="${hy + 8}" r="20" fill="${SKIN}"/>
    <circle cx="0" cy="${hy}" r="${r}" fill="${SKIN}"/>
    ${hair}
    ${face(0, hy + 8, r, mood)}
  </g>`;
}

function ada({ mood = 'happy', armL = 20, armR = 20 } = {}) {
  // Ada: kahverengi saç, iki yandan toplu (sarı tokalı), pembe kalpli elbise
  const r = 84, hy = -420;
  const pig = s => `<path d="M ${s * r * 0.85} ${hy - r * 0.1} Q ${s * r * 1.75} ${hy + r * 0.1} ${s * r * 1.45} ${hy + r * 1.15} Q ${s * r * 1.15} ${hy + r * 1.4} ${s * r * 0.95} ${hy + r * 0.9} Q ${s * r * 1.15} ${hy + r * 0.4} ${s * r * 0.8} ${hy + r * 0.25} Z" fill="#8A5530"/>
      <path d="M ${s * r * 0.98} ${hy - r * 0.06} L ${s * r * 1.32} ${hy - r * 0.3} L ${s * r * 1.32} ${hy + r * 0.2} Z" fill="#F7C93A"/>
      <path d="M ${s * r * 0.98} ${hy - r * 0.06} L ${s * r * 0.75} ${hy - r * 0.36} L ${s * r * 0.75} ${hy + r * 0.2} Z" fill="#F2B321"/>`;
  const hair = `${pig(-1)}${pig(1)}
      <path d="M ${-r * 1.02} ${hy + r * 0.2} Q ${-r * 1.08} ${hy - r * 1.12} ${0} ${hy - r * 1.08} Q ${r * 1.08} ${hy - r * 1.12} ${r * 1.02} ${hy + r * 0.2}
      Q ${r * 0.9} ${hy - r * 0.45} ${r * 0.35} ${hy - r * 0.6} Q ${r * 0.1} ${hy - r * 0.35} ${-r * 0.15} ${hy - r * 0.62} Q ${-r * 0.85} ${hy - r * 0.5} ${-r * 1.02} ${hy + r * 0.2} Z" fill="#8A5530"/>`;
  return `<g>
    ${legs(0, -150, 105, 26, '#D6336C', 22)}
    ${arm(-72, -295, 108, -armL, '#E24E8E', 30)}
    ${arm(72, -295, 108, armR, '#E24E8E', 30)}
    <rect x="-20" y="${hy + r * 0.8}" width="40" height="45" fill="${SKIN_SHADE}"/>
    <path d="M -62 -320 Q -62 -330 -50 -330 L 50 -330 Q 62 -330 62 -320 L 98 -145 Q 98 -132 85 -132 L -85 -132 Q -98 -132 -98 -145 Z" fill="#F06AA6"/>
    <path d="M -26 -330 Q 0 -306 26 -330" fill="${SKIN_SHADE}"/>
    <rect x="-94" y="-160" width="188" height="16" rx="6" fill="#D94E8C"/>
    ${heart(0, -245, 32, '#FFFFFF')}
    <circle cx="${-r * 0.98}" cy="${hy + 10}" r="17" fill="${SKIN}"/><circle cx="${r * 0.98}" cy="${hy + 10}" r="17" fill="${SKIN}"/>
    <circle cx="0" cy="${hy}" r="${r}" fill="${SKIN}"/>
    ${hair}
    ${face(0, hy + 10, r, mood)}
  </g>`;
}

function anne({ mood = 'smile', armL = 15, armR = 15 } = {}) {
  // Anne: koyu kestane uzun dalgalı saç, turkuaz elbise, sarı çiçek broş
  const r = 86, hy = -640;
  const backHair = `<path d="M ${-r * 1.05} ${hy - r * 0.2} Q ${-r * 1.25} ${hy + r * 1.2} ${-r * 1.1} ${hy + r * 2.0} Q ${-r * 0.6} ${hy + r * 2.15} ${-r * 0.5} ${hy + r * 1.3}
      L ${r * 0.5} ${hy + r * 1.3} Q ${r * 0.6} ${hy + r * 2.15} ${r * 1.1} ${hy + r * 2.0} Q ${r * 1.25} ${hy + r * 1.2} ${r * 1.05} ${hy - r * 0.2} Z" fill="#5B3420"/>`;
  const frontHair = `<path d="M ${-r * 1.05} ${hy + r * 0.3} Q ${-r * 1.15} ${hy - r * 1.15} ${r * 0.1} ${hy - r * 1.1} Q ${r * 1.15} ${hy - r * 1.05} ${r * 1.05} ${hy + r * 0.3}
      Q ${r * 0.95} ${hy - r * 0.5} ${r * 0.45} ${hy - r * 0.62} Q ${-r * 0.2} ${hy - r * 0.8} ${-r * 0.7} ${hy - r * 0.2} Q ${-r * 0.9} ${hy + r * 0.05} ${-r * 1.05} ${hy + r * 0.3} Z" fill="#6B3E26"/>`;
  const flower = (cx, cy) => [0, 72, 144, 216, 288].map(a => `<circle cx="${cx + 13 * Math.cos(a * Math.PI / 180)}" cy="${cy + 13 * Math.sin(a * Math.PI / 180)}" r="10" fill="#FFD54A"/>`).join('') + `<circle cx="${cx}" cy="${cy}" r="8" fill="#F28C28"/>`;
  return `<g>
    ${backHair}
    ${legs(0, -170, 150, 26, '#7A3E9D', 26)}
    ${arm(-80, -505, 175, -armL, '#1FB5A6', 30)}
    ${arm(80, -505, 175, armR, '#1FB5A6', 30)}
    <rect x="-20" y="${hy + r * 0.8}" width="40" height="70" fill="${SKIN_SHADE}"/>
    <path d="M -72 -500 Q -72 -525 -50 -525 L 50 -525 Q 72 -525 72 -500 L 74 -360 L 135 -170 Q 138 -155 122 -155 L -122 -155 Q -138 -155 -135 -170 L -74 -360 Z" fill="#1FB5A6"/>
    <path d="M -28 -525 Q 0 -488 28 -525" fill="${SKIN_SHADE}"/>
    <rect x="-76" y="-372" width="152" height="18" rx="8" fill="#178F84"/>
    ${flower(-36, -460)}
    <circle cx="0" cy="${hy}" r="${r}" fill="${SKIN}"/>
    <circle cx="${-r * 0.98}" cy="${hy + 12}" r="17" fill="${SKIN}"/><circle cx="${r * 0.98}" cy="${hy + 12}" r="17" fill="${SKIN}"/>
    <circle cx="${-r * 0.98}" cy="${hy + 34}" r="7" fill="#F7C93A"/><circle cx="${r * 0.98}" cy="${hy + 34}" r="7" fill="#F7C93A"/>
    ${frontHair}
    ${face(0, hy + 10, r, mood)}
  </g>`;
}

function baba({ mood = 'smile', armL = 15, armR = 15 } = {}) {
  // Baba (anlatıcı): genç, sakalsız, gözlüksüz; koyu kabarık saç, beyaz polo tişört, mavi kot, beyaz spor ayakkabı
  const r = 88, hy = -665;
  const HAIR = '#2A1E1A';
  const hair = `<path d="M ${-r * 1.02} ${hy + r * 0.15} Q ${-r * 1.12} ${hy - r * 0.7} ${-r * 0.7} ${hy - r * 1.0}
      Q ${-r * 0.75} ${hy - r * 1.45} ${-r * 0.2} ${hy - r * 1.5} L ${-r * 0.05} ${hy - r * 1.78} L ${r * 0.2} ${hy - r * 1.52}
      L ${r * 0.45} ${hy - r * 1.85} L ${r * 0.6} ${hy - r * 1.48} L ${r * 0.98} ${hy - r * 1.62} Q ${r * 0.95} ${hy - r * 1.25} ${r * 1.08} ${hy - r * 0.95}
      Q ${r * 1.12} ${hy - r * 0.4} ${r * 1.0} ${hy + r * 0.12}
      Q ${r * 0.92} ${hy - r * 0.42} ${r * 0.62} ${hy - r * 0.58} Q ${r * 0.15} ${hy - r * 0.46} ${-r * 0.3} ${hy - r * 0.64}
      Q ${-r * 0.8} ${hy - r * 0.48} ${-r * 1.02} ${hy + r * 0.15} Z" fill="${HAIR}"/>
      <path d="M ${-r * 0.55} ${hy - r * 1.05} Q ${-r * 0.1} ${hy - r * 1.45} ${r * 0.4} ${hy - r * 1.45}" stroke="#4A3A34" stroke-width="9" fill="none" stroke-linecap="round"/>
      <path d="M ${-r * 0.3} ${hy - r * 0.85} Q ${r * 0.2} ${hy - r * 1.2} ${r * 0.8} ${hy - r * 1.2}" stroke="#4A3A34" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75"/>
      <path d="M ${r * 0.05} ${hy - r * 0.7} Q ${r * 0.5} ${hy - r * 0.95} ${r * 0.95} ${hy - r * 0.8}" stroke="#4A3A34" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/>`;
  const brows = [-1, 1].map(sd => `<path d="M ${sd * r * 0.5} ${hy - r * 0.3} Q ${sd * r * 0.36} ${hy - r * 0.4} ${sd * r * 0.2} ${hy - r * 0.32}" stroke="${HAIR}" stroke-width="${r * 0.09}" fill="none" stroke-linecap="round"/>`).join('');
  const SHIRT = '#FAFAFC', SH_LINE = '#DCDDE6';
  return `<g>
    ${legs(0, -205, 160, 32, '#FFFFFF', 28, '#C9CED8')}
    <path d="M -84 -262 L 84 -262 L 82 -70 Q 82 -55 68 -55 L 12 -55 L 0 -200 L -12 -55 L -68 -55 Q -82 -55 -82 -70 Z" fill="#4A6FA5"/>
    <rect x="-82" y="-82" width="70" height="20" rx="6" fill="#6E8FC0"/><rect x="12" y="-82" width="70" height="20" rx="6" fill="#6E8FC0"/>
    <path d="M 0 -255 L 0 -200" stroke="#3B5C8F" stroke-width="5"/>
    ${arm(-96, -515, 185, -armL, SHIRT, 34)}
    ${arm(96, -515, 185, armR, SHIRT, 34)}
    <rect x="-24" y="${hy + r * 0.8}" width="48" height="70" fill="${SKIN_SHADE}"/>
    <path d="M -98 -500 Q -98 -535 -70 -535 L 70 -535 Q 98 -535 98 -500 L 94 -262 Q 94 -248 80 -248 L -80 -248 Q -94 -248 -94 -262 Z" fill="${SHIRT}" stroke="${SH_LINE}" stroke-width="4"/>
    <path d="M -36 -540 L 0 -505 L -16 -470 L -58 -515 Z" fill="#FFFFFF" stroke="${SH_LINE}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M 36 -540 L 0 -505 L 16 -470 L 58 -515 Z" fill="#FFFFFF" stroke="${SH_LINE}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M 0 -505 L 0 -420" stroke="${SH_LINE}" stroke-width="5"/>
    ${[-485, -455, -428].map(y => `<circle cx="9" cy="${y}" r="5" fill="#C9CED8"/>`).join('')}
    <circle cx="${-r * 0.98}" cy="${hy + 10}" r="19" fill="${SKIN}"/><circle cx="${r * 0.98}" cy="${hy + 10}" r="19" fill="${SKIN}"/>
    <circle cx="0" cy="${hy}" r="${r}" fill="${SKIN}"/>
    ${hair}
    ${face(0, hy + 8, r, mood)}
  </g>`;
}

function sunburst(w, h, cx, cy, c1 = '#FFB43A', c2 = '#FFC85C') {
  let rays = '';
  const n = 24, R = Math.hypot(w, h);
  for (let i = 0; i < n; i += 2) {
    const a1 = (i / n) * 2 * Math.PI, a2 = ((i + 1) / n) * 2 * Math.PI;
    rays += `<path d="M ${cx} ${cy} L ${cx + R * Math.cos(a1)} ${cy + R * Math.sin(a1)} L ${cx + R * Math.cos(a2)} ${cy + R * Math.sin(a2)} Z" fill="${c2}" opacity=".55"/>`;
  }
  return `<defs><radialGradient id="sb" cx="${cx / w}" cy="${cy / h}" r="0.9"><stop offset="0" stop-color="#FFF1B8"/><stop offset=".45" stop-color="${c1}"/><stop offset="1" stop-color="#F7902A"/></radialGradient></defs>
    <rect width="${w}" height="${h}" fill="url(#sb)"/>${rays}`;
}

// ---------------- Görsel (yapay zekâ çizimi) karakterler ----------------
// Kullanıcı kararı (2026-12-22): Pitişler karakterleri assets/sprites/<ad>.png çizimleriyle (ayrıntılı, gölgeli 2B) gösterilir.
// Dosya varsa vektör çizimin yerine geçer; ayak tabanı ortası (0,0). Hareket: nefes, konuşurken hece ritminde esneme,
// sevinçte/dansta sallanma. Görseller sayfaya bir kez <defs> olarak gömülür (SPRITE_DEFS), karelerde <use> ile çağrılır.
const SPR = {};
let NOW = 0;
try {
  const fs = require('fs'), path = require('path');
  const dir = path.join(__dirname, '..', 'assets', 'sprites');
  const HT = { anne: 750, baba: 780, ada: 520, uras: 585 };  // eski vektör karakterlerin boyları (yerleşim bozulmasın)
  for (const who of Object.keys(HT)) {
    const f = path.join(dir, who + '.png');
    if (!fs.existsSync(f)) continue;
    const b = fs.readFileSync(f);
    SPR[who] = { w: b.readUInt32BE(16), h: b.readUInt32BE(20), ht: HT[who], data: b.toString('base64') };
  }
} catch (e) { /* tarayıcı içinde çalışıyorsa vektör çizim kalır */ }
const SPRITE_DEFS = Object.keys(SPR).length ? `<svg width="0" height="0" style="position:absolute"><defs>${Object.entries(SPR).map(([who, s]) =>
  `<image id="spr_${who}" width="${s.w}" height="${s.h}" href="data:image/png;base64,${s.data}"/>`).join('')}</defs></svg>` : '';
const PH = { anne: 0.3, baba: 1.7, ada: 2.9, uras: 4.1 };
function sprite(who, { mood = 'smile', armL = 15, armR = 15 } = {}) {
  const s = SPR[who], k = s.ht / s.h, t = NOW + PH[who];
  let sx = 1, sy = 1 + Math.sin(t * 2.2) * 0.012, rot = Math.sin(t * 1.3) * 0.8;  // nefes ve hafif salınım
  if (mood === 'talk') { sy += 0.022; sx -= 0.012; rot += Math.sin(t * 4) * 1.5; }  // konuşma: hece ritminde esneme
  if (armL >= 140 && armR >= 140) { rot += Math.sin(t * 7) * 4; sy += Math.abs(Math.sin(t * 7)) * 0.03; }  // sevinç
  else if (Math.abs(armL - armR) > 40) rot += (armR - armL) / 40;  // dans / el sallama
  return `<g><ellipse cx="0" cy="-4" rx="${s.w * k * 0.32}" ry="${s.ht * 0.025}" fill="#000" opacity=".16"/>` +
    `<g transform="rotate(${rot.toFixed(2)}) scale(${sx.toFixed(4)},${sy.toFixed(4)})"><use href="#spr_${who}" transform="translate(${(-s.w * k / 2).toFixed(1)},${(-s.ht).toFixed(1)}) scale(${k.toFixed(5)})"/></g></g>`;
}
const wrapSpr = (who, f) => o => (SPR[who] ? sprite(who, o) : f(o));
if (typeof module !== 'undefined') module.exports = {
  uras: wrapSpr('uras', uras), ada: wrapSpr('ada', ada), anne: wrapSpr('anne', anne), baba: wrapSpr('baba', baba),
  sunburst, star, heart, SPRITE_DEFS, hasSprite: who => !!SPR[who], setTime: t => { NOW = t; } };
