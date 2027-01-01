// KADRAJ ÖLÇÜMÜ (kullanıcı, 2026-12-31 ve 2027-01-01: "zemin ve karakterlerin ayakları görünmüyor, belden yukarısını çekmiş, kamera havada gibi"): node tools/kadraj.js <timeline.json>
// Bütün film sahnelerinde (ev içi ve dışarı), yakın plan replikler dışında, ayakları, başı ya da gövdesi (yanlardan) kadrajdan taşan karelerin payını yazar. ayak %10'u, baş %15'i, yan %20'si geçerse tools/denetci.py HATA verir, video yüklenmez.
const Y = require('../engine/yonetmen.js'), fs = require('fs'), TL = JSON.parse(fs.readFileSync(process.argv[2])), W = TL.mode === 'short' ? 1080 : 1920, H = TL.mode === 'short' ? 1920 : 1080, R = [];
for (const x of Y.hazirla(TL, W, H) || []) {
  let n = 0, ayak = 0, bas = 0, gn = 0, yan = 0;
  x.kam.forEach((K, f) => { const t = x.T0 + f / Y.FPS, l = x.seg.lines.filter(l => t >= l.start - .4).pop(); if (l && l.cam === 'yakin') return;
    const V = x.oy.S.map((s, i) => [s[f], x.oy.O[i]]).filter(([q, o]) => q.k > .35 && (!o.a0.otur && (o.tur === 'hayvan' || /^(anne|baba|ada|uras)3/.test(o.k)))).map(([q]) => [Y.izdus(K, [q.wx, q.ust || q.uc ? q.wy : 0, q.wz + .25], W), Y.izdus(K, [q.wx, q.wy + q.boy * (q.h === 'joy' ? 1.25 : 1), q.wz], W)]).filter(([a]) => a[0] > 0 && a[0] < W);
    // yanlardan taşma: yatay videoda geniş plan repliklerinde, sahnede duran (yürüyüp girmeyen/çıkmayan) karakterin başı ya da gövdesi kenarda kesik mi
    if (W > H && l && ['genis', 'wide'].includes(l.cam)) { const D = x.oy.S.map((s, i) => [s[f], x.oy.O[i]]).filter(([q, o]) => q.k > .9 && !q.giden && !o.a0.otur && Math.abs(q.wx) < 5.4 && (o.tur === 'hayvan' || /^(anne|baba|ada|uras)3/.test(o.k))); if (D.length) { gn++; if (D.some(([q]) => { const a = Y.izdus(K, [q.wx, q.wy + q.boy * .6, q.wz], W), g = q.boy * .12 * a[2]; return a[0] - g < 0 || a[0] + g > W; })) yan++; } }
    if (!V.length) return; n++; if (V.some(([a]) => a[1] / H > .5)) ayak++; if (V.some(([, b]) => b[1] / H < -.52)) bas++; });
  if (n > 25) R.push({ bas_sn: +x.T0.toFixed(1), bg: x.seg.scene.bg, ayak: +(ayak / n).toFixed(3), bas: +(bas / n).toFixed(3), yan: gn ? +(yan / gn).toFixed(3) : 0 }); }
console.log(JSON.stringify(R));
