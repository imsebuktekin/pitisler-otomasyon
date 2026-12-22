// Emojisi olmayan nesneler için çizimler (iş makineleri, özel araçlar).
// Sahnede emoji yerine "@ad" yazılır, ör. show=dict(type="item", emoji="@kepce", ...). Her çizim (0,0) merkezli ~200x200 kutudadır.
const DK = '#2D1B69';
// SPIN: tekerlek dönüş açısı (sahnede hareket eden araçlar için render.js ayarlar; durağan çizimde 0)
let SPIN = 0, ACT = '', AT = 0; // ACT: dig|lift|dump (render.js ayarlar), AT: zaman
const osc = (sp, a, b) => a + (b - a) * (0.5 + 0.5 * Math.sin(AT * sp));
const tire = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#2B2B33" stroke="${DK}" stroke-width="4"/><circle cx="${x}" cy="${y}" r="${r * 0.45}" fill="#C9CCD6"/><g transform="rotate(${SPIN} ${x} ${y})"><rect x="${x - r * 0.4}" y="${y - r * 0.08}" width="${r * 0.8}" height="${r * 0.16}" rx="${r * 0.06}" fill="#6B6F7D"/><rect x="${x - r * 0.08}" y="${y - r * 0.4}" width="${r * 0.16}" height="${r * 0.8}" rx="${r * 0.06}" fill="#6B6F7D"/></g><circle cx="${x}" cy="${y}" r="${r * 0.15}" fill="#6B6F7D"/>`;
// Kabin camında sevimli yüz
const face = (x, y, s = 1) => `<g transform="translate(${x},${y}) scale(${s})"><circle cx="-9" cy="-3" r="4.5" fill="${DK}"/><circle cx="9" cy="-3" r="4.5" fill="${DK}"/><circle cx="-7.5" cy="-4.5" r="1.5" fill="#fff"/><circle cx="10.5" cy="-4.5" r="1.5" fill="#fff"/><path d="M -7 6 Q 0 12 7 6" fill="none" stroke="${DK}" stroke-width="3" stroke-linecap="round"/><circle cx="-15" cy="5" r="3" fill="#F7A1B5" opacity=".8"/><circle cx="15" cy="5" r="3" fill="#F7A1B5" opacity=".8"/></g>`;
const cab = (x, y, w, h, col) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="${col}" stroke="${DK}" stroke-width="5"/><rect x="${x + 7}" y="${y + 7}" width="${w - 14}" height="${h * 0.55}" rx="6" fill="#BFE6FF" stroke="${DK}" stroke-width="3"/>${face(x + w / 2, y + 7 + h * 0.3, 0.9)}`;
const light = (x, y) => `<rect x="${x - 6}" y="${y - 12}" width="12" height="12" rx="3" fill="#FF9F1C" stroke="${DK}" stroke-width="3"/>`;

// Tekerlekli geri dönüşüm kutusu: gövde, kapak, simge, sevimli yüz
const bin = (col, dk, icon) => `<g>
  <path d="M -62 -54 L 62 -54 L 52 70 L -52 70 Z" fill="${col}" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
  <rect x="-70" y="-74" width="140" height="24" rx="8" fill="${dk}" stroke="${DK}" stroke-width="5"/>
  <rect x="-18" y="-84" width="36" height="12" rx="5" fill="${dk}" stroke="${DK}" stroke-width="4"/>
  <circle cx="0" cy="-4" r="30" fill="#fff" stroke="${DK}" stroke-width="3"/>
  <text x="0" y="12" text-anchor="middle" font-family="Noto Color Emoji" font-size="40">${icon}</text>
  ${face(0, 46, 0.9)}
  ${tire(-40, 76, 14)}${tire(40, 76, 14)}</g>`;


// Gezegen: yüzlü yuvarlak gövde (r≈78), iki ton + süs (krater, şerit, halka)
const planet = (c1, c2, extra = '', ring = '') => `<g>${ring ? `<ellipse cx="0" cy="6" rx="150" ry="34" fill="none" stroke="${ring}" stroke-width="18" transform="rotate(-14)"/>` : ''}
  <circle cx="0" cy="0" r="78" fill="${c1}" stroke="${DK}" stroke-width="5"/><path d="M -60 -50 A 78 78 0 0 1 40 -66 A 90 90 0 0 0 -66 30 Z" fill="#fff" opacity=".22"/>
  ${extra}${face(0, 14, 1.5)}
  ${ring ? `<g transform="rotate(-14)"><clipPath id="rfront"><rect x="-170" y="6" width="340" height="60"/></clipPath><ellipse cx="0" cy="6" rx="150" ry="34" fill="none" stroke="${ring}" stroke-width="18" clip-path="url(#rfront)"/></g>` : ''}
  <circle cx="0" cy="0" r="78" fill="none" stroke="${DK}" stroke-width="5" opacity="${ring ? 0 : 0}"/></g>`;

const V = {
  // Kepçe (kazıcı yükleyici): önde büyük kova, arkada küçük kazma kolu
  kepce: () => { const a = ACT === 'dig' ? osc(2.6, 0, 38) : 0; return `<g>
    <g transform="rotate(${a} -62 14)">
    <path d="M -95 30 L -78 -2 L -60 6 L -70 34 Z" fill="#F5B82E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M -112 34 L -66 34 L -72 62 L -108 62 Z" fill="#8C96A8" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    ${a > 19 ? `<path d="M -110 36 Q -100 18 -88 28 Q -78 16 -68 34 Z" fill="#9A6B3F" stroke="${DK}" stroke-width="4"/>` : ''}</g>
    <rect x="-60" y="8" width="130" height="46" rx="10" fill="#F5B82E" stroke="${DK}" stroke-width="5"/>
    ${cab(-10, -60, 66, 70, '#F5B82E')}${light(23, -60)}
    <path d="M 70 20 L 98 -18 L 112 -10 L 88 28 Z" fill="#F5B82E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 100 -20 L 122 -6 L 116 12 L 104 4 Z" fill="#8C96A8" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    ${tire(-30, 62, 30)}${tire(48, 66, 24)}</g>`; },
  // Ekskavatör: paletli, uzun kollu
  ekskavator: () => `<g>
    <rect x="-90" y="42" width="140" height="40" rx="20" fill="#3B3F4A" stroke="${DK}" stroke-width="5"/>
    ${[-68, -40, -12, 16, 38].map(x => `<circle cx="${x}" cy="62" r="11" fill="#8C96A8" stroke="${DK}" stroke-width="3"/>`).join('')}
    <rect x="-80" y="4" width="120" height="40" rx="10" fill="#F5B82E" stroke="${DK}" stroke-width="5"/>
    <rect x="-96" y="10" width="22" height="30" rx="6" fill="#E59E1B" stroke="${DK}" stroke-width="4"/>
    ${cab(-68, -58, 58, 64, '#F5B82E')}${light(-39, -58)}
    <g transform="rotate(${ACT === 'dig' ? osc(2.2, -14, 16) : 0} 30 14)"><path d="M 20 10 L 70 -70 L 86 -60 L 40 18 Z" fill="#F5B82E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 72 -70 L 112 -20 L 98 -10 L 64 -54 Z" fill="#F5B82E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 96 -16 L 126 -14 L 120 22 Q 104 26 92 10 Z" fill="#8C96A8" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <circle cx="78" cy="-64" r="6" fill="${DK}"/></g></g>`,
  // Vinçli kamyon: kırmızı kamyon, sarı uzun bom ve kanca
  vinc: () => `<g>
    <rect x="-105" y="16" width="150" height="36" rx="8" fill="#E63946" stroke="${DK}" stroke-width="5"/>
    ${cab(40, -34, 62, 86, '#E63946')}${light(71, -34)}
    <g transform="${ACT === 'lift' ? 'translate(-104,0) scale(-1,1)' : ''}">
    <path d="M -60 18 L 50 -95 L 62 -84 L -44 24 Z" fill="#F5B82E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M -50 10 L 40 -82" stroke="${DK}" stroke-width="2" stroke-dasharray="8 6"/>
    ${(() => { const hy = ACT === 'lift' ? osc(1.6, 10, -60) : -30; return `<line x1="56" y1="-90" x2="56" y2="${hy}" stroke="${DK}" stroke-width="3"/>
    <path d="M 56 ${hy} q 0 14 -10 14 q -8 0 -8 -8" fill="none" stroke="#6B6F7D" stroke-width="6" stroke-linecap="round"/>
    ${ACT === 'lift' ? `<line x1="46" y1="${hy + 14}" x2="34" y2="${hy + 30}" stroke="${DK}" stroke-width="2"/><line x1="46" y1="${hy + 14}" x2="58" y2="${hy + 30}" stroke="${DK}" stroke-width="2"/><rect x="24" y="${hy + 30}" width="44" height="34" rx="4" fill="#C98B4A" stroke="${DK}" stroke-width="4"/><path d="M 24 ${hy + 47} H 68 M 46 ${hy + 30} V ${hy + 64}" stroke="${DK}" stroke-width="2"/>` : ''}`; })()}</g>
    <rect x="-62" y="8" width="24" height="16" rx="4" fill="#8C96A8" stroke="${DK}" stroke-width="3"/>
    ${tire(-78, 58, 22)}${tire(-30, 58, 22)}${tire(72, 58, 22)}</g>`,
  // Damperli kamyon: turuncu, kasası toprak dolu
  damperli: () => { const a = ACT === 'dump' ? osc(1.4, 0, -32) : 0; let fall = '';
    if (ACT === 'dump' && a < -12) for (let q = 0; q < 6; q++) { const k = (AT * 1.8 + q / 6) % 1; fall += `<circle cx="${-118 - k * 14}" cy="${10 + k * 60}" r="${7 - k * 2}" fill="#9A6B3F" stroke="${DK}" stroke-width="2"/>`; }
    return `<g>${fall}
    <g transform="rotate(${a} -104 38)">
    <path d="M -110 -26 L 30 -26 L 22 40 L -100 40 Z" fill="#8C96A8" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    ${a > -24 ? `<path d="M -104 -26 Q -80 -58 -50 -38 Q -20 -62 6 -36 Q 22 -48 28 -26 Z" fill="#9A6B3F" stroke="${DK}" stroke-width="4"/>` : ''}</g>
    <rect x="-110" y="36" width="216" height="18" rx="6" fill="#FF8C2B" stroke="${DK}" stroke-width="5"/>
    ${cab(36, -40, 66, 80, '#FF8C2B')}${light(69, -40)}
    ${tire(-78, 60, 24)}${tire(-26, 60, 24)}${tire(74, 60, 24)}</g>`; },
  // Çöp kamyonu: yeşil, geri dönüşüm işaretli
  cop: () => { const C = ACT.startsWith('collect'), a = C ? osc(1.5, 0, 150) : 0; let fall = '';
    // collect_mavi / collect_sari / collect_yesil: kaldırılan kutu o renkte
    const bc = { collect_mavi: ['#3AA0F0', '#2378C4'], collect_sari: ['#F5C52E', '#D9A514'], collect_yesil: ['#2FB86B', '#1F8A4F'] }[ACT] || ['#7C8796', '#5C6675'];
    if (C && a > 110) for (let q = 0; q < 5; q++) { const k = (AT * 2 + q / 5) % 1; fall += `<rect x="${-96 + q * 9}" y="${-62 + k * 40}" width="10" height="10" rx="3" fill="${['#E63946', '#3AA0F0', '#F5B82E', '#8E5CE6', '#9A6B3F'][q]}" opacity="${1 - k}" transform="rotate(${k * 200} ${-91 + q * 9} ${-57 + k * 40})"/>`; }
    // collect: arkadaki kaldırıcı kol gri çöp kutusunu yukarı kaldırıp kamyonun içine boşaltır
    const lifter = C ? `<g transform="rotate(${a} -118 8)"><line x1="-118" y1="8" x2="-142" y2="30" stroke="${DK}" stroke-width="7" stroke-linecap="round"/>
      <g transform="translate(-150,34)"><path d="M -20 -26 L 20 -26 L 16 28 L -16 28 Z" fill="${bc[0]}" stroke="${DK}" stroke-width="4" stroke-linejoin="round"/><rect x="-23" y="-32" width="46" height="9" rx="3" fill="${bc[1]}" stroke="${DK}" stroke-width="3"/></g></g>` : '';
    return `<g>${fall}
    <rect x="-112" y="-50" width="148" height="96" rx="12" fill="#2FB86B" stroke="${DK}" stroke-width="5"/>
    <rect x="-122" y="-34" width="16" height="72" rx="5" fill="#1F8A4F" stroke="${DK}" stroke-width="4"/>
    <text x="-38" y="16" text-anchor="middle" font-family="Noto Color Emoji" font-size="54">♻️</text>
    ${cab(40, -34, 62, 80, '#2FB86B')}${light(71, -34)}
    <rect x="-112" y="40" width="214" height="14" rx="5" fill="#1F8A4F" stroke="${DK}" stroke-width="4"/>
    ${tire(-76, 60, 24)}${tire(-22, 60, 24)}${tire(72, 60, 24)}${lifter}</g>`; },
  // Geri dönüşüm kutuları (tekerlekli, yüzlü): mavi = kâğıt, sarı = plastik/metal, yeşil = cam
  kutu_mavi: () => bin('#3AA0F0', '#2378C4', '📄'),
  kutu_sari: () => bin('#F5C52E', '#D9A514', '🧴'),
  kutu_yesil: () => bin('#2FB86B', '#1F8A4F', '🫙'),
  // Beton mikseri: dönen çizgili tambur
  mikser: (t = 0) => `<g>
    <rect x="-110" y="32" width="214" height="18" rx="6" fill="#6B6F7D" stroke="${DK}" stroke-width="5"/>
    <g transform="translate(-36,-6) rotate(-12)"><clipPath id="mxc"><ellipse rx="76" ry="40"/></clipPath><ellipse rx="78" ry="42" fill="#F1F2F6" stroke="${DK}" stroke-width="5"/><g clip-path="url(#mxc)">
      ${[-40, -10, 20, 50].map((x, i) => `<path d="M ${x - 14 + ((t * 30) % 30)} -38 L ${x + 14 + ((t * 30) % 30)} 38" stroke="#E63946" stroke-width="10" opacity="${i % 2 ? 1 : .9}"/>`).join('')}</g>
      <ellipse rx="78" ry="42" fill="none" stroke="${DK}" stroke-width="5"/></g>
    ${cab(40, -36, 62, 76, '#3AA0F0')}${light(71, -36)}
    ${tire(-78, 58, 24)}${tire(-26, 58, 24)}${tire(72, 58, 24)}</g>`,
  // Çekici: mavi kamyon, arkada kancalı kol
  cekici: () => `<g>
    <rect x="-90" y="10" width="130" height="34" rx="8" fill="#3AA0F0" stroke="${DK}" stroke-width="5"/>
    <path d="M -40 12 L -100 -40 L -88 -50 L -26 6 Z" fill="#F5B82E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <line x1="-96" y1="-44" x2="-112" y2="10" stroke="${DK}" stroke-width="3"/>
    <path d="M -112 10 q 0 14 10 14 q 8 0 8 -8" fill="none" stroke="#6B6F7D" stroke-width="6" stroke-linecap="round"/>
    ${cab(34, -40, 66, 84, '#3AA0F0')}${light(67, -40)}
    ${tire(-58, 54, 24)}${tire(70, 54, 24)}</g>`,
  // Otobüs: sarı, yolcu pencereli, ön kabinde yüz (sağa bakar). Kapı pencerelerin yanında.
  otobus: () => `<g>
    <rect x="-118" y="-62" width="230" height="108" rx="16" fill="#F5B82E" stroke="${DK}" stroke-width="5"/>
    ${[-106, -72, -38].map(x => `<rect x="${x}" y="-50" width="28" height="34" rx="6" fill="#BFE6FF" stroke="${DK}" stroke-width="3"/>`).join('')}
    <rect x="-4" y="-50" width="28" height="82" rx="5" fill="#E9A23B" stroke="${DK}" stroke-width="3"/><line x1="10" y1="-48" x2="10" y2="30" stroke="${DK}" stroke-width="2"/>
    <rect x="-118" y="4" width="112" height="10" fill="#E63946"/>
    ${cab(32, -58, 76, 92, '#F5B82E')}${light(70, -62)}
    <rect x="100" y="14" width="12" height="10" rx="3" fill="#FFF6A8" stroke="${DK}" stroke-width="3"/>
    ${tire(-78, 50, 22)}${tire(66, 50, 22)}</g>`,

  // Roket: sağa uçar; burun sağda, pencerede yüz, kanatlar ve titreyen alev solda
  roket: () => { const f = osc(18, 0.8, 1.15); return `<g>
    <path d="M -96 -12 Q ${-96 - 60 * f} 0 -96 12 Z" fill="#FF9F1C" stroke="#E63946" stroke-width="4"/><path d="M -96 -7 Q ${-96 - 32 * f} 0 -96 7 Z" fill="#FFE27A"/>
    <path d="M -70 -30 L -104 -62 L -104 -22 Z M -70 30 L -104 62 L -104 22 Z" fill="#E63946" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M -100 -32 L 50 -32 Q 118 -24 132 0 Q 118 24 50 32 L -100 32 Q -110 0 -100 -32 Z" fill="#F4F6FB" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 62 -31 Q 118 -24 132 0 Q 118 24 62 31 Q 74 0 62 -31 Z" fill="#E63946" stroke="${DK}" stroke-width="4"/>
    <rect x="-92" y="-6" width="60" height="12" rx="6" fill="#3AA0F0"/>
    <circle cx="10" cy="0" r="25" fill="#BFE6FF" stroke="${DK}" stroke-width="5"/>${face(10, 2, 0.75)}
    <path d="M -50 32 L -30 52 L 0 52 L -12 32 Z" fill="#E63946" stroke="${DK}" stroke-width="4" stroke-linejoin="round"/></g>`; },
  dunya: () => planet('#3AA0F0', '', `<path d="M -50 -30 q 20 -24 40 -6 q 10 18 -12 26 q -22 6 -28 -20 Z M 20 30 q 24 -8 34 10 q -6 22 -26 18 q -16 -8 -8 -28 Z M 30 -50 q 20 0 22 14 q -16 6 -22 -14 Z" fill="#6CC04A" stroke="${DK}" stroke-width="3"/>`),
  ay: () => planet('#D5DAE6', '', `<circle cx="-40" cy="-30" r="13" fill="#AEB5C6"/><circle cx="44" cy="-24" r="9" fill="#AEB5C6"/><circle cx="40" cy="44" r="11" fill="#AEB5C6"/><circle cx="-46" cy="38" r="7" fill="#AEB5C6"/>`),
  mars: () => planet('#E2603A', '', `<circle cx="-42" cy="-28" r="11" fill="#B9442A"/><circle cx="46" cy="-18" r="8" fill="#B9442A"/><circle cx="36" cy="46" r="10" fill="#B9442A"/><circle cx="-48" cy="40" r="6" fill="#B9442A"/>`),
  jupiter: () => planet('#F2C08A', '', `<clipPath id="jcl"><circle r="76"/></clipPath><g clip-path="url(#jcl)"><rect x="-80" y="-56" width="160" height="14" fill="#C98A52"/><rect x="-80" y="-26" width="160" height="10" fill="#E0A46A"/><rect x="-80" y="40" width="160" height="14" fill="#C98A52"/><rect x="-80" y="62" width="160" height="10" fill="#E0A46A"/><ellipse cx="44" cy="48" rx="16" ry="9" fill="#D2553A"/></g>`),
  saturn: () => planet('#F5D37A', '', `<clipPath id="scl"><circle r="76"/></clipPath><g clip-path="url(#scl)"><rect x="-80" y="-48" width="160" height="10" fill="#E3B54F"/><rect x="-80" y="44" width="160" height="10" fill="#E3B54F"/></g>`, '#C99A5B'),
  gunes: () => { const r = osc(3, 0, 20); return `<g transform="rotate(${r})">${Array.from({ length: 12 }, (_, i) => `<path d="M -12 -86 L 0 -118 L 12 -86 Z" fill="#FFB703" stroke="${DK}" stroke-width="3" transform="rotate(${i * 30})"/>`).join('')}</g>${planet('#FFD93D', '', '<circle r="60" fill="#FFE27A" opacity=".6"/>')}`; },

  // Üç domuzcuğun evleri (masal): saman, tahta, tuğla. Kapı ortada, pencere sağda.
  ev_saman: () => `<g><path d="M -95 70 L -95 -10 L 95 -10 L 95 70 Z" fill="#F2D06B" stroke="${DK}" stroke-width="5"/>
    ${[-80, -55, -30, -5, 20, 45, 70].map(x => `<path d="M ${x} -6 L ${x + 6} 66" stroke="#C9A23B" stroke-width="3"/>`).join('')}
    <path d="M -118 -6 L 0 -96 L 118 -6 Z" fill="#E8B844" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    ${[-70, -40, -10, 20, 50].map(x => `<path d="M ${x} -14 L ${x + 14} -40" stroke="#B58A26" stroke-width="3"/>`).join('')}
    <path d="M -22 70 L -22 18 Q 0 2 22 18 L 22 70 Z" fill="#B58A26" stroke="${DK}" stroke-width="4"/></g>`,
  ev_tahta: () => `<g><rect x="-95" y="-14" width="190" height="84" fill="#C98A52" stroke="${DK}" stroke-width="5"/>
    ${[4, 22, 40].map(y => `<line x1="-95" y1="${y}" x2="95" y2="${y}" stroke="#9A6233" stroke-width="3"/>`).join('')}
    <path d="M -116 -10 L 0 -92 L 116 -10 Z" fill="#8C5A2E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <rect x="-20" y="16" width="40" height="54" rx="4" fill="#6B4122" stroke="${DK}" stroke-width="4"/>
    <rect x="44" y="4" width="34" height="28" rx="3" fill="#BFE6FF" stroke="${DK}" stroke-width="4"/></g>`,
  ev_tugla: () => `<g><rect x="-100" y="-20" width="200" height="90" fill="#D9573B" stroke="${DK}" stroke-width="5"/>
    <clipPath id="tcl"><rect x="-100" y="-20" width="200" height="90"/></clipPath><g clip-path="url(#tcl)">${[-2, 16, 34, 52].map((y, r) => Array.from({ length: 7 }, (_, i) => `<rect x="${-118 + i * 36 + (r % 2) * 18}" y="${y - 16}" width="34" height="16" fill="none" stroke="#A63A24" stroke-width="2"/>`).join('')).join('')}</g>
    <path d="M -122 -16 L 0 -100 L 122 -16 Z" fill="#7A3B2E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <rect x="50" y="-92" width="26" height="40" fill="#A63A24" stroke="${DK}" stroke-width="4"/>
    <rect x="-22" y="12" width="44" height="58" rx="6" fill="#2D6CB5" stroke="${DK}" stroke-width="4"/><circle cx="12" cy="42" r="3.5" fill="#FFD93D"/>
    <rect x="44" y="-2" width="36" height="30" rx="3" fill="#BFE6FF" stroke="${DK}" stroke-width="4"/>
    <rect x="-80" y="-2" width="36" height="30" rx="3" fill="#BFE6FF" stroke="${DK}" stroke-width="4"/></g>`,
  // Kum yığını (kum havuzu): içinde saklı oyuncaklar için; kepçe kazınca toz/kum taneleri sıçrar (act="dig" kepçede)
  kum: () => `<g><path d="M -130 60 Q -110 -10 -40 -38 Q 0 -54 40 -38 Q 110 -10 130 60 Z" fill="#F2C76E" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M -80 10 Q -40 -18 0 -24" fill="none" stroke="#FFE3A3" stroke-width="10" stroke-linecap="round"/>
    ${[[-70, 30], [-30, 8], [20, 30], [60, 12], [90, 40], [-100, 48], [0, 50], [40, -14]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4" fill="#D9A84A"/>`).join('')}
    <rect x="-140" y="56" width="280" height="10" rx="5" fill="#E0B45C" stroke="${DK}" stroke-width="4"/></g>`,
  // Çamur birikintisi
  camur: () => `<g><ellipse cx="0" cy="40" rx="120" ry="38" fill="#7A5230" stroke="${DK}" stroke-width="5"/>
    <ellipse cx="-30" cy="32" rx="40" ry="10" fill="#9A6B3F"/><ellipse cx="45" cy="48" rx="26" ry="7" fill="#9A6B3F"/>
    <circle cx="-70" cy="10" r="10" fill="#7A5230" stroke="${DK}" stroke-width="3"/><circle cx="70" cy="2" r="7" fill="#7A5230" stroke="${DK}" stroke-width="3"/></g>`,
  // Çamurun ön kenarı: aracın tekerleklerini örter (sahnede aracın ARKASINA "@camur", ÖNÜNE "@camur_on" koy)
  camur_on: () => `<g><path d="M -125 44 Q -120 74 0 84 Q 120 74 125 44 Q 95 56 62 50 Q 30 62 0 52 Q -36 62 -66 50 Q -100 58 -125 44 Z" fill="#7A5230" stroke="${DK}" stroke-width="5" stroke-linejoin="round"/>
    <ellipse cx="-44" cy="66" rx="26" ry="6" fill="#9A6B3F"/><ellipse cx="52" cy="70" rx="20" ry="5" fill="#9A6B3F"/></g>`,
  // Çamura saplanmış kamyon (hikâye sahnesi için)
  saplanan: () => `<g><ellipse cx="0" cy="44" rx="125" ry="36" fill="#6A4628" stroke="${DK}" stroke-width="5"/>
    <g transform="translate(0,8) rotate(-7) scale(.85)">${V.damperli()}</g>
    <path d="M -125 44 Q -120 70 0 80 Q 120 70 125 44 Q 90 30 60 40 Q 30 24 0 38 Q -40 24 -70 40 Q -100 30 -125 44 Z" fill="#7A5230" stroke="${DK}" stroke-width="5"/>
    <ellipse cx="-40" cy="58" rx="30" ry="7" fill="#9A6B3F"/><ellipse cx="50" cy="64" rx="22" ry="6" fill="#9A6B3F"/>
    <circle cx="-95" cy="20" r="8" fill="#7A5230" stroke="${DK}" stroke-width="3"/><circle cx="100" cy="14" r="6" fill="#7A5230" stroke="${DK}" stroke-width="3"/>
    <text x="-70" y="-62" font-family="Pitis" font-weight="700" font-size="40" fill="#E63946" stroke="#fff" stroke-width="7" paint-order="stroke">?!</text></g>`,
};

// e "@ad" ise çizimi döndürür; değilse null
const SP = require('./sprites.js');  // görsel kütüphanesi: kayıtlı araç/eşya çizimi varsa vektörün ve emojinin yerine geçer
const spKey = e => typeof e !== 'string' ? null : e[0] === '@' ? (SP.has(e.slice(1), 'arac') || SP.has(e.slice(1), 'esya') ? e.slice(1) : null)
  : ((k => (SP.has(k, 'arac') || SP.has(k, 'esya')) ? k : null)(SP.byEmoji(e)));
function draw(e, x, y, size, t = 0) {
  const sk = spKey(e);
  if (sk) return `<g transform="translate(${x},${y})">${SP.drawFit(sk, size * 1.15, { t: AT || t, act: SP.get(sk).tur === 'arac' ? (ACT || 'drive') : 'idle' })}</g>`;
  if (typeof e !== 'string' || e[0] !== '@' || !V[e.slice(1)]) return null;
  return `<g transform="translate(${x},${y}) scale(${size / 165})">${V[e.slice(1)](t)}</g>`;
}

// Sağa bakan çizimler (kabin sağda). Kepçe sola bakar (kova solda). Çamur gibi yönsüzler için fark etmez.
const RIGHT = new Set(['roket', 'otobus', 'damperli', 'cop', 'mikser', 'cekici', 'vinc', 'ekskavator', 'saplanan']);
const has = e => !!spKey(e) || (typeof e === 'string' && e[0] === '@' && !!V[e.slice(1)]);
const facesRight = e => (spKey(e) ? SP.get(spKey(e)).yon !== 'on' : has(e) && RIGHT.has(e.slice(1)));
const setSpin = a => { SPIN = a; };
const setPose = (act, t) => { ACT = act || ''; AT = t || 0; };
if (typeof module !== 'undefined') module.exports = { V, draw, has, facesRight, setSpin, setPose, names: Object.keys(V) };
