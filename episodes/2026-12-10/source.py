# 10 Aralık 2026 (perşembe) — Çöp Kamyonu Sabah Turunda: Çöpleri Topluyor, Ayırıyoruz
# Kaynak (konu havuzu + 2026-12-10 taraması): "Bir çöp kamyonu atıkları geri dönüştürür" 315M, "Çöp kamyonu Hikayeler
# Çizgi Film" 8,8M, "Çöp Hazinesi Avı" 7M, "Çekici Bozulan Çöp Kamyonunu Kurtarıyor" 3,3M. Hikâye ve sözler özgün.
# Şarkı yok (kural). Her sahne canlandırma: çöp kamyonu kutuları kaldırıp boşaltır (act="collect"), kedi kutuyu devirir,
# çöpler renkli geri dönüşüm kutularına uçar (@kutu_mavi kâğıt, @kutu_sari plastik, @kutu_yesil cam).
EP = dict(
  date="2026-12-10",
  title="Çöp Kamyonu Çizgi Film: Çöpleri Topluyor, Renkli Kutulara Ayırıyoruz 🚛 | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Çöp Kamyonu Geldi!",
  thumbnail=dict(style="dev", title="TOPLAR!", hero="@cop", props=["@kutu_mavi", "@kutu_yesil"], bg="road",
                 badge="{DK} DAKİKA • 4 SORU"),
  playlists=["tasitlar", "aliskanliklar"],
  description=dict(
    greeting_emoji="🚛♻️",
    hook="Çöp kamyonu sabah turunda! Kutuları topluyor, kedinin devirdiği çöpleri temizliyor, renkli kutulara ayırıyoruz!",
    intro="Anne, Baba İbrahim, Ada ve Uras sokakta çöp kamyonunu karşılıyor. Çöp kamyonunun ne yaptığını ve çöplerin hangi renkli kutuya gittiğini öğreniyoruz!",
    bullets=[
      "🚛 Çöp kamyonu: toplar!",
      "🔢 Sayılar: Kamyonla 3 çöp kutusu sayıyoruz",
      "🐱 Eyvah! Kedi çöp kutusunu devirdi: çöpü yere atmayız",
      "🟦 Mavi kutu: kâğıt",
      "🟨 Sarı kutu: plastik",
      "🟩 Yeşil kutu: cam",
      "🤝 Yardımlaşma: Hep birlikte sokağı temizliyoruz",
      "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Çöp kamyonu önce ekranda görünür, sonra Anne adını ve ne yaptığını tek kelimeyle söyler (toplar) ve çocuğun tekrar etmesi için bekler. Renkli kutular ve çöpler ekranda hareket ederek eşleşir; her kavram hikâyede, bilmecede ve kapanışta olmak üzere en az üç kez tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evde üç kutu ya da kâğıt torba hazırlayıp 'mavi kâğıt, sarı plastik, yeşil cam' oyunu oynayın; cam eşyaları büyükler taşısın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["çöpkamyonu", "geridönüşüm", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "çocukvideoları"],
  tags=["çöp kamyonu", "çöp kamyonu çizgi film", "geri dönüşüm çocuklar için", "çöp arabası", "taşıtlar",
        "renkleri öğreniyorum", "çöpleri ayırma", "geri dönüşüm kutuları", "çocuklar için kamyon", "2-5 yaş eğitici video",
        "pitişler", "ada ve uras"],
)
R, P = "road", "park"
ALL = ["baba", "anne", "ada", "uras"]
Y = .86          # yol hizası
YS = Y + .04     # kaldırım (kutular biraz önde)
COP = lambda x=-.3, hidden=True: dict(e="@cop", x=x, y=Y, size=220, hidden=hidden)
CAN = lambda x: dict(e="🗑️", x=x, y=YS, size=120)
CH = []

CH.append(dict(title="Günaydın! Çöp Kamyonu Geliyor", emoji="🚛", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[COP(), CAN(.62)]), lines=[
    ("anne", "[warm] Günaydın minik dostum! Bugün sokağa kim gelecek?", {"pause": 2.4, "do": {1: dict(act="wave")}}),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Şşş, bir ses var!", {"sfx": "horn", "pause": 1.7}),
    ("uras", "[excited] Çöp kamyonu geliyor!", {"pause": 1.9, "do": {0: dict(enter=1, to=.42, dur=3.5)}}),
    ("anne", "Bu bir çöp kamyonu. Çöp kamyonu toplar.", {"pause": 1.9, "do": {0: dict(act="happy", say="Düt düt!")}}),
    ("anne", "Sen de söyle: çöp kamyonu!", {"pause": 2.9, "do": {0: dict(act="idle")}}),
  ]),
]))

CH.append(dict(title="Hadi Sayalım: Bir, İki, Üç!", emoji="🔢", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[COP(), CAN(.2), CAN(.47), CAN(.74)]), lines=[
    ("anne", "Bakın, çöp kutuları sırada bekliyor.", {"pause": 1.7, "do": {0: dict(enter=1, to=.34, dur=3.5)}}),
    ("uras", "Bir!", {"pause": 2.5, "do": {0: dict(act="collect"), 1: dict(exit=1)}}),
    ("anne", "İlerle kamyon!", {"pause": 1.5, "do": {0: dict(act="idle", to=.61)}}),
    ("ada", "İki!", {"pause": 2.5, "do": {0: dict(act="collect"), 2: dict(exit=1)}}),
    ("anne", "Bir kutu daha var!", {"pause": 1.5, "do": {0: dict(act="idle", to=.88)}}),
    ("uras", "[excited] Üç!", {"pause": 2.5, "do": {0: dict(act="collect"), 3: dict(exit=1)}}),
    ("anne", "[proud] Üç kutu! Çöp kamyonu toplar.", {"pause": 1.9, "do": {0: dict(act="happy")}}),
    ("anne", "Sen de söyle: toplar!", {"pause": 2.9, "do": {0: dict(act="idle")}}),
  ]),
]))

CH.append(dict(title="Eyvah! Kedi Çöpü Devirdi", emoji="🐱", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[
      dict(e="🗑️", x=.52, y=YS, size=140), dict(e="@kedi", x=.25, y=Y, size=170),
      dict(e="📰", x=.52, y=Y, size=90, hidden=True), dict(e="🧴", x=.52, y=Y, size=90, hidden=True),
      dict(e="🫙", x=.52, y=Y, size=90, hidden=True), COP(1.4)]), lines=[
    ("anne", "[curious] Aaa, kedicik ne yapıyor?", {"pause": 1.7, "do": {1: dict(act="walk", to=.42)}}),
    ("uras", "[gasps] Eyvah! Kedi kutuyu devirdi!", {"pause": 1.7, "do": {0: dict(act="shake"), 1: dict(act="jump"),
        2: dict(enter=1, to=.34, toy=YS), 3: dict(enter=1, to=.66, toy=YS), 4: dict(enter=1, to=.78, toy=YS)}}),
    ("anne", "Kâğıt, şişe, kavanoz... Hepsi yola döküldü.", {"pause": 1.9, "do": {0: dict(act="idle"), 1: dict(act="sad", say="Miyav!")}}),
    ("baba", "[playful] Eyvah, kamyon geçemiyor!", {"pause": 1.5, "do": {5: dict(enter=1, to=1.0, dur=2.5)}}),
    ("anne", "[warm] Çöpü yere atmayız. Hadi toplayalım!", {"pause": 1.9, "do": {1: dict(act="idle")}}),
  ]),
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[
      dict(e="🗑️", x=.52, y=YS, size=140), dict(e="@kedi", x=.42, y=Y, size=170),
      dict(e="📰", x=.34, y=YS, size=90), dict(e="🧴", x=.66, y=YS, size=90),
      dict(e="🫙", x=.78, y=YS, size=90), COP(1.0, False)]), lines=[
    ("uras", "[excited] Kâğıdı ben alıyorum!", {"pause": 1.5, "do": {2: dict(to=.52, toy=Y - .1)}}),
    ("ada", "Şişeyi de ben!", {"pause": 1.5, "do": {2: dict(exit=1), 3: dict(to=.52, toy=Y - .1)}}),
    ("anne", "Cam kavanozu ben alayım.", {"pause": 1.5, "do": {3: dict(exit=1), 4: dict(to=.52, toy=Y - .1)}}),
    ("anne", "[proud] Yol tertemiz! Aferin size.", {"pause": 1.9, "do": {4: dict(exit=1), 1: dict(act="happy", say="Miyav!")}}),
    ("anne", "Sen de söyle: çöpü yere atmayız!", {"pause": 3.9, "do": {1: dict(act="idle"), 5: dict(to=.38, dur=3.0)}}),
    ("uras", "[excited] Kamyon kutuyu alıyor!", {"pause": 2.5, "do": {5: dict(act="collect"), 0: dict(exit=1)}}),
    ("ada", "[cheering] Teşekkürler çöp kamyonu!", {"cheer": True, "pause": 1.9, "do": {5: dict(act="happy"), 1: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Hangisi Çöp Toplar?", emoji="❓", scenes=[
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="@cop", label="Çöp kamyonu"), dict(emoji="@vinc", label="Vinç"), dict(emoji="@kepce", label="Kepçe")], answer=0), lines=[
    ("anne", "[curious] Hangisi çöp toplar?", {"pause": 3.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Çöp kamyonu!", {"answer": True}),
    ("anne", "[proud] Bravo! Çöp kamyonu toplar.", {"pause": 1.5}),
  ]),
]))

BINS = lambda hidden=False: [dict(e="@kutu_mavi", x=.3, y=Y, size=190, hidden=hidden), dict(e="@kutu_sari", x=.5, y=Y, size=190, hidden=hidden),
                             dict(e="@kutu_yesil", x=.7, y=Y, size=190, hidden=hidden)]
CH.append(dict(title="Renkli Kutular", emoji="🌈", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=BINS(True)), lines=[
    ("anne", "Mavi kutu kâğıdı sever.", {"pause": 1.5, "do": {0: dict(enter=1, say="Kâğıt!")}}),
    ("uras", "Mavi kutu, kâğıt!", {"pause": 2.1, "do": {0: dict(act="happy")}}),
    ("anne", "Sarı kutu plastiği sever.", {"pause": 1.5, "do": {0: dict(act="idle"), 1: dict(enter=1, say="Plastik!")}}),
    ("ada", "Sarı kutu, plastik!", {"pause": 2.1, "do": {1: dict(act="happy")}}),
    ("anne", "Yeşil kutu camı sever.", {"pause": 1.5, "do": {1: dict(act="idle"), 2: dict(enter=1, say="Cam!")}}),
    ("uras", "Yeşil kutu, cam!", {"pause": 2.1, "do": {2: dict(act="happy")}}),
    ("anne", "Sen de söyle: mavi, sarı, yeşil!", {"pause": 3.3, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy")}}),
  ]),
]))

FLY = lambda e: dict(e=e, x=.5, y=.42, size=110, hidden=True)
CH.append(dict(title="Çöpleri Ayırıyoruz", emoji="♻️", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=BINS() + [FLY("📰"), FLY("🧴"), FLY("🫙"), FLY("🗞️")]), lines=[
    ("anne", "Gazete kâğıttır. Hangi kutuya?", {"pause": 2.9, "do": {3: dict(enter=1, act="spin")}}),
    ("ada", "[excited] Mavi kutuya!", {"pause": 1.7, "do": {3: dict(act="idle", to=.3, toy=Y - .12)}}),
    ("anne", "Plastik şişe hangi kutuya?", {"pause": 2.9, "do": {3: dict(exit=1), 0: dict(act="happy", say="Hap!"), 4: dict(enter=1, act="spin")}}),
    ("uras", "Sarı kutuya!", {"pause": 1.7, "do": {0: dict(act="idle"), 4: dict(act="idle", to=.5, toy=Y - .12)}}),
    ("anne", "Cam kavanoz hangi kutuya?", {"pause": 2.9, "do": {4: dict(exit=1), 1: dict(act="happy", say="Hap!"), 5: dict(enter=1, act="spin")}}),
    ("ada", "Yeşil kutuya!", {"pause": 1.7, "do": {1: dict(act="idle"), 5: dict(act="idle", to=.7, toy=Y - .12)}}),
    ("anne", "[proud] Hepsi doğru kutuda!", {"pause": 1.9, "do": {5: dict(exit=1), 2: dict(act="happy", say="Hap!")}}),
    ("baba", "[playful] Gazeteyi yeşil kutuya atıyorum!", {"pause": 1.5, "do": {2: dict(act="idle"), 6: dict(enter=1, to=.66, toy=Y - .16)}}),
    ("ada", "[giggles] Dur babacığım! Mavi kutuya!", {"pause": 1.5, "do": {6: dict(act="shake"), 2: dict(act="shake")}}),
    ("baba", "[laughs] Haklısın kızım!", {"pause": 2.9, "do": {2: dict(act="idle"), 6: dict(act="idle", to=.3, toy=Y - .12)}}),
  ]),
]))

CH.append(dict(title="Kavanoz Hangi Kutuya?", emoji="❓", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="@kutu_mavi", label="Mavi"), dict(emoji="@kutu_sari", label="Sarı"), dict(emoji="@kutu_yesil", label="Yeşil")], answer=2), lines=[
    ("anne", "[curious] Cam kavanoz hangi kutuya?", {"pause": 3.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Yeşil kutuya!", {"answer": True}),
    ("anne", "[proud] Bravo! Cam, yeşil kutuya."),
  ]),
]))

CH.append(dict(title="Güle Güle Çöp Kamyonu", emoji="👋", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[
      dict(e="@kutu_mavi", x=.2, y=YS, size=130), dict(e="@kutu_sari", x=.47, y=YS, size=130),
      dict(e="@kutu_yesil", x=.74, y=YS, size=130), COP()]), lines=[
    ("anne", "Çöp kamyonu geri geldi!", {"pause": 1.5, "do": {3: dict(enter=1, to=.34, dur=3.5)}}),
    ("anne", "Önce mavi kutu.", {"pause": 2.5, "do": {3: dict(act="collect_mavi"), 0: dict(exit=1)}}),
    ("uras", "Sarı kutu!", {"pause": 1.5, "do": {3: dict(act="idle", to=.61)}}),
    ("anne", "Tamam!", {"pause": 2.5, "do": {3: dict(act="collect_sari"), 1: dict(exit=1)}}),
    ("ada", "Şimdi yeşil kutu!", {"pause": 1.5, "do": {3: dict(act="idle", to=.88)}}),
    ("anne", "Yeşil kutu da tamam!", {"pause": 2.5, "do": {3: dict(act="collect_yesil"), 2: dict(exit=1)}}),
    ("baba", "[cheerful] Teşekkürler çöp kamyonu!", {"pause": 1.5, "do": {3: dict(act="happy", say="Düt düt!")}}),
    ("anne", "El salla: güle güle!", {"pause": 2.9, "do": {3: dict(act="idle", to=1.45, dur=3.5)}}),
  ]),
]))

# PEKİŞTİRME SORULARI (kullanıcı, 2026-12-10: öğretici günlerde videonun sonunda, sayısı kapak etiketinde)
CD = ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6})
BIN3 = [dict(emoji="@kutu_mavi", label="Mavi"), dict(emoji="@kutu_sari", label="Sarı"), dict(emoji="@kutu_yesil", label="Yeşil")]
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=BIN3, answer=0), lines=[
    ("anne", "[excited] Şimdi sıra sende! Sana dört soru soracağım. Hazır mısın?", {"pause": 1.5}),
    ("anne", "Gazete kâğıttır. Hangi kutuya?", {"pause": 3.0}),
    CD,
    ("ada", "[excited] Mavi kutuya!", {"answer": True}),
    ("anne", "[proud] Bravo! Kâğıt, mavi kutuya.", {"pause": 1.2}),
  ]),
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=BIN3, answer=1), lines=[
    ("anne", "Plastik şişe hangi kutuya?", {"pause": 3.0}),
    CD,
    ("uras", "Sarı kutuya!", {"answer": True}),
    ("anne", "[proud] Bravo! Plastik, sarı kutuya.", {"pause": 1.2}),
  ]),
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="2️⃣", label="İki"), dict(emoji="3️⃣", label="Üç"), dict(emoji="4️⃣", label="Dört")], answer=1), lines=[
    ("anne", "[curious] Çöp kamyonu kaç kutu topladı?", {"pause": 3.0}),
    CD,
    ("uras", "[excited] Üç!", {"answer": True}),
    ("anne", "[proud] Üç kutu! Çöp kamyonu toplar.", {"pause": 1.2}),
  ]),
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🛣️", label="Yere"), dict(emoji="🗑️", label="Çöp kutusuna")], answer=1), lines=[
    ("anne", "[curious] Çöpü nereye atarız? Yere mi, çöp kutusuna mı?", {"pause": 3.0}),
    CD,
    ("ada", "[excited] Çöp kutusuna!", {"answer": True}),
    ("anne", "[proud] Bravo! Çöp, çöp kutusuna.", {"pause": 1.2}),
    ("anne", "[proud] Dört soruyu da bildin. Aferin sana!", {"cheer": True, "pause": 1.5}),
  ]),
]))

FIN = [dict(e="@cop", x=.3, y=Y, size=240), dict(e="@kutu_mavi", x=.55, y=YS, size=140),
       dict(e="@kutu_sari", x=.68, y=YS, size=140), dict(e="@kutu_yesil", x=.81, y=YS, size=140)]
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family="anne", actors=FIN), lines=[
    ("anne", "[warm] Bugün çöp kamyonunu tanıdık.", {"pause": 1.4, "do": {0: dict(act="happy")}}),
    ("uras", "Çöp kamyonu toplar!", {"pause": 1.7, "do": {0: dict(act="collect")}}),
    ("ada", "Kâğıt, mavi kutuya!", {"pause": 1.7, "do": {0: dict(act="idle"), 1: dict(act="happy")}}),
    ("uras", "Plastik, sarı kutuya!", {"pause": 1.7, "do": {1: dict(act="idle"), 2: dict(act="happy")}}),
    ("ada", "Cam, yeşil kutuya!", {"pause": 1.7, "do": {2: dict(act="idle"), 3: dict(act="happy")}}),
    ("anne", "[proud] Çöpü yere atmayız!", {"pause": 1.9, "do": {3: dict(act="idle"), 0: dict(act="happy")}}),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True, "pause": 1.9, "do": {1: dict(act="happy"), 2: dict(act="happy"), 3: dict(act="happy")}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=3, scenes=[0], hook="HANGİSİ|ÇÖP TOPLAR?",
  cover=dict(who="uras", word="TOPLAR!", color="#2EC4B6", pattern="star", hero="@cop"),
  title="Hangisi Çöp Toplar? 🚛 Çöp Kamyonu mu, Vinç mi, Kepçe mi? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🚛❓",
    hook="Hangisi çöp toplar? Çöp kamyonu mu, vinç mi, kepçe mi? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi çöp toplar? Cevabını yüksek sesle söyle!",
    bullets=["🚛 Taşıtları tanıyoruz", "❓ Minik bilmece: Hangisi çöp toplar?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "çöpkamyonu", "taşıtlar", "pitişler", "çocukvideoları", "bilmece"],
)
