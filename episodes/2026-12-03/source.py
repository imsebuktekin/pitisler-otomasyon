# 3 Aralık 2026 — Renkleri Öğreniyoruz 1: Kırmızı, Sarı, Mavi (anlatıcı ve öğretici: Anne)
EP = dict(
  date="2026-12-03",
  title="Renkleri Öğreniyoruz 1: Kırmızı, Sarı, Mavi – Renkler Şarkısı | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Renkleri Öğreniyoruz 1",
  thumbnail=dict(title="HANGİSİ|KIRMIZI?", hero="🍎", hero_label="KIRMIZI!", props=["🍌", "🐳"], kids=["ada", "uras"], mood="wow", bg="park",
                 badge="{DK} DAKİKA • 3 RENK • ŞARKI"),
  playlists=["renkler"],
  description=dict(
    greeting_emoji="🍎🍌🐳",
    hook="Renkleri öğreniyoruz! Kırmızı elma, sarı muz, mavi balina. Renkler şarkısını birlikte söyleyelim!",
    intro="Anne, Baba İbrahim, Ada ve Uras'la ilk üç rengi öğreniyoruz: kırmızı, sarı ve mavi. Her rengi üç farklı nesneyle görüp söylüyoruz!",
    bullets=[
      "🍎 Kırmızı: elma, çilek, itfaiye",
      "🍌 Sarı: muz, güneş, civciv",
      "🐳 Mavi: balina, deniz, şapka",
      "🎈 Sayılar: Kırmızı balonları sayıyoruz",
      "🎵 Yeni şarkı: Renkler Şarkısı",
      "⛄ Bonus şarkı: Kar Yağıyor Lapa Lapa",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Her renk önce bir nesneyle ekranda görünür, sonra Anne rengin adını söyler ve çocuğun tekrar etmesi için bekler. Her renk üç farklı nesneyle tekrar edilir; sakin tempo ve tekrar, küçük çocukların yeni kelimeleri öğrenmesini kolaylaştırır.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evde kırmızı, sarı ve mavi eşyalar bulup birlikte adlarını söyleyin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["renkleriöğreniyorum", "renklerşarkısı", "pitişler", "okulöncesi", "eğiticivideo", "çocukşarkıları", "renkler"],
  tags=["renkleri öğreniyoruz", "renkler şarkısı", "renkleri öğreniyorum",
        "kırmızı sarı mavi", "çocuklar için renkler", "okul öncesi renkler", "renkleri tanıyalım",
        "2-5 yaş eğitici video", "çocuklar için eğitici çizgi film", "pitişler", "ada ve uras"],
)
H, P, S = "home", "park", "sea"
CH = []

CH.append(dict(title="Günaydın! Renk Günü", emoji="🎨", scenes=[
  dict(bg=H, cast=["baba", "anne", "ada", "uras"], lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün renkleri öğreniyoruz."),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Boyalarım hazır!"),
    ("uras", "[excited] Yaşasın, renkler!"),
    ("anne", "[to the viewer] Sen hangi rengi seviyorsun?", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Kırmızı", emoji="🍎", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🍎", label="Kırmızı Elma"), lines=[
    ("anne", "Bu bir elma. Elma kırmızı."),
    ("ada", "Kırmızı!"),
    ("anne", "[to the viewer] Sen de söyle: kırmızı!", {"pause": 1.8}),
  ]),
  dict(bg=P, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🍓", label="Çilek"), dict(emoji="🚒", label="İtfaiye"), dict(emoji="🌹", label="Gül")]), lines=[
    ("ada", "Çilek kırmızı!", {"reveal": True, "pause": 1.0}),
    ("uras", "İtfaiye kırmızı!", {"reveal": True, "pause": 1.0}),
    ("anne", "Gül de kırmızı.", {"reveal": True, "pause": 1.5}),
    ("baba", "[playful] Benim burnum da kırmızı, üşüdüm!"),
  ]),
]))

CH.append(dict(title="Sarı", emoji="🍌", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🍌", label="Sarı Muz"), lines=[
    ("anne", "Bu bir muz. Muz sarı."),
    ("uras", "Sarı!"),
    ("anne", "[to the viewer] Sen de söyle: sarı!", {"pause": 1.8}),
  ]),
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🌞", label="Güneş"), dict(emoji="🐥", label="Civciv"), dict(emoji="🍋", label="Limon")]), lines=[
    ("uras", "Güneş sarı!", {"reveal": True, "pause": 1.0}),
    ("ada", "Civciv sarı!", {"reveal": True, "pause": 1.0}),
    ("anne", "Limon da sarı.", {"reveal": True, "pause": 1.5}),
  ]),
]))

CH.append(dict(title="Mavi", emoji="🐳", scenes=[
  dict(bg=S, cast=["anne", "ada", "uras"], show=dict(type="item", emoji="🐳", label="Mavi Balina"), lines=[
    ("anne", "Bu bir balina. Balina mavi."),
    ("ada", "Mavi!"),
    ("anne", "[to the viewer] Sen de söyle: mavi!", {"pause": 1.8}),
  ]),
  dict(bg=S, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🌊", label="Deniz"), dict(emoji="🧢", label="Şapka"), dict(emoji="💧", label="Damla")]), lines=[
    ("uras", "Deniz mavi!", {"reveal": True, "pause": 1.0}),
    ("baba", "Şapkam mavi!", {"reveal": True, "pause": 1.0}),
    ("anne", "Damla da mavi.", {"reveal": True, "pause": 1.5}),
  ]),
]))

CH.append(dict(title="Evde Renk Avı", emoji="🔍", scenes=[
  dict(bg=H, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🔴", label="Kırmızı Top"), dict(emoji="✏️", label="Sarı Kalem"), dict(emoji="🚙", label="Mavi Araba")]), lines=[
    ("anne", "[playful] Renk avı! Kırmızı bir şey bul!", {"pause": 1.5}),
    ("uras", "Kırmızı topum!", {"reveal": True}),
    ("anne", "Sarı bir şey bul!", {"pause": 1.5}),
    ("ada", "Sarı kalemim!", {"reveal": True}),
    ("anne", "Mavi bir şey?", {"pause": 1.5}),
    ("baba", "[laughs] Uras'ın mavi arabası!", {"reveal": True}),
  ]),
]))

CH.append(dict(title="Hangisi Kırmızı?", emoji="❓", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🍌", label="Muz"), dict(emoji="🍎", label="Elma"), dict(emoji="🐳", label="Balina")], answer=1), lines=[
    ("anne", "[playful] Hangisi kırmızı? Muz mu, elma mı, balina mı?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Elma!", {"answer": True}),
    ("anne", "[proud] Bravo! Elma kırmızı."),
  ]),
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🌊", label="Deniz"), dict(emoji="🍓", label="Çilek"), dict(emoji="🐥", label="Civciv")], answer=2), lines=[
    ("anne", "[curious] Hangisi sarı?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "Civciv!", {"answer": True}),
    ("anne", "[proud] Aferin! Civciv sarı."),
  ]),
]))

CH.append(dict(title="Kırmızı Balonları Sayalım", emoji="🎈", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="count", emoji="🎈", n=3), lines=[
    ("anne", "[to the viewer] Kırmızı balonları sayalım!"),
    ("uras", "Bir!", {"reveal": True}),
    ("ada", "İki!", {"reveal": True}),
    ("uras", "Üç!", {"reveal": True, "cheer": True}),
    ("anne", "[proud] Üç kırmızı balon!", {"pause": 1.0}),
  ]),
]))

CH.append(dict(title="Şarkı: Renkler Şarkısı", emoji="🎵", scenes=[
  dict(bg=P, cast=["baba", "anne", "ada", "uras"], lines=[
    ("ada", "[excited] Hadi şarkı söyleyelim!"),
    ("anne", "[to the viewer] Sen de söyle! Bir, iki, üç!"),
  ]),
  dict(bg=P, cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🍎", "🍌", "🐳", "🎈"], lyrics=[
    "Kırmızı elma, kıpkırmızı", "Sarı muz, sapsarı", "Mavi deniz, masmavi", "Kırmızı, sarı, mavi!",
    "Ellerini çırp, hep beraber!", "Şimdi sen söyle: kırmızı!", "Şimdi sen söyle: sarı, mavi!", "Hep beraber: renkler, renkler!"])),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=H, cast=["baba", "anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🍎", label="Kırmızı"), dict(emoji="🍌", label="Sarı"), dict(emoji="🐳", label="Mavi")]), lines=[
    ("anne", "[warm] Bugün üç renk öğrendik.", {"pause": 0.5}),
    ("uras", "Kırmızı!", {"reveal": True, "pause": 0.8}),
    ("ada", "Sarı!", {"reveal": True, "pause": 0.8}),
    ("baba", "Mavi!", {"reveal": True, "pause": 0.8}),
    ("anne", "[softly] Gelecek sefer yeşili öğreneceğiz. Hoşça kal!", {"cheer": True}),
  ]),
]))

# Şarkı tekrarları (aynı ses dosyası, ek kredi yok): "Hep Birlikte" ve "Şimdi Sen Söyle"
SONG = ["Kırmızı elma, kıpkırmızı", "Sarı muz, sapsarı", "Mavi deniz, masmavi", "Kırmızı, sarı, mavi!",
        "Ellerini çırp, hep beraber!", "Şimdi sen söyle: kırmızı!", "Şimdi sen söyle: sarı, mavi!", "Hep beraber: renkler, renkler!"]
CH.insert(len(CH) - 1, dict(title="Hep Birlikte: Renkler Şarkısı", emoji="🎶", scenes=[
  dict(bg=S, cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🐳", "🌊", "💧", "🧢"], lyrics=SONG)),
]))
CH.insert(len(CH) - 1, dict(title="Şimdi Sen Söyle: Renkler Şarkısı", emoji="🌈", scenes=[
  dict(bg=H, cast=["baba", "anne", "ada", "uras"], audio="song.mp3", show=dict(type="song", float=["🍓", "🚒", "🌞", "🐥"], lyrics=SONG)),
]))

CH.insert(len(CH) - 1, dict(title="Bonus Şarkı: Kar Yağıyor Lapa Lapa", emoji="⛄", scenes=[
  dict(bg="winter", cast=["baba", "anne", "ada", "uras"], audio="song2.mp3", show=dict(type="song", float=["❄️", "⛄", "🧣", "🎈"], lyrics=[
    "Kar yağıyor lapa lapa", "Bembeyazdır her yer bak", "Bere, atkı, eldiven", "Hadi çıkalım dışarı",
    "Bir, iki, üç kartopu", "Kardan adam yapalım", "Havuç burnu turuncu", "Hep birlikte gülelim",
    "Kar yağıyor lapa lapa", "Pitişlerle oynayalım", "La la la la, lapa lapa", "Kış gününü sevelim!"])),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=5, scenes=[0, 1], hook="HANGİSİ|KIRMIZI?",
  title="Hangisi Kırmızı, Hangisi Sarı? 🍎🐥 Renk Bilmecesi | Pitişler #shorts",
  description=dict(
    greeting_emoji="🍎❓",
    hook="Hangisi kırmızı, hangisi sarı? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi kırmızı? Hangisi sarı? Cevabını yüksek sesle söyle!",
    bullets=["🎨 Renkleri öğreniyoruz", "❓ Minik bilmece: Hangisi kırmızı, hangisi sarı?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "renkler", "pitişler", "çocukvideoları", "bilmece", "kırmızı"],
)
