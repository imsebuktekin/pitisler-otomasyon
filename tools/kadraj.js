// EV İÇİ KADRAJ ÖLÇÜMÜ (kullanıcı, 2026-12-31: "zemin ve karakterlerin ayakları görünmüyor, belden yukarısını çekmiş, kamera havada gibi"): node tools/kadraj.js <timeline.json>
// home/mutfak sahnelerinde, yakın plan replikler dışında, ayakları ya da başı kadrajdan taşan karelerin payını yazar. %10'u geçerse tools/denetci.py HATA verir, video yüklenmez.
const Y = require('../engine/yonetmen.js'), fs = require('fs'), TL = JSON.parse(fs.readFileSync(process.argv[2])), W = TL.mode === 'short' ? 1080 : 1920, H = TL.mode === 'short' ? 1920 : 1080, R = [];
for (const x of Y.hazirla(TL, W, H) || []) {
  if (!/^(home|mutfak)/.test(x.seg.scene.bg || '')) continue; let n = 0, ayak = 0, bas = 0;
  x.kam.forEach((K, f) => { const t = x.T0 + f / Y.FPS, l = x.seg.lines.find(l => t >= l.start && t <= l.end); if (l && l.cam === 'yakin') return;
    const V = x.oy.S.map((s, i) => [s[f], x.oy.O[i]]).filter(([q, o]) => q.k > .35 && (o.tur === 'hayvan' || /^(anne|baba|ada|uras)3/.test(o.k))).map(([q]) => [Y.izdus(K, [q.wx, q.ust ? q.wy : 0, q.wz + .25], W), Y.izdus(K, [q.wx, q.wy + q.boy, q.wz], W)]).filter(([a]) => a[0] > 0 && a[0] < W);
    if (!V.length) return; n++; if (V.some(([a]) => a[1] / H > .5)) ayak++; if (V.some(([, b]) => b[1] / H < -.5)) bas++; });
  if (n > 25) R.push({ bas_sn: +x.T0.toFixed(1), bg: x.seg.scene.bg, ayak: +(ayak / n).toFixed(3), bas: +(bas / n).toFixed(3) }); }
console.log(JSON.stringify(R));
