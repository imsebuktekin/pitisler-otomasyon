# 18 Aralık 2026 (cuma) — MASAL GÜNÜ: Kırmızı Tavuk (halk masalı; olay örgüsü herkesin, metin bize ait)
# Uyarlama: sonu yumuşatıldı — arkadaşlar özür diler, tavuk paylaşır, ertesi bahar herkes birlikte çalışır.
# Ders: yardım etmek güzeldir; birlikte çalışan birlikte sevinir. Kredi modu: normal.
# Sahnedeki sıra: 0 ağaç, 1 toprak (arka), 2 BUĞDAY, 3 toprak (ön), 4 KEDİ, 5 KÖPEK, 6 ÖRDEK, 7 TAVUK, 8 ekmek, 9 un kâsesi.
EP = dict(
  date="2026-12-18",
  masal=True,
  title="Kırmızı Tavuk Masalı 🐔🍞 | Kim Yardım Edecek? | Pitişler ile Masal Zamanı",
  intro_title="Kırmızı Tavuk Masalı",
  thumbnail=dict(style="masal", title="KIRMIZI|TAVUK", bg="farm", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.66,
                 scene=[dict(e="@tavuk", x=.62, y=.56, size=380, act="happy"), dict(e="🍞", x=.85, y=.5, size=230, act="happy"),
                        dict(e="🌾", x=.93, y=.62, size=190), dict(e="@kedi", x=.42, y=.64, size=200, act="happy"),
                        dict(e="@kopek", x=.27, y=.64, size=210, act="happy"), dict(e="@ordek", x=.13, y=.66, size=170, act="cheer")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🐔🍞",
    hook="Kırmızı Tavuk bir buğday tanesi buldu. Kim ekecek, kim sulayacak, kim ekmek yapacak? Anne'nin anlattığı, kahramanlarla canlandırılan bir masal.",
    intro="Anne bugün sana Kırmızı Tavuk masalını anlatıyor. Tavuk her işe 'Kim yardım edecek?' diye sorar; kedi, köpek ve ördek hep 'Ben değil!' der... Peki ekmek pişince ne olacak?",
    bullets=[
      "🐔 Çalışkan Kırmızı Tavuk bir buğday tanesi buluyor",
      "🌾 Ekiyor, suluyor, biçiyor, un yapıyor",
      "🐱🐶🦆 Kedi, köpek ve ördek: 'Ben değil!'",
      "❓ Soru: Buğdaydan ne yapılır?",
      "🍞 Sıcacık ekmek pişiyor, herkes koşup geliyor",
      "🙏 Özür dilemek ve paylaşmak",
      "⭐ Masalın dersi: Birlikte çalışan birlikte sevinir!",
    ],
    question="❓ Masalın içinde sana iki soru soruyoruz: Buğdaydan ne yapılır? Arkadaşlar ne demeli?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Tekrar eden 'Kim yardım edecek? — Ben değil!' kalıbı çocuğun anlatıya katılmasını kolaylaştırır; buğdaydan ekmeğe giden yol adım adım gösterilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra evde küçük bir işi birlikte yapın (sofrayı kurmak, oyuncak toplamak) ve 'Kim yardım edecek?' diye sorun; çocuğunuz 'Ben!' desin. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek.",
  ),
  hashtags=["masal", "çocukmasalları", "kırmızıtavuk", "pitişler", "masaldinle", "okulöncesi", "yardımlaşma"],
  tags=["kırmızı tavuk masalı", "küçük kırmızı tavuk", "tavuk masalı", "çocuk masalları", "masal dinle", "masal", "uyku masalı",
        "hayvan masalları", "yardımlaşma masalı", "buğday ekmek masalı", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

F = "farm"
KIDS = ["anne", "ada", "uras"]
WX, GY = .65, .8            # tarlanın yeri, toprak hizası
POS = {4: .08, 5: .21, 6: .34, 7: .5}
WORK = .55                # tavuğun tarlada çalıştığı yer (tarlanın solu)

def cast(all_=False, **over):
    if all_: over = {**ALL, **over}
    base = [dict(e="🌳", x=.06, y=.44, size=320, hidden=True),                    # 0 ağaç
            dict(e="@camur", x=WX, y=GY, size=260, hidden=True),                  # 1 toprak (arka)
            dict(e="🌾", x=WX, y=GY - .1, size=200, hidden=True),                 # 2 buğday
            dict(e="@camur_on", x=WX, y=GY, size=260, hidden=True),               # 3 toprak (ön)
            dict(e="@kedi", x=POS[4], y=.78, size=170, hidden=True),              # 4 kedi
            dict(e="@kopek", x=POS[5], y=.76, size=200, hidden=True),             # 5 köpek
            dict(e="@ordek", x=POS[6], y=.78, size=170, hidden=True),             # 6 ördek
            dict(e="@tavuk", x=POS[7], y=.77, size=190, hidden=True),             # 7 tavuk
            dict(e="🍞", x=.74, y=.55, size=60, hidden=True),                       # 8 ekmek
            dict(e="🥣", x=.7, y=.72, size=90, hidden=True)]                      # 9 un kâsesi
    for k, d in over.items():
        base[int(k[1:])].update(d)
    return base

V = dict(hidden=False)
SOIL = dict(a1=V, a3=V)
ALL = dict(a0=V, a4=V, a5=V, a6=V, a7=V)
TALL = dict(hidden=False, size=230, y=GY - .12)    # büyümüş altın buğday
def lazy():
    return {4: dict(act="sleep"), 5: dict(act="idle"), 6: dict(act="idle")}
CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", scenes=[
  dict(bg=F, show=dict(type="story", sign="🐔 Tavuğun Çiftliği", actors=cast(a0=V, **SOIL)), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün yine masal zamanı.", {"cam": "wide"}),
    ("anne", "Bugün çalışkan bir tavuğun masalını dinleyeceğiz: Kırmızı Tavuk!", {"cam": "wide", "do": {7: dict(enter=1, x=1.05, act="walk", to=POS[7])}}),
    ("anne", "[softly] Hazır mısın? Bir varmış, bir yokmuş...", {"sfx": "magic", "cam": "wide", "do": {7: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Kırmızı Tavuk ve Arkadaşları", emoji="🐔", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a7=V, **SOIL)), lines=[
    ("anne", "[warm] Bir zamanlar küçük bir çiftlikte kırmızı tüylü bir tavuk yaşarmış.", {"actor": 7, "do": {7: dict(act="walk", to=.44)}}),
    ("anne", "Kırmızı Tavuk sabahtan akşama kadar çalışırmış, hiç yorulmazmış.", {"do": {7: dict(act="run", to=.38)}}),
    ("anne", "Tavuğun üç arkadaşı varmış. Biri uykucu bir kediymiş.", {"do": {4: dict(enter=1, act="sleep")}}),
    ("anne", "Biri oyunbaz bir köpekmiş.", {"do": {5: dict(enter=1, act="jump")}}),
    ("anne", "Biri de suda yüzmeyi çok seven bir ördekmiş.", {"do": {6: dict(enter=1, act="happy")}}),
    ("anne", "[softly] Kedi uyur, köpek oynar, ördek yüzermiş. Tavuk ise hep çalışırmış.", {"cam": "wide", "do": {**lazy(), 7: dict(act="walk", to=POS[7])}}),
  ]),
]))

CH.append(dict(title="Kim Ekecek?", emoji="🌱", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, **SOIL)), lines=[
    ("anne", "[excited] Bir gün Kırmızı Tavuk yerde minicik bir buğday tanesi bulmuş.", {"actor": 7, "do": {7: dict(act="jump")}}),
    ("anne", "[warm] Bu tohumu kim ekecek? diye sormuş tavuk.", {"actor": 7, "do": {7: dict(act="wave", say="Kim ekecek?")}}),
    ("anne", "[sleepy] Ben değil, uykum var! demiş kedi.", {"actor": 4, "do": {4: dict(act="sleep", say="Ben değil!")}}),
    ("anne", "[deep voice] Ben değil, oyun oynuyorum! demiş köpek.", {"actor": 5, "do": {5: dict(act="jump", say="Ben değil!")}}),
    ("anne", "[squeaky] Ben değil, yüzmeye gidiyorum! demiş ördek.", {"actor": 6, "do": {6: dict(act="happy", say="Ben değil!")}}),
    ("anne", "[warm] Öyleyse kendim ekerim, demiş Kırmızı Tavuk.", {"actor": 7, "do": {7: dict(act="walk", to=WORK, say="Kendim ekerim!")}}),
    ("anne", "Toprağı eşelemiş, tohumu güzelce ekmiş.", {"do": {7: dict(act="shake"), 2: dict(enter=1, size=60, toy=GY - .04)}}),
  ]),
]))

CH.append(dict(title="Kim Sulayacak?", emoji="💧", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, a2=dict(hidden=False, size=60, y=GY - .04), a7=dict(hidden=False, x=WORK), **SOIL)), lines=[
    ("anne", "[warm] Tohumun suya ihtiyacı varmış. Kim sulayacak? diye sormuş tavuk.", {"actor": 7, "do": {7: dict(act="wave", say="Kim sulayacak?")}}),
    ("anne", "[sleepy] Ben değil! demiş kedi. [deep voice] Ben değil! demiş köpek.", {"cam": "wide", "do": {4: dict(act="sleep"), 5: dict(act="idle", say="Ben değil!")}}),
    ("anne", "[squeaky] Ben de değil! demiş ördek.", {"actor": 6, "do": {6: dict(act="idle", say="Ben değil!")}}),
    ("anne", "[warm] Öyleyse kendim sularım, demiş Kırmızı Tavuk.", {"actor": 7, "do": {7: dict(act="happy")}}),
    ("anne", "Her sabah tohumu sulamış. Şırıl şırıl!", {"sfx": "splash", "do": {7: dict(act="shake"), 2: dict(size=110, toy=GY - .07)}}),
    ("anne", "[excited] Buğday büyümüş, büyümüş, altın sarısı olmuş!", {"do": {2: dict(size=230, toy=GY - .12, act="happy"), 7: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Buğdaydan Ne Yapılır?", emoji="❓", scenes=[
  dict(bg=F, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🍞", label="Ekmek"), dict(emoji="🍦", label="Dondurma")], answer=0), lines=[
    ("anne", "[curious] Buğday büyüdü. Sence buğdaydan ne yapılır? Ekmek mi, dondurma mı?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Ekmek!", {"answer": True}),
    ("anne", "[proud] Bravo! Buğdaydan un, undan da ekmek yapılır."),
  ]),
]))

CH.append(dict(title="Kim Biçecek?", emoji="🌾", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, a2=TALL, a7=dict(hidden=False, x=WORK), **SOIL)), lines=[
    ("anne", "[warm] Buğdayı biçme zamanı gelmiş. Kim biçecek? diye sormuş tavuk.", {"actor": 7, "do": {7: dict(act="wave", say="Kim biçecek?")}}),
    ("anne", "[sleepy] Ben değil! [deep voice] Ben değil! [squeaky] Ben değil!", {"cam": "wide", "do": {4: dict(act="sleep"), 5: dict(act="jump", say="Ben değil!"), 6: dict(act="happy", say="Ben değil!")}}),
    ("anne", "[warm] Öyleyse kendim biçerim, demiş Kırmızı Tavuk.", {"actor": 7, "do": {7: dict(act="happy")}}),
    ("anne", "Buğdayı biçmiş, demet demet bağlamış.", {"do": {7: dict(act="shake"), 2: dict(act="spin")}}),
    ("anne", "Demeti sırtlamış, değirmene doğru yürümüş.", {"do": {2: dict(size=150, to=.9, toy=.62), 7: dict(act="walk", to=.78)}}),
  ]),
]))

CH.append(dict(title="Buğday Un Oldu", emoji="🥣", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, a2=dict(hidden=False, x=.86, y=.62, size=150), a7=dict(hidden=False, x=.6))), lines=[
    ("anne", "[warm] Buğdayı un yapmak gerekiyormuş. Kim yardım edecek? diye sormuş tavuk.", {"actor": 7, "do": {7: dict(act="wave", say="Kim yardım edecek?")}}),
    ("anne", "[sleepy] Ben değil! demiş kedi, öbür yanına dönmüş.", {"actor": 4, "do": {4: dict(act="sleep", say="Ben değil!")}}),
    ("anne", "[deep voice] Ben değil! [squeaky] Ben değil! demiş köpekle ördek.", {"cam": "wide", "do": {5: dict(act="idle", say="Ben değil!"), 6: dict(act="idle", say="Ben değil!")}}),
    ("anne", "[warm] Öyleyse kendim yaparım, demiş Kırmızı Tavuk.", {"actor": 7, "do": {7: dict(act="happy")}}),
    ("anne", "Buğdayı değirmende öğütmüş, öğütmüş. Bembeyaz un olmuş!", {"do": {2: dict(act="spin", size=60, to=.72, toy=.66), 9: dict(enter=1, act="happy"), 7: dict(act="shake")}}),
  ]),
]))

CH.append(dict(title="Ekmek Pişiyor", emoji="🍞", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, a9=V, a7=dict(hidden=False, x=.56))), lines=[
    ("anne", "[warm] Sıra ekmek yapmaya gelmiş. Kim ekmek yapacak? diye sormuş tavuk.", {"actor": 7, "do": {7: dict(act="wave", say="Kim ekmek yapacak?")}}),
    ("anne", "[sleepy] Ben değil! [deep voice] Ben değil! [squeaky] Ben değil!", {"cam": "wide", "do": {4: dict(act="sleep"), 5: dict(act="idle", say="Ben değil!"), 6: dict(act="idle", say="Ben değil!")}}),
    ("anne", "[warm] Öyleyse kendim yaparım, demiş Kırmızı Tavuk.", {"actor": 7, "do": {7: dict(act="happy")}}),
    ("anne", "Unu suyla karıştırmış, hamuru yoğurmuş, yoğurmuş.", {"do": {7: dict(act="shake"), 9: dict(act="shake")}}),
    ("anne", "Hamuru fırına koymuş. Fırından sıcacık bir ekmek çıkmış!", {"sfx": "magic", "do": {9: dict(exit=1), 8: dict(enter=1, size=150, toy=.55, act="happy"), 7: dict(act="cheer")}}),
    ("anne", "[softly] Mis gibi ekmek kokusu bütün çiftliğe yayılmış.", {"cam": "wide", "do": {8: dict(act="spin"), 4: dict(act="idle"), 5: dict(act="idle"), 6: dict(act="idle")}}),
  ]),
]))

CH.append(dict(title="Kim Yiyecek?", emoji="😋", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, a8=dict(hidden=False, size=150, y=.55), a7=dict(hidden=False, x=.6))), lines=[
    ("anne", "[curious] Kırmızı Tavuk sormuş: Peki bu ekmeği kim yiyecek?", {"actor": 7, "do": {7: dict(act="wave", say="Kim yiyecek?")}}),
    ("anne", "[excited] Ben! Ben! Ben! diye koşup gelmiş üç arkadaş.", {"cam": "wide", "do": {4: dict(act="run", to=.12, say="Ben!"), 5: dict(act="run", to=.28, say="Ben!"), 6: dict(act="run", to=.44, say="Ben!")}}),
    ("anne", "[softly] Tavuk onlara bakmış ve yavaşça sormuş:", {"actor": 7, "do": {7: dict(act="idle")}}),
    ("anne", "[warm] Tohumu kim ekti? Kim suladı? Kim biçti? Ekmeği kim yaptı?", {"actor": 7, "do": {7: dict(act="wave", say="Kim yaptı?")}}),
    ("anne", "[softly] Üç arkadaş başlarını öne eğmiş. Hiçbiri yardım etmemiş.", {"do": {4: dict(act="sad"), 5: dict(act="sad"), 6: dict(act="sad")}}),
  ]),
]))

CH.append(dict(title="Arkadaşlar Ne Demeli?", emoji="❓", scenes=[
  dict(bg=F, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🙏", label="Özür dileriz"), dict(emoji="😠", label="Ver bana!")], answer=0), lines=[
    ("anne", "[curious] Arkadaşlar hiç yardım etmedi. Sence şimdi ne demeliler?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[sweetly] Özür dileriz!", {"answer": True}),
    ("anne", "[proud] Aferin! Bir hata yapınca özür dileriz."),
  ]),
]))

CH.append(dict(title="Özür Dileriz", emoji="🙏", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(a0=V, a4=dict(hidden=False, x=.12), a5=dict(hidden=False, x=.28), a6=dict(hidden=False, x=.44),
       a7=dict(hidden=False, x=.6), a8=dict(hidden=False, size=150, y=.55))), lines=[
    ("anne", "[sadly] Haklısın tavuk, hiç yardım etmedik. Özür dileriz, demiş kedi.", {"actor": 4, "do": {4: dict(act="sad", say="Özür dileriz!")}}),
    ("anne", "[deep voice] Bir dahaki sefere biz de yardım edeceğiz! demiş köpek.", {"actor": 5, "do": {5: dict(act="wave", say="Yardım edeceğiz!")}}),
    ("anne", "[warm] Kırmızı Tavuk gülümsemiş: Özrünüzü kabul ediyorum.", {"actor": 7, "do": {7: dict(act="happy", say="Kabul!")}}),
    ("anne", "Bu ekmeği paylaşalım. Ama bundan sonra her işi birlikte yapalım.", {"actor": 7, "do": {7: dict(act="wave"), 8: dict(act="spin")}}),
    ("anne", "[excited] Dört arkadaş sıcacık ekmeği afiyetle yemişler. Ham ham!", {"cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="jump"), 7: dict(act="cheer"), 8: dict(size=90)}}),
  ]),
]))

CH.append(dict(title="Hep Birlikte Çalıştılar", emoji="🤝", scenes=[
  dict(bg=F, show=dict(type="story", actors=cast(True, a7=dict(hidden=False, x=.84), **SOIL)), lines=[
    ("anne", "[warm] Bahar gelince Kırmızı Tavuk yine buğday taneleri bulmuş.", {"actor": 7, "do": {7: dict(act="jump")}}),
    ("anne", "Bu tohumları kim ekecek? diye sormuş.", {"actor": 7, "do": {7: dict(act="wave", say="Kim ekecek?")}}),
    ("anne", "[excited] Ben! Ben! Ben! diye bağırmış üç arkadaş.", {"cam": "wide", "do": {4: dict(act="cheer", say="Ben!"), 5: dict(act="cheer", say="Ben!"), 6: dict(act="cheer", say="Ben!")}}),
    ("anne", "Kedi tohumları ekmiş, köpek de toprağı sulamış. Şırıl şırıl!", {"sfx": "splash", "do": {4: dict(act="walk", to=.55), 5: dict(act="shake", to=.42), 6: dict(act="walk", to=.26), 2: dict(enter=1, size=80, toy=GY - .05)}}),
    ("anne", "[excited] Buğday kocaman olunca ördek de biçmiş!", {"do": {2: dict(size=230, toy=GY - .12, act="happy"), 6: dict(act="run", to=.55), 4: dict(act="walk", to=.1), 5: dict(act="walk", to=.26)}}),
    ("anne", "Hep birlikte un yapmışlar, hep birlikte hamur yoğurmuşlar.", {"cam": "wide", "do": {2: dict(exit=1), 9: dict(enter=1, x=.42, act="shake"), 4: dict(act="shake"), 5: dict(act="shake"), 6: dict(act="shake"), 7: dict(act="shake")}}),
    ("anne", "[excited] Bu sefer fırından kocaman bir ekmek çıkmış!", {"sfx": "magic", "cam": "wide", "do": {9: dict(exit=1), 8: dict(enter=1, x=.42, size=210, toy=.5, act="happy"), 7: dict(act="cheer")}}),
    ("anne", "[warm] Birlikte yapılan ekmek, en lezzetli ekmek olmuş.", {"cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy"), 7: dict(act="happy"), 8: dict(act="spin")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", scenes=[
  dict(bg=F, show=dict(type="story", sign="⭐ Masalın Dersi", actors=cast(a0=V, a4=dict(hidden=False, x=.24), a5=dict(hidden=False, x=.37),
       a6=dict(hidden=False, x=.5), a7=dict(hidden=False, x=.66), a8=dict(hidden=False, x=.84, y=.56, size=200))), lines=[
    ("anne", "[warm] Kırmızı Tavuk her işi tek başına yaptı. Çok yoruldu.", {"actor": 7, "do": {7: dict(act="tired")}}),
    ("anne", "Arkadaşları özür diledi, sonra hep birlikte çalıştılar.", {"cam": "wide", "do": {4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy")}}),
    ("anne", "[warm] Masalın dersi şu: Birlikte çalışan, birlikte sevinir!", {"cam": "wide", "do": {7: dict(act="cheer"), 8: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Kim yardım edecek? Ben!", {"pause": 2.0, "do": {4: dict(act="cheer"), 5: dict(act="cheer"), 6: dict(act="cheer"), 7: dict(act="cheer")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri Kırmızı Tavuğa, biri arkadaşlarına, biri de bu masalı dinleyen sana!",
     {"sfx": "magic", "cam": "wide", "do": {7: dict(act="spin"), 6: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: "Kim yiyecek? — Ben! Ben! Ben!" anı
EP["short"] = dict(
  chapter=8, scenes=[0], hook="KİM YİYECEK?|BEN! BEN!",
  cover=dict(who="ada", word="BEN!", color="#E63946", pattern="star", hero="@tavuk"),
  title="Ekmeği Kim Yiyecek? 🐔🍞 Kırmızı Tavuk | Pitişler #shorts",
  description=dict(
    greeting_emoji="🐔🍞",
    hook="Hiç yardım etmeyen arkadaşlar ekmek pişince koşup geldi: Ben! Ben! Ben!",
    intro="Kırmızı Tavuk masalının en meraklı anı.",
    bullets=["🍞 Sıcacık ekmek", "🙋 Kim yardım etti?"],
    question="❓ Sen evde hangi işe yardım ediyorsun?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "kırmızıtavuk", "pitişler", "çocukmasalları"],
)
