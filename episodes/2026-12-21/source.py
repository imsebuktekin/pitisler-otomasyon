# 21 Aralık 2026 (pazartesi) — ÖĞRETİCİ: Roketle Gezegen Turu (+ 4 pekiştirme sorusu)
# Kaynak (konu havuzu, 2026-12-18 taraması): gezegenler teması 564M. Hikâye ve sözler özgün, şarkı yok.
# Canlandırma: yüzlü roket (engine/vehicles.js "@roket") yıldızlı gökyüzünde gezegenlerin yanına uçar; gezegenler de yüzlü
# çizimler (@dunya @ay @mars @jupiter @saturn @gunes). Kavramlar: Dünya evimiz, Ay komşumuz, Mars kırmızı, Jüpiter en büyük,
# Satürn halkalı, Güneş sıcak ve parlak (doğrudan bakılmaz). Kredi modu: tasarruf (Anne ve Baba eleven_flash_v2_5).
EP = dict(
  date="2026-12-21",
  title="Roketle Gezegen Turu! 🚀🪐 Dünya, Ay, Mars, Jüpiter, Satürn | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Roketle Gezegen Turu!",
  thumbnail=dict(style="dev", title="GEZEGEN TURU!", hero="@roket", props=["@saturn", "@mars"], bg="space",
                 badge="{DK} DAKİKA • 4 SORU"),
  playlists=["tasitlar", "renkler"],
  description=dict(
    greeting_emoji="🚀🪐",
    hook="3, 2, 1... Kalkış! Ada ve Uras'ın roketiyle Dünya'dan Ay'a, kırmızı Mars'a, kocaman Jüpiter'e ve halkalı Satürn'e uçuyoruz!",
    intro="Anne roket turunu anlatıyor: her gezegenin rengini, büyüklüğünü ve en sevimli özelliğini öğreniyoruz. Sonunda eve dönüp gördüklerimizi sayıyoruz!",
    bullets=[
      "🚀 Roket: 3, 2, 1, kalkış!",
      "🌍 Dünya: mavi denizler, yeşil ormanlar, bizim evimiz",
      "🌕 Ay: kraterler ve hoplaya zıplaya yürüyüş",
      "🔴 Mars: kırmızı gezegen",
      "🟠 Jüpiter: en büyük gezegen",
      "🪐 Satürn: kocaman halkaları var",
      "☀️ Güneş: sıcak ve parlak, ona hiç doğrudan bakmayız",
      "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Her gezegen önce ekranda görünür, Anne tek bir özelliğini söyler (renk, büyüklük, halka) ve çocuğa tekrar ettirir. Büyük-küçük karşılaştırması iki gezegen yan yana gösterilerek yapılır. Sonda gezilen yerler sayılır ve pekiştirme sorularıyla tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evdeki toplarla gezegen oyunu oynayın: en büyük top Jüpiter, kırmızı top Mars olsun; bir oyuncak da roket olsun. Güneş'e asla doğrudan bakılmayacağını birlikte tekrar edin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek.",
  ),
  hashtags=["gezegenler", "uzay", "roket", "pitişler", "okulöncesi", "eğiticivideo", "çocukvideoları"],
  tags=["gezegenler", "gezegenleri öğreniyorum", "çocuklar için uzay", "roket çizgi film", "güneş sistemi çocuklar için",
        "ay", "mars", "jüpiter", "satürn", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
N, P = "space", "park"
ALL = ["baba", "anne", "ada", "uras"]
KIDS = ["anne", "ada", "uras"]
PX, PY = .64, .46            # gezegenin yeri

def rocket(x=-.2, y=.5, hidden=True, size=210):
    return dict(e="@roket", x=x, y=y, size=size, hidden=hidden)
def planet(name, size=400, x=PX, y=PY, hidden=False):
    return dict(e="@" + name, x=x, y=y, size=size, hidden=hidden)
def arrive(x=.34, y=.5, dur=3.0):
    return {0: dict(enter=1, to=x, toy=y, dur=dur)}
def leave():
    return {0: dict(to=1.3, toy=.3, dur=3.0)}

CH = []

CH.append(dict(title="Roket Hazır!", emoji="🚀", ara="Çocuklara gezegenler nasıl anlatılır?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(.5, .74, hidden=False, size=230)]), lines=[
    ("anne", "[warm] Merhaba çocuklar! Bugün roketle gezegenleri gezeceğiz ve öğreneceğiz.", {"pause": 1.2}),
    ("uras", "[excited] Roketimiz hazır! Ada, kemerini taktın mı?", {"pause": 0.8, "do": {0: dict(act="happy")}}),
    ("ada", "[giggles] Taktım! Hadi uçalım!", {"pause": 0.8}),
    ("baba", "[cheerful] Geri sayıyoruz! Üç... iki... bir...", {"pause": 0.6}),
    ("anne", "[excited] Kalkış!", {"sfx": "engine_rev", "pause": 1.5, "do": {0: dict(to=1.3, toy=.05, dur=3.5)}}),
    ("anne", "[to the viewer] Sen de söyle: roket!", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Dünya: Bizim Evimiz", emoji="🌍", ara="Dünya neden mavi ve yeşil görünür?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("dunya")]), lines=[
    ("anne", "[warm] Roket yukarı, yıldızların arasına çıktı.", {"pause": 1.2, "do": arrive()}),
    ("anne", "Bak, aşağıda kocaman bir top var. Bu bizim Dünyamız!", {"pause": 1.2, "do": {1: dict(act="happy")}}),
    ("ada", "[curious] Neden mavi, anneciğim?", {"pause": 0.8}),
    ("anne", "Mavi yerler denizler. Yeşil yerler ormanlar ve tarlalar.", {"pause": 1.5, "do": {1: dict(act="spin")}}),
    ("anne", "[to the viewer] Sen de söyle: Dünya bizim evimiz!", {"pause": 2.2}),
    ("uras", "[excited] Hoşça kal Dünya! Hadi, Ay'a gidelim!", {"pause": 0.8, "do": leave()}),
  ]),
]))

CH.append(dict(title="Ay'da Zıplıyoruz", emoji="🌕", ara="Ay'da neden zıplayarak yürünür?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("ay", size=330)]), lines=[
    ("anne", "[warm] Roket Ay'a geldi. Ay, Dünya'nın en yakın komşusu.", {"pause": 1.2, "do": arrive()}),
    ("anne", "Ay gri renkte. Üstünde yuvarlak çukurlar var. Bunlara krater denir.", {"pause": 1.5, "do": {1: dict(act="happy")}}),
    ("uras", "[curious] Krater!", {"pause": 0.8}),
    ("anne", "Ay'da insan çok hafif olur. Hop, hop, hop diye zıplayarak yürür.", {"pause": 1.5, "sfx": "boing", "do": {0: dict(act="jump")}}),
    ("ada", "[giggles] Hop hop! Ben de zıplıyorum!", {"pause": 0.8, "do": {0: dict(act="jump")}}),
    ("anne", "[curious] Ay'ın rengi neydi? Gri mi, pembe mi?", {"pause": 2.0}),
    ("uras", "Gri!", {"pause": 0.8, "do": leave()}),
  ]),
]))

CH.append(dict(title="Kırmızı Gezegen: Mars", emoji="🔴", ara="Mars'a neden kırmızı gezegen denir?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("mars", size=360)]), lines=[
    ("anne", "[excited] Şimdi kırmızı bir gezegen görünüyor. Bu Mars!", {"pause": 1.2, "do": arrive()}),
    ("anne", "Mars'ın toprağı kırmızı. Bu yüzden ona kırmızı gezegen deriz.", {"pause": 1.5, "do": {1: dict(act="happy")}}),
    ("baba", "[cheerful] Mars'ta çok rüzgâr eser, her yer kırmızı toz olur!", {"pause": 1.0, "do": {1: dict(act="spin")}}),
    ("anne", "[to the viewer] Sen de söyle: kırmızı gezegen Mars!", {"pause": 2.2}),
    ("ada", "[excited] Mars! Hoşça kal Mars!", {"pause": 0.8, "do": leave()}),
  ]),
]))

CH.append(dict(title="En Büyük Gezegen: Jüpiter", emoji="🟠", ara="En büyük gezegen hangisi?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("jupiter", size=540, x=.68, y=.44),
       planet("dunya", size=90, x=.3, y=.24, hidden=True)]), lines=[
    ("uras", "[gasps] Vay! Bu gezegen çok büyük!", {"pause": 1.0, "do": arrive(.3, .62)}),
    ("anne", "[warm] Bu Jüpiter. Jüpiter en büyük gezegen.", {"pause": 1.5, "do": {1: dict(act="happy")}}),
    ("anne", "Üstünde turuncu ve kahverengi çizgiler var. Bir de kırmızı bir leke!", {"pause": 1.5}),
    ("anne", "Dünyamızı Jüpiter'in yanına koyalım. Bak, Dünya ne kadar küçük kaldı!", {"pause": 1.8, "do": {2: dict(enter=1, act="happy")}}),
    ("ada", "[curious] Jüpiter büyük, Dünya küçük!", {"pause": 0.8}),
    ("anne", "[proud] Bravo! Jüpiter büyük, Dünya küçük.", {"pause": 1.2, "do": leave()}),
  ]),
]))

CH.append(dict(title="Halkalı Gezegen: Satürn", emoji="🪐", ara="Satürn'ün halkaları neden vardır?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("saturn", size=330, x=.64)]), lines=[
    ("anne", "[excited] Bak, bu gezegenin kocaman halkaları var! Bu Satürn.", {"pause": 1.2, "do": arrive(.3, .56)}),
    ("anne", "Halkalar buz ve taş parçalarından yapılmış. Gezegenin etrafında dönüyorlar.", {"pause": 1.5, "do": {1: dict(act="spin")}}),
    ("uras", "[giggles] Satürn halka takmış!", {"pause": 0.8, "do": {1: dict(act="happy")}}),
    ("anne", "[to the viewer] Sen de söyle: halkalı gezegen Satürn!", {"pause": 2.2, "do": leave()}),
  ]),
]))

CH.append(dict(title="Hangisi Satürn?", emoji="❓", ara="Satürn nasıl bir gezegendir?", scenes=[
  dict(bg=N, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="@mars", label="Mars"), dict(emoji="@saturn", label="Satürn"), dict(emoji="@ay", label="Ay")], answer=1), lines=[
    ("anne", "[curious] Halkaları olan gezegen hangisi? Mars mı, Satürn mü, Ay mı?", {"pause": 2.5}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Satürn!", {"answer": True}),
    ("anne", "[proud] Bravo! Satürn'ün halkaları var.", {"pause": 1.2}),
  ]),
]))

CH.append(dict(title="Güneş: Sıcak ve Parlak", emoji="☀️", ara="Çocuklara Güneş nasıl anlatılır?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("gunes", size=400, x=.7)]), lines=[
    ("anne", "[warm] Uzakta çok parlak bir şey var. Bu Güneş!", {"pause": 1.2, "do": arrive(.28, .56)}),
    ("anne", "Güneş bize ışık verir, bizi ısıtır. Bitkiler de Güneş ile büyür.", {"pause": 1.5, "do": {1: dict(act="happy")}}),
    ("uras", "[curious] Yanına gidelim mi?", {"pause": 0.8}),
    ("baba", "[warm] Hayır Uras, Güneş çok çok sıcak. Uzaktan bakarız.", {"pause": 1.0, "do": {0: dict(to=.2, dur=2.0)}}),
    ("anne", "[warm] Dünya'dayken de Güneş'e asla doğrudan bakmayız. Gözlerimizi koruruz.", {"pause": 1.5}),
    ("anne", "[to the viewer] Sen de söyle: Güneş'e bakmayız!", {"pause": 2.2}),
  ]),
]))

CH.append(dict(title="Eve Dönüş", emoji="🏠", ara="Çocuklarla gezegenler nasıl sayılır?", scenes=[
  dict(bg=N, cast=ALL, show=dict(type="story", family=True, actors=[rocket(), planet("dunya", size=170, x=.22, y=.3, hidden=True),
       planet("mars", size=150, x=.4, y=.3, hidden=True), planet("jupiter", size=190, x=.6, y=.3, hidden=True),
       planet("saturn", size=140, x=.82, y=.3, hidden=True)]), lines=[
    ("anne", "[warm] Roket eve dönüyor. Hadi gördüğümüz gezegenleri sayalım.", {"pause": 1.2, "do": arrive(.5, .7, 3.5)}),
    ("anne", "Dünya...", {"pause": 0.4, "do": {1: dict(enter=1, act="happy")}}),
    ("ada", "Bir!", {"pause": 0.6}),
    ("anne", "Kırmızı Mars...", {"pause": 0.4, "do": {2: dict(enter=1, act="happy")}}),
    ("uras", "İki!", {"pause": 0.6}),
    ("anne", "Kocaman Jüpiter...", {"pause": 0.4, "do": {3: dict(enter=1, act="happy")}}),
    ("ada", "Üç!", {"pause": 0.6}),
    ("anne", "Halkalı Satürn...", {"pause": 0.4, "do": {4: dict(enter=1, act="happy")}}),
    ("uras", "[excited] Dört!", {"pause": 0.8}),
    ("anne", "[proud] Dört gezegen gördük! Bir de Ay'ı ve Güneş'i!", {"pause": 1.5, "do": {1: dict(act="spin"), 2: dict(act="spin"), 3: dict(act="spin"), 4: dict(act="spin")}}),
  ]),
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=[rocket(.8, .2, hidden=False, size=230)]), lines=[
    ("baba", "[cheerful] Ve iniş! Evimize, Dünya'ya geldik.", {"sfx": "engine_drive", "pause": 1.2, "do": {0: dict(to=.55, toy=.74, dur=3.0)}}),
    ("ada", "[sweetly] Teşekkürler roket! Çok güzel bir yolculuktu.", {"pause": 1.0, "do": {0: dict(act="happy")}}),
  ]),
]))

# PEKİŞTİRME SORULARI (kullanıcı, 2026-12-10)
CD = ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6})
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", ara="Gezegenler hakkında çocuklara hangi sorular sorulur?", scenes=[
  dict(bg=N, cast=KIDS, show=dict(type="choice", options=[dict(emoji="@mars", label="Mars"), dict(emoji="@dunya", label="Dünya")], answer=0), lines=[
    ("anne", "[excited] Şimdi sıra sende! Sana dört soru soracağım. Hazır mısın?", {"pause": 1.5}),
    ("anne", "Kırmızı gezegen hangisi? Mars mı, Dünya mı?", {"pause": 3.0}),
    CD,
    ("uras", "[excited] Mars!", {"answer": True}),
    ("anne", "[proud] Bravo! Mars kırmızı gezegen.", {"pause": 1.2}),
  ]),
  dict(bg=N, cast=KIDS, show=dict(type="choice", options=[dict(emoji="@jupiter", label="Jüpiter"), dict(emoji="@ay", label="Ay")], answer=0), lines=[
    ("anne", "[curious] En büyük gezegen hangisi? Jüpiter mi, Ay mı?", {"pause": 3.0}),
    CD,
    ("ada", "Jüpiter!", {"answer": True}),
    ("anne", "[proud] Bravo! Jüpiter en büyük gezegen.", {"pause": 1.2}),
  ]),
  dict(bg=N, cast=KIDS, show=dict(type="choice", options=[dict(emoji="@dunya", label="Dünya"), dict(emoji="@saturn", label="Satürn")], answer=0), lines=[
    ("anne", "[curious] Bizim evimiz hangi gezegen? Dünya mı, Satürn mü?", {"pause": 3.0}),
    CD,
    ("uras", "Dünya!", {"answer": True}),
    ("anne", "[proud] Bravo! Dünya bizim evimiz.", {"pause": 1.2}),
  ]),
  dict(bg=N, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🙈", label="Bakmayız"), dict(emoji="👀", label="Bakarız")], answer=0), lines=[
    ("anne", "[curious] Güneş'e doğrudan bakar mıyız?", {"pause": 3.0}),
    CD,
    ("ada", "[sweetly] Bakmayız!", {"answer": True}),
    ("anne", "[proud] Bravo! Gözlerimizi koruruz, Güneş'e bakmayız.", {"pause": 1.2}),
  ]),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Çocuklar gezegenleri nasıl öğrenir?", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=[rocket(.55, .74, hidden=False, size=230),
       planet("dunya", size=120, x=.3, y=.2), planet("ay", size=90, x=.45, y=.16), planet("mars", size=110, x=.6, y=.2),
       planet("saturn", size=110, x=.8, y=.2)]), lines=[
    ("anne", "[warm] Bugün roketle gezegen turuna çıktık.", {"pause": 1.2, "do": {0: dict(act="happy")}}),
    ("anne", "Dünya bizim evimiz. Ay'da zıplayarak yürünür. Mars kırmızı gezegen.", {"pause": 1.5, "do": {1: dict(act="spin"), 2: dict(act="spin"), 3: dict(act="spin")}}),
    ("anne", "Jüpiter en büyük gezegen. Satürn'ün halkaları var. Güneş'e de doğrudan bakmayız.", {"pause": 1.5, "do": {4: dict(act="spin")}}),
    ("baba", "[cheerful] Evde de bir roket yapalım mı? Bir karton kutu yeter!", {"pause": 1.0}),
    ("uras", "[excited] Evet! Üç, iki, bir, kalkış!", {"pause": 1.0, "do": {0: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: "Hangisi Satürn?" seçme sorusu
EP["short"] = dict(
  chapter=6, scenes=[0], hook="HALKALI GEZEGEN|HANGİSİ?",
  cover=dict(who="ada", word="SATÜRN!", color="#F7941D", pattern="star", hero="@saturn"),
  title="Halkaları Olan Gezegen Hangisi? 🪐 Mars mı, Satürn mü, Ay mı? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🪐🚀",
    hook="Roketle uzaydayız! Halkaları olan gezegen hangisi?",
    intro="Gezegen turunun en meraklı sorusu.",
    bullets=["🪐 Satürn", "🔴 Mars", "🌕 Ay"],
    question="❓ Sen de 3-2-1'den önce cevabı söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Gezegen turunun tamamı kanalımızda.",
  ),
  hashtags=["shorts", "gezegenler", "uzay", "pitişler", "çocukvideoları"],
)
