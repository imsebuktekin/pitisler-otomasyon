# 9 Aralık 2026 (çarşamba) — MASAL GÜNÜ: Aslan ile Fare (Ezop masalı; olay örgüsü herkesin, metin bize ait)
# Kullanıcı 2026-12-10'da gecikmeli üretim istedi ("salı ve çarşamba üretmediğin masalları üret, hemen yayınla").
# Yumuşatma: avcı yok; aslan ormanda unutulmuş eski bir ağa takılır, fare ipleri kemirip onu kurtarır.
# Sahnedeki sıra her masal sahnesinde aynı: 0 ağaç, 1 çam, 2 ASLAN, 3 FARE, 4 baykuş, 5 sincap, 6 ağ.
EP = dict(
  date="2026-12-09",
  masal=True,
  title="Aslan ile Fare Masalı 🦁🐭 | Küçük Dost Büyük Yardım | Pitişler ile Masal Zamanı",
  intro_title="Aslan ile Fare Masalı",
  # Kapak masalın en önemli anı: ağa takılan aslanı minik fare kemirerek kurtarıyor
  thumbnail=dict(style="masal", title="ASLAN İLE|FARE", bg="park", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.62,
                 scene=[dict(e="🌳", x=.14, y=.56, size=440), dict(e="@aslan", x=.6, y=.55, size=560, act="surprise"),
                        dict(e="🕸️", x=.6, y=.5, size=420), dict(e="@fare", x=.88, y=.5, size=240, act="happy"),
                        dict(e="@baykus", x=.32, y=.22, size=190, act="cheer")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🦁🐭",
    hook="Kocaman aslan ağa takıldı! Onu kim kurtaracak? Anne'nin anlattığı, kahramanlarla canlandırılan bir çocuk masalı.",
    intro="Anne bugün sana Aslan ile Fare masalını anlatıyor. Aslan minik fareyi bırakıyor, fare de bir gün aslanı kurtarıyor!",
    bullets=[
      "🦁 Ormanın kralı aslan uyuyor",
      "🐭 Minik fare aslanı uyandırıyor ve özür diliyor",
      "🕸️ Aslan eski bir ağa takılıyor",
      "❓ Tahmin sorusu: Aslanı kim kurtaracak?",
      "🎉 Minik fare ipleri kemiriyor",
      "⭐ Masalın dersi: Küçük dost da büyük yardım eder!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Aslanı kim kurtaracak?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Masalın sonunda ders tekrar edilir, çocuğun da söylemesi için beklenir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra çocuğunuzla 'bugün kime yardım ettik?' diye konuşun; küçük yardımların da önemli olduğunu birlikte örneklerle anlatın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor.",
  ),
  hashtags=["masal", "çocukmasalları", "aslanilefare", "pitişler", "masaldinle", "okulöncesi", "uykumasalı"],
  tags=["aslan ile fare", "aslan ile fare masalı", "çocuk masalları", "masal dinle", "masal", "uyku masalı",
        "hayvan masalları", "ezop masalları", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

P = "park"
KIDS = ["anne", "ada", "uras"]

def cast(**over):
    """Masal sahnelerinin oyuncuları (sıra sabit). over: sıra -> alan değişiklikleri."""
    base = [dict(e="🌳", x=.18, y=.46, size=380, hidden=True),     # 0 ağaç
            dict(e="🌲", x=.86, y=.5, size=300, hidden=True),      # 1 çam (ormanın derinliği)
            dict(e="@aslan", x=.5, y=.72, size=330, hidden=True),  # 2 aslan
            dict(e="@fare", x=.8, y=.8, size=170, hidden=True),    # 3 fare
            dict(e="@baykus", x=.2, y=.24, size=170, hidden=True), # 4 baykuş
            dict(e="@sincap", x=.84, y=.3, size=170, hidden=True), # 5 sincap
            dict(e="🕸️", x=.56, y=.64, size=300, hidden=True)]     # 6 eski ağ (aslanın önünde çizilsin diye en sonda)
    for i, d in over.items():
        base[int(i[1:])].update(d)
    return base

CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", scenes=[
  dict(bg=P, show=dict(type="story", sign="🌳 Büyük Orman",
       actors=cast(a0=dict(hidden=False), a4=dict(hidden=False), a5=dict(hidden=False))), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün yine masal zamanı.", {"cam": "wide", "do": {4: dict(act="fly"), 5: dict(act="wave")}}),
    ("anne", "Kocaman bir aslanla minicik bir farenin masalını dinleyeceğiz.",
     {"cam": "wide", "do": {2: dict(enter=1, act="walk", x=.48, snd="lion"), 3: dict(enter=1, act="run", x=.8)}}),
    ("anne", "[softly] Hazır mısın? Bir varmış, bir yokmuş...", {"sfx": "magic", "cam": "wide", "do": {2: dict(act="happy"), 3: dict(act="jump")}}),
  ]),
]))

CH.append(dict(title="Uyuyan Aslan", emoji="🦁", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.36, y=.74), a5=dict(hidden=False))), lines=[
    ("anne", "[warm] Büyük bir ormanda, ormanın kralı kocaman bir aslan yaşarmış.", {"actor": 2, "do": {2: dict(act="walk", to=.42)}}),
    ("anne", "Bir öğle vakti aslan, serin bir ağacın gölgesine uzanmış.", {"do": {2: dict(act="tired", to=.3, toy=.72)}}),
    ("anne", "[softly] Esnemiş, gerinmiş ve mışıl mışıl uyumuş.", {"do": {2: dict(act="sleep")}}),
    ("anne", "O sırada minicik bir fare, tıpış tıpış oradan geçiyormuş.", {"do": {3: dict(enter=1, x=1.02, act="run", to=.62)}}),
  ]),
]))

CH.append(dict(title="Minik Fare", emoji="🐭", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.3, y=.72, act="sleep"),
                                                  a3=dict(hidden=False, x=.62, y=.82, face="left"))), lines=[
    ("anne", "Fare acele ederken, hop diye aslanın burnunun üstüne çıkmış!", {"do": {3: dict(act="jump", to=.36, toy=.6)}}),
    ("anne", "[excited] Aslan uyanmış ve kocaman gözlerini açmış.", {"actor": 2, "do": {2: dict(act="shake", snd="lion")}}),
    ("anne", "[deep voice] Kim uyandırdı beni? diye gürlemiş aslan.", {"actor": 2, "do": {2: dict(act="idle", say="Kim uyandırdı?"), 3: dict(act="sad", to=.48, toy=.82)}}),
    ("anne", "[squeaky] Fare titreyerek demiş ki: Özür dilerim, bilerek yapmadım!", {"actor": 3, "do": {3: dict(act="shake", say="Özür dilerim!")}}),
    ("anne", "[squeaky] Beni bırakırsan, bir gün ben de sana yardım ederim.", {"actor": 3, "do": {3: dict(act="wave", say="Sana yardım ederim")}}),
  ]),
]))

CH.append(dict(title="Aslan Güldü", emoji="😄", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.3, y=.72, face="right"),
                                                  a3=dict(hidden=False, x=.5, y=.82, face="left"), a5=dict(hidden=False))), lines=[
    ("anne", "Aslan bu sözlere kahkahalarla gülmüş.", {"do": {2: dict(act="happy")}}),
    ("anne", "[deep voice] Sen minicik bir faresin, bana nasıl yardım edeceksin? demiş.", {"actor": 2, "do": {2: dict(act="idle", say="Sen mi?")}}),
    ("anne", "[warm] Ama aslanın kalbi iyiymiş. Fareyi bırakmış: Haydi git küçük dost!", {"actor": 2, "do": {2: dict(act="wave", say="Haydi git!")}}),
    ("anne", "[squeaky] Teşekkür ederim! diyen fare, sevinçle koşup gitmiş.", {"actor": 3, "do": {3: dict(act="run", to=1.05, say="Teşekkürler!", exit=1)}}),
  ]),
]))

CH.append(dict(title="Aslan Ağa Takıldı", emoji="🕸️", scenes=[
  dict(bg=P, show=dict(type="story", sign="🌲 Ormanın Derinliği",
       actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.12, y=.72), a4=dict(hidden=False))), lines=[
    ("anne", "Aradan günler geçmiş. Aslan bir sabah ormanda dolaşıyormuş.", {"do": {2: dict(act="walk", to=.4)}}),
    ("anne", "[excited] Derken ayağı, ağaçlara gerilmiş eski bir ağa takılmış!", {"do": {2: dict(act="walk", to=.56), 6: dict(enter=1, act="idle")}}),
    ("anne", "Aslan çekmiş, itmiş, kıvrılmış... ama ağdan bir türlü çıkamamış.", {"do": {2: dict(act="shake")}}),
    ("anne", "[deep voice] Yardım edin! Kimse yok mu? diye seslenmiş.", {"actor": 2, "do": {2: dict(act="sad", say="Yardım edin!", snd="lion"), 4: dict(act="fly")}}),
  ]),
]))

CH.append(dict(title="Sence Kim Kurtaracak?", emoji="❓", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🐘", label="Fil"), dict(emoji="🐭", label="Minik Fare")], answer=1), lines=[
    ("anne", "[curious] Aslan ağa takıldı. Sence onu kim kurtaracak?", {"pause": 1.2}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Bence minik fare!", {"answer": True}),
    ("anne", "[softly] Hadi görelim..."),
  ]),
]))

CH.append(dict(title="Kırt Kırt Kırt!", emoji="🐭", scenes=[
  dict(bg=P, show=dict(type="story", sign="🌲 Ormanın Derinliği",
       actors=cast(a0=dict(hidden=False), a1=dict(hidden=False), a2=dict(hidden=False, x=.56, y=.72, act="sad"), a4=dict(hidden=False), a6=dict(hidden=False))), lines=[
    ("anne", "[excited] Aslanın sesini, uzaktaki minik fare duymuş!", {"do": {3: dict(enter=1, x=1.02, act="run", to=.78, face="left")}}),
    ("anne", "[squeaky] Korkma aslan, geldim! demiş fare.", {"actor": 3, "do": {3: dict(act="jump", say="Korkma, geldim!")}}),
    ("anne", "Küçük, sivri dişleriyle ağın iplerini kemirmeye başlamış.", {"do": {3: dict(act="shake", to=.66, toy=.76, say="Kırt kırt!")}}),
    ("anne", "Kırt kırt kırt... Bir ip kopmuş, iki ip kopmuş, üç ip kopmuş!", {"do": {3: dict(act="jump"), 6: dict(act="shake")}}),
    ("anne", "[excited] Ve aslan ağdan kurtulmuş!", {"do": {6: dict(exit=1, act="idle"), 2: dict(act="jump", snd="lion")}}),
  ]),
]))

CH.append(dict(title="İki İyi Dost", emoji="🤝", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.42, y=.72, face="right"),
                                                  a3=dict(hidden=False, x=.64, y=.82, face="left"), a4=dict(hidden=False), a5=dict(hidden=False))), lines=[
    ("anne", "[warm] Aslan çok şaşırmış. Minik fareye eğilmiş ve gülümsemiş.", {"do": {2: dict(act="happy", to=.5)}}),
    ("anne", "[deep voice] Teşekkür ederim küçük dostum. Sana gülmüştüm, özür dilerim.", {"actor": 2, "do": {2: dict(act="idle", say="Teşekkürler dostum")}}),
    ("anne", "[squeaky] Fare demiş ki: Sözümü tuttum! Küçük de olsam yardım edebilirim.", {"actor": 3, "do": {3: dict(act="happy", say="Sözümü tuttum!")}}),
    ("anne", "Bütün orman sevinmiş, baykuş ve sincap alkışlamış.", {"cam": "wide", "do": {4: dict(act="cheer"), 5: dict(act="cheer")}}),
    ("anne", "O günden sonra aslanla fare, ormanın en iyi dostları olmuşlar.", {"cam": "wide", "do": {2: dict(act="spin"), 3: dict(act="jump")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", scenes=[
  dict(bg=P, show=dict(type="story", sign="⭐ Masalın Dersi",
       actors=cast(a0=dict(hidden=False), a2=dict(hidden=False, x=.4, y=.72, face="right"),
                   a3=dict(hidden=False, x=.6, y=.82, face="left"), a4=dict(hidden=False), a5=dict(hidden=False))), lines=[
    ("anne", "[warm] Aslan kocamandı ama minik fareye ihtiyacı oldu.", {"cam": "wide", "do": {2: dict(act="idle"), 3: dict(act="wave")}}),
    ("anne", "[warm] Masalın dersi şu: Küçük dost da büyük yardım eder!", {"cam": "wide", "do": {2: dict(act="happy"), 3: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Küçük dost da büyük yardım eder!", {"pause": 1.8, "do": {4: dict(act="cheer"), 5: dict(act="cheer")}}),
    ("anne", "[warm] Gökten üç elma düşmüş: biri bana, biri sana, biri de bu masalı dinleyen bütün çocuklara!",
     {"sfx": "magic", "cam": "wide", "do": {2: dict(act="spin"), 3: dict(act="jump")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: masalın en heyecanlı anı (fare ağı kemirip aslanı kurtarıyor)
EP["short"] = dict(
  chapter=6, scenes=[0], hook="KİM|KURTARDI?",
  cover=dict(who="ada", word="KURTARDI!", color="#F4A261", pattern="star", hero="🐭"),
  title="Minik Fare Aslanı Kurtardı! 🦁🐭 Kırt Kırt Kırt | Pitişler #shorts",
  description=dict(
    greeting_emoji="🦁🐭",
    hook="Kocaman aslan ağa takıldı, minik fare ipleri kemirdi!",
    intro="Aslan ile Fare masalının en heyecanlı anı.",
    bullets=["🕸️ Aslan ağa takılıyor", "🐭 Minik fare yardıma koşuyor"],
    question="❓ Sen de bir arkadaşına yardım ettin mi?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "aslanilefare", "pitişler", "çocukmasalları"],
)
