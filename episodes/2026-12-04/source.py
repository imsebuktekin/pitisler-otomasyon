# 4 Aralık 2026 — Trenler: Buharlı Tren, Hızlı Tren, Metro (anlatıcı ve öğretici: Anne)
EP = dict(
  date="2026-12-04",
  title="Trenler: Buharlı Tren, Hızlı Tren, Metro – Çuf Çuf, Vınnn! | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Trenleri Tanıyalım: Çuf Çuf!",
  thumbnail=dict(title="ÇUF ÇUF|TREN!", hero="🚂", hero_label="ÇUF ÇUF!", props=["🚄", "🚇"], kids=["uras", "ada"], mood=["wow", "happy"],
                 outfit="none", bg="road", badge="{DK} DAKİKA • 3 TREN"),
  playlists=["tasitlar"],
  description=dict(
    greeting_emoji="🚂🚄🚇",
    hook="Trenleri tanıyoruz! Buharlı tren çuf çuf, hızlı tren vınnn, metro yerin altında. Vagonları da sayıyoruz!",
    intro="Anne, Baba İbrahim, Ada ve Uras'la tren gezisine çıkıyoruz. Üç treni ve seslerini öğreniyor, istasyonda nasıl beklediğimizi görüyoruz!",
    bullets=[
      "🚂 Buharlı tren: çuf çuf, bacasından duman çıkar",
      "🚄 Hızlı tren: vınnn, şehirden şehre çabucak gider",
      "🚇 Metro: yerin altında, tünelde gider",
      "🔢 Sayılar: Trenin 5 vagonunu sayıyoruz",
      "🚉 İstasyonda güvenlik: sarı çizginin gerisinde bekleriz",
      "🛋️ Evde tren oyunu: Sen de arkamıza geç!",
      "🎵 Şarkı: Taşıtlar Karda",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Her tren önce ekranda görünür, sonra Anne adını ve sesini söyler ve çocuğun tekrar etmesi için bekler. Her tren farklı sahnelerde üç kez tekrar edilir; sesler ve sayma, küçük çocukların yeni kelimeleri akılda tutmasını kolaylaştırır.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra oyuncak trenle ya da sandalyeleri dizerek tren oyunu oynayın; çuf çuf ve vınnn seslerini birlikte çıkarın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["trenler", "çufçuftren", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "çocukvideoları"],
  tags=["trenler", "tren çizgi film", "çuf çuf tren",
        "buharlı tren", "hızlı tren", "metro", "taşıtlar ve sesleri",
        "çocuklar için trenler", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
R, P, H = "road", "park", "home"
CH = []

CH.append(dict(title="Günaydın! Tren Gezisi", emoji="🚉", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün trenleri tanıyacağız."),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Biletlerimiz hazır!"),
    ("uras", "[excited] Çuf çuf! Trene biniyoruz!"),
    ("anne", "[to the viewer] Sen hiç trene bindin mi?", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Buharlı Tren", emoji="🚂", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], show=dict(type="item", emoji="🚂", label="Buharlı Tren", float=["💨"]), lines=[
    ("anne", "Bu bir buharlı tren. Buharlı tren çuf çuf der.", {"fx": "Çuf çuf!"}),
    ("ada", "Çuf çuf!"),
    ("anne", "[to the viewer] Sen de söyle: çuf çuf!", {"pause": 1.8}),
    ("baba", "[playful] Bacasından duman çıkıyor. Puf puf!"),
    ("anne", "Buharlı tren yavaş yavaş gider."),
  ]),
]))

CH.append(dict(title="Vagonları Sayalım", emoji="🚃", scenes=[
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="count", emoji="🚃", n=5), lines=[
    ("anne", "[to the viewer] Trenin vagonlarını sayalım!"),
    ("uras", "Bir!", {"reveal": True}),
    ("ada", "İki!", {"reveal": True}),
    ("uras", "Üç!", {"reveal": True}),
    ("ada", "Dört!", {"reveal": True}),
    ("uras", "[excited] Beş!", {"reveal": True, "cheer": True}),
    ("anne", "[proud] Beş vagon! Aferin.", {"pause": 1.0}),
  ]),
]))

CH.append(dict(title="Hızlı Tren", emoji="🚄", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🚄", label="Hızlı Tren"), lines=[
    ("anne", "Bu bir hızlı tren. Hızlı tren vınnn diye gider.", {"fx": "Vınnn!"}),
    ("uras", "[excited] Vınnn! Çok hızlı!"),
    ("anne", "[to the viewer] Sen de söyle: vınnn!", {"pause": 1.8}),
    ("ada", "Hızlı tren beyaz ve uzun!"),
    ("anne", "Hızlı tren şehirden şehre çabucak gider."),
  ]),
]))

CH.append(dict(title="Hangisi En Hızlı?", emoji="❓", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🚂", label="Buharlı Tren"), dict(emoji="🚄", label="Hızlı Tren"), dict(emoji="🚲", label="Bisiklet")], answer=1), lines=[
    ("anne", "[playful] Hangisi en hızlı? Buharlı tren mi, hızlı tren mi, bisiklet mi?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Hızlı tren!", {"answer": True}),
    ("anne", "[proud] Bravo! Hızlı tren en hızlısı."),
  ]),
]))

CH.append(dict(title="Metro", emoji="🚇", scenes=[
  dict(bg=H, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🚇", label="Metro"), lines=[
    ("anne", "Bu bir metro. Metro yerin altında gider."),
    ("ada", "[gasps] Yerin altında mı?"),
    ("anne", "Evet, tünelin içinde. Metro düt düt der.", {"fx": "Düt düt!"}),
    ("uras", "Düt düt!"),
    ("anne", "[to the viewer] Sen de söyle: düt düt!", {"pause": 1.8}),
  ]),
  dict(bg=H, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🚇", label="Metro"), dict(emoji="🚂", label="Buharlı Tren"), dict(emoji="🚄", label="Hızlı Tren")], answer=0), lines=[
    ("anne", "[curious] Hangisi yerin altında gider?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "Metro!", {"answer": True}),
    ("anne", "[proud] Doğru! Metro tünelde gider."),
  ]),
]))

CH.append(dict(title="İstasyonda Bekliyoruz", emoji="🚉", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🎫", label="Bilet"), dict(emoji="🚉", label="İstasyon"), dict(emoji="🛤️", label="Raylar")]), lines=[
    ("anne", "Trene binmek için bilet alırız.", {"reveal": True}),
    ("baba", "[playful] Biletler cebimde! Ama hangi cebimde?"),
    ("anne", "[warm] İstasyonda sarı çizginin gerisinde bekleriz.", {"reveal": True, "pause": 1.0}),
    ("ada", "Raylara hiç yaklaşmayız!", {"reveal": True}),
    ("uras", "[excited] Tren geldi! Bindik!"),
  ]),
]))

CH.append(dict(title="Evde Tren Oyunu", emoji="🛋️", scenes=[
  dict(bg=H, cast=["baba", "anne", "ada", "uras"], show=dict(type="item", emoji="🚂", label="Tren Oyunu", float=["🚃"]), lines=[
    ("baba", "[cheerful] Hadi evde tren olalım! Ben lokomotifim!"),
    ("ada", "[giggles] Ben vagonum!"),
    ("uras", "Ben de son vagon!"),
    ("anne", "[to the viewer] Sen de arkamıza geç! Çuf çuf!", {"pause": 2.0}),
    ("baba", "[laughs] Tren mutfağa gidiyor!"),
    ("uras", "[excited] Çuf çuf, düt düt!"),
  ]),
]))

CH.append(dict(title="Şarkı: Taşıtlar Karda", emoji="🎵", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], lines=[
    ("ada", "[excited] Hadi şarkı söyleyelim!"),
    ("anne", "[to the viewer] Sen de söyle, ellerini çırp! Bir, iki, üç!"),
  ]),
  dict(bg="winter", cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🚂", "🚌", "🚒", "🚑"], lyrics=[
    "Kar küreme geliyor, vrrrm vrrrm", "Yolları açıyor, vrrrm vrrrm", "Okul otobüsü, düt düt düt", "Çocukları taşıyor, düt düt düt",
    "İtfaiye kırmızı, dii-daa dii-daa", "Ambulans koşuyor, viyuu viyuu", "Polis arabası, vuu vuu vuu", "Hep birlikte yardım ediyoruz!"])),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=H, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚂", label="Çuf Çuf"), dict(emoji="🚄", label="Vınnn"), dict(emoji="🚇", label="Düt Düt")]), lines=[
    ("anne", "[warm] Bugün üç tren tanıdık.", {"pause": 0.5}),
    ("uras", "Buharlı tren çuf çuf!", {"reveal": True}),
    ("ada", "Hızlı tren vınnn!", {"reveal": True}),
    ("baba", "Metro düt düt!", {"reveal": True}),
    ("anne", "[softly] Sen hangisine binmek isterdin?", {"pause": 2.0}),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True}),
  ]),
]))

CH.insert(len(CH) - 1, dict(title="Hep Birlikte: Taşıtlar Karda", emoji="🎶", scenes=[
  dict(bg=R, cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🚂", "🚄", "🚇", "🚃"], lyrics=[
    "Kar küreme geliyor, vrrrm vrrrm", "Yolları açıyor, vrrrm vrrrm", "Okul otobüsü, düt düt düt", "Çocukları taşıyor, düt düt düt",
    "İtfaiye kırmızı, dii-daa dii-daa", "Ambulans koşuyor, viyuu viyuu", "Polis arabası, vuu vuu vuu", "Hep birlikte yardım ediyoruz!"])),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=4, scenes=[0], hook="HANGİSİ|EN HIZLI?",
  title="Hangisi En Hızlı? 🚄🚂 Buharlı Tren mi, Hızlı Tren mi? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🚄❓",
    hook="Hangisi en hızlı? Buharlı tren mi, hızlı tren mi, bisiklet mi? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi en hızlı? Cevabını yüksek sesle söyle!",
    bullets=["🚂 Trenleri tanıyoruz", "❓ Minik bilmece: Hangisi en hızlı?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "trenler", "pitişler", "çocukvideoları", "bilmece", "hızlıtren"],
)
