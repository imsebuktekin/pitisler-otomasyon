// Ortak yazı tipi tanımı: assets/fonts/fonts.json -> @font-face CSS (doğru unicode-range ile)
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, '..', 'assets', 'fonts');
const CFG = JSON.parse(fs.readFileSync(path.join(DIR, 'fonts.json'), 'utf8'));
function fontCSS() {
  return CFG.faces.map(f => `@font-face{font-family:${CFG.family};font-weight:${f.css_weight};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(DIR, f.file)).toString('base64')}) format('woff2');unicode-range:${f.range}}`).join('\n');
}
// Tüm Türkçe harflerin yüklenmesini garanti eden gizli örnek metin
const PRELOAD = `<span style="font-family:${CFG.family};font-weight:600;position:absolute;opacity:0">ğüşıöçĞÜŞİÖÇ abc</span><span style="font-family:${CFG.family};font-weight:700;position:absolute;opacity:0">ğüşıöçĞÜŞİÖÇ abc</span>`;
module.exports = { fontCSS, PRELOAD, FAMILY: CFG.family };
