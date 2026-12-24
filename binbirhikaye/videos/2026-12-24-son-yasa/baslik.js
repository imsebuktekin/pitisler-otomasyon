// Başlık yazısını saydam PNG olarak üretir (build/baslik.png)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const f = 'file://' + path.resolve(__dirname, '../../assets/fonts');
  const face = (a, r) => `@font-face{font-family:Cinzel;src:url(${f}/cinzel-${a}-600-normal.woff2);unicode-range:${r}}`;
  const html = `<style>${face('latin', 'U+0000-00FF')}${face('latin-ext', 'U+0100-02FF')}
  body{margin:0;width:1920px;height:1080px;position:relative;font-family:Cinzel;color:#f3e6c8;text-shadow:0 0 34px #000a,0 0 60px #e8a24a55}
  div{position:absolute;text-align:center;white-space:nowrap}
  .b{font-size:190px;letter-spacing:.08em;top:235px;width:800px}</style>
  <div class=b style="left:75px">SON</div><div class=b style="left:1045px">YASA</div>
  <div style="left:0;width:1920px;top:800px;font-size:46px;letter-spacing:.3em">KURALLARIN OLMADIĞI DÜNYA</div>`;
  require('fs').writeFileSync(__dirname + '/build/baslik.html', html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + __dirname + '/build/baslik.html'); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: __dirname + '/build/baslik.png', omitBackground: true }); await b.close();
})();
