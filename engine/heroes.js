// Masal kahramanları: gölgeli (3D görünümlü), eklemli vektör karakterler. Ücretsiz; emoji yerine kullanılır.
// Kullanım: actors=[dict(e="@tavsan", ...)] — sağa bakar (faces="right" kendiliğinden). Boyut ve konum emoji ile aynı:
// merkez (0,0), ayaklar ~ +0.48*size. Durum: act (idle|walk|run|jump|happy|cheer|sad|tired|sleep|fly|wave|spin|shake|hide),
// talk (konuşuyor), t (zaman). Göz kırpma, kulak/kuyruk/kanat hareketi, yürüme döngüsü burada.
const DEF = `<defs>
<radialGradient id="hgW" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#EEF0F6"/><stop offset="1" stop-color="#B9BED0"/></radialGradient>
<radialGradient id="hgPink" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#FFC4D6"/><stop offset="1" stop-color="#F38BAA"/></radialGradient>
<radialGradient id="hgShell" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#9BD35C"/><stop offset=".55" stop-color="#5E9E36"/><stop offset="1" stop-color="#2F6420"/></radialGradient>
<radialGradient id="hgSkin" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#DDF2A0"/><stop offset=".6" stop-color="#A9D36A"/><stop offset="1" stop-color="#6F9E3C"/></radialGradient>
<radialGradient id="hgOwl" cx=".38" cy=".28" r=".85"><stop offset="0" stop-color="#C98E5A"/><stop offset=".6" stop-color="#93582F"/><stop offset="1" stop-color="#5C3317"/></radialGradient>
<radialGradient id="hgBelly" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#FFF1D6"/><stop offset="1" stop-color="#E9C894"/></radialGradient>
<radialGradient id="hgSq" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#FFB46A"/><stop offset=".6" stop-color="#E5782C"/><stop offset="1" stop-color="#A44A14"/></radialGradient>
<radialGradient id="hgIris" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#7A4A26"/><stop offset=".7" stop-color="#3A1F0E"/><stop offset="1" stop-color="#1A0D05"/></radialGradient>
</defs>`;
let defsDone = false;
const R = (x, y, rx, ry, fill, extra = '') => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${fill}" ${extra}/>`;
const OUT = 'stroke="#3B2A4A" stroke-width="1.6" stroke-linejoin="round"';

// Göz: büyük, parlak, kırpan; mood: open|closed|happy|sad
function eye(x, y, r, t, mood, seed = 0) {
  const cyc = (t + seed) % 3.7, blink = cyc > 3.55 ? 0.12 : 1;
  if (mood === 'closed') return `<path d="M ${x - r} ${y} Q ${x} ${y + r * 0.7} ${x + r} ${y}" fill="none" stroke="#3B2A4A" stroke-width="2.2" stroke-linecap="round"/>`;
  if (mood === 'happy') return `<path d="M ${x - r} ${y + r * 0.2} Q ${x} ${y - r * 0.9} ${x + r} ${y + r * 0.2}" fill="none" stroke="#3B2A4A" stroke-width="2.4" stroke-linecap="round"/>`;
  const sy = blink;
  let s = `<g transform="translate(${x},${y}) scale(1,${sy})">` + R(0, 0, r, r * 1.18, '#fff', OUT) + R(r * 0.18, r * 0.12, r * 0.72, r * 0.86, 'url(#hgIris)')
    + R(r * 0.42, -r * 0.3, r * 0.3, r * 0.34, '#fff') + R(-r * 0.05, r * 0.45, r * 0.14, r * 0.14, '#fff', 'opacity=".8"') + '</g>';
  if (mood === 'sad') s += `<path d="M ${x - r} ${y - r * 1.3} L ${x + r * 0.8} ${y - r * 1.6}" stroke="#3B2A4A" stroke-width="2" stroke-linecap="round"/>`;
  return s;
}
function mouth(x, y, w, t, talk, mood) {
  if (talk) { const o = 0.35 + 0.65 * Math.abs(Math.sin(t * 11)); return `<path d="M ${x - w} ${y} Q ${x} ${y + w * 1.6 * o} ${x + w} ${y} Z" fill="#8E2F4A" ${OUT}/>` + R(x, y + w * 0.7 * o, w * 0.45, w * 0.3 * o, '#FF8FA8'); }
  if (mood === 'sad') return `<path d="M ${x - w} ${y + w * 0.5} Q ${x} ${y - w * 0.4} ${x + w} ${y + w * 0.5}" fill="none" stroke="#3B2A4A" stroke-width="2" stroke-linecap="round"/>`;
  if (mood === 'open') return `<path d="M ${x - w} ${y} Q ${x} ${y + w * 1.7} ${x + w} ${y} Z" fill="#8E2F4A" ${OUT}/>`;
  return `<path d="M ${x - w} ${y} Q ${x} ${y + w * 0.9} ${x + w} ${y}" fill="none" stroke="#3B2A4A" stroke-width="2" stroke-linecap="round"/>`;
}
const moodOf = act => act === 'sleep' ? 'closed' : (act === 'happy' || act === 'cheer') ? 'happy' : (act === 'sad' || act === 'tired') ? 'sad' : 'open';
const gait = (act, t) => act === 'run' ? Math.sin(t * 14) : act === 'walk' ? Math.sin(t * 7) : 0;

const H = {
  tavsan(t, act, talk) {
    const g = gait(act, t), sleep = act === 'sleep', m = moodOf(act);
    const earA = sleep ? 62 : act === 'sad' ? 40 : -8 + Math.sin(t * 3) * 5 + (act === 'run' ? 25 : 0);
    let s = '';
    // kuyruk + arka ayak
    s += `<circle cx="-33" cy="20" r="9" fill="url(#hgW)" ${OUT}/>`;
    s += R(-14 + g * 6, 42, 17, 7, 'url(#hgW)', OUT);
    // gövde
    s += R(-6, 18, 29, 25, 'url(#hgW)', OUT) + R(-12, 8, 12, 8, '#fff', 'opacity=".55"');
    s += R(4, 26, 13, 13, '#fff', 'opacity=".6"');
    // ön ayaklar
    s += R(10 - g * 6, 43, 9, 5.5, 'url(#hgW)', OUT) + R(20 + g * 6, 43, 9, 5.5, 'url(#hgW)', OUT);
    // kulaklar (başın arkasında)
    const ear = (ox, a, w) => `<g transform="translate(${ox},-30) rotate(${a})"><ellipse cx="0" cy="-20" rx="${w}" ry="24" fill="url(#hgW)" ${OUT}/><ellipse cx="0" cy="-19" rx="${w * 0.5}" ry="17" fill="url(#hgPink)"/></g>`;
    s += ear(6, earA - 14, 7.5);
    // baş
    s += `<circle cx="14" cy="-10" r="23" fill="url(#hgW)" ${OUT}/>` + R(6, -20, 9, 6, '#fff', 'opacity=".7"');
    s += ear(18, earA + 6, 8.5);
    s += R(27, 0, 6, 4, '#FFB3C7', 'opacity=".8"');
    s += eye(21, -12, 8.6, t, m, 0.3);
    s += `<path d="M 35 -5 l 3.2 -2.2 l 0 4.4 z" fill="#F07A9A" stroke="#C4506F" stroke-width="1"/>`;
    s += mouth(31, 2, 4.2, t, talk, m === 'sad' ? 'sad' : (act === 'cheer' || act === 'excited') ? 'open' : null);
    s += `<path d="M 33 -2 l 13 -3 M 33 0 l 13 1.5" stroke="#9AA0B5" stroke-width="1" stroke-linecap="round"/>`;
    return s;
  },
  kaplumbaga(t, act, talk) {
    const g = gait(act, t), sleep = act === 'sleep', m = moodOf(act);
    let s = '';
    const leg = (x, ph) => R(x + ph * 4, 40, 9, 8, 'url(#hgSkin)', OUT);
    s += leg(-26, -g) + leg(16, g);
    s += `<path d="M -40 26 l -10 4 l 10 3 z" fill="url(#hgSkin)" ${OUT}/>`;
    // boyun + baş (uyurken içeri çekilir)
    const hx = sleep ? 26 : 34 + (act === 'walk' ? Math.sin(t * 7) * 1.5 : 0), hy = sleep ? 14 : -2 + (act === 'happy' || act === 'cheer' ? -Math.abs(Math.sin(t * 6)) * 3 : 0);
    s += `<path d="M 18 18 Q ${hx - 6} ${hy + 18} ${hx - 4} ${hy + 6}" stroke="#7FAF45" stroke-width="15" fill="none" stroke-linecap="round"/>`;
    s += `<circle cx="${hx}" cy="${hy}" r="19" fill="url(#hgSkin)" ${OUT}/>` + R(hx - 6, hy - 8, 7, 4.5, '#fff', 'opacity=".55"');
    s += eye(hx + 4, hy - 5, 8.2, t, m, 1.1) + R(hx + 10, hy + 6, 4.5, 3, '#FF9FB5', 'opacity=".7"');
    s += mouth(hx + 9, hy + 6, 4.5, t, talk, m === 'sad' ? 'sad' : null);
    // kabuk
    s += R(-8, 33, 40, 8, '#4E8A2E', OUT);
    s += `<path d="M -46 32 Q -44 -22 -8 -24 Q 30 -22 32 32 Z" fill="url(#hgShell)" ${OUT}/>`;
    const plates = [[-8, -2, 13], [-29, 12, 10], [13, 12, 10], [-8, 22, 9]];
    plates.forEach(([x, y, r]) => { s += `<path d="M ${x - r} ${y} L ${x - r / 2} ${y - r * 0.85} L ${x + r / 2} ${y - r * 0.85} L ${x + r} ${y} L ${x + r / 2} ${y + r * 0.85} L ${x - r / 2} ${y + r * 0.85} Z" fill="#8CC456" opacity=".55" stroke="#2F6420" stroke-width="1.2"/>`; });
    s += R(-20, -10, 12, 6, '#fff', 'opacity=".35" transform="rotate(-20 -20 -10)"');
    return s;
  },
  baykus(t, act, talk) {
    const m = moodOf(act), flap = (act === 'fly' || act === 'wave' || act === 'cheer' || act === 'happy') ? Math.sin(t * 12) * 28 : Math.sin(t * 2) * 3;
    let s = '';
    const wing = (side) => `<g transform="translate(${side * 24},2) rotate(${side * (10 + flap)})"><ellipse cx="${side * 6}" cy="12" rx="11" ry="22" fill="url(#hgOwl)" ${OUT}/></g>`;
    s += wing(-1) + wing(1);
    s += R(0, 8, 30, 36, 'url(#hgOwl)', OUT) + R(0, 18, 19, 22, 'url(#hgBelly)');
    for (let i = 0; i < 3; i++) for (let j = -1; j <= 1; j++) s += `<path d="M ${j * 9 - 4} ${10 + i * 9} q 4 4 8 0" fill="none" stroke="#C9A06A" stroke-width="1.4"/>`;
    s += `<path d="M -24 -22 L -18 -40 L -8 -26 Z" fill="#93582F" ${OUT}/><path d="M 24 -22 L 18 -40 L 8 -26 Z" fill="#93582F" ${OUT}/>`;
    s += R(-11, -14, 12, 12, '#FFE9B0', OUT) + R(11, -14, 12, 12, '#FFE9B0', OUT);
    s += eye(-11, -14, 7.5, t, m, 0.6) + eye(11, -14, 7.5, t, m, 0.6);
    s += talk ? `<path d="M -5 -3 L 5 -3 L 0 ${5 + Math.abs(Math.sin(t * 11)) * 5} Z" fill="#F5A33A" ${OUT}/>` : `<path d="M -5 -4 L 5 -4 L 0 5 Z" fill="#F5A33A" ${OUT}/>`;
    s += R(-8, 44, 6, 3.5, '#F5A33A', OUT) + R(8, 44, 6, 3.5, '#F5A33A', OUT);
    return s;
  },
  sincap(t, act, talk) {
    const g = gait(act, t), m = moodOf(act), sw = Math.sin(t * 3) * 6;
    let s = '';
    s += `<path transform="rotate(${sw} -14 30)" d="M -14 34 C -52 30 -60 -14 -40 -38 C -24 -56 -2 -40 -18 -26 C -32 -14 -28 8 -10 18 Z" fill="url(#hgSq)" ${OUT}/>`;
    s += `<path transform="rotate(${sw} -14 30)" d="M -36 -30 C -30 -40 -20 -38 -22 -30" fill="none" stroke="#FFD2A0" stroke-width="3" opacity=".7"/>`;
    s += R(4 + g * 3, 42, 10, 5.5, 'url(#hgSq)', OUT);
    s += R(6, 20, 18, 24, 'url(#hgSq)', OUT) + R(10, 24, 10, 15, 'url(#hgBelly)');
    s += `<circle cx="18" cy="-12" r="17" fill="url(#hgSq)" ${OUT}/>` + R(12, -20, 7, 4.5, '#fff', 'opacity=".5"');
    s += `<path d="M 8 -24 L 10 -40 L 20 -27 Z" fill="#E5782C" ${OUT}/>`;
    s += R(28, -4, 9, 7, '#FFE1C0') + eye(23, -14, 7.2, t, m, 2.2);
    s += `<circle cx="35" cy="-7" r="2.6" fill="#3B2A4A"/>` + mouth(30, -1, 3.5, t, talk, m === 'sad' ? 'sad' : null);
    s += `<g transform="translate(26,14)">${R(0, 0, 6, 7, '#A0612B', OUT)}<path d="M -6 -3 Q 0 -10 6 -3 Z" fill="#6B3E1A"/></g>`;
    return s;
  },
};

// ---- Genişletilmiş kütüphane (kullanıcı, 2026-12-06: "bu 3D yeteneğini gelecekteki tüm video ve kapaklarda kullan") ----
// Renk paletleri: açık -> orta -> koyu radyal degrade (3D hacim)
const PAL = {
  gray: ['#E9ECF2', '#B7BDCB', '#7D8496'], brown: ['#D9A066', '#A8682F', '#6B3E17'], gold: ['#FFE08A', '#F2B33D', '#B97814'],
  orange: ['#FFC27A', '#F08A2E', '#B4511A'], cream: ['#FFFFFF', '#F4EBDD', '#CDBFA6'], dark: ['#6C6F80', '#3F4253', '#1F2130'],
  yellow: ['#FFF6A8', '#FFD93D', '#D9A400'], green: ['#C8F08A', '#6CC04A', '#2E7D32'], elephant: ['#D5DAE6', '#9AA3B8', '#626B82'],
  pink: ['#FFD6E2', '#F7A1BA', '#D4708E'], white: ['#FFFFFF', '#EEF0F6', '#B9BED0'], red: ['#C7643F', '#8E3B1F', '#55200F'],
  blue: ['#9FE4FF', '#38B6F0', '#1272B0'], crow: ['#8A93AE', '#454B66', '#1E2233'], fish: ['#FFD27A', '#FF8A3D', '#D64F1C'],
  hen: ['#F7B489', '#D65A2A', '#8A3012'],
  wolf: ['#C9D0DE', '#8792AA', '#4E5870'],
};
const PDEF = '<defs>' + Object.entries(PAL).map(([k, [a, b, c]]) => `<radialGradient id="hp_${k}" cx=".36" cy=".28" r=".85"><stop offset="0" stop-color="${a}"/><stop offset=".6" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></radialGradient>`).join('') + '</defs>';
const F = k => `url(#hp_${k})`;
const shine = (x, y, rx, ry) => R(x, y, rx, ry, '#fff', 'opacity=".45"');

// Dört ayaklı şablon (sağa bakar). c: body, head, ears ('pointy'|'floppy'|'round'|'big'|'none'), snout, tail ('curl'|'long'|'tuft'|'fluffy'|'short'|'thin'),
// spots, mane, horns, trunk, fluffy (kuzu), whiskers
function quad(c) {
  return (t, act, talk) => {
    const g = gait(act, t), m = moodOf(act), sleep = act === 'sleep';
    const body = F(c.body), head = F(c.head || c.body), sx = c.scale || 1;
    let s = '';
    const leg = (x, ph, back) => `<rect x="${x - 6 + ph * 5}" y="${22}" width="12" height="${22 - Math.abs(ph) * 2}" rx="6" fill="${back ? (c.legBack || body) : body}" ${OUT}/>` + R(x + ph * 5, 44, 8, 4, c.hoof || (c.legColor || '#3B2A4A'), 'opacity="' + (c.hoof ? 1 : 0.25) + '"');
    // kuyruk
    const sw = Math.sin(t * (act === 'happy' || act === 'cheer' ? 14 : 3)) * (act === 'happy' || act === 'cheer' ? 18 : 6);
    const tail = {
      curl: `<path d="M -34 6 q -16 -10 -10 -26 q 6 -10 12 -2" fill="none" stroke="${c.tailColor || '#6B3E17'}" stroke-width="7" stroke-linecap="round"/>`,
      long: `<path d="M -34 8 q -22 -6 -20 -30" fill="none" stroke="${c.tailColor || '#7D8496'}" stroke-width="7" stroke-linecap="round"/>`,
      thin: `<path d="M -34 12 q -20 4 -26 -14" fill="none" stroke="${c.tailColor || '#D4708E'}" stroke-width="3" stroke-linecap="round"/>`,
      tuft: `<path d="M -34 8 q -18 0 -22 -20" fill="none" stroke="${c.tailColor || '#B97814'}" stroke-width="4" stroke-linecap="round"/><circle cx="-56" cy="-13" r="7" fill="${c.tuftColor || '#8E4B12'}" ${OUT}/>`,
      fluffy: `<path d="M -30 14 C -60 14 -66 -24 -44 -30 C -34 -32 -30 -18 -36 -10 Z" fill="${body}" ${OUT}/><path d="M -58 -18 C -60 -28 -50 -32 -44 -30 L -50 -20 Z" fill="#fff"/>`,
      short: `<circle cx="-35" cy="6" r="6" fill="${body}" ${OUT}/>`,
    }[c.tail || 'short'];
    s += `<g transform="rotate(${sw} -34 8)">${tail}</g>`;
    s += leg(-22, -g, 1) + leg(14, g, 1);
    // gövde
    if (c.fluffy) { [[-22, 6], [-10, -4], [4, -6], [16, 2], [-24, 22], [-6, 26], [12, 24], [22, 14], [-4, 10]].forEach(([x, y]) => { s += `<circle cx="${x}" cy="${y}" r="14" fill="${body}" ${OUT}/>`; }); s += R(-4, 10, 24, 14, body); }
    else s += R(-4, 12, 33 * sx, 21 * sx, body, OUT);
    if (c.belly) s += R(2, 22, 18, 9, F(c.belly), 'opacity=".9"');
    if (c.spots) s += R(-16, 6, 9, 7, '#2B2B35') + R(6, 16, 7, 5, '#2B2B35') + R(-22, 22, 5, 4, '#2B2B35');
    s += shine(-14, 2, 13, 6);
    s += leg(-12, g, 0) + leg(22, -g, 0);
    // baş
    const hx = 26 + (sleep ? -2 : 0), hy = -10 + (sleep ? 8 : 0) + (act === 'happy' || act === 'cheer' ? -Math.abs(Math.sin(t * 6)) * 3 : 0);
    if (c.mane) { for (let i = 0; i < 12; i++) { const a = i * 30 * Math.PI / 180; s += `<circle cx="${hx - 3 + Math.cos(a) * 21}" cy="${hy + Math.sin(a) * 21}" r="11" fill="${F(c.mane)}" ${OUT}/>`; } }
    const ears = c.ears || 'round';
    const earB = () => ({
      pointy: `<path d="M ${hx - 14} ${hy - 12} L ${hx - 10} ${hy - 34} L ${hx - 1} ${hy - 18} Z" fill="${head}" ${OUT}/><path d="M ${hx - 11} ${hy - 16} L ${hx - 9} ${hy - 28} L ${hx - 4} ${hy - 19} Z" fill="${c.earIn || '#F7A1BA'}"/>`,
      round: `<circle cx="${hx - 12}" cy="${hy - 17}" r="8" fill="${head}" ${OUT}/><circle cx="${hx - 12}" cy="${hy - 17}" r="4" fill="${c.earIn || '#F7A1BA'}"/>`,
      big: `<circle cx="${hx - 12}" cy="${hy - 18}" r="13" fill="${head}" ${OUT}/><circle cx="${hx - 12}" cy="${hy - 18}" r="8" fill="${c.earIn || '#F7A1BA'}"/>`,
      floppy: `<path d="M ${hx - 12} ${hy - 14} C ${hx - 30} ${hy - 12} ${hx - 26} ${hy + 14} ${hx - 14} ${hy + 10} Z" fill="${F(c.earColor || c.body)}" ${OUT}/>`,
      elephant: `<path d="M ${hx - 8} ${hy - 18} C ${hx - 40} ${hy - 26} ${hx - 42} ${hy + 18} ${hx - 10} ${hy + 14} Z" fill="${head}" ${OUT}/><path d="M ${hx - 12} ${hy - 12} C ${hx - 32} ${hy - 16} ${hx - 32} ${hy + 10} ${hx - 13} ${hy + 8} Z" fill="#E9B3C4" opacity=".7"/>`,
      none: '',
    })[ears];
    if (ears !== 'floppy') s += earB();
    if (ears === 'pointy') s += `<path d="M ${hx - 1} ${hy - 16} L ${hx + 7} ${hy - 36} L ${hx + 13} ${hy - 15} Z" fill="${head}" ${OUT}/><path d="M ${hx + 3} ${hy - 18} L ${hx + 7} ${hy - 30} L ${hx + 10} ${hy - 18} Z" fill="${c.earIn || '#F7A1BA'}"/>`;
    if (c.horns) s += `<path d="M ${hx - 6} ${hy - 18} q -4 -10 2 -14" fill="none" stroke="#F4E3B5" stroke-width="5" stroke-linecap="round"/><path d="M ${hx + 6} ${hy - 19} q 2 -10 8 -12" fill="none" stroke="#F4E3B5" stroke-width="5" stroke-linecap="round"/>`;
    if (c.fluffy) [[-8, -14], [2, -20], [12, -16]].forEach(([x, y]) => { s += `<circle cx="${hx + x}" cy="${hy + y}" r="8" fill="${F('white')}" ${OUT}/>`; });
    s += `<circle cx="${hx}" cy="${hy}" r="${c.headR || 20}" fill="${head}" ${OUT}/>` + shine(hx - 7, hy - 9, 7, 4.5);
    if (ears === 'floppy') s += earB();
    if (c.trunk) { const tw = Math.sin(t * 2.5) * 8 + (act === 'happy' || act === 'cheer' ? -18 : 0); s += `<path d="M ${hx + 14} ${hy + 4} C ${hx + 30} ${hy + 8} ${hx + 32} ${hy + 22} ${hx + 26 + tw * 0.3} ${hy + 30 + tw * 0.4}" fill="none" stroke="${PAL[c.body][1]}" stroke-width="10" stroke-linecap="round"/><path d="M ${hx + 14} ${hy + 4} C ${hx + 30} ${hy + 8} ${hx + 32} ${hy + 22} ${hx + 26 + tw * 0.3} ${hy + 30 + tw * 0.4}" fill="none" stroke="#3B2A4A" stroke-width="1.2" opacity=".5"/>`; }
    if (c.snout) s += R(hx + 14, hy + 5, 11, 8.5, F(c.snout), OUT) + `<ellipse cx="${hx + 22}" cy="${hy + 1}" rx="3.6" ry="2.8" fill="${c.nose || '#3B2A4A'}"/>`;
    if (c.pig) s += `<ellipse cx="${hx + 19}" cy="${hy + 4}" rx="9" ry="8" fill="#F7A1BA" ${OUT}/><ellipse cx="${hx + 16.5}" cy="${hy + 4}" rx="1.8" ry="2.6" fill="#A8476A"/><ellipse cx="${hx + 21.5}" cy="${hy + 4}" rx="1.8" ry="2.6" fill="#A8476A"/>`;
    s += R(hx + 10, hy + 8, 4.5, 3, '#FF9FB5', 'opacity=".7"');
    s += eye(hx + 6, hy - 6, c.eyeR || 7.8, t, m, (c.seed || 0));
    s += mouth(hx + (c.snout ? 16 : 13), hy + (c.snout ? 11 : 9), 4, t, talk, m === 'sad' ? 'sad' : (act === 'cheer' || act === 'excited') ? 'open' : null);
    if (c.whiskers) s += `<path d="M ${hx + 22} ${hy + 6} l 13 -3 M ${hx + 22} ${hy + 8} l 13 2" stroke="#7D8496" stroke-width="1" stroke-linecap="round"/>`;
    return s;
  };
}
// Kuş şablonu (civciv, ördek, horoz)
function bird(c) {
  return (t, act, talk) => {
    const m = moodOf(act), flap = (act === 'fly' || act === 'happy' || act === 'cheer' || act === 'wave') ? Math.sin(t * 14) * 30 : Math.sin(t * 2) * 4, g = gait(act, t);
    let s = '';
    s += `<path d="M ${-4 + g * 4} 30 l 0 14 m -5 0 l 10 0" stroke="#F08A2E" stroke-width="4" stroke-linecap="round"/><path d="M ${8 - g * 4} 30 l 0 14 m -5 0 l 10 0" stroke="#F08A2E" stroke-width="4" stroke-linecap="round"/>`;
    if (c.tail === 'rooster') { const ws = Math.sin(t * 3) * 4; [['green', -34], ['red', -14], ['gold', 8]].forEach(([k, r]) => { s += `<path transform="rotate(${r + ws} -22 4)" d="M -22 4 C -40 -2 -52 -26 -44 -44 C -36 -30 -26 -14 -16 -6 Z" fill="${F(k)}" ${OUT}/>`; }); }
    else if (c.tail) s += `<path d="M -26 6 C -50 -4 -48 -30 -34 -36 C -36 -20 -30 -8 -22 -4 Z" fill="${F(c.tail)}" ${OUT}/>`;
    s += R(0, 10, 28, 24, F(c.body), OUT) + shine(-10, 0, 10, 6);
    s += `<g transform="translate(-4,8) rotate(${-flap})"><ellipse cx="-6" cy="4" rx="15" ry="10" fill="${F(c.wing || c.body)}" ${OUT}/></g>`;
    const hx = c.neck ? 14 : 10, hy = c.neck ? -24 : -16;
    if (c.comb) s += `<path d="M ${hx - 8} ${hy - 14} q 2 -10 7 -4 q 3 -9 7 -2 q 5 -6 6 3 Z" fill="#E63946" ${OUT}/>`;
    s += `<circle cx="${hx}" cy="${hy}" r="${c.headR || 17}" fill="${F(c.head || c.body)}" ${OUT}/>` + shine(hx - 6, hy - 7, 6, 4);
    if (c.tuft) s += `<path d="M ${hx - 2} ${hy - 16} q 2 -10 8 -8 M ${hx + 1} ${hy - 16} q 6 -6 10 0" stroke="${PAL[c.body][2]}" stroke-width="2.5" fill="none" stroke-linecap="round"/>`;
    s += eye(hx + 5, hy - 3, 7, t, m, c.seed || 0) + R(hx + 7, hy + 7, 4, 2.6, '#FF9FB5', 'opacity=".7"');
    const op = talk ? Math.abs(Math.sin(t * 11)) * 5 : 0;
    if (c.bill === 'flat') s += `<path d="M ${hx + 12} ${hy + 1} q 14 -2 16 4 q -8 4 -16 2 Z" fill="#F5A33A" ${OUT}/><path d="M ${hx + 12} ${hy + 6} q 12 ${2 + op} 14 ${1 + op}" fill="none" stroke="#B4511A" stroke-width="1.5"/>`;
    else if (c.bill === 'long') s += `<path d="M ${hx + 12} ${hy - 3} q 14 1 20 6 q -9 ${3 + op * 0.4} -20 ${4 + op * 0.4} Z" fill="#4A4F5E" ${OUT}/><path d="M ${hx + 14} ${hy + 1} l 14 2" stroke="#2A2D38" stroke-width="1.2"/>`;
    else s += `<path d="M ${hx + 13} ${hy - 1} l 10 4 l -10 ${3 + op * 0.4} Z" fill="#F5A33A" ${OUT}/>`;
    if (c.wattle) s += R(hx + 14, hy + 11, 3.5, 5, '#E63946', OUT);
    return s;
  };
}
Object.assign(H, {
  kedi: quad({ body: 'orange', ears: 'pointy', tail: 'long', tailColor: '#E07A2A', belly: 'cream', whiskers: 1, seed: 0.4 }),
  kopek: quad({ body: 'brown', ears: 'floppy', earColor: 'red', tail: 'curl', snout: 'cream', belly: 'cream', seed: 1.3 }),
  inek: quad({ body: 'white', ears: 'round', horns: 1, spots: 1, snout: 'pink', nose: '#B24D6B', tail: 'tuft', tailColor: '#7D8496', tuftColor: '#2B2B35', hoof: '#3B2A4A', seed: 2.1 }),
  kuzu: quad({ body: 'white', head: 'dark', fluffy: 1, ears: 'floppy', earColor: 'dark', tail: 'short', hoof: '#3B2A4A', seed: 0.9 }),
  aslan: quad({ body: 'gold', mane: 'orange', ears: 'round', snout: 'cream', tail: 'tuft', seed: 1.7 }),
  fil: quad({ body: 'elephant', ears: 'elephant', trunk: 1, tail: 'thin', tailColor: '#626B82', scale: 1.08, headR: 22, seed: 2.6 }),
  ayi: quad({ body: 'brown', ears: 'round', earIn: '#D9A066', snout: 'gold', nose: '#3B2A4A', belly: 'gold', tail: 'short', seed: 0.2 }),
  tilki: quad({ body: 'orange', ears: 'pointy', earIn: '#3B2A4A', snout: 'cream', tail: 'fluffy', belly: 'cream', seed: 3.1 }),
  domuz: quad({ body: 'pink', ears: 'pointy', earIn: '#D4708E', pig: 1, tail: 'curl', tailColor: '#D4708E', seed: 0.6 }),
  kurt: quad({ body: 'wolf', ears: 'pointy', earIn: '#4E5870', snout: 'cream', nose: '#2B2B35', tail: 'fluffy', belly: 'cream', seed: 2.4 }),
  fare: quad({ body: 'gray', ears: 'big', tail: 'thin', whiskers: 1, scale: 0.85, headR: 17, seed: 1.9 }),
  at(t, act, talk) { // uzun yüz, boyun, yele, uzun bacak, toynak, sarkan kuyruk
    const g = gait(act, t), m = moodOf(act), sleep = act === 'sleep', hp = act === 'happy' || act === 'cheer' || act === 'excited';
    const B = F('brown'), D = '#4A2A12';
    const leg = (x, ph) => `<rect x="${x - 6 + ph * 5}" y="12" width="12" height="${31 - Math.abs(ph) * 2}" rx="5.5" fill="${B}" ${OUT}/><rect x="${x - 7 + ph * 5}" y="${39 - Math.abs(ph) * 2}" width="14" height="8" rx="3" fill="#3B2A4A"/>`;
    const sw = Math.sin(t * (hp ? 12 : 2.5)) * (hp ? 16 : 5);
    let s = `<g transform="rotate(${sw} -34 0)"><path d="M -32 -4 C -54 -6 -60 18 -52 38 C -46 30 -42 16 -30 8 Z" fill="${D}" ${OUT}/></g>`;
    s += leg(-24, -g) + leg(12, g);
    const hx = sleep ? 34 : 32, hy = (sleep ? -8 : -32) + (hp ? -Math.abs(Math.sin(t * 6)) * 4 : Math.sin(t * 2));
    s += `<path d="M 6 -2 C 12 -16 ${hx - 14} ${hy - 4} ${hx - 4} ${hy + 2} L ${hx + 8} ${hy + 12} C 34 0 32 8 28 12 Z" fill="${B}" ${OUT}/>`;
    s += R(-4, 4, 34, 18, B, OUT) + shine(-14, -4, 13, 5);
    for (let i = 0; i < 5; i++) { const k = i / 4; s += `<circle cx="${6 + (hx - 14) * k}" cy="${-6 + (hy - 6 + 6) * k}" r="${7 - k}" fill="${D}" ${OUT}/>`; }
    s += leg(-14, g) + leg(22, -g);
    s += `<path d="M ${hx - 8} ${hy - 10} L ${hx - 6} ${hy - 28} L ${hx + 3} ${hy - 13} Z" fill="${B}" ${OUT}/><path d="M ${hx - 6} ${hy - 13} L ${hx - 5} ${hy - 22} L ${hx} ${hy - 14} Z" fill="#E9A3B5"/>`;
    s += `<ellipse cx="${hx + 6}" cy="${hy + 2}" rx="21" ry="14" transform="rotate(24 ${hx + 6} ${hy + 2})" fill="${B}" ${OUT}/>` + shine(hx - 2, hy - 6, 7, 4);
    s += `<ellipse cx="${hx + 19}" cy="${hy + 12}" rx="11" ry="9" transform="rotate(24 ${hx + 19} ${hy + 12})" fill="#EBCB9F" ${OUT}/><ellipse cx="${hx + 24}" cy="${hy + 9}" rx="2.4" ry="1.8" fill="#3B2A4A"/>`;
    s += `<path d="M ${hx - 6} ${hy - 12} q 6 -8 12 -2 q -2 6 -8 8 Z" fill="${D}"/>`;
    s += R(hx + 8, hy + 4, 4, 2.6, '#FF9FB5', 'opacity=".7"') + eye(hx + 2, hy - 3, 7.4, t, m, 2.9);
    s += mouth(hx + 17, hy + 18, 3.5, t, talk, m === 'sad' ? 'sad' : hp ? 'open' : null);
    return s;
  },
  civciv: bird({ body: 'yellow', tuft: 1, seed: 0.5 }),
  ordek: bird({ body: 'white', bill: 'flat', neck: 1, headR: 15, seed: 1.4 }),
  karga: bird({ body: 'crow', tail: 'crow', bill: 'long', headR: 16, seed: 0.8 }),
  tavuk: bird({ body: 'hen', comb: 1, wattle: 1, tail: 'red', headR: 16, seed: 1.1 }),
  horoz: bird({ body: 'white', comb: 1, wattle: 1, tail: 'rooster', neck: 1, headR: 14, seed: 2.2 }),
  kurbaga(t, act, talk) {
    const m = moodOf(act), j = act === 'jump' || act === 'happy' || act === 'cheer' ? Math.abs(Math.sin(t * 6)) : 0;
    let s = R(-20, 40 - j * 4, 14, 6, F('green'), OUT) + R(20, 40 - j * 4, 14, 6, F('green'), OUT);
    s += R(0, 18, 34, 24, F('green'), OUT) + R(0, 26, 22, 12, F('yellow'), 'opacity=".55"') + shine(-12, 6, 12, 6);
    s += `<circle cx="-14" cy="-6" r="13" fill="${F('green')}" ${OUT}/><circle cx="14" cy="-6" r="13" fill="${F('green')}" ${OUT}/>`;
    s += eye(-14, -7, 8.5, t, m, 0.7) + eye(14, -7, 8.5, t, m, 0.7);
    s += talk ? `<path d="M -18 14 Q 0 ${22 + Math.abs(Math.sin(t * 11)) * 10} 18 14 Z" fill="#8E2F4A" ${OUT}/>` : `<path d="M -18 14 Q 0 ${m === 'sad' ? 8 : 24} 18 14" fill="none" stroke="#2E5E1E" stroke-width="2.4" stroke-linecap="round"/>`;
    s += R(-22, 12, 5, 3, '#FF9FB5', 'opacity=".7"') + R(22, 12, 5, 3, '#FF9FB5', 'opacity=".7"');
    return s;
  },
  ari(t, act, talk) {
    const m = moodOf(act), fl = Math.sin(t * 40) * 12;
    let s = `<g opacity=".75"><ellipse cx="-8" cy="-24" rx="12" ry="20" fill="#E8F7FF" stroke="#9FD3F0" stroke-width="1.5" transform="rotate(${-20 + fl} -8 -6)"/><ellipse cx="8" cy="-24" rx="12" ry="20" fill="#E8F7FF" stroke="#9FD3F0" stroke-width="1.5" transform="rotate(${20 - fl} 8 -6)"/></g>`;
    s += `<path d="M -36 10 l -10 0" stroke="#3B2A4A" stroke-width="3" stroke-linecap="round"/>`;
    s += R(-6, 8, 30, 22, F('yellow'), OUT);
    s += `<path d="M -20 -11 Q -26 8 -20 28" stroke="#2B2B35" stroke-width="7" fill="none"/><path d="M -6 -14 Q -12 8 -6 30" stroke="#2B2B35" stroke-width="7" fill="none"/>`;
    s += shine(-14, -2, 10, 5);
    s += `<circle cx="24" cy="2" r="16" fill="${F('yellow')}" ${OUT}/>`;
    s += `<path d="M 20 -12 q -4 -14 -12 -16 M 28 -12 q 2 -14 10 -16" stroke="#2B2B35" stroke-width="2" fill="none"/><circle cx="8" cy="-28" r="3" fill="#2B2B35"/><circle cx="38" cy="-28" r="3" fill="#2B2B35"/>`;
    s += eye(29, -1, 6.5, t, m, 1.8) + mouth(31, 9, 3.6, t, talk, m === 'sad' ? 'sad' : null);
    return s;
  },
  balik(t, act, talk) {
    const m = moodOf(act), sw = Math.sin(t * 8) * 10;
    let s = `<path transform="rotate(${sw} -26 6)" d="M -26 6 L -52 -14 Q -46 6 -52 26 Z" fill="${F('fish')}" ${OUT}/>`;
    s += R(0, 6, 34, 24, F('fish'), OUT) + `<path d="M -6 -18 q 10 -14 22 -4" fill="${F('fish')}" ${OUT}/>` + shine(-8, -4, 14, 6);
    s += `<path d="M -10 -14 Q -16 6 -10 26" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>`;
    s += eye(16, 0, 7.5, t, m, 0.9) + mouth(26, 12, 4, t, talk, m === 'sad' ? 'sad' : null);
    return s;
  },
  karinca(t, act, talk) {
    const m = moodOf(act), g = gait(act, t);
    let s = '';
    for (let i = 0; i < 3; i++) s += `<path d="M ${-10 + i * 10} 14 l ${-6 + g * 4 * (i % 2 ? 1 : -1)} 28" stroke="#3B2A4A" stroke-width="3" stroke-linecap="round"/>`;
    s += R(-26, 12, 18, 15, F('red'), OUT) + R(-2, 10, 11, 10, F('red'), OUT) + shine(-30, 5, 7, 4);
    s += `<circle cx="20" cy="-4" r="17" fill="${F('red')}" ${OUT}/>` + shine(14, -12, 6, 4);
    s += `<path d="M 16 -20 q -6 -16 -14 -18 M 24 -20 q 4 -16 12 -18" stroke="#3B2A4A" stroke-width="2.4" fill="none"/><circle cx="2" cy="-38" r="3" fill="#55200F"/><circle cx="36" cy="-38" r="3" fill="#55200F"/>`;
    s += eye(25, -7, 7.5, t, m, 2.4) + mouth(30, 4, 3.6, t, talk, m === 'sad' ? 'sad' : null);
    return s;
  },
});
// Emoji -> vektör kahraman (bu emojiler her yerde otomatik olarak 3D görünümlü çizime döner)
const EMAP = { '🐇': 'tavsan', '🐰': 'tavsan', '🐢': 'kaplumbaga', '🦉': 'baykus', '🐿️': 'sincap', '🐿': 'sincap', '🐱': 'kedi', '🐈': 'kedi',
  '🐶': 'kopek', '🐕': 'kopek', '🐄': 'inek', '🐮': 'inek', '🐑': 'kuzu', '🐏': 'kuzu', '🦁': 'aslan', '🐘': 'fil', '🐻': 'ayi', '🦊': 'tilki',
  '🐷': 'domuz', '🐖': 'domuz', '🐺': 'kurt', '🐭': 'fare', '🐁': 'fare', '🐴': 'at', '🐎': 'at', '🐥': 'civciv', '🐤': 'civciv', '🐣': 'civciv', '🦆': 'ordek', '🐓': 'horoz', '🐔': 'horoz',
  '🐸': 'kurbaga', '🐝': 'ari', '🐟': 'balik', '🐠': 'balik', '🐜': 'karinca', '🐦‍⬛': 'karga' };
const SP = require('./sprites.js');  // görsel kütüphanesi: kayıtlı hayvan çizimi varsa vektörün yerine geçer
const key = e => (typeof e !== 'string' ? null : e[0] === '@' ? ((H[e.slice(1)] || SP.has(e.slice(1), 'hayvan')) ? e.slice(1) : null)
  : ((SP.has(SP.byEmoji(e), 'hayvan') ? SP.byEmoji(e) : null) || EMAP[e] || null));
let NOW = 0;
function has(e) { return !!key(e); }
// SVG: merkez (0,0), boyut = emoji boyutu
function draw(e, size, o = {}) {
  const k0 = key(e);
  if (SP.has(k0, 'hayvan')) return SP.drawFit(k0, size, { t: o.t ?? NOW, act: o.act, talk: o.talk, golge: o.golge ?? (SP.ucB(k0) ? undefined : false) });  // 3B modeller kendi temas gölgesini çizer
  const f = H[k0]; if (!f) return '';
  const k = size / 100;
  return `${DEF}${PDEF}<g transform="scale(${k})">${f(o.t ?? NOW, o.act || 'idle', !!o.talk)}</g>`;
}
module.exports = { has, draw, names: Object.keys(H), setTime: t => { NOW = t; }, EMAP };
