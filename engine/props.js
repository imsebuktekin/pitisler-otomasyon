// Kış sahnesi parçaları: arka plan, kar taneleri, kardan adam, havuç, muz, elma, bere, atkı
const lerp = (a, b, k) => a + (b - a) * k;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const easeOutBack = k => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); };
const pop = (t, t0, d = 0.35) => t < t0 ? 0 : easeOutBack(clamp((t - t0) / d));

function rnd(i) { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

function winterBg(w, h, groundY) {
  return `<defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7EC8FF"/><stop offset=".7" stop-color="#CBEBFF"/><stop offset="1" stop-color="#EAF7FF"/></linearGradient>
    <linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DCEBFA"/></linearGradient></defs>
    <rect width="${w}" height="${h}" fill="url(#sky)"/>
    <circle cx="${w * 0.82}" cy="${h * 0.3}" r="${w * 0.09}" fill="#FFF6C9" opacity=".9"/>
    <path d="M 0 ${groundY - 140} Q ${w * 0.25} ${groundY - 260} ${w * 0.5} ${groundY - 150} T ${w} ${groundY - 170} L ${w} ${h} L 0 ${h} Z" fill="#F2F8FF"/>
    ${[[0.12, 1], [0.88, 0.9]].map(([x, s]) => tree(w * x, groundY - 110, s)).join('')}
    <path d="M 0 ${groundY - 30} Q ${w * 0.3} ${groundY - 90} ${w * 0.6} ${groundY - 40} T ${w} ${groundY - 50} L ${w} ${h} L 0 ${h} Z" fill="url(#snowg)"/>`;
}
function tree(x, y, s) {
  return `<g transform="translate(${x},${y}) scale(${s})">
    <rect x="-14" y="-10" width="28" height="60" fill="#8A5A3B"/>
    <path d="M 0 -300 L 110 -10 L -110 -10 Z" fill="#2FA36B"/><path d="M 0 -300 L 70 -130 Q 0 -110 -70 -130 Z" fill="#fff"/>
    <path d="M 0 -200 L 95 -60 Q 0 -40 -95 -60 Z" fill="#fff" opacity=".85"/></g>`;
}
// Yağmur: eğik damlalar, hafif gri-mavi hava. g: 0-1 şiddet (başlarken ve dinerken yumuşak geçer)
// kat: 'arka' = hava ve yerdeki halkalar (kahramanların arkasına), 'on' = yalnız damlalar, '' = hava + damla (film karesinin üstüne; halka kıyafete düşmesin)
function rainfall(w, h, t, g = 1, n = 130, kat = '', kal = 1) {
  if (g <= 0) return '';
  let s = kat === 'on' ? '' : `<rect width="${w}" height="${h}" fill="#4A6796" opacity="${(.24 * g).toFixed(3)}"/>`;
  if (kat !== 'arka') for (let i = 0; i < n * g; i++) {
    const z = .5 + rnd(i + 11) * .8, sp = (1050 + rnd(i + 99) * 450) * z, uz = 54 * z * kal, y = ((rnd(i + 7) * h + t * sp) % (h + 160)) - 80, x = ((rnd(i + 3) * (w + 300) - y * .18) % (w + 300) + w + 300) % (w + 300) - 40;
    s += `<path d="M ${x.toFixed(1)} ${y.toFixed(1)} l ${(-uz * .18).toFixed(1)} ${uz.toFixed(1)}" stroke="#DDF1FF" stroke-width="${(5.5 * z * kal).toFixed(1)}" stroke-linecap="round" opacity="${(.42 + .4 * z * rnd(i + 5)).toFixed(2)}"/>`;
  }
  if (kat === 'arka') for (let i = 0; i < 26 * g; i++) { const k = (t * 1.7 + rnd(i + 21)) % 1, c = Math.floor(t * 1.7 + rnd(i + 21)), x = rnd(i * 3 + c * 7) * w, y = h * (.72 + .27 * rnd(i * 5 + c)); s += `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(6 + 30 * k).toFixed(1)}" ry="${(2 + 9 * k).toFixed(1)}" fill="none" stroke="#EAF7FF" stroke-width="3" opacity="${(.8 * (1 - k)).toFixed(2)}"/>`; }
  return s;
}
function snowfall(w, h, t, n = 70, speed = 1) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const r = 5 + rnd(i) * 9, sp = (60 + rnd(i + 99) * 90) * speed;
    const y = ((rnd(i + 7) * h + t * sp) % (h + 40)) - 20;
    const x = rnd(i + 3) * w + Math.sin(t * 1.3 + i) * 18;
    s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" opacity="${0.65 + rnd(i + 5) * 0.35}"/>`;
  }
  return s;
}
function carrot(x, y, len = 90, angle = 0) {
  return `<g transform="translate(${x},${y}) rotate(${angle})">
    <path d="M 0 -18 Q ${len * 0.5} -10 ${len} 0 Q ${len * 0.5} 10 0 18 Q -8 0 0 -18 Z" fill="#F7891F"/>
    <path d="M ${len * 0.25} -10 l 6 8 M ${len * 0.5} -6 l 5 7" stroke="#D96E0E" stroke-width="4" stroke-linecap="round"/></g>`;
}
function bigCarrot(x, y, s = 1) {
  return `<g transform="translate(${x},${y}) scale(${s})">
    <path d="M -10 -70 Q -40 -110 -20 -120 Q 0 -100 0 -75 Q 10 -115 35 -110 Q 30 -85 10 -70 Z" fill="#3DBA5B"/>
    <path d="M -38 -70 Q 0 -85 38 -70 Q 20 30 0 90 Q -20 30 -38 -70 Z" fill="#F7891F"/>
    <path d="M -20 -30 l 16 4 M 6 0 l 14 -3 M -10 30 l 12 3" stroke="#D96E0E" stroke-width="6" stroke-linecap="round"/></g>`;
}
function banana(x, y, s = 1) {
  return `<g transform="translate(${x},${y}) scale(${s})">
    <path d="M -75 -40 Q -60 70 70 40 Q 80 30 70 25 Q -20 40 -50 -45 Z" fill="#FFD93B" stroke="#E8B10E" stroke-width="6" stroke-linejoin="round"/>
    <path d="M -80 -45 l 16 -10 l 8 14 Z" fill="#7A5A1E"/></g>`;
}
function apple(x, y, s = 1) {
  return `<g transform="translate(${x},${y}) scale(${s})">
    <path d="M 0 -50 C -60 -80 -95 -10 -70 40 C -50 85 -15 85 0 70 C 15 85 50 85 70 40 C 95 -10 60 -80 0 -50 Z" fill="#E83A3A"/>
    <path d="M 0 -50 Q -4 -80 8 -95" stroke="#6B4423" stroke-width="9" fill="none" stroke-linecap="round"/>
    <path d="M 8 -80 Q 40 -105 55 -75 Q 30 -60 8 -80 Z" fill="#3DBA5B"/>
    <ellipse cx="-35" cy="-15" rx="12" ry="22" fill="#fff" opacity=".45"/></g>`;
}
function snowman(x, y, o = {}) {
  // y = zemin. o: buttons (0..3 adet, her biri 0..1 ölçek), nose (0..1), noseFrom {x,y}, scarf (0..1), happy
  const b = { r: 165, y: y - 150 }, m = { r: 120, y: y - 375 }, hd = { r: 92, y: y - 555 };
  const ball = (c, cl = '#FFFFFF') => `<circle cx="${x}" cy="${c.y}" r="${c.r}" fill="${cl}"/><path d="M ${x - c.r * 0.8} ${c.y + c.r * 0.45} A ${c.r} ${c.r} 0 0 0 ${x + c.r * 0.8} ${c.y + c.r * 0.45}" stroke="#CFE2F5" stroke-width="${c.r * 0.12}" fill="none" stroke-linecap="round"/>`;
  const btns = (o.buttons || []).map((k, i) => k > 0 ? `<circle cx="${x}" cy="${m.y - 60 + i * 60}" r="${17 * k}" fill="#3A3F5C"/>` : '').join('');
  const nk = o.nose || 0;
  let nose = '';
  if (nk > 0) {
    const fx = o.noseFrom ? o.noseFrom.x : x, fy = o.noseFrom ? o.noseFrom.y : hd.y;
    const k = clamp(nk);
    nose = carrot(lerp(fx, x + 6, k), lerp(fy, hd.y + 12, k) - Math.sin(k * Math.PI) * 120, lerp(60, 95, k), lerp(-30, 0, k));
  }
  const missing = nk <= 0 && o.question ? `<text x="${x + 15}" y="${hd.y + 40}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="90" fill="#7B4DE0" stroke="#fff" stroke-width="10" paint-order="stroke">?</text>` : '';
  const mouth = o.happy ? `<path d="M ${x - 40} ${hd.y + 38} Q ${x} ${hd.y + 78} ${x + 40} ${hd.y + 38}" stroke="#3A3F5C" stroke-width="10" fill="none" stroke-linecap="round"/>`
    : [-30, -15, 0, 15, 30].map((dx, i) => `<circle cx="${x + dx}" cy="${hd.y + 45 + (i === 0 || i === 4 ? -6 : 0)}" r="6" fill="#3A3F5C"/>`).join('');
  const sk = clamp(o.scarf || 0);
  const scarf = sk > 0 ? `<g opacity="${sk}"><path d="M ${x - 100} ${hd.y + 75} Q ${x} ${hd.y + 120} ${x + 100} ${hd.y + 75} L ${x + 95} ${hd.y + 110} Q ${x} ${hd.y + 150} ${x - 95} ${hd.y + 110} Z" fill="#E8457B"/>
      <path d="M ${x + 45} ${hd.y + 115} L ${x + 75} ${hd.y + 115 + 150 * sk} L ${x + 25} ${hd.y + 115 + 150 * sk} Z" fill="#D43169"/>
      <path d="M ${x - 100} ${hd.y + 92} Q ${x} ${hd.y + 135} ${x + 100} ${hd.y + 92}" stroke="#FFD54A" stroke-width="8" fill="none"/></g>` : '';
  const arms = `<path d="M ${x - 110} ${m.y - 10} L ${x - 230} ${m.y - 90} M ${x - 195} ${m.y - 67} L ${x - 225} ${m.y - 130}" stroke="#7A4E2D" stroke-width="12" stroke-linecap="round"/>
    <path d="M ${x + 110} ${m.y - 10} L ${x + 230} ${m.y - 90} M ${x + 195} ${m.y - 67} L ${x + 240} ${m.y - 80}" stroke="#7A4E2D" stroke-width="12" stroke-linecap="round"/>`;
  const hat = `<rect x="${x - 70}" y="${hd.y - 180}" width="140" height="110" rx="10" fill="#3A3F5C"/><rect x="${x - 105}" y="${hd.y - 85}" width="210" height="26" rx="13" fill="#3A3F5C"/><rect x="${x - 70}" y="${hd.y - 110}" width="140" height="22" fill="#2F7BD6"/>`;
  return `<g><ellipse cx="${x}" cy="${y + 5}" rx="200" ry="28" fill="#B9D3EE" opacity=".7"/>${arms}${ball(b)}${ball(m)}${btns}${ball(hd)}
    <circle cx="${x - 32}" cy="${hd.y - 15}" r="13" fill="#3A3F5C"/><circle cx="${x + 32}" cy="${hd.y - 15}" r="13" fill="#3A3F5C"/>
    <circle cx="${x - 28}" cy="${hd.y - 19}" r="4" fill="#fff"/><circle cx="${x + 36}" cy="${hd.y - 19}" r="4" fill="#fff"/>
    <ellipse cx="${x - 58}" cy="${hd.y + 22}" rx="16" ry="10" fill="#F4A3A3" opacity=".8"/><ellipse cx="${x + 58}" cy="${hd.y + 22}" rx="16" ry="10" fill="#F4A3A3" opacity=".8"/>
    ${mouth}${scarf}${hat}${nose}${missing}</g>`;
}
// Bere: başın tepesine (cx, top) — r baş yarıçapı
function beanie(cx, hy, r, color, band) {
  return `<path d="M ${cx - r * 1.05} ${hy - r * 0.25} Q ${cx - r * 1.05} ${hy - r * 1.35} ${cx} ${hy - r * 1.35} Q ${cx + r * 1.05} ${hy - r * 1.35} ${cx + r * 1.05} ${hy - r * 0.25} Z" fill="${color}"/>
    <rect x="${cx - r * 1.12}" y="${hy - r * 0.48}" width="${r * 2.24}" height="${r * 0.36}" rx="${r * 0.18}" fill="${band}"/>
    <circle cx="${cx}" cy="${hy - r * 1.4}" r="${r * 0.24}" fill="#fff"/>`;
}
function scarfNeck(cx, y, w, color) {
  return `<path d="M ${cx - w / 2} ${y} Q ${cx} ${y + 26} ${cx + w / 2} ${y} L ${cx + w / 2} ${y + 30} Q ${cx} ${y + 56} ${cx - w / 2} ${y + 30} Z" fill="${color}"/>
    <path d="M ${cx + w * 0.2} ${y + 34} l 12 70 l -36 0 Z" fill="${color}"/>`;
}
function sparkle(x, y, s, color = '#FFF4A3') {
  return `<path d="M ${x} ${y - s} Q ${x + s * 0.18} ${y - s * 0.18} ${x + s} ${y} Q ${x + s * 0.18} ${y + s * 0.18} ${x} ${y + s} Q ${x - s * 0.18} ${y + s * 0.18} ${x - s} ${y} Q ${x - s * 0.18} ${y - s * 0.18} ${x} ${y - s} Z" fill="${color}"/>`;
}
function confetti(w, h, t, t0, n = 60) {
  if (t < t0) return '';
  const cols = ['#E8457B', '#2FB86B', '#3A8EEB', '#F28C28', '#9B5DE5', '#F2B321'];
  let s = '';
  for (let i = 0; i < n; i++) {
    const dt = t - t0, x = w / 2 + (rnd(i) - 0.5) * w * 1.1 * Math.min(1, dt * 2.5), y = h * 0.35 - 500 * Math.min(1, dt * 3) * rnd(i + 2) + 900 * dt * dt * (0.5 + rnd(i + 4));
    s += `<rect x="${x}" y="${y}" width="16" height="26" rx="4" fill="${cols[i % 6]}" transform="rotate(${dt * 400 * (rnd(i + 8) - 0.5)} ${x} ${y})"/>`;
  }
  return s;
}

// ---------- Genel arka planlar (w x h, zemin çizgisi gy) ----------
function cloud(x, y, s) { return `<g transform="translate(${x},${y}) scale(${s})" fill="#fff"><circle r="50"/><circle cx="55" cy="10" r="40"/><circle cx="-55" cy="12" r="38"/><rect x="-90" y="10" width="180" height="40" rx="20"/></g>`; }
function bgPark(w, h, t = 0) {
  const gy = h * 0.72;
  return `<defs><linearGradient id="skyP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6EC6FF"/><stop offset="1" stop-color="#D6F0FF"/></linearGradient></defs>
  <rect width="${w}" height="${h}" fill="url(#skyP)"/><circle cx="${w * 0.85}" cy="${h * 0.16}" r="${h * 0.08}" fill="#FFE27A"/>
  ${cloud(w * 0.2 + (t * 8) % 200, h * 0.15, h / 1080)}${cloud(w * 0.62 - (t * 5) % 150, h * 0.1, 0.8 * h / 1080)}
  <path d="M 0 ${gy - 60} Q ${w * 0.3} ${gy - 160} ${w * 0.6} ${gy - 60} T ${w} ${gy - 80} L ${w} ${h} L 0 ${h} Z" fill="#8FD46B"/>
  <rect y="${gy}" width="${w}" height="${h - gy}" fill="#6DC24B"/>
  ${[0.07, 0.93].map(x => `<g transform="translate(${w * x},${gy})"><rect x="-18" y="-160" width="36" height="160" fill="#8A5A3B"/><circle cy="-210" r="95" fill="#3FAE5A"/><circle cx="-60" cy="-170" r="60" fill="#3FAE5A"/><circle cx="60" cy="-170" r="60" fill="#3FAE5A"/></g>`).join('')}
  ${[0.25, 0.4, 0.6, 0.75].map((x, i) => `<g transform="translate(${w * x},${gy + 40 + (i % 2) * 30})"><circle r="10" fill="${['#FF7AA2', '#FFD54A', '#fff', '#B388FF'][i]}"/><circle r="4" fill="#F28C28"/></g>`).join('')}`;
}
function bgHome(w, h) {
  const fy = h * 0.74;
  return `<rect width="${w}" height="${fy}" fill="#FFE9C7"/>${Array.from({ length: Math.ceil(w / 80) }, (_, i) => `<rect x="${i * 80}" width="40" height="${fy}" fill="#FFE0B2" opacity=".55"/>`).join('')}
  <rect y="${fy}" width="${w}" height="${h - fy}" fill="#C98B5B"/>${Array.from({ length: Math.ceil(w / 160) }, (_, i) => `<line x1="${i * 160}" y1="${fy}" x2="${i * 160 - 60}" y2="${h}" stroke="#B07447" stroke-width="4"/>`).join('')}
  <g transform="translate(${w * 0.5},${h * 0.3})"><rect x="-170" y="-130" width="340" height="250" rx="14" fill="#fff"/><rect x="-155" y="-115" width="310" height="220" fill="#A8DDFF"/><line x1="0" y1="-115" x2="0" y2="105" stroke="#fff" stroke-width="12"/><line x1="-155" y1="-5" x2="155" y2="-5" stroke="#fff" stroke-width="12"/>
  <path d="M -200 -150 Q -170 40 -210 130 L -150 130 Q -120 0 -150 -150 Z" fill="#E8457B"/><path d="M 200 -150 Q 170 40 210 130 L 150 130 Q 120 0 150 -150 Z" fill="#E8457B"/></g>
  <g transform="translate(${w * 0.12},${h * 0.36})"><rect x="-70" y="-60" width="140" height="110" rx="8" fill="#fff" stroke="#F28C28" stroke-width="10"/><circle cx="-20" cy="-10" r="25" fill="#FFD54A"/><path d="M -60 40 L -10 0 L 20 25 L 40 10 L 60 40 Z" fill="#6DC24B"/></g>
  <rect x="${w * 0.8}" y="${fy - 260}" width="${w * 0.15}" height="260" rx="10" fill="#9B5DE5"/>${[0, 1, 2].map(i => `<rect x="${w * 0.8 + 15}" y="${fy - 240 + i * 80}" width="${w * 0.15 - 30}" height="60" rx="6" fill="#B388FF"/>`).join('')}`;
}
function bgRoad(w, h, t = 0) {
  const gy = h * 0.7;
  const bld = [[0.05, 300, '#FF8A80'], [0.17, 380, '#82B1FF'], [0.29, 260, '#FFD180'], [0.71, 340, '#B9F6CA'], [0.83, 280, '#EA80FC'], [0.95, 360, '#80D8FF']];
  return `<rect width="${w}" height="${h}" fill="#BDE7FF"/>${cloud(w * 0.5, h * 0.12, 0.9 * h / 1080)}
  ${bld.map(([x, bh, c]) => `<g transform="translate(${w * x},${gy - 40})"><rect x="-100" y="${-bh}" width="200" height="${bh}" rx="10" fill="${c}"/>${Array.from({ length: Math.floor(bh / 80) }, (_, r) => [-50, 10].map(cx => `<rect x="${cx}" y="${-bh + 30 + r * 80}" width="40" height="45" rx="5" fill="#fff" opacity=".85"/>`).join('')).join('')}</g>`).join('')}
  <rect y="${gy - 40}" width="${w}" height="40" fill="#BDBDBD"/><rect y="${gy}" width="${w}" height="${h - gy}" fill="#5F6B7A"/>
  ${Array.from({ length: Math.ceil(w / 200) + 2 }, (_, i) => `<rect x="${i * 200 - (t * 120) % 200}" y="${gy + (h - gy) * 0.45}" width="110" height="16" rx="8" fill="#fff"/>`).join('')}`;
}
function bgFarm(w, h) {
  const gy = h * 0.7;
  return `<rect width="${w}" height="${h}" fill="#AEE3FF"/><circle cx="${w * 0.12}" cy="${h * 0.15}" r="${h * 0.07}" fill="#FFE27A"/>
  <path d="M 0 ${gy - 80} Q ${w * 0.5} ${gy - 220} ${w} ${gy - 80} L ${w} ${h} L 0 ${h} Z" fill="#A5D86B"/><rect y="${gy}" width="${w}" height="${h - gy}" fill="#8BC34A"/>
  <g transform="translate(${w * 0.84},${gy - 20})"><rect x="-150" y="-230" width="300" height="230" fill="#E53935"/><path d="M -175 -220 L 0 -340 L 175 -220 Z" fill="#B71C1C"/><rect x="-55" y="-130" width="110" height="130" fill="#fff"/><path d="M -55 -130 L 55 0 M 55 -130 L -55 0" stroke="#E53935" stroke-width="10"/></g>
  ${Array.from({ length: 8 }, (_, i) => `<rect x="${w * 0.02 + i * 70}" y="${gy - 70}" width="14" height="90" fill="#FFF3E0"/>`).join('')}<rect x="${w * 0.02}" y="${gy - 55}" width="520" height="12" fill="#FFF3E0"/><rect x="${w * 0.02}" y="${gy - 20}" width="520" height="12" fill="#FFF3E0"/>`;
}
function bgNight(w, h, t = 0) {
  let st = '';
  for (let i = 0; i < 60; i++) st += `<circle cx="${rnd(i) * w}" cy="${rnd(i + 50) * h * 0.65}" r="${2 + rnd(i + 9) * 4}" fill="#FFF8D6" opacity="${0.5 + 0.5 * Math.abs(Math.sin(t * 1.5 + i))}"/>`;
  return `<defs><linearGradient id="nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1F5E"/><stop offset="1" stop-color="#4A3F8C"/></linearGradient></defs>
  <rect width="${w}" height="${h}" fill="url(#nt)"/>${st}<circle cx="${w * 0.8}" cy="${h * 0.2}" r="${h * 0.09}" fill="#FFF3C4"/><circle cx="${w * 0.8 + h * 0.04}" cy="${h * 0.18}" r="${h * 0.085}" fill="#2A2C6E"/>
  <path d="M 0 ${h * 0.75} Q ${w * 0.5} ${h * 0.62} ${w} ${h * 0.75} L ${w} ${h} L 0 ${h} Z" fill="#2E2A66"/>`;
}
// Uzay: yıldızlı gökyüzü, ay yok, uzakta minik renkli yıldızlar; altta alçak koyu tepe (köşedeki anlatıcı için zemin)
function bgSpace(w, h, t = 0) {
  let st = '';
  for (let i = 0; i < 110; i++) st += `<circle cx="${rnd(i) * w}" cy="${rnd(i + 50) * h * 0.85}" r="${1.5 + rnd(i + 9) * 4}" fill="${i % 9 === 0 ? '#9FE4FF' : i % 11 === 0 ? '#FFC2D9' : '#FFF8D6'}" opacity="${0.45 + 0.55 * Math.abs(Math.sin(t * 1.5 + i))}"/>`;
  return `<defs><radialGradient id="spc" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#2B2477"/><stop offset="1" stop-color="#120F3A"/></radialGradient></defs>
  <rect width="${w}" height="${h}" fill="url(#spc)"/><ellipse cx="${w * 0.3}" cy="${h * 0.35}" rx="${w * 0.25}" ry="${h * 0.12}" fill="#6B4FC8" opacity=".12"/>${st}
  <path d="M 0 ${h * 0.82} Q ${w * 0.5} ${h * 0.74} ${w} ${h * 0.82} L ${w} ${h} L 0 ${h} Z" fill="#231E5C"/>`;
}
function bgSea(w, h, t = 0) {
  const sy = h * 0.5, by = h * 0.72;
  return `<rect width="${w}" height="${sy}" fill="#8FD8FF"/>${cloud(w * 0.3, h * 0.13, h / 1080)}<circle cx="${w * 0.85}" cy="${h * 0.14}" r="${h * 0.07}" fill="#FFE27A"/>
  <rect y="${sy}" width="${w}" height="${by - sy}" fill="#2BA8E0"/>${Array.from({ length: 12 }, (_, i) => `<path d="M ${i * w / 10 - (t * 30) % (w / 10)} ${sy + 40 + (i % 3) * 50} q 25 -14 50 0 q 25 14 50 0" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>`).join('')}
  <path d="M 0 ${by} Q ${w * 0.5} ${by - 40} ${w} ${by} L ${w} ${h} L 0 ${h} Z" fill="#FFE0A3"/>`;
}
function background(name, w, h, t = 0, sunburstFn) {
  const b3 = require('./arka.js').sahne(name, w, h, t);  // 3B sahne + desenli gökyüzü (yoksa eski vektör çizim)
  if (b3) return b3 + (String(name).startsWith('winter') ? snowfall(w, h, t, 50, 1) : '');
  switch (name) {
    case 'winter': return winterBg(w, h, h * 0.81) + snowfall(w, h, t, 50, 1);
    case 'park': return bgPark(w, h, t);
    case 'home': return bgHome(w, h);
    case 'road': return bgRoad(w, h, t);
    case 'farm': return bgFarm(w, h);
    case 'night': return bgNight(w, h, t);
    case 'space': return bgSpace(w, h, t);
    case 'sea': return bgSea(w, h, t);
    default: return sunburstFn(w, h, w / 2, h * 0.45);
  }
}

// ---------- Konsepte göre başlıklar (kapak ve sahneler için) ----------
// cx, hy: başın merkezi; r: baş yarıçapı
function headwear(type, cx, hy, r) {
  switch (type) {
    case 'winter': return beanie(cx, hy, r * 1.08, '#E8457B', '#FFD54A');
    case 'farmer': return `<ellipse cx="${cx}" cy="${hy - r * 0.62}" rx="${r * 1.55}" ry="${r * 0.32}" fill="#E9C46A" stroke="#C9A227" stroke-width="${r * 0.05}"/>
      <path d="M ${cx - r * 0.8} ${hy - r * 0.65} Q ${cx - r * 0.75} ${hy - r * 1.35} ${cx} ${hy - r * 1.38} Q ${cx + r * 0.75} ${hy - r * 1.35} ${cx + r * 0.8} ${hy - r * 0.65} Z" fill="#F4D58D" stroke="#C9A227" stroke-width="${r * 0.05}"/>
      <rect x="${cx - r * 0.8}" y="${hy - r * 0.85}" width="${r * 1.6}" height="${r * 0.18}" fill="#E8457B"/>`;
    case 'firefighter': return `<path d="M ${cx - r * 1.05} ${hy - r * 0.45} Q ${cx - r * 1.0} ${hy - r * 1.45} ${cx} ${hy - r * 1.45} Q ${cx + r * 1.0} ${hy - r * 1.45} ${cx + r * 1.05} ${hy - r * 0.45} Z" fill="#E53935"/>
      <ellipse cx="${cx}" cy="${hy - r * 0.45}" rx="${r * 1.35}" ry="${r * 0.2}" fill="#C62828"/>
      <path d="M ${cx - r * 0.3} ${hy - r * 1.15} h ${r * 0.6} v ${r * 0.5} h ${-r * 0.6} Z" fill="#FFD54A"/>`;
    case 'chef': return `<rect x="${cx - r * 0.75}" y="${hy - r * 1.05}" width="${r * 1.5}" height="${r * 0.42}" rx="${r * 0.08}" fill="#fff" stroke="#DDE1EA" stroke-width="${r * 0.04}"/>
      ${[-0.55, 0, 0.55].map(dx => `<circle cx="${cx + dx * r}" cy="${hy - r * 1.35}" r="${r * 0.45}" fill="#fff" stroke="#DDE1EA" stroke-width="${r * 0.04}"/>`).join('')}`;
    case 'sleep': return `<path d="M ${cx - r * 1.0} ${hy - r * 0.45} Q ${cx - r * 0.6} ${hy - r * 1.5} ${cx + r * 0.3} ${hy - r * 1.35} Q ${cx + r * 1.1} ${hy - r * 1.2} ${cx + r * 1.5} ${hy - r * 0.6} L ${cx + r * 1.0} ${hy - r * 0.45} Z" fill="#7E8CE0"/>
      <circle cx="${cx + r * 1.55}" cy="${hy - r * 0.55}" r="${r * 0.2}" fill="#FFE27A"/>
      <rect x="${cx - r * 1.05}" y="${hy - r * 0.6}" width="${r * 2.1}" height="${r * 0.25}" rx="${r * 0.12}" fill="#B6C0F5"/>`;
    case 'builder': return `<path d="M ${cx - r * 1.0} ${hy - r * 0.5} Q ${cx - r * 0.95} ${hy - r * 1.4} ${cx} ${hy - r * 1.42} Q ${cx + r * 0.95} ${hy - r * 1.4} ${cx + r * 1.0} ${hy - r * 0.5} Z" fill="#FFC107"/>
      <rect x="${cx - r * 1.2}" y="${hy - r * 0.58}" width="${r * 2.4}" height="${r * 0.2}" rx="${r * 0.1}" fill="#FFA000"/>
      <rect x="${cx - r * 0.12}" y="${hy - r * 1.4}" width="${r * 0.24}" height="${r * 0.85}" fill="#FFA000"/>`;
    case 'party': return `<path d="M ${cx - r * 0.55} ${hy - r * 0.8} L ${cx + r * 0.1} ${hy - r * 2.0} L ${cx + r * 0.6} ${hy - r * 0.8} Z" fill="#9B5DE5"/>
      <path d="M ${cx - r * 0.42} ${hy - r * 1.05} L ${cx + r * 0.5} ${hy - r * 1.05} M ${cx - r * 0.25} ${hy - r * 1.4} L ${cx + r * 0.38} ${hy - r * 1.4}" stroke="#FFD54A" stroke-width="${r * 0.1}"/>
      <circle cx="${cx + r * 0.1}" cy="${hy - r * 2.05}" r="${r * 0.17}" fill="#E8457B"/>`;
    default: return '';
  }
}

if (typeof module !== 'undefined') module.exports = { headwear, background, cloud, winterBg, snowfall, rainfall, snowman, carrot, bigCarrot, banana, apple, beanie, scarfNeck, sparkle, confetti, pop, clamp, lerp, rnd };
