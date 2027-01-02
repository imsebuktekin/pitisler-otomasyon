// FİLM YÖNETMENİ: masal/olay sahnelerini (show.type "story") gerçek 3B film planına çevirir. Senaryo biçimi DEĞİŞMEZ.
// Yaptıkları: oyuncuları 3B sahneye yerleştirir, adımı gidilen yola eşitler, hareketleri kaynaştırır (snap yok), dinleyenleri konuşana çevirir;
// kamerayı replik replik yönetir (tek akan çekim: kesme yok, hareketten az önce başlar, sonra sakin yaklaşma), netliği ve ışığı seçer.
// Bölümler gökyüzünden birbirine bağlanır: sahne sonunda kamera göğe kalkar, başlık gökte açılır, kamera yeni sahneye iner.
// Çizim: motor3d/film.hpp. Kapatmak için sahnede show.film=False. Elle yönlendirme: replikte cam="genis|yakin|takip|alcak|kus", zoom=1.35.
const fs = require('fs'), path = require('path'), os = require('os'), crypto = require('crypto');
const { spawn, execFileSync, spawnSync } = require('child_process');
const SP = require('./sprites.js'), ARKA = require('./arka.js'), EF = require('./efekt.js');
const FPS = 25, PX = 175, BIRIM = 3.7 / 640;             // PX: sahnede 1 birim = 175 piksel (geniş plan)
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k, yum = k => { k = clamp(k); return k * k * k * (k * (6 * k - 15) + 10); };
const SAHNE = new Set(['park', 'farm', 'road', 'sehir', 'orman', 'winter', 'night', 'sea', 'space', 'home', 'mutfak', 'insaat']), IC = new Set(['home', 'mutfak']);
const ISIK = { deniz: 'gunduz' };
const GEZEGEN = new Set(['gunes', 'ay', 'dunya', 'mars', 'jupiter', 'saturn', 'merkur', 'venus', 'uranus', 'neptun', 'brokoli', 'domates', 'patlican', 'sebze_havuc']);   // yüzü olan, konuşan gök cisimleri
const SN = { walk: .85, run: .52, idle: 2.6, talk: 1.25, joy: 1.05, sad: 2.2, sleep: 3, drive: 1.6, dig: 2.8 };
const ADIM = { walk: 1.05, run: 1.9, drive: 2.9 };        // bir döngüde gidilen yol (ölçek 1 için)
const INSAN = new Set(['anne3', 'baba3', 'ada3', 'uras3'].flatMap(k => [k, k + '_kis', k + '_bahar'])), MERKEZ = { trompet: 1.0, davul: .62 };   // tutulan nesnenin orta yüksekliği (model birimi)
const anahtar = e => (e[0] === '@' ? e.slice(1) : SP.byEmoji(e));
const uygun = seg => { const sc = seg && seg.scene, sh = sc && sc.show; return !!(seg.type === 'scene' && sh && sh.type === 'story' && sh.film !== false && sh.camera !== false && SAHNE.has(ARKA.coz(sc.bg)[0]) && (sh.actors || []).some(a => SP.ucBe(a.e))); };

// ---------- Oyuncular: kare kare durum ----------
function oyna(seg, n, T0, W, H) {
  const dik = H > W, L = seg.lines, sh = seg.scene.show, GEN = dik ? ((sh.actors || []).some(a => a.e === '@araba_ici') ? 9.2 : 6.6) : 10, YOLLU = ['road', 'sehir'].includes(ARKA.coz(seg.scene.bg)[0]), bas = seg.start;
  const O = (sh.actors || []).map((a0, i) => {
    const b3 = SP.ucBe(a0.e), k = b3 ? anahtar(a0.e) : null, kat = k && SP.KAT3[k], tur = kat ? kat.tur : 'duz';
    const boyut = s => { const m = (s * (dik ? .92 : 1)) / PX; return kat ? m / (Math.max(kat.w, kat.h) * BIRIM) : m; };
    return { a0, i, b3, k, kat, tur, boyut, boy: s => kat ? kat.h * BIRIM * boyut(s) : boyut(s) };
  });
  const yer = (o, x, y, size) => {                        // 2B yerleşim → dünya: ayak çizgisi derinliği belirler
    const ayak = 470 + (y - .5) * 640 + size * .45; let z = clamp((ayak - 770) / 62, -4, 1.8), yy = 0;
    if (o.tur === 'esya' && !['bulut', 'ay', 'gunes', 'dunya', 'mars', 'jupiter', 'saturn', 'merkur', 'venus', 'uranus', 'neptun', 'kum', 'camur', 'camur_on'].includes(o.k)) z = Math.min(z - .9, -1.1);
    else if (ayak < 640) { yy = (690 - ayak) / PX; z = -.4; }
    if (o.tur === 'hayvan' && yy === 0) z += ((o.i % 3) - 1) * .30;   // yan yana koşanlar iç içe girmez
    if (YOLLU && o.tur === 'arac') { z = -2.75 + clamp((y - .75) * 1.5, -.5, .35); yy = .085; }   // araçlar yolda gider
    return [(x - .5) * GEN, o.a0.yuk ?? yy, o.a0.z ?? z];
  };
  // Yürüyen merdiven yolu (2027-01-02 denetçi: binenler yan panelin içinde kalıyordu). Yalnız a0.yol verilen oyuncuda: s=0 alt basamak, 1 üst basamak, <0 alt ve >1 üst sahanlık; yan = basamakta enine konum (model birimi, ±.52 kenar).
  const MD = O.find(o => o.a0.e === '@yuruyen_merdiven');
  const yolda = (s, yan) => { const a = MD.a0, z0 = a.size || 260, [mx, my, mz] = yer(MD, a.x ?? .5, a.y ?? .7, z0), k = MD.boyut(z0), c = Math.cos(-.62), n = Math.sin(-.62), px = -1.75 + 3.5 * s, py = s < 0 ? .10 : .18 + 2.25 * clamp((s - .12) / .76);
    return [mx + k * (px * c + yan * n), my + k * py, mz + k * (-px * n + yan * c)]; };
  // Üst üste duranlar (Bremen kulesi gibi): havadaki oyuncu altındakinin derinliğine alınır
  const S = O.map(() => []);
  O.forEach(o => {
    const { a0, i } = o; let sagda = a0.face ? a0.face === 'right' : !a0.flip, yon = sagda ? 1 : -1;
    let ust = 0, act = a0.act || 'idle', x = a0.x ?? .5, y = a0.y ?? .7, size = a0.size || 260, vis = !a0.hidden, t0 = -9, cik = null, mv = null, say = null;
    let yaw = o.tur === 'esya' || o.tur === 'duz' ? 0 : 1.02 * yon, dy = 0, faz = (i * .37) % 1, h = null, h2 = 'idle', f2 = 0, tc = -9, eski = null, li = -1, kay = 0, jt = -9, js = 3.4, yeni = false, kem = a0.kemer ? 1 : 0, kt = null;
    let jb = false, sonJoy = -99, yl = MD ? a0.yol : undefined, yan = a0.yan || 0, ym = null;
    for (let f = 0; f < n; f++) {
      const t = T0 + f / FPS;
      while (li + 1 < L.length && L[li + 1].start <= t) {
        li++; const l = L[li], d = l.do && (l.do[i] || l.do[String(i)]);
        if (!d) { if (ym && t >= ym.b) { yl = ym.s1; yan = ym.n1; ym = null; if (act === 'run' || act === 'walk') act = 'idle'; } if (mv && t >= mv.b) { x = mv.x1; y = mv.y1; if (mv.yk !== undefined) ust += mv.yk; mv = null; if (act === 'run' || act === 'walk') act = 'idle'; } continue; }
        if (ym) { yl = ym.s1; yan = ym.n1; ym = null; }
        if (yl !== undefined && (d.yol !== undefined || d.yan !== undefined)) { const b0 = d.bekle || 0, s1 = d.yol ?? yl; ym = { s0: yl, s1, n0: yan, n1: d.yan ?? yan, a: l.start + b0, b: l.start + b0 + (d.dur || Math.max(.6, l.end - l.start - b0)), tasi: !!d.tasi }; if (d.yol !== undefined && !d.face && Math.abs(s1 - yl) > .02) yon = s1 > yl ? 1 : -1; }
        if (mv) { x = mv.x1; y = mv.y1; if (mv.yk !== undefined) ust += mv.yk * clamp((t - mv.a) / Math.max(.3, mv.b - mv.a)); mv = null; }
        if (d.kemer !== undefined) kt = [l.start + (d.bekle || 0), kem, +d.kemer, d.kemer_sn || .9];   // emniyet kemeri: 1 takar, 0 çözer (oyuncuda otur=True gerekir)
        if (d.act) { act = d.act; jt = l.start + (d.bekle || 0); js = d.sure || 3.4; yeni = true; } if (d.size)   // bekle: hareket replikten kaç sn sonra başlar; sure: sevinç kaç sn sürer
 size = d.size; if (d.x !== undefined) x = d.x;
        if (d.face) yon = d.face === 'right' ? 1 : -1; else if (d.flip !== undefined) yon = d.flip ? -1 : 1; else if (d.to !== undefined && Math.abs(d.to - x) > .02) yon = d.to > x ? 1 : -1;
        const bk = d.bekle || 0;   // bekle: giriş, yürüyüş ve çıkış da replik başından bu kadar sonra (2026-12-31 denetçi: sürpriz söylenmeden görünmesin)
        if (d.enter) { vis = true; t0 = l.start + bk; cik = null; }
        if (d.to !== undefined || d.toy !== undefined) mv = { x0: x, y0: y, x1: d.to ?? x, y1: d.toy ?? y, a: l.start + bk, b: l.start + bk + (d.dur || Math.max(.6, l.end - l.start - bk)), ucus: d.yukari !== undefined || (d.toy !== undefined && d.toy < y - .15), yk: d.yukari, cik: !!d.exit, hop: d.hop };   // yukari: yürüyen merdivende olduğu yerde yükselir (dünya birimi; + yukarı, - aşağı)
        if (d.exit) { const s = mv ? .35 : .5; cik = [mv ? mv.b - s : l.start + (d.exit_bekle ?? bk), s]; }   // exit_bekle: aynı satırda önce el değiştirip sonra çıkan eşya
        if (d.say) say = { txt: d.say, a: l.start, b: l.end + .6 };
      }
      const l = L[li], suan = l && t < l.end + .15, d = suan && l.do && (l.do[i] || l.do[String(i)]);
      let ax = x, ay = y, giden = false; if (mv) { const q = mv.yk !== undefined ? clamp((t - mv.a) / Math.max(.3, mv.b - mv.a)) : EF.yol((t - mv.a) / Math.max(.3, mv.b - mv.a)); ax = lerp(mv.x0, mv.x1, q); ay = mv.ucus ? mv.y0 : lerp(mv.y0, mv.y1, q); giden = t >= mv.a && t < mv.b; }
      let [wx, wy, wz] = yer(o, ax, ay, size); wy += ust;   // yürüyen merdivenle çıkılan kat yüksekliği kalır
      if (mv && mv.ucus) { const q = mv.yk !== undefined ? clamp((t - mv.a) / (mv.b - mv.a)) : yum((t - mv.a) / (mv.b - mv.a)); wy += (mv.yk ?? 3.4) * q; }
      if (mv && mv.hop && t < mv.b) { const q = Math.sin(Math.PI * clamp((t - mv.a) / (mv.b - mv.a))); wy += .75 * mv.hop * q; wz += 1.25 * mv.hop * q; }   // hop=1: koltuktan koltuğa, öne doğru kavisli zıplar
      if (mv && mv.cik && o.tur === 'hayvan') wz = lerp(wz, -.75, yum((t - mv.a) / (mv.b - mv.a)));   // eve/kapıya doğru girer
      const ol = o.boyut(size); let k = vis ? (t0 < 0 ? 1 : EF.yay(t - t0)) : 0; if (cik) k *= 1 - yum((t - cik[0]) / cik[1]);
      const konusan = suan && t < l.end && (l.actor === i || (d && d.say && l.actor === undefined)), hiz = eski ? Math.hypot(wx - eski[0], wz - eski[2]) * FPS : 0; eski = [wx, wy, wz];
      let yolS; if (yl !== undefined) { let s = yl, n = yan; if (ym) { const u = clamp((t - ym.a) / Math.max(.3, ym.b - ym.a)), q = ym.tasi ? u : EF.yol(u); s = lerp(ym.s0, ym.s1, q); n = lerp(ym.n0, ym.n1, q); giden = t >= ym.a && t < ym.b && !ym.tasi; } [wx, wy, wz] = yolda(s, n); yolS = s; }
      // hareket seçimi
      let act1 = act; if (o.tur !== 'arac' && giden && act === 'idle' && !(mv && mv.yk !== undefined)) act1 = 'walk';   // yürüyen merdivende durarak taşınır if (o.tur === 'arac' && giden && ['idle', 'walk'].includes(act)) act1 = 'drive';
      if (!giden && (mv || ym) && ['walk', 'run'].includes(act)) act1 = 'idle';                                    // vardı: durur
      let yh = o.kat ? SP.sec(o.kat, act1, konusan && !['jump', 'happy', 'cheer', 'spin'].includes(act1)) : 'idle';
      if (GEZEGEN.has(o.k)) yh = act1 === 'talk' || konusan ? 'talk' : ['happy', 'cheer', 'jump'].includes(act1) ? 'joy' : act1 === 'sad' ? 'sad' : 'idle';   // Konuşan Gezegenler (pazartesi serisi)
      if (o.tur === 'hayvan' && ['happy', 'cheer', 'jump', 'spin'].includes(act1) && l && (t < jt || (t > Math.max(l.start, jt) + js && !konusan))) yh = 'idle';  // sevinç kısa sürer, sonra soluklanır
      if (a0.surus && act === 'drive') yh = 'drive';   // kesit araba (@araba_ici): tekerler döner, dünya arkadan akar
      if (kt) kem = lerp(kt[1], kt[2], yum((t - kt[0]) / kt[3]));
      if (o.tur === 'hayvan' && yh === 'walk' && hiz / ol > 2.5) yh = 'run';
      // Sevinç yalnız 2 zıplamadır, tekrarlamaz (kullanıcı, 2026-12-31 / 2027-01-01: "3-4 kez zıplamasın"); yeni bir sevinç hareketi verilirse yeniden 2 kez
      if (yeni && t >= jt && yh === 'joy' && t - sonJoy < 2.5) { yeni = false; if (h !== 'joy') jb = true; }   // art arda sevinç repliği zıplamayı uzatmaz
      if (yh !== 'joy' || (yeni && t >= jt)) jb = false; else if (h === 'joy' && faz >= 1.85) jb = true; if (jb) yh = 'idle'; if (yh === 'joy') sonJoy = t;
      if (yh !== h) { if (h) { h2 = h; f2 = faz; tc = t; } h = yh; if (h === 'joy') faz = 0; yeni = yeni && h !== 'joy'; }
      else if (yeni && h === 'joy' && t >= jt) { h2 = 'joy'; f2 = faz; tc = t; faz = 0; yeni = false; }   // zaten seviniyordu: aynı replikte sevinenlerle birlikte baştan başlar
      const sn = SN[h] || 2.6; let df = 1 / (sn * FPS); if (ADIM[h] && hiz > .05) df = Math.min(df * 2.1, hiz / FPS / (ADIM[h] * ol)); else if (h === 'drive') { kay += 3.2 / FPS * yon; }
      faz += df; f2 += 1 / ((SN[h2] || 2.6) * FPS);
      if (o.tur === 'arac' || a0.surus) h2 = h;   // teker dönerken iki poz karıştırılmaz (teker büzülür)
      S[i].push({ yolS, kem, ax, ay, wx, wy, wz, ol, k, h, faz, h2, f2, kar: clamp((t - tc) / .26), yon, konusan, giden, hiz, act: act1, say, boy: o.boy(size) * 1, kay, donus: act === 'spin' && o.tur === 'esya' && mv ? (t - mv.a) : 0, tit: ['shake', 'stuck'].includes(act) ? 1 : 0, uc: act === 'fly', girdi: t - t0, l: li, ozne: !!d || konusan, yazar: !!(d && (d.face || d.flip !== undefined)) });
    }
  });
  // Kule: aynı x'te duran ve y'si daha küçük olan hayvan alttakinin sırtına çıkar (alttan üste sırayla). Çıkış ve iniş yumuşak bir zıplamadır.
  const gec = S.map(() => ({ a: -99, dy: 0, dz: 0, ust: false, y: null, z: 0 }));
  for (let f = 0; f < n; f++) { const R = S.map((r, i) => ({ q: r[f], i })).filter(r => O[r.i].tur === 'hayvan' && r.q.k > .02 && !r.q.uc).sort((a, b) => b.q.ay - a.q.ay);
    R.forEach((r, j) => { const q = r.q, alt = q.giden ? null : R.slice(0, j).filter(c => !c.q.giden && c.q.k > .5 && Math.abs(c.q.ax - q.ax) < .035 && c.q.ay - q.ay > .07).pop(), g = gec[r.i]; const hy = alt ? alt.q.wy + alt.q.boy * .62 : q.ay < .5 && !q.giden && q.wy > .3 ? q.wy : Math.min(q.wy, q.giden && g.ust ? 0 : q.wy), hz = alt ? alt.q.wz + .02 : q.wz;
      if (g.y !== null && !!alt !== g.ust) { g.a = f; g.dy = g.y - hy; g.dz = g.z - hz; } g.ust = !!alt; const u = clamp((f - g.a) / 14), w = 1 - yum(u);
      q.wy = Math.max(0, hy + g.dy * w + (u < 1 ? .45 * Math.sin(Math.PI * u) : 0)); q.wz = hz + g.dz * w; q.ust = !!alt; g.y = q.wy; g.z = q.wz; }); }
  // Kule tek beden gibi sevinir: içlerinden biri zıplayınca hepsi aynı anda, aynı yükseklikte sıçrar; üsttekiler alttakinin sırtıyla iner kalkar.
  const kb = S.map(() => ({ tc: -99, h2: 'idle', f2: 0, son: false, faz: 0 })), BP = 1.05 * FPS;
  const egri = k => { k = ((k % 1) + 1) % 1; const u = (k - .20) / .44, hv = u > 0 && u < 1, q = k - .64, sm = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };   // motor3d/pitis.hpp zipla, basil, hiz ile aynı
    return { hop: hv ? 4 * u * (1 - u) : 0, st: hv ? Math.abs(1 - 2 * u) : 0, sq: k < .20 ? sm(0, .13, k) * (1 - sm(.14, .20, k)) : q > 0 ? Math.exp(-9 * q) * Math.cos(24 * q) * sm(0, .03, q) * (1 - sm(.30, .36, q)) : 0 }; };
  for (let f = 0; f < n; f++) { const ust = S.map((r, i) => i).filter(i => S[i][f].ust), kule = new Map();
    for (const i of ust) { const alt = S.map((r, j) => j).filter(j => j !== i && O[j].tur === 'hayvan' && !S[j][f].ust && !S[j][f].giden && S[j][f].k > .5 && Math.abs(S[j][f].ax - S[i][f].ax) < .035)[0]; if (alt !== undefined) kule.set(alt, [...(kule.get(alt) || [alt]), i]); }
    const uye = new Set(); for (const [alt, R0] of kule) { const R = R0.sort((a, b) => S[b][f].ay - S[a][f].ay), bas = R.find(i => S[i][f].h === 'joy'); if (bas === undefined) continue;
      const faz = S[bas][f].faz, e = egri(faz); let cok = 0;
      for (const i of R) { const q = S[i][f], b = kb[i]; uye.add(i); if (!b.son) { b.tc = f; b.h2 = q.h === 'joy' ? q.h2 : q.h; b.f2 = q.h === 'joy' ? q.f2 : q.faz; }
        b.faz = faz; q.h = 'joy'; q.h2 = b.h2; q.f2 = b.f2 + (f - b.tc) / ((SN[b.h2] || 2.6) * FPS); q.faz = faz; q.kar = clamp((f - b.tc) / 6.5);
        q.sic = q.kar * (.42 * e.hop * (S[alt][f].ol - q.ol) + cok); cok += q.boy * .62 * (.08 * e.st - .15 * e.sq); } }
    S.forEach((r, i) => { const b = kb[i], q = r[f]; if (uye.has(i)) { b.son = true; b.bit = null; return; } if (b.son) { b.son = false; b.bit = f; b.sic = r[f - 1].sic || 0; }
      if (b.bit != null && f - b.bit < 7 && q.h !== 'joy') { q.h2 = 'joy'; q.f2 = b.faz + (f - b.bit) / BP; q.kar = (f - b.bit) / 6.5; q.sic = b.sic * (1 - q.kar); } }); }
  // Bakışlar: dinleyen konuşana/hareket edene bakar; konuşan kameraya biraz döner. Dönüş yumuşaktır.
  O.forEach((o, i) => { if (o.tur === 'esya' || o.tur === 'duz') { S[i].forEach(q => q.yaw = String(o.k).startsWith('dokuk_') && q.yon < 0 ? Math.PI : 0); return; }   // dökük kova flip: ağzı sola (2026-12-25 denetçi)
    let y1 = 1.02 * S[i][0].yon, y2 = y1;
    for (let f = 0; f < n; f++) { const q = S[i][f]; let hed = 1.02 * q.yon;
      if (o.a0.otur) hed = q.yon * (q.konusan ? .42 : .58); else if (o.tur === 'hayvan') { if (q.giden) hed = 1.32 * q.yon; else {
        if (!q.yazar && Math.abs(q.wx) > 1.6 && Math.sign(q.wx) === q.yon) hed = -.95 * q.yon;   // kenarda durunca sahneye döner
        const on = S.findIndex((r, j) => j !== i && O[j].tur !== 'esya' && r[f].k > .5 && (r[f].konusan || (r[f].giden && r[f].hiz > .3)));
        const y0 = on >= 0 && !q.konusan ? S[on][f] : q.konusan && !q.yazar ? S.map(r => r[f]).filter((r, j) => j !== i && O[j].tur === 'hayvan' && r.k > .5).sort((a, b) => Math.abs(a.wx - q.wx) - Math.abs(b.wx - q.wx))[0] : null;
        if (y0 && !q.ust && Math.abs(y0.wx - q.wx) > .25) hed = Math.sign(y0.wx - q.wx) * 1.0; if (q.konusan) hed *= .72; if (q.h === 'joy') hed *= .55; } }
      if (q.yolS !== undefined && q.yolS > -.05 && q.yolS < 1.02) hed = (q.yon > 0 ? .95 : -1.2) * (q.konusan ? .75 : 1);   // basamaktaki gideceği yöne bakar, yüz yüze dönmez
      y1 += (hed - y1) * .16; y2 += (y1 - y2) * .22; q.yaw = y2; } });
  // tut=<oyuncu no>: nesne (trompet, davul, kepçe…) o oyuncunun elinde/önünde durur, onunla yürür ve zıplar. do içinde tut=<no> alır, tut=-1 bırakır.
  O.forEach((o, i) => { let kim = o.a0.tut ?? -1, li = -1, g = null, bek = null; for (let f = 0; f < n; f++) { const q = S[i][f], t = T0 + f / FPS;
      while (li + 1 < L.length && L[li + 1].start <= t) { li++; const d = L[li].do && (L[li].do[i] || L[li].do[String(i)]); if (d && d.tut !== undefined) bek = [L[li].start + (d.bekle || 0), d.tut]; }
      if (bek && t >= bek[0]) { kim = bek[1]; bek = null; }   // el değiştirme de bekle kadar sonra
      const h = kim >= 0 && S[kim] && S[kim][f]; if (!h) { g = null; continue; }
      const ol = h.boy, il = ol * (o.a0.tut_ileri ?? (INSAN.has(O[kim].k) ? .21 : .42)), yk = ol * (o.a0.tut_yuk ?? (INSAN.has(O[kim].k) ? .55 : .48)) - q.ol * (o.kat ? MERKEZ[o.k] ?? o.kat.h * BIRIM / 2 : 0), e = h.h === 'joy' ? egri(h.faz).hop * .42 * h.ol : 0, H1 = [h.wx + Math.sin(h.yaw) * il, h.wy + (h.sic || 0) + yk + e, h.wz + Math.cos(h.yaw) * il + .05];
      g = g ? Math.min(1, g + 1 / 8) : f ? 1 / 8 : 1; [q.wx, q.wy, q.wz] = g < 1 ? [q.wx, q.wy, q.wz].map((x, j) => lerp(x, H1[j], yum(g))) : H1; q.yaw = h.yaw - Math.PI / 2 * (o.a0.tut_yan ?? 0); h.tutan = 1; q.k = Math.max(q.k, h.k * (o.a0.hidden && !q.k ? 0 : 1)); q.giden = h.giden; } });
  // Arabanın içindekiler araba giderken birlikte hafifçe sallanır
  O.forEach((o, i) => { if (o.a0.surus || o.a0.otur) S[i].forEach((q, f) => { if (S.some((r, j) => O[j].a0.surus && r[f].h === 'drive')) q.sic = (q.sic || 0) + .018 * Math.abs(Math.sin(f * .33)) + .012 * Math.sin(f * .19); }); });
  // İkincil hareket: ana hareketin üstüne eklenen yay katmanı. Kalkışta çöker, duruşta basılır, söze başlarken dikleşir; üst beden geriden gelir.
  O.forEach((o, i) => { let e = 0, ev = 0, g = 0, gv = 0, hz = 0; const can = o.tur === 'hayvan' ? 1 : o.tur === 'arac' ? .35 : 0;
    for (let f = 0; f < n; f++) { const q = S[i][f], w = S[i][Math.max(0, f - 1)]; if (!can) { q.es = q.gec = 0; continue; }
      if (q.giden && !w.giden) ev -= 1.5; if (!q.giden && w.giden) ev -= 1.9; if (q.konusan && !w.konusan) ev += 1.0; if (q.ozne && !w.ozne && !q.konusan) ev += .6;
      const v = Math.min(3.5, q.hiz) / Math.max(.4, q.ol), iv = clamp((v - hz) * FPS, -9, 9); hz += (v - hz) * .35;
      for (let k = 0; k < 2; k++) { const dt = .5 / FPS; ev += (-190 * e - 9 * ev) * dt; e += ev * dt; gv += (-120 * (g - iv * .018) - 7.5 * gv) * dt; g += gv * dt; }
      q.es = clamp(e, -.16, .14) * can; q.gec = clamp(g, -.20, .20) * can; } });
  return { O, S };
}

// ---------- Kamera ----------
function cek(seg, n, T0, W, H, { O, S }, giris) {
  const dik = H > W, L = seg.lines, sh = seg.scene.show, ic = IC.has(ARKA.coz(seg.scene.bg)[0]), aile = !!sh.family, yk = H / W;
  const son = L.length ? L[L.length - 1].end : seg.start, bit = T0 + n / FPS, kalk = ic || seg.scene.show.kalkis === false || bit - son < .6 ? 99 : Math.max(son + .15, bit - .95) - T0;
  const gor = (f, sec) => S.map((s, i) => ({ q: s[f], o: O[i], i })).filter(r => r.q.k > .35 && Math.abs(r.q.wx) < (dik ? 3.7 : 5.4) && (!sec || sec(r)));
  const kadraj = (R, pay, ek = {}) => { if (!R.length) return null; let x0 = 99, x1 = -99, y1 = 0, y0 = 99, z = 0, boy = 0; for (const { q } of R) { const g = q.boy * .55; x0 = Math.min(x0, q.wx - g); x1 = Math.max(x1, q.wx + g); y0 = Math.min(y0, q.wy); y1 = Math.max(y1, q.wy + q.boy); z += q.wz / R.length; boy = Math.max(boy, q.boy); }
    const yks = y1 - y0, gen = Math.max((x1 - x0) + boy * pay, R.length > 1 ? yks * 1.56 / yk * (dik ? .6 : 1) : 0, (y1 - Math.min(y0, y1)) * pay * 1.2 / yk * (dik ? .8 : .72)), gh = gen * yk; return { x: (x0 + x1) / 2, y: dik ? Math.max(y1 * .5, y1 - gh * .06) : R.length > 1 ? Math.min(y1 - gh * .27, y0 + gh * .41) : y1 - gh * (ek.bas ?? .27), z, gen, nx: R[0].q.wx, ny: R[0].q.wy + R[0].q.boy * .6, nz: R[0].q.wz + R[0].q.boy * .3 }; };
  const can = r => r.o.tur !== 'esya' && r.o.tur !== 'duz';
  let onceki = null, tekrar = 0; const plan = {};
  const sec = li => { // replik için plan türü bir kez seçilir
    if (plan[li]) return plan[li]; const l = L[li]; let tur = 'genis', kim = [];
    if (l) { const d = l.do || {}, ids = Object.keys(d).map(Number).filter(i => O[i]), f0 = clamp(Math.round((l.start + .5 - T0) * FPS), 0, n - 1), uz = (l.end - l.start);
      const kon = l.actor !== undefined ? [l.actor] : ids.filter(i => d[i].say), yur = ids.filter(i => d[i].to !== undefined && d[i].to > -.02 && d[i].to < 1.02), gir = ids.filter(i => d[i].enter && O[i].tur === 'esya'), can1 = ids.filter(i => O[i].tur !== 'esya' && O[i].tur !== 'duz');
      if (yur.length === 1 && kon.length <= 1 && (!kon.length || kon[0] === yur[0])) { tur = 'takip'; kim = yur; }
      else if (yur.length > 1) { tur = 'grup'; kim = yur; }
      else if (kon.length === 1) { tur = 'yakin'; kim = kon; }
      else if (gir.length) { tur = 'grup'; kim = [...gir, ...can1]; }
      else if (can1.length === 1) { tur = 'orta'; kim = can1; }
      else if (ids.length) { tur = 'grup'; kim = ids; }
      kim = kim.filter(i => S[i] && (S[i][f0].k > .2 || d[i])); if (!kim.length) tur = 'genis';
      if (l.cam === 'wide' || l.cam === 'genis' || l.cam === 'kus') tur = 'genis'; if (l.cam === 'yakin' && kim.length) tur = 'yakin'; if (l.cam === 'takip' && kim.length) tur = 'takip';
      const ayni = onceki && onceki.tur === tur && String(onceki.kim) === String(kim); tekrar = ayni ? tekrar + 1 : 0; onceki = { tur, kim };
    }
    return (plan[li] = { tur, kim, tekrar, taraf: li % 2 ? 1 : -1 }); };
  const hedef = (f) => { const t = T0 + f / FPS; let li = -1; for (let j = 0; j < L.length; j++) if (L[j].start - .28 <= t) li = j;   // repliğin 0,28 sn öncesinde başlar
    const l = L[li], P = sec(li), ff = clamp(f + 5, 0, n - 1), p = l ? clamp((t - l.start) / Math.max(3, l.end - l.start + 1)) : 0; let K, az = 0, el = .13, diy = 5, tt = P.taraf;
    const R = P.kim.map(i => ({ q: S[i][ff], o: O[i], i })).filter(r => r.q.k > .02 && Math.abs(r.q.wx) < 6);
    if (R.length && R[0].o.tur === 'hayvan') S.forEach((x, j) => { const q = x[ff]; if (j !== R[0].i && q.k > .3 && O[j].tur === 'hayvan' && Math.abs(q.wx - R[0].q.wx) < .55 && (q.ust || R[0].q.ust) && !R.some(r => r.i === j)) R.push({ q, o: O[j], i: j }); });  // üst üste duranlar birlikte kadrajda
    if (P.tur === 'yakin' && R.length) { const { q } = R[0]; K = kadraj(R, dik ? .55 : 1.5, { bas: q.say && t < q.say.b ? .33 : .22 }); az = Math.sign(q.yaw || 1) * .24 + .10 * tt * (P.tekrar % 2); el = q.boy > 1.35 ? .03 : .07; diy = 24; K.x += Math.sign(q.yaw || 1) * K.gen * .03; K.gen *= P.tekrar % 2 ? .86 : 1; }
    else if (P.tur === 'orta' && R.length) { K = kadraj(R, dik ? .9 : 2.3); az = .22 * tt; el = .10; diy = 16; }
    else if (P.tur === 'takip' && R.length) { const { q } = R[0]; K = kadraj(R, dik ? 1.0 : 2.7); K.x += q.yon * Math.min(.9, q.hiz * .22) ; az = q.yon * .30; el = .07; diy = 13; }
    else if (P.tur === 'grup' && R.length) { K = kadraj(R, dik ? .45 : 1.35); az = .16 * tt; el = .11; diy = 9; }
    if (!K) { const C = l && (l.cam === 'genis' || l.cam === 'wide') ? [] : gor(ff, can), A = C.length ? C : gor(ff);   // elle istenen geniş plan eşyaları da alır
       K = kadraj(A, 2.0) || { x: 0, y: 1.2, z: -1, gen: 8, nx: 0, ny: 1, nz: 0 }; K.gen = Math.max(K.gen, dik ? 3.6 : 6.6); K.y = Math.max(K.y, .30 * K.gen * yk * (dik ? .5 : 1)); az = tt * lerp(-.17, .15, p); el = .17; diy = 5; }
    if (l) { if (l.zoom) K.gen *= 1.35 / l.zoom; if (l.cam === 'alcak') el = .01; if (l.cam === 'kus') { el = .55; K.gen *= 1.15; } if (l.cam === 'genis' || l.cam === 'wide') K.gen *= 1.12; }
    K.gen *= 1 - .07 * p; az += .05 * tt * p;                                                             // sakin yaklaşma, çok hafif dönüş
    K.gen = clamp(K.gen, dik ? 1.5 : 2.3, dik ? 7.5 : 11.5); if (aile) { K.gen = clamp(K.gen * 1.25, dik ? 4.6 : 7.6, dik ? 7.5 : 11); K.x *= .55; K.y = Math.max(K.y, dik ? .4 : 1.35); az *= .45; el = .11; diy *= .4; }
    if (!dik && R.length !== 1 && l && ['genis', 'wide'].includes(l.cam) && !S.some(x => x[ff].yolS > .5)) K.y = Math.min(K.y, .40 * K.gen * yk);   // geniş planda ayaklar kesilmez
    if (dik) el *= .6;
    if (ic) { az = clamp(az, -.25, .25); K.gen = Math.min(K.gen, dik ? 5.2 : 9.2); }
    if (!l || l.cam !== 'yakin') sigdir(K, az, el, ff, P.tur === 'genis' || P.tur === 'grup');
    return [K.x, K.y, K.z, Math.log(K.gen), az, el, diy, K.nx, K.ny, K.nz]; };
  // Her sahne (ev içi ve dışarı): yakın plan dışında ayaklar ve zemin kadrajda kalır, baş kesilmez; evde duvarın bittiği yer görünmez (kullanıcı, 2026-12-31 ve 2027-01-01: "belden yukarısını çekmiş, kamera havada gibi")
  const acik = gen => lerp(.50, .80, clamp((gen - 2.5) / 8)) * (dik ? .62 : 1);
  const sigdir = (K, az, el, f, hepsi) => { const V = [];
    S.forEach((x, i) => { if (O[i].a0.otur || (O[i].tur !== 'hayvan' && !INSAN.has(O[i].k))) return; for (const g of [f, Math.min(n - 1, f + 12)]) if (x[g].k > .35 && Math.abs(x[g].wx) < 6) V.push(x[g]); }); if (!V.length) return;
    const sinir = dik ? (ic ? 6.2 : 7.5) : 11.6; 
    for (let k = 0; k < 14; k++) { const uzk = K.gen / (2 * Math.tan(acik(K.gen) / 2)), kam = { goz: [ic ? clamp(K.x + uzk * Math.sin(az) * Math.cos(el), -8, 8) : K.x + uzk * Math.sin(az) * Math.cos(el), Math.min(ic ? 4.8 : 99, Math.max(.32, K.y + uzk * Math.sin(el))), K.z + uzk * Math.cos(az) * Math.cos(el)], hed: [K.x, K.y, K.z], gen: K.gen };
      let alt = -9, ust = 9, ol = 1, sol = 9, sag = -9; for (const q of V) { const a = izdus(kam, [q.wx, q.ust || q.uc || q.yolS > .05 ? q.wy : 0, q.wz + .25], W), b = izdus(kam, [q.wx, Math.max(q.wy, 0) + q.boy * (q.h === 'joy' ? 1.38 : 1.08), q.wz], W), g = q.boy * .24 * a[2]; if (a[1] / H > alt) { alt = a[1] / H; ol = a[2]; } ust = Math.min(ust, b[1] / H); sol = Math.min(sol, (a[0] - g) / W); sag = Math.max(sag, (a[0] + g) / W); }
      const boy = alt - ust, en = hepsi && !dik ? sag - sol : 0, bol = Math.max(boy / .90, en / .95); if (bol > 1.004 && K.gen < sinir) { K.gen = Math.min(sinir, K.gen * bol * 1.01); continue; }          // sığmıyor: geri çekil
      const kay = alt > .45 ? alt - .45 : ust < -.45 && alt < .44 ? Math.max(ust + .45, alt - .44) : 0, yan = !hepsi || dik ? 0 : sol < .02 ? sol - .02 : sag > .98 ? sag - .98 : 0;
      if (Math.abs(kay) < .003 && Math.abs(yan) < .003) break; K.y -= kay * H / ol; K.x += yan * W / ol; }
    if (!ic) return;
    const uz = K.gen / (2 * Math.tan(acik(K.gen) / 2)), yar = K.gen / 2 * (uz + K.z + 3.2) / uz * (1 + Math.abs(az) * .4), orta = -Math.tan(az) * (K.z + 3.2), pay = Math.max(0, 8.7 - yar); K.x = clamp(K.x + orta, -pay, pay) - orta; };
  const D = []; let v1 = null, v2 = null; const a1 = 1 - Math.exp(-1 / (FPS * .24)), a2 = 1 - Math.exp(-1 / (FPS * .24)); let sars = 0;
  for (let f = 0; f < n; f++) {
    const ts = f / FPS, h = hedef(f); if (!v1) { v1 = h.slice(); v2 = h.slice(); if (giris) { v1[3] = v2[3] = Math.log(dik ? 6.5 : 9.5); v1[0] = v2[0] = h[0] * .4; } }
    const uz = Math.min(.45, Math.hypot(h[0] - v2[0], h[1] - v2[1]) / Math.exp(Math.max(h[3], v2[3])) * .7);  // uzağa giderken hafif açılır
    const gecis = giris && ts < giris + .5 ? .35 : 1;                                                         // girişte daha ağır
    h.forEach((x, j) => { const y = j === 3 ? x + uz : x; v1[j] += (y - v1[j]) * a1 * gecis; v2[j] += (v1[j] - v2[j]) * a2 * (j >= 7 ? 1.35 : 1); });
    let [x, y, z, lg, az, el, diy, nx, ny, nz] = v2; const gen = Math.exp(lg), fov = lerp(.50, .80, clamp((gen - 2.5) / 8)) * (dik ? .62 : 1), uzk = gen / (2 * Math.tan(fov / 2));
    S.forEach((s, i) => { if (O[i].tur === 'esya' && s[f].donus > 0 && s[f].donus < 1.2 && s[f].k > .1) sars = Math.max(sars, 1); }); sars *= .90;
    x += gen * .0035 * (Math.sin(ts * .9) + .6 * Math.sin(ts * 2.3 + 1)) + gen * .010 * sars * Math.sin(ts * 47); y += gen * .003 * Math.sin(ts * 1.3 + 2) + gen * .010 * sars * Math.sin(ts * 53 + 1);
    let ex = x + uzk * Math.sin(az) * Math.cos(el), ey = Math.max(.32, y + uzk * Math.sin(el)), ez = z + uzk * Math.cos(az) * Math.cos(el);
    if (ic) { ex = clamp(ex, -8, 8); ey = Math.min(ey, 4.8); }
    // Gökyüzü geçişi: girişte iner, çıkışta kalkar (kamera yerinde, başı yukarı döner)
    const g = Math.max(giris && !ic ? 1 - yum(ts / giris * .92) : 0, ts > kalk ? yum((ts - kalk) / Math.max(.3, bit - T0 - kalk) * .55) * 1.55 : 0); let hy = y, e2 = ey;
    if (g > 0) { hy = y + uzk * 1.15 * g; e2 = ey + 1.6 * g; diy *= 1 - Math.min(1, g); }
    D.push({ goz: [ex, e2, ez], hed: [x, hy, z], gen, net: [nx, ny, nz], diy });
  }
  return D;
}
// Dünya noktası → ekran pikseli (bkz. studio.hpp view/project)
function izdus(K, p, W) {
  const sub = (a, b) => a.map((x, i) => x - b[i]), dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cr = (a, b) => [a[1] * b[2] - b[1] * a[2], a[2] * b[0] - b[2] * a[0], a[0] * b[1] - b[0] * a[1]], nr = a => { const l = Math.sqrt(dot(a, a)); return a.map(x => x / l); };
  const z = sub(K.goz, K.hed), u = Math.sqrt(dot(z, z)), Z = nr(z), X = nr(cr([0, 1, 0], Z)), Y = cr(Z, X), q = sub(p, K.goz), fo = u * W / K.gen, d = -dot(q, Z);
  return [W / 2 + fo * dot(q, X) / d, dot(q, Y) * -fo / d, fo / d];
}

function hazirla(TL, W, H) {
  SP.boyla(TL.segments); const F = []; TL.segments.forEach((seg, s) => {
    if (!uygun(seg)) return; const on = TL.segments[s - 1], kart = on && on.type === 'chapter' && on.style === 'story' ? on : null;
    const f0 = Math.round((kart ? kart.start : seg.start) * FPS), f1 = Math.round(seg.end * FPS), n = f1 - f0, T0 = f0 / FPS; if (n < 2) return;
    const oy = oyna(seg, n, T0, W, H), kam = cek(seg, n, T0, W, H, oy, kart ? (seg.start - T0) + .9 : 0), sc = seg.scene, [ad, g] = ARKA.coz(sc.bg), gk = g || ARKA.GOK_OF[ad] || 'gunduz', isik = ISIK[gk] || gk;
    const toz = sc.snow || ad === 'winter' ? -100 : IC.has(ad) ? 6 : isik === 'gece' || isik === 'masal' ? 34 : 18, r = x => +x.toFixed(4), akar = oy.S.some(x => x.some(q => Math.abs(q.kay) > .3));
    const met = kam.map((K, f) => {
      const A = []; oy.S.forEach((x, i) => { const q = x[f], o = oy.O[i]; if (!o.b3 || q.k < .02 || Math.abs(q.wx) > 13) return; const ts = f / FPS, baz = o.tur === 'hayvan' ? 1.02 : o.tur === 'arac' ? 1.05 : 0;
        const tit = q.tit * Math.sin(ts * 26) * (o.tur === 'esya' ? .035 : .05), uc = q.uc ? .25 * Math.sin(ts * 3 + i) + .5 : 0;
        A.push([o.k + (q.tutan && INSAN.has(o.k) ? '_t' : '') + (o.a0.otur ? `_o${Math.round(q.kem * 100)}` : ''), q.h, r(((q.faz % 1) + 1) % 1), q.h2, r(((q.f2 % 1) + 1) % 1), r(q.kar), r(q.wx), r(q.wy + uc + (q.sic || 0)), r(q.wz), r(q.yaw - baz + q.donus * 5), r(q.ol * q.k), r(q.donus * 2.2 + (q.giden && q.h === 'run' ? .05 : 0)), r(tit + q.donus * 1.3), Math.floor((q.faz * 30) % 30 + 30) % 30, r(q.es), r(q.gec)].join(' ')); });
      const ky = akar ? Math.max(...oy.S.map(x => x[f].kay), 0) || Math.min(...oy.S.map(x => x[f].kay)) : 0;
      return ['F', ad, H > W ? 1 : 0, isik, r(f / FPS), akar ? r(((ky % 17) + 17) % 17 + .0001) : 0, ...K.goz.map(r), ...K.hed.map(r), r(K.gen), ...K.net.map(r), r(K.diy), 0, toz, A.length].join(' ') + '\n' + A.join('\n') + '\n'; });
    F.push({ seg, kart, f0, f1, T0, oy, kam, met }); });
  return F.length ? F : null;
}
function derle() {
  const K = path.join(__dirname, '..', 'motor3d'), exe = path.join(K, 'ciz-film'), kay = fs.readdirSync(K).filter(f => /\.(hpp|cpp)$/.test(f)).map(f => path.join(K, f));
  if (fs.existsSync(exe) && fs.statSync(exe).mtimeMs > Math.max(...kay.map(f => fs.statSync(f).mtimeMs))) return exe;
  const cc = spawnSync('which', ['clang++']).status === 0; execFileSync(cc ? 'clang++' : 'g++', ['-std=c++20', '-O3', '-march=native', '-w', ...(cc ? ['-ffast-math'] : ['-fno-math-errno', '-ffp-contract=fast']), path.join(K, 'main.cpp'), '-o', exe], { stdio: 'inherit' }); return exe;
}
// Kareleri çizer: önbellek .film/<özet>.mp4 (hafta sonu videoları hafta içi çizilen sahneleri yeniden kullanır) → tmp/<kare>.jpg
async function ciz(F, W, H, a, b, tmp, isci, pay = null) {   // pay [k, n]: yalnız k. payı önbelleğe çizer (yayın makineleri işi bölüşür)
  const exe = derle(); if (b - a === 1) { const x = F.find(q => a >= q.f0 && a < q.f1); if (x) execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${W}x${H}`, '-i', '-', '-q:v', '2', path.join(tmp, String(a).padStart(6, '0') + '.jpg')], { input: execFileSync(exe, ['film', W, H], { input: x.met[a - x.f0], maxBuffer: 1e9 }) }); return; }   // tek kare önizleme
  const ON = path.join(__dirname, '..', '.film'); fs.mkdirSync(ON, { recursive: true });
  const surum = crypto.createHash('sha1'); fs.readdirSync(path.dirname(exe)).filter(f => /\.(hpp|cpp)$/.test(f)).sort().forEach(f => surum.update(fs.readFileSync(path.join(path.dirname(exe), f)))); const cad = path.join(path.dirname(exe), 'cad', 'model'); if (fs.existsSync(cad)) fs.readdirSync(cad).sort().forEach(f => surum.update(fs.readFileSync(path.join(cad, f)))); const sv = surum.digest('hex');
  const isler = []; for (const x of F) for (let i = 0; i < x.met.length; i += 75) { const j = Math.min(x.met.length, i + 75); if (x.f0 + j <= a || x.f0 + i >= b) continue; const m = x.met.slice(i, j).join(''); isler.push({ f: x.f0 + i, n: j - i, m, ad: crypto.createHash('sha1').update(sv + m).digest('hex').slice(0, 20) }); }
  // Süre bütçesi: normal bölüm tam çözünürlük; önbellekte olmayan sahne çok uzunsa küçük çizilip büyütülür
  const yeni = isler.filter(x => !['', '_k'].some(e => fs.existsSync(path.join(ON, `${x.ad}_${W}${e}.mp4`)))).reduce((s, x) => s + x.n, 0), k = pay ? 1 : yeni > 25 * 1100 ? .5 : yeni > 25 * 560 ? 2 / 3 : 1, w = Math.round(W * k / 2) * 2, h = Math.round(H * k / 2) * 2, ek = k < 1 ? '_k' : '';
  process.stderr.write(`[film] ${F.length} sahne, ${isler.length} parça (${yeni} yeni kare, ${w}x${h})\n`); let bitti = 0;
  const bekle = p => new Promise((ok, no) => p.on('close', c => c ? no(new Error('film adımı ' + c)) : ok()));
  const yap = async x => { let d = ['', '_k'].map(e => path.join(ON, `${x.ad}_${W}${e}.mp4`)).find(fs.existsSync);
    if (!d) { d = path.join(ON, `${x.ad}_${W}${ek}.mp4`); const c = spawn(exe, ['film', w, h], { stdio: ['pipe', 'pipe', 'inherit'] }), g = d + `.${process.pid}.tmp.mp4`, e = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${w}x${h}`, '-r', '25', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709', g], { stdio: ['pipe', 'inherit', 'inherit'] });
      c.stdout.pipe(e.stdin); c.stdin.end(x.m); await Promise.all([bekle(c), bekle(e)]); fs.renameSync(g, d); }
    if (!pay) await bekle(spawn('ffmpeg', ['-v', 'error', '-y', '-i', d, '-vf', `scale=${W}:${H}:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt601:out_range=pc`, '-q:v', '2', '-start_number', String(x.f), path.join(tmp, '%06d.jpg')], { stdio: 'inherit' }));
    if (++bitti % 10 === 0) process.stderr.write(`[film] ${bitti}/${isler.length}\n`); };
  if (pay) { for (let i = isler.length - 1; i >= 0; i--) if (i % pay[1] !== pay[0]) isler.splice(i, 1); }
  let s = 0; await Promise.all(Array.from({ length: isci }, async () => { while (s < isler.length) await yap(isler[s++]); }));
}
module.exports = { uygun, hazirla, ciz, izdus, derle, FPS };
