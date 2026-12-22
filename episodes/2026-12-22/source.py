# 22 Aralık 2026 (salı) — MASAL GÜNÜ: Üç Küçük Domuzcuk (halk masalı; olay örgüsü herkesin, metin bize ait)
# Yaratıcı yorum (konu havuzu ★1): her domuzcuk kendi evini tasarlar; en büyüğü tuğla evi kepçe ve mikserle sabırla yapar.
# Kurt korkutucu değil: üşüyen, huysuz bir kurt; evleri üfler, tuğla eve gücü yetmez, sonunda özür diler ve yardım eder.
# Ders: sağlam iş sabır ve emek ister; birlikte yapınca daha güzel olur. Kredi modu: tasarruf (Anne eleven_flash_v2_5).
# Sahnedeki sıra: 0 ağaç, 1 saman ev, 2 tahta ev, 3 tuğla ev, 4 MİNİK, 5 ORTANCA, 6 BÜYÜK domuzcuk, 7 KURT, 8 kepçe, 9 mikser, 10 çorba.
EP = dict(
  date="2026-12-22",
  masal=True,
  title="Üç Küçük Domuzcuk Masalı 🐷🏠 | Saman, Tahta, Tuğla Ev | Pitişler ile Masal Zamanı",
  intro_title="Üç Küçük Domuzcuk",
  thumbnail=dict(style="masal", title="ÜÇ KÜÇÜK|DOMUZCUK", bg="park", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.66,
                 scene=[dict(e="@ev_tugla", x=.8, y=.5, size=330), dict(e="@domuz", x=.42, y=.66, size=230, act="happy"),
                        dict(e="@domuz", x=.56, y=.68, size=200, act="cheer"), dict(e="@domuz", x=.68, y=.7, size=170, act="happy"),
                        dict(e="@kurt", x=.16, y=.66, size=250, act="idle")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🐷🏠",
    hook="Üç küçük domuzcuk kendi evlerini yapıyor: saman ev, tahta ev ve tuğla ev. Huysuz kurt gelip üfleyince hangisi sağlam kalacak? Anne'nin anlattığı, kahramanlarla canlandırılan bir masal.",
    intro="Anne bugün sana Üç Küçük Domuzcuk masalını anlatıyor. Minik domuzcuk hızlıca saman ev, ortanca tahta ev yapıyor; büyük domuzcuk ise kepçe ve mikserle sabırla tuğla ev kuruyor.",
    bullets=[
      "🐷🐷🐷 Üç kardeş kendi evini tasarlıyor",
      "🌾 Saman ev ve 🪵 tahta ev çabucak bitiyor",
      "🧱 Tuğla ev: kepçe kazıyor, mikser harç getiriyor",
      "❓ Soru: Hangi ev en sağlam?",
      "🐺 Huysuz kurt üflüyor: Huuuu!",
      "🍲 Kurt özür diliyor, sıcak çorba",
      "⭐ Masalın dersi: Sağlam iş sabır ister, birlikte daha güzel!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Hangi ev en sağlam?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Üç ev yan yana gösterilerek malzemeler karşılaştırılır; kurt korkutucu değildir, sonunda özür diler ve yardım eder.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evde yastıktan, kâğıttan ve tahta bloklardan üç ev yapın, birlikte üfleyip hangisinin sağlam kaldığına bakın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek.",
  ),
  hashtags=["masal", "çocukmasalları", "üçküçükdomuzcuk", "pitişler", "masaldinle", "okulöncesi"],
  tags=["üç küçük domuzcuk masalı", "üç küçük domuz", "domuzcuklar ve kurt", "çocuk masalları", "masal dinle", "masal",
        "uyku masalı", "hayvan masalları", "saman ev tahta ev tuğla ev", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

F = "park"
KIDS = ["anne", "ada", "uras"]
HX = {1: .2, 2: .5, 3: .8}     # evlerin yeri
HY, PY = .6, .83               # ev ve domuzcuk hizası

def cast(**over):
    base = [dict(e="🌳", x=.04, y=.42, size=300, hidden=True),                        # 0 ağaç
            dict(e="@ev_saman", x=HX[1], y=HY, size=340, hidden=True),                # 1
            dict(e="@ev_tahta", x=HX[2], y=HY, size=340, hidden=True),                # 2
            dict(e="@ev_tugla", x=HX[3], y=HY, size=350, hidden=True),                # 3
            dict(e="@domuz", x=.3, y=PY, size=170, hidden=True),                      # 4 minik
            dict(e="@domuz", x=.42, y=PY - .01, size=195, hidden=True),               # 5 ortanca
            dict(e="@domuz", x=.54, y=PY - .02, size=220, hidden=True),               # 6 büyük
            dict(e="@kurt", x=-.15, y=PY - .02, size=250, hidden=True),               # 7 kurt
            dict(e="@kepce", x=.62, y=PY - .02, size=230, hidden=True),               # 8
            dict(e="@mikser", x=.95, y=PY - .02, size=250, hidden=True),              # 9
            dict(e="🍲", x=.72, y=.62, size=80, hidden=True),                         # 10 çorba
            dict(e="@ev_tugla", x=HX[1], y=HY, size=330, hidden=True),                # 11 yeni tuğla ev (minik)
            dict(e="@ev_tugla", x=HX[2], y=HY, size=330, hidden=True)]                # 12 yeni tuğla ev (ortanca)
    for k, d in over.items():
        base[int(k[1:])].update(d)
    return base

V = dict(hidden=False)
PIGS = dict(a4=V, a5=V, a6=V)
def blow(house):    # ev uçup gider
    return {house: dict(act="spin", toy=HY - .5, exit=1, dur=1.5)}
CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", ara="Üç Küçük Domuzcuk masalı nasıl anlatılır?", scenes=[
  dict(bg=F, show=dict(type="story", sign="🏠 Domuzcukların Ormanı", actors=cast(a0=V)), lines=[
    ("anne", "[warm] Merhaba çocuklar! Bugün Üç Küçük Domuzcuk masalını dinleyeceğiz.", {"pause": 2.4, "cam": "wide", "do": {4: dict(enter=1, x=-.05, act="run", to=.3), 5: dict(enter=1, x=-.1, act="run", to=.42), 6: dict(enter=1, x=-.15, act="walk", to=.54)}}),
    ("anne", "[softly] Hazır mısın? Bir varmış, bir yokmuş...", {"pause": 1.3, "sfx": "magic", "cam": "wide", "do": {4: dict(act="jump"), 5: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Üç Kardeş", emoji="🐷", ara="Üç küçük domuzcuk kimdir?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, **PIGS)), lines=[
    ("anne", "[warm] Bir zamanlar, yeşil bir ormanın kenarında üç küçük domuzcuk kardeş yaşarmış.", {"pause": 1.3, "cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy")}}),
    ("anne", "En küçüğü Minik, oyun oynamayı çok severmiş.", {"pause": 1.3, "actor": 4, "do": {4: dict(act="jump", say="Oyun!")}}),
    ("anne", "Ortancası şarkı söylemeyi severmiş.", {"pause": 1.3, "actor": 5, "do": {5: dict(act="spin", say="La la la!")}}),
    ("anne", "En büyüğü ise bir şeyler yapmayı, kurmayı severmiş.", {"pause": 1.3, "actor": 6, "do": {6: dict(act="wave")}}),
    ("anne", "[excited] Bir gün üç kardeş karar vermiş: Herkes kendi evini yapacak!", {"pause": 1.3, "cam": "wide", "do": {4: dict(act="cheer"), 5: dict(act="cheer"), 6: dict(act="cheer", say="Herkes kendi evini!")}}),
  ]),
]))

CH.append(dict(title="Saman Ev", emoji="🌾", ara="Saman ev nasıl yapılır?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, **PIGS)), lines=[
    ("anne", "[warm] Minik domuzcuk bir yığın saman bulmuş.", {"pause": 1.3, "actor": 4, "do": {4: dict(act="walk", to=.12)}}),
    ("anne", "Samanları üst üste koymuş, bağlamış... ve çabucak bir saman ev yapmış!", {"pause": 2.4, "do": {4: dict(act="shake"), 1: dict(enter=1)}}),
    ("anne", "[quickly] Bitti! Şimdi oyun zamanı! demiş Minik.", {"pause": 1.3, "actor": 4, "do": {4: dict(act="jump", to=.3, say="Bitti!")}}),
  ]),
]))

CH.append(dict(title="Tahta Ev", emoji="🪵", ara="Tahta ev saman evden daha mı sağlam?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a1=V, **PIGS)), lines=[
    ("anne", "[warm] Ortanca domuzcuk ormandan tahtalar toplamış.", {"pause": 1.3, "actor": 5, "do": {5: dict(act="walk", to=.42)}}),
    ("anne", "Tak tak tak! Tahtaları çakmış ve bir tahta ev yapmış.", {"pause": 2.4, "do": {5: dict(act="shake"), 2: dict(enter=1)}}),
    ("anne", "[quickly] Benim evim de bitti! Hadi şarkı söyleyelim! demiş ortanca.", {"pause": 1.3, "actor": 5, "do": {5: dict(act="spin", say="Bitti!"), 4: dict(act="jump")}}),
  ]),
]))

CH.append(dict(title="Tuğla Ev", emoji="🧱", ara="Tuğla ev nasıl yapılır, çocuklara nasıl anlatılır?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a1=V, a2=V, a4=dict(hidden=False, x=.12), a5=dict(hidden=False, x=.34), a6=dict(hidden=False, x=.62))), lines=[
    ("anne", "[warm] Büyük domuzcuk ise sağlam bir ev istemiş: tuğladan bir ev!", {"pause": 1.3, "actor": 6, "do": {6: dict(act="wave", say="Tuğla ev!")}}),
    ("anne", "Önce kepçe gelmiş. Toprağı kazmış, temeli hazırlamış.", {"pause": 2.4, "sfx": "engine_drive", "do": {8: dict(enter=1, x=1.1, to=.78, dur=2.5), 6: dict(act="happy", to=.6)}}),
    ("anne", "Kepçe kazmış, kazmış...", {"pause": 2.4, "do": {8: dict(act="dig")}}),
    ("anne", "Sonra mikser gelmiş, tuğlaları yapıştıran harcı getirmiş.", {"pause": 2.4, "do": {8: dict(act="idle", to=1.2, dur=2.5), 9: dict(enter=1, x=1.15, to=.95, dur=2.5)}}),
    ("anne", "Büyük domuzcuk tuğlaları tek tek dizmiş. Bir tuğla, bir tuğla daha...", {"pause": 2.4, "actor": 6, "do": {6: dict(act="shake")}}),
    ("anne", "[softly] Kardeşleri gülmüş: Çok yavaşsın! Gel oyun oynayalım!", {"pause": 1.3, "do": {4: dict(act="jump", say="Çok yavaşsın!"), 5: dict(act="spin")}}),
    ("anne", "[warm] Sağlam bir ev sabır ister, demiş büyük domuzcuk ve çalışmaya devam etmiş.", {"pause": 2.4, "actor": 6, "do": {6: dict(act="shake", say="Sabır!")}}),
    ("anne", "[excited] Akşam olunca kocaman, sağlam bir tuğla ev bitmiş!", {"pause": 2.4, "cam": "wide", "do": {3: dict(enter=1), 9: dict(to=1.3, dur=2.5), 6: dict(act="cheer")}}),
  ]),
]))

CH.append(dict(title="Hangi Ev En Sağlam?", emoji="❓", ara="Hangi ev en sağlamdır: saman, tahta mı tuğla mı?", scenes=[
  dict(bg=F, cast=KIDS, show=dict(type="choice", options=[dict(emoji="@ev_saman", label="Saman"), dict(emoji="@ev_tahta", label="Tahta"),
       dict(emoji="@ev_tugla", label="Tuğla")], answer=2), lines=[
    ("anne", "[curious] Üç ev de bitti. Sence hangi ev en sağlam? Saman mı, tahta mı, tuğla mı?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Tuğla ev!", {"answer": True}),
    ("anne", "[softly] Hadi görelim..."),
  ]),
]))

CH.append(dict(title="Huysuz Kurt Geldi", emoji="🐺", ara="Üç Küçük Domuzcuk masalında kurt ne yapar?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a1=V, a2=V, a3=V, a4=dict(hidden=False, x=.3), a5=dict(hidden=False, x=.42), a6=dict(hidden=False, x=.62))), lines=[
    ("anne", "[softly] Bir gün ormandan üşümüş, huysuz bir kurt gelmiş.", {"pause": 1.3, "do": {7: dict(enter=1, act="walk", to=.06)}}),
    ("anne", "Minik hemen saman evine koşmuş.", {"pause": 2.4, "do": {4: dict(act="run", to=HX[1], exit=1), 5: dict(act="run", to=HX[2], exit=1), 6: dict(act="walk", to=HX[3], exit=1)}}),
    ("anne", "[deep voice] Küçük domuzcuk, kapıyı aç! demiş kurt.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="walk", to=.06, say="Kapıyı aç!")}}),
    ("anne", "[squeaky] Açmam! Seni tanımıyorum! demiş Minik.", {"pause": 2.4, "do": {1: dict(act="shake", say="Açmam!")}}),
    ("anne", "[deep voice] Öyleyse üflerim, püflerim, evini uçururum! Huuuu!", {"pause": 2.4, "actor": 7, "do": {7: dict(act="shake", say="Huuuu!")}}),
    ("anne", "[excited] Saman ev havaya uçmuş, samanlar her yere dağılmış!", {"pause": 2.4, "sfx": "boing", "do": {**blow(1), 4: dict(enter=1, x=HX[1], act="run", to=HX[2], exit=1, dur=2.0)}}),
    ("anne", "Minik koşa koşa ortanca kardeşinin tahta evine kaçmış.", {"pause": 1.3, "do": {7: dict(act="tired")}}),
  ]),
]))

CH.append(dict(title="Tahta Ev de Uçtu", emoji="💨", ara="Masalda tahta eve ne oldu?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a2=V, a3=V, a7=dict(hidden=False, x=.06))), lines=[
    ("anne", "[softly] Kurt tahta evin önüne gelmiş.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="walk", to=.32)}}),
    ("anne", "[deep voice] Kapıyı açın! demiş kurt.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="idle", say="Kapıyı açın!")}}),
    ("anne", "[quickly] Açmayız! demiş iki kardeş.", {"pause": 2.4, "do": {2: dict(act="shake", say="Açmayız!")}}),
    ("anne", "[deep voice] Huuuu! Huuuu! Kurt daha da güçlü üflemiş.", {"pause": 2.4, "actor": 7, "do": {7: dict(act="shake", say="Huuuu!")}}),
    ("anne", "[excited] Tahtalar tangır tungur dağılmış!", {"pause": 2.4, "sfx": "boing", "do": {**blow(2), 4: dict(enter=1, x=HX[2], act="run", to=HX[3], exit=1, dur=2.0),
       5: dict(enter=1, x=HX[2] + .03, act="run", to=HX[3], exit=1, dur=2.2)}}),
    ("anne", "İki kardeş koşa koşa büyük kardeşin tuğla evine kaçmış.", {"pause": 1.3, "do": {7: dict(act="tired")}}),
  ]),
]))

CH.append(dict(title="Tuğla Ev Sağlam!", emoji="🧱", ara="Tuğla ev neden yıkılmadı?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a3=V, a7=dict(hidden=False, x=.32))), lines=[
    ("anne", "[softly] Kurt tuğla evin önüne gelmiş.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="walk", to=.56)}}),
    ("anne", "[deep voice] Huuuu! Huuuu! Huuuu! Kurt üflemiş de üflemiş.", {"pause": 2.4, "actor": 7, "do": {7: dict(act="shake", say="Huuuu!")}}),
    ("anne", "[proud] Ama tuğla ev kıpırdamamış bile!", {"pause": 1.3, "do": {3: dict(act="happy")}}),
    ("anne", "Kurt yine üflemiş... ama yorulmuş, nefesi tükenmiş.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="tired")}}),
    ("anne", "[softly] Sonunda yere oturmuş. Üşüyormuş, karnı da açmış.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="sad")}}),
  ]),
]))

CH.append(dict(title="Kurt Özür Diledi", emoji="🍲", ara="Masalda kurt neden özür diledi?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a3=V, a7=dict(hidden=False, x=.56, act="sad"))), lines=[
    ("anne", "[warm] Büyük domuzcuk pencereden seslenmiş:", {"pause": 1.3, "do": {3: dict(act="idle")}}),
    ("anne", "[warm] Kurt, evleri üflemek hiç güzel değil. Kardeşlerimin evleri yıkıldı.", {"pause": 1.3, "do": {3: dict(act="idle", say="Hiç güzel değil!")}}),
    ("anne", "[sadly] Haklısın. Üşüyordum, huysuzluk ettim. Özür dilerim, demiş kurt.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="sad", say="Özür dilerim!")}}),
    ("anne", "[warm] Domuzcuklar pencereden ona sıcacık bir çorba uzatmışlar.", {"pause": 1.3, "do": {10: dict(enter=1, act="happy", to=.62, toy=.72)}}),
    ("anne", "[deep voice] Teşekkür ederim! Bir daha kimsenin evini üflemeyeceğim, demiş kurt.", {"pause": 1.3, "actor": 7, "do": {7: dict(act="happy", say="Teşekkürler!")}}),
  ]),
]))

CH.append(dict(title="Hep Birlikte Yeni Evler", emoji="🤝", ara="Çocuklara yardımlaşma masalla nasıl anlatılır?", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a3=V, a1=dict(e="@ev_tugla", hidden=True), a2=dict(e="@ev_tugla", hidden=True),
       a4=dict(hidden=False, x=.3), a5=dict(hidden=False, x=.42), a6=dict(hidden=False, x=.62), a7=dict(hidden=False, x=.17))), lines=[
    ("anne", "[warm] Ertesi sabah büyük domuzcuk kardeşlerine demiş: Hadi, size de sağlam evler yapalım!", {"pause": 1.3, "actor": 6, "do": {6: dict(act="wave", say="Hadi!")}}),
    ("anne", "[excited] Kepçe gelmiş, kazmış. Mikser gelmiş, harcı getirmiş.", {"pause": 2.4, "sfx": "engine_drive", "do": {8: dict(enter=1, x=-.15, to=.08, dur=2.5), 4: dict(act="jump", to=.32), 5: dict(act="jump", to=.46)}}),
    ("anne", "Kurt da tuğlaları taşımış. Bu sefer kimse acele etmemiş.", {"pause": 2.4, "do": {8: dict(act="dig"), 7: dict(act="walk", to=.19)}}),
    ("anne", "Hep birlikte tuğla tuğla dizmişler.", {"pause": 2.4, "cam": "wide", "do": {8: dict(act="idle", to=-.3, dur=2.5), 4: dict(act="shake"), 5: dict(act="shake"), 6: dict(act="shake"), 7: dict(act="shake")}}),
    ("anne", "[excited] Ve iki yeni, sağlam tuğla ev daha yapılmış!", {"pause": 2.4, "cam": "wide", "do": {1: dict(enter=1), 2: dict(enter=1),
       4: dict(act="cheer", to=.12), 5: dict(act="cheer", to=.36), 6: dict(act="cheer", to=.66), 7: dict(act="happy", to=.5)}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", ara="Üç Küçük Domuzcuk masalının dersi nedir?", scenes=[
  dict(bg=F, show=dict(type="story", sign="⭐ Masalın Dersi", actors=cast(a0=V, a3=V, a4=dict(hidden=False, x=.22), a5=dict(hidden=False, x=.34),
       a6=dict(hidden=False, x=.46), a7=dict(hidden=False, x=.6))), lines=[
    ("anne", "[warm] Saman ev çabucak bitti ama uçtu. Tuğla ev yavaş bitti ama sağlam kaldı.", {"pause": 1.3, "cam": "wide", "do": {3: dict(act="happy")}}),
    ("anne", "[warm] Masalın dersi şu: Sağlam iş sabır ister. Birlikte yapınca da daha güzel olur!", {"pause": 1.3, "cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy"), 7: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Sabırla, birlikte!", {"pause": 2.0, "do": {4: dict(act="cheer"), 5: dict(act="cheer"), 6: dict(act="cheer"), 7: dict(act="cheer")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri büyük domuzcuğa, biri kurda, biri de bu masalı dinleyen sana!",
     {"sfx": "magic", "cam": "wide", "do": {6: dict(act="spin"), 4: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: huysuz kurt saman evi üflüyor
EP["short"] = dict(
  chapter=6, scenes=[0], hook="ÜFLERİM PÜFLERİM|HUUUU!",
  cover=dict(who="uras", word="HUUUU!", color="#7D8496", pattern="star", hero="@kurt"),
  title="Kurt Saman Evi Üfledi! 🐺🏠 Üç Küçük Domuzcuk | Pitişler #shorts",
  description=dict(
    greeting_emoji="🐷🐺",
    hook="Huysuz kurt geldi: Üflerim, püflerim, evini uçururum! Huuuu!",
    intro="Üç Küçük Domuzcuk masalının en heyecanlı anı.",
    bullets=["🌾 Saman ev", "🐺 Huysuz kurt"],
    question="❓ Sence hangi ev en sağlam?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "üçküçükdomuzcuk", "pitişler", "çocukmasalları"],
)
