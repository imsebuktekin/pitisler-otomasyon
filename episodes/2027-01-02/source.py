# 2 Ocak 2027 (cumartesi) — EĞİTİCİ DİKKAT + RENK SERİSİ: Yürüyen Merdiven, kenardaki sarı çizgi (docs/RENK_SERISI.md "2 Ocak", docs/DIKKAT_VIDEOLARI.md #2).
# Kural önce gelir, renk onun işaretidir: sarı çizgiye basılmaz, ayaklar ortada, koşulmaz, oturulmaz, sonda dikkatle adım atılır.
# Binme: @yuruyen_merdiven (alçak korkuluk); binenler merdivenin derinliğinde (z) durur, "yukari" ile basamakla birlikte yükselir.
# Sıra: 0 ANNE, 1 URAS, 2 ADA, 3 yürüyen merdiven.
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/renk_2027-01-02.json")))
EP = dict(
  date="2027-01-02", kadro="aile",
  title="Yürüyen Merdiven 🛗 Sarı Çizgiye Basma! | Pitişler", arama="yürüyen merdiven",
  intro_title="Yürüyen Merdiven",
  thumbnail=_KAPAK,
  playlists=["dikkat", "renkler"],
  description=dict(greeting_emoji="🛗",
    hook="Uras yürüyen merdivene koşarak binmek istiyor! Anne ona kenardaki sarı çizginin ne demek olduğunu gösteriyor.",
    intro="Anne anlatıyor; Uras ile Ada yürüyen merdivene dikkatle biniyor: sarı çizgiye basmıyoruz, ayaklarımız ortada, koşmuyoruz, sonda dikkatle adım atıyoruz.",
    bullets=["🟡 Kenardaki sarı çizgi: buraya basma!", "👣 Ayaklar basamağın ortasında", "🚫 Yürüyen merdivende koşulmaz, oturulmaz",
             "⬆️ Sonunda dikkatle bir adım", "🧠 Sonunda 4 soru: cevabı 3-2-1'den önce söyle!"],
    question="❓ Sen yürüyen merdivene hiç bindin mi? Kimin yanında durdun?",
    method="Kural bir olayla gösterilir: Uras koşmak ister, Anne durdurur, doğrusu adım adım yapılır. Sarı çizgi kuralın işaretidir; çocuk rengi ve kuralı birlikte hatırlar.",
    parent_note="Video 2-5 yaş için hazırlandı. Alışveriş merkezinde yürüyen merdivene binmeden önce sarı çizgiyi birlikte gösterin; çocuğun elini tutun, bağcıkların bağlı olduğuna bakın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "yürüyenmerdiven", "dikkat", "güvenlik", "eğiticivideo", "çocukvideoları"],
  tags=["yürüyen merdiven", "yürüyen merdiven çocuk", "yürüyen merdivende dikkat", "sarı çizgi", "çocuk güvenliği",
        "alışveriş merkezi", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
MX = .58
def avm(*ekstra, **ek):
    A = [dict(e="@anne3", x=.14, y=.84, z=-1.05, size=715, face="right"), dict(e="@uras3", x=.26, y=.84, z=-.8, size=520, face="right"),
         dict(e="@ada3", x=.05, y=.84, z=-.65, size=433, face="right"), dict(e="@yuruyen_merdiven", x=MX, y=.80, size=1150)]
    A += list(ekstra)
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A

CH.append(dict(title="Yürüyen Merdiven", emoji="🛗", ara="Yürüyen merdivene nasıl binilir?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=avm()), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün yürüyen merdivende *dikkat* etmeyi öğreneceğiz!", {"cam": "genis", "do": {1: dict(act="happy"), 2: dict(act="happy")}}),
    ("anne", "[happy] Anne, Uras ve Ada büyük bir çarşıya geldi. İşte bir *yürüyen merdiven!*", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[curious] Basamaklar kendi kendine *yukarı* gidiyor.", {"cam": "yakin", "do": {3: dict(act="idle")}}),
    ("uras", "[excited] Yaşasın! Ben *koşarak* binerim!", {"cam": "genis", "do": {1: dict(act="run", to=.36, dur=1.0, say="Koşarak binerim!")}}),
    ("anne", "[gasps] Dur Uras! [warmly] *Dikkat!* Yürüyen merdivende koşulmaz, dedi Anne.", {"cam": "genis", "do": {0: dict(act="walk", to=.28, dur=1.2), 1: dict(act="sad", bekle=.5)}}),
    ("anne", "[softly] Uras durdu ve Anne'nin *yanına* geldi.", {"cam": "genis", "do": {1: dict(act="walk", to=.22, dur=1.2, face="left")}}),
  ]),
]))
CH.append(dict(title="Sarı Çizgiye Basma!", emoji="🟡", ara="Yürüyen merdivende sarı çizgi ne demek?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=avm(_0=dict(x=.24), _1=dict(x=.33), _2=dict(x=.14))), lines=[
    ("anne", "[curious] Merdivenin kenarında ne renk bir çizgi var?", {"cam": "yakin", "pause": 2.0, "do": {3: dict(act="idle")}}),
    ("anne", "[slowly] *Sarı!* Sarı çizgi, buraya basma demek.", {"cam": "yakin", "do": {1: dict(act="idle")}}),
    ("anne", "[playful] Uras ayağını sarı çizgiye *yaklaştırdı*...", {"cam": "genis", "do": {1: dict(act="walk", to=.39, dur=1.2)}}),
    ("anne", "[gasps] Hayır! dedi Anne. [warmly] Ayaklarımız basamağın *ortasında* durur.", {"cam": "genis", "do": {1: dict(act="walk", to=.34, dur=.8), 0: dict(act="talk", say="Ortada!")}}),
    ("uras", "[happy] Tamam! Ayaklarım *ortada!*", {"cam": "genis", "do": {1: dict(act="happy", say="Ortada!")}}),
  ]),
]))
CH.append(dict(title="Hep Birlikte Yukarı", emoji="⬆️", ara="Yürüyen merdivende nasıl durulur?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=avm(_0=dict(x=.26), _1=dict(x=.33), _2=dict(x=.16))), lines=[
    ("anne", "[slowly] Şimdi dikkatle bindiler. Bir, iki... *hop!*", {"cam": "genis", "do": {2: dict(act="walk", to=.44, dur=1.6), 1: dict(act="walk", to=.40, dur=1.4, bekle=.3), 0: dict(act="walk", to=.34, dur=1.4, bekle=.5)}}),
    ("anne", "[softly] Merdiven onları yavaş yavaş *yukarı* taşıdı.", {"cam": "wide", "pause": 4.0, "do": {2: dict(act="idle", to=.74, yukari=2.3, dur=6.5), 1: dict(act="idle", to=.70, yukari=2.3, dur=6.5, bekle=.5), 0: dict(act="idle", to=.64, yukari=2.3, dur=6.5, bekle=1.0)}}),
    ("anne", "[warmly] Yürüyen merdivende koşmayız, oturmayız. Tutunup *dururuz*.", {"cam": "wide", "gorsel_yok": "kural; binenler durarak taşınıyor", "do": {2: dict(exit=1, bekle=2.4), 1: dict(exit=1, bekle=2.8), 0: dict(exit=1, bekle=3.2)}}),
  ]),
  dict(bg="sehir", show=dict(type="story", actors=[dict(e="@anne3", x=.34, y=.84, size=715, face="right"), dict(e="@uras3", x=.46, y=.84, size=520, face="right"), dict(e="@ada3", x=.56, y=.84, size=433, face="right")]), lines=[
    ("ada", "[curious] Sona geldik mi?", {"cam": "genis", "do": {2: dict(act="talk", say="Geldik mi?")}}),
    ("anne", "[excited] Sonunda dikkatle bir adım atarız. Hop! *Vardık!*", {"cam": "genis", "do": {2: dict(act="walk", to=.66, dur=.8, bekle=1.6), 1: dict(act="walk", to=.56, dur=.8, bekle=1.9), 0: dict(act="walk", to=.44, dur=.8, bekle=2.2)}}),
  ]),
]))
CH.append(dict(title="Sarı Avı", emoji="🔎", ara="Yürüyen merdivende sarı olan ne var?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=avm(_0=dict(x=.26), _1=dict(x=.16), _2=dict(x=.36))), lines=[
    ("anne", "[playful] Bir oyun! Burada *sarı* olan başka ne var?", {"cam": "genis", "pause": 3.0, "do": {1: dict(act="idle"), 2: dict(act="idle")}}),
    ("anne", "[excited] Basamakların ucundaki çizgiler de *sarı!*", {"cam": "yakin", "do": {3: dict(act="idle")}}),
    ("anne", "[happy] Anne'nin beresi de *sarı!*", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy", hop=1, bekle=.6)}}),
    ("anne", "[warmly] Senin üstünde sarı bir şey var mı? *Göster!*", {"cam": "genis", "pause": 3.0, "do": {1: dict(act="wave"), 2: dict(act="wave", bekle=.4)}}),
  ]),
]))
CD = ("anne", "[whispers] Üç... iki... bir...", {"pause": 0.6})
def kart(opts, ans, lines, konu=None):
    return dict(bg="winter", cast=[], show=dict(type="choice", options=opts, answer=ans, **({"konu": konu} if konu else {})), lines=lines)
def ceva(lines): return dict(bg="sehir", show=dict(type="story", actors=avm(_0=dict(x=.24), _1=dict(x=.34), _2=dict(x=.14))), lines=lines)
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", ara="Yürüyen merdivende nelere dikkat edilir?", scenes=[
  kart([dict(emoji="🟡", label="Sarı"), dict(emoji="🔵", label="Mavi")], 0, konu="@yuruyen_merdiven", lines=[
    ("anne", "[excited] Şimdi *dört* soru! Hazır mısın?", {"gorsel_yok": "soru kartı"}),
    ("anne", "[curious] Kenardaki çizgi ne renk? Sarı mı, mavi mi?", {"pause": 3.0}),
    CD]),
  ceva([("uras", "[excited] *Sarı!*", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Sarı!")}})]),
  kart([dict(emoji="✅", label="Evet"), dict(emoji="🚫", label="Hayır")], 1, lines=[
    ("anne", "[curious] Sarı çizgiye basar mıyız?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  ceva([("ada", "[happy] *Hayır!*", {"answer": True, "cam": "yakin", "do": {2: dict(act="happy", say="Hayır!")}})]),
  kart([dict(emoji="🏃", label="Koşarız"), dict(emoji="🧍", label="Dururuz")], 1, lines=[
    ("anne", "[curious] Yürüyen merdivende koşar mıyız, durur muyuz?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  ceva([("uras", "[playful] *Dururuz!*", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Dururuz!")}})]),
  kart([dict(emoji="👣", label="Ortada"), dict(emoji="🟡", label="Kenarda")], 0, lines=[
    ("anne", "[curious] Ayaklarımız nerede durur? Ortada mı, kenarda mı?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  ceva([("ada", "[excited] *Ortada!*", {"answer": True, "cam": "genis", "do": {2: dict(act="happy", say="Ortada!")}}),
        ("anne", "[excited] Hepsini *bildin!* Aferin sana!", {"cam": "wide", "do": {1: dict(act="happy"), 2: dict(act="happy", bekle=.3)}})]),
]))
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Yürüyen merdiven kuralları nelerdir?", scenes=[
  ceva([
    ("anne", "[warmly] Sarı çizgiye basmayız, ayaklarımız ortada durur, *koşmayız*.", {"cam": "wide", "do": {1: dict(act="happy"), 2: dict(act="happy")}}),
    ("anne", "[happy] Hoşça kalın *çocuklar!*", {"cam": "wide", "do": {1: dict(act="wave"), 2: dict(act="wave", bekle=.3)}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=1, scenes=[0], hook="SARI ÇİZGİYE|BASMA!", title="Sarı Çizgiye Basma! 🛗 Yürüyen Merdiven #shorts",
  description=dict(greeting_emoji="🛗", hook="Yürüyen merdivenin kenarındaki sarı çizgi ne demek? Önce sen söyle!", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "yürüyenmerdiven", "dikkat"])
