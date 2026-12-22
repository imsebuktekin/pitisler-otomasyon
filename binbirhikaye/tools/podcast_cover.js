// Binbir Hikaye podcast (Spotify) kare kapağı: küçük boyutta okunur olacak şekilde iri yazı.
// Kullanım: node binbirhikaye/tools/podcast_cover.js spec.json cikti.jpg
// spec: {"bg":"img.png","size":3000,"brand":"BİNBİR HİKAYE","big":"NUSAYBİN<br>CİNLERİ","sub":"Efsaneler · Tarih · Gizem","show":false,"focus":"50% 50%"}
//   show:true  -> podcast ana kapağı (marka adı büyük başlık olur)
//   show:false -> bölüm kapağı (üstte küçük marka şeridi, altta büyük bölüm adı)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const FONTS = path.resolve(__dirname, '../assets/fonts');
const font = (f) => 'data:font/woff2;base64,' + fs.readFileSync(path.join(FONTS, f)).toString('base64');

(async () => {
  const [, , specFile, out] = process.argv;
  const s = JSON.parse(fs.readFileSync(specFile, 'utf8'));
  const base = path.dirname(path.resolve(specFile));
  const bg = 'data:image/png;base64,' + fs.readFileSync(path.resolve(base, s.bg)).toString('base64');
  const S = s.size || 3000, u = S / 1000;
  const lines = (s.big.match(/<br>/g) || []).length + 1;
  const longest = Math.max(...s.big.split('<br>').map((l) => l.replace(/<[^>]+>/g, '').length));
  // Başlık genişliğe sığsın: en uzun satıra göre font boyutu (Montserrat 900 ≈ 0.78em/harf)
  const bigSize = Math.min(s.show ? 190 : 165, 900 / (longest * 0.74));
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>
  @font-face{font-family:M;font-weight:900;src:url(${font('montserrat-latin-900-normal.woff2')}) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
  @font-face{font-family:M;font-weight:900;src:url(${font('montserrat-latin-ext-900-normal.woff2')}) format('woff2');unicode-range:U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
  html,body{margin:0;width:${S}px;height:${S}px;overflow:hidden;font-family:M,sans-serif;font-weight:900;background:#05081a}
  .bg{position:absolute;inset:0;background:url(${bg}) ${s.focus || '50% 50%'}/cover}
  .shade{position:absolute;inset:0;background:linear-gradient(180deg,#05081ad0 0%,#05081a40 22%,#05081a00 40%,#05081a00 52%,#05081acc 72%,#05081af5 100%)}
  .frame{position:absolute;inset:${22 * u}px;border:${5 * u}px solid #f2c05799;border-radius:${10 * u}px}
  .brand{position:absolute;top:${55 * u}px;left:0;right:0;text-align:center}
  .brand span{display:inline-block;background:#b3262d;color:#fff;font-size:${50 * u}px;padding:${10 * u}px ${30 * u}px;letter-spacing:${6 * u}px;box-shadow:0 ${6 * u}px ${20 * u}px #000a}
  .bot{position:absolute;left:${50 * u}px;right:${50 * u}px;bottom:${70 * u}px;text-align:center}
  .big{color:#f2c057;font-size:${bigSize * u}px;line-height:.98;letter-spacing:${-2 * u}px;text-shadow:0 0 ${30 * u}px #d9a44188,0 ${7 * u}px 0 #5a3a0c,0 ${12 * u}px ${30 * u}px #000}
  .sub{color:#fff;font-size:${56 * u}px;margin-top:${26 * u}px;letter-spacing:${3 * u}px;text-shadow:0 ${4 * u}px ${14 * u}px #000,0 0 ${4 * u}px #000}
  </style></head><body><div class="bg"></div><div class="shade"></div><div class="frame"></div>
  ${s.show ? '' : `<div class="brand"><span>${s.brand || 'BİNBİR HİKAYE'}</span></div>`}
  <div class="bot"><div class="big">${s.big}</div>${s.sub ? `<div class="sub">${s.sub}</div>` : ''}</div></body></html>`;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: S, height: S } });
  await p.setContent(html);
  await p.waitForTimeout(400);
  await p.screenshot({ path: out, type: 'jpeg', quality: 90 });
  await b.close();
  console.log('podcast kapak:', out, `(${lines} satır, başlık ${Math.round(bigSize)})`);
})();
