# 23 Aralık 2026 (çarşamba) — MASAL GÜNÜ: Bremen Mızıkacıları (Grimm/halk masalı; olay örgüsü herkesin, metin bize ait)
# Yaratıcı yorum (konu havuzu ★2): dört dost evdeki eşyalardan çalgı yapıp bando kurar (şarkısız; ritim ve sesler).
# Haydut yok: ormandaki kulübede yalnız ve sessiz bir akşam geçiren kurt ile tilki, kule olup çalan dostların müziğine şaşırır,
# sonra hep birlikte konser verirler. Ders: herkesin bir yeteneği vardır; birlikte çalınca en güzel müzik çıkar.
# Işık: farm@sabah (başlangıç) → park (neşeli yolculuk) → orman@gunbatimi (yorgunluk) → orman@gece (merak) → orman@masal (konser).
# Kredi modu: tasarruf (Anne eleven_flash_v2_5). Görseller 3B katalogdan (kredisiz), film yönetmeni sahneleri çeker.
# Sahnedeki sıra: 0 EŞEK, 1 KÖPEK, 2 KEDİ, 3 HOROZ, 4 KURT, 5 TİLKİ, 6 kulübe, 7 masa, 8 davul, 9 trompet, 10 tencere, 11 fener.
EP = dict(
  date="2026-12-23",
  masal=True,
  title="Bremen Mızıkacıları Masalı 🫏🎺 | Dört Dostun Bandosu | Pitişler ile Masal Zamanı",
  intro_title="Bremen Mızıkacıları",
  thumbnail=dict(style="masal", title="BREMEN|MIZIKACILARI", bg="farm@gunbatimi", badge="{DK} DAKİKA • MASAL", badge_yer="sol", glow_x=.72,
                 scene=[dict(e="@horoz", x=.6615, y=.182, size=270, z=1, act="happy"),
                        dict(e="@kedi", x=.677, y=.338, size=345, z=2, act="happy"),
                        dict(e="@kopek", x=.654, y=.525, size=410, z=3, act="happy", flip=True),
                        dict(e="@esek", x=.7135, y=.7056, size=640, z=4, act="happy"),
                        dict(e="@trompet", x=.88, y=.80, size=270, z=5, rot=-10),
                        dict(e="@davul", x=.4167, y=.642, size=255, z=.5)]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🫏🎺",
    hook="Yaşlı eşek, köpek, kedi ve horoz müzisyen olmak için yola çıkıyor! Tencereden davul, kovadan trompet... Ormandaki kulübede neler olacak? Anne'nin anlattığı, kahramanlarla canlandırılan bir masal.",
    intro="Anne bugün sana Bremen Mızıkacıları masalını anlatıyor. Dört dost yolda tanışıyor, eşyalardan çalgı yapıyor ve gece ormanda üst üste çıkıp ilk konserlerini veriyor!",
    bullets=[
      "🫏 Yaşlı eşek müzisyen olmaya karar veriyor",
      "🐶🐱🐓 Köpek, kedi ve horoz bandoya katılıyor",
      "🥁 Tencereden davul, kaşıktan baget: kendi çalgımızı yapıyoruz",
      "❓ Soru: Ü-ürü-üü diye kim öter?",
      "🌙 Gece ormanda ışıklı bir kulübe",
      "🗼 Üst üste dört dost: kule konseri!",
      "⭐ Masalın dersi: Herkesin bir yeteneği var, birlikte daha güzel!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Ü-ürü-üü diye kim öter?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Her hayvanın sesi bir ritme dönüşür, çocuk sesleri tekrar ederek masala katılır. Sahneler 3B film gibi akar; ışık masalın duygusuna göre değişir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evde bir tencere ve tahta kaşıkla davul yapın, her aile üyesi bir hayvan sesi seçsin ve küçük bir bando kurun. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek.",
  ),
  hashtags=["masal", "çocukmasalları", "bremenmızıkacıları", "pitişler", "masaldinle", "okulöncesi"],
  tags=["bremen mızıkacıları masalı", "bremen mızıkacıları", "eşek köpek kedi horoz masalı", "çocuk masalları", "masal dinle",
        "masal", "uyku masalı", "hayvan masalları", "grimm masalları", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

KIDS = ["anne", "ada", "uras"]
Y = .82

def cast(**over):
    base = [dict(e="@esek", x=.3, y=Y, size=420, hidden=True),           # 0 eşek
            dict(e="@kopek", x=.5, y=Y, size=330, hidden=True),          # 1 köpek
            dict(e="@kedi", x=.66, y=Y, size=290, hidden=True),          # 2 kedi
            dict(e="@horoz", x=.8, y=Y, size=270, hidden=True),          # 3 horoz
            dict(e="@kurt", x=.62, y=Y, size=360, hidden=True),          # 4 kurt
            dict(e="@tilki", x=.82, y=Y, size=320, hidden=True),         # 5 tilki
            dict(e="@ev", x=.78, y=.7, size=620, hidden=True),           # 6 kulübe
            dict(e="@masa", x=.72, y=Y, size=280, hidden=True),          # 7 masa
            dict(e="@davul", x=.5, y=Y, size=200, hidden=True),          # 8 davul
            dict(e="@trompet", x=.3, y=.7, size=190, hidden=True),       # 9 trompet
            dict(e="@tencere", x=.66, y=Y, size=170, hidden=True),       # 10 tencere
            dict(e="@fener", x=.6, y=.64, size=170, hidden=True)]        # 11 fener
    for k, d in over.items():
        base[int(k[1:])].update(d)
    return base

V = dict(hidden=False)
CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", ara="Bremen Mızıkacıları masalı nasıl anlatılır?", scenes=[
  dict(ifade=True, bg="farm@sabah", show=dict(type="story", sign="🎺 Bremen Mızıkacıları", actors=cast()), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün *Bremen Mızıkacıları* masalını dinleyeceğiz!", {"cam": "genis", "pause": 2.0, "do": {0: dict(enter=1, x=-.1, act="walk", to=.34)}}),
    ("anne", "[whispers] Hazır mısın? [softly] Bir varmış... bir yokmuş...", {"sfx": "magic", "pause": 2.2, "do": {0: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Yaşlı Eşek", emoji="🫏", ara="Bremen Mızıkacıları masalında eşek neden yola çıkar?", scenes=[
  dict(ifade=True, bg="farm@sabah", show=dict(type="story", actors=cast(a0=dict(hidden=False, x=.34))), lines=[
    ("anne", "[warmly] Bir zamanlar bir çiftlikte yaşlı ama *neşeli* bir eşek yaşarmış.", {"pause": 2.2, "do": {0: dict(act="idle")}}),
    ("anne", "[sad] Eşek artık ağır çuvalları taşıyamıyormuş. [happy] Ama şarkı söylemeyi *çok* seviyormuş!", {"pause": 2.4, "do": {0: dict(act="sad")}}),
    ("anne", "[excited] Ben *müzisyen* olacağım! Bremen şehrine gidip bando kuracağım! [warmly] demiş bir sabah.", {"pause": 2.3, "do": {0: dict(act="happy", say="Bremen'e!")}}),
    ("anne", "Eski bir kovayı trompet yapmış ve yola koyulmuş. [playful] Aiii-aaa! Aiii-aaa!", {"pause": 3.2, "do": {9: dict(enter=1, x=.44), 0: dict(act="walk", to=.9)}}),
  ]),
]))

CH.append(dict(title="Köpek ve Kedi Katıldı", emoji="🐶", ara="Masalda köpek ve kedi hangi çalgıyı çalar?", scenes=[
  dict(ifade=True, bg="park", show=dict(type="story", actors=cast(a0=dict(hidden=False, x=-.1), a1=dict(hidden=False, x=.6, act="sad"))), lines=[
    ("anne", "[curious] Yolda yorgun bir köpekle karşılaşmış.", {"pause": 2.4, "do": {0: dict(act="walk", to=.3)}}),
    ("anne", "[sad] Köpek artık hızlı koşamıyormuş, *çok* üzgünmüş.", {"pause": 2.2, "do": {1: dict(act="sad")}}),
    ("anne", "[excited] Gel benimle! Sen de *davul* çal! [warmly] demiş eşek.", {"pause": 2.2, "do": {0: dict(act="talk", say="Gel benimle!")}}),
    ("anne", "Köpek kuyruğuyla davula vurmuş: [playful] Bum, bum, *hav!*", {"pause": 3.2, "do": {8: dict(enter=1, x=.48), 1: dict(act="happy", say="Bum bum hav!")}}),
    ("anne", "[softly] Biraz ileride bir kedi mırlıyormuş.", {"pause": 2.4, "do": {2: dict(enter=1, x=.84, act="sad"), 0: dict(act="walk", to=.22), 1: dict(act="walk", to=.42)}}),
    ("anne", "[happy] Kedi bir tencere ile kaşık bulmuş: Tın tın, *miyav!*", {"pause": 3.2, "do": {10: dict(enter=1, x=.7), 2: dict(act="walk", to=.62, say="Tın tın miyav!")}}),
  ]),
]))

CH.append(dict(title="Horoz da Geldi", emoji="🐓", ara="Bremen Mızıkacıları masalındaki dört hayvan kimdir?", scenes=[
  dict(ifade=True, bg="park", show=dict(type="story", actors=cast(a0=dict(hidden=False, x=.14), a1=dict(hidden=False, x=.3), a2=dict(hidden=False, x=.46))), lines=[
    ("anne", "[curious] Derken bir horoz, *bütün* gücüyle ötmüş.", {"pause": 2.4, "do": {3: dict(enter=1, x=.76, act="happy")}}),
    ("anne", "[excited] Ü-ürü-üü! Ü-ürü-üü!", {"sfx": "rooster", "pause": 2.4, "do": {3: dict(act="talk", say="Ü-ürü-üü!")}}),
    ("anne", "[happy] Ne *güzel* sesin var! Bizim bandomuza gel! [warmly] demiş dostlar.", {"pause": 2.2, "do": {0: dict(act="happy", say="Bandoya gel!")}}),
    ("anne", "Böylece *dört* dost olmuşlar: eşek, köpek, kedi ve horoz.", {"cam": "genis", "pause": 2.6, "do": {3: dict(act="walk", to=.62), 0: dict(act="idle"), 1: dict(act="idle"), 2: dict(act="idle")}}),
    ("anne", "[playful] Aiii-aaa, bum bum hav, tın tın miyav, ü-ürü-üü! [happy] *Hep* birlikte yola devam etmişler.", {"cam": "genis", "pause": 3.4, "do": {0: dict(act="walk", to=1.1), 1: dict(act="walk", to=1.2), 2: dict(act="walk", to=1.3), 3: dict(act="walk", to=1.4)}}),
  ]),
]))

CH.append(dict(title="Kim Ötüyor?", emoji="❓", ara="Ü-ürü-üü diye hangi hayvan öter?", scenes=[
  dict(bg="park", cast=KIDS, show=dict(type="choice", options=[dict(emoji="@horoz", label="Horoz"), dict(emoji="@kedi", label="Kedi"),
       dict(emoji="@kopek", label="Köpek")], answer=0), lines=[
    ("anne", "[curious] Bandoda kim ü-ürü-üü diye ötüyor? Horoz mu, kedi mi, köpek mi?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Horoz!", {"answer": True}),
    ("anne", "[proud] Bravo! Horoz ü-ürü-üü diye öter.", {"pause": 1.0}),
  ]),
]))

CH.append(dict(title="Ormanda Akşam", emoji="🌲", ara="Bremen Mızıkacıları ormanda ne gördü?", scenes=[
  dict(bg="orman@gunbatimi", show=dict(type="story", actors=cast()), lines=[
    ("anne", "[softly] Akşam olmuş. Dört dost ormanın içinde çok yorulmuşlar.", {"cam": "genis", "pause": 2.4, "do": {0: dict(enter=1, x=-.1, act="walk", to=.22), 1: dict(enter=1, x=-.2, act="walk", to=.36), 2: dict(enter=1, x=-.3, act="walk", to=.5), 3: dict(enter=1, x=-.4, act="walk", to=.64)}}),
    ("anne", "[sadly] Bremen çok uzaktaymış. Karınları da acıkmış.", {"pause": 2.4, "do": {0: dict(act="sad"), 1: dict(act="sad"), 2: dict(act="idle"), 3: dict(act="idle")}}),
    ("anne", "[curious] Horoz bir ağaca çıkıp etrafa bakmış. Işık görüyorum! Orada bir kulübe var! demiş.", {"pause": 2.4, "do": {3: dict(act="happy", toy=.5, say="Işık var!")}}),
  ]),
]))

CH.append(dict(title="Işıklı Kulübe", emoji="🏡", ara="Bremen Mızıkacıları kulübede kimi buldu?", scenes=[
  dict(bg="orman@gece", show=dict(type="story", actors=cast(a6=V, a11=dict(hidden=False, x=.6), a7=dict(hidden=False, x=.72),
       a4=dict(hidden=False, x=.6, act="sad"), a5=dict(hidden=False, x=.84, act="sad"))), lines=[
    ("anne", "[softly] Kulübenin önünde bir kurt ile bir tilki oturuyormuş.", {"cam": "genis", "pause": 2.4, "do": {4: dict(act="idle"), 5: dict(act="idle")}}),
    ("anne", "[sadly] Ne sessiz bir gece... Hiç müzik yok, demiş tilki.", {"pause": 2.4, "do": {5: dict(act="sad", say="Ne sessiz...")}}),
    ("anne", "[deep voice] Keşke biri bize müzik çalsa, demiş kurt.", {"pause": 2.4, "do": {4: dict(act="sad", say="Keşke müzik olsa")}}),
    ("anne", "[whispering] Dört dost çalıların arkasından bakmış ama göremiyorlarmış.", {"pause": 2.4, "do": {0: dict(enter=1, x=.12, act="idle"), 1: dict(enter=1, x=.26, act="idle")}}),
  ]),
]))

TOWER = dict(a0=dict(hidden=False, x=.26, y=.82), a1=dict(hidden=False, x=.26, y=.6), a2=dict(hidden=False, x=.26, y=.42), a3=dict(hidden=False, x=.26, y=.26))
CH.append(dict(title="Kule Konseri", emoji="🗼", ara="Bremen Mızıkacıları neden üst üste çıktı?", scenes=[
  dict(ifade=True, bg="orman@gece", show=dict(type="story", actors=cast(a6=V, a11=dict(hidden=False, x=.6), a7=dict(hidden=False, x=.72),
       a4=dict(hidden=False, x=.6), a5=dict(hidden=False, x=.84), a0=dict(hidden=False, x=.26),
       a1=dict(x=.26, y=.6), a2=dict(x=.26, y=.42), a3=dict(x=.26, y=.26))), lines=[
    ("anne", "[mischievously] Üst üste çıkalım! [warmly] demiş eşek.", {"pause": 2.2, "do": {0: dict(act="talk", say="Üst üste!")}}),
    ("anne", "[happy] Köpek, *hop* diye eşeğin sırtına çıkmış.", {"pause": 2.6, "do": {1: dict(enter=1)}}),
    ("anne", "Kedi, köpeğin sırtına...", {"pause": 2.4, "do": {2: dict(enter=1)}}),
    ("anne", "[excited] Horoz da *en* tepeye!", {"pause": 2.6, "do": {3: dict(enter=1)}}),
    ("anne", "[whispers] Bir... [excited] iki... [shouting] *üç!* [happy] Ve *hep* birlikte çalmaya başlamışlar!", {"cam": "genis", "pause": 2.0, "do": {i: dict(act="happy", bekle=1.6) for i in range(4)}}),
    ("anne", "[playful] Aiii-aaa! Bum bum, *hav!* Tın tın, *miyav!* [shouting] Ü-ürü-üü!", {"sfx": "rooster", "cam": "genis", "pause": 3.4, "do": {0: dict(act="happy", sure=12, say="Aiii-aaa!"), 1: dict(act="happy", sure=12), 2: dict(act="happy", sure=12), 3: dict(act="happy", sure=12, say="Ü-ürü-üü!")}}),
  ]),
]))

CH.append(dict(title="Hep Birlikte Konser", emoji="🎶", ara="Bremen Mızıkacıları masalı nasıl biter?", scenes=[
  dict(ifade=True, bg="orman@masal", show=dict(type="story", actors=cast(a6=V, a11=dict(hidden=False, x=.6), a7=dict(hidden=False, x=.76),
       a4=dict(hidden=False, x=.66), a5=dict(hidden=False, x=.88), **TOWER)), lines=[
    ("anne", "[gasps] Kurt ile tilki yerlerinden *hop* diye sıçramışlar!", {"pause": 2.4, "do": {4: dict(act="happy"), 5: dict(act="happy")}}),
    ("anne", "[softly] Ama korkmamışlar... [happy] Gülümsemişler ve alkışlamışlar!", {"sfx": "cheer", "pause": 2.4, "do": {4: dict(act="happy", say="Bravo!"), 5: dict(act="happy")}}),
    ("anne", "[deep voice] Ne *güzel* müzik! Gelin, bizimle sofraya oturun! [warmly] demiş kurt.", {"pause": 2.3, "do": {4: dict(act="talk", say="Sofraya buyurun!")}}),
    ("anne", "Dört dost kuleden inmiş. Tilki *sıcacık* bir çorba getirmiş.", {"pause": 2.6, "do": {3: dict(to=.1, toy=.82), 2: dict(to=.4, toy=.82), 1: dict(to=.52, toy=.82), 10: dict(enter=1, x=.76)}}),
    ("anne", "[excited] Sonra kurt da davula, tilki de tencereye vurmuş. *Altı* kişilik bir bando olmuşlar!", {"cam": "genis", "pause": 3.4, "do": {4: dict(act="happy"), 5: dict(act="happy"), 1: dict(act="happy"), 0: dict(act="happy"), 2: dict(act="happy"), 3: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Yeni Evimiz", emoji="🏡", ara="Bremen Mızıkacıları sonunda nerede yaşadı?", scenes=[
  dict(bg="orman@masal", show=dict(type="story", actors=cast(a6=V, a11=dict(hidden=False, x=.6), a0=dict(hidden=False, x=.14), a1=dict(hidden=False, x=.3),
       a2=dict(hidden=False, x=.44), a3=dict(hidden=False, x=.56), a4=dict(hidden=False, x=.7), a5=dict(hidden=False, x=.86))), lines=[
    ("anne", "[warm] Dört dost Bremen'e hiç gitmemiş. Neden mi?", {"cam": "genis", "pause": 2.2, "do": {0: dict(act="idle")}}),
    ("anne", "Çünkü aradıkları şeyi bulmuşlar: Onları seven yeni arkadaşlar!", {"pause": 2.4, "do": {i: dict(act="happy") for i in range(6)}}),
    ("anne", "[warm] Her akşam kulübenin önünde konser vermişler. Bütün orman dinlemeye gelmiş.", {"cam": "genis", "pause": 2.6, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy"), 3: dict(act="happy", say="Ü-ürü-üü!")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", ara="Bremen Mızıkacıları masalının dersi nedir?", scenes=[
  dict(bg="farm@gunbatimi", show=dict(type="story", sign="⭐ Masalın Dersi", actors=cast(a0=dict(hidden=False, x=.2), a1=dict(hidden=False, x=.38),
       a2=dict(hidden=False, x=.54), a3=dict(hidden=False, x=.68), a8=dict(hidden=False, x=.84), a9=dict(hidden=False, x=.84, y=.6))), lines=[
    ("anne", "[warm] Eşek yaşlıydı, köpek yorgundu. Ama hepsinin güzel bir yeteneği vardı.", {"cam": "genis", "pause": 2.2, "do": {0: dict(act="happy")}}),
    ("anne", "[warm] Masalın dersi şu: Herkesin bir yeteneği vardır. Birlikte çalınca en güzel müzik çıkar!", {"cam": "genis", "pause": 2.2, "do": {1: dict(act="happy"), 2: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen de çal: Bum bum, tın tın, ü-ürü-üü!", {"pause": 3.2, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy"), 3: dict(act="happy", say="Ü-ürü-üü!")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri eşeğe, biri horoza, biri de bu masalı dinleyen sana!", {"sfx": "magic", "cam": "genis", "pause": 2.2, "do": {i: dict(act="happy") for i in range(4)}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: dört dost üst üste çıkıp ilk konserini veriyor
EP["short"] = dict(
  chapter=7, scenes=[0], hook="ÜST ÜSTE|DÖRT DOST!",
  cover=dict(who="ada", word="Ü-ÜRÜ-ÜÜ!", color="#F7941D", hero="@horoz"),
  title="Üst Üste Dört Dost! 🫏🐶🐱🐓 Bremen Mızıkacıları | Pitişler #shorts",
  description=dict(
    greeting_emoji="🫏🎺",
    hook="Eşek, köpek, kedi ve horoz üst üste çıkıp ilk konserini veriyor!",
    intro="Bremen Mızıkacıları masalının en sevilen anı.",
    bullets=["🗼 Hayvan kulesi", "🎶 Aiii-aaa, bum bum, tın tın, ü-ürü-üü!"],
    question="❓ Sen hangi hayvanın sesini çıkarırsın?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "bremenmızıkacıları", "pitişler", "çocukmasalları"],
)
