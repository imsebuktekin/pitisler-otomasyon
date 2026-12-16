# 16 Aralık 2026 (çarşamba) — MASAL GÜNÜ: Kocaman Havuç (halk masalı "Kocaman Şalgam"; olay örgüsü herkesin, metin bize ait)
# Uyarlama: insan kahramanlar yerine hayvanlar (tavşan, ayı, köpek, kedi, minik fare). Ders: birlikte çalışınca başarırız,
# en küçüğün yardımı da önemlidir. Kredi modu: tasarruf (Anne eleven_flash_v2_5).
# Sahnedeki sıra: 0 ağaç, 1 çamurun arkası (toprak), 2 HAVUÇ, 3 toprağın önü, 4 TAVŞAN, 5 AYI, 6 KÖPEK, 7 KEDİ, 8 FARE, 9 güneş çiçeği.
EP = dict(
  date="2026-12-16",
  masal=True,
  title="Kocaman Havuç Masalı 🥕🐰 | Hep Birlikte Çekelim! | Pitişler ile Masal Zamanı",
  intro_title="Kocaman Havuç Masalı",
  thumbnail=dict(style="masal", title="KOCAMAN|HAVUÇ", bg="farm", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.66,
                 scene=[dict(e="🥕", x=.78, y=.46, size=460, act="happy"), dict(e="@tavsan", x=.6, y=.66, size=330, act="cheer"),
                        dict(e="@ayi", x=.42, y=.66, size=330, act="happy"), dict(e="@kopek", x=.27, y=.76, size=230, act="happy"),
                        dict(e="@kedi", x=.15, y=.8, size=200, act="happy"), dict(e="@fare", x=.93, y=.62, size=150, act="cheer")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🥕🐰",
    hook="Tavşanın bahçesinde kocaman bir havuç büyüdü ama bir türlü çıkmıyor! Kim yardım edecek? Anne'nin anlattığı, kahramanlarla canlandırılan bir masal.",
    intro="Anne bugün sana Kocaman Havuç masalını anlatıyor. Tavşan çeker, ayı çeker, köpek ve kedi de çeker... Havuç ancak minik fare de gelince çıkıyor!",
    bullets=[
      "🐰 Tavşan bahçesine bir havuç tohumu ekiyor",
      "🥕 Havuç büyüyor, büyüyor, kocaman oluyor",
      "🐻🐶🐱 Ayı, köpek ve kedi yardıma geliyor",
      "❓ Tahmin sorusu: Havuç çıkacak mı?",
      "🐭 Minik fare de çekince hooop!",
      "🥣 Hep birlikte havuç çorbası",
      "⭐ Masalın dersi: Birlikte çalışınca başarırız!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Kim yardım edecek, havuç çıkacak mı?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Tekrar eden 'Çekmiş, çekmiş ama çıkaramamış' kalıbı çocuğun anlatıya katılmasını kolaylaştırır; sonunda ders tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evde oyuncaklarla 'kocaman havuç' oyunu oynayın: bir yastığı birlikte çekin, her yeni katılan aile üyesiyle 'hep birlikte, hooop!' deyin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek.",
  ),
  hashtags=["masal", "çocukmasalları", "kocamanhavuç", "kocamanşalgam", "pitişler", "masaldinle", "okulöncesi"],
  tags=["kocaman havuç masalı", "kocaman şalgam masalı", "dev şalgam", "çocuk masalları", "masal dinle", "masal", "uyku masalı",
        "hayvan masalları", "yardımlaşma masalı", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

F = "farm"
KIDS = ["anne", "ada", "uras"]
CX, GY = .72, .8          # havucun yeri, toprak hizası
CHAIN = {4: .6, 5: .48, 6: .37, 7: .28, 8: .2}   # zincir: havuca en yakından en uzağa

def cast(**over):
    base = [dict(e="🌳", x=.1, y=.44, size=320, hidden=True),                    # 0 ağaç
            dict(e="@camur", x=CX, y=GY, size=280, hidden=True),                  # 1 toprak (arka)
            dict(e="🥕", x=CX, y=GY - .12, size=120, hidden=True),                # 2 havuç
            dict(e="@camur_on", x=CX, y=GY, size=280, hidden=True),               # 3 toprak (ön)
            dict(e="@tavsan", x=CHAIN[4], y=.74, size=220, hidden=True),          # 4 tavşan
            dict(e="@ayi", x=CHAIN[5], y=.72, size=250, hidden=True),             # 5 ayı
            dict(e="@kopek", x=CHAIN[6], y=.76, size=200, hidden=True),           # 6 köpek
            dict(e="@kedi", x=CHAIN[7], y=.78, size=170, hidden=True),            # 7 kedi
            dict(e="@fare", x=CHAIN[8], y=.82, size=120, hidden=True),            # 8 fare
            dict(e="🌻", x=.05, y=.66, size=140, hidden=True)]                     # 9 ayçiçeği
    base += [dict(e="🥕", x=x, y=GY + .1, size=70, hidden=True) for x in (.24, .36, .48, .6, .74)]   # 10-14 yeni havuçlar
    for k, d in over.items():
        base[int(k[1:])].update(d)
    return base

V = dict(hidden=False)
SOIL = dict(a1=V, a3=V)
BIG = dict(hidden=False, size=300, y=GY - .1)    # kocaman havuç (gövdesi toprakta)
def pull(*ids, act="shake"):
    return {i: dict(act=act) for i in ids}
CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", scenes=[
  dict(bg=F, show=dict(type="story", sign="🌻 Tavşanın Bahçesi", actors=cast(a0=V, a9=V, **SOIL)), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün yine masal zamanı.", {"cam": "wide", "do": {9: dict(act="happy")}}),
    ("anne", "Bugün kocaman bir havucun masalını dinleyeceğiz.", {"cam": "wide", "do": {4: dict(enter=1, x=.3, act="run", to=.5)}}),
    ("anne", "[softly] Hazır mısın? Bir varmış, bir yokmuş...", {"sfx": "magic", "cam": "wide", "do": {4: dict(act="jump")}}),
  ]),
]))

CH.append(dict(title="Tavşan Havuç Ekti", emoji="🌱", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a9=V, a4=dict(hidden=False, x=.3), **SOIL)), lines=[
    ("anne", "[warm] Bir zamanlar, küçük bir bahçede çalışkan bir tavşan yaşarmış.", {"actor": 4, "do": {4: dict(act="walk", to=.5)}}),
    ("anne", "Bir sabah tavşan toprağa minicik bir havuç tohumu ekmiş.", {"do": {4: dict(act="happy", to=.6)}}),
    ("anne", "Her gün suyunu vermiş, güneşe bakmış ve beklemiş.", {"do": {4: dict(act="wave"), 9: dict(act="happy")}}),
    ("anne", "Derken topraktan yeşil yapraklar çıkmış!", {"do": {2: dict(enter=1, size=90, toy=GY - .08), 4: dict(act="jump")}}),
    ("anne", "Havuç büyümüş, büyümüş, kocaman olmuş!", {"do": {2: dict(size=300, toy=GY - .1, act="happy"), 4: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Tavşan Çekti", emoji="🐰", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a2=BIG, a4=dict(hidden=False, x=.5), **SOIL)), lines=[
    ("anne", "[excited] Tavşan sevinçle havucun yapraklarından tutmuş.", {"actor": 4, "do": {4: dict(act="walk", to=CHAIN[4])}}),
    ("anne", "Çekmiş, çekmiş... ama havucu çıkaramamış.", {"do": pull(4)}),
    ("anne", "[quickly] Bu havuç çok büyük! Yardım lazım! demiş tavşan.", {"actor": 4, "do": {4: dict(act="tired", say="Yardım lazım!")}}),
    ("anne", "O sırada kocaman bir ayı oradan geçiyormuş.", {"do": {5: dict(enter=1, x=-.1, act="walk", to=.3)}}),
  ]),
]))

CH.append(dict(title="Ayı da Geldi", emoji="🐻", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a2=BIG, a4=V, a5=dict(hidden=False, x=.3), **SOIL)), lines=[
    ("anne", "[deep voice] Ben yardım ederim! demiş ayı.", {"actor": 5, "do": {5: dict(act="happy", to=CHAIN[5], say="Ben yardım ederim!")}}),
    ("anne", "Ayı tavşanı tutmuş, tavşan havucu tutmuş.", {"do": {5: dict(act="idle"), 4: dict(act="idle")}}),
    ("anne", "Çekmişler, çekmişler... ama havucu çıkaramamışlar.", {"do": pull(4, 5)}),
    ("anne", "Ayı köpeği çağırmış: Köpek kardeş, gel yardım et!", {"actor": 5, "do": {5: dict(act="wave", say="Gel yardım et!"), 6: dict(enter=1, x=-.1, act="run", to=CHAIN[6])}}),
  ]),
]))

CH.append(dict(title="Köpek ve Kedi", emoji="🐶", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a2=BIG, a4=V, a5=V, a6=V, **SOIL)), lines=[
    ("anne", "Köpek ayıyı tutmuş. Hav hav, hadi çekelim!", {"actor": 6, "do": {6: dict(act="jump", say="Hav hav!")}}),
    ("anne", "Çekmişler, çekmişler... ama havucu yine çıkaramamışlar.", {"do": pull(4, 5, 6)}),
    ("anne", "Köpek kediyi çağırmış. Kedi miyavlayarak koşup gelmiş.", {"do": {6: dict(act="tired"), 7: dict(enter=1, x=-.1, act="run", to=CHAIN[7], say="Miyav!")}}),
    ("anne", "Kedi köpeği tutmuş, hep birlikte çekmişler.", {"do": pull(4, 5, 6, 7)}),
    ("anne", "[softly] Ama havuç yerinden kıpırdamamış bile.", {"do": {4: dict(act="tired"), 5: dict(act="sad"), 6: dict(act="tired"), 7: dict(act="sad")}}),
  ]),
]))

CH.append(dict(title="Havuç Çıkacak mı?", emoji="❓", scenes=[
  dict(bg=F, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🐘", label="Fil"), dict(emoji="🐭", label="Minik Fare")], answer=1), lines=[
    ("anne", "[curious] Dört arkadaş çekti ama havuç çıkmadı. Sence kim yardıma gelecek?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Minik fare!", {"answer": True}),
    ("anne", "[softly] Hadi görelim..."),
  ]),
]))

CH.append(dict(title="Minik Fare", emoji="🐭", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a2=BIG, a4=V, a5=V, a6=V, a7=V, **SOIL)), lines=[
    ("anne", "O sırada minicik bir fare tıpış tıpış gelmiş.", {"do": {8: dict(enter=1, x=-.05, act="run", to=CHAIN[8])}}),
    ("anne", "[squeaky] Ben de yardım edebilir miyim? demiş fare.", {"actor": 8, "do": {8: dict(act="wave", say="Ben de yardım ederim!")}}),
    ("anne", "[deep voice] Ayı gülümsemiş: Elbette! Herkesin yardımı değerlidir.", {"actor": 5, "do": {5: dict(act="happy", say="Elbette!")}}),
    ("anne", "Fare kediyi tutmuş, kedi köpeği, köpek ayıyı, ayı tavşanı, tavşan da havucu.", {"cam": "wide", "do": {8: dict(act="idle"), 7: dict(act="idle"), 6: dict(act="idle"), 5: dict(act="idle"), 4: dict(act="idle")}}),
  ]),
]))

CH.append(dict(title="Hep Birlikte: Hooop!", emoji="💪", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a2=BIG, a4=V, a5=V, a6=V, a7=V, a8=V, **SOIL)), lines=[
    ("anne", "[excited] Hep birlikte saymışlar: Bir, iki, üç... Çekin!", {"cam": "wide", "do": pull(4, 5, 6, 7, 8)}),
    ("anne", "[excited] Çekmişler, çekmişler... ve hooop!", {"cam": "wide", "do": {2: dict(act="spin", toy=GY - .46), **pull(4, 5, 6, 7, 8)}}),
    ("anne", "Kocaman havuç topraktan fırlamış!", {"cam": "wide", "sfx": "boing", "do": {2: dict(act="happy", to=.6, toy=.52),
      4: dict(act="jump", to=.56), 5: dict(act="jump", to=.44), 6: dict(act="jump", to=.33), 7: dict(act="jump", to=.24), 8: dict(act="jump", to=.16)}}),
    ("anne", "Herkes yere düşmüş ama hepsi kahkahalarla gülmüş.", {"cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy"), 7: dict(act="happy"), 8: dict(act="cheer")}}),
  ]),
]))

CH.append(dict(title="Havuç Çorbası", emoji="🥣", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a9=V, a2=dict(hidden=False, x=.6, y=.52, size=300),
       a4=dict(hidden=False, x=.56), a5=dict(hidden=False, x=.44), a6=dict(hidden=False, x=.33), a7=dict(hidden=False, x=.24), a8=dict(hidden=False, x=.16))), lines=[
    ("anne", "[warm] Tavşan kocaman havuçtan bir tencere çorba yapmış.", {"do": {4: dict(act="walk", to=.7), 2: dict(act="spin")}}),
    ("anne", "[quickly] Hepiniz buyurun, birlikte çıkardık, birlikte yiyelim! demiş tavşan.", {"actor": 4, "do": {4: dict(act="wave", say="Buyurun!")}}),
    ("anne", "Ayı, köpek, kedi ve minik fare çorbayı afiyetle içmişler.", {"cam": "wide", "do": {5: dict(act="happy"), 6: dict(act="happy"), 7: dict(act="happy"), 8: dict(act="jump")}}),
    ("anne", "[squeaky] En küçük bendim ama ben de yardım ettim! demiş fare.", {"actor": 8, "do": {8: dict(act="cheer", say="Ben de yardım ettim!")}}),
  ]),
]))

SEED = {i: dict(act="wave") for i in (5, 6, 7, 8)}
CH.append(dict(title="Hep Birlikte Ektiler", emoji="🌱", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a9=V, a4=dict(hidden=False, x=.86), a5=dict(hidden=False, x=.3), a6=dict(hidden=False, x=.42),
       a7=dict(hidden=False, x=.54), a8=dict(hidden=False, x=.66))), lines=[
    ("anne", "[warm] Çorbadan sonra tavşan herkese birer havuç tohumu vermiş.", {"actor": 4, "do": {4: dict(act="wave", say="Al bakalım!")}}),
    ("anne", "Ayı bir tohum ekmiş, köpek de bir tohum ekmiş.", {"do": {5: dict(act="shake"), 6: dict(act="shake")}}),
    ("anne", "Kedi de ekmiş, minik fare de ekmiş.", {"do": {7: dict(act="shake"), 8: dict(act="shake")}}),
    ("anne", "Hep birlikte tohumların suyunu vermişler. Şırıl şırıl!", {"sfx": "splash", "do": SEED}),
    ("anne", "[excited] Bahar gelince bahçede tam beş havuç büyümüş!", {"cam": "wide", "do": {10: dict(enter=1, act="happy"), 11: dict(enter=1, act="happy"),
      12: dict(enter=1, act="happy"), 13: dict(enter=1, act="happy"), 14: dict(enter=1, act="happy")}}),
    ("anne", "Bu sefer kimse tek başına çekmeye çalışmamış.", {"do": {4: dict(act="happy", to=.8)}}),
    ("anne", "Her havucu hep birlikte, gülerek çıkarmışlar.", {"cam": "wide", "do": {10: dict(toy=GY - .02), 11: dict(toy=GY - .02), 12: dict(toy=GY - .02),
      13: dict(toy=GY - .02), 14: dict(toy=GY - .02), 5: dict(act="jump"), 6: dict(act="jump"), 7: dict(act="jump"), 8: dict(act="jump")}}),
    ("anne", "[warm] O bahçe, hep birlikte çalışan dostların bahçesi olmuş.", {"cam": "wide", "do": {4: dict(act="cheer"), 5: dict(act="happy"), 8: dict(act="cheer")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", scenes=[
  dict(bg=F, show=dict(type="story", sign="⭐ Masalın Dersi", actors=cast(a0=V, a9=V, a2=dict(hidden=False, x=.86, y=.56, size=220),
       a4=dict(hidden=False, x=.7), a5=dict(hidden=False, x=.56), a6=dict(hidden=False, x=.43), a7=dict(hidden=False, x=.32), a8=dict(hidden=False, x=.22))), lines=[
    ("anne", "[warm] Havuç tek başına çıkmadı. Herkes birlikte çekince çıktı.", {"cam": "wide", "do": {2: dict(act="happy")}}),
    ("anne", "En küçük fare bile çok önemliydi.", {"do": {8: dict(act="jump")}}),
    ("anne", "[warm] Masalın dersi şu: Birlikte çalışınca başarırız!", {"cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy"), 7: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Hep birlikte, hooop!", {"pause": 2.0, "do": {4: dict(act="cheer"), 5: dict(act="cheer"), 6: dict(act="cheer"), 7: dict(act="cheer"), 8: dict(act="cheer")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri tavşana, biri minik fareye, biri de bu masalı dinleyen sana!",
     {"sfx": "magic", "cam": "wide", "do": {4: dict(act="spin"), 8: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: masalın en heyecanlı anı (hep birlikte çekiyorlar, hooop!)
EP["short"] = dict(
  chapter=7, scenes=[0], hook="HEP BİRLİKTE|HOOOP!",
  cover=dict(who="uras", word="HOOOP!", color="#F7941D", pattern="star", hero="🥕"),
  title="Kocaman Havuç Çıktı mı? 🥕🐰 Hep Birlikte Hooop! | Pitişler #shorts",
  description=dict(
    greeting_emoji="🥕🐰",
    hook="Tavşan, ayı, köpek, kedi ve minik fare hep birlikte çekiyor... Hooop!",
    intro="Kocaman Havuç masalının en heyecanlı anı.",
    bullets=["🥕 Kocaman havuç", "💪 Hep birlikte çekiyoruz"],
    question="❓ Sen de arkadaşlarınla birlikte bir işi başardın mı?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "kocamanhavuç", "pitişler", "çocukmasalları"],
)
