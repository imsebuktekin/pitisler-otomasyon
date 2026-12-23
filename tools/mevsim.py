"""MEVSİME UYGUN GİYİM (kullanıcı, 2026-12-24). make_episode.py kendisi uygular: senaryoda @ada3 @uras3 @anne3 @baba3 yazılır, kıyafeti burası seçer.
  kış (aralık-şubat): dışarıda bere + atkı + bot (_kis), evde/okulda/arabada uzun kol (_bahar: arabada kemer kalın giysi üstüne takılmaz)
  ilkbahar, sonbahar (mart-mayıs, eylül-kasım): uzun kol (_bahar) · yaz (haziran-ağustos): kısa kol
Elle: EP/bölüm/sahne kiyafet="yaz" | "bahar" | "kis".  Kışın dış sahneye karlı arka plan ya da kış ışığı seç: bg="winter", bg="park@kis"."""
import re
AILE = re.compile(r"^@(anne3|baba3|ada3|uras3)$")
IC = ("home", "mutfak", "ev_ici", "space", "uzay")
EK = {"yaz": "", "bahar": "_bahar", "kis": "_kis"}

def mevsim(tarih):
    return {12: "kis", 1: "kis", 2: "kis", 6: "yaz", 7: "yaz", 8: "yaz"}.get(int(tarih[5:7]), "bahar")

def _degis(o, ek):
    if isinstance(o, dict): return {k: _degis(v, ek) for k, v in o.items()}
    if isinstance(o, list): return [_degis(v, ek) for v in o]
    return o + ek if isinstance(o, str) and AILE.match(o) else o

def _disarida(show):   # araba kesiti sahnesinde arabaya binmemiş (otur=True olmayan) büyükler dışarıdadır: kışlık giyer
    for a in show.get("actors", []) if isinstance(show, dict) else []:
        if isinstance(a.get("e"), str) and AILE.match(a["e"]) and not a.get("otur"): a["e"] += EK["kis"]

def giydir(EP):
    m, say = mevsim(EP["date"]), {}
    def sec(bg, metin, *ust):
        for u in ust:
            if u: return u
        return "bahar" if m == "kis" and (str(bg).split("@")[0] in IC or "araba_ici" in metin) else m
    for ch in EP["chapters"]:
        for sc in ch["scenes"]:
            if sc.get("show"):
                k = sec(sc.get("bg"), str(sc["show"]), sc.get("kiyafet"), ch.get("kiyafet"), EP.get("kiyafet"))
                if m == "kis" and k == "bahar" and "araba_ici" in str(sc["show"]): _disarida(sc["show"])
                sc["show"] = _degis(sc["show"], EK[k]); say[k] = say.get(k, 0) + 1
    th = EP.get("thumbnail") or {}
    EP["thumbnail"] = _degis(th, EK[th.get("kiyafet") or sec(th.get("bg"), str(th.get("scene")))]); EP["thumbnail"].setdefault("mevsim", m)
    return f"Mevsim: {m}; sahne kıyafetleri: {say}"
