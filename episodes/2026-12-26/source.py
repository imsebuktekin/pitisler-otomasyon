# 26 Aralık 2026 (cumartesi) — KARTON: kartondan ev yapıyoruz, yağmur yağınca ne oldu? (KONU_HAVUZU YAYIN TAKVİMİ)
# Ders olayın içinde: kutu ev olur (kesme işini büyükler yapar), yağmur başlar, karton ıslanınca yumuşar, ev içeri taşınır. Sonda 4 soru.
# Kredi: tasarruf (kalan ~6.800, yenilemeye 4 üretim günü). Yeni öyküde veda yok; arkaya eski öyküler kendiliğinden eklenir.
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/karton_ev_kapak.json")))["thumbnail"]
_KAPAK["badge"] = "{DK} DAKİKA"
EP = dict(
  date="2026-12-26", kadro="aile",
  title="Kartondan Ev Yapımı 🏠 Yağmur Yağınca Ne Oldu? | Pitişler", arama="kartondan ev yapımı",
  intro_title="Kartondan Ev",
  thumbnail=_KAPAK,
  playlists=["yaratici", "aliskanliklar"],
  description=dict(greeting_emoji="🏠",
    hook="Uras ile Ada kocaman bir karton kutudan ev yapıyor. Ama birden yağmur başlıyor! Karton ev ne olacak?",
    intro="Anne anlatıyor; Baba kutuya kapı ve pencere açıyor, Uras ile Ada evlerinde saklambaç oynuyor. Yağmur gelince Uras'ın bir fikri var.",
    bullets=["📦 Kocaman bir kutudan ev yapılır", "✂️ Kartonu kesme işini büyükler yapar", "🌧️ Karton ıslanınca yumuşar",
             "🏠 Karton evleri içeride kurarız", "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!"],
    question="❓ Sen kartondan ne yapmak isterdin?",
    method="Öykü bir sorunla başlar (kutudan ne yapsak?), yağmurla bir engel gelir, kahramanlar çözerken çocuk öğrenir. Anne kuralı yavaş ve tek vurguyla söyler; sonda dört soruyla tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. Evde büyük bir kutuyla birlikte ev yapabilirsiniz: kesme işini siz yapın, çocuğunuz boyasın ve süslesin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "kartondanev", "kendinyap", "okulöncesi", "eğiticivideo", "çocukvideoları"],
  tags=["kartondan ev yapımı", "kartondan ev", "karton kutudan ev", "kendin yap çocuklar", "karton oyuncak",
        "yağmur", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
# Sıra: 0 URAS, 1 ADA, 2 BABA, 3 karton kutu, 4 karton ev (gizli), 5 şemsiye (Uras'ın elinde, gizli)
EVX = .58
def bahce(**ek):
    A = [dict(e="@uras3", x=.22, y=.80, size=520, face="right"), dict(e="@ada3", x=.36, y=.80, size=433, face="right"), dict(e="@baba3", x=.84, y=.80, size=780, face="left"),
         dict(e="@karton_kutu", x=EVX, y=.80, size=520), dict(e="@karton_ev", x=EVX, y=.80, size=560, hidden=True), dict(e="☂", size=300, hidden=True, tut=0, tut_yuk=1.12, tut_ileri=.32),
         dict(e="✂", size=110, hidden=True, tut=2)]   # 6: makas (Baba)
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
CH.append(dict(title="Kocaman Bir Kutu", emoji="📦", ara="Kartondan ev nasıl yapılır?", scenes=[
  dict(bg="park@kis", show=dict(type="story", actors=bahce()), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün kartondan *kocaman* bir ev yapacağız!", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[curious] Bahçede kocaman bir karton kutu var. [playful] Bu kutudan ne yapsak?", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("ada", "[excited] Bir *ev* yapalım!", {"cam": "yakin", "do": {1: dict(act="happy", hop=1, say="Ev yapalım!")}}),
    ("anne", "[happy] Ev mi? Harika fikir! [warmly] dedi Baba.", {"cam": "genis", "do": {2: dict(act="talk", say="Harika fikir!"), 1: dict(act="idle")}}),
  ]),
]))
CH.append(dict(title="Kapıyı Büyükler Keser", emoji="✂️", ara="Kartondan ev yaparken kapıyı kim keser?", scenes=[
  dict(bg="park@kis", show=dict(type="story", actors=bahce()), lines=[
    ("anne", "[slowly] Önce bir *kapı* lazım. [warmly] Kartonu kesme işini büyükler yapar.", {"cam": "genis", "do": {2: dict(act="walk", to=EVX + .13, dur=1.4), 6: dict(enter=1, bekle=1.5)}}),
    ("anne", "[playful] Baba kutuya bir kapı açtı, iki de pencere.", {"cam": "genis", "do": {2: dict(act="idle", face="left"), 3: dict(exit=1, bekle=2.2), 4: dict(enter=1, bekle=2.2), 6: dict(exit=1, bekle=2.6)}}),
    ("anne", "[excited] Ve işte... kartondan bir *ev!*", {"cam": "genis", "do": {0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),
    ("uras", "[playful] Benim *evim!* Benim evim!", {"cam": "yakin", "do": {0: dict(act="happy", hop=1, say="Benim evim!")}}),
    ("anne", "[warmly] Uras ile Ada, evin kapısından *içeri* girdi.", {"cam": "genis", "do": {0: dict(act="walk", to=EVX - .01, dur=1.3, exit=1, bekle=1.5), 1: dict(act="walk", to=EVX + .01, dur=1.0, exit=1, bekle=1.3)}}),
    ("anne", "[whispers] Tık tık! Kim var orada? [warmly] dedi Baba.", {"cam": "genis", "do": {2: dict(act="talk", say="Tık tık!")}}),
    ("anne", "[excited] Biziz! [playful] diye güldü Uras ile Ada.", {"cam": "genis", "do": {0: dict(enter=1, act="happy", hop=1, to=.28, dur=1.0), 1: dict(enter=1, act="happy", hop=1, to=.41, dur=.9), 2: dict(act="happy")}}),
  ]),
]))
CH.append(dict(title="Eyvah, Yağmur!", emoji="🌧️", ara="Karton yağmurda ıslanırsa ne olur?", scenes=[
  dict(bg="park@kis", show=dict(type="story", actors=bahce(_0=dict(x=.28), _1=dict(x=.41, face="right"), _2=dict(x=.74), _3=dict(hidden=True), _4=dict(hidden=False))), lines=[
    ("anne", "[gasps] Birden gökyüzü karardı ve yağmur *yağmaya* başladı!", {"cam": "genis", "yagmur": True, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[sad] Evim ıslanacak! [softly] dedi Ada.", {"cam": "yakin", "do": {1: dict(act="sad", say="Evim ıslanacak!")}}),
    ("anne", "[slowly] Çünkü karton suyu sevmez. Islanınca *yumuşar*.", {"cam": "genis", "gorsel_yok": "genel bilgi; ev ıslanmadan kurtarılıyor", "do": {1: dict(act="sad")}}),
    ("anne", "[excited] Uras'ın aklına bir fikir geldi. Şemsiye! [warmly] dedi Uras.", {"cam": "genis", "do": {5: dict(enter=1), 0: dict(act="happy", hop=1, say="Şemsiye!")}}),
    ("anne", "[playful] Uras şemsiyeyi evin önüne *tuttu*.", {"cam": "genis", "do": {0: dict(act="walk", to=EVX - .09, dur=1.0), 1: dict(act="walk", to=.30, dur=1.0)}}),
    ("anne", "[curious] Ama yağmur hızlandı. [deep voice] Evi içeri taşıyalım! dedi Baba.", {"cam": "genis", "do": {2: dict(act="talk", say="İçeri taşıyalım!")}}),
    ("anne", "[happy] Baba karton evi kucakladı. [excited] Hep birlikte içeri koştular!", {"cam": "genis", "do": {4: dict(tut=2), 2: dict(act="walk", to=1.3, dur=3.0, bekle=.6),
        0: dict(act="run", to=1.25, dur=2.2, bekle=1.2), 1: dict(act="run", to=1.2, dur=2.4, bekle=1.0)}}),
  ]),
]))
def salon(**ek):
    A = [dict(e="@uras3", x=.26, y=.80, size=520, face="right"), dict(e="@ada3", x=.38, y=.80, size=433, face="right"), dict(e="@baba3", x=.89, y=.80, size=780, face="left"),
         dict(e="@karton_ev", x=EVX, y=.80, size=560)]
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
CH.append(dict(title="Ev İçinde Ev", emoji="🏠", ara="Karton ev nereye kurulur?", scenes=[
  dict(bg="home", show=dict(type="story", actors=salon()), lines=[
    ("anne", "[warmly] Karton ev şimdi salonun ortasında. [happy] Hiç *ıslanmadı!*", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[slowly] Karton evleri *içeride* kurarız. Yağmurda dışarıda bırakmayız.", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("ada", "[happy] Evimiz *kupkuru!*", {"cam": "yakin", "do": {1: dict(act="happy", hop=1, say="Kupkuru!")}}),
    ("anne", "[playful] Uras ile Ada evin içine saklandı. [whispers] Saklambaç!", {"cam": "genis", "do": {0: dict(act="walk", to=EVX - .01, dur=1.2, exit=1, bekle=1.4), 1: dict(act="walk", to=EVX + .01, dur=1.0, exit=1, bekle=1.2)}}),
    ("anne", "[curious] Uras nerede? Ada nerede? [excited] *Cee!*", {"cam": "genis"}),
    ("anne", "[happy] İşte buradalar! [warmly] Ev içinde *ev* ne güzel!", {"cam": "genis", "do": {0: dict(enter=1, act="happy", hop=1, to=.30, dur=.9), 1: dict(enter=1, act="happy", hop=1, to=.74, dur=.9), 2: dict(act="happy")}}),
  ]),
]))
CD = ("anne", "[whispers] Üç... iki... bir...", {"pause": 0.6})
def kart(opts, ans, lines):
    return dict(bg="winter", cast=[], show=dict(type="choice", options=opts, answer=ans), lines=lines)   # karlı arka plan: kar yağışı kartı canlı tutar (evde donuk kalıyordu)
def evde(lines):
    return dict(bg="home", show=dict(type="story", actors=salon(_0=dict(x=.30), _1=dict(x=.74, face="left"))), lines=lines)
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", ara="Kartondan ev yapmak için ne gerekir?", scenes=[
  kart([dict(emoji="🏠", label="Ev"), dict(emoji="🚗", label="Araba")], 0, [
    ("anne", "[excited] Şimdi sıra sende! Sana *dört* soru soracağım. Hazır mısın?", {}),
    ("anne", "[curious] Kocaman kutudan ne yaptık? Ev mi, araba mı?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("ada", "[excited] *Ev!*", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Ev!")}}),
    ("anne", "[happy] Bravo! Kartondan bir *ev* yaptık.", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}})]),
  kart([dict(emoji="🧒", label="Çocuklar"), dict(emoji="👨", label="Büyükler")], 1, [
    ("anne", "[curious] Kartonu kim keser? Çocuklar mı, büyükler mi?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("uras", "[playful] *Büyükler!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Büyükler!")}}),
    ("anne", "[excited] Aferin! Kesme işini *büyükler* yapar.", {"cam": "genis", "do": {0: dict(act="happy"), 2: dict(act="happy")}})]),
  kart([dict(emoji="🧱", label="Sertleşir"), dict(emoji="💧", label="Yumuşar")], 1, [
    ("anne", "[curious] Karton ıslanınca ne olur? Sertleşir mi, yumuşar mı?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("ada", "[warmly] Yumuşar!", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Yumuşar!")}}),
    ("anne", "[slowly] Doğru! Karton ıslanınca *yumuşar*.", {"cam": "genis", "gorsel_yok": "yağmur bölümünde anlatıldı", "do": {1: dict(act="happy")}})]),
  kart([dict(emoji="🌧️", label="Dışarı"), dict(emoji="🏠", label="İçeri")], 1, [
    ("anne", "[curious] Yağmur yağınca karton evi nereye koyarız? Dışarı mı, içeri mi?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("uras", "[excited] *İçeri!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="İçeri!")}}),
    ("anne", "[excited] *Dört* soruyu da bildin. Aferin sana!", {"cam": "genis", "do": {i: dict(act="happy", bekle=1.0) for i in range(3)}})]),
]))
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Kartondan ev yaparken nelere dikkat edilir?", scenes=[
  evde([
    ("anne", "[warmly] Kocaman bir kutudan ev yaptık. Kesme işini *büyükler* yapar.", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[slowly] Karton ıslanınca yumuşar, onu *içeride* tutarız. [happy] Ne güzel bir ev!", {"cam": "genis", "gorsel_yok": "yağmur bölümünde gösterildi", "do": {i: dict(act="happy", bekle=1.5) for i in range(3)}}),
  ]),
]))

EP["chapters"] = CH
EP["arka"] = ["2026-12-14", "2026-12-07"]   # 2026-12-21 denetçide kaldı (roket boş, roket aileden küçük, kalkış Ay'da); 2026-12-10 dün denetçide kaldı (konuşan aile ekranda yok, gazete yanlış kutuda); 12-14 ve 12-07 dün düzeltilip onaylandı
EP["short"] = dict(chapter=2, scenes=[0], hook="EYVAH!|YAĞMUR!", cover=dict(who="ada", word="YAĞMUR!", color="#2F8FE0", hero="@karton_ev"),
  title="Karton Ev Yağmurda Kaldı! 🌧️ #shorts",
  description=dict(greeting_emoji="🏠", hook="Yağmur başladı! Karton ev ne olacak?", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "kartondanev"])
