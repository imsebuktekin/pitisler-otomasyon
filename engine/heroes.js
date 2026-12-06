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
    s += mouth(31, 2, 4.2, t, talk, m === 'sad' ? 'sad' : act === 'cheer' ? 'open' : null);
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

function has(e) { return typeof e === 'string' && e[0] === '@' && !!H[e.slice(1)]; }
// SVG: merkez (0,0), boyut = emoji boyutu
function draw(e, size, o = {}) {
  const f = H[e.slice(1)]; if (!f) return '';
  const k = size / 100;
  return `${DEF}<g transform="scale(${k})">${f(o.t || 0, o.act || 'idle', !!o.talk)}</g>`;
}
module.exports = { has, draw, names: Object.keys(H) };
