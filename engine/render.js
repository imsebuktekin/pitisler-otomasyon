// Pitişler video motoru: timeline.json -> mp4 (16:9 uzun video ya da 9:16 Shorts)
// Kullanım: node engine/render.js <timeline.json> <out.mp4> [--frame <sn> --png <out.jpg>] [--workers N]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), os = require('os');
const { spawn, execFileSync } = require('child_process');
const C = require('./characters.js');
const P = require('./props.js');
const { pop, clamp, lerp, rnd } = P;

const args = process.argv.slice(2);
const TL = require('./sprites.js').boyla(JSON.parse(fs.readFileSync(args[0], 'utf8')));
const OUT = args[1];
const opt = k => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null; };
const VERT = TL.mode === 'short';
// Ekrandaki sabit yazılar: Türkçe; İspanyolca sürümde (TL.dil = 'es') İspanyolca
const Y = TL.dil === 'es' ? { soyle: '🎤 ¡Canta conmigo!', son1: '¡Suscríbete y', son2: 'dale me gusta!', abone: 'SUSCRÍBETE', abonek: 'SUSCRÍBETE', oldu: 'SUSCRITO ✓', olduk: 'SUSCRITO', begen: 'ME GUSTA', anne: 'Mamá', baba: 'Papá' }
  : { soyle: '🎤 Sen de söyle!', son1: 'Abone olmayı ve', son2: 'beğenmeyi unutmayın!', abone: 'ABONE OL', abonek: 'ABONE OL', oldu: 'ABONE OLUNDU ✓', olduk: 'ABONE OLUNDU', begen: 'BEĞEN', anne: 'Anne', baba: 'Baba' };
const W = VERT ? 1080 : 1920, H = VERT ? 1920 : 1080, FPS = 25;   // film motoruyla (yonetmen.js) AYNI olmalı: 30 olunca Shorts filmi sese göre kaydı ve sonunda düz sahneye düştü (denetçi, 2026-12-24)
const ROOT = path.join(__dirname, '..');

const TS = require('./textstyle.js');
const COLORS = TS.COLORS;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rainbow = TS.rainbow;
const bubble = (x, y, txt, size, stroke, o = 0) => TS.title(x, y, txt, size, o);
const VEH = require('./vehicles.js');
const EF = require('./efekt.js');
const SP = require('./sprites.js'), ARKA = require('./arka.js');
const HEROES = require('./heroes.js');
const emoji = (x, y, e, size) => VEH.draw(e, x, y, size) || (HEROES.has(e) ? `<g transform="translate(${x},${y})">${HEROES.draw(e, size)}</g>` : '') || `<text x="${x}" y="${y + size * 0.36}" text-anchor="middle" font-family="Noto Color Emoji" font-size="${size}">${esc(e)}</text>`;
const pill = (x, y, txt, size, fill = '#5B3FD6', color = '#fff') => {
  const w = Math.max(size * 2.2, [...txt].length * size * 0.64 + size * 1.4);
  return `<g transform="translate(${x},${y})"><rect x="${-w / 2}" y="${-size * 0.95}" width="${w}" height="${size * 1.9}" rx="${size * 0.95}" fill="${fill}" stroke="#fff" stroke-width="${size * 0.13}"/>
    <text y="${size * 0.36}" text-anchor="middle" font-family="Pitis" font-weight="600" font-size="${size}" fill="${color}">${esc(txt)}</text></g>`;
};
const logo = (x, y, s = 1) => `<g transform="translate(${x},${y}) scale(${s})"><rect width="300" height="92" rx="46" fill="#5B3FD6" stroke="#fff" stroke-width="7"/>
  <text x="150" y="64" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="56" stroke="#fff" stroke-width="10" paint-order="stroke">${rainbow('Pitişler')}</text></g>`;
const ease = k => 1 - Math.pow(1 - clamp(k), 3);
const wrap = (txt, n) => { const out = []; let cur = ''; for (const w of txt.split(' ')) { if ((cur + ' ' + w).trim().length > n && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } if (cur) out.push(cur); return out; };

// ---------------- Karakter yerleşimi ----------------
const ADULT = { baba: 1, anne: 1 };
const DRAW = { baba: C.baba, anne: C.anne, ada: C.ada, uras: C.uras };
function slots(cast, small = false) {
  // small: olay sahnesi (story family=True) — aile küçülür ve kenarlara çekilir, orta sahne olaya kalır
  const order = ['baba', 'ada', 'uras', 'anne'].filter(c => cast.includes(c));
  const k = small ? (VERT ? 0.78 : 0.68) : 1;
  if (VERT) {
    const xs = { 1: [540], 2: [300, 780], 3: [190, 540, 890], 4: [150, 400, 680, 930] }[order.length] || [];
    return order.map((c, i) => ({ who: c, x: xs[i], y: small ? 1840 : 1690, s: (.64) * k }));
  }
  const xs = (small ? { 1: [170], 2: [170, 1750], 3: [130, 320, 1790], 4: [130, 320, 1600, 1790] } : { 1: [330], 2: [300, 1620], 3: [220, 470, 1640], 4: [200, 450, 1470, 1720] })[order.length] || [];
  return order.map((c, i) => ({ who: c, x: xs[i], y: small ? 1075 : 1060, s: (.68) * k }));
}
function drawCast(cast, t, speaker, opts = {}) {
  let s = '';
  slots(cast, opts.small).forEach((p, i) => {
    const talking = speaker === p.who;
    const blink = ((t + i * 1.37) % 3.4) < 0.13;
    let mood = ADULT[p.who] ? 'smile' : 'happy';
    if (talking || opts.sing) mood = Math.floor(t * (opts.sing ? 7 : 9) + i * 1.7) % 2 ? 'talk' : (ADULT[p.who] ? 'smile' : 'happy');
    else if (blink && ADULT[p.who]) mood = 'happy';
    const dance = opts.dance;
    const by = C.hasSprite(p.who) ? 0 : talking ? -Math.abs(Math.sin(t * 10)) * 10 : dance ? -Math.abs(Math.sin(t * 5 + i)) * 26 : Math.sin(t * 2 + i) * 3;
    let aL = 20, aR = 20;
    if (dance) { aL = 90 + Math.sin(t * 5 + i) * 60; aR = 90 + Math.cos(t * 5 + i) * 60; }
    else if (opts.cheer) { aL = 150; aR = 150; }
    else if (talking) { aR = 55 + Math.sin(t * 4 + i) * 25; }
    const inner = p.x < W / 2;
    const ch = DRAW[p.who]({ mood, talk: !!(talking || opts.sing), joy: !!dance, armL: inner ? aL : aR, armR: inner ? aR : aL });
    let wear = '';
    if (opts.winter && !C.hasSprite(p.who)) {
      const neck = { baba: -547, anne: -537, ada: -342, uras: -372 }[p.who], hw = { baba: 150, anne: 130, ada: 120, uras: 140 }[p.who];
      const sc = { baba: '#2F7BD6', anne: '#F2B321', ada: '#2FB86B', uras: '#E8457B' }[p.who];
      wear = P.scarfNeck(0, neck, hw, sc);
      if (p.who === 'uras') wear += P.beanie(0, -470, 100, '#E8457B', '#FFD54A');
      if (p.who === 'ada') wear += P.beanie(0, -420, 90, '#9B5DE5', '#FFFFFF');
    }
    s += `<g transform="translate(${p.x},${p.y + by}) scale(${p.s})">${ch}${wear}</g>`;
  });
  return s;
}

// ---------------- Gösterim alanı (sahnenin ortası) ----------------
const STAGE = VERT ? { x: 540, y: 820, w: 960, h: 620 } : { x: 960, y: 470, w: 900, h: 640 };
function revealTimes(seg, n) {
  const L = seg.lines;
  const flagged = L.filter(l => l.reveal);
  if (flagged.length >= n) return flagged.slice(0, n).map(l => l.start);
  if (L.length >= n + 1) return L.slice(1, n + 1).map(l => l.start); // ilk replik giriş, sonra her replik bir öğe
  return Array.from({ length: n }, (_, i) => seg.start + 0.6 + i * (seg.end - seg.start - 1.2) / Math.max(1, n));
}
function drawShow(seg, t) {
  const sh = seg.scene.show; if (!sh) return '';
  const { x, y } = STAGE;
  let s = '';
  if (sh.type === 'item') {
    const t0 = revealTimes(seg, 1)[0] ?? seg.start;
    const k = pop(t, Math.min(t0, seg.start + 0.4), 0.45);
    if (k > 0) {
      const wob = Math.sin(t * 3) * 4;
      s += `<g transform="translate(${x},${y - 40}) scale(${k}) rotate(${wob})"><circle r="${VERT ? 230 : 210}" fill="#fff" opacity=".92" stroke="#FFE27A" stroke-width="14"/>${emoji(0, 0, sh.emoji, VERT ? 260 : 240)}</g>`;
      if (sh.label) s += `<g transform="translate(0,${0})" opacity="${clamp(k)}">${pill(x, y + (VERT ? 260 : 240), sh.label, VERT ? 62 : 56)}</g>`;
    }
    const fxLine = seg.lines.find(l => l.fx && t >= l.start && t < l.end);
    if (fxLine) s += `<g transform="translate(${x + (VERT ? 250 : 300)},${y - 230}) rotate(-8) scale(${0.9 + 0.1 * Math.sin(t * 14)})"><path d="M -150 -60 Q 0 -110 150 -60 Q 190 0 150 60 Q 0 100 -150 60 Q -190 0 -150 -60 Z" fill="#FFE27A" stroke="#3B1F7A" stroke-width="8"/>
      <text y="18" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="54" fill="#E8457B">${esc(fxLine.fx)}</text></g>`;
  } else if (sh.type === 'items') {
    const n = sh.items.length, times = revealTimes(seg, n);
    const per = VERT ? (n <= 4 ? 2 : 3) : (n <= 4 ? n : Math.ceil(n / 2));
    const rows = Math.ceil(n / per), cell = Math.min(STAGE.w / per, (STAGE.h + 40) / rows);
    const curIdx = times.reduce((a, tt, i) => t >= tt ? i : a, -1);
    sh.items.forEach((it, i) => {
      const k = pop(t, times[i], 0.4); if (k <= 0) return;
      const r = Math.floor(i / per), c = i % per, inRow = Math.min(per, n - r * per);
      const cx = x + (c - (inRow - 1) / 2) * cell, cy = y - (rows - 1) * cell / 2 + r * cell - 20;
      const hot = i === curIdx;
      s += `<g transform="translate(${cx},${cy}) scale(${k * (hot ? 1.08 + 0.04 * Math.sin(t * 8) : 0.92)})"><circle r="${cell * 0.36}" fill="#fff" stroke="${hot ? COLORS[i % COLORS.length] : '#fff'}" stroke-width="10" opacity=".95"/>${emoji(0, -8, it.emoji, cell * 0.4)}
        ${it.label ? `<text y="${cell * 0.36 + 36}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${Math.min(46, cell * 0.17)}" fill="#fff" stroke="#3B1F7A" stroke-width="9" paint-order="stroke">${esc(it.label)}</text>` : ''}</g>`;
    });
  } else if (sh.type === 'count') {
    const n = sh.n, times = revealTimes(seg, n);
    const per = Math.min(n, VERT ? 4 : 5), rows = Math.ceil(n / per), cell = Math.min(STAGE.w / per, STAGE.h / (rows + 0.6));
    let shown = 0;
    for (let i = 0; i < n; i++) {
      const k = pop(t, times[i], 0.35); if (k <= 0) continue; shown = i + 1;
      const r = Math.floor(i / per), c = i % per, inRow = Math.min(per, n - r * per);
      const cx = x + (c - (inRow - 1) / 2) * cell, cy = y - (rows - 1) * cell / 2 + r * cell + 30;
      s += `<g transform="translate(${cx},${cy}) scale(${k})">${emoji(0, 0, sh.emoji, cell * 0.62)}</g>`;
    }
    if (shown) s += `<g transform="translate(${x},${y - STAGE.h / 2 - 10}) scale(${0.9 + 0.1 * Math.sin(t * 6)})"><circle r="70" fill="#7B4DE0" stroke="#fff" stroke-width="10"/>${bubble(0, 34, String(shown), 100, '#3B1F7A')}</g>`;
  } else if (sh.type === 'choice') {
    const opts = sh.options, n = opts.length, ans = seg.lines.find(l => l.answer);
    const tAns = ans ? ans.start : seg.end;
    const sayan = seg.lines.find(l => l.sayim);   // cevap çoğu bölümde SONRAKİ sahnede: sayım yine de burada çizilir
    const cell = Math.min(STAGE.w / n, VERT ? 330 : 300);
    opts.forEach((o, i) => {
      let k = pop(t, seg.start + 0.3 + i * 0.45, 0.4); if (k <= 0) return;
      const correct = i === sh.answer;
      if (t >= tAns && !correct) k *= 1 - 0.55 * clamp((t - tAns) / 0.3);
      const big = t >= tAns && correct ? 1.18 + 0.05 * Math.sin(t * 9) : 1;
      const cx = x + (i - (n - 1) / 2) * cell;
      s += `<g transform="translate(${cx},${y - 30}) scale(${k * big})" opacity="${t >= tAns && !correct ? 0.45 : 1}"><circle r="${cell * 0.42}" fill="#fff" stroke="${t >= tAns && correct ? '#2FB86B' : '#9B5DE5'}" stroke-width="${t >= tAns && correct ? 16 : 10}"/>${emoji(0, -6, o.emoji, cell * (SP.ucBe(o.emoji) ? 0.64 : 0.46))}
        ${o.label ? `<text y="${cell * 0.42 + 44}" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="46" fill="#fff" stroke="#3B1F7A" stroke-width="9" paint-order="stroke">${esc(o.label)}</text>` : ''}</g>`;
    });
    if (sh.konu) { const kk = pop(t, seg.start + 0.1, 0.4) * ((sayan || ans) && sh.countdown !== false ? 1 - clamp((t - (sayan ? sayan.sayim[0] - 0.2 : tAns - 2.6)) / 0.2) : 1); if (kk > 0) s += `<g transform="translate(${x},${y - (VERT ? 330 : 300) + 20 * Math.sin(t * 3)}) scale(${kk})">${emoji(0, 0, sh.konu, VERT ? 260 : 230)}</g>`; }   // soru kartında sorulan nesne (ör. "Domates ne renk?" → @domates), 2026-12-28 denetçi
    if (sh.countdown !== false && (sayan || ans)) [3, 2, 1].forEach((num, i) => {
      const tc = sayan ? sayan.sayim[i] : tAns - 2.4 + i * 0.8;   // rakam, ses o sayıyı söylerken çıkar
      if (t >= tc && t < tc + 0.75) {
        const k = (t - tc) / 0.75;
        s += `<g transform="translate(${x},${y - (VERT ? 330 : 300)}) scale(${0.6 + ease(k) * 0.5})" opacity="${1 - Math.max(0, k - 0.6) / 0.4}"><circle r="90" fill="#7B4DE0" stroke="#fff" stroke-width="10"/>${bubble(0, 46, String(num), 130, '#3B1F7A')}</g>`;
      }
    });
    if (t >= tAns) s += P.confetti(W, H, t, tAns, 50);
  } else if (sh.type === 'text') {
    const k = pop(t, seg.start + 0.2, 0.4);
    wrap(sh.text, VERT ? 12 : 16).forEach((ln, i, a) => { s += `<g transform="translate(${x},${y - (a.length - 1) * 70 + i * 140}) scale(${k})">${bubble(0, 40, ln, VERT ? 110 : 120)}</g>`; });
  } else if (sh.type === 'story') {
    // MASAL CANLANDIRMA (kullanıcı, 2026-12-06): kahramanlar anlatılan her cümlede hareket eder.
    // show=dict(type="story", actors=[dict(e="🐇", x=.15, y=.7, size=300, act="idle"), ...], sign="🏁 Yarış Yolu")
    // Replik bayrağı do={sıra: dict(act=..., to=x, toy=y, flip=..., say="Hızlıyım!", enter=1, exit=1, size=...)}:
    //   o replik başladığında kahramanın hareketi değişir; to/toy verilirse replik süresince oraya gider.
    // act: idle|walk|run|jump|happy|sad|shake|sleep|hide|fly|wave|tired|cheer|spin; actor=<sıra>: konuşan kahraman.
    const L = seg.lines, cur = L.find(l => t >= l.start && t < l.end);
    const talking = cur ? cur.actor : undefined;
    if (sh.sign && !VERT) s += `<g transform="translate(${x},${y - STAGE.h / 2 + 10})">${pill(0, 0, sh.sign, VERT ? 54 : 48, '#8E5CE6')}</g>`;
    const famV = VERT && !!sh.family, SW = famV ? W : STAGE.w * (VERT ? 1.05 : 1.75), SX = VERT ? x : W / 2;
    const balonlar = [];
    (sh.actors || []).forEach((a0, i) => {
      // durum: başlangıç + sırayla repliklerdeki "do" adımları
      // Yön: emojilerin çoğu sola bakar (a0.faces="right" ise sağa). face="left"|"right" ile ya da yürüdüğü yöne göre otomatik döner.
      const b3 = SP.ucBe(a0.e), isV = VEH.has(a0.e) && !(b3 && SP.get(a0.e[0] === '@' ? a0.e.slice(1) : SP.byEmoji(a0.e)).tur === 'esya');
      const R0 = a0.faces === 'right' || ((HEROES.has(a0.e) || VEH.facesRight(a0.e)) && a0.faces !== 'left'), faceTo = f => (f === 'right') !== R0;
      let st = { x: a0.x ?? 0.5, y: a0.y ?? 0.7, act: a0.act || 'idle', flip: a0.face ? faceTo(a0.face) : !!a0.flip, size: a0.size || 260, vis: a0.hidden ? 0 : 1, say: null, t0: seg.start };
      let mv = null;
      for (const l of L) {
        if (l.start > t) break;
        const d = l.do && (l.do[i] || l.do[String(i)]); if (!d) continue;
        if (mv) { st.x = mv.x1; st.y = mv.y1; mv = null; }
        if (d.act) st.act = d.act;
        if (d.face) st.flip = faceTo(d.face);
        else if (d.flip !== undefined) st.flip = d.flip;
        else if (d.to !== undefined && Math.abs(d.to - st.x) > 0.02) st.flip = faceTo(d.to > st.x ? 'right' : 'left');
        if (d.size) st.size = d.size;
        if (d.x !== undefined) st.x = d.x;
        if (d.enter) { st.vis = 1; st.t0 = l.start; st.exitAt = undefined; }
        if (d.exit) st.exitAt = l.start;
        if (d.tow !== undefined) st.tow = d.tow;
        if (d.untow) st.tow = undefined;
        st.say = d.say ? { txt: d.say, a: l.start, b: l.end + 0.6 } : st.say;
        if (d.to !== undefined || d.toy !== undefined) mv = { x0: st.x, y0: st.y, x1: d.to ?? st.x, y1: d.toy ?? st.y, a: l.start, b: l.start + (d.dur || (l.end - l.start)) };
      }
      let ax = st.x, ay = st.y;
      if (mv) { const q = EF.yol((t - mv.a) / Math.max(0.3, mv.b - mv.a)); ax = lerp(mv.x0, mv.x1, q); ay = lerp(mv.y0, mv.y1, q); }
      const moving = mv && t < mv.b;
      const tG = Math.max(seg.start + 0.15 + Math.min(i, 6) * 0.09, st.t0);
      let k = st.vis ? EF.yay(t - tG) : 0;
      if (st.exitAt !== undefined) k *= 1 - clamp((t - st.exitAt) / 0.5);
      if (k <= 0) return;
      const sz = st.size * (famV ? 0.8 : VERT ? 0.95 : 1);
      let rot = 0, sc = 1, extra = '', op = 1, by = 0;
      const act = SP.ucBe(a0.e) && st.act === 'spin' && !VEH.has(a0.e) ? 'cheer' : st.act, ph = t + i * 0.37;  // 3B hayvan baş aşağı dönmez, sevinçle zıplar
      if (isV) {
        // ARAÇ hareketleri: drive (yolda gider), stuck (çamura saplanmış: tekerlek boşa döner, çamur sıçrar), pull (çeker: zorlanır, duman),
        // happy/cheer (zıplar), idle (motor titreşimi). Tekerlekler hıza göre döner.
        const back = -sz * 0.62, dir = 1; // aracın arkası (yerel koordinat, yön çevirme aşağıdaki scale ile)
        const puff = (n, sp, big) => { let o = ''; for (let q = 0; q < n; q++) { const kq = ((t * sp + q / n) % 1); o += `<circle cx="${(back - kq * sz * 0.45) * (st.flip ? -1 : 1)}" cy="${-sz * 0.2 - kq * sz * 0.35}" r="${sz * (0.05 + kq * big)}" fill="#C9CCD6" opacity="${0.75 * (1 - kq)}"/>`; } return o; };
        const va = moving && (act === 'idle' || act === 'walk') ? 'drive' : act;
        let spin = 0;
        if (va === 'drive') { by = -Math.abs(Math.sin(ph * 9)) * sz * 0.015; spin = t * 540; extra += puff(3, 1.6, 0.08); }
        else if (va === 'stuck') { rot = Math.sin(ph * 25) * 2.2 - 4; by = Math.sin(ph * 31) * sz * 0.01; spin = t * 900; extra += puff(3, 1.2, 0.1);
          for (let q = 0; q < 7; q++) { const kq = ((t * 1.7 + q / 7) % 1), side = (q % 2 ? -0.3 : -0.55); extra += `<circle cx="${(side * sz - kq * sz * 0.5) * (st.flip ? -1 : 1)}" cy="${sz * 0.35 - Math.sin(kq * Math.PI) * sz * 0.45}" r="${sz * 0.035}" fill="#6A4628" stroke="#2D1B69" stroke-width="2" opacity="${1 - kq * 0.6}"/>`; } }
        else if (va === 'pull') { rot = 3 + Math.sin(ph * 18) * 1.5; spin = t * (moving ? 360 : 700); extra += puff(5, 2.2, 0.12); }
        else if (va === 'happy' || va === 'cheer') { by = -Math.abs(Math.sin(ph * 6)) * sz * 0.1; extra += EF.isilti(t, sz, i); }
        else if (va === 'sad') { rot = -5; }
        else { by = Math.sin(ph * 30) * sz * 0.004; }
        if (va === 'dig' || va === 'lift' || va === 'dump' || va.startsWith('collect')) by = Math.sin(ph * 30) * sz * 0.003;
        VEH.setSpin((st.flip ? -1 : 1) * spin); VEH.setPose(va, ph);
      } else if (act === 'walk' || (moving && act === 'idle')) { by = -Math.abs(Math.sin(ph * 7)) * sz * 0.06; rot = Math.sin(ph * 7) * 5; }
      else if (act === 'run') { by = -Math.abs(Math.sin(ph * 13)) * sz * 0.1; rot = 8 + Math.sin(ph * 13) * 6; if (moving) extra += `<g opacity=".6">${emoji(-sz * 0.55 * (st.flip ? -1 : 1), sz * 0.3, '💨', sz * 0.35)}</g>`; }
      else if (act === 'fly') { by = Math.sin(ph * 3) * sz * 0.12; rot = Math.sin(ph * 6) * 6; }
      else if (act === 'jump') by = -Math.abs(Math.sin(ph * 4)) * sz * 0.45;
      else if (act === 'happy' || act === 'cheer') { by = -Math.abs(Math.sin(ph * 6)) * sz * 0.15; sc = 1 + 0.06 * Math.sin(ph * 6); extra += EF.isilti(t, sz, i); }
      else if (act === 'sad') { rot = -8; by = sz * 0.03; extra += `<g opacity="${0.5 + 0.5 * Math.sin(ph * 4)}">${emoji(sz * 0.2, -sz * 0.05 + ((t * 40) % 30), '💧', sz * 0.2)}</g>`; }
      else if (act === 'shake') rot = Math.sin(ph * 22) * 10;
      else if (act === 'tired') { rot = Math.sin(ph * 1.5) * 4 - 6; by = sz * 0.04; extra += `<g opacity=".8">${emoji(sz * 0.45, -sz * 0.4, '💦', sz * 0.25)}</g>`; }
      else if (act === 'sleep') { rot = -14; by = sz * 0.08; sc = 0.95; extra += `<g opacity="${0.55 + 0.45 * Math.sin(t * 2)}">${emoji(sz * 0.45, -sz * 0.45 - ((t * 25) % 40), '💤', sz * 0.34)}</g>`; }
      else if (act === 'hide') op = 0.3 + 0.7 * Math.abs(Math.sin(t * 1.2));
      else if (act === 'wave') rot = Math.sin(ph * 8) * 12;
      else if (act === 'spin') rot = (t * 360) % 360;
      else { by = Math.sin(ph * 2.2) * sz * 0.015; rot = Math.sin(ph * 2) * 3; }
      if (b3) {  // 3B modelde hareket karelerin içinde çizili: ek zıplatma/sallama yapılmaz (yalnız saplanma, çekme, sallanma, dönme, uçma kalır)
        if (!['stuck', 'shake', 'spin', 'fly'].includes(act)) { by = 0; if (!(isV && act === 'pull')) rot = 0; }
        sc = 1;
      }
      if (a0.hidden && st.t0 > seg.start && ax > .02 && ax < .98 && k > 0) extra += EF.patlama(t - tG, sz * .62, 12, i + 1);
      if (talking === i && !b3) { by -= Math.abs(Math.sin(t * 10)) * sz * 0.04; sc *= 1.04; }
      const px = VERT ? Math.min(W - sz * 0.42, Math.max(sz * 0.42, SX + (ax - 0.5) * SW)) : SX + (ax - 0.5) * SW, py = y + (ay - 0.5) * STAGE.h + (VERT ? 240 : 0);
      if (op > 0.3) (seg._pos || (seg._pos = {}))[i] = [px, py, sz * k];
      (seg._dir || (seg._dir = {}))[i] = { right: R0 !== st.flip, tow: st.tow, by, rot, isV, sz: sz * k };
      s += `<g transform="translate(${px},${py}) scale(${k})" opacity="${op}">${b3 ? '' : `<ellipse cy="${sz * (isV ? 0.52 : 0.48)}" rx="${sz * (isV ? 0.62 : 0.36)}" ry="${sz * 0.07}" fill="#000" opacity="${act === 'fly' ? 0.07 : 0.16}"/>`}
        <g transform="translate(0,${by}) rotate(${rot}) scale(${sc * (st.flip ? -1 : 1)},${sc})">${HEROES.has(a0.e) ? HEROES.draw(a0.e, sz, { t: ph, act: moving && act === 'idle' ? 'walk' : act, talk: talking === i }) : emoji(0, 0, a0.e, sz)}</g>${extra}</g>`;
      // konuşma balonu (say)
      const sy = st.say;
      if (sy && t >= sy.a && t < sy.b) {
        const kk = pop(t, sy.a, 0.3), fz = VERT ? 48 : 46, bw2 = Math.max(220, [...sy.txt].length * fz * 0.56 + 70);
        const bx2 = Math.min(W - bw2 / 2 - 20, Math.max(bw2 / 2 + 20, px)), by2 = EF.ayir([bx2, Math.max(py - sz * 0.62 - 70, sh.sign && !VERT ? y - STAGE.h / 2 + 10 + 150 : 70), bw2, 140], balonlar); balonlar.push([bx2, by2, bw2, 140]);
        s += `<g transform="translate(${bx2},${by2}) scale(${kk})"><rect x="${-bw2 / 2}" y="-52" width="${bw2}" height="104" rx="52" fill="#fff" stroke="#3B1F7A" stroke-width="7"/>
          <path d="M ${px - bx2 - 18} 48 L ${px - bx2} 84 L ${px - bx2 + 22} 48 Z" fill="#fff" stroke="#3B1F7A" stroke-width="7"/><rect x="${px - bx2 - 22}" y="40" width="48" height="14" fill="#fff"/>
          <text y="16" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fz}" fill="#3B1F7A">${esc(sy.txt)}</text></g>`;
      }
    });
    VEH.setSpin(0); VEH.setPose('', 0);
    // Çekme halatı: do={i: dict(tow=j)} → i'nin arka kancasından j'nin önüne kalın halat (untow=1 ile çözülür)
    const P2 = seg._pos || {}, D2 = seg._dir || {};
    Object.keys(D2).forEach(i => {
      const a = D2[i], j = a.tow; if (j === undefined || !P2[i] || !P2[j] || !D2[j]) return;
      const [ix, iy, isz] = P2[i], [jx, jy, jsz] = P2[j], b = D2[j];
      const hx = ix + (a.right ? -1 : 1) * isz * 0.68, hy = iy + a.by + isz * 0.1;
      const fx = jx + (b.right ? 1 : -1) * jsz * 0.62, fy = jy + b.by + jsz * 0.2;
      const sag = Math.max(0, 40 - Math.abs(hx - fx) * 0.05);
      const d = `M ${hx} ${hy} Q ${(hx + fx) / 2} ${(hy + fy) / 2 + sag} ${fx} ${fy}`;
      s += `<path d="${d}" fill="none" stroke="#2D1B69" stroke-width="16" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#C98B4A" stroke-width="9" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#F1C27D" stroke-width="3" stroke-dasharray="10 10" stroke-linecap="round"/>`;
      s += `<circle cx="${hx}" cy="${hy}" r="9" fill="#6B6F7D" stroke="#2D1B69" stroke-width="4"/><circle cx="${fx}" cy="${fy}" r="9" fill="#6B6F7D" stroke="#2D1B69" stroke-width="4"/>`;
    });
  } else if (sh.type === 'snowman') {
    const st = sh.state || {};
    s += `<g transform="translate(${x},${y + 330}) scale(${VERT ? 0.8 : 0.72}) translate(${-x},${-(y + 330)})">${P.snowman(x, y + 330, { buttons: [1, 1, 1].map((v, i) => st.buttons > i ? 1 : 0), nose: st.nose ? 1 : 0, scarf: st.scarf ? 1 : 0, happy: !!st.happy, question: !st.nose })}</g>`;
  }
  if (sh.float) for (let i = 0; i < 6; i++) s += `<g opacity=".85">${emoji(((i * 0.17 + t * 0.03 + rnd(i)) % 1) * W, H * 0.12 + Math.sin(t + i) * 30 + (i % 2) * 80, sh.float[i % sh.float.length], 70)}</g>`;
  return s;
}

// ---------------- Segment çizimleri ----------------
// Sahnedeki araçların o anki hareketi (yol kayması için)
function storyActs(seg, t) {
  const sh = seg.scene.show; if (!sh || sh.type !== 'story') return [];
  return (sh.actors || []).map((a, i) => { let act = a.act || 'idle', moving = false; for (const l of seg.lines) { if (l.start > t) break; const d = l.do && (l.do[i] || l.do[String(i)]); if (!d) continue; if (d.act) act = d.act; moving = (d.to !== undefined || d.toy !== undefined) && t < l.start + (d.dur || (l.end - l.start)); } return { v: VEH.has(a.e), act, moving }; });
}
// Yağmur (kullanıcı, 2026-12-24 sonrası): show.yagmur=True baştan yağar; replikte yagmur=True o cümlede başlatır, yagmur=False dindirir (1,2 sn geçiş)
function yagmurG(seg, t) {
  let g = seg.scene.show && seg.scene.show.yagmur ? 1 : 0;
  for (const l of seg.lines) { if (l.start > t) break; if (l.yagmur === undefined) continue; const k = Math.min(1, (t - l.start) / 1.2), h = l.yagmur ? 1 : 0; g += (h - g) * k; }
  return g;
}
function drawScene(seg, t) {
  const sc = seg.scene;
  const cur = seg.lines.find(l => t >= l.start && t < l.end);
  const song = sc.show && sc.show.type === 'song';
  const fk = filmOf(t);
  // Araç yerinde sürüyorsa yolun çizgileri kayar (yol akıyor hissi)
  const suruyor = storyActs(seg, t).some(a => a.v && a.act === 'drive' && !a.moving); ARKA.setKay(suruyor ? t * W * .42 : 0);
  const yg = yagmurG(seg, t);
  let s = fk ? drawFilm(fk, t) + P.rainfall(W, H, t, yg) : P.background(sc.bg || 'sunburst', W, H, t, C.sunburst);
  if (sc.snow && !fk) s += P.snowfall(W, H, t, 40, 1);
  const storyS = sc.show && sc.show.type === 'story';
  // family=True: OLAY ARKA PLANDA CANLANIR, aile ön planda izler/konuşur (kullanıcı, 2026-12-07: "arka planı daha proaktif kullan")
  const fam = storyS && !!sc.show.family, mas = storyS && !fam;
  if (mas && !fk) s += storyRays(t);
  if (!song && !fk) s += drawShow(seg, t);
  if (mas && !fk && !ARKA.has(ARKA.coz(sc.bg)[0])) s += storyFront(t);  // 3B sahnenin kendi ön planı var
  if (storyS && !fk && (fam ? sc.show.camera === true : sc.show.camera !== false)) s = storyCamera(seg, t, s);
  if (mas && !fk) s += `<rect width="${W}" height="${H}" fill="url(#stVig)"/>`;
  const cheer = seg.lines.some(l => l.answer && t >= l.start && t < l.start + 2.2) || (cur && cur.cheer);
  const singNow = song && (seg.song && seg.song.vocal ? seg.song.vocal.some(v => t >= v[0] - 0.05 && t <= v[1] + 0.05) : (t - seg.start > 3 && seg.end - t > 2));
  if (mas) {
    // Canlandırmada sahne kahramanlarındır: anlatıcı Anne köşede küçük, konuşurken ağzı oynar
    if (sc.show.narrator === true) {
      const nx = VERT ? 120 : 125, ny = VERT ? H - 30 : H - 12, ns = VERT ? 0.42 : 0.5, talk = cur && cur.who === 'anne';
      s += `<g transform="translate(${nx},${ny}) scale(${ns})">${C.anne({ talk: !!talk, mood: 'smile', armL: 150, armR: 60 })}</g>`;
    }
  } else if (fam && famMode(seg) !== 'all') {
    // Yer yoksa yalnızca anlatıcı Anne köşede (kullanıcı, 2026-12-07); konuşurken ağzı oynar
    const side = famMode(seg), talk = cur && cur.who === 'anne', ns = VERT ? 0.42 : 0.5;
    const nx = side === 'right' ? W - (VERT ? 120 : 125) : (VERT ? 120 : 125), ny = VERT ? H - 30 : H - 12;
    s += `<g transform="translate(${nx},${ny}) scale(${side === 'right' ? -ns : ns},${ns})">${C.anne({ talk: !!talk, mood: 'smile', armL: 150, armR: 60 })}</g>`;
  } else
  s += drawCast(sc.cast || ['baba', 'anne', 'ada', 'uras'], t, cur && cur.who, { winter: sc.bg === 'winter' || sc.winter, dance: song, sing: singNow, cheer, small: fam });

  if (song) {
    const sg = seg.song || {};
    const singing = sg.vocal ? sg.vocal.some(v => t >= v[0] - 0.05 && t <= v[1] + 0.05) : (t - seg.start > 3 && seg.end - t > 2);
    // Karakterlerin ağzından yükselen notalar
    if (singing) slots(sc.cast || ['baba', 'anne', 'ada', 'uras']).forEach((p2, j) => {
      const headY = p2.y - (ADULT[p2.who] ? 760 : 560) * p2.s;
      for (let q = 0; q < 2; q++) {
        const k = ((t * 0.9 + j * 0.37 + q * 0.5) % 1);
        s += `<g opacity="${1 - k}">${emoji(p2.x + (p2.x < W / 2 ? 1 : -1) * (60 + 70 * k) + Math.sin(t * 5 + q) * 12, headY - 40 - 200 * k, q ? '🎶' : '🎵', 52)}</g>`;
      }
    });
    if (sc.show.float) for (let j = 0; j < 8; j++) s += emoji(((j * 0.13 + t * 0.04 + rnd(j)) % 1) * W, H * (VERT ? 0.42 : 0.4) + Math.sin(t * 2 + j) * 60 + (j % 3) * 60, sc.show.float[j % sc.show.float.length], 90);
    // Karaoke: duyulan sözler (kelime kelime renklenir); zamanlama yoksa sözler eşit aralıkla
    let words = null, line = '';
    if (sg.flow && sg.flow.length) {
      const f = sg.flow.find(x => t >= x.start - 0.4 && t <= x.end + 0.8) || null;
      if (f) words = f.words;
    } else {
      const lyr = sc.show.lyrics || [], n = lyr.length, d = (seg.end - seg.start) / Math.max(1, n);
      line = lyr[Math.min(n - 1, Math.floor((t - seg.start) / d))] || '';
    }
    const bw = VERT ? W * 0.92 : W * 0.74, bx = VERT ? W / 2 : W / 2 + 110, by = VERT ? 560 : 120, fz = VERT ? 50 : 60;
    let txt = '';
    if (words) txt = words.map(([wt, w]) => `<tspan fill="${t >= wt ? '#E8457B' : '#3B1F7A'}">${esc(w)} </tspan>`).join('');
    else txt = esc(line || (sg.flow ? '🎶 Hadi dans et! 🎶' : ''));
    s += `<g transform="translate(${bx},${by})"><rect x="${-bw / 2}" y="-66" width="${bw}" height="132" rx="66" fill="#fff" opacity=".95" stroke="#E8457B" stroke-width="8"/>
      ${emoji(-bw / 2 + 70, 0, '🎤', 60)}<text y="22" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fz}" fill="#3B1F7A">${txt}</text></g>`;
    // İzleyiciye çağrı
    const pk = 1 + 0.06 * Math.sin(t * 6);
    s += `<g transform="translate(${VERT ? W / 2 : W / 2 + 110},${VERT ? 690 : 245}) scale(${pk})">${pill(0, 0, Y.soyle, VERT ? 46 : 44, '#2FB86B')}</g>`;
  }
  return s;
}
function famMode(seg) {
  // Olay sahnesinde aile: family=True → olay ortaya sığıyorsa küçük aile kenarlarda ('all'); araçlar/hayvanlar kenarlara
  // taşıyorsa yalnızca Anne köşede ('left'|'right'). family="anne" ya da family="all" ile elle seçilir.
  if (seg._fam) return seg._fam;
  const sh = seg.scene.show, xs = [];
  (sh.actors || []).forEach((a, i) => { if (!a.hidden) xs.push(a.x ?? 0.5);
    seg.lines.forEach(l => { const d = l.do && (l.do[i] || l.do[String(i)]); if (d) { if (d.to !== undefined && !d.exit) xs.push(d.to); if (d.x !== undefined) xs.push(d.x); } }); });
  const lo = Math.min(...xs, 0.5), hi = Math.max(...xs, 0.5);
  let m = sh.family === 'all' ? 'all' : (sh.family === 'anne' || lo < 0.17 || hi > 0.85) ? 'anne' : 'all';
  if (m === 'anne') m = (lo < 0.3 && hi <= 0.75) ? 'right' : 'left';
  return (seg._fam = m);
}
function storyRays(t) {
  // Masal sahnesi: güneşten süzülen yumuşak ışık huzmeleri (derinlik ve sıcaklık)
  const sx = W * 0.82, sy = -H * 0.1;
  let s = `<defs><linearGradient id="stRay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8D0" stop-opacity=".55"/><stop offset="1" stop-color="#FFF8D0" stop-opacity="0"/></linearGradient>
    <radialGradient id="stVig" cx=".5" cy=".5" r=".75"><stop offset=".62" stop-color="#1B0F3A" stop-opacity="0"/><stop offset="1" stop-color="#1B0F3A" stop-opacity=".38"/></radialGradient></defs><g opacity=".75">`;
  for (let i = 0; i < 6; i++) {
    const a = (100 + i * 14 + Math.sin(t * 0.3 + i) * 2) * Math.PI / 180, w = 0.05 + (i % 3) * 0.025, L = H * 1.6;
    s += `<path d="M ${sx} ${sy} L ${sx + Math.cos(a - w) * L} ${sy + Math.sin(a - w) * L} L ${sx + Math.cos(a + w) * L} ${sy + Math.sin(a + w) * L} Z" fill="url(#stRay)" opacity="${0.35 + 0.25 * Math.sin(t * 0.7 + i * 1.7)}"/>`;
  }
  return s + '</g>';
}
function storyFront(t) {
  // Ön plan: köşelerde çalılar, çiçekler ve çimen tutamları (sahneye derinlik verir)
  let s = '';
  const bush = (x, y, k, c1, c2) => `<g transform="translate(${x},${y}) scale(${k})">${[[-90, 10, 80], [-20, -20, 95], [60, 5, 85], [130, 25, 60]].map(([a, b, r]) => `<circle cx="${a}" cy="${b}" r="${r}" fill="${c1}"/>`).join('')}${[[-60, -20, 30], [10, -60, 32], [80, -30, 26]].map(([a, b, r]) => `<circle cx="${a}" cy="${b}" r="${r}" fill="${c2}" opacity=".5"/>`).join('')}</g>`;
  const flower = (x, y, c) => `<g transform="translate(${x},${y + Math.sin(t * 2 + x) * 3})">${[0, 72, 144, 216, 288].map(a => `<ellipse cx="0" cy="-11" rx="7" ry="11" fill="${c}" transform="rotate(${a})"/>`).join('')}<circle r="7" fill="#FFD23F"/></g>`;
  s += bush(-40, H + 30, VERT ? 1.3 : 1.25, '#2E8B3E', '#7CD36A') + bush(W + 60, H + 50, VERT ? 1.2 : 1.1, '#2B7F38', '#7CD36A');
  s += flower(150, H - 120, '#FF7BAC') + flower(230, H - 70, '#FFFFFF') + flower(W - 180, H - 110, '#B58CFF') + flower(W - 260, H - 60, '#FF7BAC');
  for (let i = 0; i < 18; i++) { const x = (i * 113 + 40) % W, h = 22 + (i % 4) * 8, sw = Math.sin(t * 1.6 + i) * 4;
    s += `<path d="M ${x - 8} ${H} Q ${x - 6 + sw} ${H - h} ${x - 2 + sw * 1.4} ${H - h - 8} Q ${x} ${H - h / 2} ${x + 6} ${H} Z" fill="#3E9E46" opacity=".9"/>`; }
  return s;
}
function storyCamera(seg, t, inner) {
  // Sinematik kamera (örnek masal videoları gibi): konuşan/hareket eden kahramana yakın plan, diğer cümlelerde geniş plan
  // ve yavaş yaklaşma; replik değişiminde 0.6 sn yumuşak geçiş. Kahraman yürürken kamera onu takip eder.
  const L = seg.lines, ci = L.findIndex(l => t >= l.start && t < l.end), pos = seg._pos || {};
  const focus = l => {
    if (!l) return null;
    if (l.cam === 'wide') return null;
    if (l.actor !== undefined && pos[l.actor]) return l.actor;
    const d = l.do || {};
    if (Object.values(d).filter(q => q.say).length > 1 || Object.values(d).filter(q => q.to !== undefined).length > 2) return null;  // çok kişi konuşuyor/yürüyor: geniş plan
    const k = Object.keys(d).find(j => pos[j] && d[j].say) ?? Object.keys(d).find(j => pos[j] && d[j].act && d[j].act !== 'idle');  // önce konuşan
    return k !== undefined ? k : (Object.keys(d).find(j => pos[j]) ?? null);
  };
  const camOf = (idx) => {
    const l = L[idx], f = focus(l);
    if (f === null || f === undefined) {
      const pr = l ? Math.min(1, Math.max(0, (t - l.start) / Math.max(1, l.end - l.start))) : 0;
      return [W / 2, H / 2, 1.0 + 0.05 * pr];
    }
    const [px, py, sz] = pos[f], Z = (l.zoom || (VERT ? 1.25 : 1.35));
    return [px, py - sz * 0.15, Z];
  };
  if (ci < 0) return inner;
  let [cx, cy, Z] = camOf(ci);
  const e = Math.min(1, (t - L[ci].start) / 0.8), k = e * e * (3 - 2 * e);
  if (ci > 0 && k < 1) { const [ax, ay, az] = camOf(ci - 1); const q = EF.kamera([ax, ay, W / az], [cx, cy, W / Z], k); cx = q[0]; cy = q[1]; Z = Math.max(1, W / q[2]); }
  // sahnenin ilk saniyesi geniş plandan açılır
  const e0 = Math.min(1, (t - seg.start) / 0.8);
  Z = 1 + (Z - 1) * e0;
  cx = Math.min(W - W / (2 * Z), Math.max(W / (2 * Z), cx));
  cy = Math.min(H - H / (2 * Z), Math.max(H / (2 * Z), cy));
  return `<g transform="translate(${W / 2 - Z * cx},${H / 2 - Z * cy}) scale(${Z})">${inner}</g>`;
}
function drawStoryTitle(seg, t) {
  // Masal bölüm geçişi: sahnenin kendi arka planı üstünde bölüm adı ve kahraman (kitap/sayfa yok)
  const k = pop(t, seg.start + 0.05, 0.45);
  let s = P.background(seg.bg || 'park', W, H, t, C.sunburst) + `<rect width="${W}" height="${H}" fill="#2D1B69" opacity=".25"/>`;
  const lines = wrap(seg.title, VERT ? 12 : 18);
  if (seg.emoji) s += `<g transform="translate(${W / 2},${H / 2 - (VERT ? 260 : 190)}) scale(${k}) rotate(${Math.sin(t * 4) * 8})">${emoji(0, 0, seg.emoji, VERT ? 230 : 200)}</g>`;
  s += `<g transform="translate(${W / 2},${H / 2 + (VERT ? 40 : 60) - (lines.length - 1) * 65}) scale(${k})">` + lines.map((ln, i) => bubble(0, 45 + i * 140, ln, VERT ? 110 : 120)).join('') + '</g>';
  return s + logo(40, 34);
}
function drawChapter(seg, t) {
  if (seg.style === 'story') return drawStoryTitle(seg, t);
  const k = pop(t, seg.start + 0.1, 0.5);
  let s = C.sunburst(W, H, W / 2, H / 2);
  const lines = wrap(seg.title, VERT ? 12 : 18);
  s += `<g transform="translate(${W / 2},${H / 2 - (lines.length - 1) * 65}) scale(${k})">`;
  if (seg.emoji) s += `<g transform="translate(0,${-(VERT ? 300 : 230)}) rotate(${Math.sin(t * 4) * 8})">${emoji(0, 0, seg.emoji, 170)}</g>`;
  lines.forEach((ln, i) => { s += bubble(0, 45 + i * 140, ln, VERT ? 120 : 130); });
  s += `</g>${logo(40, 34)}`;
  return s;
}
function drawIntro(seg, t) {
  let s = C.sunburst(W, H, W / 2, H * 0.45);
  s += drawCast(['baba', 'anne', 'ada', 'uras'], t, null, { cheer: t - seg.start > 0.8 });
  const k = pop(t, seg.start + 0.3, 0.6);
  s += `<g transform="translate(${W / 2},${VERT ? 520 : 300}) scale(${k * (VERT ? 1.6 : 1.9)})">${logo(-150, -46)}</g>`;
  const k2 = pop(t, seg.start + 1.6, 0.5);
  const tl = wrap(seg.title || '', VERT ? 18 : 30).slice(0, 2);
  tl.forEach((ln, i) => { s += `<g transform="translate(${W / 2},${(VERT ? 760 : 500) + i * 90}) scale(${k2})">${bubble(0, 0, ln, VERT ? 70 : 76)}</g>`; });
  return s;
}
function drawOutro(seg, t) {
  // Kapanış: Ada "abone olmayı ve beğenmeyi unutmayın" der; el işareti önce ABONE OL'a, sonra BEĞEN'e basar
  let s = C.sunburst(W, H, W / 2, H * 0.45);
  const adaTalk = seg.ada && t >= seg.ada[0] && t <= seg.ada[1];
  const k = pop(t, seg.start + 0.15, 0.5);
  // Diğer karakterler arkada el sallar, Ada önde ve büyük
  const back = VERT ? [['baba', 170, 1720, 0.55], ['anne', 910, 1720, 0.55], ['uras', 330, 1800, 0.62]] : [['baba', 200, 1070, 0.62], ['anne', 1720, 1070, 0.62], ['uras', 430, 1080, 0.7]];
  back.forEach(([who, x, y, sc], i) => {
    const by = 0;
    s += `<g transform="translate(${x},${y + by}) scale(${sc})">${DRAW[who]({ mood: 'happy', joy: true })}</g>`;
  });
  const ax = VERT ? 700 : 760, ay = VERT ? 1820 : 1120, asc = VERT ? 0.95 : 1.05;
  const amood = adaTalk ? (Math.floor(t * 9) % 2 ? 'talk' : 'happy') : 'happy';
  s += `<g transform="translate(${ax},${ay}) scale(${asc})">${C.ada({ talk: !!adaTalk, mood: amood, armL: 30, armR: 140 })}</g>`;
  // Başlık
  s += `<g transform="translate(${W / 2},${VERT ? 330 : 150}) scale(${k})">${bubble(0, 0, Y.son1, VERT ? 72 : 96)}${bubble(0, VERT ? 96 : 112, Y.son2, VERT ? 72 : 96)}</g>`;
  // Düğmeler
  const subDone = seg.subscribe && t >= seg.subscribe, likeDone = seg.like && t >= seg.like;
  const bx = VERT ? W / 2 : 1300, sy = VERT ? 700 : 470, ly = VERT ? 900 : 680, bs = VERT ? 1.0 : 1.1;
  const press = tc => (tc && t >= tc && t < tc + 0.25) ? 0.9 : 1;
  const subK = pop(t, seg.start + 0.3, 0.45) * press(seg.subscribe), likeK = pop(t, seg.start + 0.5, 0.45) * press(seg.like);
  s += `<g transform="translate(${bx},${sy}) scale(${subK * bs})"><rect x="${subDone ? -390 : -330}" y="-75" width="${subDone ? 780 : 660}" height="150" rx="75" fill="${subDone ? '#8E8E99' : '#E62117'}" stroke="#fff" stroke-width="10"/>
    <g transform="translate(${subDone ? -300 : -235},0)"><rect x="-48" y="-34" width="96" height="68" rx="18" fill="#fff"/><path d="M -14 -20 L 22 0 L -14 20 Z" fill="${subDone ? '#8E8E99' : '#E62117'}"/></g>
    <text x="${subDone ? 55 : 40}" y="20" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${subDone ? 54 : 64}" fill="#fff">${subDone ? Y.oldu : Y.abone}</text></g>`;
  s += `<g transform="translate(${bx},${ly}) scale(${likeK * bs})"><rect x="-260" y="-70" width="520" height="140" rx="70" fill="${likeDone ? '#3A8EEB' : '#fff'}" stroke="${likeDone ? '#fff' : '#3A8EEB'}" stroke-width="10"/>
    ${emoji(-150, 0, '👍', 80)}<text x="${TL.dil ? 70 : 50}" y="22" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${TL.dil ? 52 : 64}" fill="${likeDone ? '#fff' : '#3A8EEB'}">${Y.begen}</text></g>`;
  // El işareti: başlangıçtan ABONE OL'a, oradan BEĞEN'e gider ve basar
  if (seg.subscribe) {
    const h0 = [bx + 420, (VERT ? 1300 : 1000)], h1 = [bx + 120, sy + 40], h2 = [bx + 100, ly + 40];
    let hx, hy;
    if (t < seg.subscribe) { const q = ease((t - seg.start - 0.4) / Math.max(0.3, seg.subscribe - seg.start - 0.4)); hx = lerp(h0[0], h1[0], q); hy = lerp(h0[1], h1[1], q); }
    else if (t < seg.like) { const q = ease((t - seg.subscribe - 0.3) / Math.max(0.3, seg.like - seg.subscribe - 0.3)); hx = lerp(h1[0], h2[0], q); hy = lerp(h1[1], h2[1], q); }
    else { const q = ease((t - seg.like - 0.6) / 0.8); hx = lerp(h2[0], h0[0], q); hy = lerp(h2[1], h0[1], q); }
    s += emoji(hx, hy + 40, '👆', 120);
    [seg.subscribe, seg.like].forEach((tc, i) => {  // basınca halka
      if (t >= tc && t < tc + 0.5) { const q = (t - tc) / 0.5; s += `<circle cx="${i ? h2[0] : h1[0]}" cy="${(i ? h2[1] : h1[1]) - 20}" r="${30 + q * 90}" fill="none" stroke="#FFE27A" stroke-width="${10 * (1 - q)}"/>`; }
    });
  }
  if (likeDone) s += P.confetti(W, H, t, seg.like, 40);
  return s + logo(40, 34);
}


// Abone ol / beğen hatırlatması (sol üst, küçük): parmak önce ABONE OL'a, sonra 👍'e basar. TL.promo = [başlangıç sn, ...]
// Sesleri build.py ekler (basışta "pop", beğenide "ding"). Süre 5 sn.
const PROMO_LEN = 5.0;
function drawPromo(t) {
  const p0 = (TL.promo || []).find(a => t >= a && t < a + PROMO_LEN);
  if (p0 === undefined) return '';
  const u = t - p0, tSub = 1.5, tLike = 2.9;
  const inK = ease(u / 0.35) * (u > PROMO_LEN - 0.4 ? clamp((PROMO_LEN - u) / 0.4) : 1);
  const sc = (VERT ? 1.05 : 0.9) * inK, x0 = VERT ? (W - 586 * sc) / 2 : 40, y0 = VERT ? 620 : 130;   // dikeyde üst boş bant: altta sahne ve konuşanlar var (2026-12-28 denetçi)
  const subDone = u >= tSub, likeDone = u >= tLike;
  const press = tc => (u >= tc && u < tc + 0.2) ? 0.88 : 1;
  const ring = subDone ? Math.sin((u - tSub) * 28) * 18 * Math.max(0, 1 - (u - tSub) / 1.2) : 0;
  let s = `<g transform="translate(${x0},${y0}) scale(${sc})">`;
  // ABONE OL düğmesi (genişlik 440 / basılınca 500)
  const bw = subDone ? 500 : 440;
  s += `<g transform="translate(${bw / 2},50) scale(${press(tSub)})"><rect x="${-bw / 2}" y="-46" width="${bw}" height="92" rx="46" fill="${subDone ? '#8E8E99' : '#E62117'}" stroke="#fff" stroke-width="7"/>
    <g transform="translate(${-bw / 2 + 58},0)"><rect x="-30" y="-21" width="60" height="42" rx="12" fill="#fff"/><path d="M -9 -12 L 14 0 L -9 12 Z" fill="${subDone ? '#8E8E99' : '#E62117'}"/></g>
    <text x="${subDone ? 8 : 4}" y="14" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${subDone ? 36 : 42}" fill="#fff">${subDone ? Y.olduk : Y.abonek}</text>
    <g transform="translate(${bw / 2 - 48},0) rotate(${ring})">${emoji(0, 0, '🔔', 44)}</g></g>`;
  // BEĞEN düğmesi
  const lx = bw + 70;
  s += `<g transform="translate(${lx},50) scale(${press(tLike)})"><circle r="46" fill="${likeDone ? '#3A8EEB' : '#fff'}" stroke="${likeDone ? '#fff' : '#3A8EEB'}" stroke-width="7"/>${emoji(0, 0, '👍', 50)}</g>`;
  // Parmak: aşağıdan gelir, ABONE OL'a basar, sonra 👍'e
  const hA = [380, 280], hB = [200, 85], hC = [lx, 85];
  let hx, hy;
  if (u < tSub) { const q = ease((u - 0.3) / (tSub - 0.3)); hx = lerp(hA[0], hB[0], q); hy = lerp(hA[1], hB[1], q); }
  else if (u < tLike) { const q = ease((u - tSub - 0.25) / (tLike - tSub - 0.25)); hx = lerp(hB[0], hC[0], q); hy = lerp(hB[1], hC[1], q); }
  else { const q = ease((u - tLike - 0.6) / 0.8); hx = lerp(hC[0], hA[0], q); hy = lerp(hC[1], hA[1] + 60, q); }
  const dip = [tSub, tLike].some(tc => u >= tc - 0.08 && u < tc + 0.15) ? 10 : 0;
  s += emoji(hx, hy + 46 + dip, '👆', 92);
  [[tSub, hB], [tLike, hC]].forEach(([tc, h]) => { if (u >= tc && u < tc + 0.45) { const q = (u - tc) / 0.45; s += `<circle cx="${h[0]}" cy="${h[1] - 32}" r="${18 + q * 60}" fill="none" stroke="#FFE27A" stroke-width="${8 * (1 - q)}"/>`; } });
  return s + '</g>';
}

// ---------------- Film katmanı (engine/yonetmen.js) ----------------
// Sahne ve oyuncular 3B motorda çizildi; burada yalnız üstüne gelenler var: başlık, tabela, konuşma balonu, efekt, 3B modeli olmayan nesneler.
const YON = require('./yonetmen.js');
let FILM = null, FTMP = null;
const filmOf = t => { if (!FILM) return null; const f = Math.round(t * FPS); return FILM.find(x => f >= x.f0 && f < x.f1) || null; };
const filmDosya = t => (filmOf(t) ? path.join(FTMP, String(Math.round(t * FPS)).padStart(6, '0') + '.jpg') : null);
function filmBaslik(kart, t) {  // kelimeler gökyüzünde sırayla yerine oturur, kamera inerken yukarı süzülüp gider
  const u = t - kart.start, D = kart.end - kart.start, cik = clamp((u - D + .45) / .45), L2 = wrap(kart.title, VERT ? 12 : 18), y0 = H * (VERT ? .40 : .46) - (L2.length - 1) * 65; let n = 0;
  let s = `<g transform="translate(0,${(-H * .22 * cik * cik).toFixed(1)})" opacity="${(1 - cik).toFixed(3)}">`;
  if (kart.emoji) s += `<g transform="translate(${W / 2},${y0 - (VERT ? 230 : 150)}) scale(${EF.yay(u - .05)})">${emoji(0, 0, kart.emoji, VERT ? 230 : 190)}</g>`;
  L2.forEach((ln, i) => { const k = EF.yay(u - .16 - .11 * n++); s += `<g transform="translate(${W / 2},${y0 + 60 + i * 140 + (1 - Math.min(1, k)) * 60}) scale(${k})">${bubble(0, 45, ln, VERT ? 110 : 124)}</g>`; });
  return s + '</g>';
}
function drawFilm(x, t) {
  const f = Math.round(t * FPS) - x.f0, seg = x.seg, sh = seg.scene.show, { O, S } = x.oy, K = x.kam[f], prj = p => { const q = YON.izdus(K, p, W); return [q[0], H / 2 + q[1], q[2]]; };
  if (x.kart && t < x.kart.end) return filmBaslik(x.kart, t);
  let s = ''; const kutular = [], bal = [];
  O.forEach((o, i) => {
    const q = S[i][f]; if (q.k < .05) return; const bas = prj([q.wx, q.wy + q.boy, q.wz]), orta = prj([q.wx, q.wy + q.boy * .5, q.wz]), sz = q.boy * orta[2]; if (!isFinite(sz) || orta[2] <= 0) return;
    let e = '';
    if (!o.b3) e += `<g transform="translate(${orta[0].toFixed(1)},${orta[1].toFixed(1)}) scale(${q.k})"><ellipse cy="${sz * .5}" rx="${sz * .34}" ry="${sz * .06}" fill="#1B1030" opacity=".18"/>${emoji(0, 0, o.a0.e, sz)}</g>`;
    if (o.a0.hidden && q.girdi >= 0 && q.girdi < .8 && Math.abs(q.wx) < 4.6) e += `<g transform="translate(${orta[0]},${orta[1]})">${EF.patlama(q.girdi, sz * .62, 12, i + 1)}</g>`;
    if (['happy', 'cheer', 'jump'].includes(q.act) && q.h === 'joy') e += `<g transform="translate(${orta[0]},${orta[1]})">${EF.isilti(t, sz, i)}</g>`;
    if (q.act === 'sleep') for (let j = 0; j < 3; j++) { const u = (t * .38 + j / 3) % 1; e += `<text x="${bas[0] + sz * (.18 + .30 * u)}" y="${bas[1] - sz * .45 * u}" font-family="Pitis" font-weight="700" font-size="${sz * (.12 + .10 * u)}" fill="#fff" stroke="#5B4BC4" stroke-width="${sz * .022}" paint-order="stroke" opacity="${Math.sin(Math.PI * u).toFixed(2)}">Z</text>`; }
    if ((q.h === 'run' || q.h === 'drive') && q.hiz > .6) for (let j = 0; j < 4; j++) { const u = (t * 2.1 + j / 4) % 1, p = prj([q.wx - q.yon * (.45 * q.boy + u * .7), q.wy + .06 + .28 * u, q.wz + .1]); e += `<circle cx="${p[0]}" cy="${p[1]}" r="${q.boy * (.05 + .13 * u) * p[2]}" fill="#FFF6E2" opacity="${(.42 * (1 - u)).toFixed(2)}" filter="url(#tozB)"/>`; }
    if (q.act === 'tired' || q.act === 'sad') { const u = (t * .8) % 1; e += `<path transform="translate(${bas[0] + sz * .20 * Math.sign(q.yaw || 1)},${bas[1] + sz * (.18 + .22 * u)}) scale(${sz * .004})" d="M0 -14 Q11 2 8 9 A9 9 0 1 1 -8 9 Q-11 2 0 -14Z" fill="#7CCBFF" stroke="#fff" stroke-width="3" opacity="${(1 - u * u).toFixed(2)}"/>`; }
    if (q.say && t >= q.say.a && t < q.say.b - .4 && /^(h+[uü]{2,}|f+[uü]{1,}|püf|üf)/i.test(q.say.txt)) for (let j = 0; j < 7; j++) {  // üfleme: ağızdan çıkan rüzgâr çizgileri
      const u = ((t - q.say.a) * 1.15 + j / 7) % 1, uz = 3.4, yy = q.wy + q.boy * .60 + (j - 3) * .11 * (.4 + 1.6 * u), x0 = q.wx + q.yon * (.5 * q.boy + uz * Math.max(0, u - .22)), x1 = q.wx + q.yon * (.5 * q.boy + uz * u), a = prj([x0, yy, q.wz + .25]), b = prj([(x0 + x1) / 2, yy + .10 * Math.sin(j * 2 + t * 9), q.wz + .25]), c = prj([x1, yy, q.wz + .25]);
      e += `<path d="M ${a[0]} ${a[1]} Q ${b[0]} ${b[1]} ${c[0]} ${c[1]}" fill="none" stroke="#fff" stroke-width="${(.055 * c[2] * (1 - .5 * u)).toFixed(1)}" stroke-linecap="round" opacity="${(.85 * Math.sin(Math.PI * u)).toFixed(2)}"/>`; }
    s += e; if (Math.abs(q.wx) < 5.5) kutular.push([i, bas, sz]);
  });
  // Çekme halatı
  O.forEach((o, i) => { let j; for (const l of seg.lines) { if (l.start > t) break; const d = l.do && (l.do[i] || l.do[String(i)]); if (d && d.tow !== undefined) j = d.tow; if (d && d.untow) j = undefined; } if (j === undefined || !S[j]) return;
    const a = S[i][f], b = S[j][f], p = prj([a.wx - a.yon * a.boy * .85, a.wy + a.boy * .30, a.wz + .25]), r = prj([b.wx + b.yon * b.boy * .85, b.wy + b.boy * .30, b.wz + .25]), d = `M ${p[0]} ${p[1]} Q ${(p[0] + r[0]) / 2} ${(p[1] + r[1]) / 2 + 26} ${r[0]} ${r[1]}`; s += `<path d="${d}" fill="none" stroke="#7A4E26" stroke-width="13" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#E2AE6C" stroke-width="7" stroke-dasharray="12 7" stroke-linecap="round"/>`; });
  // Konuşma balonları: başın üstünde; kadraj darsa yanda
  O.forEach((o, i) => { const q = S[i][f], sy = q.say; if (!sy || t < sy.a || t >= sy.b || q.k < .3) return; const kb = kutular.find(k => k[0] === i); if (!kb) return; const [, bas, sz] = kb;
    const kk = EF.yay(t - sy.a) * (1 - clamp((t - sy.b + .18) / .18)), fz = VERT ? 50 : 54, bw = Math.max(200, [...sy.txt].length * fz * .60 + 76), ust = VERT ? 560 : 78; let bx = bas[0], by = bas[1] - 88;
    if (by < ust) { by = ust; let yon = bas[0] > W * .5 ? -1 : 1; const dolu = y => kutular.some(k => k[0] !== i && O[k[0]].tur === 'hayvan' && (k[1][0] - bas[0]) * y > 0 && Math.abs(k[1][0] - bas[0]) < sz * .52 + bw + 40), sig = y => bas[0] + y * (sz * .30 + bw) > 24 && bas[0] + y * (sz * .30 + bw) < W - 24;
      if (dolu(yon) && !dolu(-yon) && sig(-yon)) yon = -yon;   // balon yandaki kahramanın üstüne düşmez: sözü o söylüyor sanılır
      if (bas[1] < ust + 60) bx = bas[0] + yon * (sz * .52 + bw / 2 + 10); }
    // Kulede altta duran konuşuyorsa balon üsttekinin yüzünü kapatmaz: başın yanına, kadrajın geniş tarafına geçer (kamera kayarken yön değiştirmez)
    const yuk = S.some((r, j) => { const p = r[f]; return j !== i && p.ust && p.k > .3 && p.wy > q.wy + .1 && Math.abs(p.wx - q.wx) < .5; }); let yn = 0;
    if (yuk) { yn = bas[0] > W * .5 ? -1 : 1; bx = bas[0] + yn * (sz * .42 + bw / 2 + 30); by = bas[1] + sz * .24; }
    bx = clamp(bx, bw / 2 + (!VERT && by < 200 ? 310 : 24), W - bw / 2 - 24); by = EF.ayir([bx, by, bw, 116], bal); bal.push([bx, by, bw, 116]); const ux = clamp(bas[0] - bx, -bw / 2 + 60, bw / 2 - 60);
    s += `<g transform="translate(${bx.toFixed(1)},${by.toFixed(1)}) scale(${kk.toFixed(3)})"><g transform="translate(0,7)" opacity=".22"><rect x="${-bw / 2}" y="-52" width="${bw}" height="104" rx="52" fill="#1B1030"/></g><path d="${yn ? `M ${-yn * (bw / 2 - 34)} 14 Q ${-yn * (bw / 2 + 10)} 34 ${-yn * (bw / 2 + 34)} 30 Q ${-yn * (bw / 2 + 14)} 14 ${-yn * (bw / 2 - 22)} -18 Z` : `M ${ux - 24} 40 Q ${ux} 58 ${ux + (bas[0] > bx ? 16 : -16)} 88 Q ${ux + 24} 66 ${ux + 28} 40 Z`}" fill="#fff" stroke="#3B1F7A" stroke-width="7" stroke-linejoin="round"/><rect x="${-bw / 2}" y="-52" width="${bw}" height="104" rx="52" fill="#fff" stroke="#3B1F7A" stroke-width="7"/>${yn ? `<ellipse cx="${-yn * (bw / 2 - 42)}" rx="38" ry="36" fill="#fff"/>` : `<rect x="${ux - 21}" y="34" width="46" height="15" fill="#fff"/>`}<text y="19" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="${fz}" fill="#3B1F7A">${esc(sy.txt)}</text></g>`; });
  if (sh.sign && !VERT) { const u = t - seg.start, k = EF.yay(u - .2) * (1 - clamp((u - 3.2) / .35)); if (k > .01) s += `<g transform="translate(${W / 2},150) scale(${k})">${pill(0, 0, sh.sign, 48, '#8E5CE6')}</g>`; }
  return s;
}

const COVER = require('./cover.js');
function frameSVG(t) {
  HEROES.setTime(t); C.setTime(t);
  // Shorts: ilk 1 saniye "tek karakter + tek kelime" kapak karesi (EP["short"]["cover"])
  if (VERT && TL.cover && t < 1.0) return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${COVER.cover(W, H, { bg: ((TL.segments.find(q => q.scene && q.scene.bg) || {}).scene || {}).bg, ...TL.cover }, t)}</svg>`;
  const seg = TL.segments.find(sg => t >= sg.start && t < sg.end) || TL.segments[TL.segments.length - 1];
  const fk = filmOf(t);
  let s = fk && fk.kart === seg ? drawFilm(fk, t) + logo(VERT ? 30 : 40, VERT ? 32 : 34, VERT ? 0.85 : 0.8) : seg.type === 'scene' ? drawScene(seg, t) : seg.type === 'chapter' ? drawChapter(seg, t) : seg.type === 'intro' ? drawIntro(seg, t) : drawOutro(seg, t);
  if (seg.type === 'scene') s += logo(VERT ? 30 : 40, VERT ? 32 : 34, VERT ? 0.85 : 0.8);
  // Shorts: kanca başlığı + altyazı
  if (VERT && TL.hook && seg.type === 'scene') {
    const hk = TL.hook.split('|');
    s += `<g transform="translate(0,${-8 * Math.abs(Math.sin(t * 3))})">${hk.map((h, i) => bubble(540, 230 + i * 120, h, 100, '#3B1F7A', i * 2)).join('')}</g>`;
    const cur = seg.lines.find(l => t >= l.start && t < l.end);
    if (cur) {
      const nm = { baba: [Y.baba, '#F28C28'], anne: [Y.anne, '#1FB5A6'], ada: ['Ada', '#E24E8E'], uras: ['Uras', '#2F7BD6'] }[cur.who];
      const txt = cur.text.length > 62 ? cur.text.slice(0, 61) + '…' : cur.text;
      const fsz = Math.min(38, Math.floor(740 / (txt.length * 0.52)));
      s += `<g transform="translate(540,${230 + hk.length * 120})"><rect x="-505" y="-50" width="1010" height="100" rx="50" fill="#fff" opacity=".95" stroke="${nm[1]}" stroke-width="7"/>
        <rect x="-495" y="-40" width="160" height="80" rx="40" fill="${nm[1]}"/><text x="-415" y="15" text-anchor="middle" font-family="Pitis" font-weight="700" font-size="40" fill="#fff">${nm[0]}</text>
        <text x="-315" y="15" font-family="Pitis" font-weight="600" font-size="${fsz}" fill="#3B1F7A">${esc(txt)}</text></g>`;
    }
  }
  if (seg.type !== 'outro') s += drawPromo(t);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${s}</svg>`;
}

const FONTS = require('./fonts.js');
const HTML = `<!doctype html><html><head><meta charset="utf-8"><style>
${FONTS.fontCSS()}
body{margin:0;overflow:hidden;background:#000}#film{position:absolute;left:0;top:0;width:${W}px;height:${H}px;display:none}#r{position:absolute;left:0;top:0}</style></head><body><img id="film"><div id="r"></div>
${FONTS.PRELOAD}<svg width="0" height="0" style="position:absolute"><filter id="tozB" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="7"/></filter></svg>${SP.defs(JSON.stringify(TL), { W, H, arka: (w, h) => ARKA.defs(ARKA.bgler(JSON.stringify(TL)), w, h) })}<span style="font-family:'Noto Color Emoji';position:absolute;opacity:0">🚒⛄</span></body></html>`;

async function openPage(browser) {
  const p = await browser.newPage({ viewport: { width: W, height: H } });
  await p.setContent(HTML); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.querySelectorAll('defs image')].map(e => { const i = new Image(); i.src = e.getAttribute('href'); return i.decode().catch(() => {}); })));
  await p.waitForTimeout(200); return p;
}
async function shot(p, t) {
  const d = VERT && TL.cover && t < 1 ? null : filmDosya(t), src = d && fs.existsSync(d) ? 'data:image/jpeg;base64,' + fs.readFileSync(d).toString('base64') : null; if (d && !src) throw new Error('film karesi yok: ' + d);
  await p.evaluate(async q => { const e = document.getElementById('film'); if (!q) { e.style.display = 'none'; return; } e.src = q; await e.decode(); e.style.display = 'block'; }, src);
  await p.evaluate(svg => { document.getElementById('r').innerHTML = svg; }, frameSVG(t)); return p.screenshot({ type: 'jpeg', quality: 90 }); }

async function renderChunk(browser, f0, f1, file) {
  const p = await openPage(browser);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '20', file], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = f0; i < f1; i++) {
    const buf = await shot(p, i / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((i - f0) % 500 === 0) process.stderr.write(`[${path.basename(file)}] ${i - f0}/${f1 - f0}\n`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
}

// Film sahnelerini önce çiz (motor derlenemezse eski katmanlı sahne kullanılır; video yine çıkar)
async function filmHazirla(a, b, isci) {
  if (args.includes('--filmsiz')) return;
  try { FILM = YON.hazirla(TL, W, H); if (!FILM) return; FTMP = fs.mkdtempSync(path.join(os.tmpdir(), 'pitf-')); await YON.ciz(FILM, W, H, a, b, FTMP, isci); }
  catch (e) { console.error('UYARI: film çizilemedi, katmanlı sahne kullanılıyor:', e.message); FILM = null; }
}
process.on('exit', () => { if (FTMP) fs.rmSync(FTMP, { recursive: true, force: true }); });

(async () => {
  if (opt('--film-payi')) {   // ör. --film-payi 0/8: yalnız film parçalarının payını .film önbelleğine çizer
    FILM = YON.hazirla(TL, W, H); if (FILM) await YON.ciz(FILM, W, H, 0, Math.ceil(TL.duration * FPS), null, Math.max(1, os.cpus().length), opt('--film-payi').split('/').map(Number)); process.exit(0);
  }
  const browser = await chromium.launch({ args: ['--disable-checker-imaging'] });  // büyük kareler çözülmeden ekran alınmasın
  if (opt('--frame') !== null) {
    const ft = Math.round(parseFloat(opt('--frame')) * FPS); await filmHazirla(ft, ft + 1, 1);
    const p = await openPage(browser);
    fs.writeFileSync(opt('--png'), await shot(p, parseFloat(opt('--frame'))));
    await browser.close(); return;
  }
  // --aralik 20-45: yalnız bu saniyeler (örnek klip, hızlı kontrol)
  const AR = (opt('--aralik') || '').split('-').map(Number), T0 = AR.length === 2 ? Math.round(AR[0] * FPS) : 0;
  const n = AR.length === 2 ? Math.round((AR[1] - AR[0]) * FPS) : Math.ceil(TL.duration * FPS);
  const K = parseInt(opt('--workers') || Math.max(1, Math.min(6, os.cpus().length)));
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pit-'));
  await filmHazirla(T0, T0 + n, Math.max(1, Math.min(8, os.cpus().length)));
  const parts = [];
  const per = Math.ceil(n / K);
  await Promise.all(Array.from({ length: K }, (_, k) => {
    const f0 = k * per, f1 = Math.min(n, f0 + per); if (f0 >= f1) return null;
    const file = path.join(tmp, `p${k}.mp4`); parts[k] = file;
    return renderChunk(browser, T0 + f0, T0 + f1, file);
  }));
  await browser.close();
  fs.writeFileSync(path.join(tmp, 'list.txt'), parts.filter(Boolean).map(f => `file '${f}'`).join('\n'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), ...(T0 ? ['-ss', String(T0 / FPS)] : []), '-i', TL.audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], { stdio: 'inherit' });
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Bitti:', OUT);
})();
