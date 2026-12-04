// Binbir Hikaye kapağı: zemin görseli + kanal renklerinde başlık (çivit, altın, kehribar).
// Kullanım: node binbirhikaye/tools/thumb.js kapak.json cikti.jpg
// kapak.json: {"bg": "img/kapak_zemin.png", "w":1280, "h":720, "tag": "VATİKAN?", "big": "ADI GEÇİYOR!", "sub": "ANKARA'DAKİ GİZEMLİ İNCİL", "align": "left"}
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

const FONTS = path.resolve(__dirname, '../assets/fonts');
const font = (f) => 'data:font/woff2;base64,' + fs.readFileSync(path.join(FONTS, f)).toString('base64');

(async () => {
  const [, , specFile, out] = process.argv;
  const s = JSON.parse(fs.readFileSync(specFile, 'utf8'));
  const base = path.dirname(path.resolve(specFile));
  const bg = 'data:image/png;base64,' + fs.readFileSync(path.resolve(base, s.bg)).toString('base64');
  const W = s.w || 1280, H = s.h || 720, V = H > W;
  const u = W / 1280;
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>
  @font-face{font-family:M;font-weight:900;src:url(${font('montserrat-latin-900-normal.woff2')}) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
  @font-face{font-family:M;font-weight:900;src:url(${font('montserrat-latin-ext-900-normal.woff2')}) format('woff2');unicode-range:U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
  html,body{margin:0;width:${W}px;height:${H}px;overflow:hidden;font-family:M,sans-serif;font-weight:900}
  .bg{position:absolute;inset:0;background:url(${bg}) center/cover}
  .shade{position:absolute;inset:0;background:${V ? 'linear-gradient(180deg,#05081acc 0%,#05081a33 40%,#05081a00 60%,#05081add 100%)' : 'linear-gradient(90deg,#05081af0 0%,#05081ab0 38%,#05081a00 62%)'}}
  .box{position:absolute;${V ? `left:${50 * u}px;right:${50 * u}px;top:${150 * u}px;text-align:center` : `left:${54 * u}px;top:${70 * u}px;width:${640 * u}px`}}
  .tag{display:inline-block;background:#b3262d;color:#fff;font-size:${(V ? 58 : 44) * u}px;padding:${8 * u}px ${22 * u}px;transform:rotate(-3deg);box-shadow:0 ${6 * u}px ${20 * u}px #000a;letter-spacing:${2 * u}px}
  .big{color:#f2c057;font-size:${(V ? 150 : 128) * u}px;line-height:.95;margin-top:${22 * u}px;text-shadow:0 0 ${30 * u}px #d9a44188,0 ${6 * u}px 0 #5a3a0c,0 ${10 * u}px ${30 * u}px #000;letter-spacing:${-2 * u}px}
  .sub{color:#fff;font-size:${(V ? 64 : 50) * u}px;line-height:1.05;margin-top:${24 * u}px;text-shadow:0 ${4 * u}px ${14 * u}px #000,0 0 ${4 * u}px #000}
  .sub b{color:#f2c057}
  </style></head><body><div class="bg"></div><div class="shade"></div>
  <div class="box">${s.tag ? `<div class="tag">${s.tag}</div>` : ''}<div class="big">${s.big}</div><div class="sub">${s.sub}</div></div></body></html>`;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html);
  await p.waitForTimeout(300);
  await p.screenshot({ path: out, type: 'jpeg', quality: 92 });
  await b.close();
  console.log('kapak:', out);
})();
