// "Tek karakter + tek kelime" kapak düzeni (kullanıcının örneği: Defne ile Tav Tav "Ellerim Tombik Tombik", 24M).
// Ortada boydan tek karakter kameraya el sallar, üstte beyaz kalın tek kelime, tek sıcak renk arka plan + küçük kalp/yıldız deseni.
// Kullanım: Shorts'ta EP["short"]["cover"] = dict(who="ada", word="KAZAR!", color="#F7941D", pattern="heart")
//           uzun videoda EP["thumbnail"]["style"] = "tek" (+ word, who, color, pattern alanları)
const C = require('./characters.js');
const VEH = require('./vehicles.js');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const ARKA = require('./arka.js'), HZ = require('./heroes.js'), EF = require('./efekt.js');
const TEMA_OF = { '#F7941D': 'gunes', '#EC5C9A': 'seker', '#2EC4B6': 'nane', '#3AA0F0': 'gok', '#8E5CE6': 'mor' };
// Beyaz 3 px dış kontur (render.js ve thumb.js sayfasında da kullanılabilsin diye burada tanımlı)
const KDEF = '<filter id="kkontur" x="-15%" y="-15%" width="130%" height="130%"><feMorphology in="SourceAlpha" operator="dilate" radius="4" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>';

// W, H: tuval; c: {who, word, color, hero, bg}; t: zaman. bg verilirse (render.js ilk sahnenin arka planını verir) 3B mekân, yoksa soyut tema.
function cover(W, H, c, t = 0) {
  const vert = H > W;
  let s = (c.bg && ARKA.sahne(c.bg, W, H, t + 2)) || ARKA.soyut(W, H, W / 2, H * .5, t, TEMA_OF[c.color] || 'gunes');
  s += `<defs>${KDEF}<radialGradient id="khale"><stop offset="0" stop-color="#FFF9D8" stop-opacity=".75"/><stop offset="1" stop-color="#FFF9D8" stop-opacity="0"/></radialGradient></defs><ellipse cx="${W / 2}" cy="${H * .55}" rx="${W * .75}" ry="${H * .38}" fill="url(#khale)"/>`;
  const who = c.who || 'ada', ucb = c.hero && HZ.has(c.hero), arac = c.hero && !ucb && VEH.has(c.hero), yan = !!c.hero;
  const sc = vert ? (yan ? 1.95 : 2.4) : 1.2, fy = vert ? H * .86 : H * .98, kx = yan ? W * (vert ? .27 : .32) : W / 2;
  const cocuk = `<g filter="url(#kkontur)"><g transform="translate(${kx},${fy - (yan && vert ? H * .06 : 0)}) scale(${(sc * ({ ada: 1.2, uras: 1.125, anne: 1.05 }[who] || 1)).toFixed(4)})">${C[who]({ buyuk: true, mood: 'happy' })}</g></g>`;
  s += cocuk;
  if (yan) {  // ana nesne büyük ve önde
    const hx = W * (vert ? .66 : .68), sz = vert ? 700 : 640, k = EF.yay(t + .25), hy = fy - sz * .45;
    s += `<g filter="url(#kkontur)"><g transform="translate(${hx},${hy}) scale(${k})">${ucb ? HZ.draw(c.hero, sz, { t: 1.2, act: 'happy' }) : arac ? VEH.draw(c.hero, 0, 0, sz * .85) : `<text y="${sz * .3}" text-anchor="middle" font-family="Noto Color Emoji" font-size="${sz * .75}">${esc(c.hero)}</text>`}</g></g>`;
  }
  // tek kelime: zeminsiz, beyaz, kabartma
  const word = (c.word || '').toLocaleUpperCase('tr'), n = [...word].length || 1, fz = Math.min(vert ? 230 : 230, (W * .86) / (n * .74)), y0 = (vert ? H * .15 : H * .14) + fz * .36;
  const tx = (dy, f, st, w) => `<text x="${W / 2}" y="${y0 + dy * fz}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fz}" fill="${f}" stroke="${st}" stroke-width="${fz * w}" stroke-linejoin="round" paint-order="stroke">${esc(word)}</text>`;
  s += `<g transform="rotate(-3 ${W / 2} ${y0})">${tx(.10, '#150B3A', '#150B3A', .24)}${tx(.05, '#150B3A', '#150B3A', .24)}${tx(0, '#2D1B69', '#2D1B69', .24)}${tx(0, '#FFD84A', '#fff', .11)}</g>`;
  // köşede küçük yuvarlak logo
  const lx = vert ? 130 : 110, ly = H - (vert ? 150 : 110), lr = vert ? 95 : 80;
  s += `<g transform="translate(${lx},${ly})"><circle r="${lr}" fill="#5B3FD6" stroke="#fff" stroke-width="9"/><circle r="${lr - 14}" fill="none" stroke="#E8457B" stroke-width="6"/>
    <text y="${lr * 0.16}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${lr * 0.42}" fill="#fff">Pitişler</text></g>`;
  return s;
}

if (typeof module !== 'undefined') module.exports = { cover };
