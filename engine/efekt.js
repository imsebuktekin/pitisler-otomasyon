// Hareket efektleri (saf fonksiyon: zaman → SVG). Hepsi kendi yazımımızdır; ilkeler: yaylı yerleşme, kademeli giriş, hızla çıkıp yavaşlayan
// parçacık, tek seferlik vurgu. Kural: efekt bir OLAYI vurgular (geldi, sevindi, bildi); sürekli yanıp sönmez, yüzü kapatmaz.
const TAU = Math.PI * 2, rnd = i => { const x = Math.sin(i * 91.7 + 13.3) * 43758.5453; return x - Math.floor(x); };
const RENK = ['#FFD54A', '#FF7FB0', '#6FD3F7', '#8BE28B', '#C39BFF', '#FFFFFF'];
// Yay: t saniye sonra 0→1 (hafif taşar, bir kez oturur). sert (stiffness), sonum (damping)
function yay(t, sert = 210, sonum = 17) {
  if (t <= 0) return 0; const w0 = Math.sqrt(sert), z = sonum / (2 * w0); if (z >= 1) return 1 - Math.exp(-w0 * t) * (1 + w0 * t);
  const wd = w0 * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + z * w0 / wd * Math.sin(wd * t));
}
const yildiz = (x, y, r, renk, o = 1, don = 0) => `<path transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${don.toFixed(0)}) scale(${(r / 9).toFixed(3)})" d="M0 -9 Q1.5 -1.5 9 0 Q1.5 1.5 0 9 Q-1.5 1.5 -9 0 Q-1.5 -1.5 0 -9Z" fill="${renk}" stroke="#E59A1F" stroke-width="${renk === '#FFD54A' ? .7 : 0}" opacity="${o.toFixed(2)}"/>`;
// Patlama: dt saniye önce (0-0.8 sn) — halka + yıldız ve noktalar dışa fırlar, yavaşlar, düşerek söner
function patlama(dt, R, n = 10, tohum = 1) {
  const T = .8; if (dt < 0 || dt > T) return ''; const k = dt / T, c = 1 - (1 - k) ** 3, son = k < .55 ? 1 : 1 - (k - .55) / .45;
  let s = k < .6 ? `<circle r="${(R * (.45 + .75 * c)).toFixed(1)}" fill="none" stroke="#fff" stroke-width="${(R * .10 * (1 - k / .6)).toFixed(1)}" opacity="${(.8 * (1 - k / .6)).toFixed(2)}"/>` : '';
  for (let i = 0; i < n; i++) {
    const a = i / n * TAU + rnd(i + tohum) * .5, d = R * (.55 + (.65 + .35 * rnd(i + 7 + tohum)) * c), x = Math.cos(a) * d, y = Math.sin(a) * d * .85 + R * .35 * k * k, r = R * (.07 + .06 * rnd(i + 3)) * son;
    s += i % 2 ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(r * .75).toFixed(1)}" fill="${RENK[(i + tohum) % 5]}"/>` : yildiz(x, y, r * 2, RENK[(i / 2 + tohum) % 6 | 0], 1, dt * 160);
  }
  return s;
}
// Sevinç ışıltısı: baş çevresinde sırayla açılıp kapanan 4 yıldız (yüzün üstüne gelmez). sz: kahraman boyu
function isilti(t, sz, tohum = 0) {
  let s = ''; [[-.52, -.36, .10], [.56, -.44, .12], [-.36, -.62, .07], [.40, -.68, .075]].forEach(([x, y, r], i) => { const p = ((t * .9 + i * .27 + tohum * .13) % 1.35); if (p < .6) { const o = Math.sin(p / .6 * Math.PI); s += yildiz(x * sz, y * sz - p * sz * .06, r * sz * o, i % 2 ? '#FFFFFF' : '#FFD54A', Math.min(1, o * 1.4), p * 60); } });
  return s;
}
// Yürüyüş/sürüş yolu: hızlanır, SABİT hızla gider, yavaşlar (ayak ve tekerlek kaymaz). u: hızlanma payı
function yol(k, u = .16) { k = Math.min(1, Math.max(0, k)); const v = 1 / (1 - u); return k < u ? v * k * k / (2 * u) : k > 1 - u ? 1 - v * (1 - k) ** 2 / (2 * u) : v * (k - u / 2); }
// Kamera geçişi: iki kadraj [cx, cy, genişlik] arasında gözün en rahat izlediği yol (van Wijk ve Nuij; d3-interpolate'teki zoom fikri):
// uzak hedefe giderken hafif açılır, sonra yaklaşır.
function kamera(a, b, k, ro = 1.1) {
  const [ax, ay, aw] = a, [bx, by, bw] = b, dx = bx - ax, dy = by - ay, d2 = dx * dx + dy * dy;
  if (d2 < 1) return [ax + dx * k, ay + dy * k, aw * Math.exp(Math.log(bw / aw) * k)];
  const d1 = Math.sqrt(d2), r2 = ro * ro, r4 = r2 * r2, b0 = (bw * bw - aw * aw + r4 * d2) / (2 * aw * r2 * d1), b1 = (bw * bw - aw * aw - r4 * d2) / (2 * bw * r2 * d1);
  const r0 = Math.log(Math.sqrt(b0 * b0 + 1) - b0), r1 = Math.log(Math.sqrt(b1 * b1 + 1) - b1), L = (r1 - r0) / ro, s = k * L, c0 = Math.cosh(r0), u = aw / (r2 * d1) * (c0 * Math.tanh(ro * s + r0) - Math.sinh(r0));
  return [ax + u * dx, ay + u * dy, aw * c0 / Math.cosh(ro * s + r0)];
}
// Çakışma gevşetme (d3-force collide fikri): kutular [x, y, w, h]; üst üste binenler dikeyde ayrılır, öncekinin yeri korunur
function ayir(kutu, dolu, bos = 12) { let [x, y, w, h] = kutu; for (let i = 0; i < 6; i++) { const c = dolu.find(q => Math.abs(q[0] - x) < (q[2] + w) / 2 && Math.abs(q[1] - y) < (q[3] + h) / 2 + bos); if (!c) break; y = c[1] - (c[3] + h) / 2 - bos - 1; } return y; }
module.exports = { yol, kamera, ayir, yay, patlama, isilti, yildiz };
