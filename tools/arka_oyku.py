"""YENİ ÖYKÜ BAŞTA, ESKİLER ARKADA (kullanıcı, 2026-12-24). Yeni bölümün arkasına aynı temadan yayınlanmış eski öyküler eklenir (yeni ses gerekmez, 0 kredi).

make_episode.py seçimi yapar ve EP["arka"] = ["2026-12-10", ...] yazar (elle de yazılabilir; arka=[] = ekleme). tools/build.py çizimden önce birleştirir:
sesler yalnız o an kopyalanır (audio/ark_*, depoya girmez), episode.json değişmez; böylece pazar derlemesi yalnız yeni öyküyü alır.
Açıklamada her eski öyküye TEK zaman damgası düşer.
"""
import datetime as dt, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mantik_denetim
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); EPS = os.path.join(ROOT, "episodes")
HEDEF, EN_COK, EN_FAZLA, BASLA = 14 * 60, 20 * 60, 3, "2026-12-07"   # toplam en az ~14 dk, en çok 20 dk, en fazla 3 eski öykü
ARA_GUN = 30   # TEKRAR YOK (kullanıcı, 2026-12-26: "son videoların hepsinde kepçe, damperli kamyon var, çok tekrarlıyorsun"): 30 gün içinde herhangi bir videoda görünen öykü arkaya konmaz
INSAAT = re.compile(r"^@(kepce|damperli|vinc|beton|dozer|silindir|ekskavator)")
ATLA = ("Bugün Neler Öğrendik", "Masaldan Ne Öğrendik", "Hadi Bakalım", "Hep Birlikte Söyle")
KOTU = re.compile(r"İbrahim|\bDemet\b(?! demet)|\bben (Ada|Uras|Anne|Baba)\b|^Merhaba|^Günaydın|abone")   # eski girişler ve yasak adlar
oku = lambda p, y=None: json.load(open(p)) if os.path.exists(p) else y
ARA = oku(os.path.join(ROOT, "config", "ara_eski.json"), {})
SORU = {"2026-12-07": "Kamyon çamura saplanırsa ne olur?", "2026-12-08": "Tavşan ile kaplumbağa yarışını kim kazanır?", "2026-12-09": "Fare aslanı nasıl kurtarır?", "2026-12-10": "Çöp kamyonu ne iş yapar?",
        "2026-12-11": "Tilki neden üzümlere ekşi der?", "2026-12-14": "Kepçe kumda hangi oyuncakları buldu?", "2026-12-15": "Karga testideki suyu nasıl içer?", "2026-12-16": "Kocaman havuç nasıl çıkarılır?",
        "2026-12-17": "Otobüse kim biniyor, kim iniyor?", "2026-12-18": "Kırmızı tavuğa kim yardım eder?", "2026-12-21": "Gezegenler nasıl bir yer?", "2026-12-22": "Üç küçük domuzcuktan hangisinin evi sağlam?", "2026-12-23": "Bremen Mızıkacıları kimlerdir?"}


def bolumler(d):
    """Eski öykünün arkaya eklenecek bölümleri: özet, veda, soru ve şarkı bölümleri çıkar; selam ve tanıtma replikleri düşer."""
    e = oku(os.path.join(EPS, d, "episode.json")); out = []
    for ch in json.loads(json.dumps(e["chapters"])):
        if ch["title"].startswith(ATLA) or any(sc.get("audio") for sc in ch["scenes"]) or all((sc.get("show") or {}).get("type") == "choice" for sc in ch["scenes"]): continue
        for sc in ch["scenes"]:
            kal, tasinan = [], {}
            for l in sc["lines"]:
                if KOTU.search(l["text"]) or (not out and re.search(r"masalını (dinle|anlat)", l["text"])):
                    for k, v in (l.get("do") or {}).items(): tasinan.setdefault(k, {}).update(v)   # hareketi sonraki repliğe geçer
                    continue
                if tasinan: l["do"] = {**tasinan, **{k: {**tasinan.get(k, {}), **v} for k, v in (l.get("do") or {}).items()}}; tasinan = {}
                kal.append(l)
            sc["lines"] = kal
        ch["scenes"] = [sc for sc in ch["scenes"] if sc["lines"]]
        ch["title"] = ch["title"].replace("Günaydın! ", "")
        if ch["scenes"]: ch["gun"] = d; out.append(ch)
    return e, out


def sure(d, chs):
    import subprocess
    f = [os.path.join(EPS, d, "audio", l["id"] + ".mp3") for c in chs for s in c["scenes"] for l in s["lines"]]
    from concurrent.futures import ThreadPoolExecutor as T
    with T(8) as p: s = list(p.map(lambda x: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", x])), f))
    return sum(max(.3, x - .35) / 1.03 + .85 for x in s) + 1.3 * len(chs)


def son_gorunen(ep):
    """Son ARA_GUN günde yayınlanan ya da hazırlanan videolarda görünen bütün öyküler (derleme kaynakları ve arkaya eklenenler dahil)."""
    bugun, k = dt.date.fromisoformat(ep["date"][:10]), set()
    for d in sorted(os.listdir(EPS)):
        e = oku(os.path.join(EPS, d, "episode.json")) if re.match(r"\d{4}-", d) else None
        if e and e.get("title") != ep.get("title") and 0 <= (bugun - dt.date.fromisoformat(d[:10])).days < ARA_GUN: k |= {d, *(e.get("arka") or []), *(e.get("sources") or [])}
    return k


def insaat_tekrari(ep):
    """Yeni öyküde iş makinesi varsa ve son 30 günde de vardıysa hangi günlerde olduğunu döndürür."""
    var = lambda chs: any(INSAAT.match(str(a.get("e"))) for c in chs for s in c["scenes"] for a in ((s.get("show") or {}).get("actors") or []))
    if ep.get("type") == "compilation" or not var(ep["chapters"]): return []
    return [d for d in sorted(son_gorunen(ep)) if var((oku(os.path.join(EPS, d, "episode.json")) or {"chapters": []})["chapters"])]


def sec(ep, yeni_sn):
    """Aynı tür (masal/öğretici) ve ortak oynatma listesi önce; son 30 günde HERHANGİ bir videoda (kendi günü, pazar derlemesi, başka videonun arkası) görünen öykü alınmaz; uygun yoksa hiçbir şey eklenmez."""
    if ep.get("type") == "compilation" or "arka" in ep: return ep.get("arka") or []
    bugun = dt.date.fromisoformat(ep["date"][:10]); st = (oku(os.path.join(ROOT, "config", "video_stats.json"), {}) or {}).get("videos", {})
    kull, aday = son_gorunen(ep), []
    for d in sorted(os.listdir(EPS)):
        e = oku(os.path.join(EPS, d, "episode.json"))
        if not e or not re.match(r"\d{4}-", d): continue
        gun = (bugun - dt.date.fromisoformat(d[:10])).days
        if gun < ARA_GUN or d in kull or d < BASLA or e.get("type") == "compilation" or not os.path.exists(os.path.join(EPS, d, "published.json")): continue
        if not any((s.get("show") or {}).get("type") == "story" for c in e["chapters"] for s in c["scenes"]): continue
        if bool(e.get("masal")) != bool(ep.get("masal")): continue   # aynı tema: öğretici videonun arkasına masal gelmez
        h = mantik_denetim.denetle(bolumler(d)[1])
        if h: print(f"Arkaya alınmadı: {d} (mantık hatası: {', '.join(sorted({t for _, t, _ in h}))})"); continue   # kullanıcı, 2026-12-24
        aday.append((d, e))
    L = set(ep.get("playlists") or [])
    def puan(x):
        d, e = x; pub = oku(os.path.join(EPS, d, "published.json"), {})
        return (bool(e.get("masal")) == bool(ep.get("masal")), len(L & set(e.get("playlists") or [])), st.get(pub.get("long"), {}).get("views", 0))
    secili, top = [], yeni_sn
    for d, e in sorted(aday, key=puan, reverse=True):
        if top >= HEDEF or len(secili) >= EN_FAZLA: break
        s = sure(d, bolumler(d)[1])
        if top + s <= EN_COK: secili.append(d); top += s
    return secili


def ekle(ep_dir, ep):
    """Çizimden önce: eski öyküleri ep["chapters"] sonuna ekler (bellekte) ve seslerini kopyalar."""
    for d in ep.get("arka") or []:
        e, chs = bolumler(d)
        for i, ch in enumerate(chs):
            ch["arka"] = True
            ch["ara"] = (SORU.get(d) or ch.get("ara") or ARA.get(d, {}).get(ch["title"]) or e["title"].split("|")[0].strip()) if i == 0 else None
            ch["gizli"] = i > 0   # açıklamada tek damga
            for sc in ch["scenes"]:
                for l in sc["lines"]:
                    y = f"ark_{d.replace('-', '')}_{l['id']}"; shutil.copy(os.path.join(EPS, d, "audio", l["id"] + ".mp3"), os.path.join(ep_dir, "audio", y + ".mp3")); l["id"] = y
            ep["chapters"].append(ch)
        print(f"Arkaya eklendi: {d} {e['title'].split('|')[0].strip()} ({len(chs)} bölüm)")
    return ep
