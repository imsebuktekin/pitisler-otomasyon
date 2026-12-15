# 15 Aralık 2026 (salı) — MASAL GÜNÜ: Karga ile Testi (Ezop masalı; olay örgüsü herkesin, metin bize ait)
# Susamış karga testinin dibindeki suya yetişemez; taş taş atarak suyu yükseltir ve içer. Ders: sabırla düşünen çözüm bulur.
# Yeni kahraman: engine/heroes.js "@karga" (2026-12-15). Ekleme: karga suyu sincapla paylaşır.
# Sahnedeki sıra her masal sahnesinde aynı: 0 ağaç, 1 TESTİ, 2 KARGA, 3 SİNCAP, 4-8 taşlar, 9 su damlası (testideki su).
EP = dict(
  date="2026-12-15",
  masal=True,
  title="Karga ile Testi Masalı 🐦‍⬛🏺 | Akıllı Karga Suyu Nasıl İçti? | Pitişler ile Masal Zamanı",
  intro_title="Karga ile Testi Masalı",
  # Kapak: masalın doruk anı — karga gagasında taşla testinin başında, su yükseliyor
  thumbnail=dict(style="masal", title="KARGA İLE|TESTİ", bg="park", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.62,
                 scene=[dict(e="🌳", x=.86, y=.42, size=420), dict(e="🏺", x=.6, y=.66, size=330),
                        dict(e="@karga", x=.44, y=.5, size=430, act="think"), dict(e="🪨", x=.32, y=.8, size=110),
                        dict(e="🪨", x=.4, y=.84, size=90), dict(e="💧", x=.68, y=.36, size=120, act="happy"),
                        dict(e="@sincap", x=.86, y=.72, size=200, act="happy")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🐦‍⬛🏺",
    hook="Susamış karga testinin dibindeki suya yetişemiyor! Akıllı karga suyu nasıl içecek? Anne'nin anlattığı, kahramanlarla canlandırılan bir masal.",
    intro="Anne bugün sana Karga ile Testi masalını anlatıyor. Sıcak bir yaz günü susayan karga bir testi buluyor, ama su çok aşağıda. Karga vazgeçmiyor, düşünüyor ve harika bir fikir buluyor!",
    bullets=[
      "☀️ Sıcak bir yaz günü susayan karga",
      "🏺 Testinin dibinde biraz su",
      "❓ Tahmin sorusu: Karga suyu nasıl içecek?",
      "🪨 Bir taş, iki taş, üç taş... Tıp tıp tıp!",
      "💧 Su yükseliyor, karga suyu içiyor",
      "🤝 Karga suyu sincapla paylaşıyor",
      "⭐ Masalın dersi: Sabırla düşünen çözüm bulur!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Karga suyu nasıl içecek?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Masalın sonunda ders tekrar edilir, çocuğun da söylemesi için beklenir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra şeffaf bir bardağa biraz su koyup içine birlikte küçük taşlar ya da bilyeler atın; suyun nasıl yükseldiğini çocuğunuzla izleyin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek.",
  ),
  hashtags=["masal", "çocukmasalları", "kargailetesti", "pitişler", "masaldinle", "okulöncesi", "ezopmasalları"],
  tags=["karga ile testi", "karga ile testi masalı", "akıllı karga", "çocuk masalları", "masal dinle", "masal", "uyku masalı",
        "hayvan masalları", "ezop masalları", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

P = "park"
KIDS = ["anne", "ada", "uras"]
JX, JY = .56, .78          # testi
STONES = [.72, .77, .82, .87, .92]

def cast(**over):
    base = [dict(e="🌳", x=.16, y=.46, size=380, hidden=True),          # 0 ağaç
            dict(e="🏺", x=JX, y=JY, size=170, hidden=True),           # 1 testi
            dict(e="@karga", x=-.1, y=.3, size=190, hidden=True),      # 2 karga
            dict(e="@sincap", x=.2, y=.34, size=140, hidden=True)]     # 3 sincap (ağaçta)
    base += [dict(e="🪨", x=x, y=.86, size=60, hidden=True) for x in STONES]   # 4-8 taşlar
    base += [dict(e="💧", x=JX, y=JY - .02, size=50, hidden=True)]             # 9 testideki su
    base += [dict(e="@civciv", x=1.1, y=.82, size=110, hidden=True),          # 10 civciv
             dict(e="@kurbaga", x=1.2, y=.84, size=120, hidden=True)]         # 11 kurbağa
    for k, d in over.items():
        base[int(k[1:])].update(d)
    return base

V = dict(hidden=False)
STONES_ON = {f"a{i}": V for i in range(4, 9)}
CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", scenes=[
  dict(bg=P, show=dict(type="story", sign="🌳 Yaz Bahçesi", actors=cast(a0=V, a1=V)), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün yine masal zamanı.", {"cam": "wide", "do": {1: dict(act="happy")}}),
    ("anne", "Susamış bir karganın ve eski bir testinin masalını dinleyeceğiz.", {"cam": "wide", "do": {2: dict(enter=1, act="fly", to=.4, toy=.3)}}),
    ("anne", "[softly] Hazır mısın? Bir varmış, bir yokmuş...", {"sfx": "magic", "cam": "wide", "do": {2: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Susamış Karga", emoji="☀️", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a2=dict(hidden=False, x=.1, y=.28))), lines=[
    ("anne", "[warm] Sıcak mı sıcak bir yaz günüymüş. Güneş tepede parıl parıl parlıyormuş.", {"cam": "wide", "do": {2: dict(act="fly", to=.3)}}),
    ("anne", "Gökyüzünde siyah tüylü, akıllı bir karga uçuyormuş.", {"actor": 2, "do": {2: dict(act="fly", to=.45, toy=.24)}}),
    ("anne", "[tired] Karga çok susamış. Su, biraz su... diye iç çekmiş.", {"actor": 2, "do": {2: dict(act="tired", say="Su, biraz su!")}}),
    ("anne", "Az uçmuş, uz uçmuş, dere tepe düz uçmuş.", {"do": {2: dict(act="fly", to=.82, toy=.3)}}),
    ("anne", "Ama ne bir dere, ne bir göl bulabilmiş.", {"do": {2: dict(act="sad")}}),
  ]),
]))

CH.append(dict(title="Bahçedeki Testi", emoji="🏺", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.9, y=.26))), lines=[
    ("anne", "Derken bir bahçenin ortasında eski bir testi görmüş.", {"do": {1: dict(act="happy"), 2: dict(act="fly", to=.6, toy=.3)}}),
    ("anne", "[excited] Karga sevinçle testinin yanına konmuş.", {"do": {2: dict(act="happy", to=.44, toy=.74)}}),
    ("anne", "Testinin içine bakmış... İçinde biraz su varmış!", {"actor": 2, "do": {2: dict(act="jump", say="Su var!")}}),
    ("anne", "Ama su çok aşağıdaymış, testinin ta dibindeymiş.", {"do": {2: dict(act="sad")}}),
    ("anne", "Karga gagasını uzatmış, uzatmış... ama suya yetişememiş.", {"actor": 2, "do": {2: dict(act="shake", to=.48, say="Yetişemiyorum!")}}),
  ]),
]))

CH.append(dict(title="Testi Çok Ağır", emoji="😓", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.46, y=.74))), lines=[
    ("anne", "Karga testiyi devirmeye çalışmış. İtmiş de itmiş...", {"do": {2: dict(act="shake", to=.5), 1: dict(act="shake")}}),
    ("anne", "Ama testi çok ağırmış, yerinden kıpırdamamış bile.", {"do": {1: dict(act="idle"), 2: dict(act="tired", to=.44)}}),
    ("anne", "O sırada ağaçtaki küçük sincap onu görmüş.", {"do": {3: dict(enter=1, act="jump")}}),
    ("anne", "[squeaky] Karga kardeş, neden böyle üzgünsün? demiş sincap.", {"actor": 3, "do": {3: dict(act="wave", say="Neden üzgünsün?")}}),
    ("anne", "[raspy] Çok susadım ama suya yetişemiyorum, demiş karga.", {"actor": 2, "do": {2: dict(act="sad", say="Çok susadım!")}}),
  ]),
]))

CH.append(dict(title="Sence Karga Ne Yapacak?", emoji="❓", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[dict(emoji="😴", label="Uyuyacak"), dict(emoji="🪨", label="Taş atacak")], answer=1), lines=[
    ("anne", "[curious] Karga suya yetişemiyor. Sence ne yapacak? Uyuyacak mı, taş mı atacak?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Bence taş atacak!", {"answer": True}),
    ("anne", "[softly] Hadi görelim..."),
  ]),
]))

CH.append(dict(title="Karganın Fikri", emoji="💡", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.46, y=.74), a3=V, **STONES_ON)), lines=[
    ("anne", "Karga durmuş ve düşünmüş. Sonra gözleri parlamış!", {"actor": 2, "do": {2: dict(act="happy", say="Buldum!")}}),
    ("anne", "Yerde küçük küçük çakıl taşları varmış.", {"do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy"), 2: dict(act="walk", to=.66)}}),
    ("anne", "Karga bir taşı gagasıyla almış ve testinin içine atmış. Tıp!", {"do": {4: dict(act="idle", to=JX, toy=JY - .08, exit=1), 2: dict(act="fly", to=.5, toy=.62, say="Tıp!")}}),
    ("anne", "Sonra bir taş daha atmış... Tıp!", {"do": {5: dict(to=JX, toy=JY - .08, exit=1), 2: dict(act="fly", to=.52, toy=.6, say="Tıp!"), 6: dict(act="idle")}}),
    ("anne", "[excited] Bakın! Testideki su biraz yükselmiş.", {"do": {9: dict(enter=1, act="happy", toy=JY - .06), 2: dict(act="jump", to=.44, toy=.74)}}),
  ]),
]))

CH.append(dict(title="Tıp! Tıp! Tıp!", emoji="🪨", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.44, y=.74), a3=V,
       a6=V, a7=V, a8=V, a9=dict(hidden=False, y=JY - .06))), lines=[
    ("anne", "Karga hiç vazgeçmemiş. Bir taş daha atmış.", {"do": {6: dict(to=JX, toy=JY - .08, exit=1), 2: dict(act="fly", to=.5, toy=.6, say="Tıp!")}}),
    ("anne", "Bir taş daha... Bir taş daha...", {"do": {7: dict(to=JX, toy=JY - .08, exit=1), 8: dict(to=JX, toy=JY - .08, exit=1), 2: dict(act="fly", to=.52, toy=.58, say="Tıp tıp!"), 9: dict(toy=JY - .1)}}),
    ("anne", "[excited] Su yükselmiş, yükselmiş, testinin ağzına kadar gelmiş!", {"do": {9: dict(toy=JY - .16, act="happy"), 2: dict(act="happy", to=.46, toy=.72), 3: dict(act="cheer")}}),
    ("anne", "[excited] Karga gagasını uzatmış ve lık lık lık suyu içmiş!", {"actor": 2, "do": {2: dict(act="happy", to=.5, toy=.66, say="Lık lık lık!")}}),
    ("anne", "[raspy] Oh be! Ne kadar serinledim! demiş karga.", {"actor": 2, "do": {2: dict(act="cheer", to=.44, toy=.74, say="Oh be!")}}),
  ]),
]))

CH.append(dict(title="Su Paylaşılınca", emoji="🤝", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.44, y=.74), a3=V, a9=dict(hidden=False, y=JY - .16))), lines=[
    ("anne", "O sırada sincap da ağaçtan inmiş. Onun da dili kurumuş.", {"do": {3: dict(act="run", to=.7, toy=.82)}}),
    ("anne", "[raspy] Gel sincap kardeş, sen de iç! demiş karga.", {"actor": 2, "do": {2: dict(act="wave", say="Sen de iç!")}}),
    ("anne", "[squeaky] Teşekkür ederim karga kardeş! demiş sincap ve suyu içmiş.", {"actor": 3, "do": {3: dict(act="happy", to=.64, toy=.74, say="Teşekkürler!")}}),
    ("anne", "İki arkadaş testinin başında oturup serinlemişler.", {"cam": "wide", "do": {2: dict(act="happy"), 3: dict(act="happy"), 9: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Bütün Bahçe Su İçti", emoji="🌻", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.42, y=.74), a3=dict(hidden=False, x=.64, y=.8),
       a9=dict(hidden=False, y=JY - .06), a4=dict(hidden=False, x=.25), a5=dict(hidden=False, x=.29),
       a6=dict(hidden=False, x=.33), a7=dict(hidden=False, x=.86))), lines=[
    ("anne", "Az sonra bahçeye minik bir civciv ile yeşil bir kurbağa gelmiş.", {"do": {10: dict(enter=1, x=1.05, act="walk", to=.7), 11: dict(enter=1, x=1.1, act="jump", to=.8)}}),
    ("anne", "[squeaky] Biz de çok susadık! demişler.", {"actor": 10, "do": {10: dict(act="sad", say="Susadık!"), 11: dict(act="sad")}}),
    ("anne", "Ama testideki su yine azalmış, aşağıya inmiş.", {"do": {9: dict(act="idle"), 2: dict(act="shake")}}),
    ("anne", "[raspy] Korkmayın, ne yapacağımızı biliyorum! demiş karga.", {"actor": 2, "do": {2: dict(act="happy", say="Biliyorum!")}}),
    ("anne", "Herkes birer taş getirip testiye atmış. Tıp, tıp, tıp, tıp!", {"do": {4: dict(to=JX, toy=JY - .08, exit=1), 5: dict(to=JX, toy=JY - .08, exit=1),
      6: dict(to=JX, toy=JY - .08, exit=1), 7: dict(to=JX, toy=JY - .08, exit=1), 3: dict(act="jump"), 10: dict(act="jump"), 11: dict(act="jump")}}),
    ("anne", "[excited] Su yeniden yükselmiş, testinin ağzına gelmiş!", {"do": {9: dict(toy=JY - .16, act="happy")}}),
    ("anne", "Herkes sırayla suyu içmiş ve sevinçle zıplamış.", {"cam": "wide", "do": {2: dict(act="cheer"), 3: dict(act="happy"), 10: dict(act="happy"), 11: dict(act="jump")}}),
    ("anne", "[warm] O gün bahçede kimse susuz kalmamış.", {"cam": "wide", "do": {2: dict(act="happy"), 10: dict(act="idle"), 11: dict(act="idle")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", scenes=[
  dict(bg=P, show=dict(type="story", sign="⭐ Masalın Dersi", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.42, y=.74),
       a3=dict(hidden=False, x=.7, y=.8), a9=dict(hidden=False, y=JY - .16))), lines=[
    ("anne", "[warm] Karga çok susamıştı ama hemen vazgeçmedi.", {"cam": "wide", "do": {2: dict(act="idle")}}),
    ("anne", "Durdu, düşündü ve akıllıca bir yol buldu.", {"cam": "wide", "do": {2: dict(act="happy")}}),
    ("anne", "[warm] Masalın dersi şu: Sabırla düşünen, çözüm bulur!", {"cam": "wide", "do": {3: dict(act="happy"), 9: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Düşünürüm, bulurum!", {"pause": 2.0, "do": {2: dict(act="cheer"), 3: dict(act="cheer")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri kargaya, biri sincaba, biri de bu masalı dinleyen sana!",
     {"sfx": "magic", "cam": "wide", "do": {2: dict(act="spin"), 3: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: masalın en heyecanlı anı (taş taş, su yükseliyor, karga içiyor)
EP["short"] = dict(
  chapter=6, scenes=[0], hook="SU|YÜKSELDİ!",
  cover=dict(who="ada", word="TIP TIP!", color="#2EC4B6", pattern="star", hero="@karga"),
  title="Akıllı Karga Suyu Nasıl İçti? 🐦‍⬛🏺 Tıp Tıp Tıp! | Pitişler #shorts",
  description=dict(
    greeting_emoji="🐦‍⬛🏺",
    hook="Karga testiye bir taş, bir taş daha atıyor... Su yükseliyor! Karga ile Testi masalının en heyecanlı anı.",
    intro="Karga ile Testi masalının en heyecanlı anı.",
    bullets=["🪨 Karga taş taş atıyor", "💧 Su yükseliyor"],
    question="❓ Sence karga kaç taş attı?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "kargailetesti", "pitişler", "çocukmasalları"],
)
