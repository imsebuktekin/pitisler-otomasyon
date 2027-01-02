"""source.py -> episode.json (+ seslendirme listesi voice_jobs.json)

Kullanım: python3 tools/make_episode.py episodes/2026-12-01
"""
import json, os, re, runpy, sys

VOICES = {  # ElevenLabs ses kimlikleri (kullanıcının hesabındaki klonlanmış sesler)
    "baba": "QG2dlTaN5Au1WtLEakzw",   # Ibrahim
    "anne": "dUbpJ5qw9ZFmjWPvD77r",   # Demet
    "ada": "4eZZ5m2F3HA9ZeaqY4Md",    # Ada
    "uras": "infmjrqsJ6jAKPB7HATT",   # Uras
}
MODEL = "eleven_v4"          # 0,5 kredi / karakter (2026-12-23'te ölçüldü: 730 karakter = 365 kredi), duygu etiketleri ([excited] vb.) çalışır
CHEAP = "eleven_flash_v2_5"  # 0,5 kredi / karakter, etiket desteklemez (etiketler silinir)
# Herkes HER ZAMAN ifadeli modelde (kullanıcı, 2026-12-23: "ses tekdüze"). Hızlı model aynı fiyata, duygu ve vurgu yapamaz; kullanılmaz.
MODE = sys.argv[sys.argv.index("--mod") + 1] if "--mod" in sys.argv else "normal"
# Bölüm başına TOPLAM sınır 3.000 kredi. Yeni şarkı günü (--yeni-sarki) şarkı+yazıya dökme ~1.100 kredi tutar.
VOICE_CAP = 1900 if "--yeni-sarki" in sys.argv else 2600
def model_for(who):
    return MODEL

ep_dir = sys.argv[1].rstrip("/")
EP = runpy.run_path(os.path.join(ep_dir, "source.py"))["EP"]
# Masal günü: şarkı üretilmez, yazıya dökme yok -> tüm 3.000 kredi anlatıma gider
if EP.get("masal") and "--yeni-sarki" not in sys.argv:
    VOICE_CAP = 3000
# Cuma yaratıcılık günü: 10 dakikayı geçen uzun bölüm (kullanıcı, 2026-12-18) -> seslendirme en fazla 4.300 (toplam ≤ 4.500)
if EP.get("yaratici"):
    VOICE_CAP = 4300
import re as _re
_ilk = [ln for sc in EP["chapters"][0]["scenes"] for ln in sc.get("lines", [])]
_tum = [ln for ch in EP["chapters"] for sc in ch["scenes"] for ln in sc.get("lines", [])]
_temiz = lambda t: _re.sub(r"\[[^\]]*\]\s*", "", t).replace("*", "").strip()
if any(_re.search(r"\bben (İbrahim|Ada|Uras|Anne|Baba)\b", _temiz(ln[1])) for ln in _tum):
    print("UYARI: 'Merhaba, ben …' tanıtma repliği var; giriş kuralına aykırı (kullanıcı, 2026-12-19)")
if _ilk and not (_ilk[0][0] == "anne" and _temiz(_ilk[0][1]).startswith("Merhaba çocuklar! Bugün")):
    print("UYARI: İlk replik Anne'nin 'Merhaba çocuklar! Bugün … öğreneceğiz/yapacağız.' cümlesi olmalı (kullanıcı, 2026-12-19)")
_ad = [_temiz(ln[1]) for ln in _tum if _re.search(r"İbrahim|IBRAHIM|Anne Demet|Demet Anne", _temiz(ln[1]))]
if _ad or _re.search(r"İbrahim|Demet", str(EP.get("title", "")) + str(EP.get("intro", ""))):   # kullanıcı, 2026-12-23: kısaca Anne / Baba
    raise SystemExit("AD KURALI: 'İbrahim' / 'Demet' yazma, kısaca 'Baba' / 'Anne' de: " + " | ".join(_ad))
if EP.get("masal") and not _re.search(r"Masalı\b.*\| Çizgi Film Masal( \| Pitişler)?$", str(EP.get("title", ""))):   # masal stratejisi (kullanıcı, 2026-12-23)
    print("UYARI: masal başlığı '<Masal adı> Masalı <emoji> | Çizgi Film Masal | Pitişler' biçiminde olmalı ('3D' yazılmaz):", EP.get("title"))
for _ad2, _bs in (("Başlık", EP["title"]), ("Shorts başlığı", (EP.get("short") or {}).get("title", "").replace("#shorts", "").strip())):   # kullanıcı, 2026-12-24
    if len(_bs) > 62:
        raise SystemExit(f"BAŞLIK KURALI: {_ad2} en çok 62 karakter ({len(_bs)}): {_bs}")
_kt = str((EP.get("thumbnail") or {}).get("title", "")).replace("|", " ").split()
if len(_kt) > 3 or sum(map(len, _kt)) > 24:
    raise SystemExit("KAPAK YAZISI KURALI: en çok 3 kelimelik arama sorgusu (ör. 'KEMER NASIL|TAKILIR?'): " + " ".join(_kt))
if not EP.get("arama"):   # kullanıcı, 2026-12-23: başlık, aranma ihtimali en yüksek cümleye göre seçilir
    print('UYARI: EP["arama"] eksik: velinin YouTube/Google\'da yazacağı cümle (tools/arama.py ile seç)')
elif not str(EP["title"]).lower().replace("i̇", "i").startswith(EP["arama"].lower().split()[0]):
    print("UYARI: başlık aranan cümleyle başlamalı:", EP["arama"], "/", EP["title"])
_dz = [ch["ara"] for ch in EP["chapters"] if ch.get("ara") and not ch["ara"].strip().endswith("?")]
if _dz: print("UYARI: zaman damgası soru cümlesi olmalı (ör. 'Arabada çocuklar nereye oturur?'):", " | ".join(_dz))
eksik_ara = [ch["title"] for ch in EP["chapters"] if not ch.get("ara")]
if eksik_ara:  # kullanıcı kuralı 2026-12-19: açıklamadaki zaman damgaları Google aramasına benzer
    print("UYARI: 'ara' alanı eksik bölümler (açıklama zaman damgası Google aramasına benzemeli):", ", ".join(eksik_ara))
# Aktarılan söz "demiş/dedi" ile bağlanır (kullanıcı, 2026-12-23)
for ln in _tum:
    x = _temiz(ln[1])
    if ln[0] == "anne" and _re.search(r"(mış|miş|muş|müş|dı|di|du|dü|tı|ti|tu|tü): ?.+[!?.]$", x) and not _re.search(r"demiş|dedi|dersi|söylemiş", x):
        print("UYARI: aktarılan sözde 'demiş/dedi' yok olabilir:", x)
# Vurgu denetimi: anlatım tekdüze kalmasın (kullanıcı, 2026-12-23)
for _k in sorted({ln[0] for ln in _tum}):   # kural bütün karakter seslerinde geçerli
    _r = [ln[1] for ln in _tum if ln[0] == _k]
    _e, _v = sum("[" in x for x in _r) / len(_r), sum("*" in x for x in _r) / len(_r)
    if _e < .6 or (len(_r) >= 4 and _v < .3):
        print(f"UYARI: ses tekdüze kalabilir: {_k} repliklerinin %{_e*100:.0f}'i duygu etiketli (en az %60), %{_v*100:.0f}'i *vurgulu* (en az %30)")
    if len(_r) >= 4 and _v > .75:
        print(f"UYARI: {_k}: vurgu çok fazla; her cümle bağırınca hiçbiri öne çıkmaz")
# Anlatılan her nesne sahnede görünür (kullanıcı, 2026-12-23); eksik varsa bölüm yazılmaz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nesne_denetim
if nesne_denetim.yazdir(EP) and "--nesne-gec" not in sys.argv:
    sys.exit("DURDU: anlatılan nesne sahnede yok. Oyuncu ekle (elde tutulacaksa tut=<oyuncu no>) ya da sözü değiştir; gösterilmesi gerekmiyorsa replikte gorsel_yok=\"sebep\" yaz.")
# Mantık: gerçek boy oranı, araçta görünen yolcu, işin yapıldığı yön (kullanıcı, 2026-12-24); hata varsa bölüm yazılmaz
import mantik_denetim
if mantik_denetim.yazdir(EP):
    sys.exit("DURDU: mantık hatası. Sahneyi düzelt; yalnız bilerek yapılmışsa (oyuncak araba, masalda dev) sahneye mantik_gec=\"sebep\" yaz.")
jobs = []
for ci, ch in enumerate(EP["chapters"]):
    for si, sc in enumerate(ch["scenes"]):
        out = []
        for li, ln in enumerate(sc.get("lines", [])):
            who, say = ln[0], ln[1]
            flags = ln[2] if len(ln) > 2 else {}
            lid = f"c{ci}s{si}l{li}"
            # *kelime* = vurgu: seslendirmeye BÜYÜK harfle gider, ekranda normal görünür (kullanıcı, 2026-12-23)
            text = re.sub(r"\[[^\]]*\]\s*", "", say).replace("*", "").strip()
            say = re.sub(r"\*([^*]+)\*", lambda m: m.group(1).replace("i", "İ").replace("ı", "I").upper(), say)
            model = MODEL if sc.get("ifade") else model_for(who)
            if model == CHEAP:
                say = re.sub(r"\[[^\]]*\]\s*", "", say).strip()  # hızlı model etiketleri sesli okur; çıkar
            out.append({"id": lid, "who": who, "text": text, "say": say, "model": model, **flags})
            if not os.path.exists(os.path.join(ep_dir, "audio", lid + ".mp3")) and not mantik_denetim.SAYIM.match(text.lower()):   # geri sayım sabit kayıttan (assets/sayim)
                jobs.append({"id": lid, "voice_id": VOICES[who], "model_id": model, "prompt": say})
        sc["lines"] = out
import mevsim, arka_oyku
print(mevsim.giydir(EP))
_sn = sum(len(l["text"]) for c in EP["chapters"] for s in c["scenes"] for l in s["lines"]) / 14 + sum(len(s["lines"]) for c in EP["chapters"] for s in c["scenes"]) * .85 + 20
EP["arka"] = arka_oyku.sec(EP, _sn)
_t = arka_oyku.insaat_tekrari(EP)
if _t and not EP.get("tekrar_gec"): sys.exit(f"DURDU: kepçe, damperli kamyon, vinç gibi iş makineleri son 30 günde {', '.join(_t)} öykülerinde vardı (kullanıcı, 2026-12-26: çok tekrarlıyorsun). Başka kahraman seç; kullanıcı istediyse EP'ye tekrar_gec=\"sebep\" yaz.")
if not EP["arka"] and EP.get("type") != "compilation": print("Arkaya eklenecek tekrarsız eski öykü yok: video yalnız yeni öyküyle yayınlanır; sonunu kısa bir vedayla kapat.")
print(f"Yeni öykü ~{_sn / 60:.1f} dk (hedef en az 6; kredi yetmiyorsa kısa kalabilir). Arkaya: {', '.join(EP['arka']) or 'yok'}")
json.dump(EP, open(os.path.join(ep_dir, "episode.json"), "w"), ensure_ascii=False, indent=1)
json.dump(jobs, open(os.path.join(ep_dir, "voice_jobs.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(s["lines"]) for c in EP["chapters"] for s in c["scenes"])
words = sum(len(l["text"].split()) for c in EP["chapters"] for s in c["scenes"] for l in s["lines"])
# Gerçek üretim gruplar halinde yapılır (tools/voice_batch.py): her replik arasına ayırıcı girer ve o da ücretlidir
SEP_LEN = {CHEAP: len("\n\n<break time=\"1.5s\" />\n\n")}
cost = sum((len(j["prompt"]) + SEP_LEN.get(j["model_id"], len("\n\n[long pause]\n\n"))) * 1.0 for j in jobs)   # 2027-01-01 ölçüldü: ElevenLabs akışında eleven_v4 karakter başına 1 kredi (hesap sayacı 4.608 → 8.805, 4.197 karakter)
print(f"{len(EP['chapters'])} bölüm, {n} replik, {words} kelime (~{words / 2.1 / 60:.1f} dk konuşma). Eksik ses: {len(jobs)}")
print(f"Mod: {MODE} | Tahmini seslendirme maliyeti: ~{cost:.0f} kredi (sınır: {VOICE_CAP}; bölüm toplamı en fazla 3.000; cuma yaratıcılık 4.500)")
if cost > VOICE_CAP:
    print("UYARI: Bütçe aşılıyor. Replikleri kısalt ya da kütüphaneden şarkı/izleyici beklemeleriyle süreyi doldur.")
