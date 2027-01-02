"""Bölüm klasöründen zaman çizelgesi ve ses miksajı üretir.

Kullanım: python3 tools/build.py episodes/2026-12-01
Çıktı:    <bölüm>/build/timeline_long.json, mix_long.wav, timeline_short.json, mix_short.wav
"""
import datetime
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 25
# RİTİM (kullanıcı, 2026-12-23: "anlatıcı hızı eskisi gibi kalsın, anlatımlar arasında sessiz boşluk olmasın; ya anlatım ya müzik ya
# hareket olacak; video kısalırsa önemli değil"): ses 1,2 kat; cümleler neredeyse peş peşe; boşlukta müzik yükselir.
SPEECH_TEMPO = 1.03   # kullanıcı, 2026-12-23: 1,2 → 1,14 → %10 daha sakin: 1,03 ("çok iyi, hiç oynama")
HARF_SINIR = 14.4      # saniyede en çok harf: kaydı zaten hızlı olan replik ayrıca hızlandırılmaz ("jet gibi" cümle olmaz)
ARA = 0.79            # iki replik arası nefes payı (kullanıcı 2026-12-23: 0,72'den %10 artırıldı; tüm videolarda sabit)
ARA_EN_COK = 1.00     # "pause" yazılmış olsa da sıradan replikte en uzun ara
SORU_BEKLE = 1.71      # çocuğa soru / "sen de yap" sonrası en uzun bekleme (müzik ve hareket sürer)
YAPIM_SAHNESI = 4.0   # bundan uzun "pause" bilerek konuşmasız hareket sahnesidir (cuma yapımı): kısalmaz
GAP = ARA
CHAPTER_CARD = 1.5  # bölüm başlık kartı
MASAL_KART = 1.2


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def kisa_muzik(src, ep_dir, sn):
    """Açılış/kapanış müziğinin ilk `sn` saniyesi, yumuşak bitişle."""
    out = os.path.join(ep_dir, "build", f"jingle_{sn}.wav")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"atrim=0:{sn},afade=t=out:st={sn - 0.8:.2f}:d=0.8", "-ar", "44100", out])
    return out


def trim(src, dst):
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                               "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,"
                               "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
                               # replik içindeki susma en çok 0,45 sn: anlatıcının nefesi ve "Bir... iki... üç!" gerilimi kalır
                               "silenceremove=stop_periods=-1:stop_duration=0.45:stop_threshold=-40dB:stop_silence=0.45",
                               "-ar", "44100", "-ac", "1", dst])
    return dst


SFX = {
    "whoosh": "aevalsrc='0.25*sin(2*PI*(200+900*t)*t)*exp(-3*t)*(1-exp(-30*t))':d=0.7:s=44100",
    "pop": "aevalsrc='0.45*sin(2*PI*(300+2200*t)*t)*exp(-25*t)':d=0.18:s=44100",
    "tick": "aevalsrc='0.35*sin(2*PI*1200*t)*exp(-40*t)':d=0.12:s=44100",
    "ding": "aevalsrc='0.3*(sin(2*PI*1318*t)+0.6*sin(2*PI*1975*t))*exp(-5*t)':d=0.9:s=44100",
    "click": "aevalsrc='0.5*sin(2*PI*2600*t)*exp(-90*t)+0.3*sin(2*PI*900*t)*exp(-60*t)':d=0.08:s=44100",
    "bell": "aevalsrc='0.22*(sin(2*PI*1568*t)+0.7*sin(2*PI*2093*t)+0.4*sin(2*PI*2637*t))*exp(-4*t)*(1+0.5*sin(2*PI*18*t))':d=1.0:s=44100",
}


# ElevenLabs'ten üretilmiş gerçek sesler (assets/sfx/<ad>.mp3, tek seferlik üretildi, her bölümde kullanılır)
SFX_DIR = os.path.join(ROOT, "assets/sfx")
ANIMAL_SND = {"🐄": "cow", "🐮": "cow", "🐑": "sheep", "🐏": "sheep", "🐶": "dog", "🐕": "dog", "🐱": "cat", "🐈": "cat",
              "🐓": "rooster", "🐔": "hen", "🦆": "duck", "🦁": "lion", "🐸": "frog", "🐝": "bee", "🦉": "owl",
              "🐴": "horse", "🐎": "horse", "🐥": "chicks", "🐤": "chicks", "🐣": "chicks", "🐺": "wolf",
              # 3B kahramanlar (assets/sprites3d): sahneye girince ya da konuşunca kendi gerçek sesi
              "@inek": "cow", "@kuzu": "sheep", "@kopek": "dog", "@kedi": "cat", "@horoz": "rooster", "@tavuk": "hen", "@ordek": "duck", "@aslan": "lion",
              "@kurbaga": "frog", "@ari": "bee", "@baykus": "owl", "@at": "horse", "@civciv": "chicks", "@karga": "crow", "@kurt": "wolf"}
AMB = {"winter": "amb_winter", "snow": "amb_winter", "park": "amb_forest", "farm": "amb_forest", "forest": "amb_forest",
       "garden": "amb_forest", "night": "amb_forest", "meadow": "amb_forest", "village": "amb_forest", "road": "amb_city", "city": "amb_city"}


VEH_NAMES = set(re.findall(r"^  (\w+): \(", open(os.path.join(ROOT, "engine/vehicles.js")).read(), re.M))


def has_sfx(k):
    return os.path.exists(os.path.join(SFX_DIR, k + ".mp3"))


def story_amb(sc, a, b):
    k = AMB.get(sc.get("bg") or "park")
    return [(k, a, b)] if k and os.path.exists(os.path.join(SFX_DIR, k + ".mp3")) and b - a > 2 else []


def story_sfx(scene, lines):
    """Masal canlandırması: harekete göre ses (koşu, tavşan zıplaması, kaplumbağa adımı, horlama, alkış, sihir),
    hayvan sahneye girince ya da konuşunca kendi sesi; replik bayrağı "sfx": "owl" ya da do{..., snd="frog"} elle ekler."""
    actors = (scene.get("show") or {}).get("actors") or []
    out, heard = [], set()
    for ln in lines:
        a, b = ln["start"], ln["end"]
        d = max(0.6, b - a)
        # Toplu sevinç (kullanıcı, 2026-12-20: hepsi aynı anda sevinince ses kulak tırmalıyordu): bu replikte 2+ aktör
        # happy/cheer/jump/spin yapıyorsa yalnızca TEK yumuşak alkış çalar; bireysel hayvan/sıçrama/sihir sesleri susar.
        _do = ln.get("do") or {}
        _joy = [j for j, st in _do.items() if st.get("act") in ("happy", "cheer", "jump", "spin")]
        group_joy = len(_joy) >= 2
        if group_joy and ("cheer", ln["id"]) not in heard:
            heard.add(("cheer", ln["id"])); out.append(("cheer", a + 0.15, 0.22, min(d, 2.2)))
        if ln.get("sfx"):
            out.append((ln["sfx"], a + ln.get("sfx_at", 0.1), 0.5, None))   # sfx_at: replikten kaç sn sonra
        for j, st in (ln.get("do") or {}).items():
            j = int(j)
            e = actors[j].get("e", "") if j < len(actors) else ""
            act = st.get("act")
            if st.get("snd"):
                out.append((st["snd"], a + 0.1, 0.4, 2.5)); continue
            if group_joy and act in ("happy", "cheer", "jump", "spin"):
                continue
            if e.startswith("@") and e[1:] in VEH_NAMES:
                # Araç olayları (kullanıcı, 2026-12-07: arka planda olay canlandırma). Dosyası yoksa sessiz geçer.
                if act == "stuck":
                    out += [x for x in [("engine_rev", a + 0.1, 0.45, min(d, 4)), ("mud", a + 0.3, 0.5, min(d, 3)) if has_sfx("mud") else ("splash", a + 0.3, 0.3, 1.5)] if has_sfx(x[0])]
                elif act == "pull":
                    out += [x for x in [("engine_rev", a + 0.1, 0.5, min(d, 5))] if has_sfx(x[0])]
                elif st.get("to") is not None or st.get("enter"):
                    out += [x for x in [("engine_drive", a + 0.1, 0.4, min(d, 4))] if has_sfx(x[0])]
                elif act in ("happy", "cheer"):
                    out += [x for x in [("horn", a + 0.15, 0.4, 2)] if has_sfx(x[0])]
                elif act in ("dig", "lift", "dump") or str(act).startswith("collect"):
                    out += [x for x in [("engine_drive", a + 0.1, 0.3, min(d, 4))] if has_sfx(x[0])]
                continue
            if act == "run":
                out.append(("rabbit_hop" if e == "🐇" else "run", a + 0.15, 0.45, min(d, 3)))
            elif act == "walk" and e in ("🐢", "🐘", "🐻"):
                out.append(("turtle_steps", a + 0.1, 0.4, min(d, 6)))
            elif act == "jump":
                out.append(("boing", a + 0.1, 0.4, 1.5))
            elif act == "sleep" and ("sleep", j) not in heard:
                heard.add(("sleep", j)); out.append(("snore", a + 0.4, 0.35, min(d + 1.5, 9)))
            elif act == "cheer" and ("cheer", ln["id"]) not in heard:
                heard.add(("cheer", ln["id"])); out.append(("cheer", a + 0.1, 0.22, min(d, 2.2)))
            elif act in ("happy", "spin") and ("magic", ln["id"]) not in heard:
                heard.add(("magic", ln["id"])); out.append(("magic", a + 0.1, 0.3, 1.5))
            if e in ANIMAL_SND and (st.get("enter") or st.get("say")) and e not in heard:
                heard.add(e); out.append((ANIMAL_SND[e], a + 0.2, 0.35, 2.2))
        if ln.get("actor") is not None and int(ln["actor"]) < len(actors):
            e = actors[int(ln["actor"])].get("e", "")
            if e in ANIMAL_SND and e not in heard:
                heard.add(e); out.append((ANIMAL_SND[e], a + 0.1, 0.35, 2.2))
    return thin_sfx(out)


def thin_sfx(items, most=2, gap=0.5):
    """Aynı anda en fazla `most` efekt (kullanıcı, 2026-12-20: üst üste binen sesler kulak tırmalıyordu).
    Hayvan sesleri arasında en az `gap` sn bırakılır; fazlası atılır."""
    keep = []
    for it in sorted(items, key=lambda x: x[1]):
        k, st = it[0], it[1]
        dur = (it[3] if len(it) > 3 and it[3] else 1.5)
        live = [x for x in keep if x[1] <= st < x[1] + (x[3] if len(x) > 3 and x[3] else 1.5)]
        animal = k in ANIMAL_SND.values()
        if len(live) >= most:
            continue
        if animal and any(x[0] in ANIMAL_SND.values() and st - x[1] < (x[3] or 1.5) + gap for x in keep if x[1] <= st):
            continue
        keep.append(it)
    return keep


def promo_sfx(p0):
    """Abone/beğen hatırlatmasının sesleri (render.js drawPromo zamanlarıyla aynı)."""
    return [("whoosh", p0 + 0.05), ("click", p0 + 1.45), ("bell", p0 + 1.5), ("click", p0 + 2.85), ("ding", p0 + 2.9)]


def ada_outro(t, dil=""):
    """Kapanış: Ada'nın sesiyle 'abone olmayı ve beğenmeyi unutmayın' (tek seferlik üretilmiş, her bölümde tekrar kullanılır)."""
    ek = "_" + dil if dil else ""   # İspanyolca sürüm: assets/outro/ada_abone_es
    f = os.path.join(ROOT, f"assets/outro/ada_abone{ek}.mp3")
    meta = json.load(open(os.path.join(ROOT, f"assets/outro/ada_abone{ek}.json")))
    d = dur(f)
    st = t + 0.5
    seg = {"ada": [round(st, 2), round(st + d, 2)], "subscribe": round(st + meta["subscribe_at"] + 0.15, 2), "like": round(st + meta["like_at"] + 0.15, 2)}
    return f, st, d, seg


def fon_plani(ep, chapters, total):
    """Pazar derlemesinde her bölüm KENDİ gününün müziğiyle çalar (kullanıcı, 2026-12-23: müzik videonun konseptine uysun). [(dosya, baş, son)]"""
    p = []
    for ch, c in zip(ep["chapters"], chapters):
        kay = os.path.join(ROOT, "episodes", ch.get("gun") or "-", "episode.json")
        f = fon(json.load(open(kay)) if os.path.exists(kay) else ep)
        if not p: p.append([f, 0, total])
        elif p[-1][0] != f: p[-1][2] = c["start"]; p.append([f, c["start"], total])
    return p or [[fon(ep), 0, total]]


def fon(ep):
    """Fon müziği konsepte göre (kullanıcı onayı, 2026-12-23): masal bölümü masal, yaratıcılık bölümü ya da cuma yaratici, ötekiler ogretici.
    Dosyası olmayan tür (onay bekleyen) eski bg.mp3 ile çalar. EP["muzik"] ile seçilebilir."""
    g = datetime.date.fromisoformat(ep["date"][:10]).weekday() if ep.get("date") else 0
    f = os.path.join(ROOT, "assets/music", f"bg_{ep.get('muzik') or ('masal' if ep.get('masal') else 'yaratici' if ep.get('yaratici') or g == 4 else 'ogretici')}.ogg")
    return f if os.path.exists(f) else os.path.join(ROOT, "assets/music/bg.mp3")


def mix(clips, sfx, total, out, music_off=(), bg=True, amb=()):
    """clips: [(dosya, başlangıç, hız)], sfx: [(tür, zaman)] ya da [(assets/sfx adı, zaman, ses, en uzun sn)],
    amb: [(assets/sfx adı, başlangıç, bitiş)] döngülü ortam sesi"""
    inputs, filt, labels = [], [], []
    for i, (f, st, tempo) in enumerate(clips):
        inputs += ["-i", f]
        af = f"atempo={tempo}," if tempo != 1 else ""
        filt.append(f"[{i}]{af}aformat=channel_layouts=stereo,adelay={int(st * 1000)}:all=1[c{i}]")
        labels.append(f"[c{i}]")
    n = len(clips)
    for j, it in enumerate(sfx):
        k, st = it[0], it[1]
        if k in SFX:
            inputs += ["-f", "lavfi", "-i", SFX[k]]
            filt.append(f"[{n + j}]aformat=channel_layouts=stereo,adelay={int(st * 1000)}:all=1,volume=0.6[s{j}]")
        else:
            vol = it[2] if len(it) > 2 else 0.45
            mx = it[3] if len(it) > 3 and it[3] else None
            inputs += ["-i", os.path.join(SFX_DIR, k + ".mp3")]
            cut = f"atrim=0:{mx:.2f},afade=t=out:st={max(0, mx - 0.4):.2f}:d=0.4," if mx else ""
            filt.append(f"[{n + j}]aformat=channel_layouts=stereo,{cut}volume={vol},adelay={int(st * 1000)}:all=1[s{j}]")
        labels.append(f"[s{j}]")
    for j, (k, a, b) in enumerate(amb):
        ai = inputs.count("-i")
        inputs += ["-stream_loop", "-1", "-i", os.path.join(SFX_DIR, k + ".mp3")]
        filt.append(f"[{ai}]aformat=channel_layouts=stereo,atrim=0:{b - a:.2f},afade=t=in:d=1,afade=t=out:st={max(0, b - a - 1.2):.2f}:d=1.2,volume=0.16,adelay={int(a * 1000)}:all=1[m{j}]")
        labels.append(f"[m{j}]")
    if bg:
        plan = bg if isinstance(bg, list) else [[bg, 0, total]]
        for j, (bgf, a, b) in enumerate(plan):   # müzik değişirken 1,5 sn yumuşak geçiş
            bgi = inputs.count("-i")
            inputs += ["-stream_loop", "-1", "-i", bgf]
            u = min(total, b + (1.5 if j < len(plan) - 1 else 0)) - a
            gecis = ("afade=t=in:d=1.5," if j else "") + (f"afade=t=out:st={max(0, u - 1.5):.2f}:d=1.5," if j < len(plan) - 1 else "")
            filt.append(f"[{bgi}]aformat=channel_layouts=stereo,atrim=0:{u:.2f},{gecis}adelay={int(a * 1000)}:all=1[f{j}]")
        filt.append("".join(f"[f{j}]" for j in range(len(plan))) + f"amix=inputs={len(plan)}:normalize=0[fon]")
        vol = "volume=0.28"
        for a, b in music_off:
            vol += f",volume=enable='between(t,{a:.2f},{b:.2f})':volume=0"
        filt.append(f"[fon]atrim=0:{total},{vol},afade=t=out:st={max(0, total - 2)}:d=2[bg0]")
        # Konuşma varken müzik kendiliğinden kısılır (yan zincir), cümle bitince yükselir
        vl = [l for l in labels if l.startswith("[c")]
        filt.append(f"{''.join(vl)}amix=inputs={len(vl)}:normalize=0,asplit=2[vbus][vk0];[vk0]apad[vkey]")   # apad: müzik son replikle birlikte kesilmesin
        filt.append("[bg0][vkey]sidechaincompress=threshold=0.015:ratio=6:attack=30:release=260:makeup=1[bg]")
        labels = [l for l in labels if not l.startswith("[c")] + ["[vbus]", "[bg]"]
    # Efektler ayrı veri yolunda: yumuşak sıkıştırma + tiz yumuşatma (kullanıcı, 2026-12-20: toplu sevinçte tırmalayan ses)
    sl = [l for l in labels if l.startswith("[s")]
    if len(sl) > 1:
        filt.append(f"{''.join(sl)}amix=inputs={len(sl)}:normalize=0,acompressor=threshold=0.12:ratio=4:attack=5:release=120,lowpass=f=9000[sfxbus]")
        labels = [l for l in labels if not l.startswith("[s")] + ["[sfxbus]"]
    filt.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,atrim=0:{total},alimiter=limit=0.95[out]")
    script = os.path.join(os.path.dirname(out), os.path.basename(out) + ".filter")
    open(script, "w").write(";".join(filt))
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", script, "-map", "[out]", "-ar", "44100", "-ac", "2", out])


_TIGHT = {}


def tight_song(ep_dir, scene):
    """Şarkıdaki uzun enstrümantal girişi, araları ve kuyruğu kırpar: "Sen de söyle" boyunca karakterler hep şarkı söyler
    (kullanıcı, 2026-12-06). Dönüş: (ses dosyası, kaydırılmış kelime listesi ya da None)."""
    key = (ep_dir, scene["audio"])
    if key in _TIGHT:
        return _TIGHT[key]
    src = os.path.join(ep_dir, "audio", scene["audio"])
    wf = os.path.join(ep_dir, "audio", os.path.splitext(scene["audio"])[0] + ".words.json")
    if not os.path.exists(wf) or scene.get("keep_full"):
        _TIGHT[key] = (src, None if not os.path.exists(wf) else _raw_words(wf))
        return _TIGHT[key]
    raw = _raw_words(wf)
    words = [w for w in raw if w.get("type", "word") == "word"]
    D = dur(src)
    if not words:
        _TIGHT[key] = (src, raw)
        return _TIGHT[key]
    PRE, POST, MAXGAP, PAD = 0.5, 1.6, 2.5, 0.45
    keep, a = [], max(0.0, words[0]["start"] - PRE)
    for w0, w1 in zip(words, words[1:]):
        if w1["start"] - w0["end"] > MAXGAP:
            keep.append([a, w0["end"] + PAD]); a = w1["start"] - PAD
    keep.append([a, min(D, words[-1]["end"] + POST)])
    removed = D - sum(b - a for a, b in keep)
    if removed < 1.0:
        _TIGHT[key] = (src, raw)
        return _TIGHT[key]
    def shift(x):
        off = keep[0][0]
        for i, (a, b) in enumerate(keep):
            if i:
                off += a - keep[i - 1][1]
            if x <= b:
                return max(0.0, x - off)
        return x - off
    out = os.path.join(ep_dir, "build", "trim", os.path.splitext(os.path.basename(scene["audio"]))[0] + ".tight.wav")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    n = len(keep)
    filt = ";".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={max(0, b - a - 0.25):.3f}:d=0.25[s{i}]"
                    for i, (a, b) in enumerate(keep)) + ";" + "".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[o]"
    subprocess.check_call(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-filter_complex", filt, "-map", "[o]", "-ar", "44100", "-ac", "2", out])
    new = [{**w, "start": round(shift(w["start"]), 3), "end": round(shift(w["end"]), 3)} for w in raw if "start" in w]
    print(f"Şarkı kırpıldı: {scene['audio']} {D:.1f} sn → {D - removed:.1f} sn (enstrümantal kısımlar çıkarıldı)")
    _TIGHT[key] = (out, new)
    return _TIGHT[key]


def _raw_words(wf):
    raw = json.load(open(wf))
    return raw["words"] if isinstance(raw, dict) else raw


def song_timing(ep_dir, scene, t0):
    """audio/<şarkı>.words.json varsa: sözlerin satır satır zamanları ve vokal aralıkları (mutlak zaman)."""
    import difflib, re
    raw = tight_song(ep_dir, scene)[1]
    if raw is None:
        return None
    words = [w for w in raw if w.get("type", "word") == "word"]
    tr = str.maketrans("İIÂÎÛ", "iıaiu")
    norm = lambda w: re.sub(r"[^a-zçğıöşü0-9]", "", w.translate(tr).lower())
    lyrics = (scene.get("show") or {}).get("lyrics", [])
    script, owner = [], []
    for k, ln in enumerate(lyrics):
        for w in ln.split():
            if norm(w):
                script.append(norm(w)); owner.append(k)
    heard = [norm(w["text"]) for w in words]
    # Ekranda yazım hatası olmasın: duyulan kelimeyi, eşleştiği şarkı sözü kelimesiyle değiştir
    orig = [w for ln in lyrics for w in ln.split() if norm(w)]
    sm0 = difflib.SequenceMatcher(None, script, heard, autojunk=False)
    wowner = [None] * len(words)
    for tag, i1, i2, j1, j2 in sm0.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for x in range(j2 - j1):
                words[j1 + x] = {**words[j1 + x], "text": orig[i1 + x]}
                wowner[j1 + x] = owner[i1 + x]
    first, last = {}, {}
    for a, b, n in difflib.SequenceMatcher(None, script, heard, autojunk=False).get_matching_blocks():
        for x in range(n):
            first.setdefault(owner[a + x], b + x); last[owner[a + x]] = b + x
    # Bir söz satırı şarkıda birden çok kez geçebilir; eşleşmeyenler en yakın eşleşenlerden kestirilir
    times = []
    for k in range(len(lyrics)):
        if k in first:
            times.append([round(t0 + words[first[k]]["start"], 2), round(t0 + words[last[k]]["end"], 2)])
        else:
            times.append(None)
    vocal, cur = [], None
    for w in words:
        a, b = t0 + w["start"], t0 + w["end"]
        if cur and a - cur[1] < 1.6:  # kısa nefes aralarında da ağız hareket etsin
            cur[1] = b
        else:
            if cur: vocal.append(cur)
            cur = [a, b]
    if cur: vocal.append(cur)
    # Ekranda gösterilecek satırlar: şarkı sözü satırlarına göre (tekrarlar dahil), kelime kelime zamanlı
    flow, buf, bown = [], [], None
    def push():
        if buf:
            flow.append({"text": " ".join(x["text"] for x in buf), "start": round(t0 + buf[0]["start"], 2), "end": round(t0 + buf[-1]["end"], 2),
                         "words": [[round(t0 + x["start"], 2), x["text"].strip(".,!?")] for x in buf]})
    for w, ow in zip(words, wowner):
        new_line = buf and ((ow is not None and bown is not None and ow != bown) or w["start"] - buf[-1]["end"] > 1.2 or len(buf) >= 8)
        if new_line:
            push(); buf = []
        buf.append(w)
        if ow is not None:
            bown = ow
    push()
    return {"lyric_times": times, "vocal": [[round(a, 2), round(b, 2)] for a, b in vocal], "flow": flow}


SAYIM = re.compile(r"(üç|tres)\W+(iki|dos)\W+(bir|uno)\W*$")


def sayim_tik(lines, ans):
    """Tık sesleri söylenen sayılarla aynı anda; geri sayım repliği yoksa eski sabit zaman."""
    return next((l["sayim"] for l in reversed(lines) if l.get("sayim")), [ans["start"] - 2.4 + i * 0.8 for i in range(3)])


def bekleme(ln):
    p = float(ln.get("pause", 0))
    if p >= YAPIM_SAHNESI or ln.get("wait"):
        return p
    x = ln.get("text", "").strip().lower()  # tasarruf modunda duygu etiketleri silindiği için metinden anlaşılır
    if x.endswith("?") or ("sen de" in x and not re.search(r"demiş|dedi", x)):
        return min(p, SORU_BEKLE)
    return min(p * .15, ARA_EN_COK - ARA)


def scene_lines(ep_dir, scene, t, tempo=SPEECH_TEMPO, gap=None, tail=0.15):
    """Sahnedeki replikleri t anından itibaren yerleştirir."""
    lines, clips = [], []
    if scene.get("audio"):  # şarkı
        f = tight_song(ep_dir, scene)[0]
        d = dur(f)
        clips.append((f, t, 1.0))
        return [], clips, t + d + 0.4, [(t, t + d)]
    for ln in scene["lines"]:
        src = os.path.join(ep_dir, "audio", ln["id"] + ".mp3")
        sy = SAYIM.match(ln.get("text", "").strip().lower())   # geri sayım: her bölümde aynı sabit kayıt (tools/sayim.py)
        if sy:
            src = os.path.join(ROOT, "assets/sayim", "sayim_es.mp3" if sy.group(1) == "tres" else "sayim.mp3")
        f = trim(src, os.path.join(ep_dir, "build", "trim", ln["id"] + ("_sayim" if sy else "") + ".wav"))
        ham = dur(f)
        hiz = round(max(0.9, min(tempo, HARF_SINIR * ham / max(1, len(ln.get("text", ""))))), 3)
        if sy:
            ln = {**ln, "sayim": [round(t + (.03 + i * .8) / hiz, 3) for i in range(3)]}
        d = ham / hiz
        lines.append({**ln, "start": round(t, 3), "end": round(t + d, 3)})
        clips.append((f, t, hiz))
        t += d + (GAP if gap is None else gap) + bekleme(ln)
    return lines, clips, t + tail, []


def build_long(ep_dir, ep):
    os.makedirs(os.path.join(ep_dir, "build", "trim"), exist_ok=True)
    segs, clips, sfx, off, amb = [], [], [], [], []
    jingle = os.path.join(ROOT, "assets/music/jingle.mp3")
    jd = 4.5
    segs.append({"type": "intro", "start": 0, "end": jd, "title": ep.get("intro_title", ep["title"])})
    if os.path.exists(jingle):
        clips.append((kisa_muzik(jingle, ep_dir, 4.5), 0, 1.0))
    off.append((0, jd))
    t = jd
    chapters = []
    masal = bool(ep.get("masal"))
    promo = [1.0]  # açılış
    for ci, ch in enumerate(ep["chapters"]):
        chapters.append({"title": ch["title"], "ara": ch.get("ara"), "start": round(t, 2), **({"gizli": True} if ch.get("gizli") else {}), **({"arka": True} if ch.get("arka") else {})})  # ara: açıklamadaki Google aramasına benzeyen zaman damgası
        # Masal: kısa bölüm geçişi, sahnenin arka planında (akıcı anlatım, kullanıcı 2026-12-06)
        card = MASAL_KART if masal else CHAPTER_CARD
        bg0 = next((sc.get("bg") for sc in ch["scenes"] if sc.get("bg")), "park")
        segs.append({"type": "chapter", "start": t, "end": t + card, "title": ch["title"], "emoji": ch.get("emoji"), "style": "story" if masal else None, "bg": bg0})
        sfx.append(("whoosh", t + 0.05))
        t += card
        for sc in ch["scenes"]:
            st = t
            story = masal and (sc.get("show") or {}).get("type") == "story"
            lines, cl, t, o = scene_lines(ep_dir, sc, t, tail=0.15)
            clips += cl
            off += o
            seg = {"type": "scene", "start": st, "end": t, "scene": sc, "lines": lines, "chapter": ci}
            if sc.get("audio"):
                seg["song"] = song_timing(ep_dir, sc, st)
            segs.append(seg)
            if (sc.get("show") or {}).get("type") == "story":  # masal ya da olay sahnesi (family=True)
                sfx += story_sfx(sc, lines)
                amb += story_amb(sc, st, t)
            if len(promo) == 1 and ci == 0 and not sc.get("audio"):
                promo.append(round(st + 1.0, 2))  # konu tanıtımı
            show = sc.get("show") or {}
            if show.get("type") in ("items", "count"):
                n = len(show.get("items", [])) or show.get("n", 0)
                for ln in [l for l in lines if l.get("reveal")][:n] or lines[1:n + 1]:
                    sfx.append(("pop", ln["start"]))
            if show.get("type") == "choice":
                ans = next((l for l in lines if l.get("answer")), None)
                if ans:
                    sfx += [("tick", x) for x in sayim_tik(lines, ans)] + [("ding", ans["start"])]
    for p0 in promo:
        sfx += promo_sfx(p0)
    af, ast, ad, oseg = ada_outro(t, ep.get("dil", ""))
    clips.append((af, ast, 1.0))
    sfx += [("pop", oseg["subscribe"]), ("ding", oseg["like"])]
    jd2 = 4.0 if os.path.exists(jingle) else 0
    if jd2:
        clips.append((kisa_muzik(jingle, ep_dir, 4.0), ast + ad + 0.1, 1.0))
    outro_len = 0.5 + ad + 0.1 + jd2
    segs.append({"type": "outro", "start": t, "end": t + outro_len, **oseg})
    off.append((t, t + outro_len))
    total = round(t + outro_len, 2)
    out = os.path.join(ep_dir, "build", "mix_long.wav")
    mix(clips, sfx, total, out, off, bg=fon_plani(ep, chapters, total), amb=amb)
    tl = {"mode": "long", "dil": ep.get("dil"), "fps": FPS, "duration": total, "audio": out, "segments": segs, "chapters": chapters, "promo": promo}
    json.dump(tl, open(os.path.join(ep_dir, "build", "timeline_long.json"), "w"), ensure_ascii=False, indent=1)
    return tl


def build_short(ep_dir, ep):
    sh = ep.get("short")
    if not sh:
        return None
    if sh.get("sahneler"):   # farklı bölümlerden sahneler: [[bölüm, sahne], ...] (pazar "Bil Bakalım")
        scs = [ep["chapters"][c]["scenes"][i] for c, i in sh["sahneler"]]
    else:
        ch = ep["chapters"][sh["chapter"]]
        scs = [ch["scenes"][i] for i in sh.get("scenes", range(len(ch["scenes"])))]
    t, segs, clips, sfx, off, amb = 0.3, [], [], [], [], []
    tempo = max(SPEECH_TEMPO, sh.get("tempo", SPEECH_TEMPO))
    for sc in scs:
        st = t
        lines, cl, t, o = scene_lines(ep_dir, sc, t, tempo)
        clips += cl
        off += o
        seg = {"type": "scene", "start": st, "end": t, "scene": sc, "lines": lines}
        if sc.get("audio"):
            seg["song"] = song_timing(ep_dir, sc, st)
        segs.append(seg)
        show = sc.get("show") or {}
        if show.get("type") == "story":
            sfx += story_sfx(sc, lines)
            amb += story_amb(sc, st, t)
        if show.get("type") == "choice":
            ans = next((l for l in lines if l.get("answer")), None)
            if ans:
                sfx += [("tick", x) for x in sayim_tik(lines, ans)] + [("ding", ans["start"])]
    promo = [1.2] if t > 12 else []  # kapak karesinden hemen sonra
    for p0 in promo:
        sfx += promo_sfx(p0)
    af, ast, ad, oseg = ada_outro(t, ep.get("dil", ""))
    clips.append((af, ast, 1.0))
    sfx += [("pop", oseg["subscribe"]), ("ding", oseg["like"])]
    outro_len = 0.5 + ad + 0.6
    segs.append({"type": "outro", "start": t, "end": t + outro_len, **oseg})
    total = round(t + outro_len, 2)
    out = os.path.join(ep_dir, "build", "mix_short.wav")
    mix(clips, sfx, total, out, off, bg=fon(ep), amb=amb)
    tl = {"mode": "short", "dil": ep.get("dil"), "fps": FPS, "duration": total, "audio": out, "segments": segs, "hook": sh["hook"], "cover": sh.get("cover"), "promo": promo}
    json.dump(tl, open(os.path.join(ep_dir, "build", "timeline_short.json"), "w"), ensure_ascii=False, indent=1)
    return tl


if __name__ == "__main__":
    ep_dir = sys.argv[1].rstrip("/")
    ep = json.load(open(os.path.join(ep_dir, "episode.json")))
    import arka_oyku
    arka_oyku.ekle(ep_dir, ep)   # yeni öykü başta, eskiler arkada (kullanıcı, 2026-12-24)
    L = build_long(ep_dir, ep)
    yeni = next((c["start"] for c in L["chapters"] if c.get("arka")), L["duration"])
    print(f"Yeni öykü {yeni / 60:.1f} dk, toplam {L['duration'] / 60:.1f} dk")
    if L["duration"] < 360: print("UYARI SÜRE: video en az 6 dakika olmalı (kullanıcı, 2026-12-24): yeni olay ekle ya da EP['arka'] ile eski öykü ekle")
    print(f"Uzun video: {L['duration'] / 60:.1f} dk, {len(L['chapters'])} bölüm")
    for c in L["chapters"]:
        print(f"  {int(c['start'] // 60)}:{int(c['start'] % 60):02d} {c['title']}")
    S = build_short(ep_dir, ep)
    if S:
        print(f"Shorts: {S['duration']:.1f} sn")
