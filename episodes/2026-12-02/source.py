# 2 Aralık 2026 — Taşıtlar ve Sesleri: Kara, Deniz, Hava (anlatıcı ve öğretici: Anne)
EP = dict(
  date="2026-12-02",
  title="Taşıtlar ve Sesleri 🚂🚢✈️ Hangisi Uçar, Hangisi Yüzer? | Kara, Deniz, Hava Taşıtları | Eğitici Çizgi Film",
  intro_title="Taşıtlar ve Sesleri: Hangisi Uçar?",
  thumbnail=dict(title="HANGİSİ|UÇAR?", hero="✈️", props=["🚢", "🚂"], kids=["uras", "ada"], mood="wow", bg="road",
                 badge="{DK} DAKİKA • 9 TAŞIT • 4 SORU"),
  description=dict(
    greeting_emoji="🚂🚢✈️",
    hook="Taşıtlar ve sesleri! Hangisi karada gider, hangisi denizde yüzer, hangisi gökyüzünde uçar? Birlikte öğreniyoruz!",
    intro="Anne, Baba İbrahim, Ada ve Uras'la büyük bir taşıt gezisine çıkıyoruz. Tren çuf çuf, gemi düüüt, uçak vıııın! Sen de seslerini taklit et!",
    bullets=[
      "🚗 Kara taşıtları: araba, otobüs, tren ve bisiklet",
      "🚢 Deniz taşıtları: gemi, tekne ve yelkenli",
      "✈️ Hava taşıtları: uçak, helikopter ve sıcak hava balonu",
      "🔢 Sayılar: Uçakları ve arabaları birlikte sayıyoruz",
      "🎵 Şarkı: Taşıtlar Karda",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Soru anlarında videoyu durdurup \"Bu taşıt nerede gider?\" diye sorun ve taşıt seslerini birlikte taklit edin.",
  ),
  hashtags=["taşıtlarvesesleri", "çocukvideoları", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "arabalar", "çocukşarkıları"],
  tags=["taşıtlar ve sesleri", "kara deniz hava taşıtları", "taşıtları öğreniyorum",
        "çocuklar için taşıtlar", "araç sesleri", "uçak gemi tren", "okul öncesi eğitim",
        "hangisi uçar hangisi yüzer", "çocuklar için eğitici çizgi film", "pitişler", "ada ve uras"],
)
R, S, P = "road", "sea", "park"
CH = []

CH.append(dict(title="Günaydın! Taşıt Gezisi", emoji="🚦", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], lines=[
    ("anne", "[warm, cheerful] Merhaba minik dostum! Bugün taşıtları ve seslerini öğreneceğiz!"),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Taşıtlara bayılırım!"),
    ("uras", "[excited] Vınnn! Ben bir yarış arabasıyım!"),
    ("ada", "[giggles] Uras, sen araba değilsin!"),
    ("anne", "[gentle] Kimi karada gider, kimi denizde yüzer, kimi uçar."),
    ("anne", "[to the viewer] Sen hangi taşıtı seviyorsun?", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Kara Taşıtları", emoji="🚗", scenes=[
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🚂", label="Tren"), lines=[
    ("anne", "[storytelling] Raylarda bir tren geliyor! Tren nasıl ses çıkarır?"),
    ("uras", "[excited] Çuf çuf çuf!", {"fx": "Çuf çuf!"}),
    ("anne", "[proud] Aferin! Tren karada, rayda gider."),
  ]),
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚗", label="Araba"), dict(emoji="🚌", label="Otobüs"), dict(emoji="🚲", label="Bisiklet"), dict(emoji="🏍️", label="Motosiklet")]), lines=[
    ("anne", "[warm] Yolda başka taşıtlar da var. Sesleri taklit et!"),
    ("ada", "Araba: bip bip!", {"reveal": True}),
    ("uras", "Otobüs: düt düt!", {"reveal": True}),
    ("ada", "Bisiklet: zırr zırr!", {"reveal": True}),
    ("baba", "[playful] Motosiklet vırım vırım!", {"reveal": True}),
    ("anne", "[gentle] Hepsinin tekerleği var."),
  ]),
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="count", emoji="🚗", n=5), lines=[
    ("anne", "[to the viewer] Hadi arabaları sayalım. Sen de say!"),
    ("uras", "Bir!", {"reveal": True}),
    ("ada", "İki!", {"reveal": True}),
    ("uras", "Üç!", {"reveal": True}),
    ("ada", "Dört!", {"reveal": True}),
    ("uras", "[excited] Beş!", {"reveal": True, "cheer": True}),
    ("anne", "[proud] Beş araba! Çok güzel.", {"pause": 1.0}),
  ]),
]))

CH.append(dict(title="Hangisi Denizde Yüzer?", emoji="🌊", scenes=[
  dict(bg=S, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🚗", label="Araba"), dict(emoji="🚢", label="Gemi"), dict(emoji="🚲", label="Bisiklet")], answer=1), lines=[
    ("anne", "[playful] Hangisi denizde yüzer? Araba mı, gemi mi, bisiklet mi?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Gemi!", {"answer": True}),
    ("anne", "[proud] Bravo! Gemi yüzer. Araba denize girerse ne olur?"),
    ("uras", "[giggles] Islanır! Blub blub!"),
  ]),
]))

CH.append(dict(title="Deniz Taşıtları", emoji="🚢", scenes=[
  dict(bg=S, cast=["baba", "anne", "ada", "uras"], show=dict(type="item", emoji="🚢", label="Gemi", float=["🌊"]), lines=[
    ("anne", "[storytelling] Bu kocaman bir gemi. Gemi düüüt diye öter."),
    ("baba", "[deep funny voice] Düüüüt! Kaptan İbrahim geldi!", {"fx": "Düüüt!"}),
    ("ada", "[laughs] Babam kaptan oldu!"),
  ]),
  dict(bg=S, cast=["anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚤", label="Sürat Teknesi"), dict(emoji="⛵", label="Yelkenli"), dict(emoji="🛶", label="Kano")]), lines=[
    ("anne", "[warm] Denizde küçük taşıtlar da var."),
    ("uras", "[excited] Sürat teknesi, vızzz!", {"reveal": True}),
    ("ada", "[dreamy] Yelkenliyi rüzgar iter.", {"reveal": True}),
    ("anne", "[gentle] Kanoda kürek çekeriz. Sen de çek!", {"reveal": True, "pause": 1.5}),
  ]),
]))

CH.append(dict(title="Hava Taşıtları", emoji="✈️", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="✈️", label="Uçak", float=["☁️"]), lines=[
    ("anne", "[curious] Şşş, dinleyin! Vıııın!"),
    ("ada", "[gasps] Uçak! Gökyüzünde uçuyor!", {"fx": "Vıııın!"}),
    ("anne", "[warm] Evet, uçak bizi uzak şehirlere götürür."),
    ("uras", "[excited] Ben de uçağım!"),
  ]),
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="count", emoji="✈️", n=3), lines=[
    ("anne", "[to the viewer] Kaç uçak var? Benimle say!"),
    ("ada", "Bir!", {"reveal": True}),
    ("uras", "İki!", {"reveal": True}),
    ("ada", "[excited] Üç!", {"reveal": True, "cheer": True}),
    ("anne", "[proud] Üç uçak! Harikasın."),
  ]),
  dict(bg=P, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚁", label="Helikopter"), dict(emoji="🎈", label="Sıcak Hava Balonu")]), lines=[
    ("anne", "[storytelling] Helikopter pat pat pat yapar!", {"reveal": True}),
    ("ada", "[sweetly] Balon yavaşça süzülür!", {"reveal": True}),
    ("baba", "[playful] Balonda benim başım döner!"),
    ("anne", "[laughs] Sen yerden izle, İbrahim."),
  ]),
]))

CH.append(dict(title="Hangisi Uçar?", emoji="☁️", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🚂", label="Tren"), dict(emoji="⛵", label="Yelkenli"), dict(emoji="🚁", label="Helikopter")], answer=2), lines=[
    ("anne", "[playful] Hangisi uçar? Tren mi, yelkenli mi, helikopter mi?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[shouting happily] Helikopter!", {"answer": True}),
    ("anne", "[proud] Doğru! Helikopter uçar."),
  ]),
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🛣️", label="Kara"), dict(emoji="🌊", label="Deniz"), dict(emoji="☁️", label="Hava")], answer=0), lines=[
    ("anne", "[curious] Otobüs nerede gider? Karada mı, denizde mi, havada mı?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Karada!", {"answer": True}),
    ("anne", "[warm] Evet! Otobüs yolda gider."),
  ]),
]))

CH.append(dict(title="Herkes Yerine!", emoji="🗺️", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚗", label="Kara"), dict(emoji="🚢", label="Deniz"), dict(emoji="✈️", label="Hava")]), lines=[
    ("anne", "[to the viewer] Hepsini bir daha söyleyelim!"),
    ("uras", "Araba, otobüs, tren karada gider!", {"reveal": True}),
    ("ada", "Gemi, tekne, yelkenli denizde yüzer!", {"reveal": True}),
    ("uras", "Uçak, helikopter, balon havada uçar!", {"reveal": True}),
    ("baba", "[cheerful] Uras her yerde koşar!"),
    ("uras", "[giggles] Vınnn!"),
  ]),
]))

CH.append(dict(title="Şarkı: Taşıtlar Karda", emoji="🎵", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], lines=[
    ("ada", "[excited] Şarkı zamanı! Hep birlikte söyleyelim!"),
    ("anne", "[to the viewer] Sen de söyle, ellerini çırp! Bir, iki, üç!"),
  ]),
  dict(bg="winter", cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🚌", "🚒", "🚑", "🚓"], lyrics=[
    "Kar küreme geliyor, vrrrm vrrrm",
    "Yolları açıyor, vrrrm vrrrm",
    "Okul otobüsü, düt düt düt",
    "Çocukları taşıyor, düt düt düt",
    "İtfaiye kırmızı, dii-daa dii-daa",
    "Ambulans koşuyor, viyuu viyuu",
    "Polis arabası, vuu vuu vuu",
    "Hep birlikte yardım ediyoruz!"])),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg="home", cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚂", label="Kara"), dict(emoji="🚢", label="Deniz"), dict(emoji="✈️", label="Hava")]), lines=[
    ("anne", "[warm] Bugün taşıtları öğrendik. Tren çuf çuf, gemi düüüt!"),
    ("ada", "[happy] Kimi karada, kimi denizde, kimi havada!"),
    ("uras", "[proud] Ben helikopteri sevdim!"),
    ("anne", "[to the viewer] Sen hangisini sevdin?", {"pause": 1.5}),
    ("anne", "[softly] Aferin minik dostum. Yarın görüşmek üzere!"),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True}),
  ]),
]))

# Kapanıştan önce şarkı tekrarı (aynı ses dosyası, ek kredi yok)
CH.insert(len(CH) - 1, dict(title="Hep Birlikte: Taşıtlar Karda", emoji="🎶", scenes=[
  dict(bg=R, snow=True, cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🚜", "🚌", "🚒", "🚑", "🚓"], lyrics=[
    "Kar küreme geliyor, vrrrm vrrrm", "Yolları açıyor, vrrrm vrrrm", "Okul otobüsü, düt düt düt", "Çocukları taşıyor, düt düt düt",
    "İtfaiye kırmızı, dii-daa dii-daa", "Ambulans koşuyor, viyuu viyuu", "Polis arabası, vuu vuu vuu", "Hep birlikte yardım ediyoruz!"])),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=2, scenes=[0], hook="HANGİSİ|YÜZER?",
  title="Hangisi Denizde Yüzer? 🚢🚗 Araba mı, Gemi mi, Bisiklet mi? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🚢🌊",
    hook="Hangisi denizde yüzer? Araba mı, gemi mi, bisiklet mi? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi denizde yüzer? Cevabını yüksek sesle söyle!",
    bullets=["🚢 Deniz taşıtları", "❓ Minik bilmece: Hangisi yüzer?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "taşıtlar", "pitişler", "çocukvideoları", "bilmece", "gemi"],
)
