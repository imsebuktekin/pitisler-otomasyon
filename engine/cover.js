// "Tek karakter + tek kelime" kapak düzeni (kullanıcının örneği: Defne ile Tav Tav "Ellerim Tombik Tombik", 24M).
// Ortada boydan tek karakter kameraya el sallar, üstte beyaz kalın tek kelime, tek sıcak renk arka plan + küçük kalp/yıldız deseni.
// Kullanım: Shorts'ta EP["short"]["cover"] = dict(who="ada", word="KAZAR!", color="#F7941D", pattern="heart")
//           uzun videoda EP["thumbnail"]["style"] = "tek" (+ word, who, color, pattern alanları)
const C = require('./characters.js');
const VEH = require('./vehicles.js');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const heart = (x, y, r, c) => `<path transform="translate(${x},${y}) scale(${r / 10})" d="M 0 4 C -12 -6 -6 -14 0 -7 C 6 -14 12 -6 0 4 Z" fill="${c}"/>`;
const star = (x, y, r, c) => `<path transform="translate(${x},${y}) scale(${r / 10})" d="M 0 -10 L 3 -3 L 10 -3 L 4 2 L 6 10 L 0 5 L -6 10 L -4 2 L -10 -3 L -3 -3 Z" fill="${c}"/>`;
const rnd = i => { const x = Math.sin(i * 12.9898) * 43758.5453; return x - Math.floor(x); };
const PAT = { '#F7941D': '#F0609E', '#EC5C9A': '#FFD1E6', '#2EC4B6': '#FFFFFF', '#3AA0F0': '#FFE27A', '#8E5CE6': '#FFD1F0' };

// W, H: tuval; c: {who, word, color, pattern, hero}; t: zaman (hafif hareket için)
function cover(W, H, c, t = 0) {
  const col = c.color || '#F7941D', pc = PAT[col] || '#FFFFFF', vert = H > W;
  let s = `<rect width="${W}" height="${H}" fill="${col}"/>`;
  // yumuşak tepeler/bulutlar
  s += `<ellipse cx="${W * 0.2}" cy="${H * 0.98}" rx="${W * 0.6}" ry="${H * 0.18}" fill="#fff" opacity=".22"/><ellipse cx="${W * 0.85}" cy="${H * 1.02}" rx="${W * 0.55}" ry="${H * 0.2}" fill="#fff" opacity=".28"/>`;
  for (let i = 0; i < (vert ? 34 : 40); i++) {
    const x = rnd(i) * W, y = rnd(i + 99) * H * 0.92, r = 10 + rnd(i + 7) * 22;
    s += (c.pattern === 'star' ? star : heart)(x, y + Math.sin(t * 2 + i) * 6, r, pc);
  }
  // karakter: boydan, ortada, iki eli açık el sallıyor
  const who = c.who || 'ada', sc = vert ? 2.55 : 1.22, fy = vert ? H * 0.95 : H * 0.98;
  const wave = Math.sin(t * 6) * 12;
  s += `<g filter="url(#kontur)"><g transform="translate(${W / 2},${fy}) scale(${sc})">${C[who]({ buyuk: true, mood: c.mood === 'wow' ? 'wow' : 'happy', armL: 150 + wave, armR: 150 - wave })}</g></g>`;
  if (c.hero) s += VEH.draw(c.hero, vert ? W * 0.78 : W * 0.8, vert ? H * 0.6 : H * 0.62, vert ? 300 : 340) ||
    (require('./heroes.js').has(c.hero) ? `<g transform="translate(${vert ? W * 0.78 : W * 0.8},${vert ? H * 0.6 : H * 0.62})">${require('./heroes.js').draw(c.hero, vert ? 300 : 320, { t: 1.2, act: 'excited' })}</g>` : `<text x="${vert ? W * 0.78 : W * 0.8}" y="${(vert ? H * 0.6 : H * 0.62) + 100}" text-anchor="middle" font-family="Noto Color Emoji" font-size="${vert ? 260 : 280}">${esc(c.hero)}</text>`);
  // tek kelime: beyaz, kalın, koyu dış çizgi
  const word = (c.word || '').toLocaleUpperCase('tr'), n = [...word].length || 1;
  const fz = Math.min(vert ? 210 : 230, (W * 0.88) / (n * 0.72));
  s += `<text x="${W / 2}" y="${(vert ? H * 0.13 : H * 0.14) + fz * 0.36}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fz}"
    fill="#fff" stroke="#1E1433" stroke-width="${fz * 0.16}" stroke-linejoin="round" paint-order="stroke">${esc(word)}</text>`;
  // köşede küçük yuvarlak logo
  const lx = vert ? 130 : 110, ly = H - (vert ? 150 : 110), lr = vert ? 95 : 80;
  s += `<g transform="translate(${lx},${ly})"><circle r="${lr}" fill="#5B3FD6" stroke="#fff" stroke-width="9"/><circle r="${lr - 14}" fill="none" stroke="#E8457B" stroke-width="6"/>
    <text y="${lr * 0.16}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${lr * 0.42}" fill="#fff">Pitişler</text></g>`;
  return s;
}

if (typeof module !== 'undefined') module.exports = { cover };
