"""Anlatılan her nesne sahnede GÖRÜNÜR (kullanıcı, 2026-12-23: Bremen'de eşek trompet çalıyordu ama ortada trompet yoktu).

Her replik için: metinde adı geçen nesne, hayvan ya da araç o anda sahnede görünür bir oyuncu/simge olarak var mı?
make_episode.py bunu kendiliğinden çalıştırır ve eksik varsa DURUR. Tek başına: python3 tools/nesne_denetim.py episodes/2026-12-24
Gerçekten gösterilmesi gerekmeyen söz (ör. soru şıkkı, benzetme) için replikte gerekçe yaz: {"gorsel_yok": "benzetme"}.
"""
import json, re, runpy, sys
CALGI = "trompet davul tencere gitar"
# kök (Türkçe ek alabilir) -> sahnede kabul edilen modeller/emojiler. Boş liste: katalogda YOK, önce motor3d/'ye model eklenmeli ya da söz değişmeli.
SOZLUK = {
    "trompet": "trompet 🎺", "trampet": "davul trompet 🥁", "davul": "davul 🥁", "tencere": "tencere 🍲", "çorba": "tencere 🍲", "kaşık": "🥄", "kova": "🪣 boya_kirmizi boya_sari boya_mavi boya_yesil boya_turuncu boya_mor dokuk_kirmizi dokuk_sari dokuk_mavi dokuk_yesil dokuk_turuncu dokuk_mor", "boya": "boya_kirmizi boya_sari boya_mavi boya_yesil boya_turuncu boya_mor dokuk_kirmizi dokuk_sari dokuk_mavi dokuk_yesil dokuk_turuncu dokuk_mor golet_kirmizi golet_sari golet_mavi golet_yesil golet_turuncu golet_mor 🎨", "çuval": "", "gitar": "gitar 🎸", "zil": "🔔",
    "araba": "araba araba_ici karton_araba karton_araba_kirmizi karton_araba_mavi karton_araba_sari karton_araba_yesil 🚗", "otobüs": "otobus 🚌", "kamyon": "damperli cop saplanan 🚚", "traktör": "traktor 🚜", "ambulans": "ambulans 🚑", "itfaiye": "itfaiye 🚒", "taksi": "taksi 🚕", "vinç": "vinc", "kepçe": "kepce ekskavator", "roket": "roket 🚀", "bisiklet": "🚲", "tren": "🚂", "uçak": "✈", "gemi": "🚢 ⛵",
    "masa": "masa mutfak", "sandalye": "sandalye", "sandık": "sandik", "kuyu": "kuyu", "köprü": "kopru", "değirmen": "degirmen", "fener": "fener 🏮", "koltuk|koltuğ": "koltuk araba_ici", "kemer": "koltuk araba_ici", "direksiyon": "araba_ici",
    "gökkuşağı": "gokkusagi gokkusagi0 gokkusagi1 gokkusagi2 gokkusagi3 gokkusagi4 gokkusagi5 gokkusagi6 serit_gok1 serit_gok7 seritler 🌈", "pamuk": "pamuk bulut", "şerit": "seritler serit_gok1 serit_gok2 serit_gok3 serit_gok4 serit_gok5 serit_gok6 serit_gok7", "karton": "karton_kutu karton_ev karton_araba karton_araba_kirmizi karton_araba_mavi karton_araba_sari karton_araba_yesil", "balon": "balon_kirmizi balon_sari balon_mavi balon_yesil 🎈", "yürüyen merdiven": "yuruyen_merdiven", "brokoli": "brokoli 🥦", "domates": "domates 🍅", "patlıcan": "patlican 🍆",
    "merkür": "merkur", "venüs": "venus", "mars": "mars", "jüpiter": "jupiter", "satürn": "saturn", "uranüs": "uranus", "neptün": "neptun",
    "kulübe": "ev ev_tahta ev_saman 🏠", "saman ev": "ev_saman", "tuğla": "ev_tugla", "ağaç|ağac": "agac cam_agaci yilbasi_agaci yilbasi_agaci1 yilbasi_agaci2 🌳 🌲 park orman farm", "çiçek|çiçeğ": "🌸 🌼 🌻 🌷 park", "elma": "🍎", "muz": "🍌", "havuç|havuc": "havuc sebze_havuc 🥕", "üzüm": "uzum 🍇", "testi": "testi 🏺", "kurabiye adam": "kurabiye_adam", "ağustos böceği|ağustos böceğ": "agustos 🦗", "peynir": "🧀", "ekmek|ekmeğ": "ekmek 🍞", "süt": "🥛", "yumurta": "🥚", "karpuz": "🍉", "portakal": "🍊", "pasta": "🎂 🍰", "balon": "🎈", "top": "⚽ 🏀", "kitap|kitab": "📖 📚", "kalem": "✏ 🖍", "makas": "✂", "şemsiye": "☂ ☔ 🌂", "çanta": "🎒", "şapka": "🎩 👒 🧢", "bardak|bardağ": "🥛 🥤", "diş fırça": "🪥", "sabun": "🧼", "anahtar": "🔑", "telefon": "📱", "hediye": "🎁", "kutu": "kutu_mavi kutu_sari kutu_yesil karton_kutu karton_ev sus_kutusu 📦", "çamur": "camur camur_on", "kum": "kum",
    "çam ağacı|yılbaşı ağacı|ağacımız": "yilbasi_agaci yilbasi_agaci1 yilbasi_agaci2 yilbasi_agaci3 yilbasi_agaci4 cam_agaci 🎄", "süs": "sus_kirmizi sus_sari sus_mavi sus_kutusu yilbasi_agaci yilbasi_agaci1 yilbasi_agaci2 yilbasi_agaci3 yilbasi_agaci4", "yıldız": "yildiz yilbasi_agaci sus_kutusu night space gece uzay ⭐ 🌟",
    "hediye": "hediye 🎁", "fiş|priz": "fis priz priz_fisli", "ışık": "isik_dizisi yilbasi_agaci yilbasi_agaci4 fener gunes 💡 ✨", "kurabiye": "kurabiye kurabiye_adam 🍪", "kardan adam": "kardan_adam ⛄", "saat": "saat ⏰ 🕛 🕰",
    "eşek|eşeğ": "esek", "köpek|köpeğ": "kopek 🐶", "kedi": "kedi 🐱", "horoz": "horoz 🐓", "tavuk|tavuğ": "tavuk 🐔", "civciv": "civciv 🐥", "ördek|ördeğ": "ordek 🦆", "inek|ineğ": "inek 🐮", "keçi": "keci 🐐", "kuzu": "kuzu 🐑", "aslan": "aslan 🦁", "ayı": "ayi 🐻", "tilki": "tilki 🦊", "kurt": "kurt 🐺", "tavşan": "tavsan 🐰", "fare": "fare 🐭", "sincap": "sincap 🐿", "karga": "karga", "baykuş": "baykus 🦉", "kaplumbağa": "kaplumbaga 🐢", "kurbağa": "kurbaga 🐸", "karınca": "karinca 🐜", "domuz": "domuz 🐷",
}
# kısa kökler başka sözcüklerin başına benzer: yalnız bu ekleri alınca nesnedir
EK = r"(?:lar|ler)?(?:[ıiuü]?m[ıiuü]z?|[ıiuü]n[ıiuü]z|s[ıiuü]|[ıiuü])?(?:n?[ıiuü]n|[yn]?[ıiuü]|[yn]?[ae]|n?[dt][ae]n?|y?l[ae])?"
DESEN = [(re.compile(rf"(?<!\w)(?:{k}){EK}(?!\w)", re.I), k.split("|")[0], v.split()) for k, v in SOZLUK.items()]
KARISAN = {"ayı": {"ayın", "ayında", "ayından"}, "top": {"topla", "toplar", "topu topu"}, "süt": set(), "kum": set(), "kurt": {"kurtlar kurt"}, "zil": set()}   # "ayın" = gökteki ay
temiz = lambda t: re.sub(r"\[[^\]]*\]\s*", "", t).replace("*", "").replace("\uFE0F", "")
kucuk = lambda t: t.replace("I", "ı").replace("İ", "i").lower()

def denetle(EP):
    eksik = []
    for ci, ch in enumerate(EP["chapters"]):
        for si, sc in enumerate(ch["scenes"]):
            sh = sc.get("show") or {}; A = sh.get("actors") or []; film = sh.get("type") == "story"
            gor = {i for i, a in enumerate(A) if not a.get("hidden")}; yag = bool(sh.get("yagmur"))
            sabit = json.dumps({k: v for k, v in sh.items() if k != "actors"}, ensure_ascii=False).replace("\uFE0F", "") + " " + str(sc.get("bg", "")) + json.dumps(sc.get("cast", ""), ensure_ascii=False)
            if A and not film: sabit += json.dumps(A, ensure_ascii=False)
            for li, ln in enumerate(sc.get("lines", [])):
                ek = ln[2] if not isinstance(ln, dict) and len(ln) > 2 else ln if isinstance(ln, dict) else {}
                metin = kucuk(temiz(ln["text"] if isinstance(ln, dict) else ln[1])); cik = set()
                for i, d in (ek.get("do") or {}).items():
                    if d.get("enter"): gor.add(int(i))
                    if d.get("exit"): cik.add(int(i))
                adlar = {str(A[i]["e"]).lstrip("@").replace("\uFE0F", "") for i in gor if i < len(A)}
                yaz = sabit + " " + json.dumps([v for k, v in ek.items() if k != "gorsel_yok"], ensure_ascii=False).replace("\uFE0F", "")
                var = lambda ist: any(x in adlar or (x in yaz if not x.isascii() else re.search(rf'(?<![\w])@?{x}(?![\w])', yaz)) for x in ist)
                yag = bool(ek.get("yagmur", yag)) if film else True
                if not ek.get("gorsel_yok") and not yag and "?" not in metin and re.search(r"yağmur\w* (yağıyor|yağdı|yağmaya|başladı|geldi|hızlan)", metin): eksik.append((f"c{ci}s{si}l{li}", "yağmur", ["yagmur=True (bu replikte)"], metin))
                if not ek.get("gorsel_yok"):
                    for d, ad, ist in DESEN:
                        m = d.search(metin)
                        if m and m.group(0) not in KARISAN.get(ad, ()) and not var(ist):
                            eksik.append((f"c{ci}s{si}l{li}", ad, ist, metin))
                    if re.search(r"(müzik|şarkı|bando|birlikte|hep) çal(?!ış)", metin) and not var(CALGI.split() + ["🎺", "🥁", "🎸"]):
                        eksik.append((f"c{ci}s{si}l{li}", "çalgı", CALGI.split(), metin))
                gor -= cik
    return eksik

def yazdir(EP):
    E = denetle(EP)
    for yer, ad, ist, metin in E:
        print(f"HATA {yer}: '{ad}' anlatılıyor ama sahnede yok -> " + (f"oyuncu ekle: {' / '.join(ist)}" if ist else "katalogda yok: motor3d/'ye model ekle ya da sözü değiştir") + f"  | {metin}")
    print("Nesne denetimi: " + (f"{len(E)} eksik" if E else "tamam, anlatılan her nesne sahnede"))
    return E

if __name__ == "__main__":
    sys.exit(1 if yazdir(runpy.run_path(sys.argv[1].rstrip("/") + "/source.py")["EP"]) else 0)
