# 8 Aralık 2026 (salı) — MASAL GÜNÜ: Tavşan ile Kaplumbağa (Ezop masalı; olay örgüsü herkesin, metin bize ait)
# Önceden yazıldı (2026-12-06, kullanıcı: "masallar önemli, özenli yap, Anne anlatsın, akıcı olsun,
# kahramanlarla canlandır, kapakta masalın kahramanları olsun"). Kaynak: masal.org Ezop masalları.
# Canlandırma: show=dict(type="story"); her replikte do={sıra: dict(...)} kahramanın o cümledeki hareketi.
# Sahnedeki sıra her masal sahnesinde aynı: 0 ağaç, 1 bitiş bayrağı, 2 TAVŞAN, 3 KAPLUMBAĞA, 4 sincap, 5 baykuş.
EP = dict(
  date="2026-12-08",
  masal=True,
  title="Tavşan ile Kaplumbağa Masalı 🐢🐇 | Acele Eden Kazanır mı? | Pitişler ile Masal Zamanı",
  intro_title="Tavşan ile Kaplumbağa Masalı",
  # Kapak masalın en önemli anını özetler: tavşan ağacın altında uyurken kaplumbağa bitiş bayrağına varıyor
  thumbnail=dict(style="masal", title="TAVŞAN İLE|KAPLUMBAĞA", bg="park", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.62,
                 scene=[dict(e="🌳", x=.15, y=.58, size=440), dict(e="@tavsan", x=.22, y=.76, size=330, act="sleep"),
                        dict(e="🏁", x=.88, y=.44, size=300), dict(e="@baykus", x=.75, y=.2, size=210, act="cheer"),
                        dict(e="@kaplumbaga", x=.58, y=.5, size=560, act="happy")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🐢🐇",
    hook="Hızlı tavşan ile yavaş kaplumbağa yarışıyor! Sence kim kazanacak? Anne'nin anlattığı, kahramanlarla canlandırılan bir çocuk masalı.",
    intro="Anne bugün sana Tavşan ile Kaplumbağa masalını anlatıyor. Kahramanlar yarışıyor, tavşan ağacın altında uyuyakalıyor, kaplumbağa hiç vazgeçmiyor!",
    bullets=[
      "🐇 Hızlı tavşan ve 🐢 yavaş kaplumbağa tanışıyor",
      "🏁 Büyük yarış başlıyor",
      "💤 Tavşan ağacın gölgesinde uyuyakalıyor",
      "❓ Tahmin sorusu: Sence kim kazanacak?",
      "🎉 Kaplumbağa hiç vazgeçmiyor",
      "⭐ Masalın dersi: Başladığın işi bitir, vazgeçme!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Tavşan mı kazanır, kaplumbağa mı?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Masalın sonunda ders üç kez tekrar edilir, çocuğun da söylemesi için beklenir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra çocuğunuzla 'yavaş yavaş ama vazgeçmeden' bir oyun oynayın: bir yapbozu ya da küçük bir işi birlikte bitirin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor.",
  ),
  hashtags=["masal", "çocukmasalları", "tavşanilekaplumbağa", "pitişler", "masaldinle", "okulöncesi", "uykumasalı"],
  tags=["tavşan ile kaplumbağa", "tavşan ile kaplumbağa masalı", "çocuk masalları", "masal dinle", "masal", "uyku masalı",
        "hayvan masalları", "ezop masalları", "okul öncesi masal", "2-5 yaş", "pitişler", "ada ve uras"],
)

P, H = "park", "home"
KIDS = ["anne", "ada", "uras"]

def cast(**over):
    """Masal sahnelerinin oyuncuları (sıra sabit). over: sıra -> alan değişiklikleri."""
    base = [dict(e="🌳", x=.56, y=.48, size=360, hidden=True),   # 0 ağaç
            dict(e="🏁", x=.8, y=.6, size=200, hidden=True),     # 1 bitiş
            dict(e="@tavsan", x=.2, y=.72, size=280, hidden=True),    # 2 tavşan (vektör karakter)
            dict(e="@kaplumbaga", x=.8, y=.76, size=270, hidden=True),    # 3 kaplumbağa
            dict(e="@sincap", x=.36, y=.3, size=180, hidden=True),   # 4 sincap
            dict(e="@baykus", x=.72, y=.28, size=180, hidden=True)]   # 5 baykuş
    for i, d in over.items():
        base[int(i[1:])].update(d)
    return base

CH = []

# Açılış: örnek masal videoları gibi doğrudan masalın dünyasında başlar (anlatıcı görünmez)
CH.append(dict(title="Masal Zamanı", emoji="✨", scenes=[
  dict(bg=P, show=dict(type="story", sign="🌳 Yemyeşil Orman",
       actors=cast(a0=dict(hidden=False), a4=dict(hidden=False), a5=dict(hidden=False))), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün masal zamanı.", {"cam": "wide", "do": {4: dict(act="wave"), 5: dict(act="fly")}}),
    ("anne", "Hızlı bir tavşanla yavaş bir kaplumbağanın masalını dinleyeceğiz.",
     {"cam": "wide", "do": {2: dict(enter=1, act="jump", x=.26), 3: dict(enter=1, act="walk", x=.76)}}),
    ("anne", "[softly] Kulaklarını aç, gözlerini kocaman yap...", {"do": {2: dict(act="happy"), 3: dict(act="happy")}, "cam": "wide"}),
    ("anne", "[softly] Bir varmış, bir yokmuş...", {"sfx": "magic", "cam": "wide", "do": {4: dict(act="spin")}}),
  ]),
]))

CH.append(dict(title="Hızlı Tavşan", emoji="🐇", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.1))), lines=[
    ("anne", "[warm] Yemyeşil bir ormanda, hızlı mı hızlı bir tavşan yaşarmış.", {"do": {2: dict(act="run", to=.42)}}),
    ("anne", "Bütün gün koşar, zıplar, herkese hızını gösterirmiş.", {"do": {2: dict(act="jump")}}),
    ("anne", "[quickly] Ormanın en hızlısı benim! dermiş tavşan.", {"actor": 2, "do": {2: dict(act="happy", say="En hızlı benim!")}}),
    ("anne", "Aynı ormanda bir de kaplumbağa yaşarmış. Yavaş yavaş yürürmüş.",
     {"do": {2: dict(act="idle", to=.25), 3: dict(enter=1, x=1.02, act="walk", to=.74)}}),
  ]),
]))

CH.append(dict(title="Yarışalım mı?", emoji="🏁", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.3, face="right"), a3=dict(hidden=False, x=.7))), lines=[
    ("anne", "Bir gün tavşan, kaplumbağayı görünce kıkır kıkır gülmüş.", {"do": {2: dict(act="happy")}}),
    ("anne", "[quickly] Ne kadar yavaşsın kaplumbağa! Benimle yarışır mısın?", {"actor": 2, "do": {2: dict(act="jump", say="Yarışalım mı?")}}),
    ("anne", "[slowly] Kaplumbağa gülümsemiş: Olur, yarışalım!", {"actor": 3, "do": {2: dict(act="idle"), 3: dict(act="happy", say="Olur, yarışalım!")}}),
    ("anne", "Bütün orman hayvanları yarışı izlemeye gelmiş.", {"do": {3: dict(act="idle"), 4: dict(enter=1, act="jump"), 5: dict(enter=1, act="fly")}}),
    ("anne", "[excited] Baykuş kanadını kaldırmış: Bir, iki, üç... Başla!", {"actor": 5, "do": {5: dict(act="wave", say="Başla!"), 4: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Yarış Başladı", emoji="💨", scenes=[
  dict(bg=P, show=dict(type="story", sign="🏁 Yarış Yolu",
       actors=cast(a0=dict(hidden=False), a1=dict(hidden=False), a2=dict(hidden=False, x=.14, y=.68, face="right"), a3=dict(hidden=False, x=.12, y=.8, face="right"))), lines=[
    ("anne", "[excited] Tavşan fırlamış gitmiş! Hop hop hop, rüzgâr gibi koşmuş.", {"do": {2: dict(act="run", to=.44)}}),
    ("anne", "Kaplumbağa ise yavaş yavaş, adım adım yürümeye başlamış.", {"do": {3: dict(act="walk", to=.22)}}),
    ("anne", "Tavşan arkasına bakmış. Kaplumbağa çok, ama çok gerideymiş.", {"do": {2: dict(act="idle", face="left")}}),
    ("anne", "[quickly] Daha çok yolu var. Ben biraz dinleneyim, demiş tavşan.",
     {"actor": 2, "do": {2: dict(act="tired", to=.52, toy=.62, say="Biraz dinleneyim...")}}),
    ("anne", "[softly] Serin gölgeye uzanmış, esnemiş...", {"do": {2: dict(act="sleep")}}),
    ("anne", "[whispers] Ve gözleri yavaşça kapanmış. Tavşan mışıl mışıl uyumuş.", {"do": {2: dict(act="sleep")}}),
  ]),
]))

CH.append(dict(title="Sence Kim Kazanacak?", emoji="❓", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🐇", label="Tavşan"), dict(emoji="🐢", label="Kaplumbağa")], answer=1), lines=[
    ("anne", "[curious] Tavşan uyuyor, kaplumbağa yürüyor. Sence yarışı kim kazanacak?", {"pause": 1.2}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Bence kaplumbağa!", {"answer": True}),
    ("anne", "[softly] Hadi görelim..."),
  ]),
]))

CH.append(dict(title="Kaplumbağa Hiç Durmadı", emoji="🐢", scenes=[
  dict(bg=P, show=dict(type="story", sign="🏁 Yarış Yolu",
       actors=cast(a0=dict(hidden=False), a1=dict(hidden=False), a2=dict(hidden=False, x=.52, y=.56, act="sleep"), a3=dict(hidden=False, x=.16, y=.8))), lines=[
    ("anne", "Kaplumbağa ise hiç durmamış. Yavaş yavaş ama hep yürümüş.", {"do": {3: dict(act="walk", to=.32)}}),
    ("anne", "[slowly] Adım adım, yavaş yavaş... Vazgeçmek yok! demiş kendi kendine.", {"actor": 3, "do": {3: dict(act="walk", to=.42, say="Vazgeçmek yok!")}}),
    ("anne", "[whispers] Uyuyan tavşanın yanından sessizce geçmiş.", {"do": {3: dict(act="walk", to=.66)}}),
    ("anne", "Az gitmiş, uz gitmiş, dere tepe düz gitmiş... Bitiş bayrağı görünmüş!", {"do": {3: dict(act="walk", to=.72)}}),
  ]),
]))

CH.append(dict(title="Uyan Tavşan!", emoji="⏰", scenes=[
  dict(bg=P, show=dict(type="story", sign="🏁 Yarış Yolu",
       actors=cast(a0=dict(hidden=False), a1=dict(hidden=False), a2=dict(hidden=False, x=.52, y=.56, act="sleep"), a3=dict(hidden=False, x=.72, y=.8, face="right"),
                   a4=dict(x=.12, y=.32), a5=dict(x=.3, y=.26))), lines=[
    ("anne", "[excited] Tam o sırada tavşan uyanmış!", {"do": {2: dict(act="shake", toy=.68)}}),
    ("anne", "[quickly] Eyvah, yarış! diye bağırmış ve var gücüyle koşmuş.", {"actor": 2, "do": {2: dict(act="run", to=.6, say="Eyvah, yarış!"), 3: dict(act="walk", to=.92)}}),
    ("anne", "[excited] Ama kaplumbağa bitiş çizgisini çoktan geçmiş!", {"do": {3: dict(act="cheer"), 2: dict(act="sad")}}),
    ("anne", "Bütün hayvanlar alkışlamış: Yaşasın kaplumbağa!", {"do": {4: dict(enter=1, act="cheer"), 5: dict(enter=1, act="fly", say="Yaşasın!")}}),
    ("anne", "[softly] Tavşan önce çok şaşırmış, sonra kaplumbağayı tebrik etmiş.", {"actor": 2, "do": {2: dict(act="happy", to=.66, face="right", say="Tebrikler!")}}),
    ("anne", "O günden sonra ikisi çok iyi arkadaş olmuşlar.", {"do": {2: dict(act="happy"), 3: dict(act="happy", face="left")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri bana, biri sana, biri de bu masalı dinleyen bütün çocuklara!",
     {"do": {4: dict(act="jump"), 5: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", scenes=[
  dict(bg=P, show=dict(type="story", sign="⭐ Masalın Dersi",
       actors=cast(a0=dict(hidden=False), a1=dict(hidden=False), a2=dict(hidden=False, x=.3, y=.72, face="right"),
                   a3=dict(hidden=False, x=.62, y=.76, face="left"), a4=dict(hidden=False), a5=dict(hidden=False))), lines=[
    ("anne", "[warm] Ertesi gün tavşan, kaplumbağanın yanına gelmiş.", {"do": {2: dict(act="walk", to=.45)}}),
    ("anne", "[softly] Seni küçümsedim, özür dilerim, demiş tavşan.", {"actor": 2, "do": {2: dict(act="sad", say="Özür dilerim")}}),
    ("anne", "[slowly] Kaplumbağa gülümsemiş: Hadi arkadaş olalım!", {"actor": 3, "do": {3: dict(act="happy", say="Arkadaş olalım!")}}),
    ("anne", "[warm] Kaplumbağa yavaştı ama hiç vazgeçmedi. Tavşan ise işini yarım bıraktı.", {"cam": "wide", "do": {2: dict(act="idle")}}),
    ("anne", "[warm] Masalın dersi şu: Başladığın işi bitir, vazgeçme!", {"cam": "wide", "do": {2: dict(act="happy"), 3: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Vazgeçmek yok!", {"pause": 1.8, "do": {4: dict(act="cheer"), 5: dict(act="cheer")}}),
    ("anne", "[warm] Ve hepsi mutlu mesut yaşamış. Gökten üç elma düşmüş!", {"sfx": "magic", "cam": "wide", "do": {2: dict(act="spin"), 3: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: masalın en heyecanlı anı (tavşan uyanır, kaplumbağa kazanır)
EP["short"] = dict(
  chapter=6, scenes=[0], hook="KİM|KAZANDI?",
  cover=dict(who="ada", word="KAZANDI!", color="#2EC4B6", pattern="star", hero="🐢"),
  title="Tavşan mı, Kaplumbağa mı? 🐢🐇 Yarışı Kim Kazandı? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🐢🏁",
    hook="Tavşan uyuyakaldı, kaplumbağa hiç durmadı! Yarışı kim kazandı?",
    intro="Tavşan ile Kaplumbağa masalının en heyecanlı anı.",
    bullets=["🐇 Tavşan uyanıyor", "🐢 Kaplumbağa bitiş çizgisinde"],
    question="❓ Sen olsan vazgeçer miydin?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "tavşanilekaplumbağa", "pitişler", "çocukmasalları"],
)
