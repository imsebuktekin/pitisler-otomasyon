// Eski Pitişler kapaklarının yazı stili: her harf ayrı renk, kalın beyaz iç çizgi, koyu mor dış çizgi, sağ alta sert gölge
const COLORS = ['#F2558C', '#3AA0F0', '#5BC96A', '#A87BEA', '#F5A33A', '#2EC4B6'];
const DARK = '#2D1B69';
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rainbow = (txt, o = 0) => [...txt].map((ch, i) => `<tspan fill="${COLORS[(i + o) % COLORS.length]}">${esc(ch)}</tspan>`).join('');
// title: büyük renkli başlık (x, y = taban çizgisi; anchor: middle/start)
function title(x, y, txt, size, o = 0, anchor = 'middle') {
  const base = `text-anchor="${anchor}" font-family="Pitis" font-weight="700" font-size="${size}" stroke-linejoin="round" paint-order="stroke" letter-spacing="${size * 0.01}"`;
  const plain = esc(txt);
  return `<text x="${x + size * 0.05}" y="${y + size * 0.075}" ${base} fill="${DARK}" stroke="${DARK}" stroke-width="${size * 0.3}">${plain}</text>`
    + `<text x="${x}" y="${y}" ${base} fill="${DARK}" stroke="${DARK}" stroke-width="${size * 0.3}">${plain}</text>`
    + `<text x="${x}" y="${y}" ${base} stroke="#FFFFFF" stroke-width="${size * 0.15}">${rainbow(txt, o)}</text>`;
}
module.exports = { COLORS, DARK, esc, rainbow, title };
