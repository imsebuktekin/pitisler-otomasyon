# 1 Aralık 2026 — Hayvanlar Ne Yer? (anlatıcı ve öğretici: Anne)
EP = dict(
  date="2026-12-01",
  title="Hayvanlar Ne Yer? 🐶🦴 Kemik Kimin, Havuç Kimin? | Çiftlik Hayvanları ve Yemekleri | Eğitici Çizgi Film",
  intro_title="Hayvanlar Ne Yer? Kemik Kimin?",
  thumbnail=dict(line1="KEMİK", line2="KİMİN?", pill="Hayvanlar Ne Yer?", badge="{DK} DAKİKA • 6 HAYVAN • 5 SORU", emoji=["🐶", "🦴", "🐰", "🥕"], winter=True),
  description=dict(
    greeting_emoji="🐶🦴",
    intro="Karlı bir sabah Anne, Ada ve Uras'la çiftliğe gidiyoruz! Hayvanlar acıkmış: Kemik kimin, havuç kimin, ot kimin? Birlikte bulalım!",
    bullets=[
      "🐶 Hayvanlar ve yemekleri: köpek, tavşan, inek, tavuk, kedi ve at",
      "🔢 Sayılar: Tavşan için havuçları 1'den 5'e kadar sayıyoruz",
      "❓ Bilmeceler: \"Bu yemek kimin?\" sorusunu birlikte cevaplıyoruz",
      "🎵 Şarkı: Kar Yağıyor Lapa Lapa",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Soru anlarında videoyu durdurup \"Bu yemek kimin?\" diye sorun ve hayvan seslerini birlikte taklit edin.",
  ),
  hashtags=["hayvanlarneyer", "çocukvideoları", "pitişler", "okulöncesi", "eğiticivideo", "çiftlikhayvanları", "hayvansesleri", "bilmece", "çocukşarkıları"],
  tags=["hayvanlar ne yer", "kemik kimin", "çiftlik hayvanları", "hayvan sesleri", "çocuklar için bilmece", "okul öncesi eğitim", "eğitici çizgi film", "çocuk şarkıları", "pitişler", "ada ve uras"],
)
F = "farm"
CH = []

CH.append(dict(title="Günaydın Çiftlik!", emoji="🐮", scenes=[
  dict(bg=F, snow=True, cast=["baba", "anne", "ada", "uras"], lines=[
    ("anne", "[warm, cheerful] Merhaba minik dostum! Bugün çok güzel bir yere geldik. Burası bir çiftlik!"),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Ada ile Uras'ın babasıyım. Bugün arabayı ben sürdüm!"),
    ("ada", "[excited] Anneciğim, hayvanlar nerede?"),
    ("anne", "[gentle] Hayvanlar acıkmış, çocuklar. Onlara yemeklerini götüreceğiz. Ama hangi yemek kimin, bulmamız lazım!"),
    ("uras", "[giggles] Ben bulurum! Ben her şeyi bilirim!"),
    ("anne", "[to the viewer] Sen de bize yardım eder misin? Hadi, birlikte bulalım!", {"pause": 1.5}),
  ]),
]))

CH.append(dict(title="Kemik Kimin?", emoji="🦴", scenes=[
  dict(bg=F, snow=True, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🐶", label="Köpek"), dict(emoji="🐱", label="Kedi"), dict(emoji="🐰", label="Tavşan")], answer=0), lines=[
    ("anne", "[playful] İlk yemeğimiz bir kemik! Sence bu kemik kimin? Köpek mi, kedi mi, tavşan mı?"),
    ("anne", "[whispering] Düşün bakalım... Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[shouting happily] Köpek!", {"answer": True}),
    ("anne", "[proud] Bravo! Köpekler kemiği çok sever. Hav hav diye teşekkür ediyor!"),
    ("ada", "[giggles] Kuyruğunu da sallıyor, bak!"),
  ]),
]))

CH.append(dict(title="Havuç Kimin?", emoji="🥕", scenes=[
  dict(bg=F, snow=True, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🐰", label="Tavşan"), lines=[
    ("anne", "[warm] Bakın, karın içinde uzun kulaklı biri var. Bu bir tavşan! Tavşanlar havucu çok sever."),
    ("ada", "[sweetly] Tavşancık, sana havuç getirdik!"),
  ]),
  dict(bg=F, snow=True, cast=["anne", "ada", "uras"], show=dict(type="count", emoji="🥕", n=5), lines=[
    ("anne", "[to the viewer] Hadi havuçları birlikte sayalım. Sen de yüksek sesle say!"),
    ("uras", "Bir!", {"reveal": True}),
    ("ada", "İki!", {"reveal": True}),
    ("uras", "Üç!", {"reveal": True}),
    ("ada", "Dört!", {"reveal": True}),
    ("uras", "[excited] Beş!", {"reveal": True, "cheer": True}),
    ("anne", "[proud] Tam beş havuç! Aferin sana, çok güzel saydın.", {"pause": 1.0}),
  ]),
]))

CH.append(dict(title="Ot Kimin?", emoji="🌾", scenes=[
  dict(bg=F, snow=True, cast=["baba", "anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🐮", label="İnek"), dict(emoji="🐶", label="Köpek"), dict(emoji="🐔", label="Tavuk")], answer=0), lines=[
    ("anne", "[playful] Şimdi de kuru ot getirdik. Bu ot kimin? İnek mi, köpek mi, tavuk mu?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] İnek!", {"answer": True}),
    ("anne", "[warm] Evet! İnekler otu çok sever. Bize de süt verirler. İnek nasıl ses çıkarır?"),
    ("baba", "[deep funny voice] Möööö!"),
    ("uras", "[laughs] Babam inek oldu!"),
  ]),
]))

CH.append(dict(title="Mısır Kimin?", emoji="🌽", scenes=[
  dict(bg=F, snow=True, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🐔", label="Tavuk", float=["🌽"]), lines=[
    ("anne", "[storytelling] Kümesten bir ses geliyor: gıdak gıdak! Tavuklar mısır taneleri yer."),
    ("uras", "[curious] Anne, tavuklar karda üşümez mi?"),
    ("anne", "[gentle] Kümesleri sıcacık, merak etme. Tüyleri de onları ısıtır."),
    ("ada", "[happy] Al bakalım tavukçuk, mısırın burada!", {"fx": "Gıdak!"}),
  ]),
  dict(bg=F, snow=True, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🐟", label="Balık"), dict(emoji="🥕", label="Havuç"), dict(emoji="🌾", label="Ot")], answer=0), lines=[
    ("anne", "[playful] Bir kedi geldi, miyav! Kediler balığı çok sever. Hangisi kedinin yemeği?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Balık!", {"answer": True}),
    ("anne", "[proud] Doğru bildin! Kedicik çok mutlu oldu."),
  ]),
]))

CH.append(dict(title="Hepsini Doyuralım!", emoji="🐾", scenes=[
  dict(bg=F, snow=True, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🐶", label="Kemik"), dict(emoji="🐰", label="Havuç"), dict(emoji="🐮", label="Ot"),
      dict(emoji="🐔", label="Mısır"), dict(emoji="🐱", label="Balık"), dict(emoji="🐴", label="Elma")]), lines=[
    ("anne", "[warm] Hadi hepsini bir daha söyleyelim. Sen de bizimle söyle!"),
    ("uras", "Köpek kemik yer!", {"reveal": True}),
    ("ada", "Tavşan havuç yer!", {"reveal": True}),
    ("uras", "İnek ot yer!", {"reveal": True}),
    ("ada", "Tavuk mısır yer!", {"reveal": True}),
    ("uras", "Kedi balık yer!", {"reveal": True}),
    ("baba", "[cheerful] At da elmayı çok sever! Bak, kocaman ısırdı.", {"reveal": True}),
    ("anne", "[to the viewer] Sen hangi hayvanı doyurmak isterdin?", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Şarkı: Kar Yağıyor Lapa Lapa", emoji="🎵", scenes=[
  dict(bg=F, snow=True, cast=["baba", "anne", "ada", "uras"], lines=[
    ("ada", "[excited] Hayvanlar doydu! Şimdi şarkı zamanı!"),
    ("anne", "[to the viewer] Hadi hep birlikte söyleyelim. Sen de bizimle söyle! Bir, iki, üç!"),
  ]),
  dict(bg="winter", cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["❄️", "🐶", "🐰", "🐮"], lyrics=[
    "Kar yağıyor lapa lapa", "Bembeyazdır her yer bak", "Bere, atkı, eldiven", "Hadi çıkalım dışarı",
    "Bir, iki, üç kartopu", "Kardan adam yapalım", "Havuç burnu turuncu", "Hep birlikte gülelim",
    "Kar yağıyor lapa lapa", "Pitişlerle oynayalım", "La la la la, lapa lapa", "Kış gününü sevelim!"])),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg="home", cast=["baba", "anne", "ada", "uras"], lines=[
    ("anne", "[warm] Bugün çiftlikte hayvanların ne yediğini öğrendik. Kemik köpeğin, havuç tavşanın, ot ineğin."),
    ("ada", "[happy] Mısır tavuğun, balık da kedinin!"),
    ("uras", "[proud] Ben hepsini bildim!"),
    ("anne", "[softly] Sen de çok güzel bildin minik dostum. Yarın yeni bir maceraya görüşmek üzere!"),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=1, hook="BU KEMİK|KİMİN?",
  title="Bu Kemik Kimin? 🦴🐶 Köpek mi, Kedi mi, Tavşan mı? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🦴🐶",
    intro="Anne soruyor: Bu kemik kimin? Köpek mi, kedi mi, tavşan mı? 3-2-1'den önce cevabını söyle!",
    bullets=["🐶 Hayvanlar ve yemekleri", "❓ Minik bilmece: Kemik kimin?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "hayvanlarneyer", "pitişler", "çocukvideoları", "bilmece", "köpek"],
)
